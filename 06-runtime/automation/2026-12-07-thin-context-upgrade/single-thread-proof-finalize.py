from pathlib import Path
import json,sys
R=Path(r'F:\知识蒸馏系统\my-agent'); W=R/'06-runtime/automation/2026-12-07-thin-context-upgrade'; H=R/'06-runtime/automation/2026-12-04-design-history-md-intake/resolution'
def j(p,x): p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def jl(p,x):
 if x: p.write_text(''.join(json.dumps(v,ensure_ascii=False)+'\n' for v in x),encoding='utf-8')
a,b=map(int,sys.argv[1:3]); num=(a-1)//50+1; pre=f'single-thread-apply-proof-{num:03d}'
facts=[json.loads(s) for s in (W/f'single-thread-proof-facts-{a:04d}-{b:04d}.jsonl').read_text(encoding='utf-8').splitlines()]
assign=json.loads(sys.argv[3]); out=[]
for x in facts:
 verdict=assign[str(x['record'])] if str(x['record']) in assign else assign.get('default')
 assert verdict
 if verdict=='applied_verified': assert x['verdict']=='approved' and x['ledger_state']=='applied' and x.get('exists') and x.get('title') and x.get('source_refs')
 if verdict=='rejected_verified': assert x['verdict']=='rejected' and x['ledger_state']=='rejected'
 if verdict=='deferred_retained': assert x['verdict']=='deferred'
 out.append(dict(candidate_id=x['id'],record=x['record'],verdict=x['verdict'],status=verdict,rounds=2,decision_ref=x['decision_ref'],target_ref=x.get('target'),target_sha256=x.get('sha256'),reason=x['reason'],proof_facts_ref=f'single-thread-proof-facts-{a:04d}-{b:04d}.jsonl',counter_effect=0))
jl(W/(pre+'-decisions.jsonl'),out); defer=[x for x in out if x['status'] in ('deferred_retained','blocked')]; jl(W/(pre+'-defer.jsonl'),defer)
from collections import Counter
counts=dict(Counter(x['status'] for x in out)); j(W/(pre+'-result.json'),dict(records=len(out),counts=counts,new_cards=0,remaining_deferred_counter=361,counter_effect=0,full_closure_runs=0))
s=json.loads((H/'rolling-state.json').read_text(encoding='utf-8-sig')); s.update(latest_batch=pre,apply_proof_records_checked=b,current_scope_status='623_proof_records_independent_of_361_rolling_counter',next_batch_range=dict(kind='apply_proof_check',start=b+1,end=min(b+50,623)),next=f'核验single-thread-current-results.jsonl第{b+1}–{min(b+50,623)}条；623证明队列与361滚动计数分别统计',closure_script=str(R/'scripts/run_sync_closure.py'),active_batch=None,full_closure_runs=0); j(H/'rolling-state.json',s)
(H/'handoff.md').write_text(f'''# 单线程恢复入口
目标：完成623条apply证明核验，再完成剩余候选；不commit/push。
工作包：06-runtime/automation/2026-12-07-thin-context-upgrade。
状态：同目录rolling-state.json；remaining_deferred=361为独立滚动计数。
623是single-thread-current-results.jsonl证明队列，不据其推导361。
已核验：记录1–{b}；最新批{pre}，逐条裁决及事实均在工作包。
下一批：single-thread-current-results.jsonl第{b+1}–{min(b+50,623)}条，沿decision_ref切片。
第一批更正：47条旧deferred保留，不属于新增blocked；3条no_delta当前卡证明符合。
冲突：single-thread-conflicted.jsonl；无绑定隔离：single-thread-reconciliation-*-defer.jsonl。
当前候选定位：本目录original-pending-snapshot.jsonl减工作包candidate-decision-ledger.jsonl的已裁决ID；仅脚本差集。
每批≤50，题卡≤3KB，命令≤3000token；最多2轮，第3轮blocked进defer。
只读点名切片；不读历史/原文/全量账本；02-sources只读；不生成空rejected。
每3批handoff自检；每批落盘并报5行后自动继续。
closure入口：scripts/run_sync_closure.py；全部完成前禁止运行。
full closure=0；最后一次--refresh-generated --full --check-generated，更新唯一06-runtime/governance/system-upgrade-log.md。
''',encoding='utf-8')
print(json.dumps(dict(batch=pre,records=len(out),counts=counts,new_cards=0,remaining_counter=361,closure=0),ensure_ascii=False))
