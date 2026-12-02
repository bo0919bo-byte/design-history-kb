#!/usr/bin/env python3
"""Render three representative sub-graphs as high-resolution PNG figures.

Data source: 05-outputs/knowledge-graph-data.json (built from the authoritative
relation index). Only explicit relations are drawn, and every pair is drawn once
in its semantic direction (the inverse side is derived, not authored).

Requires Pillow. Chinese labels use Microsoft YaHei.
Run: python scripts/export_subgraph_figures.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "05-outputs" / "knowledge-graph-data.json"
OUT_DIR = BASE / "05-outputs" / "exports"

FONT_REG = "C:/Windows/Fonts/msyh.ttc"
FONT_BOLD = "C:/Windows/Fonts/msyhbd.ttc"

INK = "#1E293B"
MUTED = "#64748B"
LINE = "#94A3B8"
BG = "#FFFFFF"

BOX_W = 400
BOX_H = 136
RADIUS = 16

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

FIGURES = [
    {
        "file": "fig-01-printing-chain.png",
        "title": "图 1　印刷术的技术来源与两个印刷中心",
        "note": "箭头方向即关系中记录的方向；反向往来由程序派生，不重复绘制",
        "size": (2200, 1420),
        "nodes": [
            ("procedures:movable-type-printing", 110, 190),
            ("procedures:woodcut-printing", 110, 560),
            ("persons:johann-gutenberg", 110, 930),
            ("institutions:koberger-printing-house", 640, 190),
            ("publications:gutenberg-bible-1455", 640, 930),
            ("persons:anton-koberger", 1170, 930),
            ("publications:nuremberg-chronicle-1493", 1700, 190),
            ("persons:michael-wohlgemut", 1170, 560),
            ("persons:aldus-manutius", 640, 1120),
            ("publications:hypnerotomachia-poliphili-1499", 1170, 1120),
            ("terms:roman-type", 1700, 1120),
        ],
        "edges": [
            ("procedures:woodcut-printing", "procedures:movable-type-printing", "衍生"),
            ("procedures:woodcut-printing", "persons:johann-gutenberg", "影响"),
            ("persons:johann-gutenberg", "publications:gutenberg-bible-1455", "刊行"),
            ("institutions:koberger-printing-house", "publications:nuremberg-chronicle-1493", "刊行"),
            ("persons:michael-wohlgemut", "publications:nuremberg-chronicle-1493", "插图"),
            ("persons:anton-koberger", "persons:michael-wohlgemut", "同行"),
            ("persons:aldus-manutius", "publications:hypnerotomachia-poliphili-1499", "刊行"),
            ("publications:hypnerotomachia-poliphili-1499", "terms:roman-type", "例证"),
        ],
    },
    {
        "file": "fig-02-medici-commission.png",
        "title": "图 2　美第奇家族的委托网络",
        "note": "一个委托方、两件受委托作品、一处工坊落点",
        "size": (2200, 1080),
        "nodes": [
            ("persons:andrea-del-verrocchio", 110, 190),
            ("institutions:medici-family", 640, 190),
            ("persons:gherardo-di-giovanni", 1170, 190),
            ("works:verrocchio-bronze-lamp-1468", 110, 640),
            ("works:psalter-hymnal-1480", 1170, 640),
            ("institutions:verrocchio-workshop", 1700, 640),
            ("places:florence", 1700, 190),
        ],
        "edges": [
            ("institutions:medici-family", "works:verrocchio-bronze-lamp-1468", "委托"),
            ("institutions:medici-family", "works:psalter-hymnal-1480", "委托"),
            ("persons:andrea-del-verrocchio", "works:verrocchio-bronze-lamp-1468", "制作"),
            ("persons:andrea-del-verrocchio", "institutions:verrocchio-workshop", "主持", 0.66),
            ("institutions:verrocchio-workshop", "places:florence", "位于"),
            ("persons:gherardo-di-giovanni", "works:psalter-hymnal-1480", "绘制"),
        ],
    },
    {
        "file": "fig-03-ottoman-workshops.png",
        "title": "图 3　奥斯曼宫廷的三条技艺线",
        "note": "书法、制陶、铸炮各自独立成链，由工序与例证关系挂接",
        "size": (2400, 1320),
        "nodes": [
            ("terms:tughra", 110, 190),
            ("works:suleiman-tughra-16th-century", 700, 190),
            ("terms:saz-style", 1290, 190),
            ("persons:sah-kulu", 1880, 190),
            ("procedures:iznik-tilemaking", 110, 640),
            ("works:iznik-bowl-16th-century", 700, 640),
            ("procedures:cannon-casting", 110, 1010),
            ("works:great-turkish-bombard-1453", 700, 1010),
            ("persons:orban", 1290, 1010),
        ],
        "edges": [
            ("terms:tughra", "works:suleiman-tughra-16th-century", "例证"),
            ("persons:sah-kulu", "terms:saz-style", "创立"),
            ("works:iznik-bowl-16th-century", "procedures:iznik-tilemaking", "采用工序"),
            ("works:great-turkish-bombard-1453", "procedures:cannon-casting", "采用工序"),
            ("persons:orban", "works:great-turkish-bombard-1453", "铸造"),
        ],
    },
]


def load_nodes() -> dict[str, dict]:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    return {node["id"]: node for node in data["nodes"]}


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)


def display_title(title: str) -> str:
    """Drop the parenthetical foreign name so the box stays single-language.

    Only parentheticals containing Latin letters are removed; year ranges such as
    「（1468—1469）」 are kept because they carry dating evidence.
    """
    return re.sub(r"\s*[（(][^）)]*[A-Za-z][^）)]*[）)]", "", title).strip()


def wrap_title(text: str, draw: ImageDraw.ImageDraw, max_width: int) -> list[str]:
    """Split a title into at most two lines, preferring the parenthesis boundary."""
    if draw.textlength(text, font=font(30, True)) <= max_width:
        return [text]
    for mark in ("（", "("):
        if mark in text:
            head, _, tail = text.partition(mark)
            tail = mark + tail
            if head and draw.textlength(tail, font=font(30, True)) <= max_width:
                return [head, tail]
    mid = len(text) // 2
    return [text[:mid], text[mid:]]


def boundary_point(cx: float, cy: float, tx: float, ty: float, pad: float = 0) -> tuple[float, float]:
    """Intersection of the segment center->target with the node rectangle."""
    dx, dy = tx - cx, ty - cy
    if dx == 0 and dy == 0:
        return cx, cy
    half_w, half_h = BOX_W / 2 + pad, BOX_H / 2 + pad
    scale_x = half_w / abs(dx) if dx else float("inf")
    scale_y = half_h / abs(dy) if dy else float("inf")
    scale = min(scale_x, scale_y)
    return cx + dx * scale, cy + dy * scale


def draw_arrow(
    draw: ImageDraw.ImageDraw,
    a: tuple[float, float],
    b: tuple[float, float],
    label: str,
    t: float = 0.5,
) -> None:
    ax, ay = a
    bx, by = b
    sx, sy = boundary_point(ax, ay, bx, by, pad=4)
    ex, ey = boundary_point(bx, by, ax, ay, pad=18)

    draw.line([(sx, sy), (ex, ey)], fill=LINE, width=3)

    import math

    angle = math.atan2(ey - sy, ex - sx)
    head = 15
    left = (ex - head * math.cos(angle - 0.42), ey - head * math.sin(angle - 0.42))
    right = (ex - head * math.cos(angle + 0.42), ey - head * math.sin(angle + 0.42))
    draw.polygon([(ex, ey), left, right], fill=LINE)

    if not label:
        return
    mx, my = sx + (ex - sx) * t, sy + (ey - sy) * t
    f = font(21)
    tw = draw.textlength(label, font=f)
    box = [mx - tw / 2 - 9, my - 16, mx + tw / 2 + 9, my + 16]
    draw.rounded_rectangle(box, radius=9, fill="#FFFFFF", outline="#E2E8F0", width=1)
    draw.text((mx - tw / 2, my - 13), label, font=f, fill="#475569")


def draw_node(draw: ImageDraw.ImageDraw, node: dict, x: int, y: int) -> None:
    color = TYPE_COLORS.get(node["type"], "#94A3B8")
    draw.rounded_rectangle(
        [x, y, x + BOX_W, y + BOX_H], radius=RADIUS, fill="#FFFFFF", outline=color, width=3
    )
    draw.rounded_rectangle([x, y, x + 10, y + BOX_H], radius=5, fill=color)

    draw.text((x + 30, y + 16), TYPE_ZH.get(node["type"], node["type"]), font=font(19), fill=color)

    lines = wrap_title(display_title(node["title"]), draw, BOX_W - 56)
    for index, line in enumerate(lines[:2]):
        draw.text((x + 30, y + 46 + index * 38), line, font=font(29, True), fill=INK)


def render(spec: dict, nodes: dict[str, dict]) -> Path:
    width, height = spec["size"]
    image = Image.new("RGB", (width, height), BG)
    draw = ImageDraw.Draw(image)

    draw.text((90, 52), spec["title"], font=font(46, True), fill=INK)
    subtitle = "%d 个知识元、%d 条显式关系" % (len(spec["nodes"]), len(spec["edges"]))
    draw.text((92, 118), f"{subtitle}；{spec['note']}", font=font(23), fill=MUTED)

    positions: dict[str, tuple[int, int]] = {}
    for node_id, x, y in spec["nodes"]:
        if node_id not in nodes:
            raise KeyError(f"unknown node id: {node_id}")
        positions[node_id] = (x, y)

    for edge in spec["edges"]:
        source, target, label = edge[0], edge[1], edge[2]
        t = edge[3] if len(edge) > 3 else 0.5
        ax, ay = positions[source]
        bx, by = positions[target]
        draw_arrow(
            draw,
            (ax + BOX_W / 2, ay + BOX_H / 2),
            (bx + BOX_W / 2, by + BOX_H / 2),
            label,
            t,
        )

    for node_id, x, y in spec["nodes"]:
        draw_node(draw, nodes[node_id], x, y)

    legend_x = 90
    legend_y = height - 78
    draw.text((legend_x, legend_y + 2), "类型", font=font(20, True), fill=MUTED)
    legend_x += 62
    for unit_type in ("person", "institution", "place", "work", "publication", "term", "procedure"):
        color = TYPE_COLORS[unit_type]
        draw.rounded_rectangle([legend_x, legend_y + 4, legend_x + 22, legend_y + 26], radius=5, fill=color)
        draw.text((legend_x + 30, legend_y + 3), TYPE_ZH[unit_type], font=font(20), fill=MUTED)
        legend_x += 118

    draw.text(
        (width - 96 - draw.textlength("数据来源：relation-index.yml｜仅显式关系", font=font(19)), legend_y + 4),
        "数据来源：relation-index.yml｜仅显式关系",
        font=font(19),
        fill="#94A3B8",
    )

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / spec["file"]
    image.save(path, "PNG", dpi=(220, 220))
    return path


def main() -> None:
    nodes = load_nodes()
    for spec in FIGURES:
        path = render(spec, nodes)
        print(f"wrote {path.relative_to(BASE).as_posix()}")


if __name__ == "__main__":
    main()
