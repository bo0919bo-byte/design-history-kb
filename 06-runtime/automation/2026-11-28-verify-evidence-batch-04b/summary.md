# 2026-11-28 verify evidence batch-04b

- 来源 `02-sources/world-design-history-ch06/full.md`；claim_scope `source_claim`
- 卡数 11（place）；证据数 25；状态 collect 完成，**未 apply**。

## §1 11 张路径清单

- `04-knowledge/units/places/antwerp.md`
- `04-knowledge/units/places/basel.md`
- `04-knowledge/units/places/constantinople.md`
- `04-knowledge/units/places/iznik.md`
- `04-knowledge/units/places/leiden.md`
- `04-knowledge/units/places/mainz.md`
- `04-knowledge/units/places/nuremberg.md`
- `04-knowledge/units/places/subiaco.md`
- `04-knowledge/units/places/venice.md`
- `04-knowledge/units/places/florence.md`
- `04-knowledge/units/places/murano.md`

## §2 条目索引表（25 条）

| evidence_id | span | claim_target | 行类型 |
|---|---|---|---|
| ev-book-ch06-antwerp-001 | L554[0,226) | description | field |
| ev-book-ch06-antwerp-002 | L568[63,93) | description | 行内子串 |
| ev-book-ch06-basel-001 | L306[63,137) | description | 行内子串 |
| ev-book-ch06-basel-002 | L306[233,342) | description | 行内子串 |
| ev-book-ch06-constantinople-001 | L588[0,326) | historical_names、modern_name、related_events | field |
| ev-book-ch06-constantinople-002 | L592[0,497) | related_events、description | field |
| ev-book-ch06-constantinople-003 | L638[32,76) | related_events | 行内子串 |
| ev-book-ch06-iznik-001 | L606[0,389) | modern_name、spatial_scope、description | field |
| ev-book-ch06-iznik-002 | L606[279,357) | active_period | 行内子串 |
| ev-book-ch06-leiden-001 | L558[0,428) | related_events、description | field |
| ev-book-ch06-leiden-002 | L568[63,93) | description | 行内子串 |
| ev-book-ch06-mainz-001 | L168[0,179) | modern_name | field |
| ev-book-ch06-mainz-002 | L198[0,217) | related_events、description | field |
| ev-book-ch06-nuremberg-001 | L202[0,124) | description | 行内子串 |
| ev-book-ch06-subiaco-001 | L312[0,111) | modern_name、spatial_scope、description | 行内子串 |
| ev-book-ch06-subiaco-002 | L312[259,295) | active_period | 行内子串 |
| ev-book-ch06-venice-001 | L316[0,22) | description | 行内子串 |
| ev-book-ch06-venice-002 | L318[0,65) | description | 行内子串 |
| ev-book-ch06-venice-003 | L362[0,96) | description | 行内子串 |
| ev-book-ch06-venice-004 | L638[135,173) | related_events | 行内子串 |
| ev-book-ch06-florence-001 | L51[0,150) | active_period、description | field |
| ev-book-ch06-florence-002 | L53[0,438) | description | 行内子串 |
| ev-book-ch06-florence-003 | L53[438,489) | related_events | 行内子串 |
| ev-book-ch06-murano-001 | L76[0,63) | modern_name、spatial_scope、description | field |
| ev-book-ch06-murano-002 | L78[0,109) | active_period | field |

## §3 逐卡覆盖表（field/行内；context/excluded）

| 卡 | field/行内 | context | excluded |
|---|---|---|---|
| antwerp | 1/1 | 0 | — |
| basel | 0/2 | 0 | — |
| constantinople | 2/1 | 0 | — |
| iznik | 1/1 | 0 | — |
| leiden | 1/1 | 0 | — |
| mainz | 2/0 | 0 | — |
| nuremberg | 0/1 | 0 | — |
| subiaco | 0/2 | 0 | — |
| venice | 0/4 | 0 | — |
| florence | 1/2 | 0 | — |
| murano | 2/0 | 0 | — |

- 合计 field 10 / 行内 15 / context 0。excluded：L604（标题）、L609/L635（图注；L635 的 1877 超本章 1200—1750）、L303（图注）、L416（与地名无关）。

## 同 span 声明（2 组，单数主语交替指涉互相定义）

- antwerp-001[0,226) = plantin-001[0,226)（整行；[0,270) 是 plantin-002）
- mainz-001[0,179) = gutenberg-001(batch-03)[0,179)（整行）

## 跨批嵌套声明

- L554 ⊂ plantin-001；L168 ⊂ gutenberg-001(batch-03)；L202[0,124) ⊂ koberger-001；
- L306：humanism-001(batch-04a)[142,304) 与 basel-002[233,342) **部分交叠，重叠 [233,304)，非嵌套**；
- L312 八条；L318 两条（jenson-001 batch-02 + roman-002 04a 同 [0,145)，venice[0,65)）；L362 ⊂ aldus-001[0,124)；L588/L592 整行；L316 与 04a 相邻。

## 通识登记表（11 行）

| 卡 | coordinates | historical_names | modern_name | administrative_context | spatial_scope 细分 |
|---|---|---|---|---|---|
| antwerp | 约51.22°N,4.40°E | 通识 Antwerp | 通识 Antwerpen | 通识弗拉芒 | — |
| basel | 约47.56°N,7.59°E | 通识 Basilea | 通识 Basel | 通识巴塞尔城市州 | — |
| constantinople | 约41.01°N,28.98°E | 通识 Byzantium | **原文 伊斯坦布尔(L588)；拉丁 Istanbul 通识** | 通识 | 金角湾·博斯普鲁斯(通识) |
| florence | 约43.77°N,11.25°E | 通识 Florentia | 通识 Firenze | 通识 | — |
| iznik | 约40.43°N,29.72°E | 通识 Nicaea | **原文 Iznik** | 通识布尔萨 | 周边窑场(通识) |
| leiden | 约52.16°N,4.49°E | 通识 Lugdunum Batavorum | 通识 Leiden | 通识南荷兰 | — |
| mainz | 约50.00°N,8.27°E | 通识 Mogontiacum | **原文 Mainz** | 通识莱茵兰 | — |
| murano | 约45.46°N,12.35°E | 通识 Murano | **原文 Murano** | 通识 | 潟湖(通识) |
| nuremberg | 约49.45°N,11.08°E | 通识 Nuremberg | 通识 Nürnberg | 通识巴伐利亚 | — |
| subiaco | 约41.92°N,13.10°E | 通识 Sublaqueum | **原文 Subiaco** | 通识拉齐奥 | — |
| venice | 约45.44°N,12.34°E | 通识 Venetia | 通识 Venezia | 通识威尼托 | 潟湖(通识) |

## 缺口表

- coordinates：11 全通识；administrative_context：11 全通识；historical_names：10 张通识（constantinople 的「拜占庭→伊斯坦布尔」改名由 L588 支撑，见 constantinople-001）。
- modern_name：6 张通识（5 张有原文：Constantinople/Iznik/Mainz/Murano/Subiaco）。；spatial_scope 细分 3 处通识（constantinople 金角湾·博斯普鲁斯、venice/murano 潟湖）。
- 待建事件卡（backlog）：伊兹尼克瓷砖业(L606)、美因茨首印(L198)、苏比亚克 1465 首批印刷(L312)。

## 不取声明（2 条）

- venice 不取 L76-L82；antwerp 不取 L556。

## 本批约定

- 图注可作 context，不得用于 active_period；年代只认正文。
- 卡名以 title 为准：murano=慕拉诺（L78 同）。
- coordinates/administrative_context 全通识，historical_names 除 constantinople 外通识，modern_name 除 5 张外通识，均不进证据。
