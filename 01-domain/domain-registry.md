# Domain Registry — 领域演化注册规则

Domain 是五级主干的 Level 1，表示一套能够独立提出问题、组织分析维度并持续吸收来源的研究领域。本文件只定义演化规则；当前实例由 `domain-profile.md` 声明。

## 一、层级关系

```text
Domain -> Dimension -> Theme -> Topic -> KU
```

- Domain 定义总问题域和纳入/排除边界。
- 一个 Domain 必须能够稳定组织多个 Dimension。
- 跨 Domain 的 KU 或 Topic 使用关系与辅助归属表达，不复制知识元。

## 二、Domain Candidate 条件

只有同时满足以下条件，才可提出新 Domain：

1. 新知识无法在不稀释现有 Domain 边界的情况下自然归入；
2. 已形成独立核心研究问题，而不只是一个新 Theme 或 Dimension；
3. 能稳定组织至少 2 个 Dimension，每个 Dimension 已有 Theme、Topic 与 KU/claim/evidence 支撑；
4. 得到多个独立来源持续支持，并通过反例与边界测试；
5. 已说明与现有 Domain 的重叠、迁移、跨域关系和查询价值。

Cluster 密度、共享标签或来源数量只能召回 Domain Candidate，不能自动创建 Domain。

## 三、生命周期

```text
candidate -> needs_evidence -> ready_for_review -> approved
         -> pilot -> active | merged | split | deprecated
```

审批与结构迁移由 `build-hierarchy` 执行；状态检查由 `inspector` 报告。历史 Domain 标识必须保留映射，KU 不因 Domain 调整而复制。

## 四、当前 Domain

| slug | 名称 | 状态 |
|---|---|---|
| design-history | 设计史（继承domain-profile现有声明） | pilot；现有A/B/C三个试运行维度，未宣称稳定领域体系 |
