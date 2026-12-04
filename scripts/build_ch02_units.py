#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_ch02_units.py — 第2章"早期文明"结构节点与知识元批量渲染。

卡片数据分片存放在 scripts/_ch02/ 下，每片定义 CARDS 列表。本脚本负责：
1. 统一渲染 frontmatter 与正文（避免 100 张卡手写前言区格式漂移）；
2. 校验关系目标存在、slug 不与既有卡片冲突；
3. 校验每条关系的 evidence 能在底本 full.md 中逐字检索到（防编造引文）。
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
SRC = BASE / "02-sources" / "world-design-history-ch02" / "full.md"
UNITS = BASE / "04-knowledge" / "units"
STRUCT = BASE / "04-knowledge" / "structure"
DOC_ID = "world-design-history-ch02"
SRC_REL = "02-sources/world-design-history-ch02/full.md"
TODAY = "2026-12-04"
REVIEW_DUE = "2027-12-04"

CH = "ch02"

# ---------------------------------------------------------------- 结构节点

CHAPTER = {
    "file": "ch02-early-civilizations.md",
    "code": "ch02",
    "title": "第2章 早期文明",
    "title_en": "Chapter 2 Early Civilizations",
    "book_order": 2,
    "period": "公元前7000—公元前900",
    "scope_note": "定居文明的出现与设计分工的正式化：制陶与冶金的技艺、文字与印章、城市与城邦、家具与礼器。",
    "source_chapter": "第2章 L3–L228（正文 L5–L228，参考文献 L230–L273）",
    "body": """本章覆盖从定居农业到早期国家的七千年，地理上横跨美索不达米亚、腓尼基、埃及、爱琴海、印度河流域、中国与美洲、非洲、欧洲的边缘文化。全章的主线不是王朝更替，而是**分工**：工匠从全体人口中分离出来，成为可被指认的社会角色，设计由此第一次成为职业。

## 研究边界

本章要回答的是：定居社会为何必然产生专职工匠；文字、印章、货币这三种「符号技术」如何把物品、所有权与价值从实物中分离出来；以及船、车、铁器这类需要多工种协作的复合产品，如何逼出「设计者」这一角色。

## 章内节（Level 3）

- `ch02.S01` 章首总论（L5–L7）——全章提要，无独立 KU
- `ch02.S02` 美索不达米亚（L9–L70）——文明定义、制陶与机械、文字印章货币、车与铁
- `ch02.S03` 腓尼基（L72–L94）——造船的系统设计、字母文字的传播
- `ch02.S04` 埃及（L96–L131）——国家工程、象形文字与纸莎草、家具与来世
- `ch02.S05` 爱琴海文明（L133–L143）——陶器与金属工艺、未破译的线形文字
- `ch02.S06` 印度河流域文明（L145–L164）——网格城市、印模、牛车
- `ch02.S07` 中国（L166–L207）——新石器陶器、青铜礼器与范铸、冶铁与《考工记》、甲骨文
- `ch02.S08` 中国汉字（L208–L210）——专栏：语标文字与字体演变
- `ch02.S09` 其他早期文化（L212–L228）——绳文、奥尔梅克、非洲冶铁、欧洲青铜

## S01 为何不抽卡

L5 是一个空的 `##` 标题，其下只有 L7 一段全章提要，内容全部是对 S02—S09 的概括（陶器、青铜与铁、腓尼基造船、城市与水利、纪念碑）。为它建卡会把下游实体重复一遍，因此 S01 只保留节节点，不设专题、不抽 KU。这是显式空缺，不是遗漏。

## 解析质量注记

1. **L5 的 `##` 标题为空**：MinerU 未识别出章首总论的标题文字，L7 因此成为无题段落。本库按「章首总论」命名，未臆造原标题。
2. **L11 句末截断**：「这一时期工」 与 L13 开头 「归于『文明』概念下的生活方式首次出现于……」 本是一句，跨页断为两段。引用这句须同时给 L11 与 L13，否则语义不成立。
3. **图注插入句中**：L36 「由于要负责文字的记」 → 图 2.02（L38–L40）→ L42 「录，抄写员们承担了……」；L87 「而不仅仅是创造单一」 → 图 2.06（L89–L90）→ L92 「的物体或物体类型」；L137 「为原型创造」 → L139 「的精细神兽图像」；L216 「可追溯至公元前」 → L218 「4000到公元前1000年」。四处均须跨图注引用。
4. **图 2.05 图注在图片之前**（L82 图注、L83 图片），与全书其余各图相反；且 L82 缺「图 2.05」后的空格。图 2.07 的版权信息另起一行（L131），不在图注行内。
5. **L168 缺字**：大汶口的典型器写作「一种称作『』的三足大口陶器」，引号内为空，原字应为「鬶」；本库照录空缺，不补字。
6. **L172 断字与标点**：龙山文化年代写作「公元前3000一公元前1900年」（「一」为破折号误识）；「磨光薄壁黑陶龙山人还通过饲养……」缺句号，应为「黑陶。龙山人还……」。
7. **L195 疑为形近误识**：「马拉的焊铁犁」中「焊」字于文意不通，疑为「铧」（铧犁）；本库照录并标存疑。
8. **L197 错字**：「劳动分丁」应为「劳动分工」。
9. **L74 年代存疑**：「腓尼基人在公元前50年左右发明了吹制玻璃技术」——前 50 年晚于罗马玻璃繁荣期，疑为「公元前 500 年」或「公元 50 年」之误；本库不采用该年代建卡。
10. **L11 与 L28 重复**：劳动分工的论述在 L11 与 L28 各出现一次，措辞不同；建卡时以 L11 的定义句为主证据，L28 作补充。
""",
}

SECTIONS = [
    {
        "slug": "ch02-s01-preamble",
        "code": "ch02.S01",
        "title": "章首总论",
        "title_en": "Chapter Preamble",
        "lines": "第2章 L5–L7",
        "lead": "全章提要，只有一段，交代本章的时间跨度、地理范围与三条成就线（制器技艺、造船、城市与工程）。",
        "scope": "总论提出的判断有三条：文明发展并不均衡；机械发明与科学进步不多，成就集中在材料与操作方法的改进；船只设计与城市建设是本章的两项高峰。这三条是分节叙述的纲，自身不含新事实。",
        "points": [
            "技艺线：陶器与日常用品、青铜与铁的制器技艺（L7）",
            "工程线：城市居住区、农田水利、建筑与纪念碑（L7）",
            "运输线：大小船只的设计与制造，腓尼基人最擅（L7）",
        ],
        "note": "本节无专题、无 KU，理由见章文件「S01 为何不抽卡」。",
    },
    {
        "slug": "ch02-s02-mesopotamia",
        "code": "ch02.S02",
        "title": "美索不达米亚",
        "title_en": "Mesopotamia",
        "lines": "第2章 L9–L70",
        "lead": "全章篇幅最大的一节（62 行），依次处理文明的定义、奥贝德与乌鲁克的城市化、制陶与机械原理、楔形文字与印章、货币、轮车与铁。",
        "scope": "本节的核心论点是「分工的正式化」：定居社会只有非正式的劳动力划分，直到城市文明出现，工匠才成为可被指认的社会角色，并与负责灌溉、建筑、城市规划的技术专家分化（L28）。文字、印章、货币三条线索都服务于同一判断——符号技术把实物关系抽象出来。",
        "points": [
            "文明与分工：定义（L11）、阶层结构（L28）、工匠与技专家分化（L28）",
            "城市化：奥贝德（L13–L24）→ 乌鲁克（L26–L32）→ 城邦与神庙（L26）",
            "制陶与机械：彩陶双工序（L15、L20）、陶轮（L22）、快轮与变速轮（L30）、犁（L24）",
            "符号技术：楔形文字（L34–L44）、印章（L46–L52）、货币（L54–L56）",
            "运输与军事：轮车（L58）、战车（L58）、铁与铁匠（L68）、波斯征服（L70）",
        ],
        "note": "L11 与 L13 之间有一处跨页截断，引用「文明」定义时须同时给两行。",
    },
    {
        "slug": "ch02-s03-phoenicia",
        "code": "ch02.S03",
        "title": "腓尼基",
        "title_en": "Phoenicia",
        "lines": "第2章 L72–L94",
        "lead": "以造船与字母两件事立节。造船部分提出全章最重要的一个身份判断：船舶设计者介于工匠与建筑师之间。",
        "scope": "本节把「设计」从器物层抬到系统层：船是第一个必须在设计阶段就协调多工种、多部件、多工序的产品，因此出现了脱离具体制作的设计者。字母部分则处理符号系统的极简化——从数百个字符到二十余个字母。",
        "points": [
            "贸易与工艺：城市网络（L74）、叙利亚紫与金属象牙加工（L74）",
            "船：无甲板长艇（L76）→ 双排桨快艇（L76–L78）→ 三排桨座战船（L78、L85）",
            "设计者身份：介于工匠与建筑师之间（L80）、与单件制作者的分化（L87）",
            "字母：阿希雷姆石棺铭文（L94）、向希腊罗马与闪米特诸字母的传播（L94）",
        ],
        "note": "L87 与 L92 之间隔图 2.06，引用「设计者可以参与多种项目」这句须跨图注。",
    },
    {
        "slug": "ch02-s04-egypt",
        "code": "ch02.S04",
        "title": "埃及",
        "title_en": "Egypt",
        "lines": "第2章 L96–L131",
        "lead": "国家主导的建造体系，以及由来世观念驱动的家具与奢侈品生产。",
        "scope": "本节与美索不达米亚构成对照：埃及没有城邦体制，经济由国家控制，工匠依附于王室工坊与神庙；文字走的是象形而非抽象音标的路；家具则因陪葬需求而被推到极高的工艺水平。",
        "points": [
            "国家与工程：王朝分期（L98）、法老与国营经济（L100）、金字塔与奴隶劳动（L102）",
            "文字与书写材料：象形文字（L104）、纸莎草纸与卷轴（L106）、祭祀体与世俗体（L106）、《死亡之书》（L108）",
            "工艺：制陶的木芯法（L110）、玻璃与皇家工坊（L112）、家具（L114–L126）",
            "代表器物：赫特弗瑞丝家具（L116）、图坦卡蒙王座（L118）、折叠椅（L120）",
        ],
        "note": "L104 的「已知最晚的象形文字雕刻于公元前394年」晚于本章下限（前900），是作者回溯性补注，不是本节时段内的事实。",
    },
    {
        "slug": "ch02-s05-aegean",
        "code": "ch02.S05",
        "title": "爱琴海文明",
        "title_en": "Aegean Civilizations",
        "lines": "第2章 L133–L143",
        "lead": "基克拉迪、克里特与迈锡尼三段，篇幅短，但提供了两个少见的材料：未被破译的文字系统，与镶嵌工艺早期实例。",
        "scope": "本节的重点在「工艺的高峰先于文字的可用」：卡马瑞斯陶罐与丰收者陶罐的工艺水平，与至今未破译的线形文字A并存。设计史在此遇到一个方法问题——没有可读文本的文明，只能靠器物本身立论。",
        "points": [
            "分期与地理：基克拉迪（前3000—前1600）、克里特（前3000—前1400）、迈锡尼（前1400—前1100）（L135）",
            "陶与石：卡马瑞斯陶罐（L137）、丰收者陶罐（L137）、印章雕刻（L137）",
            "金属：铜制日用品与青铜军工（L141）、克诺索斯宝剑工坊（L141）、迈锡尼镶嵌匕首（L141）",
            "文字：克里特线形文字、线形文字A（前1700—前1550）、线形文字B（前1450）（L143）",
        ],
        "note": "L137 与 L139 之间隔一段图注，句子被切断。",
    },
    {
        "slug": "ch02-s06-indus",
        "code": "ch02.S06",
        "title": "印度河流域文明",
        "title_en": "Indus Valley Civilization",
        "lines": "第2章 L145–L164",
        "lead": "以城市规划与印模两件事立节；文字未破译，社会层级所知最少。",
        "scope": "摩亨佐达罗的街道路网是全章唯一一处把「规划」作为城市整体属性来描述的段落，比单个建筑更能说明设计的前置性。印模则与苏美尔印章构成对照：形态相似，功能存疑。",
        "points": [
            "年代与范围：前2700—前1500（L147），前5000 年农耕聚落（L149）",
            "城市：哈拉帕、摩亨佐达罗、昌胡达罗（L149）、街道路网与功能分区（L149）",
            "印模：块滑石与皂石、公牛纹（L151）、功能两说（L151）",
            "其他：未破译字符 400—600 个（L157）、木轮车与牛车模型（L157）、工坊（L159）",
        ],
        "note": "本节称印度河流域「在东南亚」（L147），与地理常识不符，应为「南亚」；照录并标存疑。",
    },
    {
        "slug": "ch02-s07-china",
        "code": "ch02.S07",
        "title": "中国",
        "title_en": "China",
        "lines": "第2章 L166–L207",
        "lead": "从新石器陶器到商周青铜与文字，本节是全书对中国早期工艺最集中的叙述。",
        "scope": "本节提供两条独立的技术路径：青铜的范铸法（与欧洲失蜡法不同）与铁的早期铸造（比欧洲早约两千年）。两者都指向同一个制度条件——工坊由国家或贵族调度，原材料与工坊空间由官府提供（L197）。",
        "points": [
            "新石器：磁山、裴李岗（前7000）、仰韶（前5200—前3000）、大汶口（前4100—前2600）、龙山（前3000—前1900）（L168–L172）",
            "早期国家：二里头（前2000—前1500）、二里岗（前1600—前1400）、商（前1600—前1046）、周（前1046—前256）（L174–L186）",
            "青铜：范铸法（L178）、鼎（L184）与簋（L191）、礼器转为财富象征（L193）",
            "铁与分工：西周晚期冶铁（L195）、《考工记》六大类三十种工作（L197）",
            "文字：甲骨文（L201）、金文（L201）、大篆（L203）",
        ],
        "note": "L174 与 L176 之间，夏朝是否存在由莎拉·艾兰的质疑引出，本节未给结论；建卡时只记「存在争议」，不代作者下判断。",
    },
    {
        "slug": "ch02-s08-chinese-script",
        "code": "ch02.S08",
        "title": "中国汉字（专栏）",
        "title_en": "Chinese Characters (Feature Box)",
        "lines": "第2章 L208–L210",
        "lead": "插入在中国节与其他早期文化之间的专栏，讲语标文字的性质、字数与字体三段演变。",
        "scope": "专栏回答的是「汉字为何与楔形文字、埃及象形文字走向不同」：它保持语标（每字表一物或一语法要素），未转向音标；字体则从各地异形经小篆统一到楷书。书写工具（毛笔）与载体（木条、竹简、帛）在此被明确为设计条件。",
        "points": [
            "语标性质与前1400年的字数（2500—3000）（L210）",
            "字体三段：各地异体 → 小篆（前2世纪统一）→ 楷书（L210）",
            "工具与载体：毛笔、木条、竹简、帛（L210）",
        ],
        "note": "专栏标题 `## 中国汉字` 不带「·」，与全书节标题格式不同，属插入式专题框；本库仍按节处理，以保留其在原书中的独立标题层级。",
    },
    {
        "slug": "ch02-s09-other-cultures",
        "code": "ch02.S09",
        "title": "其他早期文化",
        "title_en": "Other Early Cultures",
        "lines": "第2章 L212–L228",
        "lead": "绳文、奥尔梅克、非洲、欧洲四组，用来补足「文明」叙事之外的技术路径。",
        "scope": "本节的方法意义大于材料意义：非洲冶铁是否独立发明、铁匠的社会地位为何与美索不达米亚相反、欧洲青铜时代的装饰语汇如何跨区传播——三处都呈现了「技术传播」与「本地创造」的证据冲突，本节不作裁决。",
        "points": [
            "亚洲与美洲：绳文（前14000—前300）（L214）、奥尔梅克（前1400）与长历法（L216）",
            "非洲：班图语扩散（L220）、冶铁起源两说（L222）、铁匠地位（L224）",
            "欧洲：英国青铜时代（前2100—前700）、埃斯勒姆宝库（L226）、斯堪的纳维亚的进口依赖（L226）、瓮棺文化（L228）",
        ],
        "note": "L216 与 L218 之间跨页断句；L226 「康沃尔（Cornwal1）」为 OCR 误识（应为 Cornwall）。",
    },
]

TOPICS = [
    {
        "slug": "ch02-s02-urban-revolution",
        "code": "ch02-s02-urban-revolution",
        "title": "城市革命：从奥贝德到城邦",
        "section": "ch02.S02",
        "lines": "第2章 L11–L28",
        "lead": "本节的第一条线索：定居社会如何变为有阶级、有法律、有职业分化的城市社会。",
        "scope": "关键判断在 L28：工匠与「负责大规模项目设计的技术专家」之间出现分化，这是设计作为独立职业的起点。此前的分工是非正式的（L11），此后才有以国王、祭司为顶端的等级结构，以及处在中间的农民、工匠与「涉及设计的其他人」。",
    },
    {
        "slug": "ch02-s02-pottery-and-machine",
        "code": "ch02-s02-pottery-and-machine",
        "title": "制陶技术：陶轮、快轮与犁",
        "section": "ch02.S02",
        "lines": "第2章 L15–L32",
        "lead": "本节的技术线索：从手工盘筑到变速轮，机械原理如何第一次进入生产过程。",
        "scope": "作者在此给出一个可与后世机器史对接的判据：工具与机器的区别在于能量是否被储存后再释放（L30）。快轮的另一个后果是产量上升、装饰下降（L32）——效率与品质的取舍在公元前四千年已经出现。",
    },
    {
        "slug": "ch02-s02-writing-seal-money",
        "code": "ch02-s02-writing-seal-money",
        "title": "文字、印章与货币",
        "section": "ch02.S02",
        "lines": "第2章 L34–L56",
        "lead": "三种符号技术，共同把实物关系抽象为可流通的记号。",
        "scope": "楔形文字源自象形、经抽象化与音韵化（L34）；印章以可辨识图案担保物件归属与官方性（L50）；货币把财富与货物分离（L54）。三者的共同点是没有一件是「审美」产物，全部由行政与商业需求驱动（L44）。",
    },
    {
        "slug": "ch02-s02-chariot-and-iron",
        "code": "ch02-s02-chariot-and-iron",
        "title": "轮车、战车与铁",
        "section": "ch02.S02",
        "lines": "第2章 L58–L70",
        "lead": "本节的技术—军事线索：运输需求如何催生轮车，战争如何催生战车与铁制武器。",
        "scope": "轮车的出现被明确归因于城邦聚合带来的运输需求（L58），不是先有发明再找用途。铁的价值同样由军事优势定义（L68），并由此分化出「精于加工铁这种硬金属」的新工匠。",
    },
    {
        "slug": "ch02-s03-shipbuilding",
        "code": "ch02-s03-shipbuilding",
        "title": "造船：从双排桨到三排桨",
        "section": "ch02.S03",
        "lines": "第2章 L76–L87",
        "lead": "全章唯一一处把「设计者」作为独立角色讨论的材料。",
        "scope": "论证分三步：船是多部件、多工种的复合产品（L80）；因此需要构想、沟通与协调三种能力（L80）；于是船舶设计者的身份介于工匠与建筑师之间（L80），并与制作单件器物的工匠分化（L87）。",
    },
    {
        "slug": "ch02-s03-alphabet",
        "code": "ch02-s03-alphabet",
        "title": "腓尼基字母与字母文字的传播",
        "section": "ch02.S03",
        "lines": "第2章 L94",
        "lead": "符号系统的极简化：从数百字符到二十余字母，以及它为何能随商人扩散。",
        "scope": "本节只给一条证据链：现存最早的腓尼基字母刻在比布鲁斯国王阿希雷姆的石棺上（前11世纪），此后经商路传遍地中海，成为希腊、罗马字母的直接来源，并间接影响阿拉伯、希伯来与可能的婆罗米字母。",
    },
    {
        "slug": "ch02-s04-egypt-state",
        "code": "ch02-s04-egypt-state",
        "title": "尼罗河国家与建造能力",
        "section": "ch02.S04",
        "lines": "第2章 L98–L104",
        "lead": "国家作为唯一的甲方：法老、官僚、粮仓与大规模工程。",
        "scope": "本节强调埃及与苏美尔的结构差异：可耕地有限、人口分散、城市是仪礼中心而非居住中心、没有城邦体制（L98）。工程能力因此集中在国家手中，建筑师与工程师设计神庙、金字塔、陵墓与方尖碑（L102）。",
    },
    {
        "slug": "ch02-s04-writing-papyrus",
        "code": "ch02-s04-writing-papyrus",
        "title": "象形文字、纸莎草与《死亡之书》",
        "section": "ch02.S04",
        "lines": "第2章 L104–L108",
        "lead": "书写材料的革命：从泥板到可卷曲的纸莎草，书因此成为可能。",
        "scope": "本节给出一个物质决定论的例子：材料变柔韧，才有了「卷轴」这一形制，才使文本与图像可以在同一表面上组合（L108）。埃及未把象形文字发展为与口语对应的书写系统，作者将此归因于对来世的重视（L104）。",
    },
    {
        "slug": "ch02-s04-furniture",
        "code": "ch02-s04-furniture",
        "title": "埃及家具与来世观念",
        "section": "ch02.S04",
        "lines": "第2章 L110–L126",
        "lead": "家具如何从日用品变成身份标志与陪葬品。",
        "scope": "本节的三件代表器物构成一条演化线：赫特弗瑞丝的四件套（L116）→ 图坦卡蒙王座的叙事性装饰（L118）→ 折叠椅的结构创新（L120）。折叠椅被作者称为「首个可折叠、便于携带的家具」，且首次把「零散空间」纳入设计（L120）。",
    },
    {
        "slug": "ch02-s05-aegean-craft",
        "code": "ch02-s05-aegean-craft",
        "title": "爱琴海的陶器、石材与金属",
        "section": "ch02.S05",
        "lines": "第2章 L135–L141",
        "lead": "工艺水平的高峰与文字的可读性不同步。",
        "scope": "卡马瑞斯陶罐的用色与抽象（L137）、丰收者陶罐的浮雕人物（L137）、迈锡尼匕首的金银铜镶嵌（L141）三件材料，共同说明爱琴海工匠已掌握多材料复合工艺；而同期文字至今不可读（L143）。",
    },
    {
        "slug": "ch02-s05-aegean-script",
        "code": "ch02-s05-aegean-script",
        "title": "线形文字A与线形文字B",
        "section": "ch02.S05",
        "lines": "第2章 L143",
        "lead": "两套音节文字的更替，以及「未破译」对设计史方法论的意义。",
        "scope": "线形文字A（前1700—前1550）至今未破译，线形文字B（前1450）已在克诺索斯与希腊大陆发现泥板。作者未说明两者的承继关系细节，本节只给年代与出土地。",
    },
    {
        "slug": "ch02-s06-indus-city",
        "code": "ch02-s06-indus-city",
        "title": "印度河的城市规划与印模",
        "section": "ch02.S06",
        "lines": "第2章 L147–L159",
        "lead": "规划作为城市整体属性，与功能存疑的印模。",
        "scope": "摩亨佐达罗的布局以街道路网确定公共建筑、设施、住宅与市场的位置（L149），这是本章唯一把「规划」写在城市尺度上的段落。印模的形态（公牛立于祭坛前）清楚，功能却有两说：宗教护身符或商品标识（L151）。",
    },
    {
        "slug": "ch02-s07-neolithic-pottery",
        "code": "ch02-s07-neolithic-pottery",
        "title": "中国新石器陶器与聚落",
        "section": "ch02.S07",
        "lines": "第2章 L168–L172",
        "lead": "三条新石器文化序列，以及陶器上的符号之争。",
        "scope": "本节的关键争议在半坡：陶器边缘的抽象符号曾被当作早期汉字例证，近来被解释为部落图腾或工匠身份标志（L170）。这条争议直接关系到「文字起源」能否前推到新石器。",
    },
    {
        "slug": "ch02-s07-bronze-ritual",
        "code": "ch02-s07-bronze-ritual",
        "title": "青铜礼器与范铸法",
        "section": "ch02.S07",
        "lines": "第2章 L174–L193",
        "lead": "中国青铜的独特技术路线，与礼器向身份象征的转变。",
        "scope": "范铸法（L178）与欧洲的失蜡法形成对照：先制母模、翻陶范、剥表皮、合范浇铸，可预制部件再与主体熔接。器型从二里头的多样到二里岗的统一（L180），再到周代簋的复合结构（L191），功能则从礼器转为财富与地位象征（L193）。",
    },
    {
        "slug": "ch02-s07-iron-and-craft",
        "code": "ch02-s07-iron-and-craft",
        "title": "冶铁、《考工记》与手工业分工",
        "section": "ch02.S07",
        "lines": "第2章 L195–L199",
        "lead": "铁如何取代石与青铜，以及第一部对手工业分工的系统记录。",
        "scope": "中国自西周晚期冶铁并直接铸造（L195），比欧洲早约两千年。《考工记》记录六大类三十种工作，并给出制度条件：原材料与工坊空间由地方政府提供，生产统一调度（L197）。这是本章唯一一份「分工清单」性质的文本。",
    },
    {
        "slug": "ch02-s07-oracle-bones",
        "code": "ch02-s07-oracle-bones",
        "title": "甲骨文、金文与大篆",
        "section": "ch02.S07",
        "lines": "第2章 L201–L203",
        "lead": "中国最早的文字证据，及其载体与书体的分化。",
        "scope": "甲骨文（前1200 前后）刻于兽骨龟甲，用于占卜；金文铸刻于青铜器，并见于钱币与印章；大篆为周代主要书写文字，后被废弃但长期用于印章（L203）。三者的差别首先是载体与制作方式，其次才是书体。",
    },
    {
        "slug": "ch02-s08-logographic-script",
        "code": "ch02-s08-logographic-script",
        "title": "语标文字与字体演变",
        "section": "ch02.S08",
        "lines": "第2章 L210",
        "lead": "专栏的核心：汉字为何停留在语标，以及字体如何被统一。",
        "scope": "专栏给出的因果链是：毛笔的笔画变化使书法成为可能（L210）；各地异体在前2世纪由秦统一为小篆，再演为楷书并沿用近两千年（L210）；载体从木条、竹简到帛，成本决定了记录长度（L210）。",
    },
    {
        "slug": "ch02-s09-bronze-periphery",
        "code": "ch02-s09-bronze-periphery",
        "title": "青铜时代的边缘：绳文、奥尔梅克与欧洲",
        "section": "ch02.S09",
        "lines": "第2章 L214–L228",
        "lead": "三个不通过「城市—文字」路径进入复杂社会的例子。",
        "scope": "绳文以绳压纹陶器立身（L214）；奥尔梅克以玉、黑曜石、磁铁矿的奢侈品与可能的文字、长历法立身（L216）；欧洲青铜时代以工具与装饰语汇立身，斯堪的纳维亚因无铜锡资源而依赖进口（L226）。三者共同削弱了「文明=城市+文字」的单线叙事。",
    },
    {
        "slug": "ch02-s09-african-iron",
        "code": "ch02-s09-african-iron",
        "title": "非洲冶铁：独立发明还是外来传播",
        "section": "ch02.S09",
        "lines": "第2章 L220–L224",
        "lead": "本节唯一一处明确的学术争议，且双方证据都被摆出。",
        "scope": "一说非洲冶铁独立发展、未受外部影响；一说技术经腓尼基人传到迦太基再沿海路传入（L222）。物质证据是尼日尔前1500 年的铜铁制品与前800 年的熔炉，两者年代不匹配，争议因此未决。铁匠的社会地位在此与美索不达米亚相反（L224）。",
    },
]


# ---------------------------------------------------------------- 渲染工具

def q(value) -> str:
    """YAML 标量安全输出：含特殊字符时加双引号。"""
    s = str(value)
    if s == "":
        return "''"
    if re.search(r"[:#\[\]{}&*!|>'\"%@`]", s) or s.strip() != s or s.startswith(("-", "?", " ")):
        return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'
    return s


TYPE_DIRS = {
    "person": "persons",
    "institution": "institutions",
    "place": "places",
    "work": "works",
    "publication": "publications",
    "term": "terms",
    "procedure": "procedures",
}


def CARD(**kw) -> dict:
    """数据分片里的卡片工厂：补默认值、由 type 推出目录。"""
    kw.setdefault("rel", [])
    kw.setdefault("rel_notes", {})
    kw.setdefault("trans", {})
    kw.setdefault("note", "")
    kw.setdefault("hint", "")
    kw.setdefault("topics", [kw["topic"]] if kw.get("topic") else [])
    kw["type_dir"] = TYPE_DIRS[kw["type"]]
    return kw


def load_cards() -> list[dict]:
    cards: list[dict] = []
    data_dir = Path(__file__).with_name("_ch02")
    for path in sorted(data_dir.glob("*.py")):
        spec = importlib.util.spec_from_file_location(path.stem, path)
        module = importlib.util.module_from_spec(spec)
        module.__dict__["CARD"] = CARD
        spec.loader.exec_module(module)
        cards.extend(getattr(module, "CARDS", []))
    return cards


def registry() -> dict[str, str]:
    """全部既有卡片的 title，用于正文里的链接文字。"""
    titles: dict[str, str] = {}
    for path in UNITS.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        match = re.match(r"^---\n(.*?)\n---", text, re.S)
        if not match:
            continue
        data = yaml.safe_load(match.group(1)) or {}
        rel = path.relative_to(UNITS).as_posix()
        if data.get("title"):
            titles[rel] = str(data["title"])
    return titles


def topic_note(card: dict) -> str:
    """topic_memberships 的 scope_note：优先显式字段，否则取核心内容/描述首句。"""
    if card.get("scope_note"):
        return str(card["scope_note"])
    raw = str(card.get("fields", {}).get("scope_note") or card.get("desc", ""))
    head = re.split(r"[。；]", raw)[0]
    return head + "。" if len(head) <= 88 else head[:86] + "……"


def frontmatter(card: dict, titles: dict[str, str]) -> str:
    lines = ["---"]
    lines.append(f"title: {q(card['title'])}")
    lines.append(f"name_en: {q(card['en'])}")
    for key in ("name_original", "language_original", "title_original", "title_original_language",
                "name_original_language", "term_original", "term_zh", "title_zh",
                "academic_translation_status"):
        if key in card.get("trans", {}):
            lines.append(f"{key}: {q(card['trans'][key])}")
    lines.append(f"type: {card['type']}")
    lines.append("primary_domain: world-design-history")
    lines.append("secondary_domains: []")
    lines.append(f"primary_chapter: {CH}")
    lines.append("secondary_chapters: []")
    lines.append(f"primary_section: {card['sec']}")
    lines.append("secondary_sections: []")
    lines.append(f"role_in_section: {card['role']}")
    lines.append("topic_memberships:")
    for topic in card["topics"]:
        lines.append(f"  - topic: topics/{topic}.md")
        lines.append(f"    role: {card['role']}")
        lines.append("    primary: true")
        lines.append(f"    scope_note: {q(topic_note(card))}")
    hint = card.get("hint") or f"本章只记其与本节相关的部分，未追踪其跨章演变。"
    lines.append(f"hierarchy_scope_note: {q(card['sec'] + ' 提供主导航；' + hint)}")
    lines.append(f"sub_type: {card['sub_type']}")
    lines.append("tags: [" + ", ".join(card["tags"]) + "]")
    loc = card["loc"]
    lines.extend([
        "sources:",
        f"  - doc_id: {DOC_ID}",
        f"    source_file: {SRC_REL}",
        f"    location: {q('第2章 ' + loc)}",
        "    evidence_ref:",
        f"      doc_id: {DOC_ID}",
        f"      source_file: {SRC_REL}",
        f"      location: {q('第2章 ' + loc)}",
        f"created: {TODAY}",
        f"updated: {TODAY}",
        "confidence: medium",
        "consensus: tentative",
        "source_count: 1",
        f"last_verified: {TODAY}",
        f"review_due: {REVIEW_DUE}",
        "version: 1",
        "evidence_status: source_backed",
        "verification_level: L0",
    ])
    relations = card.get("rel") or []
    if not relations:
        lines.append("relations: []")
    else:
        lines.append("relations:")
        for target, rtype, evidence, loc2 in relations:
            lines.append(f"  - target: {target}")
            lines.append(f"    relation_type: {rtype}")
            lines.append(f"    evidence: {q(evidence)}")
            lines.append("    evidence_ref:")
            lines.append(f"      doc_id: {DOC_ID}")
            lines.append(f"      source_file: {SRC_REL}")
            lines.append(f"      location: {q('第2章 ' + loc2)}")
            lines.append("    confidence: medium")
            lines.append("    relation_source: explicit")
            lines.append("    review_status: evidence_backed_relation")
    lines.append("---")
    return "\n".join(lines)


def body(card: dict, titles: dict[str, str]) -> list[str]:
    out = ["", "## 描述", "", card["desc"], "", "## 核心内容", ""]
    for key, value in card["fields"].items():
        if isinstance(value, list):
            if not value:
                out.append(f"- **{key}**: 本章未载")
            else:
                out.append(f"- **{key}**:")
                out.extend(f"  - {item}" for item in value)
        else:
            out.append(f"- **{key}**: {value}")
    out.extend(["", "## 在层级体系中的位置", "",
                "- primary_domain: world-design-history",
                f"- primary_chapter: {CH}",
                f"- primary_section: {card['sec']}",
                f"- topic_memberships: {', '.join(card['topics'])}（{card['role']}）",
                f"- role_in_section: {card['role']}"])
    out.extend(["", "## 相关知识元", ""])
    own_dir = card["type_dir"]
    for target, rtype, _evidence, _loc in card.get("rel") or []:
        title = titles.get(target, target)
        rel = "../" + target if target.split("/")[0] != own_dir else target.split("/")[1]
        out.append(f"- [{title}]({rel}) — {card['rel_notes'].get(target, rtype)}")
    if not card.get("rel"):
        out.append("- 本章未建立显式关系。")
    out.extend(["", "## 验证状态", "",
                "- **证据状态**: source_backed",
                "- **验证层级**: L0（仅本章主文本）"])
    if card.get("note"):
        out.append(f"- **存疑／待补**: {card['note']}")
    else:
        out.append("- **待补**: 本章未载的生成年代、尺寸、收藏等，均未外补。")
    out.append("")
    return out


def write_cards(cards: list[dict], titles: dict[str, str], source: str) -> list[str]:
    warnings: list[str] = []
    planned = {f"{c['type_dir']}/{c['slug']}.md" for c in cards}
    for card in cards:
        rel = f"{card['type_dir']}/{card['slug']}.md"
        path = UNITS / rel
        text = "\n".join([frontmatter(card, titles)] + body(card, titles))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        for target, _t, evidence, _l in card.get("rel") or []:
            if target not in titles and target not in planned:
                warnings.append(f"{rel}: 关系目标不存在 {target}")
            flat = re.sub(r"\s+", "", evidence)
            if flat and flat not in re.sub(r"\s+", "", source):
                warnings.append(f"{rel}: 引证未在底本中检出 → {evidence[:40]}")
    return warnings


def write_structure(titles: dict[str, str]) -> None:
    chapter_path = STRUCT / "chapters" / CHAPTER["file"]
    chapter_path.parent.mkdir(parents=True, exist_ok=True)
    head = [
        "---",
        "node_type: chapter",
        f"chapter_code: {CHAPTER['code']}",
        f"title: {q(CHAPTER['title'])}",
        f"title_en: {q(CHAPTER['title_en'])}",
        "primary_domain: world-design-history",
        f"book_order: {CHAPTER['book_order']}",
        f"period: {q(CHAPTER['period'])}",
        "status: active",
        f"scope_note: {q(CHAPTER['scope_note'])}",
        f"source_chapter: {q(CHAPTER['source_chapter'])}",
        f"created: {TODAY}",
        f"updated: {TODAY}",
        "---",
        "",
        f"# {CHAPTER['title']}（{CHAPTER['code']}）",
        "",
        f"Level 2 Chapter，全书 37 章中的第 {CHAPTER['book_order']} 章。依据 `{SRC_REL}`（272 行，MinerU 解析稿）。",
        "",
        CHAPTER["body"],
    ]
    chapter_path.write_text("\n".join(head), encoding="utf-8", newline="\n")

    for section in SECTIONS:
        path = STRUCT / "sections" / f"{section['slug']}.md"
        out = [
            "---",
            "node_type: section",
            f"section_code: {section['code']}",
            f"title: {q(section['title'])}",
            f"title_en: {q(section['title_en'])}",
            "primary_domain: world-design-history",
            f"primary_chapter: {CH}",
            "status: active",
            f"source_chapter: {q(section['lines'])}",
            f"created: {TODAY}",
            f"updated: {TODAY}",
            "---",
            "",
            f"# {section['title']}（{section['code']}）",
            "",
            f"Level 3 Section。{section['lead']}",
            "",
            "## 研究边界",
            "",
            section["scope"],
            "",
            "## 内部结构",
            "",
        ]
        out.extend(f"{index}. {point}" for index, point in enumerate(section["points"], 1))
        out.extend(["", "## 抽卡说明", "", section["note"], ""])
        path.write_text("\n".join(out), encoding="utf-8", newline="\n")

    for topic in TOPICS:
        path = STRUCT / "topics" / f"{topic['slug']}.md"
        out = [
            "---",
            "node_type: topic",
            f"topic_code: {topic['code']}",
            f"title: {q(topic['title'])}",
            "primary_domain: world-design-history",
            f"primary_chapter: {CH}",
            f"parent_section: {topic['section']}",
            "secondary_themes: []",
            "status: active",
            f"source_chapter: {q(topic['lines'])}",
            f"created: {TODAY}",
            f"updated: {TODAY}",
            "---",
            "",
            f"# {topic['title']}（{topic['code']}）",
            "",
            f"Level 4 Topic。{topic['lead']}",
            "",
            "## 研究边界",
            "",
            topic["scope"],
            "",
        ]
        path.write_text("\n".join(out), encoding="utf-8", newline="\n")


def inject_links() -> None:
    """把本批卡片按节点回填为显式链接（幂等：整段替换）。"""
    by_section: dict[str, list[tuple[str, str]]] = {}
    by_topic: dict[str, list[tuple[str, str]]] = {}
    for path in sorted(UNITS.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        match = re.match(r"^---\n(.*?)\n---", text, re.S)
        if not match:
            continue
        data = yaml.safe_load(match.group(1)) or {}
        section = str(data.get("primary_section") or "")
        if not section.startswith("ch02."):
            continue
        rel = "units/" + path.relative_to(UNITS).as_posix()
        title = str(data.get("title") or path.stem)
        by_section.setdefault(section, []).append((title, rel))
        for membership in data.get("topic_memberships") or []:
            topic = Path(str(membership.get("topic") or "")).stem
            by_topic.setdefault(topic, []).append((title, rel))

    for path in sorted((STRUCT / "sections").glob("ch02-*.md")):
        text = path.read_text(encoding="utf-8")
        code = (yaml.safe_load(re.match(r"^---\n(.*?)\n---", text, re.S).group(1)) or {}).get("section_code")
        items = by_section.get(str(code), [])
        entries = "\n".join(f"- [{title}](../../{rel})" for title, rel in items) or "本节暂无 KU。"
        block = "\n## KU 材料（显式链接）\n\n" + entries + "\n"
        text = re.sub(r"\n## KU 材料.*$", "", text, flags=re.S).rstrip("\n") + "\n" + block
        path.write_text(text, encoding="utf-8", newline="\n")

    for path in sorted((STRUCT / "topics").glob("ch02-*.md")):
        text = path.read_text(encoding="utf-8")
        code = (yaml.safe_load(re.match(r"^---\n(.*?)\n---", text, re.S).group(1)) or {}).get("topic_code")
        items = by_topic.get(str(code), [])
        entries = "\n".join(f"- [{title}](../../{rel})" for title, rel in items) or "本专题暂无 KU。"
        block = "\n## KU 材料（显式链接）\n\n" + entries + "\n"
        text = re.sub(r"\n## KU 材料.*$", "", text, flags=re.S).rstrip("\n") + "\n" + block
        path.write_text(text, encoding="utf-8", newline="\n")


def main() -> int:
    source = SRC.read_text(encoding="utf-8")
    cards = load_cards()
    slugs = [(c["type_dir"], c["slug"]) for c in cards]
    dup = {s for s in slugs if slugs.count(s) > 1}
    titles = registry()
    write_structure(titles)
    planned_titles = {f"{c['type_dir']}/{c['slug']}.md": c["title"] for c in cards}
    titles.update(planned_titles)
    warnings = write_cards(cards, titles, source)
    inject_links()
    for w in warnings:
        print("WARN", w)
    if dup:
        print("DUP", dup)
    counts: dict[str, int] = {}
    for card in cards:
        counts[card["type_dir"]] = counts.get(card["type_dir"], 0) + 1
    print(f"cards={len(cards)} {counts}")
    print(f"sections={len(SECTIONS)} topics={len(TOPICS)} warnings={len(warnings)}")
    return 1 if dup else 0


if __name__ == "__main__":
    sys.exit(main())
