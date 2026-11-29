# 系统升级记录

## 工作流复刻初始化

- 原工作流按字节复刻，来源及哈希见 workflow-copy-manifest.json。
- 新增空数据目录与复用说明，不复制源项目知识和历史验收结果。
- 未执行新领域语义适配，未初始化 Git，未启用或验证客户端 Hook。
- 复制与回归验证结果见交付文件夹的 validation-report.json。
- 新项目正式运行后在本文件追加其自身升级记录。

## 2026-11-28 翻译索引投影口径缺陷（登记，未修复）

- 影响面：
  - 04-knowledge/quality/translation-index.yml 由 scripts/build_translation_index.py 生成；
    该脚本仅从 frontmatter 根键读取 name_en / title / name_original / language_original，
    且完全不读 aliases。
  - 现有 140 张卡把 name_original、language_original 写在正文 ## 核心内容 节，
    不在 frontmatter 根键，故生成索引这两列恒为空。
  - 结论：该索引当前实际只能产出 slug / type / name_en / title 四列。
- 删除边界：不删除或改写脚本；不动 140 张卡结构；不改 translation-index.yml。
- 验收证据：本记录为登记，未修复，无验收动作。
- 未解决项：
  1. 卡内 name_original / language_original 是否上提至 frontmatter 根键（需全库改动与断言）；
  2. 生成器是否扩展 aliases 列（需改 manifest 与测试）；
  3. 过渡期别名权威落点定为卡 frontmatter aliases，索引暂不含别名列。

## 2026-11-28 version 字段语义膨胀（登记，未修复）

- 影响面：scripts/verify_apply_evidence.py 中 _plan 对同一卡的每条 evidence 各写回一次，
  每次 version +1。一批 N 条证据 = 一次核验产生 N 次写回，version 随之膨胀，
  不再等于"修订次数"。
- 删除边界：不改脚本、不改测试。
- 验收证据：无，本次仅登记。
- 未解决项：按 version 排序或做异常检测前，须先定义 version 语义
  （修订次数 vs 写回次数），二者冲突需在系统升级中定夺。

## 2026-11-28 闭包首次运行停在 9/16（登记，未修复）

- 影响面：run_sync_closure --refresh-generated 在第 9 步退出，
  第 10 步 generated-projections-manifest 与第 11–16 审计未执行；
  阻塞项为 13 个输出未登记进 05-outputs/output-registry.yml。
- 删除边界：不改 build_output_gallery.py、不机械登记输出、不删既有产物。
- 验收证据：手动跑 6 项审计，结果见本批提交说明。
- 未解决项：⑥ 收尾前必须把 13 项逐条登记并让闭包走完 16 步，
  否则 current-health.json 与 output-gallery.md 长期处于未校验状态。

## 2026-11-28 batch-03 apply 与派生回填规则（登记，未修复脚本）

- version 膨胀累加：batch-03 +20（18 卡 1→2~6，合计 +38；一次核验多次写回，version ≠ 修订次数，膨胀 = 38−18）。
- 新规则：扩 evidence_ref 时必须同 commit 同步「参考文献」派生行，并做全库逐条核对；否则必漏。同类漏项已复发 2 次：holbein（de64885 扩范围 / edfdc52 回填）、schoffer（ddb43b3 扩范围 / eb6d6d6 回填）。

## 2026-11-28 batch-04a 说明并集与 notes 覆盖规则（登记，未修复脚本）

- 裁/改 claim_target 必须同 commit 同步 notes 里的「本卡覆盖」并集；否则说明与断言不一致。
- 卡级 notes 必须写入该卡全部条目；只追加首条会被末条覆盖（本批 4 卡已复现：arabic-type/newspaper/roman-type/ottoman-printing/saz-style/textura 共 6 卡、14 条）。

## 2026-11-28 子批次命名合法化（登记）

- 子批次命名 batch-04a/04b 自本批起为合法形态；此前「批次号必须纯数字」的约束作废。
- build_isolated_unit_ledger / summarize_relation_review_queue 仍按纯数字解析（读作 4），留待 ⑥ 统一。

## 2026-11-28 batch-04b 图注与卡名规则（登记）

- 图注可作 context，但不得用于活动年代；年代类字段（active_period）只认正文。
- 卡名以 title 为准：murano 是「慕拉诺」（原文 L78 同），勿写「穆拉诺」。

## 2026-11-29 batch-04b apply 登记

- 11 卡 / 25 条，日志 157→182，version 36=11+25，膨胀 +14。
- version 膨胀累计：20(batch-03) + 11(batch-04a) + 14(batch-04b) = 45。

## 2026-11-29 evidence_id 跨批撞号更正（登记）

- 现象：verification-log 以 evidence_id 为键，收尾前有 5 个 id 各出现 2 行、指向两张不同 KU（cellini-001/002、holbein-001：batch-02 人物 ↔ batch-07 作品；bacon-001：batch-02 人物 ↔ batch-05 发行物；alberti-001：batch-03 人物 ↔ batch-05 发行物）。
- 处置：保留先入者、改后入者，只改 id，不改内容/时间戳/行序：cellini-001/002/003 → saliera-001/002/003、holbein-001 → dance-of-death-001、bacon-001 → great-instauration-001、alberti-001 → on-the-book-001；同步 batch-05/07 的 evidence.jsonl 与 summary §2、日志对应 5 行。
- 结果：日志仍 275 行（数据行 263），全库 evidence_id 无重复；audit_rule_drift 仍 27。
- 规则：evidence_id 前缀必须是「KU 专名 kebab」，不得用姓氏或短名；collect 定稿前先跑全库唯一性检查。该毛病已复发三次（batch-03 boulle、batch-07 cellini/holbein、batch-08 boulle）。

## 2026-11-29 batch-05~08 apply 登记与膨胀累计

- batch-05：17 卡 / 20 条，日志 182→202，膨胀 +3。
- batch-06：14 卡 / 33 条，日志 202→235，膨胀 +19（apply 前已去撞号 9 处）。
- batch-07：6 卡 / 13 条（另 3 张 work 判定不入证），日志 235→248，膨胀 +7。
- batch-08：9 卡 / 27 条（apply 前已修 woodcut 跳号、boulle 撞号），日志 248→275，膨胀 +18。
- version 膨胀累计：45（至 batch-04b）+ 3 + 19 + 7 + 18 = 92。
- 说明层增补口径（不改断言、不 bump version）：batch-05 有 4 卡补 publication_year 缺口注，batch-08 有 6 卡补 constraints 缺口注；缺口注写在「说明」内，卡片正文与 version 均不变。

## 2026-11-29 batch-09 apply 登记

- 8 卡 / 24 条（原稿 22 + 审校补 2：deic-founded-003 国家权力句、eeic-founded-003 对华贸易句），日志 275→299，膨胀 +16。
- version 膨胀累计：92 + 16 = 108。
- 8 类知识元（person / term / place / publication / institution / work / procedure / event）的 verify evidence 阶段至此全部跑完一轮；全库核验 137/140。
- 余 3 张未核验：suleiman-tughra-16th-century（正文 L646/L652 可补证）、leonardo-aerial-screw-1489 与 iznik-bowl-16th-century（信息仅在图注 L86 / L609，待 figure-caption 口径裁定后处理）。
- 待⑥统一：`验证层级` 字段全库 137 张已核验卡全空，verification-log 该列亦全空（写回脚本从不填），需定「不填」或取值词表后再回填。

## 2026-11-29 batch-10 apply 登记（work 收尾 3 张，全库 140/140）

- 3 卡 / 9 条，日志 287→296，version 膨胀 +6。
- version 膨胀累计：108 + 6 = **114**（该口径自 batch-03 起）。
- 核验进度：140/140。三卡 `last_verified` 转 2026-11-29，version v5 / v3 / v4。
- apply 前订正 2 处 claim_target（不改引文、不加条数）：`iznik-bowl-002` description→visual_features、`suleiman-tughra-003` 补 visual_features；iznik 三条 notes 并集同步为四项。sha `f7eb018c…` → `e5224c68…`，订正后 dry-run 仍 9/9/0。
- 本批不入证：L86（leonardo 图注，含 1489 与螺旋桨）、L609-L610（iznik 图注+版权）、L649-L650（suleiman 图注+版权）。三卡缺口如实登记于 summary。
- **膨胀口径澄清**：`version 膨胀` 自 batch-03 起累计（108 + 6 = 114）；全量「条 − 卡」= 296 − 140 = **156**。差额 42 = batch-01（11）+ batch-02（31），系两口径起点不同，非计算错误。对外报数须注明口径，勿把 114 与 156 混用。
- 遗留待⑥：①`验证层级` 全库空（137 张无该行、3 张空行），需定「不填」或词表；②字段语义错误 2 处——iznik `collection` 值为图6.14 版权方（De Agostini/Getty）、suleiman `collection` 仅见 L650 版权行，均非馆藏声明；③leonardo `visual_features`（螺旋状升力面/中心轴）正文与图注均无据；④部分卡 `medium`（纸本墨书/纸本墨绘）本章未载，属无据填充。

## 2026-11-29 ⑥字段治理（batch-11 补证 + 字段清理 + 验证层级回填）

- **batch-11**：3 卡 / 3 条，仅补 `medium`，日志 296→299，膨胀 +0（一卡一条），累计仍 114。
  - holbein-dance-of-death L308「使用木刻雕版」；great-turkish-bombard L630「铜质大炮」；yatagan-sword L622「刀柄由骨骼或象牙制造」。
  - 三条 notes 已并入各卡原有缺口注（apply 会整块覆盖「验证状态」区块，不并入即丢失）。
- **新口径**：`recommended_changes` 首次写 `verification_level: L0`，日志该列自第 297 行起有值；前 296 行保留历史空值，不回填历史。
- **契约扩展（L0）**：初次回填曾写 `source_checked`，与 `knowledge-unit-field-contract.md`「只允许 L1–L7」冲突，已全量纠正。经确认后扩展词表：在 L1 前新增 `L0` = 本地一手源文本直接核对，只支持 `source_claim` 与 `source_backed`，不参与 L1–L7 外部级联，不因「源已核」自动升 `confidence: high` 或 `consensus: confirmed`。同步修改 6 处契约：`01-intake/.../knowledge-unit-field-contract.md`（枚举）、`05-quality/.../claim-evidence-governance.md`（定义）、`03-verification/.../cascade.md`（级联流程、平台优先级表、硬性阻断第 6 条）、`03-verification/.../result-handling.md`（正文模板）、`03-verification/verify/SKILL.md`（级联顺序）。
- **字段清理 7 卡**（version 各 +1，`updated` 转 2026-11-29）：
  - `medium` 无据 → 「本章未载」：durer、psalter、leonardo、suleiman（4 张）。
  - `medium` 回原文用词：iznik「陶瓷／釉下彩」→「陶瓷／搪瓷」（L606）；bombard「青铜」→「铜质」（L630）；yatagan「钢、骨骼／象牙」→「骨骼或象牙柄」（刀刃材质未载，L622「钢板」指盔甲不可移用）。
  - `collection`：iznik 原填图片版权方（De Agostini/Getty）→「本章未载（…非馆藏）」；psalter 原填委托方 →「本章未载（委托方为梅蒂奇家族）」；durer / suleiman / verrocchio / yatagan 补「（据图6.0X 版权行）」来源标注，值本身为真实馆藏不改。
  - `visual_features`：leonardo 无据 →「本章未载」。
- **verification_level 回填**：140/140 = `L0`（frontmatter 与正文「验证层级」双写）。定义：仅对照本章源文本核过，未做外部书目核对。该回填属系统口径统一，不 bump version（batch-11 三张因经 apply 写入而顺带 +1）。
- 投影：`build_runtime_index` 重建（新增工作包曾致 drift 28，回落 27）；`write_current_health` 同步（runtime_artifact_retention 4→37 文件）。
- 遗留（⑥ 后续）：durer `visual_features`「盾形构图」仅图注 L303、psalter「彩饰」L316 无据、yatagan「无护手」L622 无据——均属轻度无据，未在本轮改。

## 2026-11-29 方案 B 挂载试点（print-italy 11 挂 / 1 排除，应挂总数 130）

- **试点**：Topic `print-italy`（第6章 L310–L419）列 **12 条显式 KU 链接 → 11 挂载、1 排除**（`works/psalter-hymnal-1480` 为手抄本彩饰，是梅蒂奇忽视印刷业的反例 L316，非印刷生产物）。
- **字段**：11 张 `primary_domain=world-design-history`、`primary_dimension=B`、`primary_theme=B.1`；`role_in_theme` 由 `DEFAULT_ROLE_BY_TYPE` 派生（person→key_person、place→geographical_context、term→term_anchor、institution→key_institution、publication→source_publication）；`topic_memberships=[{topic: topics/print-italy-topic.md, role, primary: true}]`（不含 theme 字段）。
- **结构一致性优先**：`primary_theme` 统一 `B.1`（印刷业），**不用 hierarchy_overrides 越级**改 A.1；A.1 是地域篇 L39–L88 的青铜/陶瓷/灯台/盐罐，与本批印刷商/字体/印本不同域。
- **version 语义**：`apply_topic_memberships.py` 对每个 target 无条件 `version +1`（第 405 行），与证据写回同属字段变更；本批 11 张 version 各 +1、`updated` 转 2026-11-29，`last_verified` 不动。此前「只写 HIERARCHY_KEYS、不 bump version」的判断有误，以脚本行为为准。
- **应挂总数口径更正**：既有 Topic 仅覆盖 A.6（L604–L684）与 B.1；A.1–A.5 无 Topic、A.6 的 L584–L603 无 Topic。**不补 Topic 时挂载上限仅 84**（已挂 11 + 73）；补建 6 个 Topic（A.1–A.5 + a6 L584–L603）后才达 **130**（140 − 9 简介区孤立卡 − 1 psalter 反例）。本批后累计悬空 10 张。
- 未动其余 10 个 Topic；未改 relation-index；apply 前后 11 卡正文与行尾无变化（CRLF 0、body 未变）。

## 2026-11-29 方案 B 挂载 batch-a（A.1–A.5 + A.6 前置段，累计 57/130）

- **补建 6 个 Topic**（与 Theme 同粒度，章内该节无子标题，仅为层级占位，不新增分类）：a1-italian-renaissance(A.1 L39–L88)、a2-iberian-expansion(A.2 L89–L107)、a3-dutch-republic(A.3 L108–L113)、a4-french-court(A.4 L114–L137)、a5-england(A.5 L138–L163)、a6-ottoman-rise(A.6 L584–L603，与既有 A.6 四 Topic L604–L684 首尾不重叠)。
- **挂载**：6 Topic 共 **46 链接 → 46 挂载、0 排除**；46 张 `primary_dimension=A`、`primary_theme` 分别 A.1–A.6、`role_in_theme` 由 `DEFAULT_ROLE_BY_TYPE` 派生；version 各 +1、`updated`→2026-11-29、`last_verified` 不变。
- **累计**：挂载 **57/130**；EMPTY **83**。余 **73** 张待下一批（A.6 现有 4 Topic 23 张 + B.1 剩 6 个 50 张）。
- 未动 A.6 既有 4 Topic、B.1 既有 7 Topic；psalter 与 9 张简介区卡保持悬空；relation-index 未动。

## 2026-11-29 方案 B 挂载收尾（batch-b1 B.1 六 Topic 50 张 + batch-b2 A.6 四 Topic 23 张，累计 130/130）

- **batch-b1**：B.1 六个 Topic（print-germany 25 / print-france 6 / print-england 3 / print-low-countries 7 / print-hebrew 3 / print-later 6）共 50 链接 → 50 挂载、0 排除。
- **batch-b2**：A.6 现有四 Topic（iznik-tilemaking 3 / ottoman-metalwork 1 / ottoman-weapons-ships 6 / calligraphy-book-printing 13）共 23 链接 → 23 挂载、0 排除。
- **合计**：73 挂载、0 排除；73 张 version 各 +1、`last_verified` 不变。
- **累计挂载 130/130**；悬空 10（9 简介区孤立卡 + psalter-hymnal-1480 反例）。
- **结构层挂载完成**；下一步进入关系抽取 R1–R4（另见草案 §4–§6）。
