# 方案 A–B 封版报告（2026-11-29）

> 所有数字均于本报告生成时从 `06-runtime/state/current-health.json`、`04-knowledge/quality/relation-index.yml`、`05-outputs/knowledge-graph-data.json`（含 `structure_layer`）现取。

## 一、范围与材料

- **源文本**：`02-sources/world-design-history-ch06/full.md`（《世界设计史》第6章「欧洲文艺复兴与奥斯曼帝国（1200—1750）」，MinerU 解析稿，736 行，单一来源）。
- **本章 7 个内容节（行号锚点）**：
  - L39 `## 意大利`
  - L89 `## 葡萄牙和西班牙`
  - L108 `## 荷兰`
  - L114 `## 法国`
  - L138 `## 英国`
  - L164 `## 印刷业与文艺复兴理念的传播`
  - L584 `## 奥斯曼帝国`
- **材料边界前置说明**：本章为**单一来源**，未做外部书目检索；简介区（L5–L38）与参考文献（L685+）不作正文证据；页面 OCR 碎片、图版块、图注行、版权信息行**不作为正文内容确证**（图注仅可作图像线索，或按第六节「图版观察」显式标注）。

## 二、方案 A 可引用库

- **KU 总数 144**，按类型：

| 类型 | 数量 |
|---|---:|
| person | 48 |
| term | 23 |
| publication | 18 |
| institution | 15 |
| place | 11 |
| procedure | 10 |
| work | 10 |
| event | 9 |

- **verification_level 分布**：`L0` = **144**（全部，本地一手源文本级别）。
- **证据覆盖**：带 `sources[].evidence_ref` 的卡 = **144 / 144**。

## 三、方案 B 结构层

- **结构节点 27**：domain **1** + dimension **2** + theme **7** + topic **17**。
- **挂载 134 / 144**（primary_theme 非空）；**悬空 10**：

| 悬空卡 | 原因 |
|---|---|
| humanism, francis-bacon, bacon-great-instauration, galileo-galilei, ramelli-diverse-machines-1588, zonca-theater-of-machines-1607, william-petty, division-of-labour, medici-family | 锚行在简介区 L5–L38，无对应 Theme（不新建「导论」Theme，接受为孤立节点） |
| psalter-hymnal-1480 | 手抄本反例，非印刷生产物（L316），已在 print-italy 排除 |

## 四、关系层

- **relation_index 424 = 268 `member_of` + 78 显式 + 78 反向**（`inferred_by_rule` 346 = 268 member_of + 78 反向）。
- **类型覆盖 30 / 68**。
- **图谱**：nodes **144** / links **156** / `structure_layer.nodes` **27** / `structure_layer.links` **268**。
- **graph degree-0 = 35**（仅 member_of、无语义关系）：

| 类型 | 数量 | 成员 | 原因 |
|---|---:|---|---|
| term | 17 | arabic-type, boulle-style, caravel, carrack, cassone, disegno, division-of-labour, diwani-script, fell-types, fluitschip, hebrew-typography, humanism, italic-type, murassa, nonesuch-chest, ottoman-printing, vargueno | 抽象术语无实例（disegno/humanism/division-of-labour）；或无可对应作品/出版物卡 |
| person | 5 | daniel-bomberg, giorgio-vasari, nicolas-jenson, william-caxton, william-petty | bomberg 无对象卡；vasari/petty 抽象；jenson 与古腾堡为「推测合作」不收；caxton：与曼森的合作已记于出版物卡 caxton-game-and-play-of-the-chesse-1474（contributed_by, low），人物卡自身无独立可收关系 |
| place | 5 | basel, iznik, mainz, murano, subiaco | 无 KU 以 `located_at` 指向（关联仅通识级或仅见图注） |
| event | 4 | colleoni-war, columbus-caribbean-voyage-1492, ottoman-venetian-war-1463-1479, spanish-expulsion-of-jews-1492 | `occurred_at` 缺 place 卡（落点国/地区级）；参与者无卡 |
| institution | 1 | aldine-press | 地理位置仅「威尼斯印刷大亨」人物籍贯，无机构所在地直述 |
| procedure | 1 | glassblowing | 无作品/机构直述「采用该工艺」 |
| publication | 1 | muteferrika-discovery-of-america-1732 | 署名唯一出处为图注，R2 已按同标准拒 |
| work | 1 | yatagan-sword-16th-century | creator 佚名，无可用关系 |

> **口径**：与 §八 `audit_relation_consistency` 报的 isolated 3 不矛盾：审计把 268 条 `member_of` 计入连通性，故仅 3 张真正无边；图谱只算语义边，故 35 张（其中 22 张为 17 术语 + 5 地点，靠 `member_of` 挂在结构层上）。

## 五、材料边界清单

- **缺 place 卡 6 城**：rome / paris / london / amsterdam / oxford / wittenberg（事件/机构落点，泛指价值低，暂缓补卡）。
- **图注-only 断言 3 处（非 3 张卡）**：caxton 的作者、verrocchio 的作者与形制、muteferrika 的书名，唯一出处为 L541 / L57 / L673 图注行，故相应关系未收。三张卡本身各有正文行支撑：verrocchio L53-L57（commissioned_by、uses_procedure 2 条）、caxton-game L541-L548（contributed_by 1 条）、muteferrika 仅图注且零关系。
- **术语无实例 17 个**：见 §四 degree-0 的 term 行（抽象术语或无可对应对象卡）。
- **事件落点地区级 4 个**：colleoni-war、columbus-caribbean-voyage-1492、ottoman-venetian-war-1463-1479、spanish-expulsion-of-jews-1492（occurred_at 缺卡）。
- **缺对象卡 11 人**（R4 补建批，原清单）：Wohlgemut、Pleydenwurff、Gherardo、Estienne、Nakkas Osman、Schedel、Colonna、Ramelli、Zonca、van Dyck、Robert Grandjean。其中 **Wohlgemut / Pleydenwurff / Gherardo / van Dyck 已补建并入证**；余 7 人（Estienne / Nakkas Osman / Schedel / Colonna / Ramelli / Zonca / Robert Grandjean）仍缺卡。

## 六、证据口径（本轮确立）

- **文字证据**：原文同句/相邻句直述，`evidence` 逐字符取自源行、止于句末（跨行以 `⏎` 标）；`evidence_ref.location` 记行号。
- **图版观察**：文字源未述、只能从图版读出的成分，句末标 **（据图X 图版；L<行> 文字未述）**；仅作图像线索，不作正文确证。
- **通识补注**：文字与图版皆无、仅属常识的成分，句末标 **（据通识）**；如 holbein-dance 的「社会阶层并置/构图简洁/讽刺性强」。
- `verification_level` 维持 **L0**（图版亦本地一手源）；通识成分必须显式标注，不得混入 L0 而不加注。

## 七、遗留与建议

- **S3 解析器（暂缓）**：`plan_relation_candidates.py` 的正文 md 链接解析要求 ≥3 段路径，正文 md 链接 **387** 条中 **326** 条为 2 段 `../persons/x.md`（其余 61 条为同目录链接），故全部 `../` 链接未被召回；这些是编者「相关知识元」导航链接、非原文直述，**不满足关系证据标准**，故暂缓修复（修复后也只能作召回候选，不能直接入证）。
- **前端结构层开关**：`knowledge-graph.html` 已留 TODO，`structure_layer` 数据键就绪；待实现「显示结构层」开关（浅灰/虚线/不计 degree）。
- **可选补卡清单**：余 7 缺卡人物（Estienne / Nakkas Osman / Schedel / Colonna / Ramelli / Zonca / Robert Grandjean）、6 缺 place 城；补卡后可按同一口径补抽对应关系。
- **数据流既有项**：`audit_repo.py` 的「数据流问题 1」为 `02-sources/world-design-history-ch06` 缺 `03-processing` 目录（处理层未建），属既有状态，与本报告结论无关。

## 八、复现步骤

依次运行（预期输出）：

1. `python scripts/build_relation_index.py`
   → `关系总数: 424`；`explicit=78 inferred_by_rule=346`；`双向补全: 78`；`类型覆盖: 30/68`；写入 `04-knowledge/quality/relation-index.yml`。
2. `python scripts/build_knowledge_graph_data.py`
   → `144 nodes, 156 links`；`structure_layer` = 27 nodes / 268 links。
3. `python scripts/audit_relation_consistency.py`
   → broken / invalid / missing inverse / weak 全 **0**；isolated 3、over-connected 1。
4. `python scripts/write_current_health.py`
   → health：`total_units=144`、`relation_index_total=424`、`explicit=78`、`inferred=346`、`coverage=30/68`。
5. `python scripts/build_output_gallery.py`
   → 导航快照刷新为 `知识元总数 144 / relation 数 424`。
6. `python scripts/audit_rule_drift.py`
   → `规则漂移: 27 个问题`。
