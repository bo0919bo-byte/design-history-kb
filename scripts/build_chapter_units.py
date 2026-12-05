#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_chapter_units.py — 通用章节渲染器（v3 主干）。

用法：
    python scripts/build_chapter_units.py ch03

章节数据放在 `03-processing/chapter-specs/<chNN>.yml`，包含 chapter / sections /
topics / cards 四段。本脚本负责把它渲染成：
  - `04-knowledge/structure/chapters/<chNN>-*.md`
  - `04-knowledge/structure/sections/<chNN>-sNN-*.md`
  - `04-knowledge/structure/topics/<slug>.md`
  - `04-knowledge/units/<type_dir>/<slug>.md`
并做三件事：
  1. 统一 frontmatter 与正文格式（避免逐章手写导致漂移）；
  2. 校验关系目标存在、同章 slug 不重复；
  3. 校验每条关系的 evidence 能在该章底本中逐字检索到（防编造引文）。
最后按 primary_section / topic_memberships 回填节与专题的「KU 材料」段（幂等）。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "04-knowledge" / "units"
STRUCT = BASE / "04-knowledge" / "structure"
SPECS = BASE / "03-processing" / "chapter-specs"
def _today() -> str:
    from datetime import date

    return date.today().isoformat()


def _review_due(day: str) -> str:
    from datetime import date

    y, m, d = (int(x) for x in day.split("-"))
    return date(y + 1, m, d).isoformat()


TODAY = _today()
REVIEW_DUE = _review_due(TODAY)

TYPE_DIRS = {
    "person": "persons",
    "institution": "institutions",
    "place": "places",
    "work": "works",
    "publication": "publications",
    "term": "terms",
    "procedure": "procedures",
    "event": "events",
}

TRANS_KEYS = (
    "name_original",
    "language_original",
    "name_zh",
    "title_original",
    "title_original_language",
    "name_original_language",
    "term_original",
    "term_zh",
    "title_zh",
    "academic_translation_status",
    "translation_status",
)


def s(value) -> str:
    """YAML 标量：一律用 JSON 双引号形式，转义可靠。"""
    return json.dumps(str(value), ensure_ascii=False)


def slug_ok(value: str) -> bool:
    return bool(re.fullmatch(r"[a-z0-9][a-z0-9\-]*", value))


class Spec:
    def __init__(self, code: str):
        self.path = SPECS / f"{code}.yml"
        self.data = yaml.safe_load(self.path.read_text(encoding="utf-8"))
        self.ch = code
        self.chapter = self.data["chapter"]
        self.chapter.setdefault("code", code)
        self.doc_id = self.chapter["source_doc"]
        self.src_rel = f"02-sources/{self.doc_id}/full.md"
        self.src_path = BASE / self.src_rel
        self.sections = self.data.get("sections") or []
        self.topics = self.data.get("topics") or []
        self.cards = self.data.get("cards") or []
        for section in self.sections:
            section.setdefault("code", f"{code}.{section['suffix']}")
            section.setdefault("slug", f"{code}-{section['suffix'].lower()}-{section['short']}")
        for card in self.cards:
            card["type_dir"] = TYPE_DIRS[card["type"]]
            card.setdefault("rel", [])
            card.setdefault("rel_notes", {})
            card.setdefault("trans", {})
            card.setdefault("note", "")
            card.setdefault("hint", "本章只记其与本节相关的部分，未追踪其跨章演变。")
            card.setdefault("topics", [])
            if card.get("topic") and not card["topics"]:
                card["topics"] = [card["topic"]]


def existing_meta() -> dict[str, dict]:
    meta: dict[str, dict] = {}
    for path in UNITS.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        match = re.match(r"^---\n(.*?)\n---", text, re.S)
        if not match:
            continue
        data = yaml.safe_load(match.group(1)) or {}
        if data.get("title"):
            meta[path.relative_to(UNITS).as_posix()] = data
    return meta


def existing_titles() -> dict[str, str]:
    return {k: str(v["title"]) for k, v in existing_meta().items()}


def topic_note(card: dict) -> str:
    if card.get("scope_note"):
        return str(card["scope_note"])
    raw = str((card.get("fields") or {}).get("scope_note") or card.get("desc", ""))
    head = re.split(r"[。；]", raw)[0]
    return head + "。" if len(head) <= 88 else head[:86] + "……"


def frontmatter(spec: Spec, card: dict) -> str:
    out = ["---", f"title: {s(card['title'])}", f"name_en: {s(card['en'])}"]
    for key in TRANS_KEYS:
        if key in (card.get("trans") or {}):
            out.append(f"{key}: {s(card['trans'][key])}")
    out += [
        f"type: {card['type']}",
        "primary_domain: world-design-history",
        "secondary_domains: []",
        f"primary_chapter: {spec.ch}",
        "secondary_chapters: []",
        f"primary_section: {card['sec']}",
        "secondary_sections: []",
        f"role_in_section: {card['role']}",
        "topic_memberships:",
    ]
    for topic in card["topics"]:
        out += [
            f"  - topic: topics/{topic}.md",
            f"    role: {card['role']}",
            "    primary: true",
            f"    scope_note: {s(topic_note(card))}",
        ]
    if not card["topics"]:
        out[-1] = "topic_memberships: []"
    if card.get("disambiguation"):
        out.append(f"disambiguation: {s(card['disambiguation'])}")
    out += [
        f"hierarchy_scope_note: {s(card['sec'] + ' 提供主导航；' + card['hint'])}",
        f"sub_type: {card['sub_type']}",
        "tags: [" + ", ".join(card.get("tags") or []) + "]",
        "sources:",
        f"  - doc_id: {spec.doc_id}",
        f"    source_file: {spec.src_rel}",
        f"    location: {s(card['loc'])}",
        "    evidence_ref:",
        f"      doc_id: {spec.doc_id}",
        f"      source_file: {spec.src_rel}",
        f"      location: {s(card['loc'])}",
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
    ]
    relations = card["rel"]
    if not relations:
        out.append("relations: []")
    else:
        out.append("relations:")
        for target, rtype, evidence, loc in relations:
            out += [
                f"  - target: {target}",
                f"    relation_type: {rtype}",
                f"    evidence: {s(evidence)}",
                "    evidence_ref:",
                f"      doc_id: {spec.doc_id}",
                f"      source_file: {spec.src_rel}",
                f"      location: {s(loc)}",
                "    confidence: medium",
                "    relation_source: explicit",
                "    review_status: evidence_backed_relation",
            ]
    out.append("---")
    return "\n".join(out)


def body(spec: Spec, card: dict, titles: dict[str, str]) -> list[str]:
    out = ["", "## 描述", "", card["desc"], "", "## 核心内容", ""]
    for key, value in (card.get("fields") or {}).items():
        if isinstance(value, list):
            if not value:
                out.append(f"- **{key}**: 本章未载")
            else:
                out.append(f"- **{key}**:")
                out.extend(f"  - {item}" for item in value)
        else:
            out.append(f"- **{key}**: {value}")
    out += [
        "",
        "## 在层级体系中的位置",
        "",
        "- primary_domain: world-design-history",
        f"- primary_chapter: {spec.ch}",
        f"- primary_section: {card['sec']}",
        "- topic_memberships: " + (", ".join(card["topics"]) or "无（只挂节）") + f"（{card['role']}）",
        f"- role_in_section: {card['role']}",
        "",
        "## 相关知识元",
        "",
    ]
    own = card["type_dir"]
    for target, rtype, _ev, _loc in card["rel"]:
        title = titles.get(target, target)
        head, _, tail = target.partition("/")
        rel = tail if head == own else "../" + target
        note = card["rel_notes"].get(target, rtype)
        out.append(f"- [{title}]({rel}) — {note}")
    if not card["rel"]:
        out.append("- 本章未建立显式关系。")
    out += [
        "",
        "## 验证状态",
        "",
        "- **证据状态**: source_backed",
        "- **验证层级**: L0（仅本章主文本）",
    ]
    if card.get("note"):
        out.append(f"- **存疑／待补**: {card['note']}")
    else:
        out.append("- **待补**: 本章未载的生成年代、尺寸、收藏等，均未外补。")
    out.append("")
    return out


def write_structure(spec: Spec) -> None:
    ch = spec.chapter
    path = STRUCT / "chapters" / f"{spec.ch}-{ch['slug']}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    head = [
        "---",
        "node_type: chapter",
        f"chapter_code: {spec.ch}",
        f"title: {s(ch['title'])}",
        f"title_en: {s(ch['title_en'])}",
        "primary_domain: world-design-history",
        f"book_order: {ch['book_order']}",
        f"period: {s(ch['period'])}",
        "status: active",
        f"scope_note: {s(ch['scope_note'])}",
        f"source_chapter: {s(ch['range'])}",
        f"created: {TODAY}",
        f"updated: {TODAY}",
        "---",
        "",
        f"# {ch['title']}（{spec.ch}）",
        "",
        f"Level 2 Chapter，全书 37 章中的第 {ch['book_order']} 章。依据 `{spec.src_rel}`"
        f"（{ch['source_lines']} 行，MinerU 解析稿）。",
        "",
        ch["body"].rstrip(),
        "",
    ]
    path.write_text("\n".join(head), encoding="utf-8", newline="\n")

    for section in spec.sections:
        out = [
            "---",
            "node_type: section",
            f"section_code: {section['code']}",
            f"title: {s(section['title'])}",
            f"title_en: {s(section['title_en'])}",
            "primary_domain: world-design-history",
            f"primary_chapter: {spec.ch}",
            "status: active",
            f"source_chapter: {s(section['lines'])}",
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
        out.extend(f"{i}. {p}" for i, p in enumerate(section["points"], 1))
        out += ["", "## 抽卡说明", "", section["note"], ""]
        (STRUCT / "sections" / f"{section['slug']}.md").write_text(
            "\n".join(out), encoding="utf-8", newline="\n"
        )

    for topic in spec.topics:
        out = [
            "---",
            "node_type: topic",
            f"topic_code: {topic['slug']}",
            f"title: {s(topic['title'])}",
            "primary_domain: world-design-history",
            f"primary_chapter: {spec.ch}",
            f"parent_section: {topic['section']}",
            "secondary_themes: []",
            "status: active",
            f"source_chapter: {s(topic['lines'])}",
            f"created: {TODAY}",
            f"updated: {TODAY}",
            "---",
            "",
            f"# {topic['title']}（{topic['slug']}）",
            "",
            f"Level 4 Topic。{topic['lead']}",
            "",
            "## 研究边界",
            "",
            topic["scope"],
            "",
        ]
        (STRUCT / "topics" / f"{topic['slug']}.md").write_text(
            "\n".join(out), encoding="utf-8", newline="\n"
        )


def write_cards(spec: Spec, titles: dict[str, str], source: str, taken: dict[str, dict]) -> list[str]:
    warnings: list[str] = []
    flat_source = re.sub(r"\s+", "", source)
    planned = {f"{c['type_dir']}/{c['slug']}.md" for c in spec.cards}
    for card in spec.cards:
        rel = f"{card['type_dir']}/{card['slug']}.md"
        owner = taken.get(rel)
        if owner and str(owner.get("primary_chapter")) != spec.ch:
            warnings.append(
                f"{rel}: 已由 {owner.get('primary_chapter')} 建卡，跳过写入（跨章共享实体，请改用关系引用）"
            )
            continue
        text = "\n".join([frontmatter(spec, card)] + body(spec, card, titles))
        path = UNITS / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        for target, _t, evidence, loc in card["rel"]:
            if target not in titles and target not in planned:
                warnings.append(f"{rel}: 关系目标不存在 {target}")
            flat = re.sub(r"\s+", "", evidence)
            if not flat:
                warnings.append(f"{rel}: 关系缺引证 → {target}")
            elif flat not in flat_source:
                warnings.append(f"{rel}: 引证未在底本中检出 → {evidence[:40]}")
        if not re.search(r"L\d+", card["loc"]):
            warnings.append(f"{rel}: loc 缺行号 → {card['loc']}")
    return warnings


def inject_links(spec: Spec) -> None:
    by_section: dict[str, list[tuple[str, str]]] = {}
    by_topic: dict[str, list[tuple[str, str]]] = {}
    prefix = spec.ch + "."
    for path in sorted(UNITS.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        match = re.match(r"^---\n(.*?)\n---", text, re.S)
        if not match:
            continue
        data = yaml.safe_load(match.group(1)) or {}
        section = str(data.get("primary_section") or "")
        if not section.startswith(prefix):
            continue
        rel = "units/" + path.relative_to(UNITS).as_posix()
        title = str(data.get("title") or path.stem)
        by_section.setdefault(section, []).append((title, rel))
        for membership in data.get("topic_memberships") or []:
            by_topic.setdefault(Path(str(membership.get("topic") or "")).stem, []).append((title, rel))

    for path in sorted((STRUCT / "sections").glob(f"{spec.ch}-*.md")):
        text = path.read_text(encoding="utf-8")
        meta = yaml.safe_load(re.match(r"^---\n(.*?)\n---", text, re.S).group(1)) or {}
        items = by_section.get(str(meta.get("section_code")), [])
        entries = "\n".join(f"- [{t}](../../{r})" for t, r in items) or "本节暂无 KU。"
        block = "\n## KU 材料（显式链接）\n\n" + entries + "\n"
        text = re.sub(r"\n## KU 材料.*$", "", text, flags=re.S).rstrip("\n")
        path.write_text(text + "\n" + block, encoding="utf-8", newline="\n")

    slugs = {t["slug"] for t in spec.topics}
    for path in sorted((STRUCT / "topics").glob(f"{spec.ch}-*.md")):
        text = path.read_text(encoding="utf-8")
        meta = yaml.safe_load(re.match(r"^---\n(.*?)\n---", text, re.S).group(1)) or {}
        code = str(meta.get("topic_code"))
        if code not in slugs:
            continue
        items = by_topic.get(code, [])
        entries = "\n".join(f"- [{t}](../../{r})" for t, r in items) or "本专题暂无 KU。"
        block = "\n## KU 材料（显式链接）\n\n" + entries + "\n"
        text = re.sub(r"\n## KU 材料.*$", "", text, flags=re.S).rstrip("\n")
        path.write_text(text + "\n" + block, encoding="utf-8", newline="\n")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("chapter", help="章代码，如 ch03")
    args = parser.parse_args()

    spec = Spec(args.chapter)
    source = spec.src_path.read_text(encoding="utf-8")
    problems: list[str] = []
    for card in spec.cards:
        if not slug_ok(card["slug"]):
            problems.append(f"slug 不合规: {card['slug']}")
        if card["sec"] not in {x["code"] for x in spec.sections}:
            problems.append(f"{card['slug']}: primary_section 不存在 {card['sec']}")
        for topic in card["topics"]:
            if topic not in {t["slug"] for t in spec.topics}:
                problems.append(f"{card['slug']}: topic 不存在 {topic}")
    keys = Counter(f"{c['type_dir']}/{c['slug']}" for c in spec.cards)
    dup = [k for k, v in keys.items() if v > 1]
    for k in dup:
        problems.append(f"同章重复 slug: {k}")

    titles = existing_titles()
    taken = existing_meta()
    write_structure(spec)
    titles.update({f"{c['type_dir']}/{c['slug']}.md": c["title"] for c in spec.cards})
    warnings = write_cards(spec, titles, source, taken)
    inject_links(spec)

    counts = Counter(c["type_dir"] for c in spec.cards)
    print(f"{spec.ch}: cards={len(spec.cards)} {dict(sorted(counts.items()))}")
    print(f"sections={len(spec.sections)} topics={len(spec.topics)}")
    for p in problems:
        print("ERR ", p)
    for w in warnings:
        print("WARN", w)
    print(f"problems={len(problems)} warnings={len(warnings)}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
