# 知识源分类 — 双轴体系 v0.1

> 本文件是 `01-sources/` 的唯一分类权威。
> 每条来源在 `01-sources/<doc-id>/source.md` 登记；`01-sources/_catalog.md` 是自动生成的总表。

---

## 一、为什么双轴

单一“类型”分类无法同时回答两个问题：

- **它是什么载体？**（书、论文、档案、网页……）
- **它在证据链上有多强？**（一手、二手、三手、派生）

因此每条来源同时记录：

```text
轴 A：source_type   载体类型
轴 B：evidence_tier 证据层级
辅助：authority / independence / access_status / verification
```

---

## 二、轴 A：载体类型（受控词表）

| 值 | 中文 | 典型对象 | 常见标识 |
|---|---|---|---|
| `book` | 图书 / 专著 | 学术专著、图录、工具书、教科书 | ISBN |
| `journal-article` | 期刊论文 | 同行评议论文、学刊文章 | DOI |
| `thesis` | 学位论文 | 硕士、博士论文 | 机构库 URL |
| `archive` | 档案 / 手稿 | 档案馆藏、书信、手稿、会议记录 | 馆藏号 |
| `web` | 网页 / 在线文章 | 机构页面、在线展览、博客、新闻 | URL + 访问日期 |
| `image-map` | 图像 / 地图 / 图表 | 单幅图像、地图、海报、信息图 | 馆藏号 / 图版号 |
| `database` | 数据库 / 数据集 | 馆藏库、统计库、数据集 | 数据库名 + 查询式 |
| `oral-av` | 口述 / 音视频 | 访谈、讲座、纪录片 | 录音/视频编号 |
| `object-exhibition` | 实物 / 展览 | 原件、展陈、物质文化对象 | 藏品号 / 展览名 |
| `report-standard` | 报告 / 标准 | 白皮书、技术报告、行业标准 | 报告号 / 标准号 |
| `other` | 其他 | 无法归入以上类型 | 必须在 `notes` 说明理由 |

新增载体类型先进入“候选载体”表，不直接扩张正式词表。

---

## 三、轴 B：证据层级

| 值 | 中文 | 判断标准 | 例子 |
|---|---|---|---|
| `primary` | 一手 | 原始材料、当事人记录、档案、原作、同期出版物 | 设计师手稿、原始地图、当时报纸 |
| `secondary` | 二手 | 学术研究、评论、综述、后人编目 | 研究专著、期刊论文、展览图录 |
| `tertiary` | 三手 | 百科、教科书、索引、数据库摘要 | 百科条目、教材、馆藏目录摘要 |
| `derived` | 派生 | 模型整理、转引、无法回溯的二手概述 | AI 摘要、未注明出处的转述 |

判断顺序：

1. 它是否是事件/对象的**原始产物**？是 → `primary`。
2. 它是否由研究者**基于原始材料**写成？是 → `secondary`。
3. 它是否只是**汇总或索引**他人材料？是 → `tertiary`。
4. 它是否**无法回溯到具体来源**？是 → `derived`。

> `derived` 与 `model_knowledge` 不得单独支撑 `externally_verified`。

---

## 四、辅助字段

```yaml
authority: peer_reviewed | scholarly_press | institutional | reference_work | open_web | model_knowledge
independence: independent | derivative | unknown
access_status: acquired | partial | metadata_only | unavailable
verification: unverified | source_backed | partially_verified | externally_verified | model_supported
```

| 字段 | 含义 | 规则 |
|---|---|---|
| `authority` | 发布方的权威类型 | 同行评议 > 学术出版社 > 机构 > 参考工具 > 开放网页 > 模型知识 |
| `independence` | 是否独立于其他来源 | 转引、同源转载记为 `derivative`；不确定记 `unknown` |
| `access_status` | 获取程度 | `acquired` 表示可读取全文；`metadata_only` 只看到书目信息 |
| `verification` | 该来源参与验证后达到的最高状态 | 由 `verify` 阶段填写，不在登记时猜测 |

---

## 五、来源记录格式

路径：`01-sources/<doc-id>/source.md`

```markdown
---
doc_id: 2024-author-keyword
title: 完整标题
source_type: book
evidence_tier: secondary
authority: scholarly_press
independence: independent
language: en
author: Author Name
year: 2024
publisher_or_repository: Publisher / Archive / Institution
edition: ""
identifier:
  doi: ""
  isbn: "978-..."
  url: ""
  call_number: ""
access_status: acquired
citation_chicago: "Author. Title. Place: Publisher, 2024."
file_assets:
  - path: 01-sources/2024-author-keyword/fulltext.pdf
    role: fulltext
fingerprint:
  mode: text_crlf_to_lf_v1
  sha256: "<逐文件哈希见 assets.json>"
notes: ""
---

## 登记说明

- 来源获取方式：
- 版本与版次：
- 分类调整记录：
```

同一目录下的原始文件保持原样；`assets.json` 可记录逐文件哈希：

```json
{
  "mode": "text_crlf_to_lf_v1",
  "files": {
    "fulltext.pdf": "sha256:..."
  }
}
```

---

## 六、分类调整规则

1. 分类变化只改 `source.md` 与 `_catalog.md`，不覆盖原始文件。
2. 每次调整在 `notes` 写：`原值 → 新值；理由；日期；调整者`。
3. 新增 `source_type` / `evidence_tier` 值先进入候选表；至少 3 条来源反复需要才晋升。
4. 同一来源的不同版本共用 `doc_id`，用 `edition` / `version_note` 区分。
5. `source_type` 与 `evidence_tier` 相互独立：一本二手研究专著是 `book` + `secondary`；一张原始地图是 `image-map` + `primary`。
6. 不确定时使用最保守的可辩护值，并在 `notes` 保留疑点。

### 候选载体

| 候选值 | 首次出现 | 理由 | 状态 | 晋升条件 |
|---|---|---|---|---|
| （暂无） | | | | |

### 候选证据层级

| 候选值 | 首次出现 | 理由 | 状态 | 晋升条件 |
|---|---|---|---|---|
| （暂无） | | | | |

---

## 七、总表规则

`01-sources/_catalog.md` 的 AUTO 区由 `tools/build_index.py` 生成，列：

```text
doc_id | 标题 | 载体 | 证据层级 | 权威 | 获取 | 年份 | 卡片数
```

- 手工备注写在 AUTO 区外。
- `build_index.py --check` 会阻断总表与磁盘不一致。
- 卡片数按 `02-cards/` 中 `sources[].doc_id` 的引用去重统计。

---

## 八、验收

- 每个来源目录都有可解析的 `source.md`。
- `doc_id` 与目录名一致，且全局唯一。
- `source_type`、`evidence_tier`、`authority`、`independence`、`access_status` 均在受控词表内。
- `access_status: acquired` 时至少有一个 `identifier` 或 `publisher_or_repository`，并建议提供指纹。
- 分类调整有记录，不静默改类。
