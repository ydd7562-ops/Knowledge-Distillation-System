from pathlib import Path
from collections import Counter
import json
R=Path(r'F:\知识蒸馏系统\my-agent');W=R/'06-runtime/automation/2026-12-07-thin-context-upgrade';H=R/'06-runtime/automation/2026-12-04-design-history-md-intake/resolution'
facts=[json.loads(x) for x in (W/'single-thread-conflict-proof-facts.jsonl').read_text(encoding='utf-8').splitlines()];rows=[]
for x in facts:
 rows.append(dict(candidate_id=x['candidate_id'],verdict='approved',status='applied_verified_conflict_resolved',rounds=2,reason='早期延期的具体缺口已有后续具名证据工件或限定人物卡处理；核验账本applied与现存目标一致。只接受既有范围，不重读原文或提升外核。',decision_refs=[d['ref'] for d in x['decisions']],target_ref=x['target_ref'],target_sha256=x['sha256'],counter_effect=0))
(W/'single-thread-conflict-resolution-decisions.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows),encoding='utf-8')
counts=Counter()
for n in range(1,14):
 r=json.loads((W/f'single-thread-apply-proof-{n:03d}-result.json').read_text(encoding='utf-8'));counts.update(r['counts'])
summary=dict(proof_records_checked=sum(counts.values()),proof_status_counts=dict(counts),historical_conflicted_ids=10,conflicts_resolved=10,unresolved_conflicts=0,unbound_blocked_records=8,new_cards_this_run=0,remaining_deferred_counter=361,difference_candidate_count=516,unexplained_counter_difference=155,full_closure_runs=0)
(W/'single-thread-apply-proof-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
s=json.loads((H/'rolling-state.json').read_text(encoding='utf-8-sig'));s.update(apply_proof_records_checked=623,apply_proof_no_delta_verified=counts.get('no_delta_verified',0),apply_proof_blocked=0,apply_proof_status_counts=dict(counts),result_conflicts_historical=10,result_conflicts=0,unbound_quarantine_records=8,current_scope_status='623_proof_complete_516_difference_pending_155_count_reconciliation',difference_candidate_count=516,unexplained_counter_difference=155,next_batch_range=dict(kind='pending_difference_scope_reconciliation',start=1,end=50),next='先核对516差集与361滚动计数的155差额；已向用户询问，冲突10已按具名证明处理，8无绑定既有blocked不再第三轮',full_closure_runs=0)
(H/'rolling-state.json').write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(H/'handoff.md').write_text('''# 单线程恢复入口
目标：完成剩余候选；623条apply证明已核完，不commit/push。
工作包：06-runtime/automation/2026-12-07-thin-context-upgrade。
状态：同目录rolling-state.json；remaining_deferred=361独立保留。
证明汇总：工作包single-thread-apply-proof-summary.json；批001–013均已落盘。
冲突10已按后续具名证据及实际目标解除，见single-thread-conflict-resolution-decisions.jsonl。
8条无绑定旧隔离维持blocked，两轮已满，不再第三轮猜ID。
用户指定快照1076减账本560，差集实算516；与361相差155，已询问范围依据。
差集：工作包single-thread-pending-difference.jsonl；统计同前缀-result.json。
下一批：获155项既往关闭依据或用户明确范围后，从差集1–50领取；不猜减数。
允许差集输入：本目录original-pending-snapshot.jsonl、工作包candidate-decision-ledger.jsonl。
每批≤50、题卡≤3KB、命令≤3000token；两轮上限，第3轮blocked进defer。
只读点名切片；不读历史/原文/全量账本；02-sources只读；不生成空rejected。
每3批自检；逐批落盘报5行后自动继续；本轮新建卡0。
full closure=0；全部完成才运行scripts/run_sync_closure.py --refresh-generated --full --check-generated。
最后仅更新06-runtime/governance/system-upgrade-log.md；当前未运行closure或写最终日志。
''',encoding='utf-8')
print(json.dumps(summary,ensure_ascii=False))
