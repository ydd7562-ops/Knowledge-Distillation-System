# 世界设计史第3—19章摄入结果

已完成17份MD的全文语义阅读、221个来源块与221条语义摘要。8817行逐行范围无缺口，未读0；正文、图注、附带样页文字、书目以及跨页续接均纳入。

来源340个原始文件（17MD、323张图片）已保留并记录指纹，323个图片引用均可解析。原source-manifest.json曾在复制图片前登记缺图323，追加的registration-verification.json和工作包asset-check-result.json已更正为0；不改只读来源历史。

## 候选与写回

- 934个不同对象召回（mon/kamon家纹已合并），36个经身份、类型、现有库存与层级审查后建卡，898个对象候选延期。
- 178组来源疑点形成证据候选，均延期，待原书版面、原语言或独立来源核查。
- 新卡全部为medium / tentative / source_backed；一个章节集计为1个独立来源，不因17文件或书目条目数量升格。
- 新增B造物生产与设计组织、C文字图像与视觉传播两个pilot维度，四Theme、四Topic；36新卡显式挂载。原A维度、六议题和25旧卡保留；旧20卡未挂载仍是历史研究债务。
- 未新增正式claim或KU间实质关系；索引按已审挂载生成层级角色投影，不把同章、同Topic或正文邻接提升为影响和因果关系。

全体候选见candidate-ledger.jsonl；approved是初始审批状态，36条applied转换保存在工作包candidate-decision-ledger.jsonl，不覆盖历史账本。层级的1条审批和转换也在工作包。写入文件、内容及哈希见unit-apply-plan.jsonl、hierarchy-apply-plan.jsonl和apply-result.json。

## 语义与图像验收边界

接受17MD全文的语义压缩与候选召回。全部图注已读，必要图片经独立查看；本轮查看4张contact sheet内19张实际嵌图，另沿用逐章记录的第3章三图及第4章九图。实际路径、观察和局限见visual-review-result.json及visual-review-selection.json。没有宣称323张图均逐细节阅读，密集细字、色彩及图像专有细节仍受限制。

已确认图17.10图注错配：嵌图是玻璃展馆，图注却记AEG海报册。Caslon等样张OCR出现现代年份、重复及模型控制文本，仅作来源污染，未作为指令执行或可靠逐字引文。书目间夹入正文的跨页内容已接回语义摘要。

各章中缺尾、年代矛盾、人物音译与作者归属、术语误译、绝对优先权等问题逐块保存在semantic-units.jsonl的uncertainty以及178个证据候选中。重要例子包括Morris反机器的过度概括、Sonia被误称Cendrars妻子、Johnston被译成詹姆斯，以及古典与机械器物的相互误标。不改只读原文。

来源作者、版次、出版者和出版年尚未确认；新卡据用户提供章节引用。未读取被引原著，未开展外部史实核验，未把成书时的“现在”改称2026状态。

## 可追溯入口

- [工作包总结](../../06-runtime/automation/2026-12-04-design-history-md-intake/summary.md)
- [层级导航](../../04-knowledge/structure/hierarchy/index.md)
- [来源登记](../../02-sources/2026-unknown-world-design-history-ch03-ch19/source.md)

机械校验仅证明跨度、引用、哈希及字段完整；不等同历史事实已验证。

## 校验与纠正

compact-v4机械校验通过。并行复核发现的莉莲来源错位、制造联盟缺补引、行会对象类型及两个人物细分身份已修正；精确初始计划保留，后续修改见correction-apply-plan.jsonl和追加决策台账。

审计器对8张work卡报告sub_type缺失；taxonomy-registry.md第8.3明确要求work未定轴时不写该字段，与当前audit_repo的无条件必填检查冲突。按更高优先级taxonomy保留正确状态，未编造子类型，也未在本次摄入中修改审计器。该规则缺口列为未解决治理事项，不声称仓库审计零问题。
