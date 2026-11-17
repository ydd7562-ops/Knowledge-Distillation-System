# Taxonomy Registry — 类型体系成长注册表 v1.1

> 类型、目录、`sub_type` 枚举与废弃映射的**唯一机器事实源**是同目录的 `taxonomy-registry.yml`。
> 本文件只定义设计原则、判定边界与生命周期，不复制类型表或枚举。
> 字段契约见 `.agents/skills/01-intake/ingest/references/knowledge-unit-field-contract.md`；正文结构见同目录 `body-template.md`。

## 一、设计原则

1. **基础类型先行**：knowledge unit 与 structure node 的基础类型由 `taxonomy-registry.yml` 定义。
2. **发现优先于预设**：新类型必须来自摄入、查询、审查中的反复结构性需求。
3. **类型晋升有证据**：候选类型必须证明现有类型无法清晰表达其语义角色。
4. **迁移可恢复**：新增、合并、弃用类型须保留映射记录（见 `06-runtime/governance/taxonomy-migration-map.json`）。
5. **领域可替换**：不同垂直领域可扩展不同类型，但共享同一套生命周期和审查协议。

## 二、类型与结构节点

类型清单、目录映射与 `sub_type` 枚举一律以 `taxonomy-registry.yml` 为准。判定规则：

- structure node 不是 knowledge unit。一个对象若能自然容纳多个 unit，应提升为 structure node。
- canonical hierarchy 为 `domain -> dimension -> theme -> topic -> KU`。
- Cluster 仅存在于 discovery candidate / work package，可对任意层级形成召回信号，但不能作为正式 structure node。
- 能作为 `sub_type` 解决的问题，不晋升为新 `type`。

## 三、Assertion & Evidence 层

| 元素 | 存储 | 格式 |
|------|------|------|
| `claim` | `04-knowledge/quality/claim-registry.yml` | YAML |
| `evidence` | `04-knowledge/quality/` | JSON |
| `source` | 嵌入 claim/evidence | 内联 |
| `citation` | 嵌入 source | 由 `domain-profile.md` 的 `citation_style` 决定 |

> claim 不作为 knowledge unit 目录存在。历史 `ideas/` 目录已归档至 `claim-registry.yml`。

## 四、生命周期

1. 新类型或新子类先进入 `04-knowledge/structure/taxonomy/type-candidates.md` 候选队列，不直接写为正式类型。
2. 晋升或变更必须提供：现有类型无法表达的证据、正反边界样例、对层级与 relation 的影响、迁移映射与未解决项。
3. 子类变更的优先级为：新增子类 → 重命名 → 合并 → 删除。能由子类表达的差异不晋升为新类型。
4. 任何类型的重命名、合并或删除，必须写入 `06-runtime/governance/taxonomy-migration-map.json`。
5. 变更后必须重跑 `tests/test_taxonomy_registry.py`、`scripts/skill_registry.py` 与 `scripts/audit_repo.py --summary`，并把结论写入 `06-runtime/governance/system-upgrade-log.md`。

## 五、废弃类型

废弃类型及其目标见 `taxonomy-registry.yml` 的 `deprecated_types`。新项目不得再创建这些类型；历史数据按映射迁移。

## 六、校验

- `taxonomy-registry.yml` 是唯一枚举源；`taxonomy.md` 不得复制类型表或 `sub_type` 枚举。
- 目录存在性与 `scripts/audit_repo.py` 的 `TYPE_DIR_MAP` 必须与 yml 一致。
- 上述约束由 `tests/test_taxonomy_registry.py` 守卫；机械检查不能替代 Agent 的类型裁决。
