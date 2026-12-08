# Taxonomy Registry — 类型体系成长注册表 v2

> 类型、目录、`sub_type` 枚举、`axis`、`decision_question` 与废弃映射的**唯一机器事实源**是同目录的 `taxonomy-registry.yml`。
> 本文件只定义设计原则、准入闸门、判定边界、Other 池语义与生命周期，不复制类型表或枚举。
> 字段契约见 `.agents/skills/01-intake/ingest/references/knowledge-unit-field-contract.md`；正文结构见同目录 `body-template.md`。

> **来源标注约定**：本文每条依据标注来源。`〔课件《第1章 史前时代》·章节〕` 为课件原文；`〔原语料〕` 为 `知识元分析/PNP-KU/按类型/*.md` 的登记实践；`〔诊断数据〕` 为 26 条样本的实测结果；`〔会话推演〕` 为待验证约定，**不是手册规定**，不得当作既定规则执行。

---

## 一、设计原则

1. **基础类型先行**：knowledge unit 与 structure node 的基础类型由 `taxonomy-registry.yml` 定义。
2. **发现优先于预设**：新类型必须来自摄入、查询、审查中的反复结构性需求。
3. **类型晋升有证据**：候选类型必须证明现有类型无法清晰表达其语义角色。
4. **迁移可恢复**：新增、合并、弃用类型须保留映射记录（见 `06-runtime/governance/taxonomy-migration-map.json`）。
5. **领域可替换**：不同垂直领域可扩展不同类型，但共享同一套生命周期和审查协议。

---

## 二、类型与结构节点

类型清单、目录映射、`sub_type` 枚举与判定问题一律以 `taxonomy-registry.yml` 为准。边界：

- structure node 不是 knowledge unit。一个对象若能自然容纳多个 unit，应提升为 structure node。
- canonical hierarchy 为 `domain -> dimension -> theme -> topic -> KU`。
- Cluster 仅存在于 discovery candidate / work package，可对任意层级形成召回信号，但不能作为正式 structure node。
- 能作为 `sub_type` 解决的问题，不晋升为新 `type`。
- 同一现实对象在不同研究问题下可各建一张卡，用关系连接，不合并为一张。`〔会话推演〕`

现行类型数为 12：person / family / institution / place / polity / work / architecture / publication / archive / term / procedure / event。`〔诊断数据〕`（原语料九类 + 出版物、政体、建筑三类裁定）

---

## 三、准入四问

> 本节四问是 `〔会话推演〕` 的**待验证约定**。材料中不存在名为「4.5 准入四问」的既有条款；`知识元写作指南.md` 的 4.5 是「艺术作品与设计对象 work」，与准入无关。以下定义只用于本系统内部的准入讨论，不写成手册规定。

| 编号 | 问题 | 判据 |
|---|---|---|
| Q1 可指认 | 来源里有没有对这个对象的直接指称，而不是由分析推断出来的集合？ | 原文或登记中有该对象的名称 |
| Q2 可取证 | 它有没有能绑定到具体来源片段的断言，而不只是分类需要？ | 存在来源与可引用片段 |
| Q3 可判别 | 有没有一个问题能把它与全部相邻类型分开？ | 只问一件事，不问两件 |
| Q4 可独立承载 | 它的字段组是否不被任何既有类型完全覆盖？ | 存在仅它需要的字段 |

### `family` 的准入结论：四问全部成立，保留为 Level-1

| 问 | 结论 | 原语料原文片段 |
|---|---|---|
| Q1 可指认 | 成立 | 对象边界：「**有据家族／支系；不以同姓或受雇推定成员**」；登记数 98，固定目录 `families/` |
| Q2 可取证 | 成立 | 字段「联姻」要求「时间；婚姻双方人物；相关家族／支系；**证据，不仅列两个家族名**」；字段「称号与继承」同样要求「证据」 |
| Q3 可判别 | 成立 | 边界铁律：「不预设始祖、完整族谱或世代连续性；**同姓不证明同族，联姻不合并两个家族**」 |
| Q4 可独立承载 | 成立 | 独立字段组「起源与支系」「称号与继承」「联姻」「财产与收藏」，institution 的「创设与组织／负责人／成员」无法覆盖继承与联姻 |

补充事实：`〔诊断数据〕` 第一章课件（《第1章 史前时代》）无任何具名家族对象，`family` 的全部证据来自原语料，不来自课件。这不构成取消理由——准入看的是对象能否被指认与取证，不是看某一章课件是否覆盖。

`〔诊断数据〕` 26 条样本中 2 条为 family，均为有称号与封地的贵族家族，因此收缩后的枚举为 `noble_family` 与 `other`；其余候选（dynastic_house / merchant_family / craft_family / clan）进 Other 池。

### 删除 `dynastic_house` 后的连带修改

删除该值是为了消除与 `polity.dynasty` 的同词不同层冲突。与之绑定的判别规则 R2 已同步改写（见下节）：王朝**政权**归 `polity.dynasty`，王朝**家族**按 `family` 的轴判定——有世袭称号即 `noble_family`，否则 `other`，并在正文写明其王朝身份。`〔会话推演〕`

---

## 四、判定问题与相邻类型判别

每类只有一个 `decision_question`，见 `taxonomy-registry.yml`。以下 R1–R9 只处理**相邻类型对**，每对一个问题。编号按冲突被裁定的顺序排列，R1 与 R2 分别绑定本轮的两处删值。

### R1 `publication` ↔ `archive`

> **这份材料是作者写作并出版的，还是某一活动、机构或个人留下、未经过出版流程的原始记录？**

- 正例：*Patrons and Painters* 有作者、出版社、版次、ISBN/OCLC → `publication.monograph`；Montaiglon 通信集为编者汇辑的往来书信 → `archive.letter_collection`。`〔诊断数据〕`
- 反例：把「有题名与责任者」等同于 `publication`——原始记录同样可以有题名与责任者，出版流程才是分界。
- 反例：把 `type: archive` 直接用在书稿上。`〔诊断数据〕` 26 条样本中有 1 条如此，登记时按本规则纠正，不改原文件。

**原语料 584 条实践与 6 个值的映射**（`〔原语料〕` 边界原文：「archive 包含档案和学术文献；未出版不妨碍登记。**原件、抄本、刊本、转引分清**，读刊引不等于读手稿。」）：

| 原语料区分 | 归入 | 说明 |
|---|---|---|
| 原件 | `manuscript` | 手写原件，含草稿与信札底稿 |
| 抄本 | `transcript` | 原件的抄录本 |
| 档案 | `archival_record` | 机构或活动按程序留存的事务记录；类型标题即「文献与档案」 |
| 往来书信 | `letter_collection` | 编者汇辑的通信集 |
| 刊本 | **`publication`** | 已出版文本，按 R1 不属 archive |
| 转引 | **不是实体类型** | 「读刊引不等于读手稿」是证据强度问题，落 `evidence_status`，不设子类 |
| 抽印 | **默认 `publication.journal_article`** | 从已出版文本中单独抽出的部分，仍属已出版文本 |

**`offprint` 在 R1 下的归属**：默认归 `publication.journal_article`。仅当该抽印本作为某机构或个人档案的一部分被留存、且不构成独立书目身份时，才落 `archive.offprint`，并在正文写明留存主体。该值是本轮唯一在 archive 中标记为无语料登记支撑的值（见第六节）。`〔会话推演〕`

### R2 `family` ↔ `polity`

> **你要问的是谁统治这块领土，还是谁与谁有亲缘、称号与财产如何继承？**

- 正例：博尔盖塞家族（亲属与继承）与教皇国（统治结构与领土）分别建卡，用关系连接。`〔会话推演〕`
- 反例：因「王朝」一词把统治家族与其政权合并为一张卡。王朝政权归 `polity.dynasty`；王朝家族按 family 的轴判定。`〔会话推演〕`

### R3 `person` ↔ `family`

> **这是一个人，还是一群靠血缘或婚姻相连、可跨代延续的人？**

- 正例：Francis Haskell → `person`；Aldobrandini 家族 → `family`。`〔诊断数据〕`
- 反例：只建家族卡而不建成员的人物卡。成员各自建 person 卡，family 以 `contains` 连接。

### R4 `family` ↔ `institution`

> **成员是靠血缘或婚姻进来的，还是靠职位或章程进来的？**

- 正例：Borghese → `family`；Accademia di San Luca → `institution`。`〔诊断数据〕`
- 反例：把家户雇员按服务关系算作家族成员。`〔原语料〕` 边界原文：「家户雇员不因服务关系成为家族成员」。

### R5 `place` ↔ `polity`

> **你要回答的是「在哪」，还是「谁在统治」？**

- 正例：赞助发生地 → `place.city`；对赞助行使管辖的政权 → `polity`。`〔会话推演〕`
- 反例：同一城名先建 place、再建 polity 后合并。两张卡并存，不合并。

### R6 `architecture` ↔ `work`

> **它是可进入、承载使用空间的构筑物，还是可移动或独立成形的造物？**

- 正例：教堂本体 → `architecture`；教堂内的 Pesaro 纪念碑 → `work`。`〔诊断数据〕`
- 反例：把教堂连同内部作品建成一张 work 卡。`〔原语料〕` 边界原文：「教堂作为建筑地点、管理教堂的机构及其中安置的作品也分别建模」。

### R7 `work` ↔ `publication`

> **它是一件造物，还是一份被出版出来的文本？**

- 正例：祭坛画 → `work`；多卷图册 → `publication.serial_publication`。`〔诊断数据〕`
- 反例：把有 ISBN/版次的图册归 work。有书目身份即 publication。

### R8 `term` ↔ `procedure`

> **它进「X 是什么」，还是进「怎么做 X」？**

- 正例：caparra（定金）→ `term`；commission contracting → `procedure`。`〔诊断数据〕`
- 反例：把「定金支付」这个动作建成 term。动作归 procedure。

**双通时的裁决顺序（2026-11-27 补，依据第 2 章四例实测）**

有些对象既答得了「是什么」，也答得了「怎么做」。此时不再靠单一问句，按下列顺序收敛：

1. **材料是否给出可执行的步骤序列？** 是 → `procedure`。判据是「有先后、有输入产出」，不是「出现动词」。
2. 否则，**材料是否只把它当作名称或分类来指认**？是 → `term`。
3. 两者兼备且无法收敛 → 进**类型层待定池 6.2**（不是 6.1）。理由：6.1 的前提是「已确定类型、只缺子类值」，而这里连类型都未定。
4. **跨层对象**（同一对象同时是书、是标准、是方法，如《考工记》）：先判**对象本体**——书 → `publication`；其标准/方法属性写进正文 2.2 的论证，**不另立 term 或 procedure 卡**。
   - 通用原则「同一现实对象在不同研究问题下各建一张卡」在此**受一个条件限制**：只有当不同研究问题指向**不同证据跨度**（例如同一机构在不同文献里留下互不重叠的记载）时，才另立卡并用关系连接。
   - 若全部研究问题都落在**同一段文本**上，**本体卡唯一**，其余属性写正文。判据是「证据是否可分离」，不是「问题是否不同」。

实测记录：范铸法（材料给全步骤 → `procedure`）、泥条盘筑法与模制法（只给名称与用途、无步骤 → `term`，待证据补足后再议）、彩陶两道工序（「两道工序」+ 分工 → `procedure`）、《考工记》（书本体 → `publication`，检验功能入正文）。

### R9 `procedure` ↔ `event`

> **它是可重复的做法，还是一次性发生的事？**

- 正例：wood engraving → `procedure.manufacturing`；Guercino 图像询问（1665）→ `event`。`〔诊断数据〕`
- 反例：把「克里米亚卫生改革」当单点事件。它是跨时期过程，本轮无归属，进 Other 池（见第六节）。

---

## 五、枚举值的支撑与严格模式

枚举值的**合法性**由 `axis`、`decision_question` 与准入四问裁决，不由历史登记裁决。原语料登记只是既成事实依据，不是合法性依据；契约外的历史登记不得因此被洗成终版枚举。

`taxonomy-registry.yml` 的 `designed_sub_types` 单列**无原语料登记支撑**的值，含三类来源：

1. 仅课件支撑（例：`architecture.dwelling`，据 `〔课件《第1章 史前时代》·简介〕`「搭建房屋保护人们免受自然环境的侵害」、`·最早的工具`「制造房屋和船舶所用的木材」、新石器时代段「建造固定居所的定居社群」）。
2. 仅会话推演设计（例：`polity` 的全部值；原语料无 polity 类型，其对象在 `〔原语料〕` 中登记于「机构与政治实体」，标题原文：「机构与政治实体 `institution`」，边界原文：「国家、共和国、政府等政治实体使用此类」）。
3. 两者皆无。

该列表是**严格模式的单列债务**，不阻断登记，也不触发自动改写。它只回答一个问题：这个值目前有没有真实卡片在支撑。

`polity` 的存在理由是「具有统治结构的实体」。它从 `institution` 分出，避免把「谁在统治」压进「什么机构」；文明与文化圈不满足「统治结构」判据，进 Other 池。

---

## 六、两处 Other 池

系统里有两个不同的「放不进去」的登记位。混淆这两个会让对象被迫塞进一个错误的 `type`，或者被误算成第 13 类。

| | 6.1 子类层 Other 池 | 6.2 类型层待定池 |
|---|---|---|
| 判据 | 已确定属于某一 `type`，只是没有现成的 `sub_type` 值 | 十二类逐一排除后仍判不出属于哪一类 |
| 落点 | `sub_type: other`，卡片照常建在 `04-knowledge/units/<type>/` | `04-knowledge/structure/taxonomy/other-pool.yml` |
| 是否建卡 | 建卡 | **不建卡** |
| 是否计入类型统计 | 计入（它是该类的一张卡） | **不计入**（不在 `units/` 下） |
| 触发后续动作 | 不设阈值，出现真实卡片即可重议 | 有阈值，达到后必须做涌现判断 |

### 6.1 子类层 Other 池

- **落池方式**：`sub_type` 写 `other`，并在正文首句写明具体类别词。
- **进池的三种情形**：无登记支撑的新增值；被删除但仍有真实对象的值；该类型内一条轴安不下的值。
- **出池条件**：出现真实卡片，且能被该类型的一个 `decision_question` 稳定区分。不设数量阈值，判据是「能否稳定区分」。
- **裁决时机**：池内条目留到第 4 步用真实卡片裁决；本轮不裁决。`〔会话推演〕`

本轮进池条目：

| 类型 | 池内条目 | 原因 |
|---|---|---|
| `family` | dynastic_house / merchant_family / craft_family / clan | 原语料只出现贵族家族一类 |
| `place` | design_institution（已删值） | 职能不是空间单位，改由 `institution` 按职能轴承接 |
| `institution` | design_institution（无此值） | 设计院校落 school / university；其他设计机构落 other |
| `work` | 全部候选轴 | 轴未定，见第七节 |
| `term` | atlas 一类出版体裁 | 出版体裁归 `publication`，不复制到 term |
| `person` | 考古学家、人类学家 | 原语料无职业登记值；见第八节盘点 |

`〔诊断数据〕` B3 核查结果：原语料 person 卡片中不存在考古学家的登记值（26 条样本的 person 卡仅有 scholar 一处登记；课文中的考古学家与人类学家在卡内以职业履历描述，不构成子类），故不新增值，进 Other 池。

原表里 `polity.civilization` 与「跨时期过程」两项已改判为类型层问题，移入 6.2。

### 6.2 类型层待定池

它不是第 13 类知识元，也不是任何类型的子类。分析后十二类无法归入的对象收入其中。

- **落点**：`04-knowledge/structure/taxonomy/other-pool.yml`。放在 `structure/` 而不是 `units/` 是刻意的——`audit_repo.py` 的 `discover_unit_types()` 只扫描 `units/` 下的目录，因此本池在结构上无法被统计成第 13 类。
- **不建卡**：池内对象没有 `04-knowledge/units/` 下的文件，没有 frontmatter，不进任何类型、目录或健康度统计。
- **保留完整记录**：每个对象记名、说明、归并标签（`proposed_kind`）、来源与定位、以及**十二类逐一排除的理由**（至少写下最接近的几类及排除原因）。排除理由比对象本身更重要——它是后续涌现判断的依据。
- **进池条件**：十二类各自问一遍 `decision_question` 都过不了。只是缺 `sub_type` 值的，走 6.1，不进本池。
- **不入池的**：能被任一类型的 `decision_question` 稳定区分的对象，即使字段还没写全，也按其类型建卡。

**涌现阈值**（用户于 2026-11-20 指定，非会话推演）：

同一 `proposed_kind` 累计 **≥ 5 个同类项**，或覆盖 **≥ 3 个独立来源**，触发涌现判断。

独立来源的计法：不同的 `sources[].ref` 计为不同来源；同一 `ref` 的不同 `locator` 只算一个。阈值是触发条件，不是晋升条件——达到阈值只意味着必须做一次判断。

**达到阈值后的四种裁决**，必须写 `verdict_reason`：

| 裁决 | 含义 | 后续 |
|---|---|---|
| `new_type` | 晋升为新的第 N 类 | 走第十节生命周期，先写入 `04-knowledge/structure/taxonomy/type-candidates.md` |（按需创建，未产生相应候选或导航时不创建空文件）
| `new_sub_type` | 并入某一既有类型，作为其新子类 | 改 `taxonomy-registry.yml` 的 `sub_types` 与 `sub_type_questions` |
| `merge_into_existing` | 并入某一既有类型既有子类，不新增枚举值 | 只补卡，不改契约 |
| `stay_in_pool` | 继续留池 | **必须写明为什么现有十二类仍不成立**，不得只写「暂无合适类型」 |

未达阈值时 `verdict` 为 `undecided`，不需要理由。裁决时机与 6.1 一致：留到第 4 步用真实卡片裁决。

本轮池内状态：`〔诊断数据〕` 1 条（跨时期过程：克里米亚战争卫生改革），1 个独立来源，未达阈值，`undecided`。机械盘点见 `scripts/audit_other_pool.py`。

---

## 七、未定轴与临时状态：`work`

`work` 的 `sub_types` 为空，这是**临时状态**，不是永久设计。

- **定轴条件**（不使用数量阈值）：当出现**多种物质形态**上、`work` 现有的「作品类型／媒介／材质／技法」字段已能区分、但影响检索或比对的差异时，才定轴。字段够用就不定轴。
- **候选轴**（只作记录，不进契约）：按物质形态（器物／雕塑／绘画／版画／装置）；按制作方式（手工单件／批量生产／机械复制）。
- `〔原语料〕` 字段组已含「作品类型；媒介；材质；技法」，这是暂不定轴的依据：差异先由字段承载。

---

## 八、历史非法值的只读盘点

盘点范围：`知识元分析/知识元分析/` 下 `PNP-KU/知识元/*.md`（18）与 `INFO-KU/examples/*.md`（8），共 26 条。只读扫描，未修改任何文件。`〔诊断数据〕`

### 8.1 本轮删改产生的影响

| 删改项 | 历史登记数 | 分布 |
|---|---|---|
| `person.philosopher` → 并入 `scholar` | 0 | — |
| `institution.archive`（移除） | 0 | — |
| `place.design_institution`（移除） | 0 | — |
| `place.museum`（移除） | 0 | — |
| `place.school`（移除） | 0 | — |
| `event.historical_occurrence`（移除） | 1 | `INFO-KU/examples/event--crimean-war-sanitary-reform.md` |
| `family.dynastic_house`（移除） | 0 | — |
| `polity.civilization`（不移入枚举） | 0 | 原语料无 polity 类型 |

六处较早决定的删改中，五处历史登记为零；只有 `historical_occurrence` 有 1 条登记。

### 8.2 类型层的非法值

| 值 | 条数 | 分布 |
|---|---|---|
| `family` | 2 | `03-family-aldobrandini-family.md`、`04-family-borghese-family.md`（均在 PNP-KU） |
| `archive` | 2 | `11-archive-patrons-and-painters.md`、`12-archive-montaiglon-academy-correspondence.md`（均在 PNP-KU） |

这两组值在本轮契约下**已合法**，无需迁移；`11-archive-…` 的归类按 R1 应为 publication，登记时纠正。

### 8.3 子类层的非法值

| 值 | 条数 | 分布 |
|---|---|---|
| `design_work` | 1 | `INFO-KU/examples/work--pioneer-plaques.md` |

该值在新的 `work` 枚举下仍非法（`work` 暂不设值），进 Other 池，登记时改为不写 `sub_type`、正文写「金属信息板」。

### 8.4 处置原则

- **登记不阻断**：盘点结果只记录，不阻断任何流程。
- **不自动 `--fix`**：原文件一字不改。原语料是只读来源。
- **迁移成本**：`04-knowledge/units/` 现存知识元文件为 0，契约变更无卡片迁移成本。

---

## 九、Assertion & Evidence 层

| 元素 | 存储 | 格式 |
|------|------|------|
| `claim` | `04-knowledge/quality/claim-registry.yml` | YAML |
| `evidence` | `04-knowledge/quality/` | JSON |
| `source` | 嵌入 claim/evidence | 内联 |
| `citation` | 嵌入 source | 由 `domain-profile.md` 的 `citation_style` 决定 |

> claim 不作为 knowledge unit 目录存在。历史 `ideas/` 目录已归档至 `claim-registry.yml`。

---

## 十、生命周期

1. 十二类都归不进去的对象先进入类型层待定池 `04-knowledge/structure/taxonomy/other-pool.yml`（见第六节 6.2），不建卡、不直接写为正式类型。达到涌现阈值并裁定为 `new_type` 或 `new_sub_type` 后，才进入 `04-knowledge/structure/taxonomy/type-candidates.md` 候选队列。（按需创建，未产生相应候选或导航时不创建空文件）
2. 晋升或变更必须提供：现有类型无法表达的证据、正反边界样例、对层级与 relation 的影响、迁移映射与未解决项。
3. 子类变更的优先级为：新增子类 → 重命名 → 合并 → 删除。能由子类表达的差异不晋升为新类型。
4. 任何类型的重命名、合并或删除，必须写入 `06-runtime/governance/taxonomy-migration-map.json`。
5. 变更后必须重跑 `tests/test_taxonomy_registry.py`、`scripts/skill_registry.py` 与 `scripts/audit_repo.py --summary`，并把结论写入 `06-runtime/governance/system-upgrade-log.md`。分类相关检查可先跑 `scripts/audit_taxonomy_debt.py`。

---

## 十一、废弃类型

废弃类型及其目标见 `taxonomy-registry.yml` 的 `deprecated_types`。新项目不得再创建这些类型；历史数据按映射迁移。

---

## 十二、校验

- `taxonomy-registry.yml` 是唯一枚举源；`taxonomy.md` 不得复制类型表或 `sub_type` 枚举。
- 目录存在性与 `scripts/audit_repo.py` 的 `TYPE_DIR_MAP` 必须与 yml 一致。
- `axis`、`decision_question` 与 `sub_type_questions` 必须覆盖全部类型与子类，由漂移测试机检。
- `designed_sub_types` 是严格模式单列，只报告不阻断。
- 类型层待定池必须留在 `04-knowledge/structure/taxonomy/other-pool.yml`，一旦出现在 `04-knowledge/units/` 下就会被统计成第 13 类；池内 `proposed_kind` 不得等于任何已登记类型名。
- 上述约束由 `tests/test_taxonomy_registry.py`、`scripts/audit_taxonomy_debt.py` 与 `scripts/audit_other_pool.py` 守卫；机械检查不能替代 Agent 的类型裁决。
