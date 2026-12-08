from pathlib import Path
import json,runpy
R=Path(r'F:\知识蒸馏系统\my-agent');W=R/'06-runtime/automation/2026-12-07-thin-context-upgrade';H=R/'06-runtime/automation/2026-12-04-design-history-md-intake/resolution';sel=runpy.run_path(str(R/'scripts/read_slice.py'))['selected']
known={json.loads(x)['candidate_id'] for x in sel(W/'single-thread-current-results.jsonl','1-623',None)}|{json.loads(x)['candidate_id'] for x in sel(W/'single-thread-conflicted.jsonl','1-10',None)}
ledger={}
for s in sel(W/'candidate-decision-ledger.jsonl','1-10000',None):
 x=json.loads(s);ledger.setdefault(x['candidate_id'],{}).update(x)
extra=[dict(candidate_id=i,state=x.get('state'),target_ref=x.get('target_ref')) for i,x in ledger.items() if i not in known]
(W/'single-thread-ledger-proof-extra.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in extra),encoding='utf-8')
print(json.dumps(extra,ensure_ascii=False))
p=H/'handoff.md';lines=p.read_text(encoding='utf-8').splitlines();lines=[s for s in lines if not s.startswith('允许差集输入：')];p.write_text('\n'.join(lines)+'\n',encoding='utf-8');print('handoff_lines='+str(len(lines)))
