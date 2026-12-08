from pathlib import Path
import json,runpy,sys
R=Path(r'F:\知识蒸馏系统\my-agent');W=R/'06-runtime/automation/2026-12-07-thin-context-upgrade';H=R/'06-runtime/automation/2026-12-04-design-history-md-intake/resolution';sel=runpy.run_path(str(R/'scripts/read_slice.py'))['selected'];a,b=map(int,sys.argv[1:3]);decisions=json.loads(Path(sys.argv[3][1:]).read_text(encoding='utf-8-sig')) if sys.argv[3].startswith('@') else json.loads(sys.argv[3]);rows=[]
for n,line in enumerate(sel(W/'single-thread-remaining-361.jsonl',f'{a}-{b}',None),a):
 x=json.loads(line);d=decisions.get(str(n),decisions.get('default'));assert d
 rows.append(dict(candidate_id=x['candidate_id'],scope_record=n,verdict=d['verdict'],status=d['status'],rounds=2,reason=d['reason'],unresolved_findings=x.get('payload_findings'),basis_ref=f'single-thread-remaining-361.jsonl#L{n}',source_changed=False,new_card=False,counter_effect=0))
for row in rows:
 if (W/f'single-thread-semantic-cards-{a:03d}-{b:03d}.jsonl').exists(): row['semantic_review_ref']=f'single-thread-semantic-cards-{a:03d}-{b:03d}.jsonl#L{row["scope_record"]-a+1}'
prefix=f'single-thread-remaining-{a:03d}-{b:03d}'
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def jl(p,x):
 if x:p.write_text(''.join(json.dumps(v,ensure_ascii=False)+'\n' for v in x),encoding='utf-8')
jl(W/(prefix+'-decisions.jsonl'),rows);jl(W/(prefix+'-defer.jsonl'),[x for x in rows if x['verdict']=='deferred']);jl(W/(prefix+'-rejected.jsonl'),[x for x in rows if x['verdict']=='rejected'])
from collections import Counter
stats=dict(records=len(rows),counts=dict(Counter(x['verdict'] for x in rows)),blocked=sum(x['status']=='blocked' for x in rows),new_cards=0,remaining_adjudications=361-b,remaining_deferred_counter=361,full_closure_runs=0);j(W/(prefix+'-result.json'),stats)
s=json.loads((H/'rolling-state.json').read_text(encoding='utf-8-sig'));s.update(latest_batch=prefix,remaining_adjudications_done=b,remaining_adjudications=361-b,next_batch_range=dict(kind='remaining_adjudication',start=b+1,end=min(b+50,361)),next=f'从工作包single-thread-remaining-361.jsonl第{b+1}–{min(b+50,361)}条领取；已裁决defer不冒充关闭，361滚动deferred保留',full_closure_runs=0);j(H/'rolling-state.json',s)
(H/'handoff.md').write_text(f'''# 单线程恢复入口
目标：361项剩余候选逐项裁决；623条apply证明已完成，不commit/push。
工作包：06-runtime/automation/2026-12-07-thin-context-upgrade。
状态：同目录rolling-state.json；361为deferred状态计数，另记待裁决数。
证明汇总：single-thread-apply-proof-summary.json；560个关闭ID均有证明。
历史冲突10已处理：single-thread-conflict-resolution-decisions.jsonl；8无绑定旧隔离blocked，禁止第三轮。
范围：516差集=361 deferred+149 applied+4 no_delta+2 rejected，已逐批核当前candidate-index。
当前清单：single-thread-remaining-361.jsonl；164 evidence+197 unit。
已裁决当前清单1–{b}；最新批{prefix}，decisions/defer/result均已落盘。
下一批：single-thread-remaining-361.jsonl第{b+1}–{min(b+50,361)}条；按ID切original-pending-snapshot及必要摘要，不读原文。
本轮待裁决{361-b}；defer保留未证缺口，不当作事实已解决或候选已关闭。
每批≤50、题卡≤3KB、命令≤3000token；最多2轮，第3轮blocked进defer。
只读点名切片；不读历史/原文/全量账本；02-sources只读；不生成空rejected。
每3批handoff自检；逐批落盘报5行后自动继续；本轮新建卡0。
full closure=0；全部裁决完成才运行scripts/run_sync_closure.py --refresh-generated --full --check-generated，最终更新唯一06-runtime/governance/system-upgrade-log.md。
''',encoding='utf-8');print(json.dumps(stats,ensure_ascii=False))
