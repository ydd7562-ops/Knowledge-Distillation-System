from pathlib import Path
from collections import Counter
import json
R=Path(r'F:\知识蒸馏系统\my-agent');W=R/'06-runtime/automation/2026-12-07-thin-context-upgrade';H=R/'06-runtime/automation/2026-12-04-design-history-md-intake/resolution'
f=[]
for a in range(1,517,50):
 b=min(a+49,516);f.extend(json.loads(x) for x in (W/f'single-thread-scope-facts-{a:04d}-{b:04d}.jsonl').read_text(encoding='utf-8').splitlines())
active=[x for x in f if x['projection_state']=='deferred'];assert len(active)==361
(W/'single-thread-remaining-361.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in active),encoding='utf-8')
stats=dict(scoped_difference=516,remaining_deferred=len(active),prior_closed=dict(Counter(x['projection_state'] for x in f if x['projection_state']!='deferred')),remaining_types=dict(Counter(x['type'] for x in active)))
(W/'single-thread-scope-resolution.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=H/'rolling-state.json';s=json.loads(p.read_text(encoding='utf-8-sig'));s.update(current_scope_status='exact_361_verified_against_current_projection',remaining_scope_ref='06-runtime/automation/2026-12-07-thin-context-upgrade/single-thread-remaining-361.jsonl',unexplained_counter_difference=0,next_batch_range=dict(kind='remaining_adjudication',start=1,end=50),next='从工作包single-thread-remaining-361.jsonl第1–50条领取，按完整ID切原快照及必要语义摘要，禁止原文',remaining_adjudications_done=0);p.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=H/'handoff.md';lines=p.read_text(encoding='utf-8').splitlines();lines=[('已核范围：516差集=361 deferred+149 applied+4 no_delta+2 rejected；详见工作包single-thread-scope-resolution.json。' if l.startswith('用户指定快照') else '当前361项清单：工作包single-thread-remaining-361.jsonl；由每批≤50个ID核当前候选投影生成。' if l.startswith('差集：') else '下一批：single-thread-remaining-361.jsonl第1–50条；按完整ID切原快照及必要语义摘要，不读原文。' if l.startswith('下一批：') else l) for l in lines];p.write_text('\n'.join(lines)+'\n',encoding='utf-8');print(json.dumps(stats,ensure_ascii=False))
