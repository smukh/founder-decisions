"""Build the portable offline prompt builder from the published skills."""
import base64, hashlib, html as markup, json, re, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def read(p):return (root/p).read_text(encoding='utf-8')
def render():
 data=json.loads(read('evals/cases.json'))
 for row in data:
  text=read('skills/'+row['skill']+'/SKILL.md')
  body=text.split('---\n',2)[2].strip()
  row['title']=body.splitlines()[0][2:]
  row['intro']=body.splitlines()[2]
  row['guide']=re.sub(r'\nEssay links · .*\n','\n',body).strip()
  row.pop('checks')
 # Keep case text inert even when it contains HTML or a closing script tag.
 payload=json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')
 page=read('site/template.html').replace('/*MATH*/',read('site/math.js')).replace('/*DATA*/',payload)
 page=page.replace('__CONTEXT__',markup.escape(read('company-context.template.md')))
 for tag in ('script','style'):
  block=page.split('<'+tag+'>',1)[1].split('</'+tag+'>',1)[0]
  digest=base64.b64encode(hashlib.sha256(block.encode('utf-8')).digest()).decode('ascii')
  page=page.replace('__'+tag.upper()+'_HASH__',digest,1)
 return page
if __name__=='__main__':
 html=render()
 if '--check' in sys.argv:
  if html!=read('site/index.html'):sys.exit('Rebuild site/index.html')
 else:(root/'site/index.html').write_text(html,encoding='utf-8')
