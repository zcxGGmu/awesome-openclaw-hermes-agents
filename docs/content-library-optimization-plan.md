# Awesome OpenClaw + Hermes Agents 内容库优化方案

> **For Hermes:** Use `writing-plans` / `subagent-driven-development` to execute this plan task-by-task. Do not implement large rewrites in one pass; every phase must preserve provenance, run validation, and keep generated files reproducible.

**日期：** 2026-07-28
**适用仓库：** `zcxGGmu/awesome-openclaw-hermes-agents`
**目标：** 在当前“语义化内容库”基础上，进一步优化信息架构、来源可追溯性、目录可读性、链接完整性、自动化校验和维护流程，让该项目从“内容搬运合集”升级为“可持续维护的 Agent 生态知识库”。

---

## 1. 背景与需求复盘

用户最初目标不是建立简单索引，而是把以下四个项目整合为一个更大的 GitHub 项目：

- `aliaihub/awesome-hermes-usecases`
- `AlexAnys/awesome-openclaw-usecases-zh`
- `mergisi/awesome-openclaw-agents`
- `0xNyk/awesome-hermes-agent`

随后需求逐步明确为：

1. **不能只做链接索引**：需要完整迁移内容。
2. **不能按来源仓库简单堆放**：需要结合当前项目重新组织目录结构和目录名称。
3. **README 要具备强 GitHub landing page 风格**：参考 `code-yeongyu/oh-my-openagent` 的呈现方式。
4. **内容必须可追溯**：用户询问 `0xNyk/awesome-hermes-agent` 内容在哪个目录，说明“来源视图”仍然重要。
5. **项目应具备最佳工程实践**：不仅要好看，还要可维护、可校验、可迭代。

因此，当前项目的核心定位应定义为：

> 一个按使用场景重新组织、保留完整来源追踪、可自动刷新和校验的 Hermes / OpenClaw Agent 内容知识库。

---

## 2. 当前项目调研结论

### 2.1 当前目录结构

当前项目已从原始 `collections/` 迁移结构升级为语义化 `content/` 结构：

```text
content/
├── 00-ecosystem-guides/
├── 10-use-cases/
├── 20-agent-templates/
├── 30-skills/
├── 40-configs/
└── 50-demos-and-playbooks/
```

这一步方向正确：顶层目录已经不再暴露来源仓库名称，而是按用户使用场景组织。

### 2.2 当前内容规模

本地扫描结果：

| 维度 | 数量 |
|---|---:|
| 上游来源仓库 | 4 |
| 语义化迁移文件 | 615 |
| Markdown 文件 | 551 |
| Catalog 条目 | 1,172 |
| Use cases | 101 |
| Agent templates | 199 |
| Skills | 19 |
| Configs | 11 |
| Demos | 8 |
| Playbooks | 19 |
| Ecosystem resources | 815 |

### 2.3 当前内容分布

| 目录 | 文件数 | 说明 |
|---|---:|---|
| `content/00-ecosystem-guides` | 53 | 上游 README、生态图谱、资产、贡献/安全/项目说明等 |
| `content/10-use-cases` | 115 | Hermes 与 OpenClaw 中文用例 |
| `content/20-agent-templates` | 340 | OpenClaw SOUL Agent 模板及 `agents.json` |
| `content/30-skills` | 41 | Claude/Gemma skills 示例 |
| `content/40-configs` | 19 | OpenClaw/provider/model/runtime 配置 |
| `content/50-demos-and-playbooks` | 47 | Hermes demos、OpenClaw quickstart、memory wiki、验证脚本等 |

### 2.4 来源映射现状

当前来源文件被分散到多个语义目录：

| 来源 | 当前语义路径分布 |
|---|---|
| `awesome-hermes-usecases` | `content/00-ecosystem-guides/hermes-usecases`、`content/10-use-cases/hermes-agent`、`content/50-demos-and-playbooks/hermes-agent` |
| `awesome-openclaw-usecases-zh` | `content/00-ecosystem-guides/openclaw-usecases-cn`、`content/10-use-cases/openclaw-cn` |
| `awesome-openclaw-agents` | `content/00-ecosystem-guides/openclaw-agents`、`content/20-agent-templates/openclaw`、`content/30-skills/openclaw`、`content/40-configs/openclaw`、`content/50-demos-and-playbooks/openclaw` |
| `awesome-hermes-agent` | `content/00-ecosystem-guides/hermes-agent` |

这说明当前语义组织合理，但**按来源反查的入口不足**。用户询问 `0xNyk/awesome-hermes-agent` 在哪，就是这个缺口的直接证据。

### 2.5 当前文档现状

当前 `docs/` 下已有：

```text
docs/project-organization.md
docs/reading-guide.md
```

这两个文档是好的起点，但不足以支撑长期维护：

- 缺少来源索引文档。
- 缺少目录命名规范。
- 缺少内容归类规则。
- 缺少贡献者指南与刷新流程的详细 runbook。
- 缺少内部链接治理策略。
- 缺少 generated files 的一致性检查策略。

### 2.6 当前主要质量风险

本地 Markdown 链接扫描结果：

```text
Markdown files: 551
Local links: 1137
Missing local targets: 612
```

主要原因：

1. 上游 README 原本假设自己位于原仓库根目录。
2. 当前项目把内容移动到语义目录后，上游 README 中的相对链接没有同步改写。
3. `CATALOG.md` 中仍可能包含来自上游 README 的相对链接或不存在的源内路径。
4. 当前 `validate_catalog.py` 只校验 catalog 条目路径，不校验所有 Markdown 文件内部链接。

这不是阻止当前项目发布的问题，但它是后续质量优化的最高优先级之一。

---

## 3. 核心问题诊断

### 3.1 信息架构已经语义化，但缺少“双视图”

当前只有“按用途浏览”的语义目录：

```text
content/10-use-cases/
content/20-agent-templates/
...
```

但用户仍然会按来源查找：

```text
0xNyk/awesome-hermes-agent 在哪？
mergisi/awesome-openclaw-agents 的内容在哪？
中文 OpenClaw usecases 被拆到哪里了？
```

因此项目需要同时支持三种导航视图：

1. **按用途**：当前 `content/` 已基本满足。
2. **按来源**：需要新增来源索引。
3. **按任务/场景**：需要新增面向 builder 的任务入口。

### 3.2 Catalog 太大，不适合作为唯一索引

`CATALOG.md` 当前有 1,172 条，适合搜索，不适合阅读。应拆分为多个生成索引：

```text
docs/indexes/use-cases.md
docs/indexes/agent-templates.md
docs/indexes/skills.md
docs/indexes/configs.md
docs/indexes/playbooks.md
docs/indexes/by-source.md
```

`CATALOG.md` 继续作为总目录，但不应该承担所有导航职责。

### 3.3 移动内容后没有系统处理相对链接

语义化目录的代价是：上游文档中的相对链接会失效。例如：

```text
content/00-ecosystem-guides/hermes-usecases/README.md
```

其中可能仍然引用：

```text
usecases/daily-briefing-bot.md
demos/openwebui/
research/unverified.md
```

但这些文件已经被移动到：

```text
content/10-use-cases/hermes-agent/daily-briefing-bot.md
content/50-demos-and-playbooks/hermes-agent/demos/openwebui/
content/50-demos-and-playbooks/hermes-agent/research/unverified.md
```

因此需要一个 path-map-aware 的链接改写或校验机制。

### 3.4 来源溯源数据存在，但人类入口不足

已有：

```text
data/path-map.json
data/content-manifest.json
data/catalog.json
```

但这些是机器可读文件。普通用户不应该打开 JSON 才能知道内容来自哪里。需要生成：

```text
docs/indexes/by-source.md
```

并在 README 中提供明确入口。

### 3.5 维护流程还不够闭环

当前维护命令是：

```bash
python scripts/sync_content.py --sources-dir ../_awesome_sources
python scripts/build_catalog.py
python scripts/validate_content.py
python scripts/validate_catalog.py
```

但缺少：

- 检查 generated files 是否与脚本输出一致。
- 检查 Markdown 本地链接。
- 检查 source manifest 与 path map 是否一致。
- 检查 README 数字是否与 catalog 数字一致。
- 检查所有来源是否有 license 信息。

---

## 4. 优化目标

### 4.1 产品目标

把项目从“语义化内容搬运仓库”升级为：

> Hermes / OpenClaw Agent 生态的可浏览、可追溯、可维护、可自动验证的知识库。

### 4.2 工程目标

- 所有上游文件保留来源记录。
- 所有语义目录由脚本生成或可重建。
- 所有 generated index 可重复生成。
- 所有本地 Markdown 链接可校验。
- 用户可按来源、用途、任务、类型四种方式导航。
- README 只承担 landing page 职责，不承载过多索引。

### 4.3 用户体验目标

用户进入仓库后应能在 30 秒内回答：

1. 这个项目是什么？
2. 我要找 use case 去哪里？
3. 我要找 agent template 去哪里？
4. 某个上游仓库内容被放到哪里？
5. 怎么更新和校验这个项目？

---

## 5. 推荐目标结构

### 5.1 保持当前 `content/` 主结构

当前结构总体合理，建议保留：

```text
content/
├── 00-ecosystem-guides/
├── 10-use-cases/
├── 20-agent-templates/
├── 30-skills/
├── 40-configs/
└── 50-demos-and-playbooks/
```

不建议再做一次大规模顶层重命名，因为：

- 已经比 `collections/` 更符合用户需求。
- 目录编号便于 GitHub 排序。
- 当前脚本与 catalog 已适配。
- 继续大规模迁移会增加链接和历史噪音。

### 5.2 新增 `docs/indexes/`

建议新增：

```text
docs/indexes/
├── README.md
├── by-source.md
├── by-task.md
├── by-content-type.md
├── by-agent-domain.md
├── use-cases.md
├── agent-templates.md
├── skills.md
├── configs.md
└── playbooks.md
```

用途：

- `by-source.md`：回答“某个上游仓库内容在哪”。
- `by-task.md`：按“我要做什么”导航。
- `by-content-type.md`：按 use case / template / skill / config / demo 导航。
- `by-agent-domain.md`：按 marketing / finance / devops / security 等 agent domain 导航。

### 5.3 新增 `docs/governance/`

建议新增：

```text
docs/governance/
├── curation-policy.md
├── taxonomy.md
├── linking-policy.md
├── provenance-policy.md
└── generated-files-policy.md
```

用途：

- 明确内容如何分类。
- 明确哪些文件可手工编辑，哪些文件必须脚本生成。
- 明确链接策略：本地链接优先，外部链接保留，无法解析时标记。
- 明确来源和 license 处理方式。

### 5.4 新增 `docs/runbooks/`

建议新增：

```text
docs/runbooks/
├── refresh-upstream.md
├── rebuild-catalog.md
├── validate-links.md
└── release-checklist.md
```

用途：给维护者可复制执行的操作步骤。

### 5.5 新增 `sources/` 轻量来源视图（可选）

如果希望用户更直观按来源浏览，可新增生成型 Markdown 文件：

```text
sources/
├── README.md
├── awesome-hermes-usecases.md
├── awesome-openclaw-usecases-zh.md
├── awesome-openclaw-agents.md
└── awesome-hermes-agent.md
```

注意：不建议在 `sources/` 复制文件内容。它应该只做索引页，指向 `content/...`。

---

## 6. 分阶段实施计划

## Phase 0 — 建立优化基线

**目标：** 固化当前状态，确保后续优化可度量。

### Task 0.1：记录当前仓库基线

**文件：**

- 修改：`docs/content-library-optimization-plan.md`

**动作：** 在本文档中记录当前扫描结果：

- 4 个来源仓库
- 615 个迁移文件
- 1,172 个 catalog 条目
- 551 个 Markdown 文件
- 1,137 个本地 Markdown 链接
- 612 个缺失本地链接目标

**验证：**

```bash
python scripts/validate_content.py
python scripts/validate_catalog.py
```

期望：

```text
Content OK: 4 sources, 615 semantically organized files
Catalog OK: 1172 entries, 4 sources
```

---

## Phase 1 — 补齐来源视图

**优先级：最高**
**原因：** 用户已经明确询问某个来源仓库内容在哪。

### Task 1.1：生成来源索引 `docs/indexes/by-source.md`

**文件：**

- 新增：`docs/indexes/by-source.md`
- 修改：`scripts/build_catalog.py` 或新增 `scripts/build_indexes.py`

**内容要求：**

每个来源应包含：

- 上游仓库 URL
- commit 快照
- license
- 文件总数
- catalog 条目总数
- 当前语义路径分布
- 关键入口文件

示例结构：

```markdown
## 0xNyk/awesome-hermes-agent

- Upstream: https://github.com/0xNyk/awesome-hermes-agent
- Snapshot: `27389ad544f9`
- License: CC BY 4.0
- Files: 22
- Main location: `content/00-ecosystem-guides/hermes-agent/`

### Key files

- `content/00-ecosystem-guides/hermes-agent/README.md`
- `content/00-ecosystem-guides/hermes-agent/assets/`
- `content/00-ecosystem-guides/hermes-agent/SECURITY.md`
```

**验收标准：** 用户不需要打开 JSON，也能回答“某个上游仓库内容在哪”。

### Task 1.2：在 README 增加“By Source”入口

**文件：**

- 修改：`README.md`

**建议位置：** `Start Here` 或顶部链接区。

**新增链接：**

```markdown
[By Source](docs/indexes/by-source.md)
```

**验收标准：** README 顶部 30 秒内可找到来源索引。

---

## Phase 2 — 拆分大 Catalog

**优先级：高**
**原因：** `CATALOG.md` 过大，不适合作为主要阅读入口。

### Task 2.1：新增类型索引目录

**文件：**

- 新增：`docs/indexes/use-cases.md`
- 新增：`docs/indexes/agent-templates.md`
- 新增：`docs/indexes/skills.md`
- 新增：`docs/indexes/configs.md`
- 新增：`docs/indexes/playbooks.md`
- 新增：`docs/indexes/resources.md`

**生成来源：** `data/catalog.json`

**建议格式：**

```markdown
# Use Cases

| Title | Category | Source | Path |
|---|---|---|---|
| Daily Briefing Bot | hermes-agent | awesome-hermes-usecases | `content/10-use-cases/...` |
```

**验收标准：** 每个索引文件不超过合理长度，便于 GitHub 阅读。

### Task 2.2：保留 `CATALOG.md` 但改成总览

`CATALOG.md` 可继续生成，但建议改为：

- Summary
- Source coverage
- Links to split indexes
- Top-level grouped lists

详细条目转移到 `docs/indexes/*.md`。

**风险：** 当前已有用户可能依赖 `CATALOG.md`。
**缓解：** 保留旧 anchor：`#usecase`、`#agent-template`、`#skill` 等。

---

## Phase 3 — 修复移动后的内部链接

**优先级：高**
**原因：** 当前本地 Markdown 链接扫描显示 612 个缺失目标。

### Task 3.1：新增 path-map-aware 链接校验脚本

**文件：**

- 新增：`scripts/validate_markdown_links.py`
- 修改：`.github/workflows/validate.yml`

**逻辑：**

1. 扫描根目录、`docs/`、`content/` 下的 Markdown 文件。
2. 忽略外部链接、mailto、纯 anchor。
3. 对本地相对链接先按当前位置解析。
4. 如果不存在，再通过 `data/path-map.json` 查找原始路径是否已被移动。
5. 输出：
   - truly broken links
   - moved-but-resolvable links
   - external links skipped

**验收标准：** CI 能区分“真正坏链”和“可通过 path-map 修复的迁移链”。

### Task 3.2：新增链接改写脚本

**文件：**

- 新增：`scripts/rewrite_internal_links.py`

**模式：**

```bash
python scripts/rewrite_internal_links.py --dry-run
python scripts/rewrite_internal_links.py --write
```

**规则：**

- 只改写本地相对链接。
- 不改写外部链接。
- 不改写代码块中的链接。
- 使用 `path-map.json` 将旧相对路径改为新 `content/...` 相对路径。
- 默认 dry-run，必须显式 `--write` 才落盘。

**验收标准：** 缺失本地链接数量显著下降，并且 CI 可验证。

### Task 3.3：决定是否改写上游 README

有两种策略：

| 策略 | 优点 | 缺点 | 建议 |
|---|---|---|---|
| 保留上游文件原样，仅生成外部索引 | 最安全，便于上游刷新 | 内容内链大量失效 | 短期可接受 |
| 改写语义目录下的本地相对链接 | 阅读体验最好 | 上游刷新时需要重复改写 | 推荐中期实施 |
| 保留 raw source view + semantic view 双副本 | 最完整 | 文件重复，仓库变大 | 不推荐 |

建议选择：**改写语义目录下的本地相对链接，同时保持 `path-map.json` 可追溯。**

---

## Phase 4 — 建立分类法与内容治理

**优先级：中高**

### Task 4.1：新增 taxonomy 文档

**文件：**

- 新增：`docs/governance/taxonomy.md`

**内容：**

定义内容类型：

- `ecosystem-guide`
- `usecase`
- `agent-template`
- `skill`
- `config`
- `demo`
- `playbook`
- `resource`

定义领域分类：

- developer-workflows
- marketing-content
- business-operations
- finance-trading
- research-learning
- devops-infra
- security-assurance
- personal-productivity
- china-local-platforms

**验收标准：** 任何新增文件都能根据规则归类。

### Task 4.2：生成 `data/taxonomy.json`

**文件：**

- 新增：`data/taxonomy.json`
- 修改：`scripts/build_catalog.py`

**目标：** 不要把分类信息散落在 README 文案里，应有机器可读来源。

示例：

```json
{
  "content_types": ["usecase", "agent-template", "skill"],
  "domains": ["developer-workflows", "finance-trading"],
  "platforms": ["Hermes", "OpenClaw", "Feishu", "WeCom"]
}
```

---

## Phase 5 — 强化生成物一致性

**优先级：中高**

### Task 5.1：新增 generated freshness 检查

**文件：**

- 新增：`scripts/check_generated_fresh.py`
- 修改：`.github/workflows/validate.yml`

**逻辑：**

1. 运行 `scripts/build_catalog.py`。
2. 检查 `git diff --exit-code`。
3. 如果有 diff，说明开发者忘记提交生成物。

**验收标准：** CI 能阻止“脚本改了但 catalog/json 没更新”的 PR。

### Task 5.2：README 数字自动化

当前 README 中写有：

- 615 files
- 1172 entries
- 101 use cases
- 199 agent templates

这些数字来自生成物，但 README 是手写文件。建议：

1. 短期：在维护 checklist 中要求手动核对。
2. 中期：新增 `scripts/update_readme_stats.py` 只替换 marker 中的数字。

示例 marker：

```markdown
<!-- STATS:START -->
...
<!-- STATS:END -->
```

**验收标准：** README 不会因 catalog 更新而数字失真。

---

## Phase 6 — README 与文档体系优化

**优先级：中**

### Task 6.1：README 保持 landing page，不继续堆内容

当前 README 已参考 `oh-my-openagent` 风格完成：

- 顶部居中标题
- badges
- NOTE/TIP callouts
- Skip This README
- Highlights
- Fast Paths
- Maintainer commands

后续不应继续把大量索引塞回 README。README 应保持：

```text
定位 → 快速入口 → highlights → fast paths → maintenance → attribution
```

### Task 6.2：新增 docs 首页

**文件：**

- 新增：`docs/README.md`

**内容：**

```markdown
# Documentation

- Reading guide
- Project organization
- Optimization plan
- Indexes
- Governance
- Runbooks
```

**验收标准：** `docs/` 不再只是松散文件。

### Task 6.3：补充贡献者指南

当前根目录有 `CONTRIBUTING.md`，但它是在早期索引版本中创建的，需要与当前语义结构对齐。

**文件：**

- 修改：`CONTRIBUTING.md`

**应包含：**

- 如何添加新上游来源。
- 如何将新文件映射到 `content/`。
- 如何更新 catalog。
- 如何处理 license。
- 如何运行校验。

---

## Phase 7 — 可选：增加来源别名入口

**优先级：中低**

如果未来用户频繁按来源查找，可新增：

```text
sources/
├── README.md
├── awesome-hermes-usecases.md
├── awesome-openclaw-usecases-zh.md
├── awesome-openclaw-agents.md
└── awesome-hermes-agent.md
```

这些文件只做索引，不复制内容。

示例：

```markdown
# awesome-hermes-agent

Original: https://github.com/0xNyk/awesome-hermes-agent

## Current locations

- Ecosystem guide: `content/00-ecosystem-guides/hermes-agent/README.md`
- Assets: `content/00-ecosystem-guides/hermes-agent/assets/`
- Security: `content/00-ecosystem-guides/hermes-agent/SECURITY.md`
```

---

## 7. 推荐实施顺序

建议按以下顺序执行：

1. **P0：生成 `docs/indexes/by-source.md`**
   解决用户已经暴露出的来源查找痛点。

2. **P1：新增 `scripts/validate_markdown_links.py`**
   把 612 个潜在坏链纳入工程治理。

3. **P2：拆分 Catalog 到 `docs/indexes/`**
   降低 `CATALOG.md` 的阅读压力。

4. **P3：新增 governance/runbooks 文档**
   降低未来维护成本。

5. **P4：README stats 自动化**
   防止展示数字失真。

6. **P5：可选 source alias 页面**
   如果用户持续按来源查找，再做 `sources/`。

---

## 8. 验收标准

最终优化完成后，应满足：

### 8.1 用户体验验收

- 用户能在 README 顶部找到：
  - content 入口
  - catalog 入口
  - reading guide
  - source index
- 用户能在 30 秒内找到 `0xNyk/awesome-hermes-agent` 的当前位置。
- 用户能按：
  - 来源
  - 用途
  - 类型
  - 任务
  四种方式浏览内容。

### 8.2 工程验收

必须通过：

```bash
python scripts/validate_content.py
python scripts/validate_catalog.py
python scripts/validate_markdown_links.py
python scripts/check_generated_fresh.py
```

期望：

```text
Content OK
Catalog OK
Markdown links OK
Generated files fresh
```

### 8.3 数据一致性验收

- `data/content-manifest.json` 文件数与实际 `content/` 文件数一致。
- `data/path-map.json` 覆盖所有迁移文件。
- `data/catalog.json` 的条目路径都存在或为有效外部链接。
- README 中统计数字与 `data/catalog.json` 一致。

### 8.4 维护验收

任意维护者可以执行：

```bash
python scripts/sync_content.py --sources-dir ../_awesome_sources
python scripts/build_catalog.py
python scripts/validate_content.py
python scripts/validate_catalog.py
```

并得到可提交的确定性结果。

---

## 9. 风险与缓解

| 风险 | 影响 | 缓解 |
|---|---|---|
| 上游内容更新导致路径变化 | catalog/path-map 失效 | 所有路径由 `sync_content.py` 生成，不手写 |
| 内部链接大量断裂 | GitHub 阅读体验下降 | 新增 path-map-aware link checker / rewriter |
| Catalog 过大 | 用户难以浏览 | 拆分到 `docs/indexes/*.md` |
| README 数字失真 | 降低可信度 | 使用 marker 自动更新 stats |
| License 误用 | 合规风险 | `SOURCES.md` + manifest 保留 license；贡献指南强调检查 |
| 手工编辑 generated 文件 | 后续刷新覆盖 | generated files policy + freshness CI |
| 语义目录与来源查找冲突 | 用户找不到原仓库内容 | `docs/indexes/by-source.md` + 可选 `sources/` |

---

## 10. 非目标

本优化方案不建议做以下事情：

1. **不恢复 `collections/` 原始来源目录。**
   这会退回“按来源堆放”的结构。

2. **不复制两份完整内容。**
   会导致仓库膨胀、链接混乱、维护成本翻倍。

3. **不把所有索引塞进 README。**
   README 应是 landing page，不是数据库。

4. **不手工维护大型 catalog。**
   Catalog 必须由脚本生成。

5. **不在没有 license 说明的情况下扩展内容再分发。**
   上游 license 必须可追溯。

---

## 11. 结论

当前项目已经完成了关键的第一步：从原始仓库迁移升级为语义化 `content/` 内容库。下一阶段的关键不是继续大规模移动文件，而是补齐“导航层”和“治理层”：

- 来源索引解决“这个上游内容在哪”的问题。
- 拆分索引解决 `CATALOG.md` 过大的问题。
- 链接校验/改写解决语义迁移后的阅读体验问题。
- governance/runbooks 解决长期维护问题。
- generated freshness 解决脚本与生成物漂移问题。

推荐立即从 **Phase 1：来源索引** 和 **Phase 3：Markdown 链接治理** 开始，因为它们直接对应当前用户暴露出的痛点和本地扫描发现的最大质量风险。
