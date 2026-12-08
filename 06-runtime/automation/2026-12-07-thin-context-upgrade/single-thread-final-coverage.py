from pathlib import Path
from collections import Counter
import json,runpy
R=Path(r'F:\知识蒸馏系统\my-agent');W=R/'06-runtime/automation/2026-12-07-thin-context-upgrade';H=R/'06-runtime/automation/2026-12-04-design-history-md-intake/resolution';sel=runpy.run_path(str(R/'scripts/read_slice.py'))['selected'];out=[];expected=[]
for a in range(1,362,50):
 b=min(a+49,361);out.extend(json.loads(s) for s in sel(W/f'single-thread-remaining-{a:03d}-{b:03d}-decisions.jsonl',f'1-{b-a+1}',None));expected.extend(json.loads(s)['candidate_id'] for s in sel(W/'single-thread-remaining-361.jsonl',f'{a}-{b}',None))
ids=[x['candidate_id'] for x in out];assert len(out)==361 and len(set(ids))==361 and set(ids)==set(expected);assert all(x['rounds']<=2 and x['status']=='blocked' and x['verdict']=='deferred' for x in out);assert all(len(x['reason'])>20 for x in out)
rejected=[str(p) for p in W.glob('single-thread-remaining-*-rejected.jsonl') if p.stat().st_size==0];assert not rejected
summary=dict(date='2026-12-08',adjudicated=361,unique_ids=361,missing_ids=0,duplicate_ids=0,new_cards=0,deferred=361,blocked=361,unresolved_conflicts=0,historical_conflicts_resolved=10,unbound_quarantine_records=8,source_files_written=0,full_closure_runs=0,clarification='逐项裁决已完成；361项保留defer并未关闭或证实史实。8条旧无绑定隔离是记录数，不能与候选数直接相加。')
(W/'single-thread-final-adjudication-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
s=json.loads((H/'rolling-state.json').read_text(encoding='utf-8-sig'));s.update(remaining_adjudications_done=361,remaining_adjudications=0,remaining_deferred=361,new_cards_this_run=0,remaining_blocked_this_run=361,next_batch_range=None,next='361项裁决已落盘，待唯一一次完整closure及最终唯一治理日志',phase='Validate',final_summary_ref='06-runtime/automation/2026-12-07-thin-context-upgrade/single-thread-final-adjudication-summary.json');(H/'rolling-state.json').write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(H/'handoff.md').write_text('''# 本轮裁决收尾
工作包：06-runtime/automation/2026-12-07-thin-context-upgrade。
状态：本目录rolling-state.json；623条apply证明与361项剩余裁决均完成。
证明：single-thread-apply-proof-summary.json；560个关闭ID均核得证明。
范围：516差集=361 deferred+149 applied+4 no_delta+2 rejected，按当前投影核定。
361项分8批完成，唯一ID361、遗漏0、重复0；均保留deferred/blocked，本轮新建卡0。
裁决与未决原因：single-thread-remaining-001-050至351-361的decisions/defer/result工件。
汇总：single-thread-final-adjudication-summary.json；待裁决0，deferred状态仍361，不虚报关闭。
历史冲突10已按后续具名证明解除，见single-thread-conflict-resolution-decisions.jsonl。
8条无绑定隔离仍blocked，既有两轮已满，不第三轮猜ID。
未读历史或来源原文，02-sources未写，不commit/push；无新空rejected。
题卡≤3KB、批≤50、命令输出≤3000token；语义逐项由Agent裁决。
下一步：仅一次scripts/run_sync_closure.py --refresh-generated --full --check-generated。
当前full closure=0；运行后记录实际结果，不因失败重复运行。
最后更新唯一06-runtime/governance/system-upgrade-log.md，报告361/新卡0/defer361/未决冲突0后停止。
''',encoding='utf-8');print(json.dumps(summary,ensure_ascii=False))
