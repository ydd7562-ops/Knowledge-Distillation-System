# Governance Backlog

> Derived status signal; it is not a semantic decision or proof of publication readiness.
> Snapshot: 2026-12-08 20:21
> Structural health: 108/130
> Knowledge units: 868
> Maturity metrics: unscored_semantic_maturity

## System defects - P0

| ID | Issue | Scope | Status |
|---|---|---|---|
| P0-FM-sub_type | required frontmatter field missing: sub_type | 143 files | open |

## System defects - P1

| ID | Issue | Scope | Status |
|---|---|---|---|
| P1-DATAFLOW | source-to-processing dataflow is incomplete | 1 findings | open |

## System defects - P2

| ID | Issue | Scope | Status |
|---|---|---|---|
| P2-CONTENT-TITLE | title format issue | 4 findings | open |

## Research debt (not a system defect)

| ID | Issue | Scope | Status |
|---|---|---|---|
| RD-SINGLE_SOURCE_UNITS | knowledge units supported by one source | 796 | research_debt |
| RD-TENTATIVE_UNITS | knowledge units with tentative consensus | 844 | research_debt |
| RD-CANDIDATES_NEEDING_EVIDENCE | candidates needing evidence | 82 | research_debt |
| RD-UNITS_MISSING_HIERARCHY_ASSIGNMENT | knowledge units missing complete hierarchy assignment | 171 | research_debt |

## Candidate opportunities (not accepted knowledge)

| ID | Issue | Scope | Status |
|---|---|---|---|
| OPP-ISOLATED | isolated units may warrant relation review | 187 | candidate_opportunity |
| OPP-CANDIDATES | active discovery candidates | 265 | candidate_opportunity |

## Completed mechanical signals

| ID | Issue | Scope | Status |
|---|---|---|---|
| C-VERIFY | verification state conflicts absent | 2026-12-08 | completed |
| C-SCHEMA | deprecated type drift absent | 2026-12-08 | completed |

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
