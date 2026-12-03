# 知识元关系契约 v3.0

> 受控类型与 inverse 映射的唯一机器事实源是同目录的 `relation-types.yml`。本文件只定义语义边界和字段契约，不复制完整枚举。

## 一、权威与投影

- 已批准的 KU `relations` 是当前关系断言输入。
- `04-knowledge/quality/relation-index.yml` 是由输入生成的 R2 投影，不是独立关系事实源。
- `related` 仅为历史兼容字段；`weak_associations` 对其具有排除优先级。
- 生成器、审计器和 batch prescreen 必须共同加载 `relation-types.yml`，不得各自维护类型集合或 inverse map。

## 二、字段

```yaml
relations:
  - relation_type: authored_by
    target: ../persons/example.md
    target_type: person
    note: "关系语义说明"
    evidence_ref: source-or-claim-reference
    confidence: medium
    relation_source: explicit
    review_status: evidence_backed_relation
```

最低要求：

- `relation_type` 必须属于受控 schema；历史 generic 类型只能按 baseline 读取，禁止新增。
- source/target 必须存在并满足方向语义。
- 要求 inverse 的类型使用 schema 中的映射；自动补全只生成派生 backlink，不构成第二次语义裁决。
- `evidence_ref`、`claim_id` 或明确的 `needs_evidence` 状态至少存在一个。
- 不得仅凭共享标签、年代、同章或正文链接提升为正式关系。

## 三、来源与审查状态

`relation_source`：

- `explicit`：Agent 已在 KU 中声明；
- `inferred_by_model` / `inferred_by_rule`：仅为候选信号；
- `migrated_from_related`：历史兼容记录，不自动成为正式关系。

`review_status`：

- `evidence_backed_relation`：证据和语义已审查；
- `needs_evidence`：语义可能成立但证据不足；
- `weak_inference`：仅保留候选信号；
- `conflict`：存在方向、对象或证据冲突。

## 四、弱关联

```yaml
weak_associations:
  - target: ../terms/example.md
    reason: co_occurrence_in_same_topic
    confidence: low
    evidence_gap: no_direct_evidence
```

weak association 不进入正式 relation index；重新运行生成器不得复活已排除信号。

## 五、变更流程

新增或修改关系类型时，先修改 `relation-types.yml`，再运行 schema 测试、relation index 重建与关系一致性审计。类型、方向和强度仍由 Agent 裁决，脚本只校验受控值、端点和 inverse。

## 六、2026-11-27 新增的四对谓词

只为第一轮真实材料里已出现、而原词表无法表达的事实增补，不批量造词。完整枚举与 inverse 仍只在 `relation-types.yml`。

| 正向 | 反向 | domain | range | 判定标准 | 证据要求 |
|---|---|---|---|---|---|
| `discoverer_of` | `discovered_by` | person | 任意 KU | 来源明确写出该人**发现**了目标所指的实物或第一批实物，而不只是研究或命名它 | 必须挂 `（eXX）`，引文里出现「发现」类动词；仅有「相关」不算 |
| `systematizer_of` | `systematized_by` | person | term | 来源明确写出该人**系统总结／建立**了目标这套体系；`introduced_by` 只表示提出，不足以承担「系统化」 | 必须挂 `（eXX）`，引文里出现「系统总结／建立／创建」类表述 |
| `emulator_of` | `emulated_by` | person | person | 来源明确写出前者**模仿**了后者的某种做法；`influenced_by` 只表示影响，不足以承担「模仿」 | 必须挂 `（eXX）`，引文里出现「模仿／仿效」类动词 |
| `based_on` | `basis_for` | 任意 KU | term | 来源明确写出前者**以**后者的体系**为依据**开展工作 | 必须挂 `（eXX）`，引文里出现「以……为依据／根据」类表述 |

**方向约定**：只在「主语一侧」的卡片里声明正向关系，反向由 `build_relation_index.py` 按 inverse 自动补全，不在两张卡里各写一遍——自动补全只生成派生 backlink，不构成第二次语义裁决。

**与既有谓词的边界**：`introduced_by` 管「提出」，`influenced_by` 管「影响」，都不承担「系统总结」与「模仿」。这三组不得互相替代。
