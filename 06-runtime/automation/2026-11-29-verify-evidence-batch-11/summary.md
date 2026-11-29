# Verify Evidence · batch-11（⑥字段治理第一批：medium 补证 3 张）

- 工作包：`2026-11-29-verify-evidence-batch-11`
- 阶段：**collect（仅产出证据，未改卡片，未 apply）**
- 卡片：`3` 张；条目：`3` 条（一卡一条，零膨胀）。
- 共源：`02-sources/world-design-history-ch06/full.md`；独立组：`book_world-design-history-ch06`；claim_scope：`source_claim`
- 全库 evidence_id 唯一性：299 条 / 299 唯一 / **0 撞号**（296 + 本批 3）。
- 口径：本批只补 `medium`，不新增 line_type，不引入 figure-caption；全部为 `行内子串`，无 field、无跨行。
- **新口径起点**：`recommended_changes` 首次写入 `verification_level: L0`（定义：仅对照本章源文本核过，未做外部书目核对）。全库 140 张按此统一，本批先落 3 张。

## §1 路径（3）

- `04-knowledge/units/works/holbein-dance-of-death-1538.md`
- `04-knowledge/units/works/great-turkish-bombard-1453.md`
- `04-knowledge/units/works/yatagan-sword-16th-century.md`

## §2 条目索引（3；行号取 source_span 锚行）

| # | evidence_id | KU | 锚行 | line_type | claim_target | 引文要点 |
|---:|---|---|---:|---|---|---|
| 1 | `ev-book-ch06-holbein-dance-001` | holbein-dance-of-death-1538 | 308 | 行内子串 | medium | 「使用木刻雕版创造…书籍装饰设计」 |
| 2 | `ev-book-ch06-great-bombard-001` | great-turkish-bombard-1453 | 630 | 行内子串 | medium | 「制造铜质大炮和石质炮弹」 |
| 3 | `ev-book-ch06-yatagan-004` | yatagan-sword-16th-century | 622 | 行内子串 | medium | 「刀柄由骨骼或象牙制造」 |

## §3 逐卡计数

| KU | 条目 | field | 行内子串 | 跨行子串 | claim_target 并集 | version |
|---|---:|---:|---:|---:|---|---|
| holbein-dance-of-death-1538 | 1 | 0 | 1 | 0 | title_original、creator、description、medium | v2→v3 |
| great-turkish-bombard-1453 | 1 | 0 | 1 | 0 | title_original、dimensions、description、creator、medium | v4→v5 |
| yatagan-sword-16th-century | 1 | 0 | 1 | 0 | creator、description、visual_features、medium | v4→v5 |

## medium 值订正（apply 前同步，不改引文）

| KU | 原值 | 订正后 | 依据 |
|---|---|---|---|
| holbein-dance-of-death-1538 | 木刻版画 | 木刻版画（不变） | L308「木刻雕版」直证 |
| great-turkish-bombard-1453 | 青铜 | 铜质 | L630 原文为「铜质大炮」；「青铜」系改写，应回到原文用词 |
| yatagan-sword-16th-century | 钢、骨骼／象牙 | 骨骼或象牙柄（刀刃材质本章未载） | L622 只证刀柄；「钢板」指盔甲，不能移作刀刃 |

## 同 span 声明

- L308、L630、L622 各仅本批一条，无同 span 重复。
- L630 与既有 `ev-book-ch06-bomb-002/003`（creator、description）同处一段不同句，属补充字段，不重复引用同一句。
- 无跨行；无图注引用。

## 膨胀

- 本批 `3 条 − 3 卡 = 0`；version 膨胀累计 **114 → 114**（零膨胀批）。
