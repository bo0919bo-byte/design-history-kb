# E 批关系候选（works/institutions → uses_procedure；terms → exemplified_by）

> 方向（单向；反向由 INVERSE_MAP 生成）：
> - works → uses_procedure → procedures（作品实际采用的工艺）
> - institutions → uses_procedure → procedures（机构采用的工艺）
> - terms → exemplified_by → works/publications/institutions（术语由具体对象例示）

> **反例警戒**：
> - 作品“描绘/记录”某工序 ≠ 该作品“使用”该工序（画册画了铸造场景 ≠ 画册用铸造工艺）。
> - 术语与对象“相关/同段出现” ≠ 实例化；必须是该对象本身就是该术语的实例。
> - 抽象术语（disegno/humanism/division-of-labour）无明确实例的，进 weak，不硬凑。

| # | source | relation_type | target | L | 原文片段（≤40 字） | 判定依据 |
|---|---|---|---|---|---|---|
| 1 | works/verrocchio-bronze-lamp-1468.md | uses_procedure | procedures/lost-wax-bronze-casting.md | L55 | 通过融化蜡质并浇铸铜液来铸造灯台的各个部分 | 同句描述蜡模→浇铜，灯台即失蜡法产物 |
| 2 | works/great-turkish-bombard-1453.md | uses_procedure | procedures/cannon-casting.md | L630 | 铸造了这门大炮 | 同句“铸造了这门大炮” |
| 3 | institutions/venice-arsenal.md | uses_procedure | procedures/arsenal-shipbuilding.md | L82 | 采用了新式的三步工序 | 同句“采用了新式的三步工序” |
| 4 | terms/newspaper.md | exemplified_by | publications/avisa-relation-oder-zeitung-1604.md | L580 | 最古老的正式报纸《通告——报道或新闻报》 | 同句《通告…》即报纸实例 |
| 5 | terms/newspaper.md | exemplified_by | publications/london-gazette-1666.md | L580 | 英国第一份真正意义上的报纸是《伦敦宪报》 | 同句《伦敦宪报》即报纸实例 |
| 6 | terms/tughra.md | exemplified_by | works/suleiman-tughra-16th-century.md | L646 | 苏莱曼自己的图格拉用花体阿拉伯文字 | 同句“苏莱曼自己的图格拉”即实例 |
| 7 | terms/roman-type.md | exemplified_by | publications/hypnerotomachia-poliphili-1499.md | L371 | 其中一种用于阿尔丁出版社的重要图书 | 同句罗马字体用于该图书（后文《寻爱绮梦》）；原文指『另两款罗马字体』之一，非泛指全部罗马体 |
| 8 | terms/textura.md | exemplified_by | publications/gutenberg-bible-1455.md | L176 | 古腾堡运用了德国抄写员常用且较为紧凑的Textura或哥特字体 | 同句古腾堡用 Textura 铸《圣经》 |

## weak_associations 观察区（不进正式候选）

| source | 拟 relation | target | 依据/问题 |
|---|---|---|---|
| works/holbein-dance-of-death-1538.md | uses_procedure | procedures/woodcut-printing.md | L308「使用木刻雕版」属书籍装饰语境，Dance 系列木刻为推断 |
| works/iznik-bowl-16th-century.md | uses_procedure | procedures/iznik-tilemaking.md | 碗本体仅图注 L609，无工序直述 |
| institutions/tophane-foundry.md | uses_procedure | procedures/cannon-casting.md | L630「制造大炮」非明确「铸造」工序 |
| institutions/verrocchio-workshop.md | uses_procedure | procedures/lost-wax-bronze-casting.md | 工坊造灯台属间接，灯台本体已由 #1 收 |
| terms/fell-types.md | exemplified_by | institutions/oxford-university-press.md | L578「菲尔字体」，字体与出版社关联非实例化 |
| works/cellini-salt-cellar-1540-1543.md | uses_procedure | procedures/lost-wax-bronze-casting.md | 卡片为黄金珐琅，非青铜失蜡（反例） |
| works/durer-nuremberg-coat-of-arms-1521.md | uses_procedure | procedures/woodcut-printing.md | 木刻仅卡片 medium，正文 L300 无 |
| [Boulle 家具 work 无卡] | uses_procedure | procedures/boulle-marquetry.md | 缺 work 卡 |
| [伊兹尼克工坊 institution 无卡] | uses_procedure | procedures/iznik-tilemaking.md | 缺机构卡 |
| terms/disegno / humanism / division-of-labour | exemplified_by | — | 术语抽象，无具体实例对象 |
| terms/caravel / carrack / cassone / vargueno / fluitschip / nonesuch-chest | exemplified_by | — | 无具体作品/机构对象卡 |
| terms/diwani-script / ottoman-printing / hebrew-typography | exemplified_by | — | 无具体对象卡 |
| terms/romain-du-roi | exemplified_by | — | 无具体出版物对象（刻模关系已在 R4） |
| terms/arabic-type | exemplified_by | publications/kitab / alphabetum | 字体与书籍关联非实例化（边际） |
| terms/saz-style | exemplified_by | works/iznik-bowl | 风格与器物关联非实例化（边际） |

## 统计

- **正式 8 条**：uses_procedure 3（works 2：verrocchio-lamp→lost-wax、bombard→cannon-casting；institution 1：venice-arsenal→arsenal-shipbuilding）+ exemplified_by 5（newspaper→avisa、newspaper→london-gazette、tughra→suleiman-tughra、roman-type→hypnerotomachia、textura→gutenberg-bible）。
- **weak 15 行**：含 2 个缺卡对象（Boulle 家具 work、伊兹尼克工坊 institution）、多个抽象术语与无对象卡的术语。
- 反例剔除：cellini-salt-cellar→lost-wax（黄金珐琅非青铜）、durer-coat→woodcut（仅卡片 medium）。

## 观察

- terms 23 张中 13 张无实例对象（abstract 或对象缺卡），术语层关系已到顶，后续不再为术语单开批次。
