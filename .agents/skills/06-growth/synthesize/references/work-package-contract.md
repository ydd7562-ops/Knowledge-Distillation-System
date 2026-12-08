# Work Package、Candidate 与 Write-back Contract v1.0

## 一、工作包边界

一个用户目标原则上对应一个 work package。工作包可以包含多次 checkpoint，但不得因每次网络请求、每个文件或每个候选另建 batch。

批量大小在紧凑裁决上限内由以下约束动态决定：

- 外部 API 限流与失败恢复窗口。
- 上下文可承载的语义审查量。
- 写回对象是否互相独立。
- 单次 dry-run diff 是否仍可审阅。

### 紧凑裁决协议

- 每批至多 50 项，每张题目卡至多 3KB；本次长任务每轮合并输入亦不得超过 3KB（UTF-8 字节），超限必须缩小或精简，不能隐藏截断。
- Agent 只返回裁决 JSONL：`id`、`verdict`、短 `reason`、`refs`；完整知识卡由既有类型化写回流程中的模板脚本生成。模板只执行经 Agent 批准的 exact change-set，不自动选择对象、类型、事实或语义判决。
- 来源片段与必要证据按 ID 定向读取；本批未读到的内容不得声称已复核。语义不足保持 deferred 并记录具体缺口，不能因吞吐量要求自动批准或拒绝。
- 每批完成 dry-run、落盘与定向校验后覆写 resolution/handoff.md（至多 15 行）及滚动状态；只记录本批变化、累计数、未解决项和下一批入口。
- 每 3–5 批压缩上下文；恢复遵循 AGENTS.md 薄上下文不变量。客户端无主动压缩接口时记录能力限制，不虚报已压缩。
- checkpoint 复用 change-aware 定向检查，不重复全量收尾。工作包结束才运行一次 `--refresh-generated --full --check-generated`；重复执行必须保持确定性产物幂等，HEAD 漂移发布门禁继续保留，不以跳过失败冒充通过。

## 二、最小 Candidate Envelope

不同发现入口共用以下字段；类型专有字段放入 `payload`，不得复制一套新状态机。

```yaml
candidate_id: stable-id
origin_type: source | knowledge | relation_graph | external | output
origin_ref: path-or-uri
candidate_type: unit | claim | relation | evidence | theme | topic | cluster | hierarchy_change
target_ref: optional-existing-target
payload: {}
evidence_refs: []
state: candidate
decision:
  status: pending
  reason: null
  decided_by: null
  decided_at: null
created_at: ISO-8601
updated_at: ISO-8601
```

正式状态：

```text
candidate -> needs_evidence -> ready_for_review -> approved -> applied
                                  |                |          -> no_delta
                                  |                -> deferred / rejected / blocked
                                  -> deferred / rejected / blocked
```

`deferred` 只有在 evidence、target 状态、规则版本或用户指令发生变化后才能重新入队。仅因重新运行脚本不得复活。

统一候选投影额外计算 `lifecycle_class`：`active`、`terminal`、`historical_non_replay`。它是派生调度字段，不回写历史 R1 账本。`applied/no_delta/rejected` 属于 terminal；只读迁移引用属于 historical_non_replay；backlog 和研究债务只统计 active。

### 历史包内编号的只读投影兼容

旧账本若复用包内编号，可在 `06-runtime/governance/legacy-candidate-map.json` 登记 schema_version 为 `1` 的显式 `sources` 映射。每项包含真实账本 `path`、规范化 `sha256` 及完整一对一 `id_map`。映射须经 Agent 核对，不修改历史账本；投影保留 `legacy_origin_ref`，映射文件进入输入指纹。旧 `pending` 仅投影为 `candidate`（决策仍 pending），`reject` 投影为 `rejected`；不提升审批或验证状态。追加决策使用映射后的全局 ID。

未登记的重复 ID 继续阻断；指纹漂移、缺项、重复或非一对一映射均阻断发布，保留上次成功索引，错误由命令输出报告。

### 追加式 Candidate 裁决

历史 `candidate-ledger.jsonl` 是 R1 证据，不得为更新状态而原地改写。后续语义裁决写入当前 work package 的 `candidate-decision-ledger.jsonl`（支持 `03-processing/` 包内 checkpoint 及 `06-runtime/automation/` 包），由统一候选投影按 work package 路径和行序确定性叠加。每条转换至少包含：

```json
{"candidate_id":"stable-id","expected_state":"needs_evidence","state":"deferred","decision":{"status":"deferred","reason":"...","decided_by":"Agent","decided_at":"2026-08-09"},"updated_at":"2026-08-09"}
```

- 可选字段仅限 `target_ref`、`payload_patch`、`evidence_refs_add`。
- `expected_state` 必须与当前投影一致；未知 candidate、状态不符、字段非法或转换后 schema 不合法时整条转换 fail closed。
- 多次转换必须形成连续状态链，不得跳过前一条转换的实际结果。
- 转换账本属于 R1，并必须进入 candidate projection 的输入指纹；`lifecycle_class` 仍只在投影中派生。

## 三、类型化写回

| candidate_type | 写回入口 | 机械执行边界 |
|---|---|---|
| evidence / verification | `verify_apply_evidence.py` | 已批准、existing-KU、dry-run 后 apply |
| unit create / merge | `ingest` 或 `reconcile` exact change-set | 模板和字段可机械写入，类型与合并裁决不可自动化 |
| claim | claim/evidence governance exact change-set | 不自动判断 claim_scope、consensus 或 truth |
| relation | relation governance exact change-set | 不自动选择 relation_type、方向或强度 |
| theme / topic | `synthesize` boundary test -> `build-hierarchy` | 不自动宣布成熟或写入 hierarchy |
| cluster | `synthesize` boundary test | 只批准为发现信号；不得物化为 structure node，正式结果另建类型化候选 |
| hierarchy_change | `build-hierarchy` 的层级演化流程 | 必须记录 impact 与 unresolved items |

不得建立可对任意 candidate_type 自动写入任意知识文件的通用 writer。

## 四、事务与可恢复性

正式写回按以下最小事务执行：

```text
approved candidate set
-> exact apply plan
-> dry-run diff
-> apply
-> targeted validation
-> record applied / no_delta / blocked
```

- 同一文件的写回串行执行；互不相交的 collect 和只读审计可以并发。
- 长任务才需要 `runner-state.json`，并保存在当前工作包目录内。
- 全局 runtime state 仅保留为历史兼容入口，不得混合多个活跃批次的运行事实。
- 失败恢复从最后一个已验证 checkpoint 继续，不重跑已完成 collect。

## 五、Output File-back

`file_back_status` 只能使用：

```text
not_reviewed
reviewed_no_candidates
candidates_deferred
candidates_ready
applied
rejected
blocked
```

`reviewed_no_candidates` 表示已执行语义回溯但没有知识增量；`applied` 必须存在 candidate 与写回证据。旧值 `filed_back` 仅作历史兼容，不得用于新输出。

## 六、最小运行工件

按实际需要选择，禁止固定生成空工件：

```text
manifest.json              # 工作包边界
candidate-ledger.jsonl     # 存在候选时
candidate-decision-ledger.jsonl # 对历史候选作追加式裁决时
evidence.jsonl             # 存在证据收集时
apply-plan.jsonl           # 存在正式写回时
runner-state.json          # 长任务或需要恢复时
summary.md                 # 最终结果与未解决项
```
