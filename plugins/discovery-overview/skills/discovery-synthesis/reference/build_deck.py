#!/usr/bin/env python3
"""Build the discovery summary deck from a JSON file, in the organization's brand.

Usage: python3 build_deck.py deck.json out.pptx

Needs python-pptx (installed in Claude, ChatGPT and Copilot code tools). The JSON shape:

{
  "brand": {"primary": "#0E5E6F", "ink": "#1D2A33", "headingFont": "Georgia", "bodyFont": "Arial",
            "logo": "logo.png"},              # all optional; logo is a file path
  "org": "Organization name", "date": "9 December 2026",
  "slides": [
    {"layout": "title", "title": "...", "subtitle": "..."},
    {"layout": "points", "title": "...", "points": ["...", "..."], "notes": "..."},
    {"layout": "figures", "title": "...", "figures": [{"value": "7,000", "label": "members"}],
     "points": ["..."], "notes": "..."},
    {"layout": "table", "title": "...", "columns": ["Team", "Step", "Progress"],
     "rows": [["Member services", "Adopt", "About 25%; goal 70%"]], "notes": "..."},
    {"layout": "steps", "title": "...", "rows": [["Member services", "Adopt", "About 25%; goal 70%"]],
     "notes": "..."},                         # rows: team, step, progress[, next step]
    {"layout": "shortlist", "title": "...", "items": [{"n": 1, "name": "...", "step": "Adopt",
     "detail": "..."}], "notes": "..."},
    {"layout": "image", "title": "...", "image": "operating-model.png", "notes": "..."}
  ]
}
Titles are full sentences that state the takeaway. Keep bullets under about 15 words.
"""
import json
import sys
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from lxml import etree
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

W, H = Inches(13.333), Inches(7.5)
M = Inches(0.7)


def rgb(hex_, default):
    h = (hex_ or default).lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def mix(c: RGBColor, share: float) -> RGBColor:
    """share of the color, the rest white."""
    return RGBColor(*[round(v * share + 255 * (1 - share)) for v in (c[0], c[1], c[2])])


class Deck:
    def __init__(self, spec):
        b = spec.get("brand") or {}
        self.primary = rgb(b.get("primary"), "#2B4C7E")
        self.ink = rgb(b.get("ink"), "#1F2933")
        self.muted = RGBColor(0x61, 0x6E, 0x7C)
        self.rule = RGBColor(0xD9, 0xDE, 0xE4)
        self.head = b.get("headingFont") or "Georgia"
        self.body = b.get("bodyFont") or "Arial"
        self.logo = b.get("logo") or ""
        self.steps = {"Adopt": mix(self.primary, .38), "Redesign": mix(self.primary, .70), "Compete": self.primary}
        self.org, self.date = spec.get("org", ""), spec.get("date", "")
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = W, H
        self.n = 0

    # helpers
    def text(self, slide, x, y, w, h, s, size=16, bold=False, color=None, font=None, align=None):
        tb = slide.shapes.add_textbox(x, y, w, h)
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        if align:
            p.alignment = align
        r = p.add_run()
        r.text = s
        r.font.size, r.font.bold = Pt(size), bold
        r.font.color.rgb = color or self.ink
        r.font.name = font or self.body
        return tf

    def line(self, slide, x, y, w, color, weight=1.0):
        ln = slide.shapes.add_connector(1, x, y, x + w, y)
        ln.line.color.rgb = color
        ln.line.width = Pt(weight)

    def dot(self, slide, x, y, d, color, label=""):
        s = slide.shapes.add_shape(9, x, y, d, d)  # oval
        s.fill.solid()
        s.fill.fore_color.rgb = color
        s.line.fill.background()
        s.shadow.inherit = False
        if label:
            tf = s.text_frame
            tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            r = p.add_run()
            r.text = str(label)
            r.font.size, r.font.bold, r.font.name = Pt(12), True, self.body
            r.font.color.rgb = self.ink if color == self.steps["Adopt"] else RGBColor(255, 255, 255)

    def new(self, title, notes=""):
        self.n += 1
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        logo_w = 0
        if self.logo and Path(self.logo).exists():
            # Small corner logo: at most 0.4 in tall and 1.8 in wide, right-aligned to the margin.
            pic = s.shapes.add_picture(self.logo, 0, Inches(0.55), height=Inches(0.4))
            if pic.width > Inches(1.8):
                pic.height = int(pic.height * Inches(1.8) / pic.width)
                pic.width = Inches(1.8)
            pic.left = W - M - pic.width
            logo_w = pic.width + Inches(0.4)
        self.text(s, M, Inches(0.55), W - 2 * M - logo_w, Inches(1.2), title, 26, False, self.ink, self.head)
        self.line(s, M, Inches(1.62), Inches(1.2), self.primary, 2.25)
        self.text(s, M, H - Inches(0.5), Inches(8), Inches(0.3), f"{self.org} · AI discovery summary", 10, color=self.muted)
        self.text(s, W - M - Inches(1), H - Inches(0.5), Inches(1), Inches(0.3), str(self.n), 10, color=self.muted, align=PP_ALIGN.RIGHT)
        if notes:
            s.notes_slide.notes_text_frame.text = notes
        return s

    def bullets(self, slide, x, y, w, h, points, size=18):
        tb = slide.shapes.add_textbox(x, y, w, h)
        tf = tb.text_frame
        tf.word_wrap = True
        for i, pt in enumerate(points):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.space_after = Pt(12)
            r = p.add_run()
            r.text = "–  " + pt
            r.font.size, r.font.name = Pt(size), self.body
            r.font.color.rgb = self.ink

    def table(self, slide, columns, rows, y=Inches(2.0), widths=None, step_col=None):
        n_r, n_c = len(rows) + 1, len(columns)
        row_h = Inches(0.42)
        shp = slide.shapes.add_table(n_r, n_c, M, y, W - 2 * M, row_h * n_r)
        tbl = shp.table
        tbl.first_row = False
        tblPr = shp._element.graphic.graphicData.tbl.tblPr
        tblPr.set("bandRow", "0")
        if widths:
            total = sum(widths)
            for i, wd in enumerate(widths):
                tbl.columns[i].width = Emu(int((W - 2 * M) * wd / total))
        for r in range(n_r):
            for c in range(n_c):
                cell = tbl.cell(r, c)
                cell.fill.background()
                cell.margin_left = Inches(0.08)
                cell.margin_top = cell.margin_bottom = Inches(0.05)
                val = columns[c] if r == 0 else str(rows[r - 1][c])
                tf = cell.text_frame
                tf.word_wrap = True
                p = tf.paragraphs[0]
                p.text = ""
                run = p.add_run()
                run.text = val
                run.font.name = self.body
                run.font.size = Pt(13 if r == 0 else 14)
                run.font.bold = r == 0
                run.font.color.rgb = self.muted if r == 0 else self.ink
                if r > 0 and step_col is not None and c == step_col and val in self.steps:
                    run.font.color.rgb = self.steps[val] if val != "Adopt" else mix(self.primary, .6)
                    run.font.bold = True
        # Cell borders: a dark rule under the header row, a light rule under every other row, nothing
        # else. In tcPr the border elements (lnL, lnR, lnT, lnB) must come before the fill, or
        # PowerPoint ignores them, so they are inserted at the start.
        for r in range(n_r):
            for c in range(n_c):
                tcPr = tbl.cell(r, c)._tc.get_or_add_tcPr()
                for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
                    for old in tcPr.findall(qn(tag)):
                        tcPr.remove(old)
                bottom = ("1F2933", "12700") if r == 0 else ("D9DEE4", "9525")
                borders = [("a:lnL", None), ("a:lnR", None), ("a:lnT", None), ("a:lnB", bottom)]
                for i, (tag, spec) in enumerate(borders):
                    ln = etree.Element(qn(tag), w=spec[1] if spec else "0")
                    if spec:
                        sf = etree.SubElement(ln, qn("a:solidFill"))
                        etree.SubElement(sf, qn("a:srgbClr"), val=spec[0])
                    else:
                        etree.SubElement(ln, qn("a:noFill"))
                    tcPr.insert(i, ln)

    # layouts
    def title(self, s):
        self.n += 1
        sl = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        bar = sl.shapes.add_shape(1, 0, 0, Inches(0.28), H)
        bar.fill.solid()
        bar.fill.fore_color.rgb = self.primary
        bar.line.fill.background()
        bar.shadow.inherit = False
        if self.logo and Path(self.logo).exists():
            sl.shapes.add_picture(self.logo, Inches(1.1), Inches(0.9), height=Inches(0.8))
        if not (self.logo and Path(self.logo).exists()):  # the logo already names the organization
            self.text(sl, Inches(1.1), Inches(2.1), Inches(10.5), Inches(0.5), self.org, 18, False, self.primary)
        self.text(sl, Inches(1.1), Inches(2.6), Inches(10.5), Inches(1.8), s["title"], 40, False, self.ink, self.head)
        self.text(sl, Inches(1.1), Inches(4.5), Inches(10.5), Inches(0.8), s.get("subtitle", ""), 18, color=self.muted)
        self.text(sl, Inches(1.1), H - Inches(1.0), Inches(10), Inches(0.4), f"{self.date} · Prepared with Dual Logic", 12, color=self.muted)
        if s.get("notes"):
            sl.notes_slide.notes_text_frame.text = s["notes"]

    def points(self, s):
        sl = self.new(s["title"], s.get("notes", ""))
        self.bullets(sl, M, Inches(2.0), Inches(10.5), Inches(4.8), s.get("points", []))

    def figures(self, s):
        sl = self.new(s["title"], s.get("notes", ""))
        figs = s.get("figures", [])[:5]
        if figs:
            w = (W - 2 * M) / len(figs)
            for i, f in enumerate(figs):
                x = M + int(w * i)
                size = 40 if len(f["value"]) <= 7 else 30
                self.text(sl, x, Inches(2.1), int(w) - Inches(0.3), Inches(0.9), f["value"], size, False, self.primary, self.head)
                self.text(sl, x, Inches(3.1), int(w) - Inches(0.3), Inches(0.9), f["label"], 15, color=self.ink)
                if i:
                    ln = sl.shapes.add_connector(1, x - Inches(0.15), Inches(2.15), x - Inches(0.15), Inches(3.7))
                    ln.line.color.rgb, ln.line.width = self.rule, Pt(1)
        if s.get("points"):
            self.bullets(sl, M, Inches(4.3), Inches(11.5), Inches(2.4), s["points"], 16)

    def table_slide(self, s):
        sl = self.new(s["title"], s.get("notes", ""))
        self.table(sl, s["columns"], s["rows"], widths=s.get("widths"))

    def steps_slide(self, s):
        sl = self.new(s["title"], s.get("notes", ""))
        # legend: three shades, left to right
        x = M
        for k, label in [("Adopt", "Adopt: people use AI in the work they do today"),
                         ("Redesign", "Redesign: we rebuild a process around AI"),
                         ("Compete", "Compete: AI changes what we offer")]:
            self.dot(sl, x, Inches(1.95), Inches(0.18), self.steps[k])
            self.text(sl, x + Inches(0.28), Inches(1.9), Inches(4.2), Inches(0.3), label, 13, color=self.muted)
            x += Inches(4.1) if k != "Adopt" else Inches(4.6)
        rows = s["rows"]
        if rows and len(rows[0]) >= 4:  # team, step, progress, next step
            self.table(sl, ["Team", "Step", "Progress", "Next step"], rows, y=Inches(2.45), widths=[3, 2, 4, 4], step_col=1)
        else:
            self.table(sl, ["Team", "Step", "Progress"], rows, y=Inches(2.45), widths=[3, 2, 7], step_col=1)

    def shortlist(self, s):
        sl = self.new(s["title"], s.get("notes", ""))
        y = Inches(2.0)
        for it in s.get("items", [])[:5]:
            self.dot(sl, M, y + Inches(0.03), Inches(0.36), self.steps.get(it.get("step"), self.primary), it["n"])
            self.text(sl, M + Inches(0.6), y, Inches(10.8), Inches(0.4), it["name"], 18, True)
            self.text(sl, M + Inches(0.6), y + Inches(0.42), Inches(10.8), Inches(0.4),
                      f'{it.get("step", "")} · {it.get("detail", "")}', 14, color=self.muted)
            self.line(sl, M, y + Inches(0.88), W - 2 * M, self.rule, 0.75)
            y += Inches(0.98)

    def image(self, s):
        sl = self.new(s["title"], s.get("notes", ""))
        img = s.get("image")
        if img and Path(img).exists():
            pic = sl.shapes.add_picture(img, M, Inches(1.9), width=W - 2 * M)
            max_h = H - Inches(2.6)
            if pic.height > max_h:  # keep the top of a tall page, cropped to fit
                ratio = max_h / pic.height
                pic.crop_bottom = 1 - ratio
                pic.height = max_h

    def build(self, spec, out):
        for s in spec["slides"]:
            {"title": self.title, "points": self.points, "figures": self.figures, "table": self.table_slide,
             "steps": self.steps_slide, "shortlist": self.shortlist, "image": self.image}[s["layout"]](s)
        self.prs.save(out)


if __name__ == "__main__":
    spec = json.loads(Path(sys.argv[1]).read_text())
    Deck(spec).build(spec, sys.argv[2])
    print("Saved", sys.argv[2])
