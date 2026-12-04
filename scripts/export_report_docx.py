#!/usr/bin/env python3
"""Convert a Markdown document to .docx with images embedded.

The build host has no python-docx / pandoc / LibreOffice and cannot reach PyPI,
so this writer emits OOXML directly with the standard library only. It supports
exactly the constructs used by the coursework documents: headings, paragraphs,
inline bold and code, block quotes, pipe tables, numbered and bulleted lists,
and inline images.

Run: python scripts/export_report_docx.py [--input X.md] [--output Y.docx]
"""

from __future__ import annotations

import argparse
import re
import struct
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

BASE = Path(__file__).resolve().parents[1]
SOURCE = BASE / "05-outputs" / "drafts" / "作业报告-知识库建设.md"
TARGET = BASE / "05-outputs" / "exports" / "作业报告-知识库建设.docx"
DEFAULT_TITLE = "《世界设计史》第 6 章知识库建设报告"
DEFAULT_AUTHOR = "知识库建设"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Markdown → docx（标准库直写 OOXML）")
    parser.add_argument("--input", type=Path, default=SOURCE)
    parser.add_argument("--output", type=Path, default=TARGET)
    parser.add_argument("--title", default=DEFAULT_TITLE)
    parser.add_argument("--author", default=DEFAULT_AUTHOR)
    return parser.parse_args()

EMU_PER_CM = 360000
MAX_IMAGE_CM = 14.5
BODY_FONT = "宋体"
HEAD_FONT = "黑体"
MONO_FONT = "Consolas"


# ---------------------------------------------------------------- xml helpers


def run(text: str, *, bold: bool = False, mono: bool = False, size: int | None = None,
        color: str | None = None, font: str | None = None,
        italic: bool = False) -> str:
    props = []
    latin = MONO_FONT if mono else (font or "Times New Roman")
    east = HEAD_FONT if font == HEAD_FONT else BODY_FONT
    props.append(f'<w:rFonts w:ascii="{latin}" w:hAnsi="{latin}" w:eastAsia="{east}" w:cs="{latin}"/>')
    if bold:
        props.append("<w:b/><w:bCs/>")
    if italic:
        props.append("<w:i/><w:iCs/>")
    if color:
        props.append(f'<w:color w:val="{color}"/>')
    if size:
        props.append(f'<w:sz w:val="{size}"/><w:szCs w:val="{size}"/>')
    rpr = f"<w:rPr>{''.join(props)}</w:rPr>"
    return f'<w:r>{rpr}<w:t xml:space="preserve">{escape(text)}</w:t></w:r>'


def para(content: str, *, style: str | None = None, align: str | None = None,
         indent: int | None = None, space_before: int | None = None,
         space_after: int | None = None, line: int | None = None,
         left_indent: int | None = None, hanging: int | None = None,
         keep_next: bool = False, keep_lines: bool = False,
         page_break: bool = False) -> str:
    props = []
    if style:
        props.append(f'<w:pStyle w:val="{style}"/>')
    if keep_next:
        props.append("<w:keepNext/>")
    if keep_lines:
        props.append("<w:keepLines/>")
    if page_break:
        props.append("<w:pageBreakBefore/>")
    spacing = []
    if space_before is not None:
        spacing.append(f'w:before="{space_before}"')
    if space_after is not None:
        spacing.append(f'w:after="{space_after}"')
    if line is not None:
        spacing.append(f'w:line="{line}" w:lineRule="auto"')
    if spacing:
        props.append(f"<w:spacing {' '.join(spacing)}/>")
    if indent is not None or left_indent is not None or hanging is not None:
        bits = []
        if left_indent is not None:
            bits.append(f'w:left="{left_indent}"')
        if hanging is not None:
            bits.append(f'w:hanging="{hanging}"')
        if indent is not None:
            bits.append(f'w:firstLine="{indent}"')
        props.append(f"<w:ind {' '.join(bits)}/>")
    if align:
        props.append(f'<w:jc w:val="{align}"/>')
    ppr = f"<w:pPr>{''.join(props)}</w:pPr>" if props else ""
    return f"<w:p>{ppr}{content}</w:p>"


TOKEN = re.compile(r"(\*\*.+?\*\*|`[^`]+`|(?<![*\w])\*(?=[^\s*])[^*\n]*?(?<=[^\s*])\*(?!\*))")


def inline(text: str, *, size: int | None = None, bold: bool = False,
           font: str | None = None) -> str:
    """Render inline bold / italic / code spans, including code nested inside bold."""
    out = []
    for chunk in TOKEN.split(text):
        if not chunk:
            continue
        if chunk.startswith("**") and chunk.endswith("**") and len(chunk) > 4:
            inner = chunk[2:-2]
            for piece in re.split(r"(`[^`]+`)", inner):
                if not piece:
                    continue
                if piece.startswith("`") and piece.endswith("`") and len(piece) > 2:
                    out.append(run(piece[1:-1], bold=True, mono=True, size=size or 21))
                else:
                    out.append(run(piece, bold=True, size=size, font=font))
        elif chunk.startswith("`") and chunk.endswith("`") and len(chunk) > 2:
            out.append(run(chunk[1:-1], bold=bold, mono=True, size=size or 21))
        elif chunk.startswith("*") and chunk.endswith("*") and len(chunk) > 2:
            out.append(run(chunk[1:-1], bold=bold, italic=True, size=size, font=font))
        else:
            out.append(run(chunk, bold=bold, size=size, font=font))
    return "".join(out)


# ---------------------------------------------------------------- media


def png_size(path: Path) -> tuple[int, int]:
    data = path.read_bytes()[:26]
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"not a PNG: {path}")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def image_paragraph(path: Path, rel_id: str, doc_pr_id: int, width_cm: float | None = None) -> str:
    width_px, height_px = png_size(path)
    cx = int((width_cm if width_cm else MAX_IMAGE_CM) * EMU_PER_CM)
    cy = int(cx * height_px / width_px)
    drawing = (
        "<w:drawing>"
        '<wp:inline distT="0" distB="0" distL="0" distR="0">'
        f'<wp:extent cx="{cx}" cy="{cy}"/>'
        f'<wp:docPr id="{doc_pr_id}" name="Picture {doc_pr_id}" descr="{escape(path.name)}"/>'
        '<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
        "<pic:pic><pic:nvPicPr>"
        f'<pic:cNvPr id="{doc_pr_id}" name="{escape(path.name)}"/><pic:cNvPicPr/>'
        "</pic:nvPicPr>"
        f'<pic:blipFill><a:blip r:embed="{rel_id}"/>'
        "<a:stretch><a:fillRect/></a:stretch></pic:blipFill>"
        '<pic:spPr><a:xfrm><a:off x="0" y="0"/>'
        f'<a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
        '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
        "</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing>"
    )
    return para(f"<w:r>{drawing}</w:r>", align="center", space_before=120, space_after=60, keep_next=True)


# ---------------------------------------------------------------- tables


def display_len(text: str) -> int:
    return sum(2 if "\u4e00" <= ch <= "\u9fff" else 1 for ch in text)


def table_block(rows: list[list[str]]) -> str:
    if not rows:
        return ""
    header, body = rows[0], rows[1:]
    cols = max(len(r) for r in rows)
    widths = []
    for index in range(cols):
        longest = max((display_len(re.sub(r"[*`]", "", r[index])) if index < len(r) else 0) for r in rows)
        widths.append(max(longest, 6))
    total = sum(widths)
    pct = [max(int(100 * w / total), 8) for w in widths]
    scale = 100 / sum(pct)
    grid = "".join(f'<w:gridCol w:w="{int(8300 * p / 100)}"/>' for p in pct)

    border = (
        "<w:tblBorders>"
        + "".join(
            f'<w:{side} w:val="single" w:sz="4" w:space="0" w:color="8C8C8C"/>'
            for side in ("top", "left", "bottom", "right", "insideH", "insideV")
        )
        + "</w:tblBorders>"
    )
    out = [
        "<w:tbl><w:tblPr>"
        '<w:tblW w:w="5000" w:type="pct"/>'
        f"{border}"
        '<w:tblCellMar><w:top w:w="60" w:type="dxa"/><w:left w:w="90" w:type="dxa"/>'
        '<w:bottom w:w="60" w:type="dxa"/><w:right w:w="90" w:type="dxa"/></w:tblCellMar>'
        "</w:tblPr>"
        f"<w:tblGrid>{grid}</w:tblGrid>"
    ]

    row_count = len(rows)
    for row_index, cells in enumerate([header] + body):
        is_head = row_index == 0
        is_last = row_index == row_count - 1
        # cantSplit 保证单行不被页缝切开；表头行再加 tblHeader 以便跨页时重复。
        # 末行以外各行的段落加 keepNext，使整张表尽量作为一个整体移动；
        # 若表高超过一页，Word 会放弃该约束，此时表头重复仍能保证可读。
        tr_bits = ["<w:cantSplit/>"]
        if is_head:
            tr_bits.append("<w:tblHeader/>")
        tr_pr = "<w:trPr>" + "".join(tr_bits) + "</w:trPr>"
        out.append(f"<w:tr>{tr_pr}")
        for col in range(cols):
            raw = cells[col] if col < len(cells) else ""
            shading = '<w:shd w:val="clear" w:color="auto" w:fill="E8EEF6"/>' if is_head else ""
            cell_para = para(
                inline(raw, size=21, bold=is_head),
                align="center" if (is_head or col > 0) else "left",
                space_before=20,
                space_after=20,
                line=260,
                keep_next=not is_last,
            )
            out.append(
                f'<w:tc><w:tcPr><w:tcW w:w="{int(8300 * pct[col] / 100)}" w:type="dxa"/>{shading}'
                f'<w:vAlign w:val="center"/></w:tcPr>{cell_para}</w:tc>'
            )
        out.append("</w:tr>")
    out.append("</w:tbl>")
    out.append(para("", space_before=0, space_after=120, line=240))
    return "".join(out)


# ---------------------------------------------------------------- parser


def build_body(markdown: str, media: list[tuple[str, Path]]) -> tuple[str, int]:
    lines = markdown.split("\n")
    body: list[str] = []
    index = 0
    title_done = False
    image_count = 0
    chain = 0  # 0=无 1=标题后首段（若短）2=待锁的次段
    pending_break = False

    while index < len(lines):
        line = lines[index].rstrip()
        stripped = line.strip()

        if not stripped:
            index += 1
            continue

        if stripped == "<!-- pagebreak -->":
            pending_break = True
            index += 1
            continue

        if stripped == "---":
            index += 1
            continue

        # image；alt 末尾可用 {w=13} 指定宽（厘米），用于个别需压高度的图
        match = re.match(r"!\[(.*?)\]\((.*?)\)", stripped)
        if match:
            caption, rel_path = match.group(1), match.group(2)
            width_cm = None
            width_tag = re.search(r"\{w=([\d.]+)\}\s*$", caption)
            if width_tag:
                width_cm = float(width_tag.group(1))
                caption = caption[: width_tag.start()].strip()
            target = (SOURCE.parent / rel_path).resolve()
            if not target.exists():
                raise FileNotFoundError(target)
            image_count += 1
            rel_id = f"rIdImg{len(media) + 1}"
            media.append((rel_id, target))
            body.append(image_paragraph(target, rel_id, image_count, width_cm))
            chain = 0
            index += 1
            continue

        # table
        if stripped.startswith("|"):
            rows: list[list[str]] = []
            while index < len(lines) and lines[index].strip().startswith("|"):
                raw = lines[index].strip().strip("|")
                if not re.fullmatch(r"[\s:|-]+", raw):
                    rows.append([cell.strip() for cell in raw.split("|")])
                index += 1
            body.append(table_block(rows))
            chain = 0
            continue

        # heading
        if stripped.startswith("#"):
            level = len(stripped) - len(stripped.lstrip("#"))
            text = stripped[level:].strip()
            pb = pending_break
            pending_break = False
            if level == 1 and not title_done:
                body.append(para(inline(text, size=44, font=HEAD_FONT), style="ReportTitle", align="center",
                                 space_before=240, space_after=120, line=320))
                title_done = True
            elif text.startswith("——"):
                body.append(para(inline(text, size=28), align="center", space_after=240, line=300))
            elif level == 2:
                style = "Heading1" if len(text) <= 16 and text[:1] in "一二三四五六附摘" else "Heading1"
                body.append(para(inline(text, size=32, font=HEAD_FONT), style=style, space_before=300,
                                 space_after=140, line=300, keep_next=True, page_break=pb))
                chain = 1
            else:
                body.append(para(inline(text, size=28, font=HEAD_FONT), style="Heading2", space_before=220,
                                 space_after=100, line=280, keep_next=True, page_break=pb))
                chain = 0
            index += 1
            continue

        # block quote
        if stripped.startswith(">"):
            while index < len(lines) and lines[index].strip().startswith(">"):
                content = lines[index].strip().lstrip(">").strip()
                if content:
                    # the metadata line carries lead/tail spacing
                    body.append(para(inline(content, size=21), align="center",
                                     space_before=0, space_after=0, line=260))
                index += 1
            body.append(para("", space_after=120, line=240))
            chain = 0
            continue

        # numbered list
        if re.match(r"^\d+\. ", stripped):
            number, content = stripped.split(". ", 1)
            body.append(para(inline(f"{number}. {content}", size=24), left_indent=720, hanging=360,
                             space_after=60, line=340))
            index += 1
            continue

        # bullet list
        if stripped.startswith("- "):
            body.append(para(inline("· " + stripped[2:], size=24), left_indent=720, hanging=360,
                             space_after=60, line=340))
            index += 1
            continue

        # paragraph (may wrap across source lines)
        chunk = [stripped]
        index += 1
        while index < len(lines):
            nxt = lines[index].strip()
            if (not nxt or nxt.startswith(("#", "|", ">", "---", "!["))
                    or re.match(r"^\d+\. ", nxt) or nxt.startswith("- ")):
                break
            chunk.append(nxt)
            index += 1
        text = "".join(chunk)

        if text.startswith("**图 ") or text.startswith("**表"):
            body.append(para(inline(text, size=21), align="center", space_before=60,
                             space_after=200, line=280))
            chain = 0
        elif re.fullmatch(r"\*\*[^*]{2,20}\*\*", text):
            # 整段加粗的短行视作三级小标题（如参考文献分组名）
            body.append(para(inline(text, size=24, font=HEAD_FONT), space_before=160,
                             space_after=60, line=300, keep_next=True))
            chain = 0
        else:
            keep_next = keep_lines = False
            if chain == 1:
                # 标题后紧跟的短段：与标题、次段首行锁在同页
                keep_next = True
                chain = 2 if len(text) < 50 else 0
            elif chain == 2:
                # 次段过长则不锁，避免整段下移造成大片留白
                keep_lines = len(text) <= 400
                chain = 0
            body.append(para(inline(text, size=24), indent=480, space_after=100, line=360,
                             keep_next=keep_next, keep_lines=keep_lines))

    return "".join(body), image_count


# ---------------------------------------------------------------- package

STYLES = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
<w:docDefaults><w:rPrDefault><w:rPr>
<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="{BODY_FONT}" w:cs="Times New Roman"/>
<w:sz w:val="24"/><w:szCs w:val="24"/><w:lang w:val="en-US" w:eastAsia="zh-CN"/>
</w:rPr></w:rPrDefault>
<w:pPrDefault><w:pPr><w:spacing w:line="360" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>
<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>
<w:style w:type="paragraph" w:styleId="ReportTitle"><w:name w:val="Report Title"/><w:basedOn w:val="Normal"/>
<w:qFormat/><w:rPr><w:rFonts w:ascii="{HEAD_FONT}" w:hAnsi="{HEAD_FONT}" w:eastAsia="{HEAD_FONT}"/><w:b/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/>
<w:next w:val="Normal"/><w:qFormat/>
<w:pPr><w:spacing w:before="300" w:after="140" w:line="300" w:lineRule="auto"/><w:outlineLvl w:val="0"/></w:pPr>
<w:rPr><w:rFonts w:ascii="{HEAD_FONT}" w:hAnsi="{HEAD_FONT}" w:eastAsia="{HEAD_FONT}"/><w:b/><w:sz w:val="32"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/>
<w:next w:val="Normal"/><w:qFormat/>
<w:pPr><w:spacing w:before="220" w:after="100" w:line="280" w:lineRule="auto"/><w:outlineLvl w:val="1"/></w:pPr>
<w:rPr><w:rFonts w:ascii="{HEAD_FONT}" w:hAnsi="{HEAD_FONT}" w:eastAsia="{HEAD_FONT}"/><w:b/><w:sz w:val="28"/></w:rPr></w:style>
</w:styles>"""

FOOTER = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:line="240" w:lineRule="auto"/></w:pPr>
<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="宋体"/><w:sz w:val="20"/></w:rPr>
<w:fldChar w:fldCharType="begin"/></w:r>
<w:r><w:rPr><w:sz w:val="20"/></w:rPr><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>
<w:r><w:rPr><w:sz w:val="20"/></w:rPr><w:fldChar w:fldCharType="separate"/></w:r>
<w:r><w:rPr><w:sz w:val="20"/></w:rPr><w:t>1</w:t></w:r>
<w:r><w:rPr><w:sz w:val="20"/></w:rPr><w:fldChar w:fldCharType="end"/></w:r>
</w:p></w:ftr>"""

SECT = (
    "<w:sectPr>"
    '<w:footerReference w:type="default" r:id="rIdFooter1"/>'
    '<w:pgSz w:w="11906" w:h="16838"/>'
    '<w:pgMar w:top="1440" w:right="1247" w:bottom="1440" w:left="1247" w:header="851" w:footer="992" w:gutter="0"/>'
    "</w:sectPr>"
)


def main() -> None:
    args = parse_args()
    markdown = args.input.read_text(encoding="utf-8")
    media: list[tuple[str, Path]] = []
    body, image_count = build_body(markdown, media)

    document = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
        ' xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
        ' xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"'
        ' xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
        ' xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
        f"<w:body>{body}{SECT}</w:body></w:document>"
    )

    rels = [
        '<Relationship Id="rIdStyles" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>',
        '<Relationship Id="rIdFooter1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/>',
    ]
    for rel_id, path in media:
        rels.append(
            f'<Relationship Id="{rel_id}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"'
            f' Target="media/{path.name}"/>'
        )

    document_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        + "".join(rels)
        + "</Relationships>"
    )

    content_types = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Default Extension="png" ContentType="image/png"/>'
        '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
        '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
        '<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>'
        '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
        '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>'
        "</Types>"
    )

    root_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
        '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
        '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>'
        "</Relationships>"
    )

    core = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"'
        ' xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/"'
        ' xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
        f"<dc:title>{escape(args.title)}</dc:title>"
        f"<dc:creator>{escape(args.author)}</dc:creator>"
        f"<cp:lastModifiedBy>{escape(args.author)}</cp:lastModifiedBy>"
        '<dcterms:created xsi:type="dcterms:W3CDTF">2026-12-02T00:00:00Z</dcterms:created>'
        '<dcterms:modified xsi:type="dcterms:W3CDTF">2026-12-02T00:00:00Z</dcterms:modified>'
        "</cp:coreProperties>"
    )

    app = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"'
        ' xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">'
        "<Application>scripts/export_report_docx.py</Application></Properties>"
    )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(args.output, "w", zipfile.ZIP_DEFLATED) as package:
        package.writestr("[Content_Types].xml", content_types)
        package.writestr("_rels/.rels", root_rels)
        package.writestr("docProps/core.xml", core)
        package.writestr("docProps/app.xml", app)
        package.writestr("word/document.xml", document)
        package.writestr("word/styles.xml", STYLES)
        package.writestr("word/footer1.xml", FOOTER)
        package.writestr("word/_rels/document.xml.rels", document_rels)
        for _, path in media:
            package.write(path, f"word/media/{path.name}")

    size_kb = args.output.stat().st_size / 1024
    try:
        shown = args.output.relative_to(BASE).as_posix()
    except ValueError:
        shown = str(args.output)
    print(f"wrote {shown}  ({size_kb:.0f} KB, {image_count} images)")


if __name__ == "__main__":
    main()
