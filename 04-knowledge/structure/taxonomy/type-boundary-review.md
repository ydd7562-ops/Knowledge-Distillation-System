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

---

# 第二轮审查（第 2 章 早期文明，2026-11-27）

> 审查对象：第 1 章 6 张卡 + 第 2 章新增 10 张卡，共 **16 张**。
> 第 2 章材料按 35 条 `designed_sub_types` 债务反推选型，逐条给出支撑裁决。

## 一、`designed_sub_types` 35 条裁决（第二轮）

**分布：被真卡证实 8 条 / 仍无支撑 27 条 / 需修订 0 条 / 应删除 0 条。**

被证实的 8 条已从 `taxonomy-registry.yml` 的 `designed_sub_types` 移除（债务清偿），`sub_types` 保留。

| # | 类型.值 | 结论 | 证实卡 | 证据 |
|---|---|---|---|---|
| 1 | `polity.city_state` | **被证实** | `polities/sumerian-city-states.md` | （e01）「苏美尔文明由大约12个城邦组成」 |
| 2 | `polity.dynasty` | **被证实** | `polities/egyptian-dynasties.md` | （e01）「凝聚形成单一的埃及王朝」 |
| 3 | `polity.empire` | **被证实** | `polities/persian-empire.md` | （e01）「波斯人征服了巴比伦」 |
| 4 | `place.archaeological_site` | **被证实** | `places/mohenjo-daro.md` | （e01）「摩亨佐达罗见证了建设方案的雄心」 |
| 5 | `architecture.dwelling` | **被证实** | `architectures/neolithic-dwelling.md` | （e01）「早在新石器时期建造的民居中就发现了这种固定的长凳」 |
| 6 | `event.discovery` | **被证实** | `events/discovery-of-tutankhamen-tomb.md` | （e01）「于1922年发现的图坦卡蒙陵墓」 |
| 7 | `procedure.process` | **被证实** | `procedures/faience-glazing-process.md` | （e01）（e02）「彩陶需要两道工序」+「制陶和上釉」 |
| 8 | `procedure.design_method` | **被证实** | `procedures/phoenician-shipbuilding-method.md` | （e02）「造船的发展需要一种…不同的设计方式」 |

### 仍无支撑的 27 条

| 类型 | 值 | 说明 |
|---|---|---|
| person | designer / engineer / architect / explorer | 材料中的「造船师」「建筑师和工程师」「工匠」都是**群体角色**，不是具体自然人，不建 person 卡；判据可操作，只缺卡 |
| institution | museum / school / university / publisher / newspaper / research_institute | 本章有「皇家工坊」「神庙」「大粮仓」「官僚机构」，但材料未给其中任何一个的章程/职位/存续，未达建卡门槛 |
| polity | state | 与 `city_state` / `dynasty` / `empire` 的边界在材料中未出现可区分的实例 |
| publication | journal_article / manifesto / report / textbook / serial_publication | 参考文献里有期刊论文与专著，但**材料对它们没有超出书目的独立陈述**，按硬约束不建卡 |
| archive | offprint | 本章无抽印本 |
| term | design_principle / theoretical_framework / methodology | 「儒家/道家/法家」倾向 claim 层（c016），未建卡 |
| procedure | workflow / analytical_method | 「工坊协调」在材料里是背景描述，未给出多角色多阶段流程；「检验方法」只出现在《考工记》名下 |
| event | exhibition / conference / publication_event / experiment / movement | 本章无对应实例；卡迭石之战因证据不足维持 candidate |

**判据可操作性**：27 条全部能说清 `axis` 与判定问，只是缺真实卡片。**没有一条因「无支撑」被删除。**

## 二、R1–R9 实测（第二轮更新）

| 规则 | 状态 | 依据 |
|---|---|---|
| R1 publication ↔ archive | **已实测（单侧）** | 泥板文书、甲骨卜辞都是「未刊原始记录」→ archive；材料未给可对照的已刊文本卡，故只测到 archive 一侧 |
| R2 family ↔ polity | **已实测（单侧）** | 埃及王朝、波斯帝国是 polity；材料无 family 卡，family 一侧未测 |
| R3 person ↔ family | **待语料** | 有 person 候选（c017–c020），无 family 卡 |
| R4 family ↔ institution | **待语料** | 两类均无卡 |
| R5 place ↔ polity | **已实测** | 摩亨佐达罗（place）vs 苏美尔城邦/埃及王朝（polity）：「在哪」与「谁在统治」确实分开 |
| R6 architecture ↔ work | **已实测（单侧）** | 新石器民居是 architecture；本章的家具、青铜鼎簋未建 work 卡（work 轴未定，见第七节） |
| R7 work ↔ publication | **待语料** | 无 work 卡 |
| R8 term ↔ procedure | **已实测（4 例，含双通）** | 见下节 |
| R9 procedure ↔ event | **已实测（单侧）** | 彩陶工序、造船方式是 procedure；卡迭石之战候选未成卡，event 一侧未测 |

**分布：已实测 5 条（其中 4 条单侧）/ 待语料 4 条。** 第一轮是 1 / 8。

**未编造案例**：凡一侧无卡者一律标「单侧」或「待语料」，不假装成对。

## 三、R8 主动测试（四个对象）

| 对象 | 「X 是什么」 | 「怎么做 X」 | 结果 | 裁决 |
|---|---|---|---|---|
| 范铸法（L182） | 通：一种青铜铸造方法 | 通：材料给出制模→按压制范→剥离→浇铸→安插预铸件→冷却结合的完整步骤 | **双通** | `procedure`（材料给出可执行步骤序列） |
| 泥条盘筑法 / 模制法（L174） | 通：两种制陶手法 | 弱：只给名称与用途，无步骤 | 单通 | `term`，待证据补足后可改判 |
| 彩陶两道工序（L15、L21） | 弱：是「两道工序」的合称 | 通：制陶 + 上釉，且需分工协作 | **双通** | `procedure` |
| 《考工记》（L202） | 通：一部书 | 通：是检验评估工匠的指南（方法性） | **双通且跨三层** | `publication`（本体是书），检验功能入正文论证 |

**R8 因此失效并按新条款收敛**——条款已写入 `01-domain/taxonomy-registry.md` 第四节 R8「双通时的裁决顺序」：

1. 材料给出**可执行步骤序列** → `procedure`
2. 材料只把它当作**名称或分类**指认 → `term`
3. 两者兼备且无法收敛 → **类型层待定池 6.2**（不是 6.1：6.1 要求类型已定）
4. **跨层对象**先判本体（书 → `publication`），其余属性入正文，不另立卡

**没有通过改卡片 `sub_type` 来绕过规则**：范铸法与《考工记》都仍是 `candidate`，未建卡。

## 四、mention-register 复审（第 2 章）

见 `03-processing/2026-design-history-ch02-early-civilizations/mention-register.md`：

- `apparatus` → `reject`：17 项（6 个图版版权方 + 11 个书目/被引作者）
- `pending`：6 项（图坦卡蒙、赫特弗瑞丝、克利萨斯、弥诺斯、阿希雷姆、基奥普斯）
- **例外**：莎拉·艾兰未被 reject——材料对她的观点有实质陈述，进入 candidate-ledger。

**没有把参考文献批量建成 `publication` 卡。**

## 五、类型层待定池

OP-0001 仍为 1 个同类项 / 1 个独立来源，**未达阈值，维持 `undecided`**。本章新增 10 个 candidate 均已有拟判类型，无一进入待定池。

## 六、DB-EV-0001

维持 `open`。本轮未动 26 张历史卡。

## 七、发现层

| 项 | 值 |
|---|---|
| KU 总数 | **16**（第 1 章 6 + 第 2 章 10） |
| 门槛 | 20 |
| 是否触发 | **否**，差 4 张 |
| 待攒建议 | ① 家具与青铜器类 `work` 卡（本章 R6/R7 缺 work 侧）；② `family` 卡以测 R2–R4；③ 有完整书目的正式出版物，用于非「信息未载」来源 |
| `04-knowledge/structure/` 五层 | 仍全空，**合规** |
| `type-candidates.md` | 不存在，**合规** |
