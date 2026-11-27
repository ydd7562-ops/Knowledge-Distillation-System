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

## 2026-11-27 · 判定口径收敛（任务 A：译名缺口 / 关系证据）

同一事实的判定口径分散在计分路径与台账路径两处，已经是第三次同类问题，先收敛再进入第 4 步。

### A1 · 译名字段「是否必填 / 是否适用」

**口径**：**条件必填 + 不写冗余**。

- 依据 `01-domain/fields.md` 1.2：`name_original` / `language_original` 是**条件必填**（原文非英文时），不是全局必填。
- `name_zh` / `translation_status` 之类是**翻译索引层派生物**：中文名与英文名已在 `title` 里，写进卡片属冗余，违反契约「不写冗余」。
- 因此「译名覆盖率」不能按分母减分子直算：**条件不适用不等于缺失**；索引层字段**永不构成卡片缺口**。

**实现**：新增 `scripts/_field_policy.py`，是「字段是否适用、是否构成缺口」的唯一权威：

- 只在该模块维护 `TRANSLATION_FIELD_GROUPS`；
- `is_conditional_field()`：以 `_original` 结尾或名字含 `language` 的字段为条件必填；
- `is_index_only_field()`：其余（`*_zh`、`*_status`、`*_original_language`）永不构成卡片缺口；
- `type_is_applicable()`：该类型下任一译名字段有登记值即视为「已进入译名登记」，否则整类不适用；
- `type_gap()` / `type_field_gaps()` / `translation_gap_count()`。

`scripts/audit_repo.py` 与 `scripts/generate_governance_backlog.py` 都从该模块导入，**backlog 侧原有的纯减法 `coverage_gap()` 已删除**。两脚本不互相 import，不存在循环依赖。

**为什么 `language_original` 算条件字段、`name_zh` 不算**：前者在 `fields.md` 1.2 里是 YAML 头的成对条件项；后者根本不在全局元数据清单内，只在 `translation-index.yml` 的派生投影里出现。

**影响面**：`P1-TRANSLATION` 由 7 条归零，且不会随卡数线性增长；`frontmatter` 分数保持 20。没有给任何卡片补占位字段。

**改动文件**：`scripts/_field_policy.py`（新增）、`scripts/audit_repo.py`、`scripts/generate_governance_backlog.py`。

### A2 · 「关系是否有证据」

**口径**：**三选一**——`evidence` 文本、`evidence_ref`、`claim_id` 任一存在即算有证据。

**问题**：`audit_repo.py` 的 `weak_evidence` 只认 `evidence` 文本字段，还叠加了 `confidence ∈ (low, medium)` 的前提；而 `build_relation_index.py` 在卡片未声明置信度时**默认填 `medium`**。两者叠加，8 条带 `evidence_ref: e01` 的关系在一致性审计里合格、在健康口径里被判 weak。

**实现**：

- `scripts/_evidence_policy.py` 新增 `relation_has_evidence(relation)`，作为唯一判定；
- `audit_relation_consistency.py` 的 `has_direct_relation_evidence` 改为薄封装，不再自带逻辑；
- `audit_repo.py` 的 `weak_evidence` 改用共享函数，**并删除 confidence 门槛**——没有证据就是没有证据，与置信度标注无关；
- `build_relation_index.py` 三处默认 `medium` 全部移除，改为 `_maybe_confidence()`：卡片没声明就不写该字段。**不用默认值冒充评估结论。**

**影响面**：`weak_evidence_count` 由 8 归零。这是**口径修正**，不是质量提升——8 条关系本来就有 `evidence_ref: e01`，只是以前被误判。

**单源政策（待决，不混进本次修口径）**：这 8 条关系同出一份讲义，按证据独立性原则是**真实信号**，属于独立性维度，不是「有没有证据」维度。本轮**不因此改分数、不删除关系**。

**待决项**：是否引入独立来源标记（如关系级 `independent_sources` 计数，或复用 `independence_group`）。**触发条件**：出现第二条来源与现有讲义对同一事实给出不同表述，或构建第一个需要跨源交叉验证的 Topic 时。

**改动文件**：`scripts/_evidence_policy.py`、`scripts/audit_relation_consistency.py`、`scripts/audit_repo.py`、`scripts/build_relation_index.py`。

## 2026-11-27 · 第 4 步「类型、边界审查和发现」第一轮

审查对象 6 张真实卡片。完整台账见 `04-knowledge/structure/taxonomy/type-boundary-review.md`。**本轮不改任何枚举值**。

### 类型审查：`designed_sub_types` 35 条

6 张卡只用到 `person.scholar` ×3、`term.classification` ×2、`procedure.manufacturing` ×1——三个都**不在** designed 列表内（有原语料登记支撑）。因此 **35 条全部仍无真卡支撑**，维持严格模式债务。

**不因「无支撑」删除任何值**：手册 §五 明确枚举合法性由 axis / decision_question / 准入四问裁决，不由登记记录裁决；designed 列表是债务单列，不是待删清单。

### 边界审查：R1–R9 实测 1 条 / 待语料 8 条

只有 **R8（term ↔ procedure）** 有卡可测：奥杜韦文化与三时代系统问「是什么」通、「怎么做」不通 → term；勒瓦卢瓦技术反之 → procedure。判定问与卡片 `sub_type` 一致。

R1–R7、R9 均因缺少对应类型的卡片而无法实测，如实标「待语料」，**未编造案例**。

**观察项**：若一个对象既「是什么」又「怎么做」（如以方法命名的学派），R8 会失效。本轮未遇到，登记备查。

### `source_count` / `review_due` 的写入方（结构性缺口收口）

两者此前各 6 条「从未有写入方」的缺口，现裁定为**派生字段，不写回卡片**：

- `source_count` 由 `audit_repo.derived_source_count()` 从 `sources` 条目只读推导；
- `review_due` 由 `last_verified` 加复核周期推出。

两者已从 `REQUIRED_AFTER_WRITEBACK_FIELDS` 移除。依据是 `01-domain/fields.md` 1.4 本来就把它们列为**机械派生**；把派生值当必填项，等于让每张卡永久背着两条无法偿还的债。

`written_back_field_missing` 因此由 7 项×6 条降为 5 项×5 条（5 张未验证卡缺 `confidence` / `consensus` / `updated` / `last_verified` / `version`）。

### 其余裁定

- mention-register 7 个 pending **全部维持**，无改判；三个生物分类单元明确**不进**类型层待定池——待定池收的是「打算建卡但归不进类型」的对象，不收录背景名词。
- 待定池 OP-0001：1 个同类项、1 个独立来源，**未达 5 / 3 阈值，维持 `undecided`**，不强裁、不补造。
- DB-EV-0001：26 张历史卡已定位（PNP-KU 18 + INFO-KU 8），其 `source_file` 仍不在磁盘，**维持 open**，状态说明改为「已定位、证据链仍缺失」。
- `ADAPTATION.md` §五 5 项已给出结论（1 项采纳、4 项挂起并写明触发条件）；`body-template.md` 的 `## 验证状态` 节已在上一轮同步移除。
- 发现层：6 KU < 20 门槛，**未触发**，不预造 Topic / Theme / Dimension / Domain 节点，不建 `type-candidates.md`。

## 2026-11-27 · 第 2 章摄入 + 第 4 步第二轮

### B · 独立性分组裁决（第二份材料触发）

**事实**：第 2 章是《世界设计史》第 2 章，第 1 章是同书第 1 章；`working-copy.md` L220「正如第一章所提到的那样」是显式跨章互文；第 1 章 6 张卡的对象在本章全部未复现。

**判据**：`04-knowledge/structure/taxonomy/other-pool.yml` 的 `independent_source_def`——「不同的 `sources[].ref` 计为不同独立来源；同一 `ref` 的不同 `locator` 只算一个」。

**裁决**：**两个 `doc_id` ≠ 两个独立来源**。本章属同一 `ref`（同书）的不同 `locator`，`independence_group` 与第 1 章同组。

**落地**：

1. `independence_group` 的赋值口径：同一部著作（同书名、同作者、同版次）的任一章节，无论 `doc_id` 是否相同，一律同一组；`doc_id` 只解决「哪份文件」，不解决「独不独立」。
2. **第 1 章的 8 条单源关系不因本章升级为多源。** 单源政策待决项维持，**触发条件改为**：出现与《世界设计史》不同 `ref` 的独立来源。
3. L220 的绳文陶器装饰法与第 1 章 L110 是对**同一事实**的第二次表述，登记为跨章互文，**不计为独立旁证**。

### C · 35 条 `designed_sub_types` 裁决：8 条被证实并清偿

16 张真卡复核后：**被证实 8 条 / 仍无支撑 27 条 / 需修订 0 / 应删除 0**。

被证实的 8 条已从 `taxonomy-registry.yml` 的 `designed_sub_types` 移除，`sub_types` 与 `sub_type_questions` 保留（它们是合法枚举值，只是不再欠债）：

| 值 | 证实卡 | 证据 |
|---|---|---|
| `polity.city_state` | sumerian-city-states | （e01） |
| `polity.dynasty` | egyptian-dynasties | （e01） |
| `polity.empire` | persian-empire | （e01） |
| `place.archaeological_site` | mohenjo-daro | （e01） |
| `architecture.dwelling` | neolithic-dwelling | （e01） |
| `event.discovery` | discovery-of-tutankhamen-tomb | （e01） |
| `procedure.process` | faience-glazing-process | （e01）（e02） |
| `procedure.design_method` | phoenician-shipbuilding-method | （e02） |

`designed_sub_types` 总数 35 → **27**。`audit_taxonomy_debt.py` 契约缺项 0。

**没有因「无支撑」删除任何值**；27 条的判据仍可操作，只是缺卡。

### D2 · R8 双通裁决

第 2 章四例实测：范铸法（双通→procedure）、泥条盘筑法（单通→term）、彩陶两道工序（双通→procedure）、《考工记》（双通且跨三层→publication）。

**条款已写入 `01-domain/taxonomy-registry.md` 第四节 R8**「双通时的裁决顺序」：① 材料给步骤序列 → procedure；② 只作名称/分类指认 → term；③ 仍无法收敛 → 类型层待定池 6.2；④ 跨层对象先判本体。

**没有通过改卡片 `sub_type` 绕过规则**：范铸法与《考工记》维持 `candidate`，未建卡。

### E · ADAPTATION §五 五项复裁决

| # | 结论 | 要点 |
|---|---|---|
| 1 `claim_scope` | **不采纳** | 解释性断言由 `claim_type`（interpretive/contested）承担，证据行只回答「哪句话」 |
| 2 独立性分组 | **采纳口径，不加字段** | 见本节 B；`source_count` 仍是条目数 |
| 3 `accessed_date` | **采纳并已写入 `fields.md` 1.2** | `sources[]` 含 URL 时必填；非网页来源不适用 |
| 4 对象级四问入 Skill | **仍挂起** | 本章 20 候选全走四问，无漏判；新触发条件＝一次因未走四问的撤卡返工 |
| 5 组合合证 | **不采纳独立文件** | 本章争议属单段内 contested_claim；重建条件＝需 3 条以上异源证据合并 |

### F · 发现层

16 KU < 20，**未触发**，差 4 张。不预造 Topic / Theme / Dimension / Domain，不建 `type-candidates.md`。

## 2026-11-27 · 遗留清理包（不碰第 4 步审查对象）

范围：只清遗留，未写回任何 candidate、未建卡、未动 27 条 designed、未触发发现层。KU 仍 16。

### 1 · `name_en` 契约合规与 `title` 裁决

**问题**：第 2 章 10 张卡的 `name_en` 是 Agent 依中文自译的英文名，材料未给英文名；`mohenjo-daro.md` 连 `translation_note` 都没有。

**裁决**：

1. 10 张卡统一 `name_en: "不适用"`，`translation_note` 写明「材料仅给中文、未给英文名、不转写，依据见 sources」。这是仓库首次走 `fields.md` 1.1 的「不适用」分支。
2. **`title` 保留括号**，但括号内明确定性为**目录显示名，非来源原文**。契约依据写入 `fields.md` 1.1：当 `name_en` 为「不适用」时，`title` 可只写中文名，或写「中文名（显示用英文名）」，后者须在 `translation_note` 声明。
   - 理由：`title` 的职责是「在目录与检索里显示成什么」，`name_en` 的职责是「英文世界怎么称呼它」。前者是界面标签，后者是事实字段；两者可以不同，但必须各自说清来源。若强行让 title 也去掉英文，目录里 10 张卡会变成一串纯中文短名，可读性下降，且没有契约依据支持这样做。
   - **不构成矛盾**：字段层面已明确「无可靠英文名」，显示层面已明确「括号是显示名」，`translation_note` 逐卡声明。
3. **哨兵值的统一判定**：`scripts/_field_policy.py` 新增 `UNKNOWN_NAME_EN` / `is_unknown_name()` / `effective_name_en()`，与既定「字段适用性唯一权威」同处。**未新增第二份判定逻辑。**

**改动的下游消费者（8 个脚本，统一 import 该函数）**：

| 脚本 | 处理 |
|---|---|
| `plan_relation_candidates.py` | Signal 7 的 `name_en` 先经 `effective_name_en`；哨兵值不进入重叠索引 |
| `build_knowledge_graph_data.py` | 节点 `name_en` 取有效值，无则回落 title |
| `build_translation_index.py` | 索引不写入哨兵值 |
| `build_enrich_inventory.py` | 同上 |
| `hierarchy_stress_test.py` | 分词不把哨兵当标签 |
| `audit_content_quality.py` | 双语标题检查与空值检查都把哨兵视为「无」 |
| `verify_collect_wikidata.py` / `lcnaf` / `openalex` / `openlibrary` | 检索词先经 `effective_name_en`，无有效英文名则不参与以英文名为主的检索 |

**验证**：`plan_relation_candidates` 的候选关系总数由 6 → **0**（此前 10 张卡共享「不适用」会互配成 6 对假候选）。

### 2 · `missing_es` 判据补全

**问题**：`verification_schema_check` 里 `evidence_status` 是裸判缺失，而 `verification_level` 上一轮已加 `consensus` 前提。同一原则漏了分支。

**裁决**：`evidence_status` 缺失只有在**卡片已出现验证痕迹**时才算缺口——以 `verification_level` / `last_verified` / `confidence` / `consensus` 任一存在为标志。全部不存在 = 尚未进入验证阶段，不计缺口。

**为什么不会放过真漏填**：真漏填一定伴随 `last_verified` 或 `verification_level`（验证流程写回的），此时判据仍会命中。

**影响面**：`report_freshness` 9 → 10，`total` 119 → **120**。**这是口径修正，不是质量提升**——没有任何卡片被补字段，也没有任何验证被执行。

### 3 · 来源哈希读取口径

**根因**：`source_hash_check` 的 `declared_paths` 只从 `03-processing/*/source-metadata.json` 收集，而 compact-v4 包把逐资产指纹写在 `manifest.json` 的 `source_assets` 里。结果两个已完整声明并校验过的来源，在随后的 legacy 循环里被当成「未声明哈希」再数了一遍。

**裁决**：审计同时读取 compact 包的 `manifest.json`，纳入 `declared_paths` 并做同样的存在性与哈希一致性校验。**没有补造 `intake-metadata.json`，没有放宽计分。**

**影响面**：`source_hash_missing` 2 → **0**，`declared_source_assets` 0 → 5。

### 4 · R8 第 4 款收紧

原第 4 款同时写了「跨层对象不另立卡」与「同一现实对象在不同研究问题下各建一张卡」，方向相反。

**裁决**：多卡原则加条件——只有不同研究问题指向**不同证据跨度**时才另立卡；全部问题落在同一段文本时**本体卡唯一**，其余属性写正文。判据是「证据是否可分离」，不是「问题是否不同」。已写入 `taxonomy-registry.md` 第四节 R8。**《考工记》仍为 `candidate`，本轮未据此建卡。**

### 5 · 七条遗留正式定性

| # | 条目 | 状态 | 理由 | 触发条件 | 归属阶段 |
|---|---|---|---|---|---|
| 1 | P0-RULE-DRIFT 33 条 | 合规维持 | 存量工程债，均为 `reference_target_missing`、`knowledge_graph_*`、`origin_*` 等与新领域适配无关的系统性项；本轮无变化 | 出现与领域直接相关的漂移项，或系统升级时统一清理 | 不属第 4 步 |
| 2 | DB-EV-0001 | 合规维持（open） | 26 张历史卡（PNP-KU 18 + INFO-KU 8）已定位，其 `source_file` 仍不在磁盘；证据链无法闭环，**禁止**补造卡片或编造证据链 | 原始 PDF / Markdown 重新取得并登记进 `02-sources/` | 第 4 步（证据链复核） |
| 3 | 单源政策（8 条关系） | 等触发 | 8 条关系同出《世界设计史》一份讲义；第 1、2 章属同一 `ref`，不构成独立旁证 | 出现**不同 `ref`** 的独立来源（同书另一章不算） | 第 4 步 |
| 4 | 20 KU 扳机已达成 | 归属第 4 步 | 去重后 20 KU；发现层审查已启动，产出 3 个 pending Topic 候选，三层「已审查，未归纳」 | 新增/修改 KU 再累计 20 个时触发下一次增量发现 | 第 4 步 |
| 5 | 10 个候选已裁决 | 归属第 4 步 | 范铸法、泥条盘筑、考工记、死亡之书、卡迭石之战、儒道法、莎拉·艾兰、图坦卡蒙、赫特弗瑞丝、克利萨斯。候选记录里**两套字段同时存在且都合法**：`state=candidate`（契约状态机取值）与 `decision.status=pending`（裁决状态），不得只报其中一个、也不得说「不是 candidate」。已 4 applied / 5 pending / 1 reject | 5 个 pending 项各自所需的证据补齐 | 第 4 步 |
| 6 | `daniel-wilson` / `jurgensen-thomsen` | 等触发 | 前者 Wikidata 匹配到错误实体 Q1650915；后者中译名三成分 vs 括号英文名两成分。维持 `needs_evidence`，**禁止**改名、编检索词、补英文名 | 取得含可靠英文名的权威来源 | 第 4 步（需新来源） |
| 7 | Level 3 Theme 首次实例化 | 等触发 | `parent_theme` 无合法取值（Theme 须经 evolve-hierarchy 审批），正式 Topic 写回被阻塞；本轮只产出 pending 候选 | evolve-hierarchy 审批并实例化第一个 Level 3 Theme | 第 4 步 |

**状态词口径**：只使用 `合规维持` / `等触发` / `wontfix` / `归属第 4 步` 四个值，不自造。第 7 条为本轮新增的结构演化债务。
**本表是人工裁决日志，不随状态刷新重生成**；`governance-backlog.md` 由脚本全量覆盖，其末尾的静态段只保留编号与落点指针，详细内容以本表为准。

## 2026-11-27 · 遗留清理补丁（任务 1–3）

### 1 · 六条遗留定性真正落盘

**根因**：`governance-backlog.md` 是派生文件——`write_current_health.py` 调用 `generate_governance_backlog.main()`，后者用 `BACKLOG.write_text(generate_md(health))` **全量覆盖**。上一轮「在 backlog.md 新增一节」的写法在收尾刷新时必然被抹掉，`system-upgrade-log.md` 的 §5 因此成了指向不存在章节的悬空引用。

**修法**：

1. **主表放 `system-upgrade-log.md` §5**（人工裁决日志，非派生），6 条逐行给出状态 / 理由 / 触发条件 / 归属阶段，删掉指向不存在章节的那句。
2. **生成器同步渲染静态段**：`generate_governance_backlog.py` 新增 `DEFERRED_ROWS` 常量与 `render_deferred_section()`，在 `generate_md()` 末尾追加 `## Deferred items (semantic decisions, not derived)`。该段不进 `item` 结构、不参与计数，只保留编号、状态与落点指针。
3. **修正自相矛盾**：两个 `needs_evidence` 项原标 `wontfix` 却又写了触发条件。改为 **`等触发`**——有明确触发条件就不是 wontfix。

**验证**：跑完 `write_current_health.py` 后 `grep "Deferred items" governance-backlog.md` 仍命中，静态段存活。

### 2 · 4 个 collector 显式跳过哨兵值

**问题**：上一轮只做了 `effective_name_en(...) or <回落>`，哨兵被替换成空字符串后**继续回落**到 `title` / `name_original` / `title_original` / `display_title`，仍会拿整串中文标题去检索。

**修法**：4 个 collector 在 `collect_one` 开头读**原始** `name_en`，`is_unknown_name(raw)` 为真时：

- **不发起任何网络/API 请求**；
- 返回一条**结构完整**的记录，`blocking_reason` 取新登记值 **`skipped_unknown_name_en`**；
- `notes` 写明「name_en 为不适用、材料无英文名、跳过检索」；
- **返回记录而不是 `None`**——`None` 会让该卡在批次统计里消失，变成「没跑」而不是「跳过」。

**新登记的 blocking_reason 值**：`skipped_unknown_name_en`。语义＝**跳过并可观测**，不是换词重试，也不是验证失败。既有取值（`api_error` / `no_search_results` / `weak_match` / `no_suitable_entity` / `conflicting_fields`）不变。

**未影响既有路径**：`name_en` 有有效值时，原回落逻辑逐字保留。实测 `louis-leakey` 仍以 `Louis Leakey` 发起检索。

**改动文件**：`scripts/verify_collect_wikidata.py`、`verify_collect_lcnaf.py`、`verify_collect_openalex.py`、`verify_collect_openlibrary.py`。

### 3 · `fields.md` 1.1 的 `title` 行同步

原表格行写「格式『中文名（English Name）』」「不允许未知」，与 1.1 下方新增的共存规则（允许「中文名（显示用英文名）」、括号内非来源原文）互相否定。

**修法**：改写表格行的**值域 / 证据要求**两列，指向共存规则；`未知写法` 保持「不允许未知」（title 必须有值，这点没变）。**1.1 下方的共存规则原文未动。**
