# Verify Evidence · batch-08（procedure）

- 工作包：`2026-11-29-verify-evidence-batch-08`
- 阶段：**collect（仅产出证据，未改卡片，未 apply）**
- 卡片：`9` 张（procedures 目录，已核验 `lost-wax-bronze-casting` 不在本批）；条目：`27` 条。
- 共源：`02-sources/world-design-history-ch06/full.md`；独立组：`book_world-design-history-ch06`；claim_scope：`source_claim`
- 口径：本章几乎不叙述工艺步骤。steps 仅在**原文明确给出操作顺序**时入证；其余按器物常识补写的一律列缺口。
- line_type 仅用 `field`/`行内子串`/`跨行子串`（本批无 figure-caption；无跨行）。

## §1 路径（9）

- `04-knowledge/units/procedures/arsenal-shipbuilding.md`
- `04-knowledge/units/procedures/boulle-marquetry.md`
- `04-knowledge/units/procedures/cannon-casting.md`
- `04-knowledge/units/procedures/glassblowing.md`
- `04-knowledge/units/procedures/intaglio-engraving.md`
- `04-knowledge/units/procedures/iznik-tilemaking.md`
- `04-knowledge/units/procedures/movable-type-printing.md`
- `04-knowledge/units/procedures/niello-inlay.md`
- `04-knowledge/units/procedures/woodcut-printing.md`

## §2 条目索引（27；行号取 source_span 锚行）

| # | evidence_id | KU | 锚行 | line_type | claim_target |
|---:|---|---|---:|---|---|
| 1 | `ev-book-ch06-arsenal-001` | arsenal-shipbuilding | 82 | 行内子串 | steps、action_name、inputs |
| 2 | `ev-book-ch06-arsenal-002` | arsenal-shipbuilding | 80 | 行内子串 | outputs |
| 3 | `ev-book-ch06-arsenal-003` | arsenal-shipbuilding | 80 | 行内子串 | constraints |
| 4 | `ev-book-ch06-arsenal-004` | arsenal-shipbuilding | 82 | 行内子串 | historical_context |
| 5 | `ev-book-ch06-boulle-marquetry-001` | boulle-marquetry | 134 | 行内子串 | action_name、inputs、historical_context、description |
| 6 | `ev-book-ch06-boulle-marquetry-002` | boulle-marquetry | 134 | 行内子串 | example_works、outputs |
| 7 | `ev-book-ch06-cannon-001` | cannon-casting | 628 | 行内子串 | example_works、outputs、description |
| 8 | `ev-book-ch06-cannon-002` | cannon-casting | 630 | 行内子串 | action_name、inputs、constraints、historical_context |
| 9 | `ev-book-ch06-cannon-003` | cannon-casting | 630 | 行内子串 | historical_context |
| 10 | `ev-book-ch06-glass-001` | glassblowing | 76 | 行内子串 | historical_context、description |
| 11 | `ev-book-ch06-glass-002` | glassblowing | 78 | 行内子串 | outputs、historical_context、description |
| 12 | `ev-book-ch06-intaglio-001` | intaglio-engraving | 194 | 行内子串 | steps、inputs、outputs、action_name |
| 13 | `ev-book-ch06-intaglio-002` | intaglio-engraving | 194 | 行内子串 | action_name、constraints |
| 14 | `ev-book-ch06-intaglio-003` | intaglio-engraving | 194 | 行内子串 | example_works |
| 15 | `ev-book-ch06-intaglio-004` | intaglio-engraving | 194 | 行内子串 | historical_context |
| 16 | `ev-book-ch06-iznik-tile-001` | iznik-tilemaking | 606 | 行内子串 | historical_context、action_name |
| 17 | `ev-book-ch06-iznik-tile-002` | iznik-tilemaking | 606 | 行内子串 | outputs、constraints、historical_context |
| 18 | `ev-book-ch06-movable-001` | movable-type-printing | 176 | 行内子串 | constraints、action_name、description |
| 19 | `ev-book-ch06-movable-002` | movable-type-printing | 176 | 行内子串 | steps、inputs |
| 20 | `ev-book-ch06-movable-003` | movable-type-printing | 190 | 行内子串 | outputs、description |
| 21 | `ev-book-ch06-movable-004` | movable-type-printing | 190 | 行内子串 | example_works |
| 22 | `ev-book-ch06-movable-005` | movable-type-printing | 168 | 行内子串 | historical_context |
| 23 | `ev-book-ch06-niello-001` | niello-inlay | 196 | 行内子串 | action_name、steps、inputs、constraints |
| 24 | `ev-book-ch06-niello-002` | niello-inlay | 196 | 行内子串 | outputs、example_works、historical_context |
| 25 | `ev-book-ch06-woodcut-001` | woodcut-printing | 168 | 行内子串 | steps、action_name、inputs |
| 26 | `ev-book-ch06-woodcut-002` | woodcut-printing | 170 | 行内子串 | outputs、historical_context |
| 27 | `ev-book-ch06-woodcut-003` | woodcut-printing | 172 | 行内子串 | constraints |

## §3 逐卡计数（field/行内/跨行）

| KU | 条目 | field | 行内子串 | 跨行子串 | claim_target 并集 | version |
|---|---:|---:|---:|---:|---|---|
| arsenal-shipbuilding | 4 | 0 | 4 | 0 | steps、action_name、inputs、outputs、constraints、historical_context | v1→v5 |
| boulle-marquetry | 2 | 0 | 2 | 0 | action_name、inputs、historical_context、description、example_works、outputs | v1→v3 |
| cannon-casting | 3 | 0 | 3 | 0 | example_works、outputs、description、action_name、inputs、constraints、historical_context | v1→v4 |
| glassblowing | 2 | 0 | 2 | 0 | historical_context、description、outputs | v1→v3 |
| intaglio-engraving | 4 | 0 | 4 | 0 | steps、inputs、outputs、action_name、constraints、example_works、historical_context | v1→v5 |
| iznik-tilemaking | 2 | 0 | 2 | 0 | historical_context、action_name、outputs、constraints | v1→v3 |
| movable-type-printing | 5 | 0 | 5 | 0 | constraints、action_name、description、steps、inputs、outputs、example_works、historical_context | v1→v6 |
| niello-inlay | 2 | 0 | 2 | 0 | action_name、steps、inputs、constraints、outputs、example_works、historical_context | v1→v3 |
| woodcut-printing | 3 | 0 | 3 | 0 | steps、action_name、inputs、constraints、outputs、historical_context | v1→v4 |

## 缺口表（steps / inputs / outputs / constraints，逐卡）

| KU | steps | inputs | outputs | constraints |
|---|---|---|---|---|
| arsenal-shipbuilding | 三步工序 正文 L82 ✅ | 木材（木板）L82 ✅ | 桨帆船 L80 ✅ | 劳动力分配/标准件 L80 ✅ |
| boulle-marquetry | 本章无操作顺序（仅清单式设计）→ 缺口 | 黄铜/玳瑁 L134 ✅ | 家具 L134 ✅ | 精确切割/图案配对 本章无 → 缺口 |
| cannon-casting | 设计制作模具 本章无 → 缺口 | 铜/石 L630 ✅ | 加农炮 L628 ✅ | 专门铸造厂 L630 ✅（大量铜料未载） |
| glassblowing | 本章未详述 → 缺口 | 玻璃料 本章无 → 缺口 | 玻璃器皿/特色式样 L78 ✅ | 工匠聚集 L78 弱支撑 → 待核 |
| intaglio-engraving | 研磨凹线→油烟墨→纸张拓印 L194 ✅ | 铜版 L194 ✅ | 铜版画 L194 ✅ | 与凸印相反 L194 ✅ |
| iznik-tilemaking | 制坯（本章未详述）→ 缺口 | 陶土 本章无 → 缺口 | 瓷砖 L606 ✅ | 皇室订单/工坊集中 L606 ✅ |
| movable-type-printing | 雕刻钢材凸模→压入铜/黄铜制凹模 L176 ✅ | 钢/铜/黄铜 L176 ✅ | 活字 L190 ✅ | 耐用且可量产 L176 ✅ |
| niello-inlay | 铜银硫化铅加热→倒入凹刻槽 L196 ✅ | 铜/银/硫化铅 L196 ✅ | 镶嵌金属器 L196 ✅ | 金匠技艺 L196 ✅ |
| woodcut-printing | 木板雕刻→墨水涂抹 L168 ✅ | 木板 L168 ✅ | 木刻书籍 L170 ✅ | 文字雕刻缓慢 L172 ✅ |

## constraints 覆盖度（逐条，缺口不隐藏）

`constraints` 是本批最容易被整体读成「已证」的字段。逐条比对卡片条目后，**6 张卡各有 1 条约束无原文支撑**，按缺口记：

| KU | 卡片约束条目（无据） | 原文情况 | 判定 |
|---|---|---|---|
| cannon-casting | 运输与装填受炮体重量限制 | 本章无 | 缺口 |
| glassblowing | 色彩与装饰需高温操作 | L76/L78 只讲中心地位、式样与装饰题材 | 缺口 |
| intaglio-engraving | 技艺源自金匠或军械制造工 | L194 只讲「与浮雕凸印方向相反」；「源自金匠」属 niello 卡 L196 | 缺口（该条实为 niello-inlay 的内容，跨卡错位） |
| movable-type-printing | 装饰与红字仍需手工完成 | 本章无 | 缺口 |
| niello-inlay | 凹槽深度与材料配比影响效果 | 本章无 | 缺口 |
| woodcut-printing | 绘图与雕版分属不同行会 | 本章无 | 缺口 |

已覆盖数：arsenal 2/2、iznik 2/2、cannon 1/2、glass 1/2、intaglio 1/2、movable 3/4、niello 1/2、woodcut 2/3、boulle 0/2（boulle 两条全缺口，见上表缺口列）。

## 同 span / 跨批 声明

- **同行不同句**：L80 `arsenal-002`（outputs）+`arsenal-003`（constraints）；L82 `arsenal-001`+`arsenal-004`；L134 `boulle-marquetry-001/002`；L194 `intaglio-001/002/003/004`；L606 `iznik-tile-001/002`；L176 `movable-001/002`；L190 `movable-003/004`；L196 `niello-001/002`。
- **跨卡同处（L168）**：`movable-005`（movable-type-printing，historical_context）与 `woodcut-001`（woodcut-printing，steps/action_name/inputs）同处 L168、不同句。
- **跨批同句（L628/L630）**：`cannon-001` 与 batch-07 `bomb-001` 同句同 span（L628）；`cannon-003` 与 batch-07 `bomb-003` 同句同 span（L630）。procedure 视角与 work 视角分别引用，不重复计为独立证据。
- **无跨行**：本批引文均为行内子串，无跳行。
- **evidence_id 更正（两处，均在本批 apply 前完成）**：
  1. woodcut 曾跳号（001/003/004，缺 002），已按锚行重排为 `woodcut-001`(L168) / `002`(L170) / `003`(L172)。
  2. `boulle-001/002` 与 batch-02 人物卡 `andre-charles-boulle` 撞号，已改为 `boulle-marquetry-001/002`（同批 batch-03 的 `boulle-style-001` 亦是同一原因改名）。
  条目数与内容不变，§2 表已同步，勿改回。
