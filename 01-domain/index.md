# 领域配置总入口

本目录保存当前实例领域的可替换配置。通用规则仍以 `AGENTS.md` 为权威；本目录只定义当前项目的领域名称、范围、类型、维度、验证和输出偏好。

## 一、当前领域状态

**已填写领域范围声明，但层级仍未实例化**。本框架不预设学科；`domain-profile.md` 只声明研究范围与核心问题，不等于建立了层级。正式 Dimension / Theme / Domain 仍须经发现层语义审查与 `build-hierarchy` / `evolve-hierarchy` 建立。

| 项 | 当前值 |
|---|---|
| 领域名称 | 设计史 |
| `domain_slug` | `design-history` |
| 核心研究对象 | 人造物的设计、制作与使用，及其在文明史中的演变 |
| 当前 hierarchy | **未建立正式节点**（仅 3 个 pending Topic 候选，`apply_permitted: false`） |
| 基础类型覆盖 | 8/8（类型已定义，尚无数据） |
| Level 2 维度 | 未定义（本轮已审查，未归纳） |

## 二、配置文件

| 文件 | 职责 |
|---|---|
| `domain-profile.md` | **唯一领域声明入口**：名称、范围、核心问题、层级、类型与来源偏好 |
| `taxonomy-registry.md` | 知识元类型体系：12 类基础类型、4 类 structure node、准入闸门与晋升/合并/弃用规则 |
| `domain-registry.md` | Level 1 Domain：实例、候选与演化边界 |
| `dimension-registry.md` | Level 2 维度体系：候选、拆分/合并/弃用规则 |
| `workflow-overrides.md` | 当前领域的对象、候选、层级演化与状态诚实覆盖规则 |
| `naming-conventions.md` | 目录、文件、Skill、脚本与知识文件命名规范 |

## 二之一、实例化状态

| 项 | 值 |
|---|---|
| 领域名称 | 设计史（`design-history`） |
| 领域声明 | 已填写 `domain-profile.md`（范围与核心问题），`default_dimensions` 仍为 `[]` |
| 层级实例化 | **未实例化**：Dimension / Theme / Domain 均无正式节点；Topic 仅 3 个候选，`apply_permitted: false` |
| `04-knowledge/structure/` 五层 | 只有 `.gitkeep` 与 README，属合规状态 |

## 三、候选观察队列

| 文件 | 职责 |
|---|---|
| `04-knowledge/structure/taxonomy/other-pool.yml` | 类型层待定池：十二类都归不进去的对象；不建卡、不计入类型统计，达到阈值触发涌现判断 |
| `04-knowledge/structure/taxonomy/type-candidates.md` | 类型候选观察队列（按需创建，不预置空文件；来源为待定池的涌现裁决） |
| `04-knowledge/structure/dimension-candidates.md` | 维度候选观察队列（按需创建，不预置空文件） |

## 四、实例化步骤

1. 填写 `domain-profile.md`：`domain_name`、`domain_slug`、`scope_in` / `scope_out`、`core_questions`。
2. 在 `04-knowledge/structure/domains/` 建立 Domain 节点，并在 `domain-registry.md` 登记。
3. 先积累来源与 KU；不要预置大量 Dimension / Theme。
4. 用 `build-hierarchy` 形成 Topic、Theme、Dimension 候选。
5. 用 `inspector` 检查结构、证据链与知识成熟度。
6. 类型或维度的正式变更必须留下 evidence、boundary test、hierarchy impact、迁移映射与 unresolved items。

## 五、执行约束

1. 不直接新增正式类型。新类型先进入候选观察队列。
2. 不直接新增正式 Level 2 维度。新维度先进入候选观察队列。
3. 能作为 `sub_type` 解决的问题，不晋升为新 `type`。
4. 能作为 Topic 或 Level 3 Theme 解决的问题，不晋升为新 Level 2 Dimension。
5. 类型或维度晋升必须通过 `build-hierarchy` 的语义审查与 `inspector` 的状态检查；机械分数不能替代 Agent 判断。
6. 若通用 Skill 与本领域配置出现可复现冲突，按 `AGENTS.md` 优先级解释，并在 `06-runtime/governance/system-upgrade-log.md` 记录；不得长期保留两套活跃规则。
7. 若确认某条领域经验需要升级为系统规则，应写入最近的权威落点并记录，而不是只停留在对话中。

## 六、状态快照入口

以下命令只用于生成辅助状态快照，不是领域配置、知识裁决或工作流完成标准：

```bash
python -X utf8 -B scripts/audit_repo.py --summary
```

该辅助工具会实时统计：

- 知识元数量和类型覆盖
- 必需字段与推荐字段缺失
- `MIGRATION_TODO` 来源队列
- `UNVERIFIED` 队列
- Markdown 链接和 `local_file` 可达性
- 类型候选信号与维度候选信号
- intake → processing 数据流完整性

语义阅读、类型判断、层级演化和关系裁决仍由 Agent / Skill Contract 处理。
