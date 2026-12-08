from pathlib import Path
import runpy,json,sys
R=Path(r'F:\知识蒸馏系统\my-agent'); W=R/'06-runtime/automation/2026-12-07-thin-context-upgrade'; sel=runpy.run_path(str(R/'scripts/read_slice.py'))['selected']
a,b,lo,hi=map(int,sys.argv[1:5]); out=[]
for line in sel(W/f'single-thread-proof-facts-{a:04d}-{b:04d}.jsonl',f'{lo}-{hi}',None):
 x=json.loads(line)
 if x['verdict']=='approved':
  out.append(f"{x['record']}|{x['id'].replace('DH20261204-U-','')}|{x['ledger_state']}|{x.get('title')}|{x.get('target')}|{x.get('exists')}|{x.get('evidence_status')}|sources={len(x.get('source_refs',[]))}|sections={len(x.get('sections',[]))}|sha={x.get('sha256','')[:12]}")
 else: out.append(json.dumps(x,ensure_ascii=False))
print('\n'.join(out))
