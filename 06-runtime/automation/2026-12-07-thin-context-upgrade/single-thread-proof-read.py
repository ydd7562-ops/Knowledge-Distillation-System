from pathlib import Path
import runpy,json,sys
R=Path(r'F:\知识蒸馏系统\my-agent'); W=R/'06-runtime/automation/2026-12-07-thin-context-upgrade'
sel=runpy.run_path(str(R/'scripts/read_slice.py'))['selected']
a,b=map(int,sys.argv[1:3]); out=[]
for n,s in enumerate(sel(W/'single-thread-current-results.jsonl',f'{a}-{b}',None),a):
 row=json.loads(s); fn,ln=row['decision_ref'].split('#L'); old=json.loads(next(sel(W/fn,ln,None))); out.append(dict(record=n,candidate_id=row['candidate_id'],decision_ref=row['decision_ref'],decision=old))
text='\n'.join(json.dumps(x,ensure_ascii=False) for x in out)
if len(text.encode())>9500: raise SystemExit('slice too large; reduce range')
print(text)
