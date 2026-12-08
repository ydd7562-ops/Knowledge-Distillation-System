from pathlib import Path
import json
W=Path(r'F:\知识蒸馏系统\my-agent\06-runtime\automation\2026-12-07-thin-context-upgrade'); p=W/'single-thread-apply-proof-001-decisions.jsonl'
rows=[json.loads(s) for s in p.read_text(encoding='utf-8').splitlines()]
for x in rows:
 x['status']='no_delta_verified' if x['verdict']=='no_delta' else 'deferred_retained'; x['scope_status']='proof_queue_independent_of_361_counter'; x['counter_effect']=0
p.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows),encoding='utf-8')
(W/'single-thread-apply-proof-001-defer.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows if x['verdict']=='deferred'),encoding='utf-8')
(W/'single-thread-apply-proof-001-result.json').write_text(json.dumps(dict(records=50,counts=dict(no_delta_verified=3,deferred_retained=47),new_cards=0,counter_effect=0,full_closure_runs=0,correction='用户明确623为证明队列；旧deferred无需KU写回证明，撤销本轮blocked标签。'),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('first_batch_corrected: no_delta=3, retained_deferred=47, blocked=0')
