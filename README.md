# 设计史论专题知识库 · 第 6 章「欧洲文艺复兴与奥斯曼帝国（1200—1750）」

以《世界设计史》第 6 章为底本建成的可追溯知识库：**144 个知识元、27 个结构节点、424 条关系**，每一条知识都能回溯到原文行号，全部知识元达到 **L0（本地一手源直接核对）**。

本仓库是《设计史论》课程作业「知识库建设报告」的配套工程仓库，包含知识库本体、建设流水线、校验脚本与可视化产物。

---

## 一分钟看成果

| 指标 | 数值 |
|---|---|
| 知识元（KU） | **144** 条，8 类 |
| 结构节点 | **27** 个（1 Domain / 2 Dimension / 7 Theme / 17 Topic） |
| 关系索引 | **424** 条 = 268 条层级挂载 + 78 条人工裁决 + 78 条派生反向 |
| 关系类型覆盖 | **30 / 68** |
| 证据可追溯率 | **144 / 144**（每张卡都有 `evidence_ref`） |
| 验证级别 | **144 / 144 为 L0** |
| 图谱 | 144 节点 / 156 边（内容视图） |

---

## 评审入口

| 想看什么 | 打开 |
|---|---|
| **交互式知识图谱** | `05-outputs/knowledge-graph.html`（下载后本地双击；需与 `knowledge-graph-data.js`、`vendor/` 同目录） |
| **图谱静态大图** | `05-outputs/exports/knowledge-graph-snapshot.png` |
| **建设与封版报告** | `05-outputs/drafts/方案A-B-封版报告.md` |
| **关系裁决记录（R1–R4）** | `05-outputs/drafts/R1-关系候选.md` … `R4-候选盘点.md` |
| **知识元卡片** | `04-knowledge/units/`（persons / works / publications / institutions / places / procedures / terms / events） |
| **结构层** | `04-knowledge/structure/`（domain → dimensions → themes → topics） |
| **关系索引** | `04-knowledge/quality/relation-index.yml` |
| **当前健康快照** | `06-runtime/state/current-health.json` |
| **新章节复用流程** | `05-outputs/drafts/喂料SOP.md` |

---

## 知识元构成

| 类型 | 数量 | 示例 |
|---|---:|---|
| person 人物 | 48 | 古腾堡、阿尔都斯·马努提乌斯、韦罗基奥、苏莱曼一世 |
| term 术语 | 23 | disegno、humanism、Textura、tughra、saz 风格 |
| publication 出版物 | 18 | 《古腾堡圣经》、《纽伦堡编年史》、《寻爱绮梦》 |
| institution 机构 | 15 | 美第奇家族、科贝格印刷所、威尼斯军械厂、哥白林厂 |
| place 地点 | 11 | 佛罗伦萨、威尼斯、纽伦堡、伊斯坦布尔、伊兹尼克 |
| procedure 工序 | 10 | 失蜡法铸造、活字印刷、伊兹尼克制陶、布勒镶嵌 |
| work 作品 | 10 | 韦罗基奥铜灯台、切利尼盐罐、苏莱曼图格拉、乌尔班大炮 |
| event 事件 | 9 | 君士坦丁堡陷落、宗教改革、两家东印度公司成立 |

---

## 图谱怎么打开

**方式一：本地打开（推荐）**
把仓库下载到本地，双击 `05-outputs/knowledge-graph.html`；或在浏览器地址栏输入：

```
file:///<你的本地路径>/05-outputs/knowledge-graph.html
```

图谱用本地 D3.js 渲染，完全离线，不依赖网络。

**方式二：看静态大图**
`05-outputs/exports/knowledge-graph-snapshot.png`，八列布局，可直接插入报告。

**图谱读法**
- 颜色 = 知识元类型，八列按语义邻近排列
- 实线箭头 = 78 条人工裁决的关系（源 → 靶），反向边由脚本派生、不重复绘制
- 空心虚线圈 = 35 个只靠层级挂载定位、图上无语义边的知识元（术语与地名的结构性特征，非数据缺失）
- 名字加粗 = 有两条以上关系的枢纽节点

---

## 怎么复现

```bash
python3 -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
python -m pip install -e ".[dev]"

python scripts/audit_repo.py --summary              # 仓库体检
python scripts/build_relation_index.py              # 重建关系索引
python scripts/build_knowledge_graph_data.py        # 重建图谱数据
python scripts/write_current_health.py              # 刷新健康快照
python scripts/audit_rule_drift.py                  # 规则漂移检查
```

> 完整流程见 `05-outputs/drafts/喂料SOP.md`：源文件准备 → 登记 → 处理包 → 建卡 → 结构层 → 关系抽取 → 投影校验，共六步。

---

## 系统说明（技术文档）

以下为知识蒸馏系统的架构与执行规范，供复现与维护参考。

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
Layer 3 - Structure Nodes
  domains / dimensions / themes / topics
  目录: 04-knowledge/structure/

Layer 2a - Knowledge Units
  persons / institutions / places / works / publications
  terms / procedures / events
  目录: 04-knowledge/units/

Layer 2b - Assertion & Evidence
  claim-registry.yml / relation-index.yml
  目录: 04-knowledge/quality/
```

`claim` 不是 knowledge unit。structure node 用于组织多个知识元，不得与知识元类型混写。

层级主轴是 `domain -> dimension -> theme -> topic -> KU`。Theme 是必要的 Level 3 问题群，Topic 是具体研究问题，KU 以多对多 membership 提供材料。Cluster 可扫描 KU、Topic、Theme、Dimension 或 Domain，但只作为发现候选，不进入正式层级；Level 2 维度不是独立领域。

### 目录结构

```text
AGENTS.md                 权威总纲
CLAUDE.md                 Claude Code 对 AGENTS.md 的薄适配入口
.agents/                  workflow router、guards 和唯一 Skill 语义根
.codex/                   Codex 项目 Hook 配置
.claude/                  Claude Code Hook 与 Skill 发现适配
01-domain/                taxonomy、dimension、workflow 和命名规则
02-sources/               只读来源
03-processing/            摄入覆盖证明与处理中间产物
04-knowledge/             units、structure、quality 和 hierarchy
05-outputs/               查询、写作和展示输出
06-runtime/               当前派生状态、治理、work package 与评测
scripts/                  受控机械执行器
tests/                    自动化回归测试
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

首次克隆后，先建立受管 Python 环境。项目要求 Python 3.10 或更高版本；完整验收还需要开发依赖。

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

```bash
# 快速审计（结构健康与知识成熟度分开报告）
python scripts/audit_repo.py --summary

# 生成紧凑运行索引
python scripts/build_runtime_index.py

# 默认按 Git 变化集合运行最近邻只读门禁
python scripts/run_sync_closure.py

# 需要刷新生成投影时显式执行；每个工作包最多一次
python scripts/run_sync_closure.py --refresh-generated --full --check-generated

# 单主线同步检查
git fetch origin main
git rev-list --left-right --count origin/main...main

# evidence 批次机械编排，不替代语义判断
python scripts/evidence_batch_runner.py --batch-manifest <manifest.json>
```

正式验证写回必须走：

```text
collect -> evidence JSONL -> scripts/verify_apply_evidence.py --apply
```

禁止脚本自动提升 confidence、consensus 或 verification 状态，禁止用机械信号替代语义裁决。

Git 只保留 `main`。Codex、VS Code 和命令行均不得创建功能分支或额外 worktree；提交前门禁会拒绝单主线漂移。
