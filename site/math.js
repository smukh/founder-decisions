'use strict';
const calculators={
 'diagnose-pmf':[['Invited','Replies','Valid answers','Very disappointed'],[200,50,50,20]],
 'channel-decay':[['Old spend','Old impressions','Old clicks','Old payers','Old retained','New spend','New impressions','New clicks','New payers','New retained'],[600,10000,500,30,12,600,10000,250,25,20]],
 'true-fan-math':[['Annual income goal','Annual overhead','Annual contribution per member','Annual churn %','Hours per member per year','Available hours'],[72000,8000,80,15,1,700]],
 'fd-growth-review':[['Opening active','New','Reactivated','Lost','Reported close'],[100,30,5,25,115]],
 'default-alive':[['Opening cash','M1 collections','Monthly change in collections (amount)','Flat monthly costs','Reserve','Months (1–120)'],[90000,30000,5000,60000,0,7]]
};
function compute(key,raw) {
 const labels=calculators[key][0];
 if(raw.length!==labels.length||raw.some(v=>v==null||String(v).trim()===''||!Number.isFinite(Number(v))))throw Error('Fill every field with a number or clear the calculation.');
 const x=raw.map(Number);
 if(x.some((v,i)=>Math.abs(v)>1e12 || (v<0&&!(key==='default-alive'&&i===2))))throw Error('Check signs and amounts. Only monthly change can be negative. Limit each input to one trillion.');
 const [a,b,c,d,e,f]=x;
 const n=v=>Number(v.toFixed(4)).toString();
 const pct=(v,k)=>k?n(100*v/k)+'%':'undefined (zero base)';
 const cost=(v,k)=>k?n(v/k):'undefined (no conversions)';
 const check=(cond,msg)=>{if(!cond)throw Error(msg)};
 const whole=arr=>check(arr.every(Number.isInteger),'Counts must be whole numbers.');
 if(key==='diagnose-pmf'){
  whole(x);check(a>=b&&b>=c&&c>=d,'Counts must descend from invitations to very disappointed answers.');
  return 'Response '+b+'/'+a+' = '+pct(b,a)+'. Very disappointed '+d+'/'+c+' = '+pct(d,c)+' of valid answers. Verify repeat behavior and nonresponse before expanding.';
 }
 if(key==='channel-decay'){
  return ['Old','New'].map((name,i)=>{
   const [sp,imp,click,pay,ret]=x.slice(i*5,i*5+5);
   whole([imp,click,pay,ret]);check(imp>=click&&click>=pay&&pay>=ret,'Use a single click-attributed funnel with decreasing counts.');
   return name+' · Click rate '+pct(click,imp)+', payer conversion per click '+pct(pay,click)+', cost per payer '+cost(sp,pay)+', cost per retained payer '+cost(sp,ret)+'.';
  }).join('\n')+'\nCompare only equal-age cohorts in the same currency. Profitability needs contribution data.';
 }
 if(key==='fd-growth-review'){
  whole(x);check(d<=a,'Lost must come from the starting active cohort.');
  const end=a+b+c-d;
  return 'Calculated close '+end+' ('+pct(end-a,a)+' change). Reported close '+e+' ('+pct(e-a,a)+' change). Unexplained difference '+(e-end)+'.';
 }
 if(key==='true-fan-math'){
  check(d<=100,'Churn cannot exceed 100%.');
  if(a+b===0)return 'No additional supporters required for this target.';
  if(!c)return 'Zero contribution cannot cover a positive target.';
  const needed=Math.ceil((a+b)/c);
  return 'Steady state needs '+needed+' paying members. Approximate replacements per year '+n(needed*d/100)+'. Required service hours '+n(needed*e)+'. '+(e?'Capacity '+Math.floor(f/e)+' members. Annual gap at capacity '+n(Math.max(0,a+b-Math.floor(f/e)*c))+'.':'No service hours specified per member.');
 }
 if(key==='default-alive'){
  whole([f]);check(f>=1&&f<=120,'Use 1–120 months.');
  const cent=v=>Math.round(v*100);
  let bal=cent(a),low=bal,breach=bal<cent(e)?'opening':null,short=null,be=null,zero=bal===0?'opening':null,rows=[];
  for(let i=0;i<f;i++){
   const m='M'+(i+1),flow=Math.max(0,cent(b)+i*cent(c))-cent(d);
   bal+=flow;low=Math.min(low,bal);
   if(flow>=0&&!be)be=m;
   if(bal<cent(e)&&!breach)breach=m;
   if(bal<0&&!short)short=m;
   if(bal===0&&!zero)zero=m;
   rows.push(m+' '+n(bal/100));
  }
  return 'Flat costs. Monthly collections change by a fixed amount, floored at zero. No financing.\nFirst nonnegative flow '+(be||'unseen')+'. First reserve breach '+(breach||'unseen')+'. First zero balance '+(zero||'unseen')+'. First shortfall '+(short||'unseen')+'. Low '+n(low/100)+'.\nMonth-end balances · '+rows.join(' / ')+'.\nCheck payment dates and whether break-even can last. Balances after a shortfall show the funding gap.';
 }
}
if(typeof module!=='undefined')module.exports={calculators,compute};
