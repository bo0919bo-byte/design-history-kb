# 《世界设计史》全书知识库（32 章）

以《世界设计史》中文译本 MinerU 解析稿为底本建成的可追溯知识库，覆盖全书 **32 章、19,278 行正文**：**7,980 个知识元、1,505 个专题、29,855 条关系索引记录**。每条知识都能回溯到原文行号，全部知识元达到 **L0（本地一手源直接核对）**。本仓库为《设计史论》课程作业「知识库建设报告」的配套工程仓库；ch06 单章实验报告另见下方评审入口。

## 一分钟看成果

| 指标 | 数值 |
|---|---|
| 知识元（KU） | **7,980** 条，8 类 |
| 底本规模 | **32** 章 / **19,278** 行正文 / 635 图版 / 136 彩图 |
| 结构节点 | **1 / 32 / 345 / 1,505**（领域／章／节／专题） |
| 关系索引 | **29,855** 条 = 12,669 显式 + 17,186 派生 |
| 图谱可见边 | **21,230** 条 |
| 受控谓词覆盖 | **68 / 68** 类，无自造谓词 |
| 证据可追溯率 | **7,980 / 7,980**（每张卡都有 `evidence_ref`） |
| 外部核验文献 | **150** 种唯一文献，覆盖 **32 / 32** 章 |
| 断链 / Frontmatter 缺失 / UNVERIFIED | **0 / 0 / 0** |

## 评审入口

| 想看什么 | 打开 |
|---|---|
| **交互式知识图谱** | `05-outputs/knowledge-graph.html`（下载后双击，需与 `knowledge-graph-data.js`、`vendor/` 同目录） |
| **图谱静态大图（ch06 阶段）** | `05-outputs/exports/knowledge-graph-snapshot.png`；全书图表见下方 |
| **全书建设报告（32 章）** | `04-knowledge/structure/_knowledge-base-report.md`（规模、方法、质量门禁与外部核验口径） |
| **全书图表（3 张）** | `04-knowledge/structure/figures/fig{1,2,3}-*.png`（规模／莫里斯／包豪斯，由全书图谱数据生成） |
| **局部子图（3 张，ch06 阶段）** | `05-outputs/exports/fig-0{1,2,3}-*.png`（印刷术链／美第奇委托／奥斯曼技艺线） |
| **建设与封版报告（ch06 阶段）** | `05-outputs/drafts/方案A-B-封版报告.md` |
| **作业报告（ch06 单章，约 1.17 万字）** | `05-outputs/drafts/作业报告-知识库建设.md`（六节：专题界定／文献来源／制作流程／知识标准／成果与评估／局限，含 3 张局部子图） |
| **Word 版报告（ch06 单章，含图）** | `05-outputs/exports/作业报告-知识库建设.docx`（A4、页码、3 图内嵌，由 `scripts/export_report_docx.py` 生成） |
| **专题史论论文（ch06 单章，约 6200 字）** | `05-outputs/drafts/专题史论论文-印刷术的三次分离.md`，Word 版见 `05-outputs/exports/专题史论论文-印刷术的三次分离.docx` |
| **外部核验文献表（4 章专项 × 24 种）** | `05-outputs/drafts/文献表-馆藏著录.md`（ch06）／`文献表-馆藏著录-ch08.md`／`文献表-馆藏著录-ch21.md`／`文献表-馆藏著录-ch32.md`（同目录；底本外均附藏品号／ISBN／DOI） |
| **外部核验文献表（其余 28 章轻量）** | `05-outputs/drafts/文献表-外部核验-其余28章.md`（每章 2 条，共 56 条） |
| **关系裁决记录 R1–R4** | `05-outputs/drafts/R1-关系候选.md` … `R4-候选盘点.md` |
| **知识元卡片** | `04-knowledge/units/`（persons / works / publications / institutions / places / procedures / terms / events） |
| **结构层** | `04-knowledge/structure/`（domain → dimensions → themes → topics） |
| **关系索引** | `04-knowledge/quality/relation-index.yml` |
| **当前健康快照** | `06-runtime/state/current-health.json` |
| **新章节复用流程** | `05-outputs/drafts/喂料SOP.md` |

## 知识元构成（全书 7,980 张）

| 类型 | 数 | 示例 |
|---|---:|---|
| person 人物 | 2,909 | 古腾堡、威廉·莫里斯、格罗皮乌斯、雷蒙德·罗维 |
| institution 机构 | 1,493 | 美第奇家族、包豪斯、德意志制造联盟、哥白林厂 |
| work 作品 | 1,373 | 切利尼盐罐、瓦西里椅、Anglepoise 台灯、「火箭号」机车 |
| term 术语 | 978 | disegno、humanism、Textura、tughra、saz 风格 |
| publication 出版物 | 740 | 《古腾堡圣经》、《纽伦堡编年史》、《寻爱绮梦》、《Domus》 |
| event 事件 | 268 | 君士坦丁堡陷落、宗教改革、1925 年巴黎博览会 |
| place 地点 | 110 | 佛罗伦萨、威尼斯、纽伦堡、伊斯坦布尔、伊兹尼克 |
| procedure 工序 | 109 | 失蜡法铸造、活字印刷、伊兹尼克制陶、布勒镶嵌 |
| **合计** | **7,980** | 涵盖 ch01–ch32 |

## 图谱怎么打开

**本地打开（推荐）**：下载仓库后双击 `05-outputs/knowledge-graph.html`，或访问 `file:///<本地路径>/05-outputs/knowledge-graph.html`。图谱使用本地 D3.js，完全离线渲染。

**看静态图**：全书三张图表见 `04-knowledge/structure/figures/fig{1,2,3}-*.png`（规模／莫里斯／包豪斯，由全书图谱数据生成）；`05-outputs/exports/knowledge-graph-snapshot.png` 为 ch06 阶段的八列布局快照，不代表全书。

**读法**：颜色 = 知识元类型；实线箭头 = 12,669 条显式关系（源 → 靶），派生反向边由脚本生成、不重复绘制；内容视图中无可见边的节点 492 个（多为术语与地点，属结构性特征，非数据缺失）；名字加粗 = 枢纽节点。全书可见边 21,230 条，关系索引 29,855 条。

## 怎么复现

```bash
python3 -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
python -m pip install -e ".[dev]"
python scripts/audit_repo.py --summary          # 仓库体检
python scripts/build_relation_index.py          # 重建关系索引
python scripts/build_knowledge_graph_data.py    # 重建图谱数据
python scripts/write_current_health.py          # 刷新健康快照
python scripts/audit_rule_drift.py              # 规则漂移检查
```

完整流程见 `05-outputs/drafts/喂料SOP.md`：源文件准备 → 登记 → 处理包 → 建卡 → 结构层 → 关系抽取 → 投影校验，共六步。

## 系统说明（技术文档）

### 先看哪里

| 入口 | 路径 |
|---|---|
| 权威总纲 | `AGENTS.md` |
| 工作流路由 | `.agents/pipeline.md` |
| 自动化风险语义 | `.agents/guards/automation-risk-policy.md` |
| 可执行安全门禁 | `scripts/agent_guard.py`；`.codex/hooks.json`；`.claude/settings.json` |
| Skill 导航与契约 | `.agents/skills/`（18 leaf） |
| 领域覆盖规则 | `01-domain/workflow-overrides.md` |
| 摄入契约 | `.agents/skills/01-intake/ingest/references/distillation-system-contract.md` |
| KU 字段与存储规范 | `.agents/skills/01-intake/ingest/references/knowledge-unit-field-contract.md` |
| relation 治理 | `.agents/skills/05-quality/lint/references/relation-governance.md` |
| claim / evidence 治理 | `.agents/skills/05-quality/lint/references/claim-evidence-governance.md` |
| 当前机器状态 | `06-runtime/state/current-health.json` |
| 治理待办 | `06-runtime/governance/governance-backlog.md` |
| 运行批次索引 | `06-runtime/automation/index.md` |
| 运行工件保留策略 | `.agents/skills/00-coordination/system-upgrade/references/runtime-artifact-retention.md` |
| 系统升级日志 | `06-runtime/governance/system-upgrade-log.md` |

历史 automation 只保留 evidence、decision、plan、manifest、result 和 summary，不保留可误作现行入口的一次性 writer。R2 只有在 manifest 明确列出输出且哈希匹配时才成立；inventory/summary 默认按 R1 provenance 保留。

### 三层架构

```text
Layer 3 - Structure Nodes    domains / dimensions / themes / topics   04-knowledge/structure/
Layer 2a - Knowledge Units   persons / institutions / places / works / publications
                             terms / procedures / events              04-knowledge/units/
Layer 2b - Assertion         claim-registry.yml / relation-index.yml  04-knowledge/quality/
```

`claim` 不是 knowledge unit。structure node 用于组织多个知识元，不得与知识元类型混写。层级主轴是 `domain -> dimension -> theme -> topic -> KU`。Theme 是必要的 Level 3 问题群，Topic 是具体研究问题，KU 以多对多 membership 提供材料。Cluster 可扫描 KU、Topic、Theme、Dimension 或 Domain，但只作为发现候选，不进入正式层级；Level 2 维度不是独立领域。

### 目录结构

```text
AGENTS.md    权威总纲          CLAUDE.md  Claude Code 薄适配入口
.agents/     workflow router、guards 与唯一 Skill 语义根
.codex/      Codex Hook 配置   .claude/   Claude Code Hook 与 Skill 发现适配
01-domain/   taxonomy、dimension、workflow 和命名规则
02-sources/  只读来源          03-processing/  摄入覆盖证明与处理中间产物
04-knowledge/ units、structure、quality 和 hierarchy
05-outputs/  查询、写作和展示输出
06-runtime/  当前派生状态、治理、work package 与评测
scripts/     受控机械执行器    tests/     自动化回归测试
```

### 工作流

```text
生产：source -> semantic processing -> candidate decision -> typed write-back -> knowledge
成长：knowledge/output/external signal -> discovery -> candidate -> typed write-back
治理：targeted check -> risk gate -> final closeout
```

任务按事件进入相关 Skill，不要求依次跑完固定阶段。候选决策必须筛查现有对象、重复与冲突；完整冲突裁决只在命中冲突信号时运行。Agent 负责语义阅读和裁决；脚本负责索引、校验、dry-run、状态刷新及已批准的机械写回。

仓库内只保留 `.agents/skills/` 一个 Skill 语义权威根；`.claude/skills/` 只含指向权威目录的 Git symlink。Windows 在 `core.symlinks=false` 时可能把它们物化为相对路径 stub，仓库审计只验证目标声明，不能据此声称 Claude 运行时已经发现 Skill。分类 README 只做导航，不能被当作可运行 Skill。常规执行规则直接写在 `SKILL.md`，只有共享、长篇或条件性契约才使用 direct reference，不允许隐藏的二次跳转。

Markdown guards 说明风险语义；Codex 和 Claude Code 的项目 Hook 统一调用 `scripts/agent_guard.py` 执行硬阻断。首次使用时必须在客户端确认项目与 Hook 已被信任；未检查实际加载状态时，不得把配置文件存在解释成门禁已运行。

### 常用命令

首次克隆后建立受管 Python 环境（要求 Python 3.10+，完整验收需开发依赖）：

```bash
python3 -m venv .venv && source .venv/bin/activate
python -m pip install --upgrade pip && python -m pip install -e ".[dev]"

python scripts/audit_repo.py --summary                          # 快速审计
python scripts/build_runtime_index.py                           # 紧凑运行索引
python scripts/run_sync_closure.py                              # 最近邻只读门禁
python scripts/run_sync_closure.py --refresh-generated --full --check-generated
git fetch origin main && git rev-list --left-right --count origin/main...main
python scripts/evidence_batch_runner.py --batch-manifest <manifest.json>
```

正式验证写回必须走 `collect -> evidence JSONL -> scripts/verify_apply_evidence.py --apply`。禁止脚本自动提升 confidence、consensus 或 verification 状态，禁止用机械信号替代语义裁决。

Git 只保留 `main`。Codex、VS Code 和命令行均不得创建功能分支或额外 worktree；提交前门禁会拒绝单主线漂移。
