# My-Agent — 通用知识蒸馏系统

My-Agent 是一个领域无关的知识蒸馏框架：用结构节点、知识元、断言与证据三层架构，把只读来源转化为可追溯的知识候选，再经语义裁决与受控写回形成知识库。

> 当前版本：v1.1.0（2026-11-17） | 派生自 `COPYS/knowledge-distillation-workflow` v5.3.0 | 完整 18 个 Skill | 领域实例为设计史（pilot）

---

## 先看哪里

| 入口 | 路径 |
|---|---|
| 权威总纲 | `AGENTS.md` |
| 工作流路由 | `.agents/pipeline.md` |
| 自动化风险语义 | `.agents/guards/automation-risk-policy.md` |
| 可执行安全门禁 | `scripts/agent_guard.py`；`.codex/hooks.json`；`.claude/settings.json` |
| Skill 契约 | `.agents/skills/`（18 leaf） |
| Skill 注册表 | `06-runtime/state/skill-registry.json` |
| 领域模板 | `01-domain/index.md` |
| 类型与子类唯一机读源 | `01-domain/taxonomy-registry.yml` |
| 摄入契约 | `.agents/skills/01-intake/ingest/references/distillation-system-contract.md` |
| KU 字段与存储规范 | `.agents/skills/01-intake/ingest/references/knowledge-unit-field-contract.md` |
| relation 治理 | `.agents/skills/01-intake/ingest/references/relation-governance.md` |
| claim / evidence 治理 | `.agents/skills/05-quality/reconcile/references/claim-evidence-governance.md` |
| 当前机器状态 | `06-runtime/state/current-health.json` |
| 治理待办 | `06-runtime/governance/governance-backlog.md` |
| 运行批次索引 | `06-runtime/automation/index.md` |
| 运行工件保留策略 | `.agents/skills/08-inspection/inspector/references/runtime-artifact-retention.md` |
| 与 COPYS 的差异 | `ADAPTATION.md` |

历史 automation 只保留 evidence、decision、plan、manifest、result 和 summary，不保留可误作现行入口的一次性 writer。R2 只有在 manifest 明确列出输出且哈希匹配时才成立；inventory/summary 默认按 R1 provenance 保留。

---

## 三层架构

```text
Layer 3 - Structure Nodes
  domains / dimensions / themes / topics
  目录: 04-knowledge/structure/

Layer 2a - Knowledge Units
  persons / families / institutions / places / polities / works
  architectures / publications / archives / terms / procedures / events
  目录: 04-knowledge/units/

Layer 2b - Assertion & Evidence
  claim-registry.yml / relation-index.yml
  目录: 04-knowledge/quality/
```

`claim` 不是 knowledge unit。structure node 用于组织多个知识元，不得与知识元类型混写。

层级主轴是 `domain -> dimension -> theme -> topic -> KU`。Theme 是稳定的 Level 3 问题群，Topic 是具体研究问题，KU 以多对多 membership 提供材料。Cluster 可扫描任意层级，但只作为发现候选，不进入正式层级。具体 Dimension / Theme 由 `01-domain/` 按项目实例化，本框架不预设学科分类。

---

## 18 个 Skill

| 分类 | Skill | 职责 |
|---|---|---|
| 00-coordination | `system-upgrade` | 已确认规则、路由与执行器变更的写回与验收 |
| 01-intake | `ingest` | 来源登记、完整阅读、覆盖证明、semantic units、候选召回 |
| 03-verification | `verify` | `collect → evidence JSONL → dry-run → apply` 两阶段验证 |
| 05-quality | `reconcile` | 仅对可复现冲突做裁决与受控写回 |
| 05-quality | `lint` | schema、命名、链接、索引与结构确定性检查 |
| 05-quality | `audit-confidence` | 置信度与证据状态的只读审计 |
| 06-growth | `enrich` | 基于网页正文补足 KU 语义、边界与来源 |
| 06-growth | `synthesize` | 从增量、外部研究与输出信号中发现候选 |
| 06-growth | `build-hierarchy` | 构建 `domain → dimension → theme → topic → KU` |
| 06-growth | `evolve-hierarchy` | 层级结构的演化性重评与迁移 |
| 07-output | `query` | 带证据边界与不确定性的知识库查询 |
| 07-output | `compose` | 研究报告、综述、提纲等写作输出 |
| 07-output | `retrospect` | 输出语义回溯与 file-back 状态记录 |
| 08-inspection | `inspector` | 当前健康状态、研究债务与候选机会 |
| 08-inspection | `system-review` | 规则合规与架构自洽审查 |
| 08-inspection | `read-full` | 单文档完整阅读与遗漏审查 |
| 08-inspection | `encoding-check` | 乱码、BOM、换行与终端解码诊断 |
| 09-display | `knowledge-graph` | 知识图谱数据生成与展示投影 |

全部 18 个 Skill 都是活跃 leaf；注册表由磁盘契约派生，不存在隐藏的可选层。

---

## 目录结构

```text
AGENTS.md                 权威总纲
CLAUDE.md                 Claude Code 对 AGENTS.md 的薄适配入口
ADAPTATION.md             与 COPYS 的差异与迁移说明
.agents/                  workflow router、guards 和唯一 Skill 语义根
.codex/                   Codex 项目 Hook 配置
.claude/                  Claude Code Hook 与 Skill 发现适配
_legacy-5skill/           归档的早期 5-Skill 骨架（只读参考）
01-domain/                通用领域模板：taxonomy、dimension、workflow、命名
02-sources/               只读来源
03-processing/            摄入覆盖证明与处理中间产物
04-knowledge/             units、structure、quality 和 hierarchy
05-outputs/               查询、写作和展示输出
06-runtime/               当前派生状态、治理、work package 与评测
scripts/                  受控机械执行器
tests/                    自动化回归测试
portable/                 隔离 fixture 测试入口
```

---

## 工作流

```text
生产：source -> semantic processing -> candidate decision -> typed write-back -> knowledge
成长：knowledge / output / external signal -> discovery -> candidate -> typed write-back
治理：targeted check -> risk gate -> final closeout
```

任务按事件进入相关 Skill，不要求依次跑完固定阶段。候选决策必须筛查现有对象、重复与冲突；完整冲突裁决只在命中冲突信号时运行。Agent 负责语义阅读和裁决；脚本负责索引、校验、dry-run、状态刷新及已批准的机械写回。

仓库内只保留 `.agents/skills/` 一个 Skill 语义权威根；`.claude/skills/` 只含指向权威目录的发现入口。Windows 在 `core.symlinks=false` 时可能把它们物化为相对路径 stub，仓库审计只验证目标声明，不能据此声称 Claude 运行时已经发现 Skill。

Markdown guards 说明风险语义；Codex 和 Claude Code 的项目 Hook 统一调用 `scripts/agent_guard.py` 执行硬阻断。首次使用时必须在客户端确认项目与 Hook 已被信任；未检查实际加载状态时，不得把配置文件存在解释成门禁已运行。

---

## 环境与常用命令

项目要求 Python 3.10 或更高版本；当前环境使用 `uv` 管理 CPython 3.13。Windows 下：

```bash
uv venv --python 3.13 .venv
uv pip install --python .venv/Scripts/python.exe "PyYAML>=6.0" "pytest>=8.0"
```

```bash
# Skill 注册表
.venv/Scripts/python.exe -X utf8 -B scripts/skill_registry.py --export
.venv/Scripts/python.exe -X utf8 -B scripts/skill_registry.py

# 回归测试
.venv/Scripts/python.exe -X utf8 -B -m pytest tests -q
.venv/Scripts/python.exe -X utf8 -B portable/run_tests.py

# 快速审计（结构健康与知识成熟度分开报告）
.venv/Scripts/python.exe -X utf8 -B scripts/audit_repo.py --summary

# 生成紧凑运行索引
.venv/Scripts/python.exe -X utf8 -B scripts/build_runtime_index.py

# 默认按 Git 变化集合运行最近邻只读门禁
.venv/Scripts/python.exe -X utf8 -B scripts/run_sync_closure.py

# 需要刷新生成投影时显式执行；每个工作包最多一次
.venv/Scripts/python.exe -X utf8 -B scripts/run_sync_closure.py --refresh-generated --full --check-generated

# 摄入包机械校验
.venv/Scripts/python.exe -X utf8 -B scripts/validate_processing_package.py 03-processing/<doc-id>

# evidence 批次机械编排，不替代语义判断
.venv/Scripts/python.exe -X utf8 -B scripts/evidence_batch_runner.py --batch-manifest <manifest.json>
```

正式验证写回必须走：

```text
collect -> evidence JSONL -> scripts/verify_apply_evidence.py --dry-run -> --apply
```

禁止脚本自动提升 confidence、consensus 或 verification 状态，禁止用机械信号替代语义裁决。

Git 只保留 `main`。Codex、VS Code 和命令行均不得创建功能分支或额外 worktree；提交前门禁会拒绝单主线漂移。

---

## 版本与边界

- 本仓库是**系统骨架**，不是已验收知识库；空目录与空账本不表示摄入、语义验收或发布完成。
- 当前领域为设计史，已建立试运行层级；范围与成熟边界见 `01-domain/domain-profile.md` 和 `01-domain/index.md`。
- `ADAPTATION.md` 记录与 COPYS v5.3.0 的差异、reference 单一副本的跨 Skill 引用规则、脚本特征检测与验收基线。
