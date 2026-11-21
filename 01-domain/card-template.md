# Knowledge Unit 卡片模板 v1.0

> 本文件是**可填空的壳**，不是契约。字段规则、证据规则、未知写法一律见 [`fields.md`](fields.md)，本文件不重复任何一条规则。
>
> **尖括号 `<…>` = 占位符**，标明该处填什么类型的值。`（eXX）` = 证据编号。
>
> **本文件中所有括号内容均为示意占位，非真实语料。** 不构成任何具体书目、页码、人名或史实。
>
> 下面的围栏代码块是模板本体。复制到卡片时只保留 **YAML 头**与**三段正文**，围栏本身不进入卡片。

---

## 使用说明

1. **无内容的节整节删除**，不留空标题、不留空行占位（`fields.md` 第二节）。
2. **未知只写三个词**：`未核` / `未载` / `不适用`（`fields.md` 4.4）。
3. **`null` 只允许出现在 `sources[].location`**，且必须与 `source_file_status` 成对（`fields.md` 4.3）。
4. **不得添加**回写三项（`evidence_status` / `confidence` / `consensus`）与派生九项（`source_count` / `updated` / `version` / `last_verified` / `review_due` / `verification_level` 等），也不得为它们留空位（`fields.md` 1.3、1.4）。
5. 正文条目行末只用 `（eXX）` 全角括号；完整定位只在「证据」小节展开（`fields.md` 4.2）。

| 模板小节 | 对应 `fields.md` |
|---|---|
| YAML 头 · 身份 | 1.1、1.2 |
| YAML 头 · 分类 | 1.1、1.5 |
| YAML 头 · 来源 / 层级 / 关系 | 2.4 |
| 描述 | 第一段 |
| 内容 · 陈述 / 论证 / 反例 | 2.1 / 2.2 / 2.3 |
| 证据与限制 · 证据 / 关系判读说明 / 未解决项 | 3.1 / 3.2 / 3.3 |

---

## 卡片本体

```markdown
---
# ── 身份 ──────────────────────────────────────────────
title: "<中文名>（<English Name>）"
name_en: "<English Name>"
name_original: "<原文名>"
language_original: "<ISO 639-1 语言代码>"
translation_note: "<转写或译名所依据的来源与不确定性>"

# ── 分类 ──────────────────────────────────────────────
type: <取 taxonomy-registry.yml v2 的 types 之一>
sub_type: <取该类型 sub_types 之一；无合适子类写 other>

# ── 来源 ──────────────────────────────────────────────
sources:
  - <按 knowledge-unit-field-contract.md §三 的条目结构填写>
  - <每条来源一个条目，至少 1 条>

# ── 层级 ──────────────────────────────────────────────
topic_memberships:
  - <按 hierarchy-field.md §二 的条目结构填写>
# 五级层级字段（primary_domain 等）的键位见 hierarchy-field.md §二，位于本头部顶层。

# ── 关系 ──────────────────────────────────────────────
relations:
  - <按 relation-types.yml 与 knowledge-unit-field-contract.md §二 的条目结构填写>

# ── 生命周期 ──────────────────────────────────────────
created: <YYYY-MM-DD>
---

## 描述

<对象边界：包含什么、不包含什么。1–3 句。>（e01）

<指认依据：凭什么认定它就是它。>（e01）

## 内容

### 陈述

- <来源直接支持的事实性内容>（e01）
- <来源直接支持的事实性内容>（e02）

### 论证

- <由此推出的意义与因果；须标明这是判断>（e01）
- <由此推出的意义与因果>（e03）

### 反例

- <已被排除的旧说，及否定它的证据>（e04）
- <仍开放的争议：分歧双方与各自依据>（e03）（e05）

## 证据与限制

### 证据

（e01）「<逐字引文>」　[<来源编号>, <定位>]　<claim 条目引用>　<状态>

（e02）「<逐字引文>」　[<来源编号>, <定位>]　<claim 条目引用>　<状态>

### 关系判读说明

- <判读结论：放行 / 拒绝>——理由：<一句话>——指向 relations 条目：<条目编号>

### 未解决项

- <待办编号>：<一句指向>
```

---

## 两处易错点的写法示意

**条件身份项**：`name_original` 不适用时，`language_original` 与 `translation_note` 一并**整段不出现**，不写空值、不写「未核」。三者互绑但各自判断（`fields.md` 1.2、4.4）。

**定位缺失**：只在 `sources` 条目内部处理，形如 `location: null` 与 `source_file_status: needs_precise_source_file` **成对出现**；`evidence_ref.doc_id` 仍必须有值（`fields.md` 4.3）。

```yaml
sources:
  - <来源条目>
    # 定位缺失时，该条目内：
    #   location: null
    #   source_file_status: needs_precise_source_file
```

以上两处仅为写法示意，不构成额外规则。规则仍在 `fields.md`。

---

## 本文件不做什么

- 不定义任何字段的语义、必填性、值域或证据要求——全部在 `fields.md`
- 不重复 `sources` / `topic_memberships` / `relations` 的子字段结构——全部引用各自权威文件
- 不提供实例数据——所有占位符均为示意，非真实语料
- 不包含回写字段与派生字段
