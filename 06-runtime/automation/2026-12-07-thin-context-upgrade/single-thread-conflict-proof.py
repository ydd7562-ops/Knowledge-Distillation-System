from pathlib import Path
import json,runpy,hashlib
R=Path(r'F:\知识蒸馏系统\my-agent'); W=R/'06-runtime/automation/2026-12-07-thin-context-upgrade'; sel=runpy.run_path(str(R/'scripts/read_slice.py'))['selected']
rows=[json.loads(x) for x in sel(W/'single-thread-conflicted.jsonl','1-10',None)]; ledger={}
for s in sel(W/'candidate-decision-ledger.jsonl',None,','.join(x['candidate_id'] for x in rows)):
 x=json.loads(s);ledger.setdefault(x['candidate_id'],{}).update(x)
out=[]
for row in rows:
 item=dict(candidate_id=row['candidate_id'],decisions=[])
 for ref in row['refs']:
  fn,n=ref.split('#L'); item['decisions'].append(dict(ref=ref,**json.loads(next(sel(W/fn,n,None)))))
 l=ledger.get(row['candidate_id'],{}); item['ledger_state']=l.get('state');item['target_ref']=l.get('target_ref')
 if item['target_ref']:
  p=R/item['target_ref']; item['target_exists']=p.is_file()
  if p.is_file():
   lines=list(sel(p,'1-90',None));item['sha256']=hashlib.sha256(p.read_bytes()).hexdigest();item['title']=next((x.strip() for x in lines if x.startswith('title: ')),None); item['evidence_status']=next((x.strip() for x in lines if x.startswith('evidence_status: ')),None)
 out.append(item)
(W/'single-thread-conflict-proof-facts.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in out),encoding='utf-8'); print('conflict_facts=10')
