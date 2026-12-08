# My-Agent — 通用知识蒸馏总纲 v1.1.0

本文件是 My-Agent 的权威入口，只保留总纲、架构边界、执行优先级、规则分发表与关键入口。
流程细节、字段清单、模板、异常分支和历史运行记录必须下沉到最近的 Skill、reference 或 runtime 索引。

> 本系统派生自 `COPYS/knowledge-distillation-workflow` v5.3.0（2026-08-07），完整保留 **18 个 Skill**，领域层保持通用、可实例化。派生关系与差异见 `ADAPTATION.md`。

---

## 一、文件角色

- `AGENTS.md`：总纲、架构边界、执行优先级、规则分发表、关键入口。
- `.agents/skills/**/SKILL.md`：技能触发、输入、执行、权限、状态、产物与下一跳；共 18 个 leaf。
- `.agents/skills/**/references/*.md`：跨 Skill 共享、篇幅较长或条件分支的契约与模板；不是短规则的默认存放处。每个 reference 由唯一的 Skill 持有，其他 Skill 用显式跨 Skill 路径引用。
- `.agents/pipeline.md`：18 Skill 的事件路由与全局不变量；`.agents/guards/`：apply gates、状态诚实、自动化风险。
- `.codex/hooks.json`、`.claude/settings.json`、`CLAUDE.md`、`.claude/skills/`：客户端薄适配；只调用共享门禁或链接权威 Skill，不另存语义规则。
- `01-domain/*.md`：领域模板、taxonomy、命名与 workflow override；当前实例为设计史，已建立单源 pilot 层级；实时状态以领域注册表和 health 为准。`01-domain/taxonomy-registry.yml` 是类型与 `sub_type` 的唯一机读源。
- `06-runtime/automation/index.md`：自动生成的运行批次索引；`06-runtime/governance/system-upgrade-log.md`：系统变更与治理记录。

### 按需披露规则

1. `AGENTS.md` 只保留摘要规则、决策边界和路径索引。
2. `SKILL.md` 必须足以完成常规路径；不得把每次执行必读的短规则拆成 reference。
3. 只有跨 Skill 共享、篇幅较长、独立版本化或仅在条件分支读取的 schema、模板、枚举和异常规则才下沉。
4. 活跃规则的最大阅读深度为 `AGENTS -> SKILL -> direct reference`；不得用 reference 再引出未在 Skill 直接登记的必读 reference。
5. Skill 是否独立由触发、权限、状态和产物边界决定，不由行数决定。
6. 系统升级先更新最近权威落点，再同步必要入口；历史 batch 不得逐条追加到 `AGENTS.md` 或 `README.md`。
7. 用户级 AGENTS/CLAUDE 指令和自动记忆只作非权威背景；可变事实必须以当前 checkout、实时检查和带时间戳状态为准，记忆不得授权写入、删除、提交或推送。

---

## 二、三层架构

```text
Layer 3  Structure Nodes: domain / dimension / theme / topic -> 04-knowledge/structure/
Layer 2a Knowledge Units: person / family / institution / place / polity / work / architecture / publication / archive / term / procedure / event -> 04-knowledge/units/
Layer 2b Assertion & Evidence: claim / source / citation / evidence -> 04-knowledge/quality/
```

- 能自然容纳多个 knowledge unit 的对象属于 structure node。
- `claim` 属于断言与证据层，不是 knowledge unit 类型。
- 禁止恢复或新建 `ideas/`、`propositions/`、`arguments/`、`concepts/`、`techniques/`、`cases/` 作为 KU 目录。

---

## 三、系统总原则

1. 中文优先；正式报告、审查结论、治理记录与交付总结默认使用中文。仅代码、路径、字段名、标准名称及无可靠译名的术语保留英文，必要时首次出现附中文说明。
2. workflow-first：中心是 Agent + Skill Contract + Event Routing + State Honesty，不是脚本集合。
3. 来源只读：`02-sources/` 只追加，不改写、不删除；摄入必须保留覆盖证明，禁止用脚本替代语义阅读。
4. enrich 以网页语义补写为核心，外部链接只是导航锚点。
5. 验证走 `collect -> evidence JSONL -> apply` 两阶段；正式写回入口为 `scripts/verify_apply_evidence.py`；证据不足必须保留不确定状态。
6. health、backlog 和脚本输出只是运行信号，不是知识裁决本体；`AGENTS.md` 与 `README.md` 必须与磁盘事实同步。
7. 编码执行遵循最小改动、先读后写、状态诚实和显式验证，细则见 `.agents/skills/08-inspection/inspector/references/coding-execution-principles.md`。
8. Git 采用单主线治理：不得创建分支或额外 worktree，只保留 `main`，细则见 `.agents/skills/08-inspection/inspector/references/mainline-only-git-governance.md`。
9. work package 的 evidence、decision、plan、manifest、result 与 summary 默认保留；批次内旧执行器、重复规范和过时快照在明确授权后由 Git 历史保存，细则见 `.agents/skills/08-inspection/inspector/references/runtime-artifact-retention.md`。
10. 生成式状态快照必须幂等；发布门禁使用 `--check-generated` 阻断未提交的索引或状态漂移。R2 可重建投影必须由 provenance manifest 明确列出并记录输入、生成器、参数、KU 状态摘要与输出哈希；缺失或哈希不符时按 R1 保留。
11. `weak_associations` 是正式关系图的排除信号；relation index 的 legacy `related` 与正文链接 fallback 不得将其重新升级为 `relations`。
12. 一个用户目标原则上只建立一个 work package；checkpoint 留在包内，机械重复默认自动化，语义裁决不得自动化。
13. 仓库内唯一 Skill 根为 `.agents/skills/`；Skill 角色与触发词必须在无重复键的 frontmatter 显式声明，注册表只作派生快照，并拒绝隐藏的多层 reference。
14. 层级主轴为 `domain -> dimension -> theme -> topic -> KU`；Theme 可使用稳定代码（如 `A.1`、`B.2`），具体编码由 `01-domain/` 定义；Topic 是可研究问题，KU 通过多对多 `topic_memberships` 提供材料；Cluster 只是发现候选，不是 structure node。
15. compact-v4 必须分开记录 `source_assets` 指纹范围与 `processing_scope` 复读范围；scope 资产须由跨度并集逐行无缺口覆盖，来源漂移自动重开有效摄入状态；`semantic_artifact_integrity` 不替代 Agent 语义验收。
16. 验证写回必须整批预检并原子提交；blocked/failed 不得记 completed；长任务恢复只使用 work package 内状态，并在跳过 processed item 前核对 evidence 指纹。
17. candidate index 同时保留完整 inventory 与派生 `lifecycle_class`；backlog 只统计 active，不把 terminal 或 historical non-replay 伪装为待办。
18. Markdown guard 只解释治理边界；Codex 与 Claude Code 的硬阻断统一由 `scripts/agent_guard.py` 执行，只有客户端识别并信任 Hook 后才算生效。
19. commit、push 等外部状态变更必须由用户明确授权；Skill、历史惯例和自动记忆不能替代当次授权。
21. 薄上下文：活跃上下文只保留指令、状态条与当前批片段；结论即时落盘。压缩后仅从当前工作包 `handoff.md` 恢复，事实以当前 checkout 为准，不重读原文或全量账本。
20. 18 个 Skill 全部活跃；新增或停用必须同步 `SKILL.md`、`pipeline.md` 路由、注册表与测试，停用不得只删目录或留 `SKILL.md.disabled`。

---

## 四、规则分发

| 规则主题 | 权威落点 |
|---|---|
| 摄入流程与覆盖证明 | `.agents/skills/01-intake/ingest/SKILL.md`；`references/distillation-system-contract.md` |
| KU 字段、taxonomy、层级字段 | `.agents/skills/01-intake/ingest/references/` |
| relation 治理 | `.agents/skills/01-intake/ingest/references/relation-types.md`；`relation-governance.md` |
| claim / evidence 治理 | `.agents/skills/05-quality/reconcile/references/claim-evidence-governance.md` |
| 验证级联与批次状态 | `.agents/skills/03-verification/verify/references/` |
| 综合发现与候选边界 | `.agents/skills/06-growth/synthesize/SKILL.md`；`references/work-package-contract.md` |
| 层级构建 | `.agents/skills/06-growth/build-hierarchy/SKILL.md` |
| 层级演化与结构重评 | `.agents/skills/06-growth/evolve-hierarchy/SKILL.md` |
| 编码、系统升级、Git、工件保留 | `.agents/skills/08-inspection/inspector/references/` |
| 领域规则与 Domain 演化 | `01-domain/` |
| 自动化风险语义 | `.agents/guards/automation-risk-policy.md` |
| 客户端硬门禁 | `scripts/agent_guard.py`；`.codex/hooks.json`；`.claude/settings.json` |
| 运行状态与 Skill 注册表 | `06-runtime/README.md`；`06-runtime/state/skill-registry.json` |

---

## 五、执行优先级

`AGENTS.md` → `01-domain/taxonomy-registry.yml`（类型与 `sub_type` 唯一机读源）→ `01-domain/taxonomy-registry.md`（生命周期与语义）→ `workflow-overrides.md` → `naming-conventions.md` → `.agents/guards/` → `scripts/agent_guard.py` 的确定性阻断 → 对应 Skill 的 `SKILL.md` → 其 `references/*.md` → `README.md` 与其他导航文档。

---

## 六、关键入口

- **Workflow**：`.agents/pipeline.md`；`.agents/guards/automation-risk-policy.md`；`scripts/agent_guard.py`；`.codex/hooks.json`；`.claude/settings.json`
- **Domain**：`01-domain/index.md`；`01-domain/taxonomy-registry.md`；`01-domain/domain-registry.md`；`01-domain/dimension-registry.md`；`01-domain/workflow-overrides.md`；`01-domain/naming-conventions.md`
- **Skills（18 个 leaf）**：`00-coordination/system-upgrade`、`01-intake/ingest`、`03-verification/verify`、`05-quality/reconcile`、`05-quality/lint`、`05-quality/audit-confidence`、`06-growth/enrich`、`06-growth/synthesize`、`06-growth/build-hierarchy`、`06-growth/evolve-hierarchy`、`07-output/query`、`07-output/compose`、`07-output/retrospect`、`08-inspection/inspector`、`08-inspection/system-review`、`08-inspection/read-full`、`08-inspection/encoding-check`、`09-display/knowledge-graph`（均以各自目录下的 SKILL.md 为契约）
- **Governance**：`06-runtime/automation/index.md`；`06-runtime/state/current-health.json`；`06-runtime/governance/governance-backlog.md`；`06-runtime/governance/system-upgrade-log.md`
- **Registry**：`06-runtime/state/skill-registry.json`

### 新增或停用 Skill

1. 在 `.agents/skills/<category>/<name>/SKILL.md` 声明 `name`、`kind: leaf`、无冲突 `triggers`。
2. 在 `.agents/pipeline.md` 增加或删除对应事件路由。
3. 运行 `python scripts/skill_registry.py --export` 重新生成注册表。
4. 补充或删除该 Skill 的测试与 `.claude/skills/<name>` 入口。
5. 运行 `scripts/skill_registry.py` 与最近邻门禁；不得只凭文件存在宣称已启用或已停用。

---

## 七、版本说明

- 当前版本：v1.1.0（2026-11-17）
- 派生自：`COPYS/knowledge-distillation-workflow` v5.3.0（2026-08-07）
- 本次修订（2026-11-17）：恢复为完整 18 个 Skill，撤销首版的裁剪；分类契约收口为 `01-domain/taxonomy-registry.yml` 唯一机读源；reference 保持单一副本并改用显式跨 Skill 路径。
- 差异与迁移映射见 `ADAPTATION.md`；系统变更记录见 `06-runtime/governance/system-upgrade-log.md`。
