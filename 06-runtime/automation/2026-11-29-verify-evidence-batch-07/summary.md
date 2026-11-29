# Verify Evidence · batch-07（work 入证 + 判定）

- 工作包：`2026-11-29-verify-evidence-batch-07`
- 阶段：**collect（仅产出证据，未改卡片，未 apply）**
- 入证卡片：`6` 张；条目：`13` 条；另有 `3` 张仅作「能否入证」判定（见下）。
- 共源：`02-sources/world-design-history-ch06/full.md`；独立组：`book_world-design-history-ch06`；claim_scope：`source_claim`
- line_type 仅用 `field`/`行内子串`/`跨行子串`（本批无 figure-caption）。
- 引文均止于句末；行内子串严格不满行；跨行 offset 记 [起锚行偏移, 末行偏移]。

## §1 路径

入证（6）：
- `04-knowledge/units/works/cellini-salt-cellar-1540-1543.md`
- `04-knowledge/units/works/durer-nuremberg-coat-of-arms-1521.md`
- `04-knowledge/units/works/great-turkish-bombard-1453.md`
- `04-knowledge/units/works/holbein-dance-of-death-1538.md`
- `04-knowledge/units/works/psalter-hymnal-1480.md`
- `04-knowledge/units/works/yatagan-sword-16th-century.md`

仅判定（3，未入证）：
- `04-knowledge/units/works/leonardo-aerial-screw-1489.md`
- `04-knowledge/units/works/iznik-bowl-16th-century.md`
- `04-knowledge/units/works/suleiman-tughra-16th-century.md`

## §2 条目索引（13；行号取 source_span 锚行）

| # | evidence_id | KU | 锚行 | line_type | claim_target |
|---:|---|---|---:|---|---|
| 1 | `ev-book-ch06-saliera-001` | cellini-salt-cellar-1540-1543 | 118 | 行内子串 | creator、year、medium、description |
| 2 | `ev-book-ch06-saliera-002` | cellini-salt-cellar-1540-1543 | 118 | 行内子串 | description、visual_features |
| 3 | `ev-book-ch06-saliera-003` | cellini-salt-cellar-1540-1543 | 120 | 行内子串 | format、description |
| 4 | `ev-book-ch06-durer-001` | durer-nuremberg-coat-of-arms-1521 | 300 | 行内子串 | creator、description |
| 5 | `ev-book-ch06-durer-002` | durer-nuremberg-coat-of-arms-1521 | 300 | 行内子串 | description、visual_features |
| 6 | `ev-book-ch06-bomb-001` | great-turkish-bombard-1453 | 628 | 行内子串 | title_original、dimensions、description |
| 7 | `ev-book-ch06-bomb-002` | great-turkish-bombard-1453 | 628 | 跨行子串 | creator、description |
| 8 | `ev-book-ch06-bomb-003` | great-turkish-bombard-1453 | 630 | 行内子串 | description |
| 9 | `ev-book-ch06-dance-of-death-001` | holbein-dance-of-death-1538 | 308 | 行内子串 | title_original、creator、description |
| 10 | `ev-book-ch06-psalter-001` | psalter-hymnal-1480 | 316 | 行内子串 | title_original、creator、year、description |
| 11 | `ev-book-ch06-yatagan-001` | yatagan-sword-16th-century | 622 | 行内子串 | description、visual_features |
| 12 | `ev-book-ch06-yatagan-002` | yatagan-sword-16th-century | 622 | 行内子串 | description |
| 13 | `ev-book-ch06-yatagan-003` | yatagan-sword-16th-century | 622 | 行内子串 | creator、visual_features |

## §3 逐卡计数（field/行内/跨行）

| KU | 条目 | field | 行内子串 | 跨行子串 | claim_target 并集 | version |
|---|---:|---:|---:|---:|---|---|
| cellini-salt-cellar-1540-1543 | 3 | 0 | 3 | 0 | creator、year、medium、description、visual_features、format | v1→v4 |
| durer-nuremberg-coat-of-arms-1521 | 2 | 0 | 2 | 0 | creator、description、visual_features | v1→v3 |
| great-turkish-bombard-1453 | 3 | 0 | 2 | 1 | title_original、dimensions、description、creator | v1→v4 |
| holbein-dance-of-death-1538 | 1 | 0 | 1 | 0 | title_original、creator、description | v1→v2 |
| psalter-hymnal-1480 | 1 | 0 | 1 | 0 | title_original、creator、year、description | v1→v2 |
| yatagan-sword-16th-century | 3 | 0 | 3 | 0 | description、visual_features、creator | v1→v4 |

## 判定：能否入证（3 张，本批未建条）

**leonardo-aerial-screw-1489 → 不可入证**
- L72 正文仅「对***未来飞行器、直升机、降落伞、潜水艇和汽车的描述就笼统得多（图6.02）***」等泛称，未指称「螺旋桨」，亦无「1489」。
- 「飞机螺旋桨」「1489」仅见 L86 图注；且卡片 `sources.location` 只写 L72、未覆盖 L86。
- 结论：主体与年代均图注-only，**不硬造证据**；title_original/year/medium/description(核心) 列缺口，建议留后续批次或标 UNVERIFIED。

**iznik-bowl-16th-century → 不宜入证（本体仅图注）**
- 瓷碗本体仅见 L609 图注（24 字「伊兹尼克瓷碗，土耳其，16 世纪」）；L606 正文讲的是伊兹尼克**陶瓷总体**（saz/釉色/图案），非本碗。
- 结论：title_original/format(碗)/collection 均图注/版权行，**不入证**；若允许「伊兹尼克陶瓷传统」层面表述，可下批补 1 条 L606（description 仅取釉色/图案）。

**suleiman-tughra-16th-century → 可入证（本批按「先只判定」未建条）**
- L646 正文直述「***苏莱曼自己的图格拉用花体阿拉伯文字宣称自己为“永恒的胜利者”（图6.17）***」，并有 `tughrakesh` 皇室抄写员；L652 正文述「从16世纪到19世纪…植物环绕」。
- 结论：description/title_original/creator/year/visual_features 均有**正文**支撑，建议下批补 3 条（不取 L649 图注、L650 版权）。

## 同 span / 跨行 / 图注排除 声明

- **跨行跳行**：`bomb-002` L628→**L629（空行）**→L630。引文接「奥班（Orban，出生年不详一⏎1453年）铸造了这门大炮」，`⏎` 处即跳空的 L629。**“1453年）”为奥班（Orban）卒年，不是大炮的年代**，故 year 不作确证（见缺口表）。
- **同行不同句**：L118 `saliera-001/002`；L300 `durer-001/002`；L622 `yatagan-001/002/003`；L628 `bomb-001`+`bomb-002` 起；L630 `bomb-002` 末+`bomb-003`。
- **跨批同处（L316）**：`psalter-001` 与 batch-06 `medici-family-002` 同处 L316、不同句。
- **图注/版权行不入内容确证**：L86(leonardo 图注)、L303(durer 图注)、L609/L610(iznik 图注+版权)、L625/L626(yatagan 图注+版权)、L649/L650(suleiman 图注+版权) 均未用作内容证据；`image_assets` 仅为图像线索。

## 缺口表（覆盖 dimensions / collection / image_assets / year，逐卡）

| KU | dimensions | collection | image_assets（仅线索） | year |
|---|---|---|---|---|
| cellini-salt-cellar-1540-1543 | 本章未载（不入证） | 本章未载（不入证） | 彩图12 | 1540—1543 正文 L118 ✅ |
| durer-nuremberg-coat-of-arms-1521 | 本章未载（不入证） | NGA, Rosenwald（本章正文无，未入证） | 图6.06 | 1521 仅 L303 图注 → 缺口 |
| great-turkish-bombard-1453 | 27 英尺/1,000 磅 正文 L628 ✅ | 本章未载（不入证） | 本章未附图像 | 1453=奥班卒年非炮年代 → 缺口/待核 |
| holbein-dance-of-death-1538 | 本章未载（不入证） | 本章未载（不入证） | 本章未附图像 | 约1526作/1538出版 正文无 → 缺口 |
| iznik-bowl-16th-century | 本章未载（不入证） | De Agostini/Getty（L610 版权，非馆藏） | 图6.14 | 16 世纪 正文 L606（陶瓷总体）≈ |
| leonardo-aerial-screw-1489 | 本章未载（不入证） | 本章未载（不入证） | 图6.02 | 1489 仅 L86 图注 → 缺口 |
| psalter-hymnal-1480 | 本章未载（不入证） | 梅蒂奇家族（委托方，今藏地未载） | 彩图15 | 约1480 正文 L316 ✅ |
| suleiman-tughra-16th-century | 本章未载（不入证） | Met 38.149.1（L650 版权，非正文） | 图6.17 | 16 世纪 正文 L652（从16世纪）≈（本批判定） |
| yatagan-sword-16th-century | 本章未载（不入证） | Met 1993.14（L626 版权，非正文） | 图6.15 | 16 世纪（苏莱曼一世时期，约） |

- **yatagan 名字核对（更正）**：卡片 `title`「亚塔安弯刀（16世纪）」与正文 L622「亚塔安弯刀」**一致**，卡片无误；仅图注 L625 作「亚塔安**湾**刀」，属源稿错字，不影响卡值。此前「卡片名=亚塔甘」的说法有误，已删。`title_original`「Yatagan」仅见图注 L625，未入证，列缺口。

## 卡级缺口注（已写入 9 条 notes，apply 后会带入卡内「说明」）

- `great-turkish-bombard-1453`（3 条）：year 不作确证——L630 开头「1453年）」为奥班卒年，非大炮铸造年代。
- `durer-nuremberg-coat-of-arms-1521`（2 条）：year 1521 仅见图注 L303；title_original 英文写法本章无。
- `holbein-dance-of-death-1538`（1 条）：「约1526年作、1538年出版」正文无。
- `yatagan-sword-16th-century`（3 条）：title_original 仅图注；creator「奥斯曼宫廷工匠（佚名）」本章仅泛称「工匠」，未言宫廷，列弱支撑待核。
