from pathlib import Path
from collections import Counter
import json,runpy,sys
R=Path(r'F:\知识蒸馏系统\my-agent');W=R/'06-runtime/automation/2026-12-07-thin-context-upgrade';sel=runpy.run_path(str(R/'scripts/read_slice.py'))['selected'];a,b=map(int,sys.argv[1:3]);rows=[json.loads(x) for x in sel(W/'single-thread-pending-difference.jsonl',f'{a}-{b}',None)];ids=','.join(x['candidate_id'] for x in rows);proj={x['candidate_id']:x for x in map(json.loads,sel(R/'06-runtime/state/candidate-index.jsonl',None,ids))};out=[]
for n,x in enumerate(rows,a):
 p=proj.get(x['candidate_id'],{});out.append(dict(record=n,candidate_id=x['candidate_id'],type=x['candidate_type'],snapshot_state=x['state'],projection_state=p.get('state'),projection_updated_at=p.get('updated_at'),target_ref=p.get('target_ref'),projection_reason=p.get('decision',{}).get('reason'),payload_findings=x.get('payload',{}).get('findings'),lifecycle_class=p.get('lifecycle_class')))
(W/f'single-thread-scope-facts-{a:04d}-{b:04d}.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in out),encoding='utf-8');print(json.dumps(dict(range=[a,b],projection_states=dict(Counter(x['projection_state'] for x in out))),ensure_ascii=False))
for x in out:
 if x['projection_state']!='deferred': print(str(x['record'])+'|'+x['candidate_id']+'|'+str(x['projection_state']))
