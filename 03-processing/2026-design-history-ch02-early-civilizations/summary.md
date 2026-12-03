# 处理摘要 · 2026-design-history-ch02-early-civilizations

> profile：`compact-v4`　｜　状态：`completed`　｜　完成日期：2026-11-27
>
> `completed` 只表示覆盖证明闭合，不表示候选已写入知识库，也不表示事实已外部验证。

## 一、范围

| 项 | 值 |
|---|---|
| 来源 | `02-sources/2026-design-history-ch02-early-civilizations/` |
| 复读资产 | `working-copy.md`（278 行） |
| 权威原件 | `original.pdf`（MinerU 转换件，20 页，仅作版本指纹与核对） |
| 校勘副本 | `original-extract.md`（MinerU 原样，保留断词） |
| 来源类型 | 教材章节／课程讲义；作者、出版社、出版年、ISBN 未载 |
| 语言 | 简体中文 |

## 二、覆盖结果

| 指标 | 值 |
|---|---|
| source block 总数 | 130 |
| 已复读 block | 130 |
| 未复读 block | 0 |
| 无候选审阅的 block | 0 |
| 覆盖资产数 | 1 |
| 覆盖行数 | 278 / 278 |
| 行跨度缺口 | 无（1–278 连续） |
| semantic unit | 11 |

覆盖按 block 行跨度并集逐行闭合。正文、章节标题、图注（2.01–2.11）、版权行、参考文献四小节均逐块登记。

## 三、候选与对象级准入

20 个候选，全部通过对象级四问的「角色闸门」（`subject` / `actor` 可建卡）。其中 10 个本轮建卡，10 个维持 `candidate` 并写明待决理由。

| 候选 | 对象 | 拟判类型/子类 | 状态 |
|---|---|---|---|
| c001 | 苏美尔城邦 | polity / city_state | approved |
| c002 | 埃及王朝 | polity / dynasty | approved |
| c003 | 波斯帝国 | polity / empire | approved |
| c004 | 摩亨佐达罗 | place / archaeological_site | approved |
| c005 | 新石器时期的民居与泥房 | architecture / dwelling | approved |
| c006 | 图坦卡蒙陵墓的发现 | event / discovery | approved |
| c007 | 彩陶的制陶与上釉两道工序 | procedure / process | approved |
| c008 | 腓尼基造船的设计方式 | procedure / design_method | approved |
| c009 | 楔形文字泥板文书 | archive / archival_record | approved |
| c010 | 甲骨卜辞 | archive / manuscript | approved |
| c011 | 范铸法 | procedure（子类待 R8 裁决） | candidate |
| c012 | 泥条盘筑法与模制法 | procedure（R8 待决） | candidate |
| c013 | 《考工记》 | 跨三层（R8 待决） | candidate |
| c014 | 《死亡之书》卷轴 | archive ↔ publication（R1 待决） | candidate |
| c015 | 卡迭石之战 | event（证据不足） | candidate |
| c016 | 儒家、道家、法家 | term vs claim 层 | candidate |
| c017 | 莎拉·艾兰 | person（三种译名，needs_evidence） | candidate |
| c018 | 图坦卡蒙 | person | candidate |
| c019 | 王后赫特弗瑞丝 | person | candidate |
| c020 | 吕底亚国王克利萨斯 | person | candidate |

**未被立为候选的对象**见 `mention-register.md`：图版版权方、参考文献的书目作者与被引作者，一律 `apparatus` → `reject`。**没有把参考文献批量建成 `publication` 卡**——材料对它们没有超出书目的独立陈述。

## 四、写回情况

| 结果 | 数量 | 说明 |
|---|---:|---|
| applied | 10 | 见 `candidate-ledger.jsonl` 的 `decision.reason` |
| candidate（未写回） | 10 | 待 R8 / R1 / 跨层 / 证据不足四类裁决 |
| no_delta | 0 | — |

## 五、异常与遗漏

| 项 | 说明 |
|---|---|
| 断词 | `working-copy.md` 相对 MinerU 原样修复 5 处行内断词（制 造／硬 岩／以 及／孔 洞／装 满），明细见 `source.md` 第五节 |
| 译名不一致 | 「莎拉·艾兰」(L178) / 「莎拉·艾伦」(L240) / 「Allan, Sarah」(参考文献) 三种写法同指一人；**按原样登记，未统一** |
| 跨章互文 | L220「正如第一章所提到的那样」指向第 1 章 L110 的绳文陶器装饰法；属同书互文，**不计为独立旁证** |
| 原文疑误 | L182「他们极有可能利用商朝最先应用的『范铸法』」——二里头早于商朝，此处时序可疑；不改原文，登记为待核 |
| 页码 | 文件内无印刷页码标记，定位依赖 PDF 页与工作副本行号 |

## 六、语义验收（Agent 复读结论）

| 项 | 值 |
|---|---|
| 复读状态 | `accepted_with_findings` |
| 复读者类型 | agent |
| 复读者标识 | `agent:claude-code` |
| 复读日期 | 2026-11-27 |
| 来源版本 | 见 `manifest.json` 的 `input_fingerprint` |
| 遗漏数 | 0（无整段丢失；断词与译名问题见第五节，不计为遗漏） |

**验收边界**：覆盖全部正文段落、章节标题、图注、版权行与参考文献四小节，并与 `original.pdf` 文本层抽查核对；**不覆盖**图片内容的视觉判读、候选的事实外部验证、R8/R1 边界条款的最终裁决。

## 七、未解决项

1. R8 在范铸法/泥条盘筑/《考工记》上出现双通，条款待裁决。
2. R1 在《死亡之书》卷轴上双属性并存，条款待复核。
3. c017 莎拉·艾兰的三种译名未统一，标 `needs_evidence`。
4. 本章与第 1 章同书，`independence_group` 同组——第 1 章的 8 条单源关系**不因本章升级为多源**。
5. 来源书目信息未载，所有卡片 `citation` 只能写「信息未载」。
