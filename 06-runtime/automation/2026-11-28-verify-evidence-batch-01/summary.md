# 2026-11-28 verify evidence batch 01

- 来源: `02-sources/world-design-history-ch06/full.md`（doc_id `world-design-history-ch06`）
- source_independence_group: `book_world-design-history-ch06`；claim_scope: `source_claim`
- 卡数: 10；证据数: 21；状态: collect 完成，**未 apply**。
- 证据文件: `06-runtime/automation/2026-11-28-verify-evidence-batch-01/evidence.jsonl`（dry-run 后不得再改）

## 行内锚点表（锚点只在 summary，不在 JSONL）

| evidence_id | claim_target | source_span | 行内锚点 | 偏移[start,end) |
|---|---|---|---|---|
| ev-book-ch06-albrecht-durer-001 | name_original、birth_death、occupation | 第6章 L298 | Dürer, 1471—1528年 | 18-35 |
| ev-book-ch06-albrecht-durer-002 | representative_works、representative_publications、contribution_scope | 第6章 L300 | 《度量的艺术，圆规和尺子》 | 123-136 |
| ev-book-ch06-andrea-del-verrocchio-001 | name_original、birth_death、nationality、occupation、associated_institutions | 第6章 L53 | 1435—1488年 | 46-56 |
| ev-book-ch06-andrea-del-verrocchio-002 | contribution_scope、representative_works | 第6章 L57 | 巴托罗梅奥·克里昂 | 145-154 |
| ev-book-ch06-andrea-del-verrocchio-003 | contribution_scope | 第6章 L55 | 使用陶土制作出成品模具 | 49-60 |
| ev-book-ch06-claude-garamond-001 | name_original、occupation | 第6章 L490–L492 | 在第一批字体设计师和雕刻师中 | 50-64 |
| ev-book-ch06-claude-garamond-002 | representative_publications、contribution_scope | 第6章 L492 | Grec du Roi | 62-73 |
| ev-book-ch06-claude-garamond-003 | contribution_scope | 第6章 L494 | 字母的外形更加贴近于金属字模 | 27-41 |
| ev-book-ch06-mehmed-ii-001 | name_en、occupation、contribution_scope | 第6章 L588 | 成了穆斯林世界最强大的君主 | 152-165 |
| ev-book-ch06-mehmed-ii-002 | contribution_scope、representative_works | 第6章 L592 | 1465年建成的托普卡皮宫殿 | 177-191 |
| ev-book-ch06-gutenberg-bible-001 | publication_year、publisher | 第6章 L188 | 福斯特与皮特达成共同印刷《圣经》的协议 | 3-22 |
| ev-book-ch06-gutenberg-bible-002 | pages、description | 第6章 L190 | 2,500多字，共1,282页 | 74-89 |
| ev-book-ch06-gutenberg-bible-003 | publication_year、description | 第6章 L184 | 把自己的印刷设备抵押了出去 | 126-139 |
| ev-book-ch06-verrocchio-bronze-lamp-001 | creator、year、format | 第6章 L53 | 1468年为领主宫的一个小教堂 | 409-424 |
| ev-book-ch06-verrocchio-bronze-lamp-002 | medium、visual_features | 第6章 L55 | 在外层上蜡后进行浮雕装饰 | 61-73 |
| ev-book-ch06-verrocchio-bronze-lamp-003 | image_assets | 第6章 L57 | 图 6.01：安德烈亚·韦罗基奥 | 199-215 |
| ev-book-ch06-venice-arsenal-001 | active_period、location | 第6章 L80 | 建成于1104年左右 | 31-41 |
| ev-book-ch06-venice-arsenal-002 | active_period、collections | 第6章 L82 | 一百多艘在建的桨帆船 | 204-214 |
| ev-book-ch06-fall-of-constantinople-001 | date、location、result、participants | 第6章 L588 | 奥斯曼军队于1453年占领君士坦丁堡 | 71-89 |
| ev-book-ch06-lost-wax-bronze-casting-001 | steps、inputs、example_works | 第6章 L55 | 融化蜡质并浇铸铜液来铸造灯台的各个部分 | 102-121 |
| ev-book-ch06-italic-type-001 | definition、related_terms、scope_note | 第6章 L369 | 作为罗马字体的辅助 | 172-181 |

## 覆盖校验（field ∪ context ⊇ evidence_ref）

| 卡 | evidence_ref | field覆盖 | 附带覆盖 | context line | 包含 |
|---|---|---|---|---|---|
| persons/albrecht-durer.md | [298, 300] | [298, 300] | — | — | 是 |
| persons/andrea-del-verrocchio.md | [53, 55, 57] | [53, 55, 57] | — | — | 是 |
| persons/claude-garamond.md | [490, 492, 494] | [490, 492, 494] | birth_death | — | 是 |
| persons/mehmed-ii.md | [588, 590, 592] | [588, 592] | — | [590] | 是 |
| publications/gutenberg-bible-1455.md | [184, 186, 188, 190] | [184, 188, 190] | — | [186] | 是 |
| works/verrocchio-bronze-lamp-1468.md | [53, 55, 57] | [53, 55, 57] | — | — | 是 |
| institutions/venice-arsenal.md | [80, 82] | [80, 82] | — | — | 是 |
| events/fall-of-constantinople-1453.md | [588] | [588] | — | — | 是 |
| procedures/lost-wax-bronze-casting.md | [55] | [55] | — | — | 是 |
| terms/italic-type.md | [369] | [369] | — | — | 是 |

## 归纳型字段清单（无原文明述句、仅背景/推断；不改卡片正文）

| 卡路径 | 字段 | 缺证原因 |
|---|---|---|
| persons/mehmed-ii.md | birth_death | 卡 1432—1481；引文仅 1453、1516–1517 |
| works/verrocchio-bronze-lamp-1468.md | collection | 卡 Rijksmuseum；L53 仅“领主宫小教堂” |
| works/verrocchio-bronze-lamp-1468.md | dimensions | 卡自注“本章未载” |
| persons/claude-garamond.md | nationality | 引文仅“法国图书设计风格”，非国籍直述 |
| institutions/venice-arsenal.md | official_name | 卡 Arsenale di Venezia；引文“Arsenal” |
| institutions/venice-arsenal.md | parent_institution | 卡“威尼斯共和国”；引文“威尼斯海军” |
| terms/italic-type.md | term_original | 卡 italic type；引文为中文术语 |
| persons/albrecht-durer.md | language_original | 卡 German；引文“德国艺术家” |
| events/fall-of-constantinople-1453.md | associated_works | 卡“大土耳其射石炮”；L588 未提 |

## 别名待入索引

- 加拉蒙／加拉蒙蒂 → persons/claude-garamond（Claude Garamond）
  索引暂不含别名列，权威落点为卡 frontmatter `aliases`（`aliases: [加拉蒙蒂, Garamond]`，待 apply 前写）。

## context line（无 field claim）

- persons/mehmed-ii.md：L590（伊斯兰文明对奥斯曼行政/宗教/金融影响，不支撑本卡字段）
- publications/gutenberg-bible-1455.md：L186（反事实句「假如…命运可能会截然不同」，不作 field evidence）
