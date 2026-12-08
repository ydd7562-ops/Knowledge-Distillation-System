from pathlib import Path
import json,runpy,sys
R=Path(r'F:\知识蒸馏系统\my-agent');W=R/'06-runtime/automation/2026-12-07-thin-context-upgrade';sel=runpy.run_path(str(R/'scripts/read_slice.py'))['selected'];a,b,lo,hi=map(int,sys.argv[1:5])
for s in sel(W/f'single-thread-semantic-cards-{a:03d}-{b:03d}.jsonl',f'{lo}-{hi}',None):
 x=json.loads(s);summaries=x['summaries'];print(str(x['scope_record'])+'|'+x['candidate_id'].replace('DH20261204-U-','')+'|'+json.dumps([dict(id=z.get('semantic_unit_id'),summary=z.get('summary'),uncertainty=z.get('uncertainty')) for z in summaries],ensure_ascii=False))
