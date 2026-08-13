#!/usr/bin/env python3
"""Build the study-plan and section-notes PDFs for ML-For-Beginners.

Usage:
    python build_notes.py            # build every PDF into this directory
    python build_notes.py 04         # build only the doc whose id starts with "04"

Requires: reportlab, matplotlib (matplotlib is used only for its bundled
DejaVu fonts, which -- unlike ReportLab's built-in Type1 faces -- carry the
Greek letters, arrows and math operators these notes need).
"""

import os
import re
import sys

import matplotlib
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    KeepTogether,
    ListFlowable,
    ListItem,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

HERE = os.path.dirname(os.path.abspath(__file__))

# --------------------------------------------------------------------------
# Fonts
# --------------------------------------------------------------------------

FONT_DIR = os.path.join(os.path.dirname(matplotlib.__file__), "mpl-data", "fonts", "ttf")

_FONTS = {
    "Body": "DejaVuSans.ttf",
    "Body-Bold": "DejaVuSans-Bold.ttf",
    "Body-Italic": "DejaVuSans-Oblique.ttf",
    "Body-BoldItalic": "DejaVuSans-BoldOblique.ttf",
    "Mono": "DejaVuSansMono.ttf",
    "Mono-Bold": "DejaVuSansMono-Bold.ttf",
}


def register_fonts():
    for name, filename in _FONTS.items():
        pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, filename)))
    pdfmetrics.registerFontFamily(
        "Body",
        normal="Body",
        bold="Body-Bold",
        italic="Body-Italic",
        boldItalic="Body-BoldItalic",
    )
    pdfmetrics.registerFontFamily("Mono", normal="Mono", bold="Mono-Bold")


# --------------------------------------------------------------------------
# Palette
# --------------------------------------------------------------------------

INK = colors.HexColor("#1a1a1a")
BODY_INK = colors.HexColor("#2b2b2b")
MUTED = colors.HexColor("#6b7280")
RULE = colors.HexColor("#d8dade")
CODE_BG = colors.HexColor("#f5f6f8")
CODE_INK = colors.HexColor("#1f2933")

BOX_KINDS = {
    # kind: (label, background, border)
    "key": ("KEY IDEA", colors.HexColor("#eef4ff"), colors.HexColor("#3b6fd4")),
    "pitfall": ("PITFALL", colors.HexColor("#fff4ed"), colors.HexColor("#d97036")),
    "check": ("CHECKPOINT", colors.HexColor("#edf7f0"), colors.HexColor("#3d8c5a")),
    "math": ("THE MATH", colors.HexColor("#f6f2fb"), colors.HexColor("#7c5cbf")),
    "repo": ("IN THIS REPO", colors.HexColor("#f2f4f6"), colors.HexColor("#5b6470")),
}


# --------------------------------------------------------------------------
# Inline markup:  **bold**  *italic*  `code`
# --------------------------------------------------------------------------

def inline(text):
    """Escape XML, then expand a tiny markdown subset into ReportLab tags."""
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text, flags=re.S)
    text = re.sub(
        r"`(.+?)`",
        r'<font face="Mono" size="8.6" color="#1f2933">\1</font>',
        text,
        flags=re.S,
    )
    text = re.sub(r"(?<![\w*])\*([^*\n]+?)\*(?![\w*])", r"<i>\1</i>", text)
    return text


# --------------------------------------------------------------------------
# Styles
# --------------------------------------------------------------------------

def build_styles(accent):
    ss = getSampleStyleSheet()
    s = {}

    s["title"] = ParagraphStyle(
        "title", parent=ss["Normal"], fontName="Body-Bold", fontSize=27, leading=32,
        textColor=INK, spaceAfter=2,
    )
    s["subtitle"] = ParagraphStyle(
        "subtitle", parent=ss["Normal"], fontName="Body", fontSize=12.5, leading=17,
        textColor=MUTED, spaceAfter=0,
    )
    s["eyebrow"] = ParagraphStyle(
        "eyebrow", parent=ss["Normal"], fontName="Body-Bold", fontSize=8.5, leading=11,
        textColor=accent, spaceAfter=6,
    )
    s["h1"] = ParagraphStyle(
        "h1", parent=ss["Normal"], fontName="Body-Bold", fontSize=17, leading=21,
        textColor=INK, spaceBefore=16, spaceAfter=7,
    )
    s["h2"] = ParagraphStyle(
        "h2", parent=ss["Normal"], fontName="Body-Bold", fontSize=13, leading=17,
        textColor=accent, spaceBefore=15, spaceAfter=5,
    )
    s["h3"] = ParagraphStyle(
        "h3", parent=ss["Normal"], fontName="Body-Bold", fontSize=10.6, leading=14,
        textColor=INK, spaceBefore=10, spaceAfter=3,
    )
    s["body"] = ParagraphStyle(
        "body", parent=ss["Normal"], fontName="Body", fontSize=9.7, leading=14.6,
        textColor=BODY_INK, spaceAfter=7, alignment=TA_JUSTIFY,
    )
    s["bullet"] = ParagraphStyle(
        "bullet", parent=s["body"], alignment=0, spaceAfter=3.5,
    )
    s["code"] = ParagraphStyle(
        "code", parent=ss["Normal"], fontName="Mono", fontSize=8.2, leading=11.8,
        textColor=CODE_INK, spaceAfter=0,
    )
    s["boxlabel"] = ParagraphStyle(
        "boxlabel", parent=ss["Normal"], fontName="Body-Bold", fontSize=7.6, leading=10,
        textColor=MUTED, spaceAfter=3,
    )
    s["boxbody"] = ParagraphStyle(
        "boxbody", parent=ss["Normal"], fontName="Body", fontSize=9.4, leading=14,
        textColor=BODY_INK, spaceAfter=5,
    )
    s["th"] = ParagraphStyle(
        "th", parent=ss["Normal"], fontName="Body-Bold", fontSize=8.7, leading=11.6,
        textColor=colors.white,
    )
    s["td"] = ParagraphStyle(
        "td", parent=ss["Normal"], fontName="Body", fontSize=8.7, leading=11.8,
        textColor=BODY_INK,
    )
    s["tdb"] = ParagraphStyle(
        "tdb", parent=s["td"], fontName="Body-Bold",
    )
    s["caption"] = ParagraphStyle(
        "caption", parent=ss["Normal"], fontName="Body-Italic", fontSize=8.6,
        leading=12, textColor=MUTED, spaceAfter=8,
    )
    s["toc"] = ParagraphStyle(
        "toc", parent=ss["Normal"], fontName="Body", fontSize=9.6, leading=15.5,
        textColor=BODY_INK,
    )
    s["cover_meta"] = ParagraphStyle(
        "cover_meta", parent=ss["Normal"], fontName="Body", fontSize=9.2, leading=14,
        textColor=MUTED, alignment=TA_CENTER,
    )
    return s


# --------------------------------------------------------------------------
# Flowable builders
# --------------------------------------------------------------------------

CONTENT_W = A4[0] - 40 * mm


def para(text, style):
    return Paragraph(inline(text), style)


def code_block(text, accent):
    lines = text.strip("\n").rstrip()
    rows = [[Paragraph(
        inline_code_lines(lines), ParagraphStyle(
            "cb", fontName="Mono", fontSize=8.2, leading=12.2, textColor=CODE_INK))]]
    t = Table(rows, colWidths=[CONTENT_W])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), CODE_BG),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LINEBEFORE", (0, 0), (0, -1), 2.2, accent),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return t


def inline_code_lines(text):
    """Escape code and keep line breaks; comments get a muted colour."""
    out = []
    for line in text.split("\n"):
        esc = line.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        esc = esc.replace(" ", "&nbsp;")
        if line.lstrip().startswith("#"):
            esc = '<font color="#7a869a">%s</font>' % esc
        out.append(esc)
    return "<br/>".join(out)


def box(kind, body_lines, styles, title=None):
    label, bg, border = BOX_KINDS[kind]
    inner = [para(title or label, styles["boxlabel"])]
    for i, line in enumerate(body_lines):
        st = styles["boxbody"]
        if i == len(body_lines) - 1:
            st = ParagraphStyle("last", parent=st, spaceAfter=0)
        inner.append(para(line, st))
    t = Table([[inner]], colWidths=[CONTENT_W])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 2.6, border),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return t


def table_block(headers, rows, styles, accent, widths=None):
    data = [[Paragraph(inline(h), styles["th"]) for h in headers]]
    for r in rows:
        data.append([Paragraph(inline(str(c)), styles["td"]) for c in r])
    if widths:
        total = sum(widths)
        colw = [CONTENT_W * w / total for w in widths]
    else:
        colw = [CONTENT_W / len(headers)] * len(headers)
    t = Table(data, colWidths=colw, repeatRows=1)
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), accent),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 5.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5.5),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, -2), 0.5, RULE),
        ("BOX", (0, 0), (-1, -1), 0.6, RULE),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            style.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#fafbfc")))
    t.setStyle(TableStyle(style))
    return t


def bullets(items, styles, accent, numbered=False):
    flow = [ListItem(para(i, styles["bullet"]), leftIndent=14) for i in items]
    return ListFlowable(
        flow,
        bulletType="1" if numbered else "bullet",
        start="1" if numbered else None,
        bulletFontName="Body-Bold" if numbered else "Body",
        bulletFontSize=9 if numbered else 5.5,
        bulletColor=accent,
        bulletOffsetY=0 if numbered else -2.2,
        leftIndent=15,
        bulletDedent=11,
        spaceAfter=8,
    )


def terms_block(pairs, styles, accent):
    rows = []
    for term, definition in pairs:
        rows.append([Paragraph(inline(term), styles["tdb"]),
                     Paragraph(inline(definition), styles["td"])])
    t = Table(rows, colWidths=[CONTENT_W * 0.26, CONTENT_W * 0.74])
    t.setStyle(TableStyle([
        ("LEFTPADDING", (0, 0), (0, -1), 0),
        ("LEFTPADDING", (1, 0), (1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 4.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, -2), 0.5, RULE),
        ("LINEBEFORE", (1, 0), (1, -1), 1.6, accent),
    ]))
    return t


def qa_block(pairs, styles, accent):
    flow = []
    ans_style = ParagraphStyle("ans", parent=styles["bullet"], leftIndent=15,
                               fontName="Body-Italic", textColor=MUTED, spaceAfter=9)
    for i, (q, a) in enumerate(pairs):
        flow.append(KeepTogether([
            para("**Q%d.** %s" % (i + 1, q), styles["bullet"]),
            para(a, ans_style),
        ]))
    return flow


# --------------------------------------------------------------------------
# Document assembly
# --------------------------------------------------------------------------

class NotesDoc(BaseDocTemplate):
    def __init__(self, path, doc_title, accent, **kw):
        super().__init__(path, pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm,
                         topMargin=20 * mm, bottomMargin=18 * mm,
                         title=doc_title, author="ML-For-Beginners study notes", **kw)
        self.doc_title = doc_title
        self.accent = accent
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="n")
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame]),
            PageTemplate(id="body", frames=[frame], onPage=self._decorate),
        ])

    def _decorate(self, canv, doc):
        canv.saveState()
        y = A4[1] - 14 * mm
        canv.setFont("Body", 7.6)
        canv.setFillColor(MUTED)
        canv.drawString(20 * mm, y, self.doc_title)
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.5)
        canv.line(20 * mm, y - 3.5 * mm, A4[0] - 20 * mm, y - 3.5 * mm)

        fy = 12 * mm
        canv.setFillColor(self.accent)
        canv.rect(20 * mm, fy + 3.2 * mm, 9 * mm, 1.1, stroke=0, fill=1)
        canv.setFillColor(MUTED)
        canv.setFont("Body", 7.6)
        canv.drawString(32 * mm, fy + 2.6 * mm, "ML-For-Beginners")
        canv.setFont("Body-Bold", 8.4)
        canv.setFillColor(INK)
        canv.drawRightString(A4[0] - 20 * mm, fy + 2.6 * mm, str(doc.page))
        canv.restoreState()


def cover(doc_meta, styles, accent):
    flow = [Spacer(1, 34 * mm)]
    bar = Table([[""]], colWidths=[26 * mm], rowHeights=[2.6])
    bar.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), accent)]))
    flow += [bar, Spacer(1, 7 * mm)]
    flow.append(para(doc_meta["eyebrow"].upper(), styles["eyebrow"]))
    flow.append(para(doc_meta["title"], styles["title"]))
    flow.append(Spacer(1, 3 * mm))
    flow.append(para(doc_meta["subtitle"], styles["subtitle"]))
    flow.append(Spacer(1, 10 * mm))

    if doc_meta.get("toc"):
        rows = [[Paragraph(inline(n), styles["tdb"]),
                 Paragraph(inline(t), styles["td"])] for n, t in doc_meta["toc"]]
        t = Table(rows, colWidths=[CONTENT_W * 0.12, CONTENT_W * 0.88])
        t.setStyle(TableStyle([
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("LEFTPADDING", (1, 0), (1, -1), 6),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TEXTCOLOR", (0, 0), (0, -1), accent),
            ("LINEBELOW", (0, 0), (-1, -2), 0.4, RULE),
        ]))
        flow += [para("CONTENTS", styles["eyebrow"]), t]

    flow.append(Spacer(1, 12 * mm))
    if doc_meta.get("cover_note"):
        flow.append(box("repo", doc_meta["cover_note"], styles,
                        title=doc_meta.get("cover_note_title", "IN THIS REPO")))
    flow.append(NextPageTemplate("body"))
    flow.append(PageBreak())
    return flow


def render(blocks, styles, accent):
    flow = []
    for b in blocks:
        kind = b[0]
        if kind == "h1":
            flow.append(para(b[1], styles["h1"]))
            r = Table([[""]], colWidths=[CONTENT_W], rowHeights=[1.6])
            r.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), accent)]))
            flow += [r, Spacer(1, 5)]
        elif kind == "h2":
            flow.append(para(b[1], styles["h2"]))
        elif kind == "h3":
            flow.append(para(b[1], styles["h3"]))
        elif kind == "p":
            flow.append(para(b[1], styles["body"]))
        elif kind == "cap":
            flow.append(para(b[1], styles["caption"]))
        elif kind == "bul":
            flow.append(bullets(b[1], styles, accent))
        elif kind == "num":
            flow.append(bullets(b[1], styles, accent, numbered=True))
        elif kind == "code":
            flow += [code_block(b[1], accent), Spacer(1, 9)]
        elif kind == "box":
            flow += [box(b[1], b[2], styles, title=b[3] if len(b) > 3 else None),
                     Spacer(1, 9)]
        elif kind == "table":
            widths = b[3] if len(b) > 3 else None
            flow += [table_block(b[1], b[2], styles, accent, widths), Spacer(1, 10)]
        elif kind == "terms":
            flow += [terms_block(b[1], styles, accent), Spacer(1, 10)]
        elif kind == "qa":
            flow += qa_block(b[1], styles, accent)
        elif kind == "space":
            flow.append(Spacer(1, b[1]))
        elif kind == "pagebreak":
            flow.append(PageBreak())
        elif kind == "keep":
            flow.append(KeepTogether(render(b[1], styles, accent)))
        else:
            raise ValueError("unknown block: %r" % (kind,))
    return flow


def build(doc_spec, outdir):
    accent = colors.HexColor(doc_spec["accent"])
    styles = build_styles(accent)
    path = os.path.join(outdir, doc_spec["filename"])
    doc = NotesDoc(path, doc_spec["title"], accent)
    story = cover(doc_spec, styles, accent) + render(doc_spec["blocks"], styles, accent)
    doc.build(story)
    return path


def main():
    register_fonts()
    from content import DOCS

    only = sys.argv[1] if len(sys.argv) > 1 else None
    built = []
    for spec in DOCS:
        if only and not spec["filename"].startswith(only):
            continue
        built.append(build(spec, HERE))
    for p in built:
        print("%8.1f KB  %s" % (os.path.getsize(p) / 1024, os.path.basename(p)))
    if not built:
        print("nothing matched %r" % only)


if __name__ == "__main__":
    main()
