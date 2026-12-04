#!/usr/bin/env python
"""第6章 v3 主干回填（一次性脚本，幂等）。

背景：第 6 章是全书唯一的 v2 时代章节。它的 144 张卡带 primary_dimension /
primary_theme，但没有 v3 的 primary_chapter / primary_section；17 个专题挂在
v2 Theme（A.1—A.6、B.1）下，没有父节。

本轮已建 ch06 章节点与 8 个节节点。本脚本据此：
  1. 把 17 个 v2 专题挂到节下（补 primary_chapter + parent_section）；
  2. 给 144 张卡补 primary_chapter / primary_section / role_in_section，
     并填实正文「## 在层级体系中的位置」段（原为空值壳）；
  3. 把 10 张此前完全悬空的卡挂到专题上；
  4. 回填 8 个节文件的「## KU 材料（显式链接）」段。

规格：03-processing/chapter-specs/ch06-spine.yml
不改动卡的 evidence、relations、confidence 等任何既有内容。
"""

from __future__ import annotations

import re
from collections import defaultdict
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
STRUCT = BASE / "04-knowledge" / "structure"
UNITS = BASE / "04-knowledge" / "units"
SPEC_PATH = BASE / "03-processing" / "chapter-specs" / "ch06-spine.yml"

DOC_ID = "world-design-history-ch06"
CHAPTER = "ch06"
TYPE_ORDER = [
    "persons", "institutions", "places", "works", "publications",
    "terms", "procedures", "events",
]

FM_RE = re.compile(r"^---\n(.*?)\n---\n(.*)$", re.S)
LAYER_RE = re.compile(r"## 在层级体系中的位置\n(.*?)(?=\n## |\Z)", re.S)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")


def parse(text: str) -> tuple[list[str], str]:
    """返回 (frontmatter 行列表, 正文)，无 frontmatter 时抛错。"""
    match = FM_RE.match(text)
    if not match:
        raise ValueError("缺少 frontmatter")
    return match.group(1).split("\n"), match.group(2)


def join(lines: list[str], body: str) -> str:
    return "---\n" + "\n".join(lines) + "\n---\n" + body


def has_field(lines: list[str], field: str) -> bool:
    return any(line.startswith(f"{field}:") for line in lines)


def insert_after(lines: list[str], anchor: str, block: list[str]) -> bool:
    for index, line in enumerate(lines):
        if line.startswith(f"{anchor}:"):
            lines[index + 1:index + 1] = block
            return True
    return False


def insert_before(lines: list[str], anchor: str, block: list[str]) -> bool:
    for index, line in enumerate(lines):
        if line.startswith(f"{anchor}:"):
            lines[index:index] = block
            return True
    return False


def scalar(lines: list[str], field: str) -> str:
    for line in lines:
        if line.startswith(f"{field}:"):
            return line.split(":", 1)[1].strip()
    return ""


def parse_range(value: str) -> tuple[int, int]:
    numbers = [int(n) for n in re.findall(r"L\s*(\d+)", value or "")]
    if len(numbers) < 2:
        return (0, 0)
    return (numbers[0], numbers[1] if len(numbers) > 1 else numbers[0])


def topic_slug_of(card_fm: list[str]) -> list[tuple[str, str, bool]]:
    """返回 [(topic 路径, role, primary)]。"""
    result: list[tuple[str, str, bool]] = []
    current: dict[str, str | bool] = {}
    inside = False
    for line in card_fm:
        if line.startswith("topic_memberships:"):
            inside = True
            continue
        if inside:
            if line.startswith("  - "):
                if current.get("topic"):
                    result.append((str(current["topic"]), str(current.get("role", "")), bool(current.get("primary"))))
                current = {}
                remainder = line[4:]
                if ":" in remainder:
                    key, value = remainder.split(":", 1)
                    current[key.strip()] = value.strip()
                continue
            if line.startswith("    ") and ":" in line:
                key, value = line.strip().split(":", 1)
                current[key.strip()] = value.strip()
                continue
            if line and not line.startswith(" "):
                break
    if current.get("topic"):
        result.append((str(current["topic"]), str(current.get("role", "")), bool(current.get("primary"))))
    return result


def main() -> int:
    spec = yaml.safe_load(read(SPEC_PATH))
    section_ranges = {item["code"]: tuple(item["range"]) for item in spec["sections"]}
    topic_section = {item["slug"]: item["section"] for item in spec["topics"]}
    orphan_cards = {str(key): value for key, value in (spec.get("orphan_cards") or {}).items()}

    warnings: list[str] = []

    # ── 1. 专题挂到节下 ──
    topic_changed = 0
    for item in spec["topics"]:
        path = STRUCT / "topics" / f"{item['slug']}.md"
        if not path.is_file():
            warnings.append(f"专题文件不存在：{path.name}")
            continue
        fm, body = parse(read(path))
        declared = parse_range(scalar(fm, "source_chapter"))
        low, high = section_ranges[item["section"]]
        if declared and not (low <= declared[0] and declared[1] <= high):
            warnings.append(
                f"{path.name} 的行范围 {declared} 不在 {item['section']} 的 {low}–{high} 内"
            )
        if has_field(fm, "parent_section"):
            continue
        insert_after(fm, "primary_domain", [f"primary_chapter: {CHAPTER}"])
        insert_after(fm, "parent_theme", [f"parent_section: {item['section']}"])
        if not has_field(fm, "parent_section"):
            warnings.append(f"{path.name} 没有 parent_theme 锚点，未能写入 parent_section")
            continue
        note = f"\n\n本节在 v3 主干中归属 `{item['section']}`；v2 的 Theme 字段保留为历史层级，不再作为主导航。\n"
        if "v3 主干中归属" not in body:
            body = body.rstrip("\n") + note
        write(path, join(fm, body))
        topic_changed += 1

    # ── 2. 卡片补 v3 字段 ──
    cards: dict[str, dict] = {}
    for path in sorted(UNITS.rglob("*.md")):
        text = read(path)
        if DOC_ID not in text:
            continue
        fm, body = parse(text)
        rel = path.relative_to(UNITS).as_posix()
        memberships = topic_slug_of(fm)
        orphan = orphan_cards.get(rel)

        section = ""
        topic_path = ""
        role = scalar(fm, "role_in_theme")
        if orphan:
            section = orphan["section"]
            topic_path = orphan["topic"]
            role = orphan.get("role") or role or "term_anchor"
        else:
            primary = next((m for m in memberships if m[2]), memberships[0] if memberships else None)
            if primary:
                topic_path = primary[0]
                role = role or primary[1]
                slug = Path(primary[0]).stem
                section = topic_section.get(slug, "")
        if not section:
            warnings.append(f"{rel} 无法确定 primary_section")
            continue
        if not role:
            role = "term_anchor"
            warnings.append(f"{rel} 缺 role，暂用 term_anchor")

        # frontmatter
        if not has_field(fm, "primary_chapter"):
            block = [
                f"primary_chapter: {CHAPTER}",
                "secondary_chapters: []",
                f"primary_section: {section}",
                "secondary_sections: []",
                f"role_in_section: {role}",
            ]
            if has_field(fm, "primary_dimension"):
                insert_before(fm, "primary_dimension", block)
            else:
                extra = [] if has_field(fm, "primary_domain") else ["primary_domain: world-design-history", "secondary_domains: []"]
                if not insert_after(fm, "type", extra + block):
                    warnings.append(f"{rel} 没有 type 锚点，未能写入 v3 字段")
                    continue
        if orphan and not memberships:
            if not insert_after(fm, "role_in_section", [
                "topic_memberships:",
                f"  - topic: {topic_path}",
                f"    role: {role}",
                "    primary: true",
            ]):
                warnings.append(f"{rel} 未能写入 topic_memberships")

        # 正文「在层级体系中的位置」
        legacy = []
        dimension = scalar(fm, "primary_dimension")
        theme = scalar(fm, "primary_theme")
        if dimension:
            legacy.append(f"dimension {dimension}")
        if theme:
            legacy.append(f"theme {theme}")
        note = scalar(fm, "hierarchy_scope_note") or "本章 v3 主干挂载；层级不改变置信度、共识或验证状态。"
        layer = (
            "## 在层级体系中的位置\n\n"
            f"- primary_domain: world-design-history\n"
            f"- primary_chapter: {CHAPTER}\n"
            f"- primary_section: {section}\n"
            f"- topic_memberships: {Path(topic_path).stem}（{role}）\n"
            f"- role_in_section: {role}\n"
            + (f"- v2 遗留层级: {' ／ '.join(legacy)}（保留可追溯，不作主导航）\n" if legacy else "")
            + f"- hierarchy_scope_note: {note}\n"
        )
        if LAYER_RE.search(body):
            body = LAYER_RE.sub(lambda _: layer, body, count=1)
        else:
            anchor = "\n## 相关知识元"
            if anchor in body:
                body = body.replace(anchor, "\n" + layer + anchor, 1)
            else:
                body = body.rstrip("\n") + "\n\n" + layer

        write(path, join(fm, body))
        cards[rel] = {"section": section, "title": scalar(fm, "title"), "type": path.parent.name}

    # ── 3. 回填节文件的 KU 链接段 ──
    grouped: dict[str, list[str]] = defaultdict(list)
    for rel, info in cards.items():
        grouped[info["section"]].append(rel)

    def sort_key(rel: str) -> tuple[int, str]:
        type_name = rel.split("/")[0]
        index = TYPE_ORDER.index(type_name) if type_name in TYPE_ORDER else len(TYPE_ORDER)
        return (index, cards[rel]["title"])

    section_filled = 0
    for item in spec["sections"]:
        path = STRUCT / item["file"]
        if not path.is_file():
            warnings.append(f"节文件不存在：{item['file']}")
            continue
        text = read(path)
        entries = sorted(grouped.get(item["code"], []), key=sort_key)
        block = "## KU 材料（显式链接）\n"
        if entries:
            lines = [f"- [{cards[rel]['title']}](../../units/{rel})" for rel in entries]
            block += "\n" + "\n".join(lines) + "\n"
        else:
            block += "\n本节暂无独立 KU。\n"
        if "## KU 材料（显式链接）" in text:
            text = re.sub(r"## KU 材料（显式链接）\n(?:.*?)(?=\n## |\Z)", block, text, count=1, flags=re.S)
        else:
            text = text.rstrip("\n") + "\n\n" + block
        write(path, text)
        section_filled += 1

    print(f"topics_hooked={topic_changed} cards={len(cards)} sections={section_filled} warnings={len(warnings)}")
    for warning in warnings:
        print("  !", warning)
    for code in sorted(grouped):
        print(f"  {code}: {len(grouped[code])} 张")
    return 0 if not warnings else 1


if __name__ == "__main__":
    raise SystemExit(main())
