# Governance Backlog

> Derived status signal; it is not a semantic decision or proof of publication readiness.
> Snapshot: 2026-11-27 19:28
> Structural health: 120/130
> Knowledge units: 20
> Maturity metrics: unscored_semantic_maturity

## System defects - P0

| ID | Issue | Scope | Status |
|---|---|---|---|
| P0-RULE-DRIFT | active rules differ from repository facts | 33 findings | open |

## System defects - P1

| ID | Issue | Scope | Status |
|---|---|---|---|
| P1-TRANSLATION-INDEX-DRIFT | translation index differs from eligible knowledge units | expected=7, indexed=5 | open |

## System defects - P2

No active items.

## Research debt (not a system defect)

| ID | Issue | Scope | Status |
|---|---|---|---|
| RD-TENTATIVE_UNITS | knowledge units with tentative consensus | 1 | research_debt |
| RD-UNITS_MISSING_HIERARCHY_ASSIGNMENT | knowledge units missing complete hierarchy assignment | 20 | research_debt |

## Candidate opportunities (not accepted knowledge)

| ID | Issue | Scope | Status |
|---|---|---|---|
| OPP-ISOLATED | isolated units may warrant relation review | 10 | candidate_opportunity |

## Completed mechanical signals

| ID | Issue | Scope | Status |
|---|---|---|---|
| C-FM | required frontmatter coverage complete | 2026-11-27 | completed |
| C-VERIFY | verification state conflicts absent | 2026-11-27 | completed |
| C-SCHEMA | deprecated type drift absent | 2026-11-27 | completed |

## Deferred items (semantic decisions, not derived)

> 详细裁决（理由、触发条件、归属阶段）见 `06-runtime/governance/system-upgrade-log.md` 的「### 5 · 六条遗留正式定性」。
> 本段与主表同源于 `06-runtime/governance/deferred-items.yml`。

| ID | Subject | Status | Owner |
|---|---|---|---|
| P0-RULE-DRIFT | 33 条存量工程债 | 合规维持 | 不属第 4 步 |
| DB-EV-0001 | 26 张历史卡证据链未闭环 | 合规维持（open） | 第 4 步 |
| SINGLE-SOURCE | 8 条关系同出一份讲义 | 等触发 | 第 4 步 |
| KU-THRESHOLD | 去重后 20 KU，已触发首次增量发现 | 归属第 4 步 | 第 4 步 |
| PENDING-CANDIDATES | 4 applied / 5 pending / 1 reject | 归属第 4 步 | 第 4 步 |
| NEEDS-EVIDENCE-PERSONS | daniel-wilson / jurgensen-thomsen | 等触发 | 第 4 步 |
| STRUCTURAL-EVOLVE-HIERARCHY | parent_theme 无合法取值，正式 Topic 写回被阻塞 | 等触发 | 第 4 步 |
