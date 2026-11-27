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

### 议题三（同日追加）：`verification_level` 缺失的判定前提

**冲突**：`verification_schema_check` 的判据是 `not verification_level and consensus != "tentative"`。当卡片尚未回写 `consensus` 时，`"" != "tentative"` 为真，卡片被记为「缺 verification_level」。

**裁决**：与议题一同一条原则——**回写字段尚未产生 ≠ 缺失**。判据改为 `not verification_level and consensus and consensus != "tentative"`：只有 `consensus` 已经回写且不是 `tentative` 时，才要求 `verification_level`。

**影响面**：`report_freshness` 由 9 回到 10，总分 119 → 120。不改变任何卡片。

## 2026-11-27 · 关系谓词增补（四对）

只为第一轮真实材料里已出现、原词表无法表达的事实增补，不批量造词。完整枚举与 inverse 见 `.agents/skills/01-intake/ingest/references/relation-types.yml`；语义边界与判定标准见同目录 `relation-types.md` 第六节。

| 正向 | 反向 | domain | range | 判定标准 | 证据要求 |
|---|---|---|---|---|---|
| `discoverer_of` | `discovered_by` | person | 任意 KU | 来源写出该人**发现**了目标所指的实物或第一批实物，而不只是研究或命名 | 必须挂 `（eXX）`，引文含「发现」类动词 |
| `systematizer_of` | `systematized_by` | person | term | 来源写出该人**系统总结／建立**了目标体系；`introduced_by` 只表示提出 | 必须挂 `（eXX）`，引文含「系统总结／建立」 |
| `emulator_of` | `emulated_by` | person | person | 来源写出前者**模仿**了后者的做法；`influenced_by` 只表示影响 | 必须挂 `（eXX）`，引文含「模仿／仿效」 |
| `based_on` | `basis_for` | 任意 KU | term | 来源写出前者**以**后者体系**为依据** | 必须挂 `（eXX）`，引文含「以……为依据」 |

**方向约定**：只在主语一侧的卡片里声明正向关系，反向由 `build_relation_index.py` 按 inverse 自动补全。

**同时修正**：`_should_build_inverse` 不再为「自动补全出来的反向边」再造反向，避免成对重复边。

**落地**：louis-leakey `discoverer_of`、jurgensen-thomsen `systematizer_of`、daniel-wilson `emulator_of` + `based_on`，四条均可追溯到 `（e01）`。

## 2026-11-27 · 验证状态正文节彻底移除

此前只改了 `body-template.md` 与 `audit_content_quality.py`。本轮发现**第三处引用**：`verify_apply_evidence.py` 的 `_render_entry` 会向正文写入 `## 验证状态` 节。已改为不生成该节，并在写回时移除历史遗留的该节。`01-domain/fields.md` 1.3 是唯一状态口径。
