# 命名规范 v0.1

> 适用于目录、文件、ID、来源 doc-id 与结构节点。

---

## 一、目录

```text
数字前缀 + 英文 kebab-case

根级：
  00-config/
  01-sources/
  02-cards/
  03-structure/
  04-quality/
  05-outputs/
  06-runtime/

阶段：
  .agents/skills/01-capture/
  .agents/skills/02-distill/
  .agents/skills/03-classify/
  .agents/skills/04-verify/
  .agents/skills/05-use/
```

禁止：中文目录名、空格、`temp` / `final` / `old` / `new` 这类命名。

---

## 二、文件

统一 kebab-case：

```text
correct: source-taxonomy.md, card-schema.md, relation-index.yml
wrong:   Source_Taxonomy.md, 最终版.md, temp-card.md
```

卡片文件：

```text
02-cards/<plural>/<slug>.md
```

---

## 三、卡片 ID

```text
id = <type>/<slug>
```

示例：

```text
term/choropleth-map
person/charles-joseph-minard
work/minard-napoleon-march-1869
event/1854-broad-street-cholera-outbreak
```

规则：

- `slug` 必须与文件名去掉 `.md` 后完全一致。
- ID 全局唯一；跨类型同名不受影响（`term/x` 与 `procedure/x` 可共存）。
- 禁止在 slug 中重复类型后缀：`works/foo-work.md` ❌。

---

## 四、各类型 slug 规则

| 类型 | 规则 | 示例 |
|---|---|---|
| person | 名-姓（小写、连字符） | `adam-dant.md` |
| institution | 机构英文名 | `british-library.md` |
| place | 英文地名；不与上级地点重复 | `london.md` |
| work | 作品名 + 年份后缀（有日期时） | `minard-napoleon-march-1869.md` |
| publication | 书名/文章名，不加 `-book` / `-publication` | `semiology-of-graphics.md` |
| term | 英文名词 | `choropleth-map.md` |
| procedure | 动名词/动作形式 | `choropleth-mapping.md` |
| event | 日期 + 事件描述 | `1854-broad-street-cholera-outbreak.md` |

年份后缀：

```text
精确年份：-1869
年代范围：-1849-1854
世纪描述：19th-century-national-statistics-movement
无确切日期：可省略
```

同名区分：

- term vs procedure：名词 vs 动名词（`choropleth-map` / `choropleth-mapping`）。
- 同一类型内同名：必须是不同实体，用更完整的名称消歧。

---

## 五、来源 doc-id

```text
图书/论文/学位论文：YYYY-author-keyword
网页：web-YYYY-keyword
档案：archive-institution-id
数据库：db-name-keyword
口述/音视频：oral-YYYY-interviewee
实物/展览：object-institution-id
```

示例：

```text
2024-dant-information-visualization
web-2024-moma-exhibition
archive-bnf-ms-fr-1234
```

规则：

- 全局唯一。
- `source.md` 内的 `doc_id` 必须与目录名一致。
- 同一来源的不同版本共用 doc-id，用 `edition` 区分。

---

## 六、结构节点 ID

```text
domain/<slug>
dimension/<slug>
theme/<slug>
topic/<slug>
```

节点文件：

```text
03-structure/domains/<slug>.md
03-structure/dimensions/<slug>.md
03-structure/themes/<slug>.md
03-structure/topics/<slug>.md
```

主题代码（如 `A.1`、`B.2`）可作为 `code` 字段，但不作为文件名。

---

## 七、禁止

- 中文文件名、拼音文件名、空格、特殊字符（slug 只允许 `a-z0-9-`）。
- 在文件名中重复类型后缀。
- 用 `doc-id` 作为卡片文件名前缀。
- 用 `related`、`temp`、`old` 作为正式字段或文件名。
- 同一对象因类型标签不同重复建档。
