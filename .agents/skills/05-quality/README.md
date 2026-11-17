# Quality Skill 导航

本目录是导航分类，不是可运行 Skill。按当前事件直接调用最小必要叶子 Skill：

| 事件 | Skill | 边界 |
|---|---|---|
| schema、链接、索引、关系结构检查或置信度审计 | `inspector` | 只做确定性检查与只读审计，不自动写回 |
| 同一对象、断言或关系存在冲突 | `reconcile` | 语义裁决后走类型化写回 |

claim/evidence 细则位于 `reconcile/references/claim-evidence-governance.md`，relation 细则位于 `01-intake/ingest/references/relation-governance.md`。本目录不定义第二套路由、状态机或自动调用链。
