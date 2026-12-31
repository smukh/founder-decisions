"""Check the flat skill layout, two plugin routes, paired fixtures and citations."""
import json,re,sys
from pathlib import Path
sys.dont_write_bytecode=True
from build_site import read,root,render
def check(condition,message):
 if not condition:raise SystemExit(message)
def load(f):return json.loads(read(f))
folders=list((root/'skills').iterdir())
names={p.name for p in folders}
def manifest(agent):return load('.'+agent+'-plugin/plugin.json')
cc,oc=manifest('claude'),manifest('codex')
check(cc['name']==oc['name']=='founder-decisions' and cc['version']==oc['version'],'Plugin identity mismatch')
check(sorted(cc['skills'])==sorted('./skills/'+k for k in names),'Claude paths missing or duplicated')
check(oc['skills']=='./skills/','Codex skill directory missing')
for f in ['.agents/plugins/marketplace.json','.claude-plugin/marketplace.json']:
 entries=load(f)['plugins']
 check(len(entries)==1 and entries[0]['source']=='./' and entries[0]['name']==cc['name'],f)
cases=load('evals/cases.json')
check(sorted(c['skill'] for c in cases)==sorted(names),'Each skill needs one case')
check(all(len(c['checks'])==2 and c['prompt'] and c['compact'] for c in cases),'Incomplete case')
sources=dict(re.findall(r'@misc\{(E\d+),[^@]*?url = \{([^}]+)\}',read('references.bib')))
check(set(sources)=={f'E{i:02}' for i in range(1,25)},'Expected 24 sources')
seen=set()
for p in folders:
 check(p.is_dir() and [q.name for q in p.iterdir()]==['SKILL.md'],str(p))
 t=(p/'SKILL.md').read_text(encoding='utf-8')
 m=re.match(r'---\nname: ([a-z0-9-]{1,64})\ndescription: ([^\n]+)\n---\n',t)
 check(m and m[1]==p.name and 'Use ' in m[2] and ': ' not in m[2],p.name+' frontmatter')
 check(t.rsplit('\n## ',1)[1].startswith('Guardrails\n') and '## Deliverable' in t,p.name+' structure')
 refs=re.findall(r'\[(E\d+)\]\((https://[^)]+)\)',t)
 check(bool(refs),p.name+' lacks readings')
 for k,url in refs:
  check(sources.get(k)==url,p.name+' source '+k)
  part=read('docs/READINGS.md').split('## '+k[1:]+' · ')[1].split('\n## ')[0]
  check(url in part and '../skills/'+p.name+'/SKILL.md' in part,p.name+' reverse link '+k)
  seen.add(k)
 for f in ['README.md','EXAMPLES.md']:check('skills/'+p.name+'/SKILL.md' in read(f),p.name+' absent from '+f)
route=read('skills/founder-diagnose/SKILL.md')
core=names-{'founder-diagnose','founder-council'}
check(set(re.findall(r'`([a-z0-9-]+)`',route))==core,'Routing map mismatch')
check(len(core)==17 and f'badge/skills-{len(names)}-' in read('README.md'),'Check public count')
check(seen==set(sources),'Unmapped sources')
for p in root.rglob('*.md'):
 for link in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
  if not link.startswith(('https://','#')):check((p.parent/link.split('#')[0]).exists(),str(p)+' broken link '+link)
check(len(names)==19 and len(set(re.findall(r'author = [{]([^}]+)[}]',read('references.bib'))))==14,'Check skill and author counts')
check(read('site/index.html')==render(),'Run python3 scripts/build_site.py')
check(all(item not in read('site/index.html') for c in cases for item in c['checks']),'Rubric exposed in page')
print(f'Passed · {len(names)} skills · {len(cases)} cases · {len(seen)} readings · both manifests · local links · offline page')
