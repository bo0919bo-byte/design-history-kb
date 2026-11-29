# 方案 B 第一阶段：结构层与关系抽取口径（草案）

> 状态：只读核查完成 + 结构/关系口径草案。**未落库、未提交、未改任何卡片。**
> 依据：`02-sources/world-design-history-ch06/full.md`（第6章 欧洲文艺复兴与奥斯曼帝国 1200—1750，736 行）。

## 0. 边界（明确不做）

- 不改 140 卡 frontmatter（`relations`/`related`/`primary_theme`/`topic_memberships` 均不动）。
- 不写 `04-knowledge/quality/relation-index.yml`，不运行 `build_relation_index.py`。
- 不重建任何知识图谱/索引数据。
- 不新增 `line_type`，不动 evidence 与 `verification-log`。
- 结构层本次只给「口径与最小集」，不 materialize 任何 `structure/*.md`。

## 1. 只读核查实测

### 1.1 140 卡五字段空/缺

| 字段 | 缺失(无该键) | 空值(`[]`/空白) | 有值 |
|---|---:|---:|---:|
| `relations`(frontmatter) | 0 | **140** | 0 |
| `related`(frontmatter) | **140** | 0 | 0 |
| `primary_domain`(正文层级段) | 0 | **140** | 0 |
| `primary_theme`(正文层级段) | 0 | **140** | 0 |
| `topic_memberships`(正文层级段) | 0 | **140** | 0 |

> 说明：卡片「关系」信息实际存在于正文 `## 相关知识元` 的 Markdown 链接，而非 frontmatter `related`。

### 1.2 结构层实体

| 目录 | 实体 .md（README 除外） | 现状 |
|---|---:|---|
| `structure/domains/` | 0 | 仅 README + .gitkeep |
| `structure/dimensions/` | 0 | 仅 README + .gitkeep |
| `structure/themes/` | 0 | 仅 README + .gitkeep |
| `structure/topics/` | 0 | 仅 README + .gitkeep |
| `structure/taxonomy/` | 0 | 仅 .gitkeep（空） |
| `structure/hierarchy/` | 0 | 仅 .gitkeep（空） |

### 1.3 `plan_relation_candidates.py`（默认只读，未加 `--write`）

```
plan_relation_candidates.py v2.3
  已排除正式 relation pairs: 0
  已排除 weak_associations pairs: 0
  候选关系总数: 0
  [DRY RUN]
```

7 信号命中：**S1=0, S2=0, S3=0, S4=0, S5=0, S6=0, S7=0**（总数 0，脚本不打印逐信号行）。

### 1.4 `relation-index.yml` 现状（未运行 build，直接读）

`04-knowledge/quality/relation-index.yml`：6 行，`# total: 0`、`# sources: {}`、正文 `[]`。

### 1.5 七信号逐信号归因

| 信号 | 命中 | 归因类型 | 依据 |
|---|---:|---|---|
| S1 explicit `relations` | 0 | **输入为空** | 140 卡 `relations: []` |
| S2 legacy `related` | 0 | **输入为空/缺键** | 140 卡无 `related` 键；关系写在正文 md 链接 |
| S3 正文 md 链接 | 0 | **解析器/格式不匹配** | 实测正文 `[...](../xxx/yyy.md)` 链接 **314 条**，但路径均为 **2 段**（`persons/x.md`）；脚本 `path.split("/",2)` 要求 **≥3 段**才取 `parts[-2:]`，314/314 全被跳过 |
| S4 hierarchy(`primary_theme`/`topic_memberships`) | 0 | **输入为空** | 140 卡两字段空白 |
| S5 claim-registry | 0 | **输入为空** | `quality/claim-registry.yml` = `# total: 0` + `[]`，无 `supported_by` |
| S6 同源 `doc_id` 共现 | 0 | **解析器/格式不匹配** | 脚本以 `- citation:` 开启 source 条目、以无前导 `-` 的 `doc_id:` 读取；我们的 `sources[]` 首键是 `- doc_id:`（且无 `citation`）→ 条目未开启，`doc_id_map` 为空。另：即便修好，**「同章同源」也不得作关系证据**（见 §5） |
| S7 `name_en` 重叠 | 0 | **输入无重叠（非解析问题）** | 140 卡 `name_en` 全非空且 **0 个重复**，本就无候选 |

> 结论：S1/S2/S4/S5 属输入为空；**S3 与 S6 是真正的解析器/格式不匹配**（S3 可救回 314 条正文链接关系，S6 因口径不采）。

## 2. 结构层最小可用集

依据只能是本章 `##` 章节结构（`full.md` 行号），不新增分类：

| 代码 | 层级 | 标题 | 章节依据 |
|---|---|---|---|
| `world-design-history`（slug） | Domain | 世界设计史（本章：欧洲文艺复兴与奥斯曼帝国 1200—1750） | 章标题 L3 |
| `A` | Dimension | 地域与文明圈 | `## 意大利`L39 / `## 葡萄牙和西班牙`L89 / `## 荷兰`L108 / `## 法国`L114 / `## 英国`L138 / `## 奥斯曼帝国`L584 |
| `B` | Dimension | 工艺、媒介与知识传播 | `## 印刷业与文艺复兴理念的传播`L164 |
| `A.1` | Theme | 意大利文艺复兴设计 | L39–L88 |
| `A.2` | Theme | 葡萄牙和西班牙 | L89–L107 |
| `A.3` | Theme | 荷兰 | L108–L113 |
| `A.4` | Theme | 法国 | L114–L137 |
| `A.5` | Theme | 英国 | L138–L163 |
| `A.6` | Theme | 奥斯曼帝国 | L584–L684 |
| `B.1` | Theme | 印刷业与文艺复兴理念的传播 | L164–L583 |

**最少计数：1 Domain / 2 Dimensions / 7 Themes。** 章内子节降为 Topic（不另立 Theme）：

- `A.6` 奥斯曼帝国 → Topics：伊兹尼克瓷砖与陶瓷(L604)、金属工艺(L614)、武器和船舶(L620)、书法/图书装饰与印刷(L642)。
- `B.1` 印刷业 → Topics：德国(L166)、意大利(L310)、法国(L420)、英国(L533)、低地国家(L552)、希伯来排版与印刷(L562)、后续进展(L570)。

> 依据：上述 7 Theme 一一对应章内 `##` 主节；子节是同一主节内的 `##`，按「先 Topic 后 Theme」原则降为 Topic（见 `01-domain/dimension-registry.md` 设计原则 3）。若日后需要更细粒度，再经 `evolve-hierarchy` 提升子节为 Theme，本阶段不做。

## 3. 结构归属规则

1. **先 primary_theme，再 topic_memberships**：一张卡先按 `sources[].location` 定位其**唯一主节区间**，写 `primary_theme`；子节内的卡再挂一个 `topic_memberships`（role 必填）。
2. **判定只看区间，不看语义**：`primary_theme` 由卡的 `location`/`evidence_ref` 行号落在哪个 Theme 区间决定，**与卡标题、与 Theme 名称的语义相似度无关**。
3. **多节卡**：若一张卡的出处锚行跨多个主节（如同时落在 `A.1` 与 `B.1`），取覆盖锚行多数的单节；无法判定多数 → 进「待组织空间」。
4. **缺 Theme 一律进「待组织空间」**：任何无法由章内区间定位的卡（简介 L5–L38、参考文献 L685+、或跨节无多数），**不得按相似度/标签/同源补挂**，统一记入 `待组织空间` 清单，留待人工或后续 `evolve-hierarchy`。
5. **Topic role 取值**：必须取自 `hierarchy-field.md` §四的 13 个受控值（`term_anchor`、`representative_work`、`key_person`、`key_institution`、`geographical_context`、`source_publication`、`procedure`、`evidence_event`、`historical_context`、`counterexample`、`boundary_case`、`supporting_source`、`contested_claim`）。同一卡可支持多个 Topic，但 `primary_theme` 唯一。

## 4. 关系抽取口径（本章适用子集，12 类 / 来自 67）

判定条件统一为：**关系两端 KU 均存在，且原文有同句或相邻句直述**；方向按 `relation-types.yml` 的 `inverse` 表成对使用。

| # | 关系类（含反向） | 判定条件 | 本章实例（带 L） |
|---:|---|---|---|
| 1 | `created_by` / `creator_of` | 原文直述某人/机构「制作/铸造/绘制/创作」某作品 | `cellini-salt-cellar-1540-1543` ← `benvenuto-cellini`；L118「塞里尼…完成了这件黄金珐琅质地的作品」 |
| 2 | `authored_by` / `author_of` | 原文直述某著作的作者 | `bacon-great-instauration` ← `francis-bacon`；L23「培根1620年著有短篇文章《伟大的复兴》」 |
| 3 | `published_by` / `publisher_of` | 原文直述某出版物的出版商（机构） | `nuremberg-chronicle-1493` ← `koberger-printing-house`；L202「其出版商是位于纽伦堡的安东·克伯格…公司」 |
| 4 | `commissioned_by` / `commissioner_of` | 原文直述委托方与受委托作品 | `verrocchio-bronze-lamp-1468` ← `medici-family`；L53「梅蒂奇家族…1468年为领主宫…制造铜质灯台」 |
| 5 | `located_at` / `location_of` | 原文直述机构/作品的所在地 | `plantin-press` ← `antwerp`；L554「在安特卫普…普拉丁…开设了一家印刷社」 |
| 6 | `occurred_at` / `scene_of` | 原文直述事件发生地 | `fall-of-constantinople-1453` ← `constantinople`；L588「奥斯曼军队于1453年占领君士坦丁堡」 |
| 7 | `uses_procedure` / `procedure_used_by` | 原文直述某作品/出版物采用某工艺 | `gutenberg-bible-1455` ← `movable-type-printing`；L190「每页设计了两个42行的分栏…活字」 |
| 8 | `introduced_by` / `introducer_of` | 原文直述某人首创/引入某字体或技术 | `italic-type` ← `francesco-griffo`；L369「格里夫是斜体字字体设计与制作的第一人」 |
| 9 | `influenced` / `influenced_by` | 原文直述甲受乙影响/由乙改进而来 | `movable-type-printing` ← `woodcut-printing`；L168「古腾堡也是受到了欧洲早期雕版印刷的影响」 |
| 10 | `derived_from` / `source_of` | 原文直述甲脱胎于/源自乙 | `intaglio-engraving` ← `niello-inlay`；L196「雕版术脱胎于金匠技艺和一种镶嵌乌银的技术」 |
| 11 | `illustrated_by` / `illustrator_of` | 原文直述某出版物由某人绘制插图 | `holbein-dance-of-death-1538` ← `hans-holbein-the-younger`；L308「其《死亡之舞》（Dance of Death）系列」 |
| 12 | `operated_by` / `operates` | 原文直述某机构由某人创办/主持运营 | `aldine-press` ← `aldus-manutius`；L362「他在1494年成立了阿尔丁（Aldine）出版社」 |

> 备选（视原文补充再纳入）：`member_of`/`contains`（人↔机构）、`part_of`（作品↔出版物/系列）、`translation_of`（译本）。本阶段先跑上表 12 类。

## 5. 证据要求

1. **每条关系必须有同句或相邻句原文直述**，并附 `source_file` + `L` 行号 + 原文片段。
2. **「同章同源」「同 Theme 共属」「共享标签」一律不作关系证据**（正是 S6/S8 被排除的原因）。
3. 关系方向以原文主谓为准；反向关系由 `inverse` 表生成，不重复采证。
4. 一条原文可支撑多条关系，但每条关系须各自定位到具体句段，禁止「整段泛引」。
5. 无原文直述的「合理推测关系」不录入；如需保留，写入 `weak_associations` 观察区，不进入正式关系。

## 6. 分批策略（按关系类型分批）

| 批 | 关系类 | 预期条数区间 | 依赖顺序 |
|---|---|---:|---|
| R1 | `created_by`、`authored_by`、`illustrated_by` | 20–30 | 先跑：人物/作品/出版物卡齐备，取证最直接 |
| R2 | `published_by`、`commissioned_by`、`operated_by` | 12–20 | 次之：需机构卡与委托/出版句 |
| R3 | `located_at`、`occurred_at` | 18–28 | 次之：需地点卡（11 张）与事件/机构句 |
| R4 | `uses_procedure`、`introduced_by`、`derived_from`、`influenced` | 20–30 | 最后：需工艺/术语卡与「脱胎/影响/采用」句 |

> 先 R1/R2（行动者关系）锁定骨架，再 R3（空间）补场景，最后 R4（工艺/技术谱系）。每批先 dry-run 出候选、人工核原文后再落库；条数为按 140 卡规模的预估区间，实际以原文直述为准。

## 7. 待组织空间（实测）

**落点分布（140 卡）**

| Theme | 卡数 |
|---|---:|
| A.1 意大利 | 18 |
| A.2 葡萄牙和西班牙 | 4 |
| A.3 荷兰 | 3 |
| A.4 法国 | 10 |
| A.5 英国 | 3 |
| B.1 印刷业 | 62 |
| A.6 奥斯曼 | 31 |
| 待组织空间 | 9 |
| **合计** | **140** |

**待组织空间 9 张**（锚行均在简介区 L5–L38，无对应 Theme）：`humanism`(L7)、`francis-bacon`(L21)、`bacon-great-instauration`(L23)、`galileo-galilei`(L25)、`ramelli-diverse-machines-1588`(L27)、`zonca-theater-of-machines-1607`(L27)、`william-petty`(L31)、`division-of-labour`(L31)、`medici-family`(L35)。

- 这 9 张**不为它们新建「导论」Theme**，接受其为孤立节点（暂无 `primary_theme`）。
- `medici-family` 归入待组织空间的理由是：其锚行 **L35 落在未建 Theme 的简介区（L5–L38）**，并非「跨节无多数」；它在 L53/L316 的引用属后续章节，主锚行 L35 在简介区。

## 8. 落库前置条件

- `01-domain/dimension-registry.md` 现有维度表为 `needs_configuration`（空骨架）。
- `04-knowledge/structure/themes/README.md` 声称存在「A.1–E.3 的 33 个稳定代码」，但**本仓库从未配置过 A–E 编码**，该文案为陈旧遗留；落库时须一并更正。
- 落库时同步登记：`world-design-history`（slug）写入 `domain-registry.md`、`A`/`B` 写入 `dimension-registry.md`（从 `needs_configuration` 升为正式条目）。

---

## 9. 挂载执行口径（apply_topic_memberships）

- 挂载必须走 `scripts/apply_topic_memberships.py` 的 plan/apply 流程，**不手写 KU frontmatter**。
- `role_in_theme` 由执行器按 `DEFAULT_ROLE_BY_TYPE` 自动派生，不由人工填写。
- Topic 文件须先有 KU 的显式链接（计划中的 `topic_memberships` 条目）才可挂载；执行器不生成/推荐 membership，须先形成逐对象语义决定。
- `primary_theme` 必须匹配 `[A-Z]\.\d+`；`expected_dimension = primary_theme.split(".",1)[0]` 须与 `primary_dimension` 一致。

---

### 附：下一步（需你确认后才执行）

1. 按 §2 在 `structure/` materialize 1 Domain + 2 Dimensions + 7 Themes（经 evolve-hierarchy）。
2. 修复 S3 解析（2 段路径）与 S6 口径（不采同源），再重跑 `plan_relation_candidates.py` 验证 314 条正文链接可被召回。
3. 按 §4–§6 分批抽取关系，先 dry-run 候选、人工核原文，再落 `relation-index.yml`。
