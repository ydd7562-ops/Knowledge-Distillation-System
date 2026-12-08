from pathlib import Path
import json,runpy,hashlib,sys
R=Path(r'F:\知识蒸馏系统\my-agent'); W=R/'06-runtime/automation/2026-12-07-thin-context-upgrade'; H=R/'06-runtime/automation/2026-12-04-design-history-md-intake/resolution'
sel=runpy.run_path(str(R/'scripts/read_slice.py'))['selected']
a,b=map(int,sys.argv[1:3]); rows=[json.loads(x) for x in sel(W/'single-thread-current-results.jsonl',f'{a}-{b}',None)]; ids=','.join(x['candidate_id'] for x in rows)
ledger={}
for line in sel(W/'candidate-decision-ledger.jsonl',None,ids):
 x=json.loads(line); item=ledger.setdefault(x['candidate_id'],{}); item.update(x)
items=[]
for n,row in enumerate(rows,a):
 fn,ln=row['decision_ref'].split('#L'); d=json.loads(next(sel(W/fn,ln,None))); old=ledger.get(row['candidate_id'],{}); target=old.get('target_ref'); facts=dict(record=n,id=row['candidate_id'],verdict=row['verdict'],decision_ref=row['decision_ref'],reason=d.get('reason'),ledger_state=old.get('state'),target=target)
 if target:
  p=R/target; facts['exists']=p.is_file()
  if p.is_file():
   lines=list(sel(p,'1-90',None)); text=''.join(lines); facts['sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
   facts['title']=next((x.strip()[7:] for x in lines if x.startswith('title: ')),None)
   facts['evidence_status']=next((x.strip().split(': ',1)[1] for x in lines if x.startswith('evidence_status: ')),None)
   facts['source_refs']=[x.strip().split(': ',1)[1] for x in lines if x.lstrip().startswith('source_file: ')]
   facts['boundary']='未完成外部史实核验' in text
   facts['sections']=[x.strip() for x in lines if x.startswith('## ')]
 facts['ledger_verdict']=old.get('decision',{}).get('status'); items.append(facts)
out=W/f'single-thread-proof-facts-{a:04d}-{b:04d}.jsonl'; out.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in items),encoding='utf-8')
print(json.dumps(dict(facts_file=str(out),count=len(items)),ensure_ascii=False))
