# 系统升级记录

## 工作流复刻初始化

- 原工作流按字节复刻，来源及哈希见 workflow-copy-manifest.json。
- 新增空数据目录与复用说明，不复制源项目知识和历史验收结果。
- 未执行新领域语义适配，未初始化 Git，未启用或验证客户端 Hook。
- 复制与回归验证结果见交付文件夹的 validation-report.json。
- 新项目正式运行后在本文件追加其自身升级记录。

## 2026-11-27 · 审计与契约冲突裁决（译名字段 / 验证状态节）

### 议题一：`translation_health` 要求与字段契约不一致

**冲突**：`scripts/audit_repo.py` 的 `translation_health_check` 按 `TRANSLATION_FIELD_GROUPS` 要求 person 卡同时具备 `name_original`、`language_original`、`name_zh`、`translation_status`；而 `01-domain/fields.md` 1.2 规定 `name_original` 是**条件必填**（原文非英文时），后两项根本不在全局元数据清单内。第一张卡建成后因此被扣 4 分。

**裁决：改审计，不改契约。**

理由：

1. 契约是纸面准绳，审计跟随契约。把条件字段提升为全局必填，会让每一张英文原生对象的卡片被迫填一个空的 `name_original`，正是 `fields.md` 禁止的「用空占位制造完整」。
2. 「条件不适用」与「缺失」是两回事。一个类型下所有译名字段都没有任何登记值时，判为不适用，不计缺口。
3. 不采用补占位字段消分的做法——那是制造空工件。

**实现**：`translation_coverage_gap_count()` 增加前置判断——该类型下译名字段已登记值合计为 0 时整类跳过；只要有任一字段开始登记，即进入统计并按字段计缺口。

**影响面**：`frontmatter` 由 16 回到 20，总分由 108 升到 117（此后随其他改动升至 119）。不改变任何卡片、不改变任何枚举。

### 议题二：正文 `## 验证状态` 节

**冲突**：`.agents/skills/01-intake/ingest/references/body-template.md` 要求卡片正文含 `## 验证状态` 节；`01-domain/card-template.md` 没有该节，并规定验证状态由回写字段承担。

**裁决：以 `card-template.md` 为准，`body-template.md` 的该节视为已被取代。**

理由：`fields.md` 1.3 已把 `evidence_status` / `confidence` / `consensus` 定为**回写字段**，不在正文、不在建卡阶段出现。正文再写一节「验证状态」，等于在卡片里手填状态，正好违反 1.3。

**处置**：本轮不改 `body-template.md`（属既有 reference），登记为待同步项，等字段契约全量同步时一并处理。审计不检查该节，因此该冲突不影响任何分数。

### 本轮未采纳的替代方案

| 方案 | 未采纳原因 |
|---|---|
| 把 4 个译名字段提升为全局必填 | 会让英文本源对象被迫填空占位 |
| 给卡片补 `name_zh` / `translation_status` 占位 | 制造空工件消分 |
| 删除 `translation_health` 检查 | 失去译名覆盖率信号 |
