from pathlib import Path
import sys,json,hashlib,subprocess,runpy,re,datetime,difflib
import yaml
R=Path(r'F:\知识蒸馏系统\my-agent')
W=R/'06-runtime/automation/2026-12-08-unit-197'
OLD=R/'06-runtime/automation/2026-12-07-thin-context-upgrade'
RES=R/'06-runtime/automation/2026-12-04-design-history-md-intake/resolution'
S=runpy.run_path(str(R/'scripts/read_slice.py'))
def dump(p,v): p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def jl(p,rows): p.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows),encoding='utf-8')
def load(p): return json.loads(p.read_text(encoding='utf-8'))
def rows(p): return [json.loads(x) for x in p.read_text(encoding='utf-8-sig').splitlines() if x.strip()]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def stamp(): return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
def scope(): return load(W/'scope.json')
cmd=sys.argv[1]
if cmd=='init':
    W.mkdir(exist_ok=True)
    inp=rows(OLD/'single-thread-remaining-361.jsonl')
    ids=[x['candidate_id'] for x in inp if x['type']=='unit' and '-U-' in x['candidate_id']]
    assert len(ids)==197 and len(set(ids))==197
    sn={x['candidate_id']:x for x in S['selected'](RES/'original-pending-snapshot.jsonl',None,','.join(ids)) for x in [json.loads(x)]}
    def key(i):
        e=sn[i]['evidence_refs'][0]; m=re.search(r'第(\d+)章',e['source_file'])
        return (int(m[1]),e['line_start'],i)
    ids.sort(key=key)
    dump(W/'scope.json',ids); jl(W/'candidate-snapshot.jsonl',[sn[i] for i in ids])
    groups={}
    for i in ids:
        for e in sn[i]['evidence_refs']:
            k=(e['source_file'],e['line_start'],e['line_end'])
            groups.setdefault(k,[]).append(i)
    dump(W/'groups.json',[dict(file=k[0],start=k[1],end=k[2],ids=v) for k,v in groups.items()])
    dump(W/'baseline.json',dict(unit_count=len(list((R/'04-knowledge/units').rglob('*.md'))),q_records=[x for x in inp if '-Q-' in x['candidate_id']],source_hashes={str(p):sha(p) for p in (R/'02-sources/2026-unknown-world-design-history-ch03-ch19').rglob('*') if p.is_file()},projection_q=[x for x in rows(R/'06-runtime/state/candidate-index.jsonl') if '-Q-' in x.get('candidate_id','')]))
    for b in range(4):
        card='\n'.join(i for i in ids[b*50:(b+1)*50])+'\n'
        assert len(card.encode())<=3072
        (W/f'batch-{b+1}-input.txt').write_text(card,encoding='utf-8')
    print('scope=197; batches=50/50/50/47; baseline saved')
elif cmd=='groups':
    gs=load(W/'groups.json')
    for n,g in enumerate(gs,1): print(n,Path(g['file']).name,f"{g['start']}-{g['end']}",','.join(x.split('-U-')[1] for x in g['ids']))
elif cmd=='read':
    n=int(sys.argv[2]); g=load(W/'groups.json')[n-1]
    line=sys.argv[3] if len(sys.argv)>3 else f"{g['start']}-{g['end']}"
    args=[str(R/'.venv/Scripts/python.exe'),str(R/'scripts/read_slice.py'),'--file',str(R/g['file']),'--lines',line,'--max-tokens','3000']
    p=subprocess.run(args,capture_output=True,text=True,encoding='utf-8',check=True)
    out=p.stdout; key=f'{n}-{line}'
    (W/f'read-{key}.txt').write_text(out,encoding='utf-8')
    with (W/'read-calls.jsonl').open('a',encoding='utf-8') as f: f.write(json.dumps(dict(group=n,lines=line,args=args,sha256=hashlib.sha256(out.encode()).hexdigest(),truncated='TRUNCATED' in out),ensure_ascii=False)+'\n')
    print(f'GROUP {n} {line} '+','.join(x.split('-U-')[1] for x in g['ids']))
    print(out)
elif cmd=='find':
    terms=sys.argv[2:]
    hits=[]
    for p in (R/'04-knowledge/units').rglob('*.md'):
        t=p.read_text(encoding='utf-8-sig')
        head=t.split('---',2)[1] if t.startswith('---') else t[:500]
        matched=[s for s in terms if s.casefold() in (str(p)+'\n'+head).casefold()]
        if matched: hits.append(dict(path=str(p),matches=matched,identity={k:v for k,v in (yaml.safe_load(head) or {}).items() if k in ['title','name_en','aliases','type','name_original','name_zh']}))
    print(json.dumps(hits,ensure_ascii=False,indent=1))
    with (W/'dedup-searches.jsonl').open('a',encoding='utf-8') as f: f.write(json.dumps(dict(at=stamp(),terms=terms,hits=hits),ensure_ascii=False)+'\n')
elif cmd=='plan':
    b=int(sys.argv[2]); ids=scope()[(b-1)*50:b*50]
    sn={x['candidate_id']:x for x in rows(W/'candidate-snapshot.jsonl')}
    gs=load(W/'groups.json'); defer=load(W/f'batch-{b}-defer.json')
    approved=[]; plans=[]; decisions=[]; duplicate=[]
    tax=yaml.safe_load((R/'01-domain/taxonomy-registry.yml').read_text(encoding='utf-8'))['types']
    render=runpy.run_path(str(R/'scripts/render_unit_plan.py'))['render_plan']
    existing=[]
    for p in (R/'04-knowledge/units').rglob('*.md'):
        fm=yaml.safe_load(p.read_text(encoding='utf-8-sig').split('---',2)[1])
        names=[fm.get(k,'') for k in ['title','name_en','name_original','name_zh']]+fm.get('aliases',[])
        existing.append((p,[re.sub(r'\s+','',str(v)).casefold() for v in names]))
    for ln in (W/f'batch-{b}-review.tsv').read_text(encoding='utf-8').splitlines():
        slug,gn,zh,en,ty,sub,desc,limit=ln.split('\t'); i='DH20261204-U-'+slug
        assert i in ids and ty in tax and (not sub or sub in tax[ty]['sub_types'])
        g=gs[int(gn)-1]; assert i in g['ids']
        e=next(x for x in sn[i]['evidence_refs'] if x['source_file']==g['file'] and x['line_start']==g['start'])
        evs=[e]
        extra_file=W/f'batch-{b}-extra-evidence.json'
        extra_groups=load(extra_file).get(slug,[]) if extra_file.exists() else []
        for eg in extra_groups:
            gg=gs[eg-1]
            ee=next(z for x in sn.values() for z in x['evidence_refs'] if z['source_file']==gg['file'] and z['line_start']==gg['start'] and z['line_end']==gg['end'])
            assert ee['source_file']==e['source_file']
            evs.append(ee)
        raw=''.join(''.join(S['selected'](R/z['source_file'],f"{z['line_start']}-{z['line_end']}",None)) for z in evs)
        compact=re.sub(r'\s+','',raw)
        name_ok=re.sub(r'\s+','',en) in compact
        fragments_file=W/f'batch-{b}-name-fragments.json'
        fragments=load(fragments_file).get(slug,[]) if fragments_file.exists() else []
        if fragments:
            assert ' '.join(fragments)==en
            positions=[compact.find(re.sub(r'\s+','',f)) for f in fragments]
            name_ok=all(p>=0 for p in positions) and positions==sorted(positions)
        assert name_ok, (i,'English name not verbatim in source')
        norms=[re.sub(r'\s+','',v).casefold() for v in [zh,en,zh+'（'+en+'）']]
        hits=[str(p) for p,names in existing if set(norms)&set(names)]
        assert not hits, (i,'duplicate requires semantic adjudication',hits)
        assert not any(x['name_en'].casefold()==en.casefold() for x in approved)
        fm=dict(title=zh+'（'+en+'）',name_en=en,type=ty)
        if sub: fm['sub_type']=sub
        ch=re.search(r'第(\d+)章',e['source_file'])[1]
        citation=f'作者及中文版出版项未确认。《世界设计史：第{ch}章》。用户提供Markdown章节，出版地、出版者、出版年未确认。2026年12月8日来源复核。'
        fm['sources']=[dict(citation=citation,location='；'.join(f"MD第{z['line_start']}—{z['line_end']}行 / {z['block_id']} / {z['semantic_unit_id']}" for z in evs),evidence_ref=dict(doc_id='2026-unknown-world-design-history-ch03-ch19',source_file=e['source_file'],chapter_id='ch'+ch.zfill(2),line_start=min(z['line_start'] for z in evs),line_end=max(z['line_end'] for z in evs)))]
        fm.update(translation_note='英文名称逐字取自绑定MD原文；不从候选slug补名。'+limit,tags=['世界设计史','来源支持'],created='2026-12-08',updated='2026-12-08',confidence='medium',consensus='tentative',source_count=1,last_verified='2026-12-08',review_due='2027-03-08',version=1,evidence_status='source_backed')
        sections=[('描述',desc),('证据与限制',limit+'\n\n仅由所列章节支持，未完成独立来源核验。last_verified记录本次原文复核日期，不表示外部验证；原作、原书版面及未列出的生平、书目信息均未补写。'),('参考文献',citation+f"\n\n证据定位：{e['source_file']}，第{e['line_start']}—{e['line_end']}行。\n候选：{i}。本轮判定与原文读取记录见工作包2026-12-08-unit-197。")]
        plan=render(i,'04-knowledge/units/'+tax[ty]['directory']+'/'+slug+'.md',fm,sections)
        assert not (R/plan['path']).exists()
        plans.append(plan); approved.append(dict(candidate_id=i,name_en=en,type=ty,knowledge_match=dict(status='novel',target_refs=[]),evidence_refs=evs,source_sha256=sha(R/e['source_file']),read_calls=[x for x in rows(W/'read-calls.jsonl') if x['group'] in [int(gn)]+extra_groups],reason=desc+' '+limit))
    amap={x['candidate_id']:x for x in approved}
    assert set(amap)|{'DH20261204-U-'+k for k in defer}==set(ids)
    assert not set(amap)&{'DH20261204-U-'+k for k in defer}
    for i in ids:
        if i in amap: decisions.append(dict(candidate_id=i,status='approved',reason=amap[i]['reason'],evidence_refs=amap[i]['evidence_refs'],knowledge_match=amap[i]['knowledge_match']))
        else: decisions.append(dict(candidate_id=i,status='needs_evidence',reason=defer[i.split('-U-')[1]],evidence_refs=sn[i]['evidence_refs'],knowledge_match=dict(status='undetermined',target_refs=[])))
    jl(W/f'batch-{b}-approved.jsonl',approved); jl(W/f'batch-{b}-decisions.jsonl',decisions); jl(W/f'batch-{b}-exact-plan.jsonl',plans)
    diff=''.join(''.join(difflib.unified_diff([],p['content'].splitlines(True),fromfile='/dev/null',tofile=p['path'])) for p in plans)
    (W/f'batch-{b}-dry-run.diff').write_text(diff,encoding='utf-8')
    dump(W/f'batch-{b}-dry-run.json',dict(batch=b,processed=len(ids),creates=len(plans),deferred=len(defer),duplicate_hits=len(duplicate),plan_sha256=sha(W/f'batch-{b}-exact-plan.jsonl'),diff_sha256=sha(W/f'batch-{b}-dry-run.diff'),expected_absent=True,source_hashes={str(R/e['source_file']):sha(R/e['source_file']) for i in ids for e in sn[i]['evidence_refs']}))
    print(f'batch={b}; processed={len(ids)}; create={len(plans)}; defer={len(defer)}; dry-run diff saved; no KU writes')
elif cmd=='apply':
    b=int(sys.argv[2]); dry=load(W/f'batch-{b}-dry-run.json'); plans=rows(W/f'batch-{b}-exact-plan.jsonl'); ds=rows(W/f'batch-{b}-decisions.jsonl')
    assert sha(W/f'batch-{b}-exact-plan.jsonl')==dry['plan_sha256'] and sha(W/f'batch-{b}-dry-run.diff')==dry['diff_sha256']
    assert not (W/f'batch-{b}-result.json').exists()
    for p,h in dry['source_hashes'].items(): assert sha(Path(p))==h
    for p in plans:
        assert not (R/p['path']).exists() and hashlib.sha256(p['content'].encode()).hexdigest()==p['content_sha256']
        f=yaml.safe_load(p['content'].split('---',2)[1]); assert f['confidence']=='medium' and f['consensus']=='tentative' and f['evidence_status']=='source_backed' and f['source_count']==len(f['sources'])==1
    # Validate every proposed transition in memory before any unit write.
    sys.path.insert(0,str(R/'scripts')); import build_discovery_index as discovery
    projected,manifest=discovery.build(R); current={x['candidate_id']:x for x in projected}; trans=[]
    for d in ds:
        i=d['candidate_id']; assert '-U-' in i and current[i]['state']=='deferred'
        now=stamp(); decision=dict(status='approved' if d['status']=='approved' else 'deferred',reason=d['reason'],decided_by='agent:codex',decided_at=now)
        t=dict(candidate_id=i,expected_state='deferred',state='approved' if d['status']=='approved' else 'needs_evidence',decision=decision,updated_at=now,payload_patch=dict(knowledge_match=d['knowledge_match'],unit197_review_ref=str(W/f'batch-{b}-decisions.jsonl')),evidence_refs_add=d['evidence_refs'])
        v,issues,_=discovery.apply_candidate_transition(current[i],t); assert not issues,issues
        trans.append(t)
        if d['status']=='approved':
            p=next(x for x in plans if x['candidate_id']==i)
            t2=dict(candidate_id=i,expected_state='approved',state='applied',decision=decision,updated_at=stamp(),target_ref=p['path'])
            _,issues,_=discovery.apply_candidate_transition(v,t2); assert not issues,issues
            trans.append(t2)
    written=[]
    try:
        for p in plans:
            target=R/p['path']; target.parent.mkdir(exist_ok=True)
            with target.open('x',encoding='utf-8',newline='\n') as f: f.write(p['content'])
            written.append(target)
        for p in plans: assert sha(R/p['path'])==p['content_sha256']
        ledger=W/'candidate-decision-ledger.jsonl'; prev=ledger.read_bytes() if ledger.exists() else b''
        tmp=W/'candidate-decisions.pending'; tmp.write_bytes(prev+''.join(json.dumps(t,ensure_ascii=False)+'\n' for t in trans).encode()); tmp.replace(ledger)
    except BaseException:
        for p in written: p.unlink()
        raise
    result=dict(batch=b,processed=len(ds),created=len(plans),deferred=len(ds)-len(plans),duplicate_hits=0,merged=0,applied=[dict(candidate_id=p['candidate_id'],path=str(R/p['path']),sha256=p['content_sha256']) for p in plans],transitions=len(trans),status='applied_verified')
    dump(W/f'batch-{b}-result.json',result)
    totals=[load(W/f'batch-{n}-result.json') for n in range(1,b+1)]
    state=load(RES/'rolling-state.json'); state['unit197_run']=dict(work_package=str(W),completed_batches=b,processed=sum(x['processed'] for x in totals),created=sum(x['created'] for x in totals),needs_evidence=sum(x['deferred'] for x in totals),merged=0,next_batch=b+1 if b<4 else None,closure_runs=0)
    dump(RES/'rolling-state.json',state)
    lines=['# 197项unit原文补证建卡',f'工作包：{W}',f'已落盘批次：{b}/4；累计处理：{state["unit197_run"]["processed"]}/197。',f'新卡：{state["unit197_run"]["created"]}；needs_evidence：{state["unit197_run"]["needs_evidence"]}；合并：0。','仅处理-U-；164项-Q-未修改；02-sources只读。','新卡统一medium / tentative / source_backed；单一来源。','各批approved、decisions、exact-plan、dry-run.diff和result均在工作包。','原文切片调用与哈希：read-calls.jsonl；查重：dedup-searches.jsonl。',f'下一批入口：{W / ("batch-"+str(b+1)+"-input.txt")}。' if b<4 else '197项完成；下一步仅运行一次指定full closure并追加系统日志。','恢复只读本handoff；必要当前批片段在工作包，不重读已验收原文或全量账本。','尚未commit/push；尚未运行本轮closure。']
    (RES/'handoff.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps({k:result[k] for k in ['batch','processed','created','deferred','duplicate_hits','merged','status']},ensure_ascii=False))
elif cmd=='verify':
    base=load(W/'baseline.json'); ids=scope(); ds=[d for b in range(1,5) for d in rows(W/f'batch-{b}-decisions.jsonl')]
    results=[load(W/f'batch-{b}-result.json') for b in range(1,5)]
    assert len(ds)==len({d['candidate_id'] for d in ds})==197 and {d['candidate_id'] for d in ds}==set(ids)
    created=[p for b in range(1,5) for p in rows(W/f'batch-{b}-exact-plan.jsonl')]
    tax=yaml.safe_load((R/'01-domain/taxonomy-registry.yml').read_text(encoding='utf-8'))['types']; issues=[]
    required={'title','name_en','type','sources','created','updated','confidence','consensus','source_count','last_verified','review_due','version'}
    for p in created:
        path=R/p['path']; assert sha(path)==p['content_sha256']
        text=path.read_text(encoding='utf-8'); fm=yaml.safe_load(text.split('---',2)[1])
        assert required<=set(fm) and fm['type'] in tax and path.parent.name==tax[fm['type']]['directory']
        assert fm.get('sub_type') in tax[fm['type']]['sub_types'] if tax[fm['type']]['sub_types'] else 'sub_type' not in fm
        assert (fm['confidence'],fm['consensus'],fm['evidence_status'])==('medium','tentative','source_backed')
        assert fm['source_count']==len(fm['sources'])==1
        for s in fm['sources']:
            er=s['evidence_ref']; assert (R/er['source_file']).is_file() and (R/'02-sources'/er['doc_id']).is_dir()
            assert er['line_start']>=1 and er['line_end']>=er['line_start']
    hashes_unchanged=all(Path(p).is_file() and sha(Path(p))==h for p,h in base['source_hashes'].items()); assert hashes_unchanged
    source_manifest=load(R/'03-processing/2026-unknown-world-design-history-ch03-ch19/manifest.json')
    drift=[a['path'] for a in source_manifest['source_assets'] if 'sha256:'+hashlib.sha256((R/a['path']).read_bytes().replace(b'\r\n',b'\n')).hexdigest()!=a['sha256']]
    assert not drift,drift
    sys.path.insert(0,str(R/'scripts')); import build_discovery_index as discovery
    proj,manifest=discovery.build(R); cur={x['candidate_id']:x for x in proj}
    for d in ds: assert cur[d['candidate_id']]['state']==('applied' if d['status']=='approved' else 'needs_evidence')
    qfields=['state','decision','target_ref','updated_at','lifecycle_class']
    q_drift=[x['candidate_id'] for x in base['projection_q'] if any(x.get(k)!=cur[x['candidate_id']].get(k) for k in qfields)]; assert not q_drift,q_drift
    remain=rows(OLD/'single-thread-remaining-361.jsonl'); assert [x for x in remain if '-Q-' in x['candidate_id']]==base['q_records']
    trans=rows(W/'candidate-decision-ledger.jsonl'); assert all('-U-' in t['candidate_id'] and t['candidate_id'] in ids for t in trans)
    unit_count=len(list((R/'04-knowledge/units').rglob('*.md'))); assert unit_count==base['unit_count']+len(created)
    suspected=[]
    newpaths={str(R/p['path']) for p in created}
    older=[]
    for existing in (R/'04-knowledge/units').rglob('*.md'):
        if str(existing) in newpaths: continue
        old=yaml.safe_load(existing.read_text(encoding='utf-8-sig').split('---',2)[1])
        names=[str(old.get(k,'')) for k in ['title','name_en','name_original','name_zh']]+[str(v) for v in old.get('aliases',[])]
        older.append((existing,old,names))
    for p in created:
        fm=yaml.safe_load(p['content'].split('---',2)[1]); zh=fm['title'].split('（',1)[0]; en=fm['name_en']
        for existing,old,names in older:
            if any((zh and zh in n) or (len(en)>3 and en.casefold()==n.casefold()) for n in names): suspected.append(dict(candidate_id=p['candidate_id'],existing=str(existing),identity={k:old.get(k) for k in ['title','name_en','type']}))
    git=subprocess.run(['git','-C',str(R),'rev-list','--left-right','--count','origin/main...HEAD'],capture_output=True,text=True,check=True).stdout.strip()
    known_exclusions={('DH20261204-U-dada',str(R/'04-knowledge/units/persons/dadabhai-naoroji.md'))}
    unexplained=[s for s in suspected if (s['candidate_id'],s['existing']) not in known_exclusions]
    assert not unexplained,unexplained
    output=dict(processed=197,created=len(created),needs_evidence=197-len(created),merged=0,confirmed_duplicates=0,baseline_units=base['unit_count'],current_units=unit_count,new_card_fields_and_sources_pass=True,new_card_initial_status='medium / tentative / source_backed',source_files_unchanged=len(base['source_hashes']),processing_source_fingerprints_pass=True,q_scope_preserved=len(base['q_records']),q_projection_states_preserved=len(base['projection_q']),new_transition_count=len(trans),projection_issues=manifest.get('issues',[]),reviewed_duplicate_exclusions=suspected,unresolved_duplicate_suspects=unexplained,git_behind_ahead=git,closure_runs=load(W/'full-closure-result.json')['runs'] if (W/'full-closure-result.json').exists() else 0)
    dump(W/'acceptance.json',output)
    print(json.dumps(output,ensure_ascii=False,indent=1))
elif cmd=='finalize':
    accept=load(W/'acceptance.json'); closure=load(W/'full-closure-result.json'); assert closure['runs']==accept['closure_runs']==1
    assert accept['processed']==197 and accept['created']==120 and accept['needs_evidence']==77 and not accept['projection_issues']
    unresolved=[d for b in range(1,5) for d in rows(W/f'batch-{b}-decisions.jsonl') if d['status']=='needs_evidence']
    jl(W/'needs-evidence-77.jsonl',unresolved)
    summary=dict(scope='197 unit candidates from 361 remaining; 164 evidence candidates untouched',processed=197,new_units=120,needs_evidence=77,merged=0,confirmed_duplicates=0,closure=closure,acceptance=str(W/'acceptance.json'),unresolved=str(W/'needs-evidence-77.jsonl'),git_behind=2,git_ahead=17,commit_push=False)
    dump(W/'summary.json',summary)
    artifact_paths=[p for p in W.iterdir() if p.is_file() and p.name not in ['manifest.json','baseline.json']]
    dump(W/'manifest.json',dict(kind='existing-source-unit-resolution',source_processing_package=str(R/'03-processing/2026-unknown-world-design-history-ch03-ch19'),source_processing_profile='compact-v4',scope_count=197,scope_type='unit',excluded_evidence_candidates=164,semantic_acceptance=dict(reviewer='agent:codex',boundary='逐候选依据MD指定行号及必要续接片段判断身份、名称与对象边界；不是对17章全文的新一轮覆盖声明，不接纳未观察原图细节，不代表独立来源核验。',reviewed_candidates=197,created=120,needs_evidence=77),baseline=str(W/'baseline.json'),baseline_sha256=sha(W/'baseline.json'),read_proof=str(W/'read-calls.jsonl'),outputs={p.name:sha(p) for p in artifact_paths},status='complete_with_needs_evidence',closure_status='passed' if closure['exit_code']==0 else 'failed'))
    log=R/'06-runtime/governance/system-upgrade-log.md'; marker='## 2026-12-08 · 197项unit原文补证与正式建卡'
    text=log.read_text(encoding='utf-8'); assert marker not in text,'Do not append duplicate log entry'
    entry='\n'+marker+'\n\n'
    entry+='- 范围：361项剩余候选中仅197项-U-，按50/50/50/47四批逐项裁决；164项-Q-不建卡、不修改状态。\n'
    entry+='- 结果：新建120张KU，needs_evidence并保留开放77项，查重确认重复0、合并0。库中KU由748增至868。子串近似命中逐一排除，未为凑数创建重复对象。\n'
    entry+='- 状态：120张新卡统一confidence: medium / consensus: tentative / evidence_status: source_backed；source_count均为1。英文或原语言名称来自MD切片，连写与跨版续接的处理单列说明，未由slug补名。单源未晋级。\n'
    entry+='- 流程：每批approved candidate set → render_plan exact apply plan → dry-run.diff →预检→写卡→哈希复验；共317条仅-U-生命周期转换。原文切片、逐项decision、查重和写入哈希均保存在工作包。\n'
    entry+=f'- 验收证据：{W}；acceptance.json证实197唯一ID无遗漏、120卡字段/类型/真实来源与跨度通过、343来源文件未变、17资产版本指纹匹配、164项-Q-清单和178条-Q-投影状态均保留，投影issues=0。\n'
    entry+=f'- 完整closure仅运行1次：指定run_sync_closure.py --refresh-generated --full --check-generated，退出码{closure["exit_code"]}；{closure["failure"]}。详细证据见full-closure.log与full-closure-result.json；未重跑，不声称后续未执行步骤通过。\n'
    entry+='- Git：相对本地origin/main落后2、领先17，不满足0/0；未fetch/pull、未commit/push、未自行同步远端。\n'
    entry+='- 未解决项：needs-evidence-77.jsonl逐项列明姓名拼写、英文名、别名、版本、对象边界及矛盾缺口；原图或独立资料未核者继续保留。新增卡未回填的层级归属属于研究债务，不虚构关系或多来源互证。\n'
    entry+='- 内容审计边界：147条发现中本轮涉及13条（12张work省略sub_type、L.H.O.O.Q.原题的双语格式1条）；taxonomy-registry.yml的work.sub_types为空，故不填空值、不发明子类；字母作品名不虚构中文译名。见audit-findings-review.json，未声称全库审计零发现。\n'
    with log.open('a',encoding='utf-8',newline='\n') as f: f.write(entry)
    state=load(RES/'rolling-state.json')
    old={k:v for k,v in state.items() if k!='unit197_run'}
    dump(W/'prior-run-rolling-state.json',old)
    state['unit197_run'].update(closure_runs=1,closure_exit_code=closure['exit_code'],closure_result_ref=str(W/'full-closure-result.json'),status='complete_with_needs_evidence',acceptance_ref=str(W/'acceptance.json'),summary_ref=str(W/'summary.json'),q_untouched=164,remaining_open_in_original_361=241)
    state['phase']='Unit197CompleteWithNeedsEvidence'; state['current_scope_status']='unit197_processed_120_created_77_needs_evidence_q164_untouched'; state['next']='197项unit已全部处理；77项needs_evidence待具名补证，不自动复跑；本轮closure仅1次，结果见unit197_run。'; state['historical_counter_note']='unit197_run为本轮权威统计；其他旧计数保留为上轮历史，快照见'+str(W/'prior-run-rolling-state.json')
    dump(RES/'rolling-state.json',state)
    handoff=['# 197项unit处理完成',f'工作包：{W}','范围：197项-U-，四批50/50/50/47；164项-Q-未改状态。','结果：新卡120；needs_evidence77；重复确认0；合并0；KU748→868。','新卡：medium / tentative / source_backed；source_count=1。','每批approved、decisions、exact-plan、dry-run.diff、result均已落盘。','原文切片：read-calls.jsonl；逐项缺口：needs-evidence-77.jsonl。','验收：acceptance.json；343来源未改；178条Q投影状态未变。','投影生命周期校验issues=0；所有120卡内容哈希匹配。',f'本轮full closure仅1次；exit={closure["exit_code"]}；见full-closure-result.json。','Git相对本地origin/main落后2/领先17，未同步、未commit/push。','系统日志已追加1条；summary.json和manifest.json为本轮总结。','下一步仅补77项所列证据；不自动重跑closure或反复打分。','恢复只读本handoff；禁止重读已验收原文或全量账本。']
    (RES/'handoff.md').write_text('\n'.join(handoff)+'\n',encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=False,indent=1))
