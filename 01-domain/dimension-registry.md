# Dimension Registry — 维度体系成长注册表

本文件定义 Level 2 维度的注册规则。它不预设维度数量和编码，而是把 Dimension 视为知识积累后涌现的稳定分析轴。

## 一、设计原则

1. **不预设维度**：新项目从空维度集开始；`domain-profile.md` 的 `default_dimensions` 也默认留空。
2. **维度从知识中涌现**：新增维度必须来自无法归类的知识元、跨维度主题或反复出现的研究问题。
3. **先 Topic、再 Theme、后 Dimension**：具体问题能作为既有 Theme 下的 Topic 时不新增 Theme；能作为 Level 3 Theme 表达时不新增 Level 2。
4. **维度必须有组织能力**：一个 Level 2 维度至少能稳定组织 2 个 Level 3 Theme，每个 Theme 继续组织可操作 Topic。
5. **演化必须可追溯**：新增、拆分、合并、弃用维度都必须保留旧编号与迁移说明。

## 二、当前核心维度

| 代码 | 中文 | 英文 | 核心问题 | 状态 |
|---|---|---|---|---|
| A | 城市公共空间设计 | Urban Public Space Design | 小型公共游憩空间如何被命名、设计、使用与评价？ | pilot（单源） |
| B | 造物生产与设计组织 | Making and Design Organization | 材料、规模与劳动教育制度如何共同组织设计？ | pilot（单源章节集） |
| C | 文字图像与视觉传播 | Text, Image and Visual Communication | 文字图像、复制与受众如何共同构成传播实践？ | pilot（单源章节集） |

编码方式由项目自行决定；若使用 `A`、`B` 等稳定代码，Theme 可使用 `A.1`、`B.2` 形式。编码一旦发布，不得无迁移地重用。

## 三、维度生命周期

| 状态 | 含义 | 允许操作 |
|---|---|---|
| `core` | 稳定核心维度 | 正常承载 Theme、Topic 与知识元 |
| `proposed` | 候选维度 | 记录观察，不修改正式 hierarchy |
| `pilot` | 试运行维度 | 可建立临时映射和样本 Theme/Topic |
| `core_candidate` | 准备晋升 | 需通过 `build-hierarchy` 的 evidence / boundary / hierarchy impact 审查 |
| `split_candidate` | 准备拆分 | 需定义拆分边界和迁移影响 |
| `merge_candidate` | 准备合并 | 需说明重叠原因与旧编号映射 |
| `deprecated` | 不再扩展 | 保留历史链接，不再新增 Theme/Topic |

## 四、新维度候选条件

候选维度必须同时满足：

1. 至少 5 个知识元无法自然归入现有维度，或至少 2 个成熟 Theme 长期横跨多个维度且无法被现有维度解释。
2. 该候选不是新增 Topic 或 Theme 即可解决的问题。
3. 候选维度有独立核心问题，且与既有维度互不重叠。
4. 至少能组织 2 个 Level 3 Theme。
5. 每个候选 Theme 至少包含可操作 Topic，并具备理论、实证与文献支撑。
6. 有完整迁移计划：编号、链接、主题归属、索引、历史版本。

## 五、当前观察

2026-12-03：四个术语与一篇综述共五个新KU无法进入尚不存在的旧维度，经边界测试形成A.1概念与分类、A.2规划设计与评价两个问题群；仅批准pilot，不晋升core。现有20卡不迁移。证据与迁移范围见03-processing/2023-wu-urban-pocket-parks/continuation/。

后续观察：

- 哪些 KU 无法归入现有维度；
- 哪些 Theme 长期跨维度；
- 是否达到新增或拆分阈值。

## 六、变更记录

- 2026-11-11：建立通用维度注册模板；不预设维度数量与编码。

2026-12-04：第3—19章摄入产生的36个经审对象不能归入A；先组织四个Topic和B.1/B.2、C.1/C.2问题群，再建立B/C试运行维度。仅增量建节点和新卡挂载，旧代码链接不迁移，单书章节不计多独立来源。决定见06-runtime/automation/2026-12-04-design-history-md-intake/hierarchy-decision.json。
