# 层级主干索引

version: 3.0
status: dual-spine
updated: 2026-12-04

## 两套主干并存

本库当前同时存在两套层级主干，`audit_repo.py` 对同一层级接受任一别名：

| 层 | v3（全书主干，新增） | v2（第 6 章遗留） |
|---|---|---|
| L1 | `domains/` Domain ── 书 | `domains/` Domain |
| L2 | `chapters/` Chapter ── 章（`primary_chapter`） | `dimensions/` Dimension（`primary_dimension`） |
| L3 | `sections/` Section ── 节（`primary_section`） | `themes/` Theme（`primary_theme`） |
| L4 | `topics/` Topic ── 专题（`parent_section`） | `topics/` Topic（`parent_theme`） |
| L5 | `units/` KU | `units/` KU |

- v3 的根是**这一本书**：设计史（D1）→ 章 → 章内节 → 专题。中间不加「时代／卷」这类先验分层，因为章本身已是作者的叙事切分，硬加一层会与章界冲突（第 12 章跨 1890—1914、第 13 章跨 1840—1900，年代互相重叠）。
- v2 是第 6 章建库时按章内地区划分（A 欧洲／B 印刷）搭出来的，语义上等价于 v3 的「章内节」，待第 1—2 章验证骨架后一次性迁移。
- 试点进度见 `04-knowledge/structure/_full-book-skeleton.md`。

## 统计口径

本文件不写数量统计，避免与库状态脱节。节点数、KU 数、关系数与层级挂载率一律以 `python scripts/audit_repo.py` 的输出为准（`结构节点` / `层级完整挂载` 两行）。

## 字段契约

`.agents/skills/01-intake/ingest/references/hierarchy-field.md`（v2 主体 + v3 附录）。
