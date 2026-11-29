#!/usr/bin/env python3
"""Export a static SVG snapshot of the knowledge graph (column layout).

Reads 05-outputs/knowledge-graph-data.json and writes
05-outputs/exports/knowledge-graph-snapshot.svg.

Layout is deterministic by type: eight vertical columns, nodes ranked by
degree. Only explicit (human-adjudicated) relations are drawn; the derived
reverse edges are omitted because drawing both directions doubles the ink
without adding information.
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "05-outputs" / "knowledge-graph-data.json"
OUT = BASE / "05-outputs" / "exports" / "knowledge-graph-snapshot.svg"

W = 2320
TOP = 244
BOTTOM = 74
LEFT = 56
COL_W = 276

# 列顺序按语义邻近性排：术语—人—出版物—作品—工序—机构—地点—事件
COLUMNS = [
    ("terms", "术语", "term"),
    ("persons", "人物", "person"),
    ("publications", "出版物", "publication"),
    ("works", "作品", "work"),
    ("procedures", "工序", "procedure"),
    ("institutions", "机构", "institution"),
    ("places", "地点", "place"),
    ("events", "事件", "event"),
]
FALLBACK_COLOR = "#64748b"


def short_title(node: dict) -> str:
    title = str(node.get("title") or node.get("name_en") or node.get("id") or "")
    for cut in ("（", "("):
        idx = title.find(cut)
        if idx > 0:
            title = title[:idx]
    return title.strip()


def escape(text: str) -> str:
    return (text.replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def clip(text: str, limit: int) -> str:
    return text if len(text) <= limit else text[: limit - 1] + "…"


def main() -> int:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    nodes = data["nodes"]
    links = data.get("links") or []
    by_id = {str(n["id"]): n for n in nodes}

    explicit = [e for e in links if e.get("relation_source") == "explicit"]
    reverse = [e for e in links if e.get("relation_source") != "explicit"]

    degree = Counter()
    for e in explicit:
        degree[str(e["source"])] += 1
        degree[str(e["target"])] += 1
    undirected = Counter()
    for e in links:
        undirected[str(e["source"])] += 1
        undirected[str(e["target"])] += 1
    isolated = sum(1 for n in nodes if undirected[str(n["id"])] == 0)

    # 按类型分列
    cols: list[tuple[str, str, list[dict]]] = []
    for slug, zh, typ in COLUMNS:
        group = [n for n in nodes if str(n.get("type")) == typ]
        group.sort(key=lambda n: (-undirected[str(n["id"])], short_title(n)))
        cols.append((zh, slug, group))

    max_len = max(len(g) for _, _, g in cols)
    avail = 1500 - TOP - BOTTOM
    row_h = min(38.0, avail / max(max_len, 1))
    H = int(TOP + row_h * max_len + BOTTOM)

    pos: dict[str, tuple[float, float]] = {}
    col_x: dict[str, float] = {}
    for ci, (zh, slug, group) in enumerate(cols):
        x = LEFT + ci * COL_W + 26
        col_x[slug] = x
        block = row_h * len(group)
        y0 = TOP + (avail - block) / 2 + row_h / 2
        for i, node in enumerate(group):
            pos[str(node["id"])] = (x, y0 + i * row_h)

    COL_W_INDEX: dict[str, int] = {}
    for ci, (_, slug, group) in enumerate(cols):
        for node in group:
            COL_W_INDEX[str(node["id"])] = ci

    color_of: dict[str, str] = {}
    for n in nodes:
        color_of.setdefault(str(n.get("type")), str(n.get("color") or FALLBACK_COLOR))
    type_of = {str(n["id"]): str(n.get("type")) for n in nodes}

    out: list[str] = []
    add = out.append
    add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" font-family="Microsoft YaHei, PingFang SC, Hiragino Sans GB, sans-serif">')
    add("<defs>")
    add('<marker id="arw" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5.5" '
        'markerHeight="5.5" orient="auto-start-reverse">'
        '<path d="M 0 0 L 10 5 L 0 10 z" fill="#94a3b8"/></marker>')
    add("</defs>")
    add("<title>世界设计史 第6章 知识图谱</title>")
    add(f'<rect width="{W}" height="{H}" fill="#fcfcfd"/>')

    # 标题
    add(f'<text x="{LEFT}" y="66" font-size="36" font-weight="700" fill="#0f172a">'
        "世界设计史 · 第 6 章 知识图谱</text>")
    add(f'<text x="{LEFT}" y="102" font-size="17" fill="#64748b">'
        "欧洲文艺复兴与奥斯曼帝国（1200—1750）</text>")
    add(f'<text x="{LEFT}" y="134" font-size="14" fill="#94a3b8">'
        f"{len(nodes)} 个知识元　·　{len(explicit)} 条人工裁决关系（图中实线，箭头方向为源→靶）"
        f"　·　另有 {len(reverse)} 条派生反向边未绘制　·　{len({e.get('relation_type') for e in links})} 种关系类型"
        f"　·　{isolated} 个知识元无语义边（空心圈）</text>")

    # 列标题与基线
    legend_x = LEFT
    for ci, (zh, slug, group) in enumerate(cols):
        x = col_x[slug]
        add(f'<line x1="{x - 16}" y1="{TOP - 48}" x2="{x - 16}" y2="{H - 46}" '
            'stroke="#eef2f7" stroke-width="1"/>')
        add(f'<circle cx="{x - 5}" cy="{TOP - 86}" r="5.5" fill="{color_of.get(slug, FALLBACK_COLOR)}"/>')
        add(f'<text x="{x + 6}" y="{TOP - 81}" font-size="15" font-weight="600" fill="#334155">'
            f'{zh} {len(group)}</text>')

    # 列顶部说明线
    add(f'<line x1="{LEFT - 16}" y1="{TOP - 48}" x2="{W - LEFT + 10}" y2="{TOP - 48}" '
        'stroke="#e2e8f0" stroke-width="1"/>')

    # 边（只画显式）
    same_col = 0
    for e in sorted(explicit, key=lambda x: (x.get("relation_type") or "")):
        s, t = str(e["source"]), str(e["target"])
        if s not in pos or t not in pos or s == t:
            continue
        x1, y1 = pos[s]
        x2, y2 = pos[t]
        if abs(x1 - x2) < 1:
            same_col += 1          # 同列关系在列布局中无法用位置表达，省略
            continue
        span = abs(COL_W_INDEX[s] - COL_W_INDEX[t])
        opacity = 0.46 if span <= 2 else (0.3 if span <= 4 else 0.2)
        add(f'<g stroke="#9aa8bd" stroke-width="1.0" fill="none" opacity="{opacity}" '
            'marker-end="url(#arw)">')
        left_to_right = x1 < x2
        sx = x1 + (9 if left_to_right else -9)
        tx = x2 + (-9 if left_to_right else 9)
        mid = (sx + tx) / 2
        add(f'<path d="M {sx:.1f} {y1:.1f} C {mid:.1f} {y1:.1f}, {mid:.1f} {y2:.1f}, '
            f'{tx:.1f} {y2:.1f}"/></g>')

    # 节点与标签
    for ci, (zh, slug, group) in enumerate(cols):
        x = col_x[slug]
        color = color_of.get(slug, FALLBACK_COLOR)
        for node in group:
            nid = str(node["id"])
            _, y = pos[nid]
            deg = undirected[nid]
            r = 4.2 + min(deg, 6) * 0.9
            if deg == 0:
                add(f'<circle cx="{x}" cy="{y:.1f}" r="{r:.1f}" fill="#ffffff" '
                    f'stroke="{color}" stroke-width="1.4" stroke-dasharray="2 2"/>')
            else:
                add(f'<circle cx="{x}" cy="{y:.1f}" r="{r:.1f}" fill="{color}"/>')
            weight = "600" if degree[nid] >= 2 else "400"
            size = 11.5 if row_h >= 24 else 10.5
            label = clip(short_title(node), 15 if slug in ("persons", "terms") else 17)
            add(f'<text x="{x + 13}" y="{y + 4:.1f}" font-size="{size}" font-weight="{weight}" '
                f'fill="#263244">{escape(label)}</text>')

    # 页脚
    add(f'<text x="{LEFT}" y="{H - 30}" font-size="13" fill="#a3aebf">'
        "数据源 knowledge-graph-data.json　·　关系索引 424 条 = 268 member_of + "
        f"{len(explicit)} 条人工裁决 + {len(reverse)} 条反向　·　"
        f"粗体＝有两条以上语义关系　·　同列关系 {same_col} 条因排版省略　·　"
        "口径分三档：文字证据／图版观察／通识</text>")
    add(f'<text x="{W - LEFT - 210}" y="{H - 30}" font-size="13" fill="#a3aebf">'
        "Knowledge Distillation v5.3.0</text>")
    add("</svg>")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(out), encoding="utf-8")
    print(f"wrote {OUT.relative_to(BASE)}  {W}x{H}  nodes={len(nodes)} "
          f"explicit={len(explicit)} reverse={len(reverse)} isolated={isolated} row_h={row_h:.1f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
