# 处理摘要 · 2025-design-history-ch01-prehistoric

> profile：`compact-v4`　｜　状态：`completed`　｜　完成日期：2026-11-27
>
> `completed` 只表示覆盖证明闭合，不表示候选已写入知识库，也不表示事实已外部验证。

## 一、范围

| 项 | 值 |
|---|---|
| 来源 | `02-sources/2025-design-history-ch01-prehistoric/` |
| 复读资产 | `working-copy.md`（145 行） |
| 权威原件 | `original.pdf`（10 页，仅作版本指纹与核对，不参与逐行覆盖） |
| 来源类型 | 教材章节／课程讲义扫描件；作者、出版社、出版年等信息未载 |
| 语言 | 简体中文 |

## 二、覆盖结果

| 指标 | 值 |
|---|---|
| source block 总数 | 58 |
| 已复读 block | 58 |
| 未复读 block | 0 |
| 无候选审阅的 block | 0 |
| 覆盖资产数 | 1 |
| 覆盖行数 | 145 / 145 |
| 行跨度缺口 | 无（1–145 连续） |
| semantic unit | 20 |

覆盖按 block 行跨度并集逐行闭合，不以块数代替全文覆盖。图版、图注、版权行、参考文献均逐块登记，未被跳过。

## 三、候选与对象级准入

六个候选全部通过对象级四问（断言 / 端点 / 区分 / 角色），结论记在 `candidate-ledger.jsonl` 的 `payload.admission`。

| 候选 | 对象 | 角色 | 类型裁决 | 状态 |
|---|---|---|---|---|
| c001 | 路易斯·利基 | actor | person / scholar | applied |
| c002 | 奥杜韦文化 | subject | **term / classification（R8）** | applied |
| c003 | 勒瓦卢瓦技术 | subject | **procedure / manufacturing（R8）** | applied |
| c004 | 三时代系统 | subject | **term / classification（R8，合并第 16、81 行）** | applied |
| c005 | 克里斯蒂安斯泰恩森·托姆森 | actor | person / scholar | applied（name 标 needs_evidence） |
| c006 | 丹尼尔·威尔逊 | actor | person / scholar | applied |

**R8 裁决**（`term ↔ procedure`：「它进「X 是什么」，还是进「怎么做 X」？」）：

- 奥杜韦文化、三时代系统回答「是什么」，不能填进「怎么做 X」→ `term.classification`
- 勒瓦卢瓦技术回答「怎么做」→ `procedure.manufacturing`

**c004 的两处叙述已合并**：第 16 行给出划分依据（石头、青铜、铁），第 81 行给出建立者（托姆森）、目的（古器物分类体系）与传播（威尔逊）。两处互不矛盾，第 81 行是补充而非替代。

**未被立为候选的对象**见 `mention-register.md`：9 个 `apparatus`（版权方、书目作者、被引作者）判 `reject`；7 个判 `pending`（理论提出者、观点作者、生物分类单元）。

## 四、写回情况

| 结果 | 数量 | 说明 |
|---|---:|---|
| applied | 6 | 见上表，卡片路径见 `candidate-ledger.jsonl` 的 `decision.reason` |
| no_delta | 0 | — |
| deferred | 0 | — |
| rejected | 0 | — |

六张卡片的正文均按证据量如实书写：只有一句证据的，论证节写「本节不成立」；关系一律暂缓，理由写在各自卡片的「关系判读说明」——受控词表中没有「发现」「总结」「模仿」类谓词。

## 五、异常与遗漏

复读中发现 working-copy 相对 PDF 文本层共 **4 处文本损失**，均已记入对应 semantic unit 的 `loss_notes`：

| 编号 | 位置 | 现象 |
|---|---|---|
| 1 | 第 12 行 | 段落中断于「就像我」，后续文字缺失 |
| 2 | 第 26 行 | 段首缺字，承接上一页的句子不完整 |
| 3 | 第 120 行 | 断于「它们是根」，与第 126 行拼接 |
| 4 | 第 126 行 | 段内混入他处文字，语义不连续 |

处置裁决见 `02-sources/2025-design-history-ch01-prehistoric/source.md` 的「文字损失处置」节。本包没有任何候选引用到这些位置。

## 六、语义验收（Agent 复读结论）

| 项 | 值 |
|---|---|
| 复读状态 | `accepted_with_findings` |
| 复读者类型 | agent |
| 复读者标识 | `agent:claude-code` |
| 复读日期 | 2026-11-27 |
| 来源版本 | 见 `manifest.json` 的 `input_fingerprint` |
| 遗漏数 | 4 |

**验收边界**：覆盖全部正文段落、章节标题、图注、版权行与参考文献条目，并逐块与 `original.pdf` 文本层比对过关键处；**不覆盖**图片内容本身的视觉判读、候选的事实外部验证、类型边界的最终裁决。已知 4 处文本损失，故为 `accepted_with_findings`。

## 七、未解决项

1. working-copy 的 4 处文本损失未回填——`02-sources/` 只追加，处置见 `source.md`。
2. c005 的 `name_en` 标 `needs_evidence`：材料中译名含三个成分，括号内英文名只有两个，两者不对应，未补全。
3. 六个候选的 Wikidata 证据全部 `blocked`（两人 `conflicting_fields`、一人 `no_search_results`），`evidence_status` 未回写，卡片仍为未验证状态。
4. 关系全部暂缓：受控词表缺「发现」「总结」「模仿」类谓词。
5. 来源书目信息未载，所有卡片的 `citation` 只能写「信息未载」。
