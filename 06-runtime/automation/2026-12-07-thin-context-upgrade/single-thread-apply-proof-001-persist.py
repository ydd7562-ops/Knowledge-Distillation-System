from pathlib import Path
import json, runpy
R=Path(r'F:\知识蒸馏系统\my-agent')
W=R/'06-runtime/automation/2026-12-07-thin-context-upgrade'
H=R/'06-runtime/automation/2026-12-04-design-history-md-intake/resolution'
sel=runpy.run_path(str(R/'scripts/read_slice.py'))['selected']
rows=[json.loads(s) for s in sel(W/'single-thread-current-results.jsonl','1-50',None)]
verified={'DH20261204-Q-C03-B04':'04-knowledge/units/works/aeolipile.md#L39-L49','DH20261204-Q-C04-B12':'04-knowledge/units/terms/carolingian-minuscule.md#L59-L64','DH20261204-Q-C05-B05':'04-knowledge/units/procedures/papermaking.md#L49-L54;04-knowledge/units/publications/diamond-sutra-868.md#L43-L54'}
out=[]
for n,row in enumerate(rows,1):
    ref=row['decision_ref']; fn,ln=ref.split('#L')
    old=json.loads(next(sel(W/fn,ln,None)))
    assert old['verdict']==row['verdict']
    assert row['candidate_id'].split('-Q-')[-1] in json.dumps(old,ensure_ascii=False) or old['id']==row['candidate_id']
    ok=row['candidate_id'] in verified
    out.append(dict(candidate_id=row['candidate_id'],record=n,verdict='no_delta' if ok else 'deferred',status='current_card_proof_verified_scope_pending' if ok else 'blocked',rounds=2,decision_ref=ref,reason='已人工核当前卡切片，旧疑点未进入确认范围；无需新写回。' if ok else old['reason'],proof_ref=verified.get(row['candidate_id']),scope_status='pending_exact_361_candidate_manifest',queue_removed=False))
def writej(p,obj): p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def writel(p,items):
    if items: p.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in items),encoding='utf-8')
prefix='single-thread-apply-proof-001'
writel(W/(prefix+'-decisions.jsonl'),out)
writel(W/(prefix+'-defer.jsonl'),[x for x in out if x['status']=='blocked'])
writej(W/(prefix+'-result.json'),dict(records=50,no_delta_proof_verified=3,blocked_defer=47,new_cards=0,queue_removed=0,scope_pending=True,full_closure_runs=0))
s=json.loads((H/'rolling-state.json').read_text(encoding='utf-8-sig'))
s.update(active_batch=None,latest_batch=prefix,apply_proof_records_checked=50,apply_proof_no_delta_verified=3,apply_proof_blocked=47,current_scope_status='missing_exact_361_manifest_reference',next_batch_range=dict(kind='apply_proof_check',start=51,end=100),next='核验single-thread-current-results.jsonl第51–100条；等待当前361项清单及closure入口路径；不扣减基线',full_closure_runs=0)
writej(H/'rolling-state.json',s)
(H/'handoff.md').write_text('''# 单线程恢复入口
目标：完成剩余361项；不读历史/原文/全量账本，不commit/push。
工作包：06-runtime/automation/2026-12-07-thin-context-upgrade。
状态：同目录rolling-state.json；361基线未扣减。
去重基线：633唯一ID，一致623，冲突10，另8条无绑定隔离。
本轮完成：apply_proof_check记录1–50；3条当前卡证明符合no_delta，47条blocked进defer。
结果：工作包single-thread-apply-proof-001-result.json。
裁决：工作包single-thread-apply-proof-001-decisions.jsonl；隔离同前缀-defer.jsonl。
下一批：single-thread-current-results.jsonl第51–100条；逐条沿decision_ref切片。
缺口：入口未指明当前361项候选清单及closure脚本路径，已向用户询问。
未获得范围清单前，不将旧623条等同当前361条，不扣减候选。
每批≤50、题卡≤3KB、命令≤3000token；最多2轮，第三轮blocked。
每3批自检；不生成空rejected；02-sources只读。
full closure=0；全部裁决完成才一次--refresh-generated --full --check-generated。
最终仅更新06-runtime/governance/system-upgrade-log.md。
''',encoding='utf-8')
print(json.dumps(dict(batch=prefix,checked=50,verified_no_delta=3,defer=47,remaining_baseline=361,new_cards=0,closure=0),ensure_ascii=False))
