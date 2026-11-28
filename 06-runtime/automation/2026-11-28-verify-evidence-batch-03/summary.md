# 2026-11-28 verify evidence batch 03

- 来源 `02-sources/world-design-history-ch06/full.md`；claim_scope `source_claim`
- 卡数 18（person）；证据数 38；状态 collect 完成，**未 apply**。
- 行内偏移左闭右开 [start,end)；跨行条目 span_offset 只记锚行，原文断点处插 `⏎`。

## §1 18 张完整路径清单

- `04-knowledge/units/persons/johann-gutenberg.md`
- `04-knowledge/units/persons/peter-schoffer.md`
- `04-knowledge/units/persons/johann-fust.md`
- `04-knowledge/units/persons/kara-memi.md`
- `04-knowledge/units/persons/sah-kulu.md`
- `04-knowledge/units/persons/nicolas-jaugeon.md`
- `04-knowledge/units/persons/philippe-grandjean.md`
- `04-knowledge/units/persons/leon-battista-alberti.md`
- `04-knowledge/units/persons/johann-froben.md`
- `04-knowledge/units/persons/jan-moretus.md`
- `04-knowledge/units/persons/john-fell.md`
- `04-knowledge/units/persons/william-petty.md`
- `04-knowledge/units/persons/leonardo-da-vinci.md`
- `04-knowledge/units/persons/jean-baptiste-colbert.md`
- `04-knowledge/units/persons/martin-luther.md`
- `04-knowledge/units/persons/lucas-cranach-the-elder.md`
- `04-knowledge/units/persons/suleiman-the-magnificent.md`
- `04-knowledge/units/persons/orban.md`

## §1 条目索引表（38 条）

| evidence_id | span | claim_target | 行类型 |
|---|---|---|---|
| ev-book-ch06-gutenberg-001 | L168[0,179) | name_original、name_zh、birth_death、nationality、occupation、contribution_scope | field |
| ev-book-ch06-gutenberg-002 | L176[0,210) | contribution_scope | 行内子串 |
| ev-book-ch06-gutenberg-003 | L180[0,104) | contribution_scope | field |
| ev-book-ch06-gutenberg-004 | L184[0,191) | contribution_scope | field |
| ev-book-ch06-gutenberg-005 | L190[90,235) | contribution_scope | 行内子串 |
| ev-book-ch06-schoffer-001 | L176[210,244)+L178[0,39) | name_original、name_zh、birth_death、occupation | 跨行子串 |
| ev-book-ch06-schoffer-002 | L188[0,60) | contribution_scope | field |
| ev-book-ch06-schoffer-003 | L190[0,90) | contribution_scope | 行内子串 |
| ev-book-ch06-schoffer-004 | L186[131,166) | occupation、contribution_scope | 行内子串 |
| ev-book-ch06-fust-001 | L184[0,191) | name_original、nationality、occupation、contribution_scope | field |
| ev-book-ch06-fust-002 | L188[0,60) | contribution_scope | field |
| ev-book-ch06-fust-003 | L186[58,131) | contribution_scope | 行内子串 |
| ev-book-ch06-kara-memi-001 | L602[252,348) | name_original、name_zh、birth_death、occupation、contribution_scope | 行内子串 |
| ev-book-ch06-sah-kulu-001 | L602[102,252) | name_original、name_zh、birth_death、occupation、contribution_scope、active_period | 行内子串 |
| ev-book-ch06-jaugeon-001 | L531[83,224) | name_original、name_zh、birth_death、occupation、contribution_scope | 行内子串 |
| ev-book-ch06-grandjean-001 | L531[224,412) | name_original、name_zh、birth_death、occupation、contribution_scope | 行内子串 |
| ev-book-ch06-alberti-001 | L41[242,415) | name_original、name_zh、birth_death、occupation、contribution_scope、representative_publications | 行内子串 |
| ev-book-ch06-froben-001 | L306[63,233) | name_original、name_zh、birth_death、nationality、occupation、contribution_scope | 行内子串 |
| ev-book-ch06-moretus-001 | L556[182,270) | name_original、name_zh、birth_death、occupation、contribution_scope | 行内子串 |
| ev-book-ch06-fell-001 | L578[0,215) | name_original、name_zh、birth_death、nationality、occupation、contribution_scope、associated_institutions | field |
| ev-book-ch06-petty-001 | L31[0,232) | name_original、name_zh、birth_death、nationality、occupation、contribution_scope | field |
| ev-book-ch06-leonardo-001 | L64[0,250) | name_original、name_zh、birth_death、nationality、occupation、associated_institutions | field |
| ev-book-ch06-leonardo-002 | L66[0,106) | occupation、contribution_scope | field |
| ev-book-ch06-leonardo-003 | L68[0,174) | contribution_scope、associated_institutions | field |
| ev-book-ch06-leonardo-004 | L70[0,233) | contribution_scope | field |
| ev-book-ch06-leonardo-005 | L72[0,288) | contribution_scope、representative_works | field |
| ev-book-ch06-colbert-001 | L122[0,413) | name_original、name_zh、birth_death、nationality、occupation、contribution_scope | field |
| ev-book-ch06-colbert-002 | L124[0,116) | contribution_scope、associated_institutions | field |
| ev-book-ch06-colbert-003 | L126[0,262) | contribution_scope | field |
| ev-book-ch06-luther-001 | L206[0,245) | name_original、name_zh、nationality、occupation、contribution_scope、representative_publications | field |
| ev-book-ch06-luther-002 | L210[0,305) | contribution_scope | field |
| ev-book-ch06-cranach-001 | L208[0,213) | name_original、name_zh、birth_death、nationality、occupation、contribution_scope | field |
| ev-book-ch06-cranach-002 | L210[0,305) | contribution_scope、associated_institutions、representative_works | field |
| ev-book-ch06-suleiman-001 | L596[0,186) | name_original、name_zh、birth_death、nationality、occupation、contribution_scope | field |
| ev-book-ch06-suleiman-002 | L598[0,219) | contribution_scope | field |
| ev-book-ch06-suleiman-003 | L600[0,165) | contribution_scope | field |
| ev-book-ch06-orban-001 | L628[182,207)+L630[0,6) | name_original、name_zh、birth_death、nationality、occupation | 跨行子串 |
| ev-book-ch06-orban-002 | L630[6,234) | contribution_scope | 行内子串 |

## 同段同 span 声明表（3 对，本批两类合法情形）

| 段 | 卡对 | 类别 | 不切分理由 |
|---|---|---|---|
| L184[0,191) | 古腾堡-004 / 福斯特-001 | 单数主语交替指涉互相定义 | 古腾堡借款抵押、福斯特出资合伙，互以对方界定；切任一段都缺对方主体 |
| L188[0,60) | 舍弗-002 / 福斯特-002 | 复数主语不可拆 | 「福斯特与皮特达成…」「奠定两人…第一家合伙公司」 |
| L210[0,305) | 路德-002 / 克拉纳赫-002 | 单数主语交替指涉互相定义 | 克拉纳赫工坊 ↔ 路德邀其管印刷社、为其印宣传册；切任一段都缺对方主体 |

## §1 逐卡覆盖表（body field / 行内子串 / 跨行 / context / excluded）

| 卡 | field | 行内子串 | 跨行 | context | excluded |
|---|---|---|---|---|---|
| johann-gutenberg | 3 | 2 | 0 | 6 | 1 |
| peter-schoffer | 1 | 2 | 1 | 0 | 0 |
| johann-fust | 2 | 1 | 0 | 0 | 0 |
| kara-memi | 0 | 1 | 0 | 0 | 0 |
| sah-kulu | 0 | 1 | 0 | 0 | 0 |
| nicolas-jaugeon | 0 | 1 | 0 | 0 | 0 |
| philippe-grandjean | 0 | 1 | 0 | 0 | 0 |
| leon-battista-alberti | 0 | 1 | 0 | 0 | 0 |
| johann-froben | 0 | 1 | 0 | 0 | 0 |
| jan-moretus | 0 | 1 | 0 | 0 | 0 |
| john-fell | 1 | 0 | 0 | 0 | 0 |
| william-petty | 1 | 0 | 0 | 0 | 0 |
| leonardo-da-vinci | 5 | 0 | 0 | 0 | 0 |
| jean-baptiste-colbert | 3 | 0 | 0 | 0 | 0 |
| martin-luther | 2 | 0 | 0 | 1 | 0 |
| lucas-cranach-the-elder | 2 | 0 | 0 | 1 | 0 |
| suleiman-the-magnificent | 3 | 0 | 0 | 0 | 0 |
| orban | 0 | 1 | 1 | 0 | 0 |

跨行是 span 形态，不计入 body field。

## context line（8 条）

- johann-gutenberg：L170
- johann-gutenberg：L172
- johann-gutenberg：L174
- johann-gutenberg：L178
- johann-gutenberg：L182
- johann-gutenberg：L192后半
- martin-luther：L208
- lucas-cranach-the-elder：L206

## 本批约定

- 一行两主体判据：候选子串单独读，主语须为本卡对象、不赖上文代词；做不到就换起点（L602/L531/L556 均切分不同 span）。
- **本批同 span 3 对属两类**（见「同段同 span 声明表」）；L602/L531/L556 不属两类、已切分。
- **跨行条目（本批新形态）**：peter-schoffer L176[210:]+L178、orban L628[182:]+L630[0:6]。span_offset 只记锚行；quote 复原插 `⏎`；notes 写「跨行数字断行 1 处，复原 = …」。batch-01/02 无先例。
- **L186 三段拆分（修正）**：仅第1句 [0,58)「假如…截然不同」为反事实、作 excluded；第2句 [58,131)→ **fust-003**（contribution_scope）；第3句 [131,166)→ **schoffer-004**（occupation、contribution_scope）。补记：fust「催还/诉讼」、schoffer「诉讼中作证」原仅转述、无本证，由此补上。
- 归纳型 3 项不入 evidence.jsonl/claim_target：luther.birth_death（待外校）；moretus.associated_institutions；froben.nationality（「德裔」本章无据，待外校）。
- 别名落点卡 frontmatter aliases，不写 translation-index。

## evidence_ref 扩展清单

| 卡路径 | 原范围 | 新范围 | 理由 |
|---|---|---|---|
| persons/peter-schoffer.md | L176-L190 | L176-L192 | 跨行引 L178；L192 后半 context；commit ddb43b3，不 bump |

## 归纳型字段清单

| 卡路径 | 字段 | 缺证原因 |
|---|---|---|
| persons/martin-luther.md | birth_death | L206 无生卒年，待外校 |
| persons/jan-moretus.md | associated_institutions | 子串仅「接管了公司」 |
| persons/johann-froben.md | nationality | 「德裔」本章无据，待外校 |

## 别名待入索引

- peter-schoffer：皮特·舍弗/皮特/舍弗 → persons/peter-schoffer（已写 aliases，commit 83898aa）
- christophe-plantin（batch-02）：源「Plutin」/卡「Plantin」，待核

## 派生回填记账

- peter-schoffer 参考文献行 L176-L190 → L176-L192（ddb43b3 改 location 漏此行；本次回填，不 bump version；全库 140 张核对修复前仅此 1 张不符，修复后 0/140）。
