# 《世界设计史》补充材料交接

4 份 Markdown 全文共 271 行，分为 26 个连续切片。20 张 JPEG 逐张目视核对，均为目录裁片。新建 27 张知识卡，复用目标 12 个，2 项潜在重复、9 项待证，另有 5 个切片无候选。写回前后逐张核对既有 951 张卡的哈希，其中 83 张来自第20—37章发布批次。12 个复用对象均出自更早批次。

[审读范围及新增清单](summary.md) · [逐卡证据和写回哈希](apply-result.json) · [图像审读](image-review.jsonl) · [候选裁决](new-card-audit.jsonl)

## 待证和潜在重复

- **李砚祖** · needs_evidence · 现有材料支持其为该主编序署名作者及观点归属；需补独立的任职、著作或学术贡献材料，才建完整人物卡。
- **中国工业设计协会** · needs_evidence · 序文一句话给出旧名、新名和成立线索，缺少改名时间、组织档案和明确职能，沿革有待补证。
- **准设计** · needs_evidence · 仅见马格林对这个词的批评；缺少术语来源和其他作者的使用语境，先作为d／D区分的上下文。
- **约翰·赫斯克特最早纳入武器设计的判断** · needs_evidence · 只有马格林的优先性主张，需定位赫斯克特的有关原版页及更早设计史文本。
- **国际平面设计协会的设计史参考书目** · needs_evidence · 材料只描述编辑经过和范围，缺正式题名、载体及可复核出版项。
- **琼斯与富勒关于设计范围的论述** · needs_evidence · 只有作者概括，缺用于区分两人观点的具体著作和原文。
- **能人最先制作工具的判断** · needs_evidence · 仅见卷首概述。需要具体年代、物种归属和考古材料，才能处理优先性及其不确定性。
- **古巴与前奥斯曼地区独立时间线** · needs_evidence · 转写将殖民统治结束、过渡期与独立并置，需要核对原版措辞和各地时间线。
- **一战末期工业化程度三分法** · needs_evidence · 是该卷概括，缺可重复判定的指标及代表样本；留在语义记录。
- **王受之早期《世界设计史》** · potential_duplicate · 与同段《世界现代设计史》可能存在题名或版次沿革；需要版权页和各版目录区分，当前只给有明确信息的后者建卡。
- **《设计问题：历史·理论·批评》及主编序简称《设计问题》** · potential_duplicate · 主编序短名、辑本全名、Design Discourse 与期刊译名接近。待核原版书目及中文版权页后判断是否有同书异名或同名不同书。

## 校验和发布门禁

- `scripts/validate_processing_package.py 03-processing/2026-margolin-world-design-history-supplement` 退出 0。
- [首次闭环](closure-initial-discovery-failure.log) 退出 1。修正 12 条复用候选的记录格式，保留 no_delta 状态并将 decision.status 按仓库约定写为 approved。
- [重跑闭环](full-closure.log) `scripts/run_sync_closure.py --refresh-generated --full --check-generated` 退出 1，停在第 17 步。生成快照与 Git HEAD 有差异。本批本地写回未提交或推送。
- [定向复核](targeted-verification.log) 退出 0。运行态索引包含 27 条 applied、12 条 no_delta 及 11 条 deferred，27 张卡的哈希和对应图谱节点均可回查。
- 内容审计对两张出版物卡的折行 title 报格式提示。正文和 YAML 保留完整中英文题名，图谱解析和卡片哈希复核通过。
- [全量仓库验证](validation-without-release-gate.log) `scripts/run_sync_closure.py --full` 退出 0，286 项测试及 21 项子测试通过。

与 Git HEAD 有差异的生成快照

- `04-knowledge/quality/relation-index.yml`
- `04-knowledge/quality/translation-index.yml`
- `05-outputs/index/index.md`
- `05-outputs/knowledge-graph-data.js`
- `05-outputs/knowledge-graph-data.json`
- `06-runtime/governance/governance-backlog.md`
- `06-runtime/state/candidate-index.jsonl`
- `06-runtime/state/current-health.json`
- `06-runtime/state/discovery-manifest.json`
- `06-runtime/state/generated-projections-manifest.json`

## 逐行补审结果

4 份 Markdown 的 271 行全部复读，26 个跨度无缺口，复核 20 张目录裁片。新增 13 张，累计 40 张，复读前 978 张卡的哈希全部匹配。另登记 3 个既有对象与 8 项待证线索。详见 [复读差异](reread-report.md) 和 [本轮逐卡证据与 SHA-256](reread-apply-result.json)。

- `scripts/validate_processing_package.py 03-processing/2026-margolin-world-design-history-supplement` 退出 0，[包校验](reread-package-validation.log)。
- `scripts/run_sync_closure.py --refresh-generated --full` 退出 0，[仓库闭环](reread-closure.log)记录 286 项测试、21 项子测试通过。
- `scripts/run_sync_closure.py --refresh-generated --full --check-generated` 退出 1，[发布门禁](reread-release-gate.log)记录生成快照与 Git HEAD 的差异。
- 哈希与图谱节点定向核查退出 0，[定向核查](reread-targeted-verification.log)。

## 再次逐行检验

逐行复读 271/271 行、26 个切片。两条独立遗漏均已补建，累计 42 张；既有 991 张卡哈希一致。旧待证项维持原裁决。

[逐行复核与本轮报告](recheck-report.md) · [逐卡证据和 SHA-256](recheck-apply-result.json)

- `scripts/validate_processing_package.py 03-processing/2026-margolin-world-design-history-supplement` 退出 0，[包校验](recheck-package-validation.log)。
- `scripts/run_sync_closure.py --refresh-generated --full` 退出 0，286 项测试和 21 项子测试通过，[全量验证](recheck-closure.log)。
- 定向核查退出 0，[定向核查](recheck-targeted-verification.log)。
- 生成快照与 Git HEAD 的发布比较退出 1，[快照差异](recheck-release-gate.log)。无提交或推送。
