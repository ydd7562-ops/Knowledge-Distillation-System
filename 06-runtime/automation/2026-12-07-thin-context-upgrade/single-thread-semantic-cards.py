from pathlib import Path
import json,runpy,sys
R=Path(r'F:\知识蒸馏系统\my-agent');W=R/'06-runtime/automation/2026-12-07-thin-context-upgrade';H=R/'06-runtime/automation/2026-12-04-design-history-md-intake/resolution';sel=runpy.run_path(str(R/'scripts/read_slice.py'))['selected'];a,b=map(int,sys.argv[1:3]);small=[(n,json.loads(s)) for n,s in enumerate(sel(W/'single-thread-remaining-361.jsonl',f'{a}-{b}',None),a)];ids=','.join(x['candidate_id'] for n,x in small);orig={x['candidate_id']:x for x in map(json.loads,sel(H/'original-pending-snapshot.jsonl',None,ids))};suids=set()
for x in orig.values():suids.update(x.get('payload',{}).get('semantic_unit_refs',[]))
summaries={x['semantic_unit_id']:x for x in map(json.loads,sel(R/'03-processing/2026-unknown-world-design-history-ch03-ch19/semantic-units.jsonl',None,','.join(suids)))} if suids else {}
out=[]
for n,x in small:
 o=orig[x['candidate_id']];refs=o.get('payload',{}).get('semantic_unit_refs',[]);out.append(dict(scope_record=n,candidate_id=x['candidate_id'],candidate_type=x['type'],findings=x.get('payload_findings'),summaries=[summaries.get(i,dict(semantic_unit_id=i,missing=True)) for i in refs],origin_ref=o.get('origin_ref'),source_refs=o.get('evidence_refs'),existing_match=o.get('payload',{}).get('knowledge_match')))
(W/f'single-thread-semantic-cards-{a:03d}-{b:03d}.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in out),encoding='utf-8');print(f'prepared={len(out)}; per_card_max_bytes='+str(max(len(json.dumps(x,ensure_ascii=False).encode()) for x in out)))
