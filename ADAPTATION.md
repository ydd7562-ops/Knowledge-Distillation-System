# ADAPTATION — 与对照手册的结构性偏差

> 本文件记录 my-agent 现行契约与 `F:\1A研究生课程\设计史论\知识蒸馏系统搭建手册.md` 之间的结构性偏差，以及每一处的依据。
>
> **执行基准**：以 my-agent 现行契约为准（`AGENTS.md`、`01-domain/fields.md`、`01-domain/taxonomy-registry.yml`、`.agents/skills/`）。手册只作对照；凡偏离手册处，**不朝手册改系统**，而是把依据写在这里。
>
> 本文件同时承担 `README.md` 与 `AGENTS.md` 引用的「与派生来源的差异说明」职责（末节）。

---

## 一、类型 12 vs 手册 15

### 1.1 差异

| 手册 | my-agent | 处置 |
|---|---|---|
| 人物、家族、机构、政治主体、地点、建筑、作品、出版物、档案、术语、事件、工序（12 类） | 同名 12 类 | 一一对应 |
| **观念** | 无 | 禁用 |
| **文明** | 无 | 不设类型，按用途分流 |
| **文化** | 无 | 不设类型，按用途分流 |

### 1.2 观念：禁用，并入 term 与 claim

**依据**：`AGENTS.md:42` 明令「禁止恢复或新建 `ideas/`、`propositions/`、`arguments/`、`concepts/`、`techniques/`、`cases/` 作为 KU 目录」；`taxonomy-registry.yml` 的 `deprecated_types` 把 `concept` 映射到 `term`。

**裁定**：手册的「观念」定义为「需一个以上术语才能说清的思想整体」。这个定义描述的是**断言与论证**，不是可指认的对象。在 my-agent 的分层里：

- 一个词能说清的 → `term`
- 需要多个术语才能说清的主张 → **claim**（`04-knowledge/quality/claim-registry.yml`），不是 KU

把「思想整体」建成 KU，会让一张卡片同时承载对象与主张，正是 `distillation-system-contract.md` §五禁止的「把 claim 写成 KU 正文」。

### 1.3 文明、文化：不设类型，按用途分流

**依据**：`taxonomy-registry.md` §五——`polity` 的存在理由是「具有统治结构的实体」，文明与文化圈不满足该判据；原 `polity.civilization` 值已从枚举中移除。

**裁定（本轮补全）**：手册的第 5、6 类不是被删除，而是**不设独立类型**，按对象在材料中被实际使用的方式落到既有类型：

| 对象形态 | 落点 | 判据 |
|---|---|---|
| 具有统治结构、领土的 | `polity` | `polity` 的 `decision_question` |
| 作为分类或分期名称被使用 | `term.classification` | `term` 的 `decision_question` + `classification` 子类问 |
| 可重复的操作传统 | `procedure` | `procedure` 的 `decision_question` |
| 作为地理实体被指认 | `place` | `place` 的 `decision_question` |
| 以上皆不成立 | 类型层待定池 | `taxonomy-registry.md` 6.2 |

**实例**：本仓库第一轮真实材料中的「奥杜韦文化」（一个被考古学命名的石器工具制造传统），按上表落到 `term.classification`——它回答「是什么」，不能填进「怎么做 X」，因此不是 `procedure`。裁决记录见 `03-processing/2025-design-history-ch01-prehistoric/candidate-ledger.jsonl` 的 c002 条目。

**未登记项**：类型层待定池目前没有「文明」「文化」条目，因为已有对象都按上表分流完毕。若将来出现分流失败的对象，再按 6.2 的进池条件登记，不在本文件预设。

---

## 二、「准入四问」的语义差异

### 2.1 两套四问不是同一个东西

| | 手册 §4.5（**对象级**） | my-agent `taxonomy-registry.md` §三（**类型级**） |
|---|---|---|
| 问 | 断言问 / 端点问 / 区分问 / 角色问 | 可指认 / 可取证 / 可判别 / 可独立承载 |
| 回答 | 这个**对象**该不该建卡 | 这个**类型**该不该存在 |
| 何时问 | 每次发现对象 | 类型晋升时 |

两者名字都叫「四问」，但作用在不同层面。my-agent 的四问是**类型准入**，不承担「这个对象该不该建卡」的判断。

### 2.2 对象级闸门在 my-agent 里如何落实

对象级闸门由 **candidate 准入**承担，结论写在 `candidate-ledger.jsonl` 的每个候选里：

| 手册概念 | my-agent 落点 |
|---|---|
| `role`（subject / actor / context / source_document / mention_only / subject_matter / apparatus） | candidate 的 `payload.role` |
| 四问结论（断言 / 端点 / 区分 / 角色） | candidate 的 `payload.admission` |
| `admit` / `pending` / `reject` | candidate 的 `decision.status` |
| `reject` 的对象 | `03-processing/<doc-id>/mention-register.md` |

这样拆分的理由：类型级四问是**规则**，对象级四问是**判例**。规则进契约，判例进处理包台账——每份材料判一次，可追溯、可推翻，不会因为改一次契约就丢失全部判例。

**当前状态**：对象级闸门已落地（见 `03-processing/2025-design-history-ch01-prehistoric/candidate-ledger.jsonl` 的 c001–c006），但**尚未写进任何 Skill 的强制流程**。也就是说，它现在靠 Agent 自觉执行，不是门禁。这一点属于待补，不与手册等同。

---

## 三、证据模型差异

### 3.1 手册的 9 列表 vs my-agent 的 `（eXX）` + claim-registry

手册 §6.1 用一张跨卡片的 9 列表记录全部证据；my-agent 把它拆成两处：

| 手册列 | my-agent 落点 | 等效方式 |
|---|---|---|
| `evidence_id` | 卡片内 `（eXX）` | 每卡独立编号，`e01` 起，不跨卡 |
| `ku_id` | 卡片自身路径 | 证据行就写在卡里，无需字段 |
| `field` | 无字段 | **缺口**：3.1 的证据行不声明它支撑哪个字段 |
| `source_id` | `sources[].evidence_ref.doc_id` | 精确相等 |
| `source_span` | `sources[].location` | 印刷页 / PDF 页 / 行号 |
| `original_quote` | 正文 3.1 的「逐字引文」 | 逐字规则见 `fields.md` 4.1 |
| `claim_scope` | **无** | **缺口**（见 3.2） |
| `independence_group` | **无** | **缺口**（见 3.3） |
| `accessed_date` | **无** | **缺口**（见 3.4） |

### 3.2 `claim_scope`

**缺口。** `claim_scope` 在 my-agent 里只存在于 **verify 收集的 evidence envelope**（`.agents/skills/05-quality/reconcile/references/claim-evidence-governance.md`），用于外部库收集的证据；**源引文层（`（eXX）`）不记录它**。

后果：无法从卡片本身判断一条源引文是「只证明身份」还是「支持解释性主张」。目前靠正文措辞与 `claim-registry.yml` 的 `claim_type` 间接表达。

**待裁决**：是否给 `（eXX）` 行补 `claim_scope`。属第 4 步议题，本文件只登记缺口，不预设结论。

### 3.3 `independence_group`

**缺口。** 手册用它判断「同组不算独立第二来源」。my-agent 有 `source_count`，但它是**条目数**，不是**独立性**：同一本书的两个章节会被算成 2，而手册会把它们归入同一 `book_<doc_id>` 组。

后果：`source_count >= 2` 不等于独立多源。`audit_repo.py` 的 `confirmed_without_external_or_multisource` 检查只看 `source_count`，因此**无法拦下同书多章节冒充多源**的情况。

**待裁决**：补 `independence_group` 字段，还是改 `source_count` 语义。属第 4 步议题。

### 3.4 `accessed_date`

**缺口。** 源引文层不记录访问日期。`02-sources/<doc-id>/source.md` 有一次性的登记日期，不是逐条证据的访问日期。对手边实物来源（扫描件、PDF）影响有限；对网页来源会失去时效依据。

**待裁决**：是否只对 `source_type` 为网页的证据强制该字段。

### 3.5 手册 6.5 的「语义判读三件套」

手册用 `_review.yml` / `_claim_reviews.jsonl` / `_support_bundles.yml` 三个文件记录判读。my-agent **没有**这三件套，对应位置是：

- `candidate-ledger.jsonl` 的 `decision`
- `claim-registry.yml` 的 claim 条目
- `verify` 的 evidence JSONL

**差异**：手册的三件套是「证据行 → 陈述句 → 组合」三级粒度；my-agent 只有「候选 → claim」两级，**缺「组合合证」这一级**。

---

## 四、与派生来源（COPYS v5.3.0）的差异

供 `README.md`、`AGENTS.md` 引用：

| 项 | 内容 |
|---|---|
| 派生来源 | `COPYS/knowledge-distillation-workflow` v5.3.0 |
| Skill | 保留完整 18 个（18 leaf / 0 router），reference 单一副本 + 显式跨 Skill 路径 |
| 分类契约 | 12 类，`01-domain/taxonomy-registry.yml` 为唯一机读源；`taxonomy.md` 不复写枚举 |
| 字段契约 | `01-domain/fields.md` + `01-domain/card-template.md` |
| 类型层待定池 | 新增 `04-knowledge/structure/taxonomy/other-pool.yml`，不入 `units/`，不计入类型统计 |
| 证据台账 | 新增 `06-runtime/verification-log.md`，登记 DB-EV-0001 |
| 与手册的偏差 | 本文第一至三节 |

---

## 五、待裁决清单（第 4 步 · 2026-11-27 裁定）

| # | 事项 | 结论 | 理由与触发条件 |
|---|---|---|---|
| 1 | 源引文层是否补 `claim_scope` | **挂起** | 当前 6 张卡的引文都只支持身份与基本事实，没有「同一引文既要证身份、又要支持解释」的情形。**触发条件**：出现第一条解释性断言需要与身份断言共用同一引文时 |
| 2 | 独立性分组是否补字段，或改 `source_count` 语义 | **挂起**；同时明确 `source_count` 语义 | `source_count` 是**条目数**，不是独立来源数——同书多章节会被算成多条。语义已在文档写明，不新增字段。**触发条件**：出现第二份材料、需要对同一事实做跨源核对时 |
| 3 | `accessed_date` 是否只对网页来源强制 | **采纳**（仅网页来源） | 实物扫描件不存在访问时效问题；网页来源没有访问日期会失去复核依据。**落地时机**：下一次 `fields.md` 同步时写入，本轮不改契约 |
| 4 | 对象级四问是否写进 Skill 强制流程 | **挂起** | 目前靠 Agent 在 candidate 台账里自觉执行，尚未出现漏判。**触发条件**：出现第二次需要对象级闸门的材料，或一次漏判造成实际返工 |
| 5 | 「组合合证」这一级是否需要建立 | **挂起** | 现有 claim 都是单证据支撑，尚无需要多证据合并的断言。**触发条件**：出现一条 claim 必须由两条以上证据合并才能成立的卡片 |

### 五项之外的结构性缺口

| 事项 | 结论 |
|---|---|
| `source_count` 的写入方 | **判定为派生字段，不写回卡片**。由 `audit_repo.derived_source_count()` 从 `sources` 条目只读推导；已从 `REQUIRED_AFTER_WRITEBACK_FIELDS` 移除 |
| `review_due` 的写入方 | **判定为派生字段，不写回卡片**。由 `last_verified` 加复核周期推出；同上移除 |
| `body-template.md` 的 `## 验证状态` 节 | **已同步**：该节已移除，改为一句说明状态由 frontmatter 承担 |

> 上两项之所以不再记「回写缺失」：`01-domain/fields.md` 1.4 本来就把它们列为**机械派生**，而它们从来没有写入方。把派生值当成必填项，等于让每张卡永久背着两条无法偿还的债。
