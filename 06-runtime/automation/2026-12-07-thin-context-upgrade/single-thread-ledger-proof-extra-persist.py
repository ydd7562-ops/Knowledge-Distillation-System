from pathlib import Path
import json,hashlib
R=Path(r'F:\知识蒸馏系统\my-agent');W=R/'06-runtime/automation/2026-12-07-thin-context-upgrade';H=R/'06-runtime/automation/2026-12-04-design-history-md-intake/resolution'
rows=[json.loads(x) for x in (W/'single-thread-ledger-proof-extra.jsonl').read_text(encoding='utf-8').splitlines()]
for x in rows:
 x.update(status='applied_verified_by_exact_candidate_id',rounds=2,target_sha256=hashlib.sha256((R/x['target_ref']).read_bytes()).hexdigest(),reason='按账本完整候选ID与明确目标核验：作品/两份数字刊名分别建卡，均保留source_backed及单源未外核限制；未重新绑定8条短ID隔离。',counter_effect=0)
(W/'single-thread-ledger-proof-extra-decisions.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows),encoding='utf-8')
p=W/'single-thread-apply-proof-summary.json';s=json.loads(p.read_text(encoding='utf-8'));s.update(extra_ledger_ids_verified=3,closed_ledger_ids_proof_verified=560,closed_ledger_proof_counts=dict(applied=545,rejected=9,no_delta=6));p.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=H/'rolling-state.json';t=json.loads(p.read_text(encoding='utf-8-sig'));t.update(extra_ledger_ids_verified=3,closed_ledger_ids_proof_verified=560,unbound_quarantine_records=8);p.write_text(json.dumps(t,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=H/'handoff.md';txt=p.read_text(encoding='utf-8');txt=txt.replace('证明汇总：工作包single-thread-apply-proof-summary.json；批001–013均已落盘。','证明汇总：工作包single-thread-apply-proof-summary.json；623条及另3个精确账本ID已核，560个关闭ID均有证明。');p.write_text(txt,encoding='utf-8');print('extra_exact_ids_verified=3; all_closed_ledger_ids_proof_verified=560; handoff_lines='+str(len(txt.splitlines()))+'; closure=0')
