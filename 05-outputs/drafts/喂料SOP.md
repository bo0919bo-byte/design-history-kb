# 新章节喂料 SOP（compact-v4 → KU → 结构层 → 关系层 → 图谱）

> 本文是 ch06（《世界设计史》第 6 章，736 行 → 144 KU / 78 条显式关系 / 424 条索引）跑通后的**可复用作业流程**。
> 换新章节时，把源文件交给 Claude，让它按本文执行；所有命令、字段名、坑都以此为准，不要临场发挥。

---

## 0. 这份 SOP 的定位

- **它管"怎么做"，不管"做多少"**。做多少由源文规模决定，见 §4。
- **它是流程与判据的合集**，字段细节以契约为准：
  - KU 字段 → `.agents/skills/01-intake/ingest/references/knowledge-unit-field-contract.md`
  - 关系类型 → 同目录 `relation-types.yml`（机器）/ `relation-types.md`（人读）
  - 处理包 → `03-processing/README.md` + `.agents/skills/01-intake/ingest/SKILL.md`
- **ch06 的唯一欠账是 Step 2 没做**（当时直接逐段阅读写卡，跳过了 compact-v4）。新章节不要再跳，否则规模一大，"读过没读过、漏了什么"就说不清。

---

## 1. 前置：环境与闸门

### 1.1 解释器

**一律用 `.venv/Scripts/python.exe`**，不要用裸 `python`。两个原因：

1. 依赖只在 venv 里；
2. `scripts/agent_guard.py` 的 DENY 规则匹配 `python scripts/apply_*.py` 这类**批量写入脚本**，用 venv 绝对路径调用是仓库既定的合规调用方式。

### 1.2 红线（guard 会直接拒，不要试）

`git push --force` / `git reset` / `git rm` / 新建分支 / `git branch -dDmMcC` / `git update-ref refs/heads` / `git worktree add|remove`。

主线单分支治理：**只在新提交上推进，不改写历史**。

### 1.3 先记基线

动任何东西之前，先跑一遍并存下当前数：

```bash
.venv/Scripts/python.exe scripts/audit_rule_drift.py     # 记下总项数（ch06 基线是 27）
.venv/Scripts/python.exe scripts/audit_repo.py           # 记下"问题数"（ch06 基线是 0 问题 + 1 个已知数据流欠账）
```

新章节的 drift 基线可能不是 27（取决于已有目录），**以你实际跑出来的数为基线**，后续只对比它。

---

## 2. 六步主流程

### Step 0 源文件准备

**做什么**

1. 源文件转 UTF-8 无 BOM、LF 换行，放 `02-sources/<doc-id>/full.md`。
2. `<doc-id>` 命名：`YYYY-author-keyword` 或 `topic-keyword`（如 `world-design-history-ch06`），全库唯一，一旦定了不许改——所有 `evidence_ref.doc_id` 都指着它。
3. **一章一个文件**，不要把多章合并，也不要按节切碎（行号锚点是证据体系的基础）。

**产出**：`02-sources/<doc-id>/full.md`

**验收**

```bash
.venv/Scripts/python.exe -c "
from pathlib import Path
p=Path('02-sources/<doc-id>/full.md')
b=p.read_bytes()
print('BOM:', b[:3]==b'\xef\xbb\xbf', '| CRLF:', b'\r\n' in b, '| 行数:', b.decode('utf-8').count(chr(10))+1)
"
```

期望：`BOM: False | CRLF: False`。

**坑**

- 带 BOM 或 CRLF 会让后续指纹在跨平台 checkout 时漂移；`_source_fingerprint.py` 只做 `CRLF→LF` 规范化，**BOM 不在规范化范围**，会算成不同文件。
- 源文件是只读事实。**登记后不许改**——包括"顺手统一标点""合并空行"这类美化。真要改，等于换了一个源，全部下游重做。

---

### Step 1 登记来源

**做什么**：在 `02-sources/_catalog.md` 的表格里加一行。

```markdown
| doc_id | 标题 | 文件 | 说明 |
|---|---|---|---|
| `world-design-history-ch07` | 《世界设计史》第 7 章「…」 | `world-design-history-ch07/full.md` | MinerU 解析稿，NNN 行；原 PDF：`…`。图片未随文本复制。 |
```

**注意**：`02-sources/<doc-id>/` 下**只放 `full.md`**，不写 `manifest.json`。源指纹清单属于处理包，在 `03-processing/<doc-id>/manifest.json` 里（见 Step 2）。这是 ch06 的实际做法，别在源目录另造一份。

**验收**

```bash
.venv/Scripts/python.exe scripts/audit_repo.py    # 不应新增"断链"或"未登记来源"
```

**坑**：`evidence_ref.doc_id` 必须与这里的目录名逐字符一致，差一个连字符就会被判为未登记来源。

---

### Step 2 处理包（compact-v4）—— ch06 欠账，新章节必做

**做什么**：建 `03-processing/<doc-id>/` 五件套。

```text
03-processing/<doc-id>/
  source-map.jsonl        # 源块：每块一行，逐行无缺口覆盖全文
  semantic-units.jsonl    # 语义单元：从源块提炼的可判定陈述
  candidate-ledger.jsonl  # 候选台账：每个单元对应的候选/去重结论
  manifest.json           # 处理范围、指纹、状态、验收
  summary.md              # 人读摘要：覆盖证明与遗漏说明
```

四条硬要求（`validate_processing_package.py` 会查）：

1. `manifest.processing_profile` 必须是字符串 `compact-v4`；
2. `manifest.source_assets` 记每个资产的 `path` + `sha256`（用 `scripts/_source_fingerprint.py` 的 `source_sha256()` 算，模式 `text_crlf_to_lf_v1`）；
3. `manifest.processing_scope.assets` 的每一行必须被 `source-map` 与并行跨度**并集无缺口覆盖**——块数不能代替全文覆盖；
4. 每个 source block 要么关联 semantic unit 且候选已审，要么写具体 `no_candidate_reason`；`candidate-ledger` 里每个候选的 `state` / `decision` 必须填，`dedup` 结论取 `novel` / `existing_target` / `potential_duplicate` / `potential_conflict` / `undetermined` 之一。

**验收**

```bash
.venv/Scripts/python.exe scripts/validate_processing_package.py 03-processing/<doc-id>
```

期望：`unread = 0`、覆盖 100%、无 issue。

**坑**

- `status: completed` 只代表**覆盖证明闭合**，不代表候选已入库。别把它当"这章做完了"。
- 只有 `potential_conflict` 才需要走 `reconcile`；为了"流程完整"给每个候选都跑冲突裁决，是纯浪费。
- 不要额外生成 reading ledger / continuity map / chunk / coverage matrix 等重复文件，跨页连续性直接记在 source block 与 semantic unit 里。

---

### Step 3 建 KU

**做什么**：按 8 类建卡，`04-knowledge/units/<类型>/<slug>.md`。slug 用小写英文 + 连字符。

必需字段（与 `audit_repo.py` 的 `REQUIRED_FIELDS` 一致，缺一个就是结构错误）：

```yaml
title: 中文名（English Name）
name_en: English Name
type: person | institution | place | work | publication | term | procedure | event
sources:
  - doc_id: <doc-id>
    source_file: 02-sources/<doc-id>/full.md
    location: 第N章 L<行号>
    evidence_ref: {doc_id: ..., source_file: ..., location: ...}
    quote: 原文片段
created: YYYY-MM-DD
updated: YYYY-MM-DD
confidence: low | medium | high
consensus: confirmed | disputed | tentative
source_count: 1
last_verified: YYYY-MM-DD
review_due: YYYY-MM-DD
version: 1
```

按需补：`verification_level`（`consensus != tentative` 时**必须**有，取值 L0–L7）、`sub_type`、`tags`、`aliases`、`visual_features`、`topic_memberships`。

**此时先不填 `primary_theme` / `topic_memberships`**——结构层还没建，留到 Step 4 一次性挂，避免返工。

**验收**

```bash
# 证据覆盖率：每张卡都要有 evidence_ref
.venv/Scripts/python.exe -c "
from pathlib import Path; import yaml
miss=[p.stem for p in Path('04-knowledge/units').rglob('*.md')
      if (t:=p.read_text(encoding='utf-8')).startswith('---')
      and not any(isinstance(s,dict) and s.get('evidence_ref')
                  for s in (yaml.safe_load(t.split('---',2)[1]) or {}).get('sources') or [])]
print('缺 evidence_ref:', len(miss), miss[:5])
"
.venv/Scripts/python.exe scripts/audit_repo.py     # 验证矛盾应为 0
```

**坑（都是真踩过的）**

- **`verification_level` 不许自造值**。词表是 `L0`–`L7`，`L0` = 本地一手源直接核对，`L1`–`L7` = 各类外部渠道。填 `source_checked` 之类不会报错，只会让统计静默算错。
- **证据逐字符取自源行**，跨行用 `⏎` 标出；被图版块切断时，必须显式写明中间插了什么（例：`「…发行了一 ⏎［图版块 L671–L680：图6.18、版权信息］⏎ 份阿拉伯字模的使用说明…」`）。
- **图注只能当线索，不能当断言依据**。ch06 里 caxton 的作者、muteferrika 的书名都因"唯一出处是图注行"被拒。
- **`quote` 与正文描述分家**：`visual_features` 里凡文字源没写、只能从图版读出的，句末标「（据图X 图版；L 行文字未述）」；连图版都没有的通识，标「（据通识）」。三档混在一起，`L0` 就名不副实。

---

### Step 4 结构层

**做什么**：先盘后建，不要边建边想。

**4.1 源文结构盘点**（十分钟，必做）

```bash
grep -n "^## " 02-sources/<doc-id>/full.md        # 主节标题行号
grep -n "图[0-9]\+\.[0-9]\+" 02-sources/<doc-id>/full.md | head -40   # 图注清单
```

把「节标题 → 行号区间 → 该节主要对象（人/物/机构/工序）」列成一张表。这张表同时决定：
- Theme 怎么切（一节一个 Theme 是最省事的起点）；
- 哪些对象**会被反复引用却无卡**（预判缺卡，见 §4.3）。

**4.2 建四层节点**

```text
04-knowledge/structure/
  domain/       1 个      （slug）
  dimensions/   2–4 个    （单字母 A / B / C）
  themes/       每维度 2–7 个（编码「字母.序号」：A.1 / A.6 / B.1）
  topics/       每主题 1–4 个（可建可省，但省了就没法细分挂载）
```

**编码是硬约束**：`apply_topic_memberships.py` 会校验 `re.fullmatch(r"[A-Z]\.\d+", primary_theme)`，并要求 `expected_dimension == primary_theme.split(".", 1)[0]`。写成 `D1.1-T1` 这种三段码，整批 apply 会失败。

**4.3 缺卡预判（这一步值一轮返工）**

盘点表里凡是被引用 ≥2 次、但没有 KU 卡的对象，先列清单，判断：

- 补卡后能兑现**已有关系**吗？（能 → 值得补）
- 只是"想让它出现在图上"吗？（→ 不值得，先放着）

ch06 的真实教训：当时以为补 6 个缺 place 卡就能转正 6 条 `located_at`，实测只有 4 条有原文直述——**先查原文再补卡**，比补完发现抽不出来省一整轮。

**4.4 挂载**

写 plan（格式 `topic-membership-plan-v1`），先 dry-run：

```bash
.venv/Scripts/python.exe scripts/apply_topic_memberships.py <plan.yml>            # 默认 dry-run
.venv/Scripts/python.exe scripts/apply_topic_memberships.py <plan.yml> --apply    # 通过预检后原子写回
# 可选：--diff-output <path> 出 unified diff；--result <path> 出机器可读结果
```

**坑**

- 该脚本 **L405 无条件 `version + 1`**，即使只改挂载字段也会 bump。这是预期行为，不要"修"它。
- `role_in_theme` 有 13 个受控值（`term_anchor` / `representative_work` / `key_person` / `key_institution` / `geographical_context` / `source_publication` / `procedure` / `evidence_event` / `historical_context` / `counterexample` / `boundary_case` / `supporting_source` / `contested_claim`），缺省由 `DEFAULT_ROLE_BY_TYPE` 派生；`role_overrides` 只改 `role_in_theme`，不改 membership 的 role。
- 会生成 `member_of` 两类（指向 Theme 与 Topic 各一条，每张卡 2 条）。**`member_of` 由脚本自动生成，不要手写进 `relations`**。
- 简介区/导论段落的卡如果确实无处可挂，**允许悬空**，但要在封版说明里逐张列名与原因。ch06 悬空 10 张（9 张简介区 + 1 张反例材料 psalter），全部有据可查。

**验收**

```bash
.venv/Scripts/python.exe scripts/build_runtime_index.py
.venv/Scripts/python.exe scripts/write_current_health.py
.venv/Scripts/python.exe scripts/build_output_gallery.py     # 刷导航快照
.venv/Scripts/python.exe scripts/audit_rule_drift.py
```

---

### Step 5 关系抽取

**分六批，顺序别乱**（前一批的产物是后一批的端点）：

| 批 | 类型 | 方向 |
|---|---|---|
| R1 | `created_by` / `authored_by` | 作品/出版物 → 人 |
| R2 | `published_by` / `commissioned_by` / `operated_by` | 出版物 → 机构/人；作品 → 委托者 |
| R3 | `located_at` / `occurred_at` | 机构/作品 → 地点；事件 → 地点 |
| R4 | `contributed_by` / `derived_from` / `influenced_by` | 作品 → 贡献者；作品 → 前身 |
| E | `uses_procedure` / `exemplified_by` | 作品/机构 → 工序；术语 → 实例 |
| 收口 | `associated_person` / `associated_institution` / `associated_work` / `associated_event` / `challenges_claim` | 泛关联，兜底 |

**每批的作业方式**

1. 先出**候选文档**（`05-outputs/drafts/R<n>-关系候选.md`），表格列：`# / source / relation_type / target / L 行号 / 原文片段 / 判定依据`，末尾给 weak_associations 观察区 + 统计行（收几条、拒几条、为什么）。
2. **只出候选，不写回**。人工（或让 Claude 报给你）逐条核原文，裁定后再写。
3. 写回时字段固定：

```yaml
relations:
  - target: persons/johann-gutenberg.md      # 相对 04-knowledge/units 根，不加 ../
    relation_type: published_by
    evidence: 原文片段（逐字符取自源行，跨行用 ⏎）
    evidence_ref:
      doc_id: <doc-id>
      source_file: 02-sources/<doc-id>/full.md
      location: 第N章 L184
    confidence: low | medium | high
    relation_source: explicit
    review_status: evidence_backed_relation
```

**四条铁律**

1. **只写单向，绝不写反向**。依据 `relation-types.md` L30：自动补全只生成派生 backlink，不构成第二次语义裁决。两边都写会导致同一事实计两次 `explicit`、反向被跳过、图谱变成"有双向有单向"的混合结构，之后每轮按 `explicit × 2` 校数都对不上。
2. **`relation_source` 只有 4 个值**：`explicit` / `inferred_by_model` / `inferred_by_rule` / `migrated_from_related`。人工复核记录进 `review_status`（`evidence_backed_relation` / `needs_evidence` / `weak_inference` / `conflict`），**不许自造 `manual_review`**。
3. **追加，不替换**。写回前先看这张卡现有几条 `relations`。ch06 出过"整块替换把上一批成果静默吃掉"的险情，跑索引不报错，只是数少了一条。
4. **一对多要单列待裁定**，不要自己拆条。例如一本书有"作者 / 印刷者 / 出资者"三个主体，先列出来让人拍板拆几条。

**验收**

```bash
.venv/Scripts/python.exe scripts/build_relation_index.py --dry-run --verbose
```

期望值手算：`total = member_of 数 + 显式数 + 反向数`；`links = 显式数 × 2`（**仅在无对称重复写入时成立**）。对不上就停下查，别直接落盘。

**已知坑**

- `build_relation_index.py` **没有 `--help`**，不加 `--dry-run` 就是正式落盘写 `04-knowledge/quality/relation-index.yml`。
- **近义类型不许顶替精确类型**：`operated_by` ≠ 创办（原文"成立了出版社"）；`introduced_by` ≠ 创造（原文"这种风格由他创造"）；`created_by` 记发明权（原文"技艺最早出自意大利工匠"时，布勒只是发展成熟并得名，只能用 `associated_person`）。词表缺的类型，记进 governance backlog，不要硬套。
- 新增关系类型要**同时**改 `relation-types.yml` 的 `types` 与 `inverse` 两处。类型总数是 `RELATION_TYPE_TOTAL = len(RELATION_TYPES)` 动态算的，不用改常量；但 `inverse` 漏了就不会生成反向，图谱会出现单向边，`explicit × 2` 立刻失效。
- 对称关系别两边都写：`associated_person` 配了自反映射，两边都写会让脚本跳过反向生成，`total` 比手算少 2。

---

### Step 6 投影与校验

**固定顺序，不要跳步、不要换序**：

```bash
cd /f/知识元分析/My-Agent

.venv/Scripts/python.exe scripts/build_relation_index.py          # 1 落盘 relation-index.yml
.venv/Scripts/python.exe scripts/build_knowledge_graph_data.py    # 2 建图（含 structure_layer）
.venv/Scripts/python.exe scripts/audit_relation_consistency.py    # 3 关系一致性
.venv/Scripts/python.exe scripts/write_current_health.py          # 4 刷新 health（会同步 governance-backlog）
.venv/Scripts/python.exe scripts/build_output_gallery.py          # 5 刷导航快照 index.md
.venv/Scripts/python.exe scripts/audit_rule_drift.py              # 6 回基线
```

**为什么是这个顺序**：`build_output_gallery.py` 吃的是 `current-health.json`，health 没刷新就渲染，导航里的数字会是旧的；而 health 依赖 relation-index 与图谱数据先落定。**先刷导航再写关系，等于刷两次**。

**两个"28"是预期，不是故障**

| 报什么 | 什么时候 | 怎么修 |
|---|---|---|
| `output_navigation_snapshot_stale` | 新增/删除 KU 后 | 跑 `build_output_gallery.py` |
| `runtime_index_snapshot_stale` | 新增目录后 | 跑 `build_runtime_index.py` + `write_current_health.py` |

**报 28 不等于出错，报别的项才要停下来。** 这两个项每轮必然出现一次，别每次都被它打断。

**必须四个数对得上才提交**

1. `relation-index.yml`：`268 + 显式 + 反向 = total`，且无平行边；
2. `current-health.json`：`total_units` / `relation_index_total` / `explicit_relation_count` 三项；
3. 图谱：`nodes` / `links` / `degree-0` 三个数，且 `links` 里的平行边数为 0；
4. `audit_rule_drift.py`：回到基线。

```bash
.venv/Scripts/python.exe - <<'EOF'
import json, collections
g=json.load(open('05-outputs/knowledge-graph-data.json',encoding='utf-8'))
deg=collections.Counter()
for e in g['links']: deg[e['source']]+=1; deg[e['target']]+=1
dup=sum(1 for k,v in collections.Counter((e['source'],e['target']) for e in g['links']).items() if v>1)
print('nodes',len(g['nodes']),'links',len(g['links']),'degree0',sum(1 for n in g['nodes'] if deg[n['id']]==0),'dup',dup)
h=json.load(open('06-runtime/state/current-health.json',encoding='utf-8'))['relation_health']
print('health',h['relation_index_total'],h['explicit_relation_count'],h['inferred_relation_count'],h['relation_type_coverage'])
EOF
```

---

## 3. 七条铁律（都是踩出来的）

1. **数字一律现取，不手抄**。`links` 连错两轮、`explicit 412/408` 的混算，根源都是拿历史数推增量。**跑脚本、读输出、写结论**，顺序不能倒。
2. **只写单向**。见 Step 5 铁律 1。
3. **不自造枚举值**。`verification_level` L0–L7、`relation_source` 4 个、`role_in_theme` 13 个、`review_status` 4 个。填错不报错，只让统计静默失真——**必须人工按契约查**。
4. **证据逐字符取自源行**，跨行 `⏎`，图版隔断显式注明。
5. **三档分级**：文字证据 / 图版观察 / 通识。后两档不标，`L0` 就名不副实。
6. **图注-only 只能当线索**，不能当断言依据。
7. **先盘后建**。结构层、缺卡、关系候选，都先出盘点表再动手。省一轮返工比省十分钟盘点重要得多。

---

## 4. 规模与节奏

ch06 实测比例：**736 行 → 144 张卡 / 78 条显式关系 / 424 条索引**，约 **每 5 行一张卡、每 2 张卡 1 条关系**。

| 源文规模 | 预计 KU | 预计显式关系 | 轮次（每轮 20–30 卡） |
|---|---|---|---|
| 300–500 行 | 60–90 | 30–45 | 3–4 轮 |
| 500–800 行 | 100–150 | 50–80 | 5–7 轮 |
| 800 行以上 | 150+ | 80+ | 建议**拆节分批**，按 `##` 主节切 |

节奏建议：

- **建卡**每轮 20–30 张，超过 30 张单轮核对容易漏；
- **关系**每轮 8–20 条，超过 20 条容易混口径；
- **结构层**一轮建完，但要先做 Step 4.1 的盘点；
- **收尾**单独留一轮：封版报告 + 口径说明 + 遗留清单。

---

## 5. 命令速查

```bash
PY=".venv/Scripts/python.exe"

# 处理包
$PY scripts/validate_processing_package.py 03-processing/<doc-id>

# 结构层
$PY scripts/apply_topic_memberships.py <plan.yml>            # dry-run
$PY scripts/apply_topic_memberships.py <plan.yml> --apply

# 关系
$PY scripts/build_relation_index.py --dry-run --verbose      # 预览（无 --help）
$PY scripts/build_relation_index.py                          # 落盘

# 投影
$PY scripts/build_knowledge_graph_data.py
$PY scripts/audit_relation_consistency.py
$PY scripts/write_current_health.py
$PY scripts/build_output_gallery.py
$PY scripts/build_runtime_index.py                           # 新增目录时才需要

# 校验
$PY scripts/audit_rule_drift.py
$PY scripts/audit_repo.py
$PY scripts/pre_commit_check.py
```

---

## 6. 每章收尾清单

新章节走完六步后，逐条打勾：

- [ ] `validate_processing_package.py` 通过，`unread = 0`
- [ ] 全部 KU 有 `evidence_ref`（覆盖率 100%）
- [ ] `verification_level` 全部在 L0–L7 内，无自造值
- [ ] 结构层编码全部匹配 `[A-Z]\.\d+`，`expected_dimension` 一致
- [ ] 挂载数 = 卡数 − 悬空数，悬空逐张列名与原因
- [ ] 关系只有单向，无反向手写、无对称重复
- [ ] `total = member_of + 显式 + 反向`，无平行边
- [ ] `audit_rule_drift.py` 回基线
- [ ] 封版报告写好：数字现取、口径三档（文字/图版/通识）、材料边界清单

**"材料边界"要如实写，不要当缺陷藏起来**。ch06 的边界是三块：缺 place 卡的 6 个城市（罗马/巴黎/伦敦/阿姆斯特丹/牛津/维滕堡，原文无直述）、图注-only 的 3 处断言、术语无实例的 17 张。这些是**源文本身没给**，不是抽取失误；写清楚了，评审才不会把"图谱稀疏"误读成"系统缺陷"。
