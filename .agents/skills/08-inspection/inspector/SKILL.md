---
name: inspector
kind: leaf
triggers:
  - inspector
  - 当前健康状态
description: >
  系统健康报告技能。以 audit_repo.py 和 current-health.json 为事实入口，
  报告当前结构健康、研究债务与候选机会；只报告发现，不写回知识或规则。
  结构检查、置信度审计、规则审查与编码诊断分别由 lint、audit-confidence、system-review、encoding-check 承担。
---

# inspector v6.0

## 目的

Inspector 报告仓库当前状态、可复现的结构问题与下一可执行边界。它不重写规则，也不把机械分数当作语义验收。

只做 `health`：当前健康状态、研究债务与候选机会。具体专项检查由对应 Skill 承担：

| 请求 | 下一跳 |
|---|---|
| schema、命名、链接、frontmatter、relation/claim/evidence 结构 | `lint` |
| 低置信、单来源、逾期、状态冲突与待验证队列 | `audit-confidence` |
| 实现或架构是否遵守现行规则 | `system-review` |
| 乱码、BOM、CRLF/LF、终端解码 | `encoding-check` |
| 单来源是否被完整阅读 | `read-full` |
| 层级是否该新增/重叠/空洞 | `evolve-hierarchy` |

不要把所有检查当作固定串行步骤。

## 输入

- `scripts/audit_repo.py`：read-only live audit。
- `06-runtime/state/current-health.json`：generated snapshot。
- `06-runtime/governance/governance-backlog.md`：categorized derived backlog。
- `06-runtime/state/discovery-manifest.json`：active candidate baseline。
- `04-knowledge/`、`02-sources/` 与当前 taxonomy、字段、relation、claim/evidence 契约。
- 被审查对象的直接调用方、依赖、工件和 Git 差异（如存在）。

只读取与请求和发现直接相关的 references；不要把全库 reference 复读当作固定步骤。

## 共同边界

- 默认只读：不自动写回 KU、claim、relation、hierarchy 或规则。
- 不自动调用 `verify`、`enrich`、`build-hierarchy` 或其他 Skill；只给建议下一跳。
- `02-sources/` 只追加，任何诊断或修复都不得改写来源语义。
- 结构 health 分数、Hook 数量或检查通过只表示机械闭合，不等于语义验收或发布就绪。
- 发现只有在用户确认采纳后才进入相应的 Skill 或治理流程。

## health

```powershell
python scripts/audit_repo.py --summary
```

仅在任务授权刷新生成状态时运行 `python scripts/write_current_health.py`。刷新后读取 `governance-backlog.md`，并保持以下分区：

- System defects P0/P1/P2；
- research debt；
- candidate opportunities；
- completed mechanical signals。

必须区分：

1. `structural_health`：130 分契约与工作流门禁分。
2. `knowledge_structure_quality`：65 分 schema/state 完整性分。
3. `evidence_quality`：55 分证据链完整性分。
4. `knowledge_maturity`：不计分。直接报告 source-count、confidence、consensus、evidence-status、isolation 与 candidate 分布。
5. 研究债务不是系统缺陷；候选机会不是已接受知识。

报告格式：

```markdown
# 健康检查 - YYYY-MM-DD

## 阻断性系统缺陷
- ...

## 研究债务
- ...

## 候选机会
- ...

## 指标
- Structural health: N/130
- Knowledge structure integrity: N/65
- Evidence-chain integrity: N/55
- Single-source units: N
- Tentative units: N
- Isolated units: N
- Candidates needing evidence: N
```

不得从满分结构健康推导发布就绪或语义成熟。

## 治理入口

Inspector 只提出发现。确认采纳的规则、路由、执行器或文档修订，按 `AGENTS.md` 的规则分发落到最近的权威位置，并在 `06-runtime/governance/system-upgrade-log.md` 记录影响面、验收证据与未解决项。不得把一次对话角色制度化为新 Skill 或 Hook，也不得把 `proposed` 写成现行规则。

## 参考

- `references/coding-execution-principles.md`
- `references/index-layering-contract.md`
- `references/script-governance.md`
- `references/skill-registry-schema.md`
- `references/runtime-artifact-retention.md`
- `references/mainline-only-git-governance.md`
- `references/upgrade-acceptance-gates.md`
