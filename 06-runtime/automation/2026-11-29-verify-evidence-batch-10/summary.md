# Verify Evidence · batch-10（work 收尾 3 张）

- 工作包：`2026-11-29-verify-evidence-batch-10`
- 阶段：**applied**（2026-11-29T05:48:05+00:00 写回；日志数据行 287→296，三卡 version v5 / v3 / v4）
- 卡片：`3` 张；条目：`9` 条。
- 共源：`02-sources/world-design-history-ch06/full.md`；独立组：`book_world-design-history-ch06`；claim_scope：`source_claim`
- 全库 evidence_id 唯一性：296 条 / 296 唯一 / **0 撞号**。
- 口径：本批**不新增 line_type**；图注一律不入证（figure-caption 方案不采用）。全部为 `行内子串`，无 field、无跨行。

## §1 路径（3）

- `04-knowledge/units/works/suleiman-tughra-16th-century.md`
- `04-knowledge/units/works/leonardo-aerial-screw-1489.md`
- `04-knowledge/units/works/iznik-bowl-16th-century.md`

## §2 条目索引（9；行号取 source_span 锚行）

| # | evidence_id | KU | 锚行 | line_type | claim_target |
|---:|---|---|---:|---|---|
| 1 | `ev-book-ch06-suleiman-tughra-001` | suleiman-tughra-16th-century | 646 | 行内子串 | description、format |
| 2 | `ev-book-ch06-suleiman-tughra-002` | suleiman-tughra-16th-century | 646 | 行内子串 | creator |
| 3 | `ev-book-ch06-suleiman-tughra-003` | suleiman-tughra-16th-century | 646 | 行内子串 | description、visual_features |
| 4 | `ev-book-ch06-suleiman-tughra-004` | suleiman-tughra-16th-century | 652 | 行内子串 | visual_features |
| 5 | `ev-book-ch06-leonardo-screw-001` | leonardo-aerial-screw-1489 | 72 | 行内子串 | description、format |
| 6 | `ev-book-ch06-leonardo-screw-002` | leonardo-aerial-screw-1489 | 72 | 行内子串 | creator、description |
| 7 | `ev-book-ch06-iznik-bowl-001` | iznik-bowl-16th-century | 606 | 行内子串 | medium、description |
| 8 | `ev-book-ch06-iznik-bowl-002` | iznik-bowl-16th-century | 606 | 行内子串 | visual_features |
| 9 | `ev-book-ch06-iznik-bowl-003` | iznik-bowl-16th-century | 606 | 行内子串 | creator、description |

## §3 逐卡计数（field/行内/跨行）

| KU | 条目 | field | 行内子串 | 跨行子串 | claim_target 并集 | version |
|---|---:|---:|---:|---:|---|---|
| suleiman-tughra-16th-century | 4 | 0 | 4 | 0 | description、format、creator、visual_features | v1→v5 |
| leonardo-aerial-screw-1489 | 2 | 0 | 2 | 0 | description、format、creator | v1→v3 |
| iznik-bowl-16th-century | 3 | 0 | 3 | 0 | medium、description、creator、visual_features | v1→v4 |

## 缺口表（title_original / year / medium / collection，逐卡）

| KU | title_original | year | medium | collection |
|---|---|---|---|---|
| suleiman-tughra-16th-century | 英文写法「Tughra of Suleiman」本章无（L649 图注仅中文）→ 缺口 | 16世纪（苏莱曼统治期 L646；L652「从16世纪」为装饰通例）≈ 弱，未 claim → 缺口 | 「纸本墨书」本章无 → 缺口 | Met, Rogers Fund, 1938 本章无（外部馆藏）→ 缺口 |
| leonardo-aerial-screw-1489 | 「Aerial Screw／螺旋桨」正文无（仅 L86 图注）→ 缺口 | 1489 仅 L86 图注 → 缺口 | 「纸本墨绘」本章无 → 缺口 | 本章未载 → 缺口 |
| iznik-bowl-16th-century | 「Iznik Bowl」本章无（仅 L609 图注）→ 缺口 | 16世纪 本碗仅 L609 图注（L606「到了16世纪」为伊兹尼克成名期，未 claim）→ 缺口 | 陶瓷／搪瓷 L606 ✅（「釉下彩」未载） | De Agostini/Getty（L610 版权，非馆藏）→ 缺口 |

- **leonardo visual_features**：「螺旋状升力面与中心轴结构」正文、图注均无 → 无据未入证。
- **iznik collection**：现值为「图6.14 版权方（De Agostini/Getty Images）」，非馆藏 → 字段语义错误，待⑥清理。
- **suleiman collection**：仅见 L650 版权行（Met, Rogers Fund, 1938）→ 按版权不入证，记缺口。

## 同 span / 跨批 声明

- **同行不同句**：L646 `suleiman-tughra-001/002/003`；L72 `leonardo-screw-001/002`；L606 `iznik-bowl-001/002/003`；L652 仅 `suleiman-tughra-004`。
- **跨批同处（L606）**：本批 `iznik-bowl-001/002/003` + batch-04b 地点卡 `iznik`（`iznik-001/002`）+ batch-08 工艺卡 `iznik-tilemaking`（`iznik-tile-001/002`），同一行不同字段，分别引用。
- **图注排除（不入证）**：L86（leonardo 图注，含 1489／螺旋桨）、L609-L610（iznik 图注+版权）、L649-L650（suleiman 图注+版权）均未引；`image_assets` 不作内容确证。
- **无跨行**：本批引文均为行内子串。

## 审校订正（apply 前，不改引文/行号/条数）

- `iznik-bowl-002` claim_target：`description` → `visual_features`（引文即釉色与图案，对应卡片 visual_features 字段）。
- `suleiman-tughra-003` claim_target：`description` → `description、visual_features`（花体阿拉伯文字）。
- 同卡 notes 并集同步（末条覆盖，故同卡三条同改）：iznik 改为「medium、description、creator、visual_features」。
- sha 由 `f7eb018c…b514f715` 变为 `e5224c68…bdee18431`；订正后 `--dry-run` 仍 9/9/0。

## 膨胀口径（两套并存，勿混用）

- **version 膨胀（自 batch-03 起累计）**：本批 +6（9 条 − 3 卡），108 → **114**。该口径自 batch-03 引入并登记，batch-01（11）、batch-02（31）未纳入。
- **条 − 卡（全量）**：296 − 140 = **156**，与各批「条目 − 卡数」逐批求和一致。
- 差额 42 = batch-01（11）+ batch-02（31）；两者定义不同，非计算错误。
