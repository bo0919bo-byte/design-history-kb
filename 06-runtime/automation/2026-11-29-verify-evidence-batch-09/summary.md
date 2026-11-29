# Verify Evidence · batch-09（event）

- 工作包：`2026-11-29-verify-evidence-batch-09`
- 阶段：**collect（仅产出证据，未改卡片，未 apply）**
- 卡片：`8` 张（events 目录，已核验 `fall-of-constantinople-1453` 不在本批）；条目：`24` 条（22 条原稿 + 审校补 2 条，见文末「审校增补」）。
- 共源：`02-sources/world-design-history-ch06/full.md`；独立组：`book_world-design-history-ch06`；claim_scope：`source_claim`
- 全库 evidence_id 唯一性：287 条 / 287 唯一 / **0 撞号**（06-runtime/automation/*/evidence.jsonl 汇总比对）。
- line_type 仅用 `field`/`行内子串`/`跨行子串`；本批无 figure-caption。

## §1 路径（8）

- `04-knowledge/units/events/colleoni-war.md`
- `04-knowledge/units/events/columbus-caribbean-voyage-1492.md`
- `04-knowledge/units/events/dutch-east-india-company-founded-1602.md`
- `04-knowledge/units/events/english-east-india-company-founded-1600.md`
- `04-knowledge/units/events/first-arabic-movable-type-book-1514.md`
- `04-knowledge/units/events/ottoman-venetian-war-1463-1479.md`
- `04-knowledge/units/events/protestant-reformation-1517.md`
- `04-knowledge/units/events/spanish-expulsion-of-jews-1492.md`

## §2 条目索引（24；行号取 source_span 锚行）

| # | evidence_id | KU | 锚行 | line_type | claim_target |
|---:|---|---|---:|---|---|
| 1 | `ev-book-ch06-colleoni-war-001` | colleoni-war | 53 | 行内子串 | location、result、participants、description |
| 2 | `ev-book-ch06-colleoni-war-002` | colleoni-war | 53 | 行内子串 | associated_works |
| 3 | `ev-book-ch06-columbus-001` | columbus-caribbean-voyage-1492 | 99 | 行内子串 | date、location、participants、cause、result |
| 4 | `ev-book-ch06-columbus-002` | columbus-caribbean-voyage-1492 | 99 | 行内子串 | result |
| 5 | `ev-book-ch06-deic-founded-001` | dutch-east-india-company-founded-1602 | 110 | 行内子串 | date、location、participants、cause、description |
| 6 | `ev-book-ch06-deic-founded-003` | dutch-east-india-company-founded-1602 | 110 | 行内子串 | description |
| 7 | `ev-book-ch06-deic-founded-002` | dutch-east-india-company-founded-1602 | 110 | 行内子串 | result |
| 8 | `ev-book-ch06-eeic-founded-001` | english-east-india-company-founded-1600 | 148 | 行内子串 | result、description |
| 9 | `ev-book-ch06-eeic-founded-002` | english-east-india-company-founded-1600 | 148 | 行内子串 | date、cause、result |
| 10 | `ev-book-ch06-eeic-founded-003` | english-east-india-company-founded-1600 | 148 | 行内子串 | description |
| 11 | `ev-book-ch06-first-arabic-book-001` | first-arabic-movable-type-book-1514 | 668 | 行内子串 | date、location、description |
| 12 | `ev-book-ch06-first-arabic-book-002` | first-arabic-movable-type-book-1514 | 668 | 行内子串 | participants |
| 13 | `ev-book-ch06-first-arabic-book-003` | first-arabic-movable-type-book-1514 | 668 | 行内子串 | cause |
| 14 | `ev-book-ch06-first-arabic-book-004` | first-arabic-movable-type-book-1514 | 668 | 行内子串 | result |
| 15 | `ev-book-ch06-first-arabic-book-005` | first-arabic-movable-type-book-1514 | 670 | 跨行子串 | result |
| 16 | `ev-book-ch06-ottoman-venetian-war-001` | ottoman-venetian-war-1463-1479 | 638 | 行内子串 | date、participants、description |
| 17 | `ev-book-ch06-ottoman-venetian-war-002` | ottoman-venetian-war-1463-1479 | 638 | 行内子串 | result |
| 18 | `ev-book-ch06-reformation-001` | protestant-reformation-1517 | 206 | 行内子串 | location、description |
| 19 | `ev-book-ch06-reformation-002` | protestant-reformation-1517 | 206 | 行内子串 | date、location、participants、description |
| 20 | `ev-book-ch06-reformation-003` | protestant-reformation-1517 | 206 | 行内子串 | result |
| 21 | `ev-book-ch06-reformation-004` | protestant-reformation-1517 | 210 | 行内子串 | result |
| 22 | `ev-book-ch06-reformation-005` | protestant-reformation-1517 | 206 | 行内子串 | participants、cause |
| 23 | `ev-book-ch06-expulsion-001` | spanish-expulsion-of-jews-1492 | 564 | 行内子串 | date、location、participants、cause、description |
| 24 | `ev-book-ch06-expulsion-002` | spanish-expulsion-of-jews-1492 | 564 | 行内子串 | result |

## §3 逐卡计数（field/行内/跨行）

| KU | 条目 | field | 行内子串 | 跨行子串 | claim_target 并集 | version |
|---|---:|---:|---:|---:|---|---|
| colleoni-war | 2 | 0 | 2 | 0 | location、result、participants、description、associated_works | v1→v3 |
| columbus-caribbean-voyage-1492 | 2 | 0 | 2 | 0 | date、location、participants、cause、result | v1→v3 |
| dutch-east-india-company-founded-1602 | 3 | 0 | 3 | 0 | date、location、participants、cause、description、result | v1→v4 |
| english-east-india-company-founded-1600 | 3 | 0 | 3 | 0 | result、description、date、cause | v1→v4 |
| first-arabic-movable-type-book-1514 | 5 | 0 | 4 | 1 | date、location、description、participants、cause、result | v1→v6 |
| ottoman-venetian-war-1463-1479 | 2 | 0 | 2 | 0 | date、participants、description、result | v1→v3 |
| protestant-reformation-1517 | 5 | 0 | 5 | 0 | location、description、date、participants、result、cause | v1→v6 |
| spanish-expulsion-of-jews-1492 | 2 | 0 | 2 | 0 | date、location、participants、cause、description、result | v1→v3 |

合计：条目 24 = field 0 + 行内 23 + 跨行 1；version 增量 24、膨胀 16（24−8）。

## 缺口表（date / location / participants / cause / result，逐卡）

| KU | date | location | participants | cause | result |
|---|---|---|---|---|---|
| colleoni-war | 本章未系年（1468 为灯台委托年）→ 缺口 | 意大利半岛 L53 ✅ | 佛罗伦萨 L53 ✅；威尼斯、科莱奥尼（L57 句被图注截断）→ **弱支撑**；「威尼斯军队被佛罗伦萨军队击败」正文无 → **缺口** | 雇佣军冲突 正文无 → 缺口 | 战争结束/灯台纪念/权威 L53 ✅ |
| columbus-caribbean-voyage-1492 | 1492 L99 ✅ | 加勒比群岛 L99 ✅ | 哥伦布 L99 ✅ | 香料探寻资助 L99 ✅ | 意外登陆/西葡先锋 L99 ✅ |
| dutch-east-india-company-founded-1602 | 1602 L110 ✅ | 荷兰 L110 ✅ | 荷兰政府 L110 ✅ | 垄断亚洲殖民 L110 ✅ | 首家股票公司 L110 ✅；「发动战争/条约谈判/铸币/殖民地等国家权力」L110 ✅（审校补 `deic-founded-003`） |
| english-east-india-company-founded-1600 | 1600 L148 ✅ | 英国伦敦 → 伦敦正文无（英国在文）→ 缺口 | 英国商人 → 正文未直述 → 缺口/弱 | 寻求贸易利益 L148 ✅ | 最成功延续最久/1757 L148 ✅；「开展对华贸易」L148 ✅（审校补 `eeic-founded-003`） |
| first-arabic-movable-type-book-1514 | 1514 L668 ✅ | 法诺（意大利）L668 ✅ | 教皇尤利乌斯二世 L668 ✅ | 传播教义 L668 ✅ | 最初尝试 L668 ✅；「其后梅蒂奇等继续改进」仅弱推论（L670-L681 只证发行使用说明，未言改进）→ **弱/待核** |
| ottoman-venetian-war-1463-1479 | 1463—1479 L638 ✅ | 地中海东部/威尼斯—奥斯曼海域 → 正文无 → 缺口 | 奥斯曼/威尼斯 L638 ✅ | 扩张与霸权冲突 → 正文未直述 → 缺口/弱 | 和平条约/军备竞赛 L638 ✅ |
| protestant-reformation-1517 | 1517 L206 ✅ | 维滕堡/欧洲北部 L206 ✅ | 路德 L206 ✅ | 质疑教堂 L206 ✅ | 印刷传播/克拉纳赫 L206/L210 ✅ |
| spanish-expulsion-of-jews-1492 | 1492 L564 ✅ | 西班牙 L564 ✅ | 费迪南德/伊莎贝拉 L564 ✅ | 驱逐令 L564 ✅ | 迁往欧洲/北非 L564 ✅（意大利希伯来印刷点：L564 嘉顿1475早于驱逐令，弱/待核） |

## 同 span / 跨行 / 跨批 声明

- **跨行跳行**：`first-arabic-book-005` L670→**L671–L680（图片/图注/标题/版权）**→L681。引文「1592年，梅蒂奇出版社发行了一⏎份…（图6.19）。」，`⏎` 处即跳行；**换批不失效，再次声明**。
- **跨批同处**：
  - L53：本批 `colleoni-war-001/002` + batch-06 `medici-family-001` + batch-07 `verrocchio-001/002/003`。
  - L110：本批 `deic-founded-001/002` + batch-06 机构卡 `dutch-east-india-company`。
  - L148：本批 `eeic-founded-001/002` + batch-06 机构卡 `english-east-india-company`。
  - L668：本批 `first-arabic-book-001..004` + batch-05 出版卡 `kitab-salat-al-sawai-1514`。
  - L670-L681：本批 `first-arabic-book-005` + batch-05 `alphabetum-001` + batch-06 `medici-press-002`。
  - L638：本批 `ottoman-venetian-war-001/002` + batch-04b `constantinople-003`。
  - L206：本批 `reformation-001/002/003/005` + batch-05 `ninety-five-theses-001`。
- **同一行内未引片段**：L668 `[143,183)`「这是一本用花朵图形镶边、用阿拉伯文书写的祈祷书，装饰风格类似于艾哈德·拉特多特。」未入证——卡片 description 未断言该句内容（花朵镶边、拉特多特风格），故不列为缺口；若后续要证「书籍形制/装饰风格」，从此偏移起补引。
- **同行不同句**：L53 `colleoni-war-001/002`；L110 `deic-founded-001/002/003`；L148 `eeic-founded-001/002/003`；L206 `reformation-001/002/003/005`；L210 `reformation-004`。

## 判定说明

- `colleoni-war`：任务说明称「仅 L57 出现战争名、意大利半岛正文无」，但 **L53 正文实含「科莱奥尼战争（Colleoni War）」与「意大利半岛」**，故 location/participants/result 由 L53 入证；date 仍无系年（1468 为铜质灯台委托年，非战争年代），列缺口。L57 句被「皮图 6.01：…1468—1469 年」图注截断，未作证据。
- `english-east-india-company`：location「英国伦敦」正文只有「英国」、无「伦敦」；participants「英国商人」正文未直述（作「政府成立公司」）→ 均列缺口。
- `ottoman-venetian-war`：仅用 L638 正文；未引 L635 图注（其「1877」超出本章 1200—1750 时段）。
- `spanish-expulsion-of-jews`：result 的「意大利成希伯来文主要印刷点」在 L564 中对应嘉顿 1475 年事，早于 1492 驱逐令，时间线不吻合 → 记弱/待核。

## 审校增补（2026-11-29，apply 前）

- **补 2 条**（正文有据、卡片 description 已断言，原稿漏收）：
  - `deic-founded-003` L110 [72,118)「一些观点认为，这也是第一家拥有发动战争、条约谈判、铸印钱币和建立殖民地等国家权力的大型公司。」→ description
  - `eeic-founded-003` L148 [155,170)「东印度公司还与中国开展了贸易。」→ description
  两条均止于句末、均为行内子串（非满行）；不新增字段，claim_target 并集不变，故 notes 无需改。
- **整批计数随之变更**：条目 22 → **24**；field 0 / 行内 23 / 跨行 1；version 增量 24、膨胀 24−8=**16**；manifest entry_count、每卡 entries 已同步。
- **卡片级缺口注写入 9 条条目**（colleoni 2、first-arabic 5、spanish-expulsion 2），apply 后会带进卡内「说明」：
  - colleoni：「威尼斯军队…被佛罗伦萨军队击败」正文无据（L57 被图注截断）
  - first-arabic：result 的「继续改进阿拉伯字体」为弱推论
  - spanish-expulsion：「意大利城市随后成为希伯来文主要印刷点」时间线不吻合（1475 < 1492）
