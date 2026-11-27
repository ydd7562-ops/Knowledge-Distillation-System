# 类型与边界审查台账（第 4 步 · 第一轮）

> 审查对象：6 张真实卡片（`persons` ×3、`terms` ×2、`procedures` ×1）。
> 审查依据：`01-domain/taxonomy-registry.yml` v2、`01-domain/taxonomy-registry.md`、手册 §4.2 / §4.3 / §五 / §九。
> **本文件是审查台账，不是契约。不改任何枚举值**；确需改值须走 system-upgrade 单独裁决。
> 审查日期：2026-11-27。

---

## 一、`designed_sub_types` 的 35 条支撑状态

`designed_sub_types` 是「无原语料登记支撑」的债务单列，**不是待删除清单**。手册 §五：枚举值合法性由 `axis` / `decision_question` / 准入四问裁决，不由登记记录裁决。因此本轮只标注支撑状态，不动取值。

6 张卡实际使用的 `sub_type` 只有三个：`person.scholar` ×3、`term.classification` ×2、`procedure.manufacturing` ×1——**三个都不在 designed 列表内**（它们有原语料登记支撑）。所以 35 条 **全部仍无真卡支撑**。

| # | 类型.值 | 状态 | 说明 |
|---|---|---|---|
| 1 | `person.designer` | 仍无真卡支撑，保留债务 | 现有 3 张 person 卡均为 `scholar` |
| 2 | `person.engineer` | 同上 | 同上 |
| 3 | `person.architect` | 同上 | 同上 |
| 4 | `person.explorer` | 同上 | 利基有「发现」行为，但 `sub_type_tiebreak` 取命名身份「考古学家」→ `scholar`，不构成该值支撑 |
| 5 | `institution.museum` | 同上 | 受控库无 institution 卡 |
| 6 | `institution.school` | 同上 | 同上 |
| 7 | `institution.university` | 同上 | 同上 |
| 8 | `institution.publisher` | 同上 | 同上 |
| 9 | `institution.newspaper` | 同上 | 同上 |
| 10 | `institution.research_institute` | 同上 | 同上 |
| 11 | `place.archaeological_site` | 同上 | 受控库无 place 卡；材料提到奥杜韦峡谷，但未建 place 卡 |
| 12 | `polity.state` | 同上 | 受控库无 polity 卡 |
| 13 | `polity.empire` | 同上 | 同上 |
| 14 | `polity.dynasty` | 同上 | 同上 |
| 15 | `polity.city_state` | 同上 | 同上 |
| 16 | `architecture.dwelling` | 同上 | 受控库无 architecture 卡 |
| 17 | `publication.journal_article` | 同上 | 受控库无 publication 卡 |
| 18 | `publication.manifesto` | 同上 | 同上 |
| 19 | `publication.report` | 同上 | 同上 |
| 20 | `publication.textbook` | 同上 | 同上 |
| 21 | `publication.serial_publication` | 同上 | 同上 |
| 22 | `archive.offprint` | 同上 | 受控库无 archive 卡；该值本身是 R1 推演产物 |
| 23 | `term.design_principle` | 同上 | 两张 term 卡均为 `classification` |
| 24 | `term.theoretical_framework` | 同上 | 同上 |
| 25 | `term.methodology` | 同上 | 同上 |
| 26 | `procedure.design_method` | 同上 | 唯一 procedure 卡为 `manufacturing` |
| 27 | `procedure.process` | 同上 | 同上 |
| 28 | `procedure.workflow` | 同上 | 同上 |
| 29 | `procedure.analytical_method` | 同上 | 同上 |
| 30 | `event.exhibition` | 同上 | 受控库无 event 卡 |
| 31 | `event.conference` | 同上 | 同上 |
| 32 | `event.publication_event` | 同上 | 同上 |
| 33 | `event.discovery` | 同上 | 同上；利基「发现」是行为，不构成 event 值支撑 |
| 34 | `event.experiment` | 同上 | 同上 |
| 35 | `event.movement` | 同上 | 同上 |

**分布：被真卡证实 0 条 / 仍无支撑 35 条。**

机械核对：`scripts/audit_taxonomy_debt.py` 输出 `契约缺项 0 条`、`designed_sub_types 35 个值`，`子集校验`通过。

---

## 二、R1–R9 相邻类型对实测

| 规则 | 相邻对 | 状态 | 依据 |
|---|---|---|---|
| R1 | publication ↔ archive | **待语料** | 受控库无 publication / archive 卡，无法实测 |
| R2 | family ↔ polity | **待语料** | 两类均无卡 |
| R3 | person ↔ family | **待语料** | 有 person 卡，无 family 卡，无法构成对照 |
| R4 | family ↔ institution | **待语料** | 两类均无卡 |
| R5 | place ↔ polity | **待语料** | 两类均无卡 |
| R6 | architecture ↔ work | **待语料** | 两类均无卡 |
| R7 | work ↔ publication | **待语料** | 两类均无卡 |
| R8 | term ↔ procedure | **已实测** | 见下 |
| R9 | procedure ↔ event | **待语料** | 有 procedure 卡，无 event 卡 |

**分布：已实测 1 条 / 待语料 8 条。**

### R8 实测记录

判定问：「它进「X 是什么」，还是进「怎么做 X」？」

| 对象 | 卡 | 问「X 是什么」 | 问「怎么做 X」 | 裁决 |
|---|---|---|---|---|
| 奥杜韦文化 | `terms/oldowan-culture.md` | 通：「奥杜韦文化是一种石器工具制造传统」 | 不通：不存在「怎么做奥杜韦文化」 | `term.classification` |
| 三时代系统 | `terms/three-age-system.md` | 通：「三时代系统是一种分期体系」 | 不通：不存在「怎么做三时代系统」 | `term.classification` |
| 勒瓦卢瓦技术 | `procedures/levallois-technique.md` | 弱：能说「是一种方法」，但重点在步骤 | 通：「怎么做勒瓦卢瓦技术」 | `procedure.manufacturing` |

**复核结论：R8 的问句确实能把三张卡分开，且分法与卡片的 `sub_type` 一致。** 需注意的边界情形：若一个对象既「是什么」又「怎么做」（例如一个以方法命名的学派），R8 会失效——本轮未遇到，登记为观察项。

---

## 三、mention-register 7 个 pending 复审

来源：`03-processing/2025-design-history-ch01-prehistoric/mention-register.md`。

| 对象 | 原判 | 复审结论 | 理由 |
|---|---|---|---|
| 克里斯托弗·斯特林格 | pending | **维持 pending** | 材料陈述的是「走出非洲」理论的提出与内容，研究对象是理论不是人；建人物卡会产生只有一句引文的弱卡，且无独立关系端点 |
| 米尔福德·沃尔波夫 | pending | **维持 pending** | 同上，其「与之对抗的理论」亦以理论为对象 |
| 马雷克·科恩 | pending | **维持 pending** | 材料转述其对石手斧象征用途的看法，属观点署名，非独立陈述 |
| 史蒂芬·米森 | pending | **维持 pending** | 同上 |
| 能人（Homo habilis） | pending | **维持 pending，且明确不进类型层待定池** | 生物分类单元，不属十二类中的任何一类；但它从未被当作待建卡对象，只是背景指称。待定池 6.2 收的是「分析后十二类都归不进去、且确实打算建卡」的对象，不收录背景名词 |
| 智人（Homo sapiens） | pending | 同上 | 同上 |
| 穴居人 | pending | 同上 | 同上 |

**分布：维持 pending 7 条 / 改判 0 条。** 没有为凑 KU 数建卡。

---

## 四、类型层待定池复核

当前 1 条：

| 条目 | 内容 | 同类项 | 独立来源 | 阈值 | 结论 |
|---|---|---:|---:|---|---|
| OP-0001 | 跨时期过程（克里米亚战争卫生改革） | 1 | 1 | ≥5 同类项 或 ≥3 独立来源 | **未触发，维持 `undecided`** |

未达阈值不需写理由；本轮不强行裁决，也不补造条目。

---

## 五、DB-EV-0001 复核

| 项 | 复核结果 |
|---|---|
| 26 张历史卡是否存在 | **存在**：`知识元分析/PNP-KU/知识元/` 18 张 + `知识元分析/INFO-KU/examples/` 8 张 |
| 其 `source_file` 是否存在 | **不存在**：抽查 `02-sources/02-Markdown/01_CHP-1.md`、`02-sources/2019-rendgen-information-graphics/ch05/original.md` 均无此文件 |
| 能否闭环 | **不能**。卡片在，证据链不在 |
| 结论 | **维持 `open`**，状态说明改为「已定位、证据链仍缺失」 |

未改原文件、未补造卡片、未臆造结论。

---

## 六、发现层：登记门槛，不触发

| 项 | 现状 |
|---|---|
| KU 总数 | **6** |
| 增量发现门槛 | 20 KU（手册 §九） |
| 是否触发 | **否**，差 14 张 |
| 待攒 14 张的来源建议 | ① 有完整书目信息的正式出版物（当前来源是讲义扫描件，`citation` 只能写「信息未载」）；② 含人物—家族—机构关系的材料（用于实测 R2–R4，这三条至今无卡可测）；③ 同一对象的多来源材料（用于把单源关系升级为多源） |
| 8 条单源关系的补证优先级 | 中。它们同出一份讲义，按独立性原则不是多源；但「补独立旁证」的前提是先有第二份材料，属来源层问题，不是关系层问题 |
| `04-knowledge/structure/` 五层目录 | 全部为空，**合规**——未达门槛不预建节点 |
| `type-candidates.md` | 不存在，**合规**——未触发涌现，不得预建 |

**本轮不预造 Topic / Theme / Dimension / Domain 节点，不造空结构工件。**

---

## 七、本轮审查未做的事

- 未改 `taxonomy-registry.yml` 的任何枚举值；
- 未因「无真卡支撑」删除任何 `designed_sub_types`；
- 未为 8 条待语料的 R 规则编造案例；
- 未把 7 个 pending 对象升级为卡片；
- 未给待定池补造条目；
- 未修改 DB-EV-0001 涉及的 26 张历史卡。
