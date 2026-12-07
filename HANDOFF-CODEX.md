# 交接：把《世界设计史》知识图谱后续章节交给 Codex

## 0. 长期指令（用户原话）

「一直跑，不用向我审批，跑完整本书」——按章序连续推进，不要每章停下来等确认；每章闭环后给一段简短汇报。当前工作模式可直接写文件。

## 1. 环境与路径

- 仓库：`F:\知识元分析\My-Agent`（Git Bash 下 `/f/知识元分析/My-Agent`）。**必须从这个目录执行**。
- 解释器：一律用 `.venv/Scripts/python.exe`，不要换成系统 Python。
- 章源目录：`02-sources/world-design-history-chNN/full.md`；章 spec：`03-processing/chapter-specs/chNN.yml`；产物单元：`04-knowledge/units/{persons,institutions,places,works,publications,terms,procedures,events}/`；章结构文档：`04-knowledge/structure/chapters/`。
- 不要删除 `.workbuddy/` 目录。
- 最近提交：`90cf117` = ch27 闭环；`86eaa1d` = ch28 源导入。

## 2. 当前进度（接手点）

- ch01—ch27 已全部闭环。ch27：373 张卡 / 836 条关系 / 11 节 86 专题，`problems=0` `warnings=0` 断链 0 / 证据 5529/5529 / 无消歧 0。
- **ch01—ch32 内容均已闭环**：ch28 580 卡／948 关系、ch29 492／614、ch30 381／410、ch31 584／684、ch32 414／330；各章 `problems=0`、`warnings=0`，全库断链 0、证据 7980/7980、无消歧 0。
- **ch28（美国）细节（历史）**：
  - 源 `02-sources/world-design-history-ch28/full.md` 已导入，1374 行（正文 L5–L983，参考文献 L984–L1374），37 个 `##`，定为 20 节 / 118 专题。
  - header 已生成：`.tmp_ch28_part1_header.yml`（20 节、118 专题）。
  - 校验脚本已生成：`.tmp_chk28.py`。
  - **part1 已出片**：`.tmp_cards_ch28_1.py` → `03-processing/chapter-specs/_ch28_part1.yml`，53 张卡，覆盖 S01–S04 前 14 个专题，`bad 0`。
  - **part2 尚未落盘**：`.tmp_cards_ch28_2.py` 不存在（上一轮写到一半被中断），要从头写 S04 剩余专题（L67–L142）。
  - 尚未拼装 `03-processing/chapter-specs/ch28.yml`，尚未跑校验/索引/文档。

## 3. 单批次流水线（每批重复）

1. 写 `.tmp_cards_ch28_k.py`，形如：

   ```python
   CARDS = [
     {
       "slug": "ascii-only-slug",
       "type": "person",              # person/institution/place/work/publication/term/procedure/event
       "title": "中文名",
       "en": "English name",
       "sub_type": "...",
       "sec": "ch28.S04",
       "topic": "ch28-s04-xxx",       # 必须是 header 已定义的 slug
       "role": "key_person",
       "loc": "第28章 L79",
       "desc": "...", "trans": {...}, "fields": {...}, "tags": [...],
       "rel": [
         ["persons/xxx.md", "creator_of", "逐字引文原文", "第28章 L79"],
       ],
       "note": "...",
     },
   ]
   ```

2. 校验引证必须 `bad 0`：

   ```bash
   .venv/Scripts/python.exe .tmp_chk28.py k
   ```

3. 出片：

   ```bash
   .venv/Scripts/python.exe .tmp_mk.py ch28 k
   .venv/Scripts/python.exe .tmp_fixloc.py ch28 k
   ```

4. 完成后核对专题覆盖（header 里 118 个 topic 都要有卡；参考文献节 S20 不产卡）。

## 4. 硬性规则（踩过的坑，逐条遵守）

- **引证 `evidence` 必须去空白后逐字包含于源文件同一段落**，不要跨图版断点拼接；不要省略号、不要补字、不要改译名。ch28 尤其注意图版把正文切断处。
- **`rel` 谓词只能用受控白名单**：`scripts/_relation_schema.py` 从 `.agents/skills/01-intake/ingest/references/relation-types.yml` 读取 68 个受控谓词 + 6 个 legacy 通用词（`involves_person`、`relates_to_event`、`relates_to_publication`、`relates_to_term`、`relates_to_work`、`related_to`）。**禁止自造** `created`／`produced_by`／`worked_for`／`founded`／`collaborated_with`／`exhibited_at`／`promoted_by`／`sibling_of`／`commissioned`／`directed`／`organized_by`／`unrelated_to` 等。安全映射：`created/produced/built→creator_of`、`produced_by/built_by→created_by`、`worked_for/taught_at/designed_for→associated_institution`、`founded→creator_of`、`collaborated_with/appointed_by→associated_person`、`opposed→challenged_by`、`exemplifies→instantiates`、`merged_with→merged_into`、`succeeded→predecessor_of`。**写每批前先打印一次 `VALID_RELATION_TYPES` 对照**。
- **关系目标的目录必须与目标卡 type 一致**（`persons/…md` 对应 person；publication 用 `publications/`，但关系谓词针对出版物内容时仍按目标卡类型选目录）。写前用脚本扫描已建 slug 与目标目录，拼装后 `.tmp_validate.py` 会报目标不存在。
- **slug 只能 ASCII**；变音符号去掉（`jose-rocha` 而非 `josé-rocha`）。
- **`sec` 写 `ch28.SNN`**；`topic` 必须是 header 中的 slug。
- 跨章重复实体：先扫 `04-knowledge/units/**/*.md`，同名同指者**只建关系、不建卡**，删卡入 `DROP`；同名异指者改 slug 并在 `note` 注明（ch27 的 `abc-magazine` → `abc-portugal-magazine` 即此类）。章内重复卡不能靠 `DROP`（会全删），要在源 `.tmp_cards_ch28_k.py` 里合并。
- **消歧**：若存在前缀碰撞（如 `fiat`／`fiat-1500`、`zis`／`zis-101`），四张卡都要写 `disambiguation`，否则审计报「无消歧」。

## 5. 整章闭环（所有批次出片后）

1. 复制 `.tmp_assemble27.py` 为 `.tmp_assemble28.py`：改 `ch27`→`ch28`、把 `BATCHES` 改成实际批次数、把 `DROP` 换成 ch28 扫描出的跨章重复清单。**拼装脚本会整份重跑 mk + fixloc，因此所有修改必须落在 `.tmp_cards_ch28_k.py` 源文件上，不要手改分片 yml。**
2. 依次跑：

   ```bash
   .venv/Scripts/python.exe .tmp_assemble28.py
   .venv/Scripts/python.exe .tmp_validate.py ch28          # problems=0
   .venv/Scripts/python.exe scripts/build_chapter_units.py ch28   # warnings=0
   ```

3. 索引三件套（关系统索引耗时约 9 分钟，后台跑并等它完成）：

   ```bash
   .venv/Scripts/python.exe scripts/build_relation_index.py       # 后台
   .venv/Scripts/python.exe scripts/build_translation_index.py
   .venv/Scripts/python.exe scripts/build_knowledge_graph_data.py
   ```

4. 审计：`.venv/Scripts/python.exe scripts/audit_repo.py`，要求断链 0、Frontmatter 缺失 0、证据引用全通过、UNVERIFIED 0、无消歧 0。
5. 文档三件（**解析质量注记必须在最后一次渲染之后追加**）：
   - `04-knowledge/structure/chapters/ch28-*.md`：写「解析质量注记」（伪标题、图版切断、译名混乱、跨章重复、节切分决定等）。
   - `02-sources/_catalog.md`：仿 ch27 行加 ch28 行。
   - `04-knowledge/structure/_full-book-skeleton.md`：总表第 28 行改成实际数字，并追加「三十三、第 28 章」段（节与专题、数量前后对比、五个实质判断、解析问题、跨章共享、已知欠账）。
6. `git add -A && git commit`，提交信息沿用 ch27 格式（卡片/关系/门禁/索引/文档/下一章）。
7. 在 `.workbuddy/memory/2026-12-07.md` 追加当日工作日志（ch28 段：踩坑、实质发现、提交号），更新待办（数据流欠账 +1、双译名清单）。
8. 继续 ch29…ch37，直到全书跑完。

## 6. 参考文件

- ch27 成品卡片写作范式：`.tmp_cards_ch27_1.py` … `.tmp_cards_ch27_13.py`（尤其 part1、part6、part12）。
- ch27 拼装脚本：`.tmp_assemble27.py`。
- ch27 注记与骨架：`04-knowledge/structure/chapters/ch27-italy-germany-ussr-portugal.md`、`04-knowledge/structure/_full-book-skeleton.md`。
- 历史日志：`.workbuddy/memory/2026-12-06.md`（ch26/ch27 完整记录）。
- 完整对话记录（如需追溯）：`C:\Users\Administrator\.workbuddy\projects\c-Users-Administrator-WorkBuddy-2026-11-28-17-23-28\fd6937c0-9e7a-4752-940d-f28e922817de.jsonl`。

## 7. 历史欠账（不要当作阻塞）

数据流 0/27（每章 +1）；`taxonomy.md` 的 work/institution 枚举缺「生产组织」；`ephemeris`/`vedomosti`、`la-nacion`/`the-nation` 两处同名重复；克洛福德生卒矛盾；ch24 12 组、ch25 5 组、ch26 2 组、ch27 12 组同实体双译名待全局合并。
