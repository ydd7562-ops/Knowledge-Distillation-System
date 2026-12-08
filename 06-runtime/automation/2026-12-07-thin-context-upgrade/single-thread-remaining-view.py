from pathlib import Path
import json,runpy,sys
R=Path(r'F:\知识蒸馏系统\my-agent');W=R/'06-runtime/automation/2026-12-07-thin-context-upgrade';sel=runpy.run_path(str(R/'scripts/read_slice.py'))['selected'];a,b=map(int,sys.argv[1:3])
for n,s in enumerate(sel(W/'single-thread-remaining-361.jsonl',f'{a}-{b}',None),a):
 x=json.loads(s);print(str(n)+'|'+x['candidate_id']+'|'+json.dumps(x['payload_findings'],ensure_ascii=False))
