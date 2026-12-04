---
node_type: quality_record
record: unassigned-units
scope: 第6章 144 个知识元的层级挂载缺口
generated: 2026-12-04
total_units: 144
assigned: 134
unassigned: 10
status: resolved
resolved: 2026-12-04
---

# 层级挂载缺口登记（10 张）——已关闭

**2026-12-04 关闭。** 缺口的根因不是「漏挂」，而是第 6 章缺一个章首总论的节节点。本轮已建 `ch06` 章节点与 `ch06.S01`—`ch06.S08` 八个节节点，为 S01 新建两个专题（`ch06-s01-mechanical-arts`、`ch06-s01-labour-division`），10 张卡全部挂上，全库挂载率 350/350。解决方式与本文件当初拟定的「补建章首总论节点」一致，只是编码从暂拟的 `B.0` 改为 v3 的 `ch06.S01`。以下两节保留为缺口分析的历史记录。

---

`04-knowledge/units/` 下 144 个知识元中，134 个具备完整的 `primary_domain / primary_dimension / primary_theme / topic_memberships` 四字段，10 个缺失。审计口径见 `scripts/audit_repo.py` 的 `hierarchy_assignment`。

这 10 张不是同一种情况，按根因分两组。

## 一、结构性悬空（6 张）

出处行号全部落在**第六章章首总论段**（L21—L35）。结构层按地区节（A.1 L39—L88 起）与印刷节（B.1 L164—L583）切分，章首 L1—L38 没有对应主题节点，因此无节点可挂。

| 卡片 | 类型 | 出处行号 | 在总论中承担的论述 |
|---|---|---|---|
| `persons/francis-bacon.md` | person | L21—L23 | 机械艺术可持续完善，为劳动分工与机器效率讨论提供思想来源 |
| `publications/bacon-great-instauration.md` | publication | L23 | 上条的原典依据，1620 年 |
| `persons/galileo-galilei.md` | person | L25—L29、L27 | 以数学分析木梁承重，回应机械按比例放大问题 |
| `publications/ramelli-diverse-machines-1588.md` | publication | L27 | 被伽利略质疑的机械图册之一 |
| `publications/zonca-theater-of-machines-1607.md` | publication | L27 | 被伽利略质疑的机械图册之二 |
| `persons/william-petty.md` | person | L31 | 爱尔兰调查按工序拆分工种，劳动分工的实践先例 |

这 6 张覆盖的是「机械艺术—知识—劳动分工」这条贯穿全章的线索，本身不属于任何一个地区节。强行挂到 A.1 或 B.1 都会让 `primary_theme` 说谎。

**正确修法**：补建一个「章首总论」主题节点（暂拟 code `B.0`，范围 L1—L38，`primary_dimension: B`），把 6 张挂上去。这会改变结构节点计数（27→28）、主题数（7→8）与 `member_of` 计数，须与报告中的口径同步修订，故不在本版执行。

## 二、挂载批次的遗漏（4 张）

有至少一处出处落在现有主题区间内，属可挂而未挂。

| 卡片 | 类型 | 出处行号 | 可挂主题 | 说明 |
|---|---|---|---|---|
| `institutions/medici-family.md` | institution | L35（总论）、L53（A.1）、L316（B.1） | A.1 | 首次出处 L35 在总论；A.1 内 L53 记其未投入印刷业 |
| `terms/division-of-labour.md` | term | L31（总论）、L82（A.1） | A.1 | L82 为威尼斯军械厂分段造船，落在 A.1 |
| `terms/humanism.md` | term | L7（总论）、L120（A.4）、L306（B.1） | A.4 | 核心论述在导论；L120 仅涉法国宫廷语境下的古典研习，挂 A.4 语义偏弱 |
| `works/psalter-hymnal-1480.md` | work | L316（B.1） | B.1 | 唯一出处已在 B.1 区间内，属直接遗漏 |

补挂这 4 张会连带三处：`04-knowledge/structure/topics/*.md` 的「KU 材料（显式链接）」反向清单、`04-knowledge/quality/relation-index.yml` 的 `member_of`（268→272）、报告中的关系总数（424→428）。改动面大于收益，本版不动，与第一组一并在下一轮结构修订中处理。

## 三、对本版报告的影响

报告 §3 第四步与 §5 硬指标表原先写作「10 个术语类悬空」，与实际构成不符（术语仅 2 个），已改正为：机构 1、人物 3、出版物 3、术语 2、作品 1。挂载率 134/144 不变。
