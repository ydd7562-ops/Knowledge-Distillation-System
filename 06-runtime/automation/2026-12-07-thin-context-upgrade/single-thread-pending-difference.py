from pathlib import Path
from collections import Counter
import json,runpy
R=Path(r'F:\知识蒸馏系统\my-agent'); W=R/'06-runtime/automation/2026-12-07-thin-context-upgrade'; H=R/'06-runtime/automation/2026-12-04-design-history-md-intake/resolution'; sel=runpy.run_path(str(R/'scripts/read_slice.py'))['selected']
original={x['candidate_id']:x for x in map(json.loads,sel(H/'original-pending-snapshot.jsonl','1-1076',None))}; latest={}
for line in sel(W/'candidate-decision-ledger.jsonl','1-10000',None):
 x=json.loads(line); latest[x['candidate_id']]=x.get('state')
closed={i for i,s in latest.items() if s in ('applied','rejected','no_delta')}
remaining=[x for i,x in original.items() if i not in closed]
base=[x for x in remaining if x.get('state')=='deferred']
(W/'single-thread-pending-difference.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in remaining),encoding='utf-8')
(W/'single-thread-deferred-difference.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in base),encoding='utf-8')
stats=dict(original_ids=len(original),original_states=dict(Counter(x.get('state') for x in original.values())),ledger_ids=len(latest),ledger_states=dict(Counter(latest.values())),closed_ids=len(closed),all_difference=len(remaining),difference_states=dict(Counter(x.get('state') for x in remaining)),deferred_difference=len(base),deferred_types=dict(Counter(x.get('candidate_type') for x in base)))
(W/'single-thread-pending-difference-result.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps(stats,ensure_ascii=False))
