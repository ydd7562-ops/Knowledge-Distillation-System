# 验证与证据台账

> 只追加。每条记编号、事实、范围、处置与登记日期。本台账不是验证通过证明，只记录未闭环事项。

## DB-EV-0001 · 历史卡片证据链未闭环

| 项 | 内容 |
|---|---|
| 登记日期 | 2026-11-27 |
| 范围 | `PNP-KU/知识元/*.md`（18 张）与 `INFO-KU/examples/*.md`（8 张），共 26 张历史卡片 |
| 事实 | 这批卡片的 `sources[].evidence_ref.source_file` 指向的路径在当前磁盘上均不存在，例如 `02-sources/02-Markdown/01_CHP-1.md`、`02-sources/2019-rendgen-information-graphics/ch05/original.md`、`.../ch08/original.md` |
| 定性 | 历史登记；证据链未闭环；**非已核实知识** |
| 约束 | 不得以这批卡片的 `sub_type` 作为子类合法性依据；其 `closed-quote` 内容为转引，不可当直接引文使用 |
| 保持原样 | 2 条枚举外 `sub_type`（`event.historical_occurrence`、`work.design_work`）、18 条 `sub_type` 未登记、35 个 `designed_sub_types` 均不改动 |
| 处置 | 只登台账，不改原文件、不阻断；留第 4 步用真实卡片复核 |
| 状态 | open |

### 关联说明

本台账的登记时点为第一张真实卡建卡之日。第一张卡 `04-knowledge/units/persons/louis-leakey.md` 的证据来自 `02-sources/2025-design-history-ch01-prehistoric/`，其 `source_file` 可在磁盘打开，证据链闭环，与 DB-EV-0001 所记的 26 张历史卡不属同一批次。

### DB-EV-0001 · 2026-11-27 复核（第 4 步）

| 项 | 结果 |
|---|---|
| 26 张历史卡位置 | 已定位：`知识元分析/PNP-KU/知识元/` 18 张 + `知识元分析/INFO-KU/examples/` 8 张 |
| 其 `source_file` | 仍不存在。抽查 `02-sources/02-Markdown/01_CHP-1.md`、`02-sources/2019-rendgen-information-graphics/ch05/original.md`，磁盘均无此文件 |
| 能否闭环 | 不能。卡片在、证据链不在 |
| 状态 | **维持 open**，状态说明由「未定位」改为「已定位、证据链仍缺失」 |

**未做的事**：未修改 26 张历史卡、未补造来源文件、未臆造可复核结论。

### name_en 修正 · 跳过条件解除（2026-11-27）

| 项 | 内容 |
|---|---|
| 对象 | `04-knowledge/units/archives/book-of-the-dead.md`、`04-knowledge/units/persons/tutankhamen.md` |
| 变更 | `name_en` 由「不适用」改为材料括号内的 `Book of the Dead` / `Tutankhamen` |
| 连带影响 | `_evidence_policy.SKIPPED_UNKNOWN_NAME` 的跳过条件对这两张卡**已解除**，4 个 collector 下次会实际发起检索 |
| 本轮处置 | **未重跑检索**，避免引入新证据、改动 health；两张卡的验证状态维持原样 |
| 后续 | 列入后续验证批次；届时若仍 `no_search_results` 或误配实体，按既有口径记 blocked，不改名、不编检索词 |

### 部署说明 · .claude/skills 改为目录联接（2026-11-27）

`.claude/skills/` 已由 9 个文本占位改为 **18 个本机目录联接（junction）**，指向唯一权威根 `.agents/skills/`。

`audit_repo.py` 的 adapter 检查只识别「单行文本占位」格式，因此 `adapter_issues` 由 9 条变为 18 条，属**检查器不识别 junction 的已知假阳性**；实测 18/18 入口可读 `SKILL.md`，`structural_health` 120/130 未变。

本轮**不改检查器、不改分数、不改任何校验规则**。该项属 P0-RULE-DRIFT 存量工程债，`deferred-items.yml` 已标「合规维持」。
