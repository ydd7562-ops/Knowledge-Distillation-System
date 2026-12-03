# 领域声明模板

> 这是 My-Agent 唯一的领域配置入口。新建项目时填写本文件。
> 不要把领域假设写进脚本、Skill 或知识元契约；领域差异只能在这里与 `01-domain/` 的其他注册表中表达。

---

## 一、基本信息

```yaml
domain_name: "设计史"
domain_slug: "design-history"
language_policy: 中文优先        # 正文语言
citation_style: Chicago 17th    # 引用格式
```

## 二、范围

```yaml
scope_in:
  - "人造物的设计、制作与使用，及其在文明史中的演变"
  - "支撑设计的工艺传统、书写记录与制度环境"
scope_out:
  - "纯艺术史的美学评价（除非与造物实践直接相关）"
  - "当代工业设计的工程实现细节"
core_questions:
  - "一种工艺或器物，在什么条件下被命名为一个可比较的分类单位？"
  - "统治实体、书写系统与造物实践之间如何相互支撑？"
  - "设计的知识以什么载体（口传、文本、实物）留存并跨代传递？"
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
