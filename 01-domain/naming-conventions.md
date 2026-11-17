# Naming Conventions v1.0

> 本文件定义仓库的目录、文件、Skill、脚本与知识文件命名规范。
> 所有新增与重构必须遵守。历史中文混名在后续迁移中逐步替换。

## 一、目录命名

```text
数字前缀 + 英文主名（kebab-case）

根级:
  01-domain/        # 领域配置
  02-sources/       # 原始来源
  03-processing/    # 处理中间层
  04-knowledge/     # 知识库
  05-outputs/       # 输出产物
  06-runtime/       # 系统运行

Skill 阶段（核心）:
  01-intake/
  03-verification/
  05-quality/
  06-growth/
  07-output/
  08-inspection/

可选能力（不参与默认路由）:
  _optional-skills/
  _optional-scripts/
```

**禁止**：
- 中文规则文件名
- 空格
- `phase` / `final` / `temp` / `old` / `new` 命名
- 阶段名和功能名混用

## 二、文件命名

统一 **kebab-case**。

```text
correct: reading-ledger.md, claim-registry.yml, relation-governance.md
wrong:   Step6_Methodology_Report.md, old-settings.json, final-v2.md
```

## 三、来源 doc-id

```text
普通来源: YYYY-author-keyword
网页来源: web-YYYY-keyword
```

同一来源的新版本共用 `doc_id`，用 `edition` / `version_note` 区分；原件变化时重新计算指纹并标记 `reopened_source_drift`。

## 四、Skill 命名

```text
.agents/skills/<stage-id>-<stage-name>/<skill-name>/SKILL.md
.agents/skills/<stage-id>-<stage-name>/<skill-name>/references/<topic>.md

示例:
.agents/skills/01-intake/ingest/SKILL.md
.agents/skills/06-growth/synthesize/references/work-package-contract.md
.agents/skills/08-inspection/inspector/references/runtime-artifact-retention.md
```

Skill 目录名使用 **英文 kebab-case**，不使用中文。触发词由各 `SKILL.md` 的 frontmatter `triggers` 声明。

## 五、Script 命名

| 前缀 | 含义 | 默认权限 |
|------|------|----------|
| `audit_*` | 只读审计/检查 | allow |
| `build_*` | 只读索引生成 | allow |
| `scan_*` | 只读扫描 | allow |
| `collect_*` | 证据收集 | confirm |
| `validate_*` | 只读校验 | allow |
| `verify_*` | 验证收集或写回 | confirm |
| `apply_*` | 写回操作 | confirm/deny |
| `migrate_*` | 历史迁移（已完成） | deny |
| `repair_*` | 一次性修复（已完成） | deny |
| `backfill_*` | 一次性回填（已完成） | deny |
| `normalize_*` | 一次性规范化（已完成） | deny |

## 六、知识文件命名

```text
Knowledge Unit: {slug}.md         # example-person.md
Structure Node:  {name}.md        # dimension-a.md
Claim Registry:  claim-registry.yml
Relation Index:  relation-index.yml
Processing:      source-map.jsonl / semantic-units.jsonl / candidate-ledger.jsonl
```

**禁止**：
- 在文件名中显式加 type 标签（如 `playfair-person.md`）
- 使用 `/` 连接独立概念
- 中文文件名

## 七、迁移规则

从中文混名迁移到英文时：

1. 先生成 `path-reference-map.md`。
2. 逐目录移动（不一次全部迁移）。
3. 全局 grep + replace 路径引用。
4. 引用量最大的目录（`04-knowledge/`）放最后。
5. 每步单独提交；提交前取得用户当次授权。
