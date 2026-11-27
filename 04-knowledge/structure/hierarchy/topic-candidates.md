# Topic 候选队列 · 2026-11-27

> **这是候选队列，不是正式 structure node。** 全部 `decision.status: pending`、`apply_permitted: false`。
> 命名核对：`01-domain/naming-conventions.md` 未对 `structure/hierarchy/` 下的候选文件名作出规定；本文件按同目录既有 `type-candidates.md`、`dimension-candidates.md` 的 `*-candidates.md` 体例命名，并在 `ADAPTATION.md` 登记。

## 为什么没有正式 Topic

`04-knowledge/structure/topics/README.md` 要求每个 Topic 声明 `parent_theme`，而 `parent_theme` 的合法取值来自 Level 3 Theme；Theme 的首次实例化必须经 `evolve-hierarchy` 审批。审批之前 `parent_theme` 无合法取值，**正式 Topic 写回被阻塞**。

因此本轮产出的是 build-hierarchy v5.0 允许的中间态：逐对象语义决定 + 可研究问题 + 成员 role + 边界 + 三类支撑缺口，全部 pending。**未调用 `apply_topic_memberships.py`，未改任何校验规则。**

## 一、候选

### T1 · 工艺传统的命名与分类

- **研究问题**：一种工艺传统在被考古学或文献命名之后，如何成为可比较的分类单位？
- **成员**：`terms/oldowan-culture.md`（term_anchor）、`terms/three-age-system.md`（term_anchor）、`procedures/levallois-technique.md`（procedure）、`procedures/piece-mold-casting.md`（procedure）、`publications/artificers-record.md`（source_publication）
- **语义理由**：五张卡都在回答「某个工艺/分期被怎样命名、凭什么归类」。奥杜韦文化与三时代系统是两个命名体系；勒瓦卢瓦技术与范铸法是两个被命名的操作传统；考工记是唯一把这些传统写成可检验标准文本的载体。
- **边界**：不收「某个具体器物的形制描述」；不收「某一文化的政治组织」。
- **三类支撑**：理论—缺；实证材料—5 张卡各仅 1–2 句逐字证据；文献—仅一份讲义，无第二来源。
- **状态**：`pending`，`apply_permitted: false`

### T2 · 早期文明的政治体形态

- **研究问题**：不同规模的统治实体如何被区分与命名？
- **成员**：`polities/sumerian-city-states.md`（historical_context）、`polities/egyptian-dynasties.md`（historical_context）、`polities/persian-empire.md`（historical_context）、`persons/tutankhamen.md`（key_person）
- **语义理由**：前三张卡分别对应城邦、王朝、帝国三种统治规模，材料明确把它们并置比较；图坦卡蒙是唯一以统治者身份出现的具体人物。
- **边界**：不收「王朝内部的家族谱系」（无 family 卡）；不收「城市空间形态」（属 place）。
- **三类支撑**：理论—缺；实证材料—三个 polity 卡各 1 句，图坦卡蒙卡陈述薄弱；文献—仅一份讲义。
- **状态**：`pending`，`apply_permitted: false`

### T3 · 早期书写系统与行政、信仰

- **研究问题**：书写如何同时服务于行政记录与信仰实践？
- **成员**：`archives/cuneiform-tablet.md`（supporting_source）、`archives/oracle-bone-inscriptions.md`（supporting_source）、`archives/book-of-the-dead.md`（supporting_source）
- **语义理由**：泥板文书服务商业与行政，甲骨卜辞服务占卜，死亡之书服务来世信仰——三张卡构成「同一技术、三种用途」的对照。
- **边界**：不收「文字系统的字形演变」（属 term 层，尚无卡）。
- **三类支撑**：理论—缺；实证材料—3 张卡各 1 句；文献—仅一份讲义。
- **状态**：`pending`，`apply_permitted: false`

## 二、暂不归入任何候选的 6 张卡

| 卡 | 为何暂时孤立 |
|---|---|
| `persons/louis-leakey.md` | 只围绕一次「发现第一批工具」的行为，材料无第二张卡共享同一问题 |
| `persons/jurgensen-thomsen.md` | 只围绕「系统总结三时代系统」，与 T1 有关但角色是人物而非工艺 |
| `persons/daniel-wilson.md` | 只围绕「模仿古器排列方式」，同上 |
| `places/mohenjo-daro.md` | 唯一 place 卡，无对照对象 |
| `architectures/neolithic-dwelling.md` | 唯一 architecture 卡，`work` 轴未定，无法与器物对照 |
| `events/discovery-of-tutankhamen-tomb.md` | 唯一 event 卡，无第二起同类事件 |

## 三、写回前置条件

1. `evolve-hierarchy` 审批并实例化第一个 Level 3 Theme；
2. 该 Theme 的 `theme_code` 合法后，Topic 才能填 `parent_theme`；
3. 写回必须带 `existing_hierarchy_policy: merge`、逐对象语义决定、带 Topic 哈希与 Git 基线的精确计划；执行器不得生成或推荐 membership。
