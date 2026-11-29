# Verify Evidence · batch-05（publication 17 张）

- 工作包：`2026-11-28-verify-evidence-batch-05`
- 阶段：**collect（仅产出证据，未改卡片，未 apply）**
- 卡片：`17` 张；条目：`20` 条；version 膨胀 = 20−17 = **3**
- 共源：`02-sources/world-design-history-ch06/full.md`；独立组：`book_world-design-history-ch06`；claim_scope：`source_claim`
- 契约：引文止于句末；field 为整行 `[0,行长)`；claim_target 多字段以「、」连接；notes「本卡覆盖」= 该卡全部条目并集，写入每条。

## §1 路径（17）

- `04-knowledge/units/publications/alberti-on-the-art-of-building.md`
- `04-knowledge/units/publications/alphabetum-arabicum-1591.md`
- `04-knowledge/units/publications/avisa-relation-oder-zeitung-1604.md`
- `04-knowledge/units/publications/bacon-great-instauration.md`
- `04-knowledge/units/publications/caxton-game-and-play-of-the-chesse-1474.md`
- `04-knowledge/units/publications/champ-fleury-1529.md`
- `04-knowledge/units/publications/durer-underweysung-der-messung.md`
- `04-knowledge/units/publications/hypnerotomachia-poliphili-1499.md`
- `04-knowledge/units/publications/kitab-salat-al-sawai-1514.md`
- `04-knowledge/units/publications/london-gazette-1666.md`
- `04-knowledge/units/publications/muteferrika-discovery-of-america-1732.md`
- `04-knowledge/units/publications/ninety-five-theses-1517.md`
- `04-knowledge/units/publications/nouveaux-deisseins-de-meubles.md`
- `04-knowledge/units/publications/nuremberg-chronicle-1493.md`
- `04-knowledge/units/publications/ramelli-diverse-machines-1588.md`
- `04-knowledge/units/publications/utility-of-printing.md`
- `04-knowledge/units/publications/zonca-theater-of-machines-1607.md`

## §2 条目索引（20；行号取 source_span 锚行）

| # | evidence_id | KU | 锚行 | line_type | claim_target |
|---:|---|---|---:|---|---|
| 1 | `ev-book-ch06-on-the-book-001` | alberti-on-the-art-of-building | 41 | 行内子串 | title_original、publication_year |
| 2 | `ev-book-ch06-alphabetum-001` | alphabetum-arabicum-1591 | 670 | 跨行子串 | title_original |
| 3 | `ev-book-ch06-avisa-001` | avisa-relation-oder-zeitung-1604 | 580 | 行内子串 | title_original、publication_year |
| 4 | `ev-book-ch06-great-instauration-001` | bacon-great-instauration | 23 | field | title_original、publication_year |
| 5 | `ev-book-ch06-caxton-chesse-001` | caxton-game-and-play-of-the-chesse-1474 | 541 | figure-caption | title_original |
| 6 | `ev-book-ch06-champ-001` | champ-fleury-1529 | 426 | 行内子串 | title_original、publication_year |
| 7 | `ev-book-ch06-champ-002` | champ-fleury-1529 | 488 | 行内子串 | description |
| 8 | `ev-book-ch06-durer-meas-001` | durer-underweysung-der-messung | 300 | 行内子串 | title_original、publication_year |
| 9 | `ev-book-ch06-hypner-001` | hypnerotomachia-poliphili-1499 | 371 | 行内子串 | title_original |
| 10 | `ev-book-ch06-hypner-003` | hypnerotomachia-poliphili-1499 | 416 | field | description |
| 11 | `ev-book-ch06-kitab-001` | kitab-salat-al-sawai-1514 | 668 | field | title_original、publication_year |
| 12 | `ev-book-ch06-london-gazette-001` | london-gazette-1666 | 580 | 行内子串 | title_original、publication_year |
| 13 | `ev-book-ch06-muteferrika-doa-001` | muteferrika-discovery-of-america-1732 | 664 | 行内子串 | description |
| 14 | `ev-book-ch06-muteferrika-doa-002` | muteferrika-discovery-of-america-1732 | 673 | figure-caption | title_original |
| 15 | `ev-book-ch06-ninety-five-001` | ninety-five-theses-1517 | 206 | 行内子串 | title_original、publication_year |
| 16 | `ev-book-ch06-nouveaux-001` | nouveaux-deisseins-de-meubles | 136 | field | title_original |
| 17 | `ev-book-ch06-nuremberg-chronicle-001` | nuremberg-chronicle-1493 | 202 | field | title_original、publication_year、publisher |
| 18 | `ev-book-ch06-ramelli-001` | ramelli-diverse-machines-1588 | 27 | 行内子串 | title_original、publication_year |
| 19 | `ev-book-ch06-utility-001` | utility-of-printing | 662 | 行内子串 | title_original |
| 20 | `ev-book-ch06-zonca-001` | zonca-theater-of-machines-1607 | 27 | 行内子串 | title_original、publication_year |

## §3 逐卡计数

| KU | 条目 | field | 行内子串 | 跨行子串 | 图注 | claim_target 并集 | version |
|---|---:|---:|---:|---:|---:|---|---|
| alberti-on-the-art-of-building | 1 | 0 | 1 | 0 | 0 | title_original、publication_year | v1→v2 |
| alphabetum-arabicum-1591 | 1 | 0 | 0 | 1 | 0 | title_original | v1→v2 |
| avisa-relation-oder-zeitung-1604 | 1 | 0 | 1 | 0 | 0 | title_original、publication_year | v1→v2 |
| bacon-great-instauration | 1 | 1 | 0 | 0 | 0 | title_original、publication_year | v1→v2 |
| caxton-game-and-play-of-the-chesse-1474 | 1 | 0 | 0 | 0 | 1 | title_original | v1→v2 |
| champ-fleury-1529 | 2 | 0 | 2 | 0 | 0 | title_original、publication_year、description | v1→v3 |
| durer-underweysung-der-messung | 1 | 0 | 1 | 0 | 0 | title_original、publication_year | v1→v2 |
| hypnerotomachia-poliphili-1499 | 2 | 1 | 1 | 0 | 0 | title_original、description | v1→v3 |
| kitab-salat-al-sawai-1514 | 1 | 1 | 0 | 0 | 0 | title_original、publication_year | v1→v2 |
| london-gazette-1666 | 1 | 0 | 1 | 0 | 0 | title_original、publication_year | v1→v2 |
| muteferrika-discovery-of-america-1732 | 2 | 0 | 1 | 0 | 1 | description、title_original | v1→v3 |
| ninety-five-theses-1517 | 1 | 0 | 1 | 0 | 0 | title_original、publication_year | v1→v2 |
| nouveaux-deisseins-de-meubles | 1 | 1 | 0 | 0 | 0 | title_original | v1→v2 |
| nuremberg-chronicle-1493 | 1 | 1 | 0 | 0 | 0 | title_original、publication_year、publisher | v1→v2 |
| ramelli-diverse-machines-1588 | 1 | 0 | 1 | 0 | 0 | title_original、publication_year | v1→v2 |
| utility-of-printing | 1 | 0 | 1 | 0 | 0 | title_original | v1→v2 |
| zonca-theater-of-machines-1607 | 1 | 0 | 1 | 0 | 0 | title_original、publication_year | v1→v2 |

## 同 span / 同句 / 跨批嵌套声明

- **L27 同句嵌套**：`ramelli-001` 取整句 `[0,202)`（含荣卡书名），`zonca-001` 取后半 `[125,202)`，二者共享句末「……机械设计设想。」；ramelli 条覆盖范围包含 zonca 段，属同句嵌套，不重复计为独立证据。
- **L580 同行不同句**：`avisa-001 [56,146)` 与 `london-gazette-001 [268,316)` 同一物理行、两句不重叠（1604 报 / 1666 报）。
- **L426→L488 跨行同句**：`champ-001` 末句「……如重音、」跨行接 `champ-002` 起始（中间为法文 OCR/图注，已排除）；`champ-002` 改取 L488 内独立句「托里重新改良了字体比例……（图6.10）。」。
- **L670→L681 跨行跳行**：`alphabetum-001` 取 L670[351:]「1592年，梅蒂奇出版社发行了一」+ L681[:48]「份…（图6.19）。」，中间 L671–L680 为图片（L672、L677）、图注（L673 图6.18、L678 图6.19）、标题 `# ALPHABETVM ARABICVM`（L675）与版权行（L679）；同一句被图版块打断，非缺文，`span_offset` 记 [锚行起始, 末行结束]。
- **跨批嵌套**：publication 类型为本项目首批处理（batch-05），与其他批次无同 KU 重叠。

## 通识 / 占位字段（不进证据，逐卡登记）

- 地理类通识（coordinates / administrative_context / historical_names / modern_name / spatial_scope）：publication 卡均为出版物实体，无地理坐标/行政区划/古今地名，**不适用**，17 卡均无此类补注。
- 书目占位字段（doi / isbn / worldcat / journal / volume_issue / archive_url）：均为「无/未查」占位，按 policy 禁止入证据；17 卡逐卡均不纳入（不写死批次数字）。

## 缺口表

| KU | 字段 | 原因 | 处置 |
|---|---|---|---|
| caxton-game-and-play-of-the-chesse-1474 | publication_year(1474) | 仅见图注 L541，按图注规则不作年代确证 | 待外校 |
| hypnerotomachia-poliphili-1499 | publication_year(1499) | 仅见图注 L393（该条已剔除） | 待外校 |
| muteferrika-discovery-of-america-1732 | publication_year(1732) | 仅见图注 L673 | 待外校 |
| alphabetum-arabicum-1591 | publication_year | 卡片 1591 vs 正文 1592 vs 图注 1591，三处不一致 | 未入证据，待核；引文内的 1592 属上下文，未作年代确证 |
