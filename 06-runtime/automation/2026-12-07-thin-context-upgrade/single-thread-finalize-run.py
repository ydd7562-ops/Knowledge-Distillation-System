from pathlib import Path
import json,runpy,hashlib
R=Path(r'F:\知识蒸馏系统\my-agent');W=R/'06-runtime/automation/2026-12-07-thin-context-upgrade';H=R/'06-runtime/automation/2026-12-04-design-history-md-intake/resolution';sel=runpy.run_path(str(R/'scripts/read_slice.py'))['selected']
closure=dict(runs=1,exit_code=1,status='failed',failed_step='audit rule drift',finding='[script_not_in_settings] scripts/render_unit_plan.py',completed_steps=14,total_steps=19,content_quality_findings=134,content_quality_breakdown=dict(empty_sub_type=131,title_format=3),not_run=['validate skill registry','check whitespace','check generated snapshots','audit system upgrade chain','run tests'],log_ref='06-runtime/automation/2026-12-07-thin-context-upgrade/single-thread-full-closure.log#L467-L484')
(W/'single-thread-full-closure-result.json').write_text(json.dumps(closure,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=W/'single-thread-final-adjudication-summary.json';summary=json.loads(p.read_text(encoding='utf-8'));summary.update(full_closure_runs=1,closure=closure,status='adjudication_complete_with_defer_closure_failed',new_rejected=0,closed_candidates_this_run=0,proof_records_checked=623,closed_ledger_ids_proof_verified=560);p.write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# Attach the exact saved semantic card references to the first mixed batch as well.
p=W/'single-thread-remaining-151-200-decisions.jsonl';rows=[json.loads(s) for s in sel(p,'1-50',None)]
for x in rows:x['semantic_review_ref']=f"single-thread-semantic-cards-151-200.jsonl#L{x['scope_record']-150}"
p.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows),encoding='utf-8');(W/'single-thread-remaining-151-200-defer.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows),encoding='utf-8')
entry='''
## 2026-12-08 · 世界设计史薄上下文裁决收尾（单线程）

- 入口：`06-runtime/automation/2026-12-04-design-history-md-intake/resolution/handoff.md`；工作包：`06-runtime/automation/2026-12-07-thin-context-upgrade/`。
- 完成623条一致结果的apply证明核验：532项写回证明、6项no_delta、9项rejected、76项保留deferred。另核10项历史结论冲突及3个不在一致结果中的精确账本ID；新账本全部560个关闭ID均有证明（545 applied、9 rejected、6 no_delta），未重复建卡或扣减滚动计数。
- 10项历史冲突按后续具名证明与实际目标解除，当前未决冲突0；原有8条无绑定隔离仍blocked，未进行第三轮短ID映射，不计作8个确定候选。
- 按完整ID分批对照当前候选投影，确认516差集由361 deferred、149 applied、4 no_delta、2 rejected组成。155项既往关闭与新账本560项分列，不将623条证明记录推导为361项剩余候选。
- 剩余361项（164 evidence、197 unit）分8批逐项裁决并落盘，唯一ID361、遗漏0、重复0。结果全部保留deferred/blocked，新建卡0、新rejected 0、实际新关闭候选0；待裁决数0不表示deferred问题已解决。164项保留具体finding，197项逐项核候选与绑定摘要并记录身份、版本、类型或重复边界缺口；压缩摘要不足时未据slug补事实或建卡。
- 裁决依据和逐项未决原因：工作包`single-thread-remaining-*-decisions.jsonl`及`*-defer.jsonl`；汇总为`single-thread-final-adjudication-summary.json`；证明汇总为`single-thread-apply-proof-summary.json`。
- 本轮未读取历史对话或来源原文，未写02-sources，未commit/push，未新建空rejected；handoff保持15行以内。
- 全部裁决落盘后只运行1次：`F:\\知识蒸馏系统\\my-agent\\.venv\\Scripts\\python.exe F:\\知识蒸馏系统\\my-agent\\scripts\\run_sync_closure.py --refresh-generated --full --check-generated`，显式工作目录为ROOT。生成文件已刷新，closure退出码1，在第14/19步`audit rule drift`因`[script_not_in_settings] scripts/render_unit_plan.py`停止。内容质量报告另有134项发现（131项sub_type空值、3项title格式）；这不是本次实际退出步骤。
- 后续skill registry校验、whitespace、生成快照检查、升级链审计及测试未运行；未重跑closure，未宣称全量通过。日志与结果为工作包`single-thread-full-closure.log`、`single-thread-full-closure-result.json`。本轮只更新此唯一治理升级日志，随后停止。
'''
with (R/'06-runtime/governance/system-upgrade-log.md').open('a',encoding='utf-8') as f:f.write(entry)
s=json.loads((H/'rolling-state.json').read_text(encoding='utf-8-sig'));s.update(phase='CompleteWithDefer',remaining_adjudications=0,remaining_adjudications_done=361,remaining_deferred=361,next_batch_range=None,active_batch=None,next='本轮已停止；361项均deferred/blocked，后续补证须另行授权重开，不自动第三轮。closure仅运行1次并因规则漂移失败，唯一治理日志已更新。',full_closure_runs=1,closure_status='failed_rule_drift',closure_result_ref='06-runtime/automation/2026-12-07-thin-context-upgrade/single-thread-full-closure-result.json',governance_log_updated='06-runtime/governance/system-upgrade-log.md',result_conflicts=0,new_cards_this_run=0,closed_candidates_this_run=0);(H/'rolling-state.json').write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(H/'handoff.md').write_text('''# 本轮已停止
工作包：06-runtime/automation/2026-12-07-thin-context-upgrade。
状态：本目录rolling-state.json；623条apply证明与361项剩余裁决已落盘。
证明：single-thread-apply-proof-summary.json；560个关闭ID均有证明，未重复建卡。
范围核定：516差集=361 deferred+149 applied+4 no_delta+2 rejected。
361项分8批完成：唯一ID361、遗漏0、重复0；全部保留deferred/blocked，本轮新建卡0。
待裁决0不等于问题已解决；deferred状态仍361，实际本轮新关闭候选0。
逐项裁决/未决原因：single-thread-remaining-*-decisions.jsonl及*-defer.jsonl。
最终汇总：single-thread-final-adjudication-summary.json。
历史冲突10已按具名证明解除，当前未决冲突0；8条旧无绑定隔离仍blocked，禁止第三轮。
full closure=1，退出码1：audit rule drift发现scripts/render_unit_plan.py未在settings登记。
生成文件已刷新；内容质量另有134发现；后续测试与生成快照检查未运行，禁止自动重跑closure。
closure证据：single-thread-full-closure.log及single-thread-full-closure-result.json。
唯一06-runtime/governance/system-upgrade-log.md已追加本轮真实结果；未读历史/原文、未写02-sources、未commit/push。
本轮停止；后续只有新证据或用户新指令才重开，勿把defer记为验收通过。
''',encoding='utf-8')
assert len((H/'handoff.md').read_text(encoding='utf-8').splitlines())<=15
print(json.dumps(dict(adjudicated=361,new_cards=0,defer=361,unresolved_conflicts=0,historical_conflicts_resolved=10,unbound_quarantine_records=8,closure_runs=1,closure_exit=1,governance_log_updated=True,handoff_lines=15,status='stopped'),ensure_ascii=False))
