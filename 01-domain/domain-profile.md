# 领域声明模板

> 这是 My-Agent 唯一的领域配置入口。新建项目时填写本文件。
> 不要把领域假设写进脚本、Skill 或知识元契约；领域差异只能在这里与 `01-domain/` 的其他注册表中表达。

---

## 一、基本信息

```yaml
domain_name: ""                 # 例如：设计史 / 科学史 / 城市研究
domain_slug: ""                 # 英文 kebab-case
language_policy: 中文优先        # 正文语言
citation_style: Chicago 17th    # 引用格式
```

## 二、范围

```yaml
scope_in:
  - ""                          # 纳入的研究对象
scope_out:
  - ""                          # 明确排除的对象
core_questions:
  - ""                          # 2–5 个核心问题
```

## 三、默认结构

是否启用五级结构？默认启用。

```yaml
hierarchy:
  levels:
    - domain
    - dimension
    - theme
    - topic
    - ku
  default_dimensions: []        # 可选；先留空，由知识积累后涌现
  theme_code_pattern: "A.1"     # 可选；不填则不强制编码
  notes: ""
```

填写原则：

- 不要预先塞入大量维度或主题；先让知识积累，再通过 `synthesize` / `build-hierarchy` 形成候选。
- 若项目规模较小，可以只用 `domain → topic → ku`，但要在 `notes` 明确声明。
- 结构变化必须记录在 `04-knowledge/structure/hierarchy/` 与 `06-runtime/governance/system-upgrade-log.md`。

## 四、知识元类型

12 类知识元默认全部启用，类型清单以 `taxonomy-registry.yml` 为准。若明确不需要某类，可在此声明，但仍保留目录：

```yaml
ku_types:
  enabled:
    - person
    - family
    - institution
    - place
    - polity
    - work
    - architecture
    - publication
    - archive
    - term
    - procedure
    - event
  disabled: []
```

## 五、来源偏好

```yaml
source_preferences:
  preferred_types: []           # 例如 [archive, book, journal-article]
  preferred_tiers: []           # 例如 [primary, secondary]
  minimum_evidence: source_backed
  notes: ""
```

## 六、输出偏好

```yaml
output_preferences:
  default_output_types:
    - research-report
    - literature-review
    - research-outline
  file_back_required: true
  notes: ""
```

## 七、完成检查

- [ ] `domain_name` 与 `domain_slug` 已填写
- [ ] `scope_in` / `scope_out` 至少各 1 条
- [ ] `core_questions` 至少 2 条
- [ ] 结构层级已声明
- [ ] 已运行 `python -X utf8 -B scripts/audit_repo.py --summary`
- [ ] 已在 `06-runtime/governance/system-upgrade-log.md` 记录本次配置
