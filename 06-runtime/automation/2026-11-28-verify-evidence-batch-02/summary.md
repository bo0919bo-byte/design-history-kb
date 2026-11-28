# 2026-11-28 verify evidence batch 02

- 来源 `02-sources/world-design-history-ch06/full.md`；source_independence_group `book_world-design-history-ch06`；claim_scope `source_claim`
- 卡数 22（person）；证据数 53；状态 collect 完成，**未 apply**。
- 证据文件 `06-runtime/automation/2026-11-28-verify-evidence-batch-02/evidence.jsonl`
- 行内偏移为左闭右开 [start,end)，等价 Python 切片。

## §1 22 张完整路径清单

- `04-knowledge/units/persons/aldus-manutius.md`
- `04-knowledge/units/persons/andre-charles-boulle.md`
- `04-knowledge/units/persons/anton-koberger.md`
- `04-knowledge/units/persons/arnold-pannartz.md`
- `04-knowledge/units/persons/benvenuto-cellini.md`
- `04-knowledge/units/persons/charles-le-brun.md`
- `04-knowledge/units/persons/christophe-plantin.md`
- `04-knowledge/units/persons/colard-mansion.md`
- `04-knowledge/units/persons/conrad-sweynheym.md`
- `04-knowledge/units/persons/daniel-bomberg.md`
- `04-knowledge/units/persons/erhard-ratdolt.md`
- `04-knowledge/units/persons/francesco-griffo.md`
- `04-knowledge/units/persons/francis-bacon.md`
- `04-knowledge/units/persons/francis-i.md`
- `04-knowledge/units/persons/galileo-galilei.md`
- `04-knowledge/units/persons/geoffroy-tory.md`
- `04-knowledge/units/persons/giorgio-vasari.md`
- `04-knowledge/units/persons/gregorio-de-gregori.md`
- `04-knowledge/units/persons/hans-holbein-the-younger.md`
- `04-knowledge/units/persons/ibrahim-muteferrika.md`
- `04-knowledge/units/persons/nicolas-jenson.md`
- `04-knowledge/units/persons/william-caxton.md`

## §1 条目索引表（53 条）

| evidence_id | span | claim_target | 行类型 | 同段他卡 | 差异理由 |
|---|---|---|---|---|---|
| ev-book-ch06-aldus-001 | 第6章 L362[0,124) | name_original、birth_death、nationality、occupation | 行内子串 | — | — |
| ev-book-ch06-aldus-002 | 第6章 L362[124,292) | associated_institutions、representative_publications | 行内子串 | — | — |
| ev-book-ch06-aldus-003 | 第6章 L369[0,256) | contribution_scope | field | aldus ↔ francesco-griffo | 同段并行叙述两主体，主语交替不可切分 |
| ev-book-ch06-aldus-004 | 第6章 L371[0,287) | representative_works | 行内子串 | aldus ↔ francesco-griffo | 同段并行叙述两主体，主语交替不可切分 |
| ev-book-ch06-aldus-005 | 第6章 L393[0,30) | representative_works | figure-caption | — | — |
| ev-book-ch06-boulle-001 | 第6章 L134[0,478) | name_original、birth_death、nationality、occupation、contribution_scope | field | — | — |
| ev-book-ch06-boulle-002 | 第6章 L136[0,167) | representative_publications | field | — | — |
| ev-book-ch06-koberger-001 | 第6章 L202[0,435) | name_original、birth_death、occupation、contribution_scope、representative_publications | field | — | — |
| ev-book-ch06-pannartz-001 | 第6章 L312[208,258) | name_original、name_zh、birth_death | 行内子串 | pannartz ↔ sweynheym | 名短语各取主体子串；[0,295)/[481,530) 为共同表述，主语两人 |
| ev-book-ch06-pannartz-002 | 第6章 L312[0,295) | occupation、nationality、language_original、associated_institutions、contribution_scope | 行内子串 | pannartz ↔ sweynheym | 名短语各取主体子串；[0,295)/[481,530) 为共同表述，主语两人 |
| ev-book-ch06-pannartz-003 | 第6章 L312[295,412) | representative_publications | 行内子串 | pannartz ↔ sweynheym | 名短语各取主体子串；[0,295)/[481,530) 为共同表述，主语两人 |
| ev-book-ch06-pannartz-004 | 第6章 L312[481,530) | contribution_scope | 行内子串 | pannartz ↔ sweynheym | 名短语各取主体子串；[0,295)/[481,530) 为共同表述，主语两人 |
| ev-book-ch06-cellini-001 | 第6章 L118[0,398) | name_original、birth_death、nationality、occupation、representative_works | field | — | — |
| ev-book-ch06-cellini-002 | 第6章 L120[0,195) | contribution_scope | field | — | — |
| ev-book-ch06-le-brun-001 | 第6章 L128[0,626) | name_original、birth_death、nationality、occupation、associated_institutions | field | — | — |
| ev-book-ch06-le-brun-002 | 第6章 L130[0,293) | contribution_scope、representative_works | field | — | — |
| ev-book-ch06-plantin-001 | 第6章 L554[0,226) | name_original、birth_death、nationality、occupation、representative_publications | field | — | — |
| ev-book-ch06-plantin-002 | 第6章 L556[0,270) | contribution_scope | field | — | — |
| ev-book-ch06-mansion-001 | 第6章 L548[1480,1523) | name_original、birth_death、occupation、contribution_scope | 行内子串 | colard-mansion ↔ william-caxton | mansion 取自足名短语；caxton 取整段（「他」有上文） |
| ev-book-ch06-sweynheym-001 | 第6章 L312[153,205) | name_original、name_zh、birth_death | 行内子串 | pannartz ↔ sweynheym | 名短语各取主体子串；[0,295)/[481,530) 为共同表述，主语两人 |
| ev-book-ch06-sweynheym-002 | 第6章 L312[0,295) | occupation、nationality、language_original、associated_institutions、contribution_scope | 行内子串 | pannartz ↔ sweynheym | 名短语各取主体子串；[0,295)/[481,530) 为共同表述，主语两人 |
| ev-book-ch06-sweynheym-003 | 第6章 L312[295,412) | representative_publications | 行内子串 | pannartz ↔ sweynheym | 名短语各取主体子串；[0,295)/[481,530) 为共同表述，主语两人 |
| ev-book-ch06-sweynheym-004 | 第6章 L312[481,530) | contribution_scope | 行内子串 | pannartz ↔ sweynheym | 名短语各取主体子串；[0,295)/[481,530) 为共同表述，主语两人 |
| ev-book-ch06-bomberg-001 | 第6章 L566[375,543) | name_original、birth_death、nationality、occupation、representative_publications | 行内子串 | — | — |
| ev-book-ch06-ratdolt-001 | 第6章 L418[0,410) | name_original、nationality、occupation、contribution_scope、representative_works | field | — | — |
| ev-book-ch06-griffo-001 | 第6章 L369[0,256) | name_original、birth_death、nationality、occupation、contribution_scope | field | aldus ↔ francesco-griffo | 同段并行叙述两主体，主语交替不可切分 |
| ev-book-ch06-griffo-002 | 第6章 L371[0,287) | representative_works | 行内子串 | aldus ↔ francesco-griffo | 同段并行叙述两主体，主语交替不可切分 |
| ev-book-ch06-bacon-001 | 第6章 L21[0,317) | name_original、birth_death、nationality、occupation、contribution_scope | field | — | — |
| ev-book-ch06-bacon-002 | 第6章 L23[0,150) | representative_publications | field | — | — |
| ev-book-ch06-francis-i-001 | 第6章 L116[0,256) | name_original、nationality、occupation、contribution_scope | field | — | — |
| ev-book-ch06-francis-i-002 | 第6章 L118[0,398) | associated_institutions | field | — | — |
| ev-book-ch06-galileo-001 | 第6章 L25[0,92) | name_original、birth_death、nationality、occupation | field | — | — |
| ev-book-ch06-galileo-002 | 第6章 L27[0,250) | contribution_scope | field | — | — |
| ev-book-ch06-galileo-003 | 第6章 L29[0,247) | contribution_scope、representative_works | field | — | — |
| ev-book-ch06-tory-001 | 第6章 L424[0,200) | name_original、birth_death、nationality、occupation、contribution_scope | field | — | — |
| ev-book-ch06-tory-002 | 第6章 L426[0,77) | representative_publications、associated_institutions | 行内子串 | — | — |
| ev-book-ch06-tory-003 | 第6章 L488[122,200) | contribution_scope | 行内子串 | — | — |
| ev-book-ch06-vasari-001 | 第6章 L41[0,415) | name_original、birth_death、nationality、occupation、contribution_scope | field | — | — |
| ev-book-ch06-gregori-001 | 第6章 L668[0,254) | name_original、birth_death、nationality、occupation、representative_publications | field | — | — |
| ev-book-ch06-holbein-001 | 第6章 L298[37,82) | birth_death | 行内子串 | albrecht-durer(batch-01,L298 整行) | holbein 仅取生卒子串[37,82)；durer 取整段 |
| ev-book-ch06-holbein-002 | 第6章 L306[0,342) | name_original、nationality、occupation、associated_institutions | field | johann-froben(batch-03) | 同段同整行，不同主体 |
| ev-book-ch06-holbein-003 | 第6章 L308[0,327) | contribution_scope、representative_works | field | — | — |
| ev-book-ch06-muteferrika-001 | 第6章 L660[0,261) | name_original、birth_death、nationality、occupation、associated_institutions | field | — | — |
| ev-book-ch06-muteferrika-002 | 第6章 L662[0,205) | representative_publications | field | — | — |
| ev-book-ch06-muteferrika-003 | 第6章 L664[0,469) | contribution_scope、representative_publications | field | — | — |
| ev-book-ch06-muteferrika-004 | 第6章 L666[0,120) | contribution_scope | field | — | — |
| ev-book-ch06-jenson-001 | 第6章 L318[0,145) | name_original、birth_death、nationality、occupation、contribution_scope | 行内子串 | — | — |
| ev-book-ch06-jenson-002 | 第6章 L358[0,42) | representative_works | figure-caption | — | — |
| ev-book-ch06-jenson-003 | 第6章 L360[98,210) | contribution_scope | 行内子串 | — | — |
| ev-book-ch06-caxton-001 | 第6章 L535[0,156) | name_original、birth_death、nationality、representative_publications | 行内子串 | — | — |
| ev-book-ch06-caxton-002 | 第6章 L541[0,65) | representative_publications | figure-caption | — | — |
| ev-book-ch06-caxton-003 | 第6章 L548[1462,1582) | contribution_scope | 行内子串 | colard-mansion ↔ william-caxton | mansion 取自足名短语；caxton 取整段（「他」有上文） |
| ev-book-ch06-caxton-004 | 第6章 L550[0,360) | contribution_scope、representative_publications | field | — | — |

## 覆盖表（可引单元 + 不可引单元）

| 卡 | 可引单元 | 不可引/排除单元 |
|---|---|---|
| aldus-manutius | field:L362/L369/L371；图注:L393[0,30) | plate-ocr:L364–L367；空行:L363/L368/L370 |
| andre-charles-boulle | field:L134/L136 | 空行:L135 |
| anton-koberger | field:L202 | — |
| arnold-pannartz | field(行内):L312[208,258)/[0,295)/[295,412)/[481,530) | context:L312[412,481) 句6 / [530,563) 句8 |
| benvenuto-cellini | field:L118/L120 | 空行:L119 |
| charles-le-brun | field:L128/L130 | 空行:L129 |
| christophe-plantin | field:L554/L556 | 空行:L555 |
| colard-mansion | field(行内):L548[1480,1523) | plate-ocr:L548[0,1480) |
| conrad-sweynheym | field(行内):L312[153,205)/[0,295)/[295,412)/[481,530) | context:L312[412,481) 句6 / [530,563) 句8 |
| daniel-bomberg | field(行内):L566[375,543) | — |
| erhard-ratdolt | field:L418 | context:L414/L416；空行:L415/L417 |
| francesco-griffo | field:L369/L371[0,287) | 空行:L370 |
| francis-bacon | field:L21/L23 | 空行:L22 |
| francis-i | field:L116/L118 | 空行:L117 |
| galileo-galilei | field:L25/L27/L29 | 空行:L26/L28 |
| geoffroy-tory | field:L424/L426[0,77)/L488[122,200) | figure-caption:L484 图注 / L486 版权；plate-ocr:L428–L482（图片 L428/L432/L462/L474；法文OCR 其余）；空行:L425/L427/… |
| giorgio-vasari | field:L41 | — |
| gregorio-de-gregori | field:L668 | — |
| hans-holbein-the-younger | field:L298[37,82)/L306/L308 | 空行:L307 |
| ibrahim-muteferrika | field:L660/L662/L664/L666 | 空行:L661/L663/L665 |
| nicolas-jenson | field(行内):L318[0,145)/L360[98,210)；图注:L358[0,42) | plate-ocr:L319–L356；空行:L357/L359 |
| william-caxton | field(行内):L535[0,156)/L548[1462,1582)/L550；图注:L541（可引） | figure-caption:L538/L539/L542；plate-ocr:L537/L546（图片）/L544（OCR）；空行:L536/L540/L543/L545/L547/L549 |

## 本批约定

- field / context / plate-ocr,excluded / figure-caption,excluded：同前。
- **name_en 一律按「附带覆盖」处理，不单独占 claim_target**：它与 name_original 出自同一对括号、同一语义单元；拆两条等于一条证据撑两次断言。batch-01 mehmed-ii-001 属例外，不回改、不重跑日志。后续批次照此，不再逐批确认。
- **行内子串是 span 形态，不是行类型**：覆盖表按 body field / figure-caption / context / plate-ocr 记账（本篇 body field = field 29 + 行内子串 21 = 50；figure-caption 3；context 0；plate-ocr excluded 另计行）。`line_type` 字段保留不动（verify_apply_evidence 不读）。表头注明「行内子串 = span 形态，不计入行类型分类」。
- 共同表述：L312[481,530)「他们两人将罗马碑文里的大写字母…形成了罗马字体的第一个示例」两卡同 span，主语为两人，不可拆分。
- 同段同 span 的合法情形有两类：① 复数主语不可拆分（L312[481,530)『他们两人…』）；② 一段内单数主语交替指涉、互相定义（L369『阿尔都斯…其设计师是…格里夫』、L371『格里夫为阿尔都斯设计了…』）。②类允许两卡同 span，但差异理由必须写『同段并行叙述两主体，主语交替不可切分』，不得写『不同主体』——那会让人误以为可拆。aldus-003/004 与 griffo-001/002 按此改写。
- 范围宽 ≠ 可引单元多：jenson（43 行 38 OCR）、caxton（16 行 8 非正文）、tory（65 行 40+ 法文 OCR）范围宽、可引单元少，不扩展 evidence_ref。
- 派生字符串回填（参考文献行、别名、译名等同一事实的二次书写）不 bump version；语义、断言、证据范围变更才 bump。bump 一次即覆盖该次变更的全部派生回填。

## evidence_ref 扩展清单

| 卡路径 | 原范围 | 新范围 | 理由 |
|---|---|---|---|
| persons/hans-holbein-the-younger.md | L306-L308 | L298 + L306-L308 | 原文 L298 明确给出该对象生卒年，原范围未覆盖，属范围写窄（单独 commit de64885） |

## 归纳型字段清单

| 卡路径 | 字段 | 缺证原因 |
|---|---|---|
| persons/aldus-manutius.md | contribution_scope「影响法国与欧洲印刷风格」子项 | L369–L380 无直述 |
| persons/aldus-manutius.md | active_period | 原文仅 1494、1502 |
| persons/francis-i.md | birth_death | L116 在值期非生卒 |
| persons/arnold-pannartz.md | active_period | 原文仅 1465 |
| persons/conrad-sweynheym.md | active_period | 原文仅 1465 |

## 别名待入索引

- 候选 `christophe-plantin`（源「Christophe Plutin」L554 / 卡「Plantin」），待核，权威落点卡 frontmatter aliases。
