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

## 三、候选统计

| 候选 | 对象 | 拟议类型 | 状态 | knowledge_match |
|---|---|---|---|---|
| c001 | 路易斯·利基（Louis Leakey） | person / scholar | **approved** | novel |
| c002 | 奥杜韦文化 | term（待与 procedure 复核） | candidate | novel |
| c003 | 勒瓦卢瓦技术 | procedure | candidate | novel |
| c004 | 三时代系统 | term | candidate | novel |
| c005 | 克里斯蒂安斯泰恩森·托姆森 | person | candidate | novel |
| c006 | 丹尼尔·威尔逊 | person | candidate | novel |

现有知识筛查口径：受控库 `04-knowledge/units/` 为 0 张卡，`claim-registry.yml` 与 `relation-index.yml` 均为空数组，因此六个候选全部记为 `novel`，`target_refs` 为空。**这是空库下的筛查结果，不等于这些对象在外部世界没有既有研究。**

## 四、写回情况

| 结果 | 数量 | 说明 |
|---|---:|---|
| applied | 1 | c001 → `04-knowledge/units/persons/louis-leakey.md` |
| no_delta | 0 | — |
| deferred | 0 | — |
| 仍为 candidate | 5 | 未写回，理由见下 |

**其余五个候选本轮不写回**：

- c002 奥杜韦文化：`term` 与 `procedure` 的边界未定，贸然建卡会把「一个制造传统」压成「一个概念」。
- c003 勒瓦卢瓦技术：材料只给了一句工序描述，不足以支撑 `procedure` 的步骤字段组。
- c004 三时代系统：材料内两处叙述（第 16 行、第 81 行）需合并判断，尚未合并。
- c005 / c006 两位人物：与 c001 同段（第 81 行）且信息量相近，按一次只建一张试建卡的原则暂缓。

## 五、异常与遗漏

复读中发现 working-copy 相对 PDF 文本层共 **4 处文本损失**，均已记入对应 semantic unit 的 `loss_notes`：

| 编号 | 位置 | 现象 |
|---|---|---|
| 1 | 第 12 行 | 段落中断于「就像我」，后续文字缺失 |
| 2 | 第 26 行 | 段首缺字，承接上一页的句子不完整（proto-writing 段前半句缺失） |
| 3 | 第 120 行 | 断于「它们是根」，与第 126 行拼接 |
| 4 | 第 126 行 | 段内混入他处文字，语义不连续 |

这 4 处是**工作副本的缺陷**，不是原文的缺陷。凡涉及这 4 处的引用，必须回 `original.pdf` 复核后方可使用；本包没有任何候选引用到这些位置。

## 六、语义验收（Agent 复读结论）

| 项 | 值 |
|---|---|
| 复读状态 | `accepted_with_findings` |
| 复读者类型 | agent |
| 复读者标识 | `agent:claude-code` |
| 复读日期 | 2026-11-27 |
| 来源版本 | 见 `manifest.json` 的 `input_fingerprint` |
| 遗漏数 | 4 |

**验收边界**：本次复读覆盖全部正文段落、章节标题、图注、版权行与参考文献条目，并逐块与 `original.pdf` 的文本层比对过关键处；**不覆盖**图片内容本身的视觉判读（仅确认图像为图像资产、无文本）、不覆盖候选的事实外部验证、不覆盖其余五个候选的类型边界裁决。上述 4 处文本损失已知且已登记，因此为 `accepted_with_findings` 而非 `accepted`。

## 七、未解决项

1. working-copy 的 4 处文本损失是否回填——属来源侧问题，`02-sources/` 只追加，不在处理层修。
2. c002 的 `term` / `procedure` 边界未定。
3. c004 的两处叙述未合并。
4. 来源书目信息未载，任何卡片的 `citation` 都只能写「信息未载」，不能补齐。
5. `person` 的 `sub_type` 并列裁决规则于本轮同期补入契约（`taxonomy-registry.yml` + `fields.md` 1.5），c001 是该规则的首个适用对象。
