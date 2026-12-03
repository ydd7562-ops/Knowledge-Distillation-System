# 知识卡片契约 v0.1

> 本文件是 `02-cards/**/*.md` 的唯一字段与正文权威。
> 8 类卡片：person、institution、place、work、publication、term、procedure、event。
> 结构节点、claim、output 不使用卡片 `type`。

---

## 一、8 类卡片与目录

| type | 目录 | 一句话定义 | 判断边界 |
|---|---|---|---|
| `person` | `02-cards/persons/` | 可被指认为个人的行动者 | 设计师、学者、艺术家、工程师、哲学家 |
| `institution` | `02-cards/institutions/` | 具有组织结构与制度目标的实体 | 博物馆、图书馆、学校、出版社、报社、研究机构 |
| `place` | `02-cards/places/` | 地理坐标点或空间位置 | 城市、区域、遗址、机构所在地 |
| `work` | `02-cards/works/` | 可被观看、分析或复制的视觉/物质对象 | 作品、设计物、地图、图表、建筑 |
| `publication` | `02-cards/publications/` | 具有书目身份的文本出版物 | 专著、论文、宣言、报告、编著 |
| `term` | `02-cards/terms/` | 稳定术语、概念名称、设计原则 | 回答“是什么” |
| `procedure` | `02-cards/procedures/` | 可执行、可复用、可传授的操作性知识 | 回答“怎么做” |
| `event` | `02-cards/events/` | 特定时间、地点、参与者的历史发生项 | 单一事件；大型过程归 topic/theme |

> 一个对象能自然容纳多个卡片时，应提升为结构节点，而不是建一张“大卡”。
> 类型不是身份依据；同一现实对象不得因类型标签不同重复建档。

---

## 二、通用 frontmatter

所有卡片必填：

```yaml
id: <type>/<slug>                 # 如 term/choropleth-map
title: 中文名（English Name）
name_en: English Name
type: person | institution | place | work | publication | term | procedure | event
summary: 1–3 句，说明对象边界与本体系相关性
sources:
  - doc_id: 2024-author-keyword
    location: "chapter / page / figure / span"
    source_file: 01-sources/2024-author-keyword/fulltext.md
tags: []
structure:
  primary_domain: null
  primary_dimension: null
  primary_theme: null
  topic_memberships: []
confidence: low | medium | high
consensus: confirmed | disputed | tentative
evidence_status: unverified | source_backed | partially_verified | externally_verified | model_supported
source_count: 1
last_verified: null
review_due: null
created: YYYY-MM-DD
updated: YYYY-MM-DD
version: 1
```

可选字段（只在有真实内容时写入）：

```yaml
sub_type:
name_original:
language_original:
aliases: []
relations: []              # 镜像；正式关系以 04-quality/relation-index.yml 为准
weak_associations: []
authority_refs: []
hierarchy_scope_note:
```

### 字段规则

| 字段 | 规则 |
|---|---|
| `id` | 必须等于 `<type>/<文件名去 .md>`；全局唯一 |
| `type` | 必须在 8 类内，且与所在目录一致 |
| `summary` | 必填且非空；不得用“暂无”“待补充” |
| `sources` | 至少 1 条；`doc_id` 必须对应真实来源目录 |
| `source_count` | 等于 `sources` 中 `doc_id` 去重后的数量，不做 `+1` |
| `structure` | 可为空；一旦填写，引用目标必须存在 |
| `confidence` / `consensus` / `evidence_status` | 必须使用受控枚举 |
| `last_verified` | 允许 `null`；非空时必须为 `YYYY-MM-DD` |
| `version` | 从 1 开始，每次实质修订 +1 |

### 初始状态

新建卡片默认：

```yaml
confidence: medium
consensus: tentative
evidence_status: source_backed
```

如果没有可读取的来源，只能：

```yaml
confidence: low
consensus: tentative
evidence_status: unverified
```

---

## 三、类型专有字段

类型专有字段写入正文 `## 核心内容`，使用粗体键值对或小列表。只有来源支持时才写；缺失属于内容债务，不是结构错误。

### person

`name_original`、`language_original`、`name_zh`、`birth_death`、`nationality`、`occupation`、`period`、`contribution_scope`、`representative_works`、`representative_publications`、`influenced_by`、`influenced`

### institution

`official_name`、`institution_type`、`location`、`active_period`、`parent_institution`、`collections`、`roles`、`associated_persons`、`associated_works`

### place

`modern_name`、`historical_names`、`coordinates`、`spatial_scope`、`administrative_context`、`related_events`

### work

`title_original`、`creator`、`year`、`medium`、`format`、`dimensions`、`collection`、`image_assets`、`visual_features`、`design_analysis`

### publication

`title_original`、`author`、`publication_year`、`publisher`、`edition`、`doi`、`isbn`、`core_arguments`、`methodology`、`key_concepts`、`impact`

### term

`term_original`、`term_zh`、`definition`、`scope_note`、`broader_terms`、`narrower_terms`、`related_terms`、`translation_status`

### procedure

`action_name`、`steps`、`inputs`、`outputs`、`constraints`、`example_works`、`historical_context`

### event

`date`、`location`、`participants`、`cause`、`process`、`result`、`associated_works`、`source_basis`

---

## 四、正文固定六节

```markdown
## 描述 / 定义

<对象边界、与本体系的相关性。term 用“定义”，其余用“描述”。>

## 核心内容

<按类型填写专有字段。>

## 在结构中的位置

- primary_domain:
- primary_dimension:
- primary_theme:
- topic_memberships:
- role_in_structure:
- scope_note:

## 相关卡片

- [中文名（关系说明）](../../02-cards/<type>/<slug>.md)

## 证据与验证

- evidence_status:
- last_verified:
- source_count:
- limits:

## 参考文献

1. <Chicago 17th citation>
```

`## 相关卡片` 只是展示；正式关系以 `04-quality/relation-index.yml` 为准。

---

## 五、卡片门禁

1. `type` 在 8 类内，目录与 `type` 一致。
2. 至少 1 条真实 `sources`，`doc_id` 对应 `01-sources/<doc_id>/`。
3. `source_count` 等于实际去重绑定数。
4. 新卡默认 `medium / tentative / source_backed`；无来源时只能 `unverified`。
5. claim 不是卡片；structure node 不是卡片。
6. 不写空占位；空字符串不用于“占位完整”。
7. 单来源、QID、Wikipedia 页面、脚本通过都不能自动升为 `confirmed` 或 `externally_verified`。
8. `relations` 只作镜像；修改关系必须走 `04-quality/relation-index.yml`。
9. 合并、拆分、改名必须形成 exact change-set，并保留旧 ID 映射。

---

## 六、claim / relation / structure 的边界

| 对象 | 不是卡片 | 存放位置 |
|---|---|---|
| claim | “A 关于 B 说了什么”的断言 | `04-quality/claim-registry.yml` |
| relation | 两个卡片/结构节点之间的受控关系 | `04-quality/relation-index.yml` |
| domain / dimension / theme / topic | 组织多个卡片的层级节点 | `03-structure/` |
| output | 查询、写作、导出产物 | `05-outputs/` |

---

## 七、最小合法示例

```markdown
---
id: term/choropleth-map
title: 等值区域图（Choropleth Map）
name_en: Choropleth Map
type: term
summary: 用颜色或纹理编码行政单元统计值的专题地图。
sources:
  - doc_id: 2024-example-source
    location: "p. 12"
    source_file: 01-sources/2024-example-source/fulltext.md
tags: [cartography, statistical-map]
structure:
  primary_domain: null
  primary_dimension: null
  primary_theme: null
  topic_memberships: []
confidence: medium
consensus: tentative
evidence_status: source_backed
source_count: 1
last_verified: null
review_due: null
created: 2026-11-11
updated: 2026-11-11
version: 1
---

## 定义

...

## 核心内容

- **term_original**: choropleth map
...
```

---

## 八、验收

- `python tools/audit.py` 无 error。
- 每张卡片可被 `02-cards/_index.md` 收录。
- 卡片引用的来源、结构节点与关系目标均存在。
- 缺失字段进入内容债务，不以空占位掩盖。
