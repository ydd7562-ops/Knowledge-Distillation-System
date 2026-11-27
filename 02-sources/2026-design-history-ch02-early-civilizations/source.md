# 来源登记 · design-history-ch02-early-civilizations

> 本目录按 `02-sources/` 只追加规则建立。登记后不改写、不删除。

## 一、身份

| 项 | 值 |
|---|---|
| `doc_id` | `2026-design-history-ch02-early-civilizations` |
| 来源类型 | **教材章节 / 课程讲义**（MinerU 转换件 + PDF 文本层）。**不是正式出版物登记** |
| 章节标题 | 第 2 章 早期文明 |
| 章节副题 | （公元前 7000—公元前 900） |
| 印刷页码 | 未在文件内出现页码标记；PDF 共 20 页 |
| 正文语言 | 简体中文（含英文专名与术语） |
| 登记日期 | 2026-11-27 |

### 关于 `doc_id` 中的年份（与第 1 章同类陷阱）

`2026` 取自 `original.pdf` 的 `/CreationDate: D:20261127175644`，`/Creator` 与 `/Producer` 均为 **PDFium**。也就是说：

- 该 PDF 是 **MinerU 于 2026-11-27 生成的转换件**，不是原始排版 PDF；
- `2026` 是**转换日期**，不是出版年；
- 第 1 章 `2025-design-history-ch01-prehistoric` 的 `2025` 同理，也是 PDF 生成日期。

文件内**没有**作者、书名、出版社、出版年、ISBN。章标题与副题是唯一可用的身份信息。**本章 `citation` 一律写「信息未载」，不编造。**

**例外**：章末参考文献（`working-copy.md` L244–L276）本身含完整书目条目——7 种专著带作者/书名/出版社/年份，3 篇期刊论文带卷期，2 条网络资料带 `(accessed …)`。它们可用于测试 `citation` 全字段路径，但**材料对它们没有超出书目的独立陈述，不据此建 `publication` 卡**。

## 二、文件与哈希

| 文件 | 字节 | SHA-256 | 角色 |
|---|---:|---|---|
| `original.pdf` | 4,681,297 | `8f3329951dee6f5de4d4849e094bd535d59e81a84fe9031d2c7d87cf964bdd63` | **权威原件**（MinerU 转换件，20 页） |
| `working-copy.md` | 54,597 | `09839a844b9f56abd05cccf3b85005604e1398e606ef746385894a238be1046e` | **整理副本**（断词已修，逐段一行，277 行正文） |
| `original-extract.md` | 54,788 | `1df722ece8564c8da2a2ef1df052f28326db9daf80414cf6ce600ed182147edb` | **原始提取件**（MinerU 原样，保留断词与多余空行，367 行） |

来源文件位于 `F:\1A文献资料库\6第2章早期文明.pdf-ded65dbb-61d1-4cdf-a3cc-ae81c5a0605a\`：

- `7de2d43e-…_origin.pdf` → `original.pdf`
- `full.md` → `working-copy.md`
- `MinerU_markdown_202611271757189_31651f2f.md` → `original-extract.md`

同目录另有 `content_list*.json` / `layout.json` / `block_list.json` / `images/`，属 MinerU 中间产物，未复制、未使用。

## 三、可回访定位方式

| 方式 | 用法 |
|---|---|
| PDF 物理页 | `PDF p.1`–`p.20` |
| 章节 + 段首字串 | 如「`· 美索不达米亚` 节，段首「“文明”这个术语大体上是指」」 |
| `working-copy.md` 行号 | 每段一行，行号稳定（本文件全部定位以此为主） |
| `original-extract.md` 行号 | 校勘用，行号与工作副本不对应 |

## 四、文本层提取方式（供复核）

```bash
python -m pip install pypdf
python -c "from pypdf import PdfReader; r=PdfReader('original.pdf'); \
print('\n'.join(f'=== PAGE {i} ===\n'+(p.extract_text() or '') for i,p in enumerate(r.pages,1)))"
```

提取工具：`pypdf`。

## 五、断词差异表（`working-copy.md` 相对 `original-extract.md`）

扫描 `original-extract.md` 全文中「汉字 + 空格 + 汉字」共 **20 处**，逐处核对后：

- **5 处为行内断词修复**（下表），工作副本已合并；
- 其余为合法的词间空格（如「第2章 早期文明」）或原文的跨行边界，不属修复。

| # | `original-extract.md` 行 | 原样 | 工作副本 | 所在句 |
|---|---|---|---|---|
| 1 | L33 | 物品制 造 | 物品制造 | …都能将全部精力集中到物品制造上。 |
| 2 | L59 | 用硬 岩为材料 | 用硬岩为材料 | …神庙档案管理者用硬岩为材料，以圆柱体的形式… |
| 3 | L61 | 苏美尔以 及之外 | 苏美尔以及之外 | …钱币的使用开始在苏美尔以及之外的地区普及… |
| 4 | L65 | 穿过的孔 洞 | 穿过的孔洞 | …中间有一个可供车轴穿过的孔洞… |
| 5 | L152 | 用装 满稻草 | 用装满稻草 | …穷人只能勉强用装满稻草或羊毛的垫子… |

**权威性判定**：`original.pdf` 是权威原件；`working-copy.md` 与 `original-extract.md` 都是派生文本，两者不一致时**回 PDF 核对**。本文件的逐字引文一律回 PDF 文本层复核后写入。

## 六、与第 1 章的关系

| 项 | 说明 |
|---|---|
| 同书关系 | 本章是《世界设计史》第 2 章，第 1 章 `2025-design-history-ch01-prehistoric` 是同书第 1 章 |
| 显式互文 | `working-copy.md` **L220**：「其装饰方法正如第一章所提到的那样，将细绳按压到黏土坯上形成」（对应第 1 章第 110 行的绳文陶器装饰法） |
| 独立性 | **两个 `doc_id` 不等于两个独立来源**。按 `other-pool.yml` 的 `independent_source_def`，本章属同一 `ref`（同书）的不同 `locator`，`independence_group` 与第 1 章同组。裁决见 `06-runtime/governance/system-upgrade-log.md` |
| 对象重叠 | 第 1 章的 6 张卡（利基、托姆森、威尔逊、奥杜韦文化、三时代系统、勒瓦卢瓦技术）在本章**全部未复现** |

## 七、状态

| 项 | 状态 |
|---|---|
| 来源已登记 | 是 |
| 原文可打开 | 是（`original.pdf`，20 页） |
| 逐字可复制 | 是（`working-copy.md`，另见断词差异表） |
| 定位可回访 | 是（PDF 页 / 节段 / 工作副本行号） |
| 书目信息完整 | **否**（作者、出版社、出版年、ISBN 未载；章末参考文献的书目条目**不构成本章的书目信息**） |
| 已用于建卡 | 是（见 `03-processing/2026-design-history-ch02-early-civilizations/candidate-ledger.jsonl`） |
