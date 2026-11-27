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

**分布：已实测 6 条（其中 4 条单侧）/ 待语料 3 条。** 第一轮是 1 / 8。R5、R8 为双侧或多例实测，不计入单侧。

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

---

# 第三轮审查（第 4 步收官，2026-11-27）

> **本文件是审查台账，不是契约，不改任何枚举值。**

## 一、27 条 `designed_sub_types` 逐值裁决

四选一：被证实 / 仍无支撑 / 需修订 / 应删除。判据＝`axis` + 该值 `decision_question` 能否稳定区分 + 是否有真卡支撑。**不以「无卡」推「删除」**（手册 §五：合法性由 axis / decision_question / 准入四问裁决，不由登记记录裁决）。

| # | 类型.值 | 子类判定问 | 结论 | 依据 |
|---|---|---|---|---|
| 1 | `person.designer` | 他以设计实践而非研究、创作或建造为主要身份吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 2 | `person.engineer` | 他以工程技术实施为主要身份吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 3 | `person.architect` | 他以建筑设计为主要身份吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 4 | `person.explorer` | 他以考察、探险或发现为主要身份吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 5 | `institution.museum` | 它的主要职能是收藏、保存并展示实物吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 6 | `institution.school` | 它的主要职能是初等或中等教育吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 7 | `institution.university` | 它的主要职能是高等教育与学位授予吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 8 | `institution.publisher` | 它的主要职能是编辑与发行出版物吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 9 | `institution.newspaper` | 它的主要职能是周期性采编与发行新闻吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 10 | `institution.research_institute` | 它的主要职能是组织研究而非教学吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 11 | `polity.state` | 它是否对固定领土主张最高统治权，且不称帝、不以城邦为单位？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 12 | `publication.journal_article` | 它是发表在期刊或连续出版物中的单篇文本吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 13 | `publication.manifesto` | 它是宣示立场并号召行动的文本吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 14 | `publication.report` | 它是就特定事项形成的报告文件吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 15 | `publication.textbook` | 它是为教学使用而编写的系统教材吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 16 | `publication.serial_publication` | 它是按卷期或分册连续出版的系列吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 17 | `archive.offprint` | 它是从已出版文本中单独抽出、并由机构或个人留存的部分吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 18 | `term.design_principle` | 它指称一条设计原则或准则吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 19 | `term.theoretical_framework` | 它指称一套理论框架吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 20 | `term.methodology` | 它指称一种研究方法论吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 21 | `procedure.workflow` | 它是多角色、多阶段的工作流程吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 22 | `procedure.analytical_method` | 它是用于分析材料或图像的方法吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 23 | `event.exhibition` | 它是公开陈列作品或物品的活动吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 24 | `event.conference` | 它是以会议形式集中发生的交流活动吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 25 | `event.publication_event` | 它是一次出版行为或出版相关的节点事件吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 26 | `event.experiment` | 它是一次有计划的实验或试验吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |
| 27 | `event.movement` | 它是一段有共同主张的集体行动吗？ | **仍无支撑** | 判定问可操作、能稳定区分；第 4 步三轮共 20 张真卡无一使用该值，故仍为严格模式债务，保留 |

**分布：被证实 0 / 仍无支撑 27 / 需修订 0 / 应删除 0。**

本轮 B 阶段写回 4 张新卡（范铸法 `procedure.manufacturing`、考工记 `publication.monograph`、死亡之书 `archive.manuscript`、图坦卡蒙 `person.other`），四个子类**都不在 designed 列表内**（均为语料已证实值），因此没有新增清偿。

机械核对：`audit_taxonomy_debt.py` 报 `designed_sub_types 27 个值`、契约缺项 0；清偿的 8 条（第二轮）只从 `designed_sub_types` 移除，`sub_types` 与 `sub_type_questions` 仍保留，本轮复核未见误删。

## 二、R1–R9 补测与口径修正

**口径修正（C2-1）**：第二轮写的「已实测 5 条（其中 4 条单侧）/ 待语料 4 条」与表格不符。按表格实际：已实测 6 条（R1 单侧、R2 单侧、R5 双侧、R6 单侧、R8 四例、R9 单侧）/ 待语料 3 条（R3、R4、R7）。**R5 与 R8 为双侧或多例实测，不计入单侧。**

第三轮复核（新增 4 卡后）状态未变：

| 规则 | 第三轮状态 | 说明 |
|---|---|---|
| R1 publication ↔ archive | 单侧 | 死亡之书 → archive.manuscript；仍无可对照的 publication 卡 |
| R2 family ↔ polity | 单侧 | 三个 polity 卡在；仍无 family 卡 |
| R3 person ↔ family | 待语料 | 有 person 卡，无 family 卡 |
| R4 family ↔ institution | 待语料 | 两类均无卡 |
| R5 place ↔ polity | 双侧 | 摩亨佐达罗 vs 三个 polity 卡 |
| R6 architecture ↔ work | 单侧 | 民居卡在；`work` 轴未定，未建 work 卡（B0 未触发） |
| R7 work ↔ publication | 待语料 | 无 work 卡 |
| R8 term ↔ procedure | 多例双侧 | 范铸法（双通→procedure）、考工记（跨层→publication）、彩陶工序（双通→procedure）、泥条盘筑（单通→term，pending） |
| R9 procedure ↔ event | 单侧 | 5 张 procedure 卡；卡迭石之战仍 pending，未成卡 |

**分布：已实测 6 条（其中 4 条单侧）/ 待语料 3 条**，与第二轮一致。

**R8 四款自检**：① 有步骤序列→procedure：范铸法 ✓；② 仅名称/分类→term：泥条盘筑 ✓（pending，未建卡）；③ 无法收敛→待定池 6.2：本轮未出现；④ 跨层先判本体：考工记 ✓（书→publication，检验功能入正文）。四款在十个对象上自洽。

**C2-3 mention-register 6 个 pending 复核**：图坦卡蒙已写回，从 pending 移除；赫特弗瑞丝、克利萨斯、弥诺斯、阿希雷姆、基奥普斯维持 pending（均为人物独立陈述薄弱或仅作附属提及）。

**C2-4 OP-0001 复核**：仍 1 个同类项 / 1 个独立来源，未达「≥5 同类项 或 ≥3 独立来源」，维持 `undecided`。未强裁、未补条目。

## 三、发现层门槛判定与首次增量发现

### D1 计数口径

| 口径 | 数值 | 清单 |
|---|---:|---|
| 去重后的「新增/修改 KU」集合 | **20** | 第 1 章 6 张 + 第 2 章 14 张（10 + 本轮 4） |
| 累计新增/修改事件数 | 20 | 与上一行同值（无重复修改） |

两口径数值相同，以**去重集合 20** 为准。`deferred-items.yml` 的 `KU-THRESHOLD` 原记「16 KU，差 4 张」，本轮 B 写回 4 张后为 20，已同步更新。

### D2/D3 分支

**20 已达扳机 → 走 D3。** 但按 D0-1，「20 是扳机不是依据」：下面每一层的结论仍由 §九 的成立门槛裁决，不由数字推出。

### D3 Topic 候选（3 个，全部 pending / apply_permitted: false）

| 候选 | 研究问题 | 成员与 role | 三类支撑缺口 |
|---|---|---|---|
| T1 工艺传统的命名与分类 | 一种工艺传统在被考古学或文献命名之后，如何成为可比较的分类单位？ | 奥杜韦文化（term_anchor）、三时代系统（term_anchor）、勒瓦卢瓦技术（procedure）、范铸法（procedure）、考工记（source_publication） | 理论：缺；实证材料：5 张卡各只有 1–2 句逐字证据；文献：仅一份讲义 |
| T2 早期文明的政治体形态 | 不同规模的统治实体如何被区分与命名？ | 苏美尔城邦（historical_context）、埃及王朝（historical_context）、波斯帝国（historical_context）、图坦卡蒙（key_person） | 理论：缺；实证材料：图坦卡蒙为唯一人物卡且陈述薄弱；文献：仅一份讲义 |
| T3 早期书写系统与行政、信仰 | 书写如何同时服务于行政记录与信仰实践？ | 泥板文书（supporting_source）、甲骨卜辞（supporting_source）、死亡之书（supporting_source） | 理论：缺；实证材料：3 张卡各 1 句；文献：仅一份讲义 |

**6 张卡暂不归入任何 Topic 候选**：路易斯·利基、托姆森、丹尼尔·威尔逊（人物，各自只围绕一次命名/发现行为，暂无可共享的研究问题）、摩亨佐达罗（place）、新石器民居（architecture）、图坦卡蒙陵墓的发现（event）。理由已逐卡写在候选队列文件中。

### D4 逐级结论

| 层级 | 结论 | 所缺条件 |
|---|---|---|
| Theme | **已审查，未归纳** | 3 个 Topic 候选全部 pending，无任何一个达到「≥2 KU 且研究问题成立」的正式 Topic；Theme 需多个**正式** Topic 共现 |
| Dimension | **已审查，未归纳** | 无正式 Theme；`dimension-registry.md` §四要求「至少能组织 2 个 Level 3 Theme」，本轮为 0 |
| Domain | **已审查，未归纳** | 无 Dimension；手册 §九要求多个 Dimension 围绕 |

`04-knowledge/structure/{topics,themes,dimensions,domains}/` 本轮**不新增任何正式节点文件**，只保留 `.gitkeep` 与 README。`dimension-registry.md` §二「尚未实例化」保持原样。

### D0-8 完成判定

第 4 步 = 类型与边界审查（C）+ 发现层门槛判定与首次增量发现（D）。**完成标志是「审查已执行、语义结论已落盘、债务已登记、全程未越界」，不是「四级节点已建满」。** 本轮按此定义判定为 **完成**。

**图坦卡蒙引文字符差异已登记为卡片限制注记**（见 `04-knowledge/units/persons/tutankhamen.md` 的「文本层复核注记」）；未改 e01 状态，未自造证据等级取值。
