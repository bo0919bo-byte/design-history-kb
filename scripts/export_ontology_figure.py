#!/usr/bin/env python3
"""Render the ontology (TBox) layer as a single figure.

Nodes are *classes* (8 KU types), edges are *relation types* aggregated by
(source_type, relation_type, target_type). Counts come from the authoritative
relation index, explicit relations only.

Requires Pillow. Run: python scripts/export_ontology_figure.py
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parents[1]
OUT = BASE / "05-outputs" / "exports" / "fig-00-ontology-structure.png"

FONT_REG = "C:/Windows/Fonts/msyh.ttc"
FONT_BOLD = "C:/Windows/Fonts/msyhbd.ttc"

INK = "#1E293B"
MUTED = "#64748B"
BG = "#FFFFFF"
PANEL = "#F8FAFC"

TYPE_COLORS = {
    "person": "#3B82F6",
    "institution": "#8B5CF6",
    "place": "#06B6D4",
    "work": "#F59E0B",
    "publication": "#6366F1",
    "term": "#10B981",
    "procedure": "#EC4899",
    "event": "#EF4444",
}
TYPE_ZH = {
    "person": "人物",
    "institution": "机构",
    "place": "地点",
    "work": "作品",
    "publication": "出版物",
    "term": "术语",
    "procedure": "工序",
    "event": "事件",
}

# 卡片数 / 在用 sub_type 种数
TYPES = [
    ("person", 48, 8),
    ("term", 23, 4),
    ("publication", 18, 5),
    ("institution", 15, 3),
    ("place", 11, 1),
    ("procedure", 10, 2),
    ("work", 10, 8),
    ("event", 9, 3),
]

# 78 条显式关系聚合后的 26 种连接模式
EDGES = {
    ("person", "person"): [("associated_person", 10), ("influenced_by", 1)],
    ("person", "institution"): [("associated_institution", 4)],
    ("person", "publication"): [("challenges_claim", 2)],
    ("person", "event"): [("associated_event", 1)],
    ("person", "procedure"): [("influenced_by", 1)],
    ("publication", "person"): [("authored_by", 7), ("contributed_by", 5), ("published_by", 4)],
    ("publication", "institution"): [("published_by", 2)],
    ("institution", "place"): [("located_at", 7)],
    ("institution", "person"): [("operated_by", 4), ("contributed_by", 1)],
    ("institution", "procedure"): [("uses_procedure", 1)],
    ("work", "person"): [("created_by", 6), ("commissioned_by", 1)],
    ("work", "procedure"): [("uses_procedure", 3)],
    ("work", "institution"): [("commissioned_by", 2)],
    ("term", "publication"): [("exemplified_by", 4)],
    ("term", "person"): [("contributed_by", 2), ("created_by", 1)],
    ("term", "work"): [("exemplified_by", 1)],
    ("procedure", "procedure"): [("derived_from", 2)],
    ("procedure", "person"): [("associated_person", 1)],
    ("event", "person"): [("associated_person", 2)],
    ("event", "institution"): [("associated_institution", 2)],
    ("event", "place"): [("occurred_at", 1)],
}


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)


def tint(hex_color: str, amount: float = 0.10) -> str:
    c = hex_color.lstrip("#")
    r, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    mix = lambda v: round(255 - (255 - v) * amount)
    return f"#{mix(r):02X}{mix(g):02X}{mix(b):02X}"


W, H = 1700, 1560
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---------- 标题 ----------
d.text((70, 44), "图 1　知识图谱本体结构", font=font(48, True), fill=INK)
d.text((72, 112), "第 6 章切片（1200—1750）｜TBox 层：节点为知识元类别，连线为受控关系类别",
       font=font(24), fill=MUTED)
d.text((72, 150), "144 张卡 · 8 类知识元 · 34 种在用子类 · 68 类受控关系（另 6 类通用）· 27 个结构节点",
       font=font(21), fill="#94A3B8")
d.line([(70, 190), (W - 70, 190)], fill="#E2E8F0", width=2)

# ---------- ① 实体层 ----------
d.text((70, 210), "① 实体层：八类知识元", font=font(25, True), fill=INK)
d.text((420, 215), "框内为「卡片数 ／ 在用子类数」；子类数少说明该类尚未细分（地点最弱）",
       font=font(19), fill=MUTED)

BOX_W, BOX_H, GAP = 386, 96, 22
cols = 4
x0, y0 = 70, 252
for i, (t, n, subs) in enumerate(TYPES):
    cx = x0 + (i % cols) * (BOX_W + GAP)
    cy = y0 + (i // cols) * (BOX_H + 18)
    color = TYPE_COLORS[t]
    d.rounded_rectangle([cx, cy, cx + BOX_W, cy + BOX_H], radius=12,
                        fill=tint(color, 0.09), outline=tint(color, 0.42), width=2)
    d.rounded_rectangle([cx, cy, cx + 6, cy + BOX_H], radius=3, fill=color)
    d.text((cx + 24, cy + 14), TYPE_ZH[t], font=font(25, True), fill=color)
    d.text((cx + 24 + d.textlength(TYPE_ZH[t], font=font(25, True)) + 10, cy + 21),
           t, font=font(16), fill="#94A3B8")
    d.text((cx + 24, cy + 54), f"{n} 张", font=font(27, True), fill=INK)
    d.text((cx + 24 + d.textlength(f"{n} 张", font=font(27, True)) + 12, cy + 60),
           f"／{subs} 种子类", font=font(18), fill=MUTED)

# ---------- ② 关系层：连接矩阵 ----------
sec2_y = y0 + 2 * (BOX_H + 18) + 30
d.text((70, sec2_y), "② 关系层：26 种连接模式", font=font(25, True), fill=INK)
d.text((480, sec2_y + 6), "78 条显式关系落到 16 种关系类型；行＝源类，列＝目标类，格内「关系类型 条数」",
       font=font(19), fill=MUTED)

ML, MT = 186, sec2_y + 86
CW, CH = 188, 82
order = [t for t, _, _ in TYPES]

for j, t in enumerate(order):
    cx = ML + j * CW
    label = TYPE_ZH[t]
    d.text((cx + CW / 2 - d.textlength(label, font=font(17, True)) / 2, MT - 34),
           label, font=font(17, True), fill=TYPE_COLORS[t])

for i, t in enumerate(order):
    ry = MT + i * CH
    d.text((ML - 18 - d.textlength(TYPE_ZH[t], font=font(19, True)), ry + CH / 2 - 14),
           TYPE_ZH[t], font=font(19, True), fill=TYPE_COLORS[t])
    for j, t2 in enumerate(order):
        cx = ML + j * CW
        rels = EDGES.get((t, t2))
        box = [cx + 4, ry + 4, cx + CW - 4, ry + CH - 4]
        if rels:
            d.rounded_rectangle(box, radius=8, fill="#FFFFFF",
                                outline=tint(TYPE_COLORS[t], 0.34), width=2)
            step = 20 if len(rels) > 2 else 24
            top = ry + (10 if len(rels) > 2 else 18)
            for k, (rel, cnt) in enumerate(rels[:3]):
                fs = 13
                d.text((cx + 10, top + k * step), rel, font=font(fs, True), fill=INK)
                d.text((cx + CW - 15 - d.textlength(str(cnt), font=font(fs, True)), top + k * step),
                       str(cnt), font=font(fs, True), fill=TYPE_COLORS[t])
        else:
            d.rounded_rectangle(box, radius=8, fill=PANEL)

mat_bottom = MT + len(order) * CH
d.text((ML, mat_bottom + 10), "空白格＝本切片中该类对未出现显式关系，不表示本体禁止；对角线为同类内部关系",
       font=font(18), fill="#94A3B8")

# ---------- ③ 约束层 ----------
sec3_y = mat_bottom + 50
d.line([(70, sec3_y), (W - 70, sec3_y)], fill="#E2E8F0", width=2)
d.text((70, sec3_y + 14), "③ 约束层：受控值与证据档", font=font(25, True), fill=INK)

rows = [
    ("关系来源 relation_source", "explicit（78）｜inferred_by_rule（346）"),
    ("复核状态 review_status", "evidence_backed_relation｜needs_evidence｜weak_inference｜conflict"),
    ("置信度 confidence", "high｜medium｜low（本切片 144 卡全为 medium）"),
    ("验证级别 verification_level", "L0＝本地一手源逐行核对，144 ／ 144"),
]
ry = sec3_y + 56
for label, val in rows:
    d.text((72, ry), label, font=font(19, True), fill=MUTED)
    d.text((470, ry), val, font=font(19), fill=INK)
    ry += 34

d.text((72, H - 40), "数据来源：relation-index.yml（424 条关系）｜矩阵仅计 78 条 explicit，不含派生反向",
       font=font(18), fill="#94A3B8")

OUT.parent.mkdir(parents=True, exist_ok=True)
img.save(OUT, "PNG", dpi=(220, 220))
print(f"written {OUT} {img.size}")
