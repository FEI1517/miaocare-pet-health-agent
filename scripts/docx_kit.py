# -*- coding: utf-8 -*-
"""python-docx 排版工具箱：字体、配色、表格、提示框、页眉页脚与题注。"""
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_TAB_ALIGNMENT
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

FONT = "Microsoft YaHei"
FONT_SERIF = "SimSun"
INK = "3D2C32"
INK_SOFT = "5D4650"
MUTED = "8A7780"
TEAL = "A94870"
TEAL_DEEP = "74324F"
TEAL_SOFT = "FBEDF3"
TEAL_SOFT_2 = "FDF6F8"
AMBER = "D98C42"
AMBER_SOFT = "FDF3E2"
CORAL = "D9665F"
CORAL_SOFT = "FDEFEA"
CREAM = "FAF7EF"
LINE = "F0DDD9"
WHITE = "FFFFFF"

def rgb(hexstr):
    return RGBColor(int(hexstr[0:2], 16), int(hexstr[2:4], 16), int(hexstr[4:6], 16))

def set_run_font(run, size=None, bold=None, color=None, font=FONT, italic=None):
    run.font.name = font
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.rFonts
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), font)
    rFonts.set(qn("w:hAnsi"), font)
    rFonts.set(qn("w:eastAsia"), font)
    rFonts.set(qn("w:cs"), font)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold
    if italic is not None:
        run.font.italic = italic
    if color:
        run.font.color.rgb = rgb(color)
    return run

def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:shd")):
        tcPr.remove(old)
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)

def set_cell_margins(cell, top=80, start=110, bottom=80, end=110):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = tcPr.first_child_found_in("w:tcMar")
    if tcMar is None:
        tcMar = OxmlElement("w:tcMar")
        tcPr.append(tcMar)
    for m, v in [("top", top), ("start", start), ("bottom", bottom), ("end", end), ("left", start), ("right", end)]:
        node = tcMar.find(qn("w:" + m))
        if node is None:
            node = OxmlElement("w:" + m)
            tcMar.append(node)
        node.set(qn("w:w"), str(v))
        node.set(qn("w:type"), "dxa")

def set_cell_border(cell, **kwargs):
    """kwargs: top/bottom/left/right={'sz':8,'color':'DCE7E0','val':'single'}"""
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = tcPr.first_child_found_in("w:tcBorders")
    if tcBorders is None:
        tcBorders = OxmlElement("w:tcBorders")
        tcPr.append(tcBorders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        if edge in kwargs:
            tag = "w:" + edge
            el = tcBorders.find(qn(tag))
            if el is None:
                el = OxmlElement(tag)
                tcBorders.append(el)
            for k in ["val", "sz", "space", "color"]:
                if k in kwargs[edge]:
                    el.set(qn("w:" + k), str(kwargs[edge][k]))

def set_table_borders(table, color=LINE, sz=6, inside=True):
    tblPr = table._tbl.tblPr
    tblBorders = tblPr.first_child_found_in("w:tblBorders")
    if tblBorders is None:
        tblBorders = OxmlElement("w:tblBorders")
        tblPr.append(tblBorders)
    edges = ["top", "left", "bottom", "right"] + (["insideH", "insideV"] if inside else [])
    for edge in edges:
        el = OxmlElement("w:" + edge)
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), str(sz))
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)
        tblBorders.append(el)

def no_table_borders(table):
    tblPr = table._tbl.tblPr
    for old in tblPr.findall(qn("w:tblBorders")):
        tblPr.remove(old)
    tblBorders = OxmlElement("w:tblBorders")
    for edge in ["top", "left", "bottom", "right", "insideH", "insideV"]:
        el = OxmlElement("w:" + edge)
        el.set(qn("w:val"), "nil")
        tblBorders.append(el)
    # CT_TblPr 是有顺序的：tblBorders 必须位于 tblLayout/tblLook 等之前，否则部分渲染器会忽略 nil。
    anchor = tblPr.find(qn("w:tblLayout"))
    if anchor is None:
        anchor = tblPr.find(qn("w:tblLook"))
    if anchor is not None:
        anchor.addprevious(tblBorders)
    else:
        tblPr.append(tblBorders)

def set_table_fixed(table, widths_cm):
    table.autofit = False
    tblPr = table._tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)
    # tblW
    tblW = tblPr.first_child_found_in("w:tblW")
    if tblW is None:
        tblW = OxmlElement("w:tblW")
        tblPr.append(tblW)
    tblW.set(qn("w:w"), str(int(sum(widths_cm) * 567)))
    tblW.set(qn("w:type"), "dxa")
    grid = table._tbl.tblGrid
    cols = grid.findall(qn("w:gridCol"))
    for i, gc in enumerate(cols):
        if i < len(widths_cm):
            gc.set(qn("w:w"), str(int(widths_cm[i] * 567)))
    for row in table.rows:
        for i, cell in enumerate(row.cells):
            if i < len(widths_cm):
                cell.width = Cm(widths_cm[i])

def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    trPr.append(el)

def cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:cantSplit")
    el.set(qn("w:val"), "true")
    trPr.append(el)

def paragraph_shading(paragraph, fill):
    pPr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    pPr.append(shd)

def paragraph_bottom_border(paragraph, color=LINE, sz=6, space=4):
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(sz))
    bottom.set(qn("w:space"), str(space))
    bottom.set(qn("w:color"), color)
    pBdr.append(bottom)
    pPr.append(pBdr)

def add_field(paragraph, instr):
    run = paragraph.add_run()
    fldChar = OxmlElement("w:fldChar")
    fldChar.set(qn("w:fldCharType"), "begin")
    instrText = OxmlElement("w:instrText")
    instrText.set(qn("xml:space"), "preserve")
    instrText.text = f" {instr} "
    fldChar2 = OxmlElement("w:fldChar")
    fldChar2.set(qn("w:fldCharType"), "separate")
    fldChar3 = OxmlElement("w:fldChar")
    fldChar3.set(qn("w:fldCharType"), "end")
    run._r.append(fldChar)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)
    return run

def add_hyperlink(paragraph, url, text, color=TEAL, underline=True, size=8.8):
    part = paragraph.part
    r_id = part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    new_run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rFonts = OxmlElement("w:rFonts")
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia"):
        rFonts.set(qn(a), FONT)
    rPr.append(rFonts)
    c = OxmlElement("w:color"); c.set(qn("w:val"), color); rPr.append(c)
    if underline:
        u = OxmlElement("w:u"); u.set(qn("w:val"), "single"); rPr.append(u)
    sz = OxmlElement("w:sz"); sz.set(qn("w:val"), str(int(size * 2))); rPr.append(sz)
    new_run.append(rPr)
    t = OxmlElement("w:t"); t.text = text; t.set(qn("xml:space"), "preserve"); new_run.append(t)
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)
    return hyperlink

class DocBuilder:
    def __init__(self, header_left="", header_right="", footer_note="", margin=2.0, cover_different=True):
        self.doc = Document()
        self.margin = margin
        self.content_width = 21.0 - 2 * margin
        self._setup_page()
        self._setup_styles()
        self._setup_header_footer(header_left, header_right, footer_note, cover_different)

    def _setup_page(self):
        sec = self.doc.sections[0]
        sec.page_width = Cm(21.0)
        sec.page_height = Cm(29.7)
        sec.left_margin = sec.right_margin = Cm(self.margin)
        sec.top_margin = Cm(2.05)
        sec.bottom_margin = Cm(1.9)
        sec.header_distance = Cm(0.9)
        sec.footer_distance = Cm(0.85)

    def _setup_styles(self):
        styles = self.doc.styles
        normal = styles["Normal"]
        normal.font.name = FONT
        normal.font.size = Pt(10.3)
        normal.font.color.rgb = rgb("29443D")
        rpr = normal.element.get_or_add_rPr()
        rfonts = rpr.rFonts
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts"); rpr.insert(0, rfonts)
        for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
            rfonts.set(qn(a), FONT)
        normal.paragraph_format.line_spacing = 1.62
        normal.paragraph_format.space_after = Pt(4.5)
        normal.paragraph_format.space_before = Pt(0)
        for name, size, color, before, after in [("Heading 1", 19, TEAL_DEEP, 4, 12), ("Heading 2", 14, "9D426A", 14, 6), ("Heading 3", 11.5, "9A6527", 10, 4)]:
            st = styles[name]
            st.font.name = FONT
            st.font.size = Pt(size)
            st.font.bold = True
            st.font.italic = False
            st.font.color.rgb = rgb(color)
            r = st.element.get_or_add_rPr()
            rf = r.rFonts
            if rf is None:
                rf = OxmlElement("w:rFonts"); r.insert(0, rf)
            for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
                rf.set(qn(a), FONT)
            st.paragraph_format.space_before = Pt(before)
            st.paragraph_format.space_after = Pt(after)
            st.paragraph_format.keep_with_next = True
            st.paragraph_format.line_spacing = 1.28
        # 自定义题注样式
        if "PG Caption" not in styles:
            cap = styles.add_style("PG Caption", WD_STYLE_TYPE.PARAGRAPH)
            cap.base_style = styles["Normal"]
            cap.font.size = Pt(8.8)
            cap.font.color.rgb = rgb(MUTED)
            cap.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            cap.paragraph_format.line_spacing = 1.35
            cap.paragraph_format.space_before = Pt(4)
            cap.paragraph_format.space_after = Pt(9)
        if "PG Small" not in styles:
            small = styles.add_style("PG Small", WD_STYLE_TYPE.PARAGRAPH)
            small.base_style = styles["Normal"]
            small.font.size = Pt(8.7)
            small.font.color.rgb = rgb(MUTED)
            small.paragraph_format.line_spacing = 1.55
            small.paragraph_format.space_after = Pt(2)
        if "PG Code" not in styles:
            code = styles.add_style("PG Code", WD_STYLE_TYPE.PARAGRAPH)
            code.base_style = styles["Normal"]
            code.font.name = "Consolas"
            code.font.size = Pt(8.1)
            code.font.color.rgb = rgb("315B52")
            code.paragraph_format.line_spacing = 1.36
            code.paragraph_format.space_after = Pt(0)
            r = code.element.get_or_add_rPr()
            rf = OxmlElement("w:rFonts")
            for a in ("w:ascii", "w:hAnsi", "w:eastAsia"):
                rf.set(qn(a), "Consolas" if a != "w:eastAsia" else FONT)
            r.insert(0, rf)

    def _setup_header_footer(self, left, right, footer_note, cover_different):
        sec = self.doc.sections[0]
        sec.different_first_page_header_footer = cover_different
        header = sec.header
        p = header.paragraphs[0]
        p.text = ""
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.tab_stops.clear_all()
        p.paragraph_format.tab_stops.add_tab_stop(Cm(self.content_width), WD_TAB_ALIGNMENT.RIGHT)
        if left:
            set_run_font(p.add_run(left), 8.1, False, MUTED)
        if right:
            set_run_font(p.add_run("\t" + right), 8.1, False, MUTED)
        paragraph_bottom_border(p, color="EAD4DA", sz=6, space=4)
        footer = sec.footer
        fp = footer.paragraphs[0]
        fp.text = ""
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        fp.paragraph_format.space_before = Pt(0)
        fp.paragraph_format.space_after = Pt(0)
        if footer_note:
            set_run_font(fp.add_run(footer_note + "    ·    "), 8, False, "8A9B93")
        set_run_font(fp.add_run("第 "), 8.2, False, "7B8F86")
        r = add_field(fp, "PAGE"); set_run_font(r, 8.2, True, TEAL)
        set_run_font(fp.add_run(" 页 / 共 "), 8.2, False, "7B8F86")
        r = add_field(fp, "NUMPAGES"); set_run_font(r, 8.2, True, TEAL)
        set_run_font(fp.add_run(" 页"), 8.2, False, "7B8F86")
        # 打开时自动更新页码等域
        settings = self.doc.settings.element
        update = OxmlElement("w:updateFields"); update.set(qn("w:val"), "true")
        settings.append(update)

    def para(self, text="", size=None, bold=False, color=None, align=None, before=None, after=None, line=None, indent_first=None, style=None, italic=False, keep_with_next=False):
        p = self.doc.add_paragraph(style=style) if style else self.doc.add_paragraph()
        if align == "center": p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif align == "right": p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        elif align == "justify": p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        pf = p.paragraph_format
        if before is not None: pf.space_before = Pt(before)
        if after is not None: pf.space_after = Pt(after)
        if line is not None: pf.line_spacing = line
        if indent_first is not None: pf.first_line_indent = Cm(indent_first)
        if keep_with_next: pf.keep_with_next = True
        if text:
            r = p.add_run(text)
            set_run_font(r, size, bold, color, italic=italic)
        return p

    def rich(self, parts, size=None, color=None, after=None, before=None, line=None, align=None, style=None):
        """parts: [('text', {'bold':True,'color':TEAL,'size':10}), ...]"""
        p = self.doc.add_paragraph(style=style) if style else self.doc.add_paragraph()
        if align == "center": p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif align == "justify": p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if after is not None: p.paragraph_format.space_after = Pt(after)
        if before is not None: p.paragraph_format.space_before = Pt(before)
        if line is not None: p.paragraph_format.line_spacing = line
        for text, opts in parts:
            r = p.add_run(text)
            set_run_font(r, opts.get("size", size), opts.get("bold", False), opts.get("color", color), italic=opts.get("italic"))
        return p

    def bullets(self, items, color=INK_SOFT, size=9.9, indent=0.55, after=3.2, bullet="•", bullet_color=None):
        for item in items:
            p = self.doc.add_paragraph()
            pf = p.paragraph_format
            pf.left_indent = Cm(indent + 0.35)
            pf.first_line_indent = Cm(-0.35)
            pf.space_after = Pt(after)
            pf.line_spacing = 1.58
            r = p.add_run(bullet + "  ")
            set_run_font(r, size, True, bullet_color or TEAL)
            if isinstance(item, tuple):
                lead, rest = item
                set_run_font(p.add_run(lead), size, True, INK)
                set_run_font(p.add_run(rest), size, False, color)
            else:
                set_run_font(p.add_run(item), size, False, color)

    def numbered(self, items, size=9.9, color=INK_SOFT, after=3.6):
        for i, item in enumerate(items, 1):
            p = self.doc.add_paragraph()
            pf = p.paragraph_format
            pf.left_indent = Cm(0.85); pf.first_line_indent = Cm(-0.6)
            pf.space_after = Pt(after); pf.line_spacing = 1.6
            r = p.add_run(f"{i:02d}  ")
            set_run_font(r, size - 0.8, True, AMBER)
            if isinstance(item, tuple):
                lead, rest = item
                set_run_font(p.add_run(lead), size, True, INK)
                set_run_font(p.add_run(rest), size, False, color)
            else:
                set_run_font(p.add_run(item), size, False, color)

    def h1(self, text, number=None, page_break=True):
        if page_break:
            self.doc.add_page_break()
        if number:
            p = self.doc.add_paragraph(style="Heading 1")
            set_run_font(p.add_run(f"{number}  "), 19, True, AMBER)
            set_run_font(p.add_run(text), 19, True, TEAL_DEEP)
        else:
            p = self.doc.add_paragraph(text, style="Heading 1")
            for r in p.runs:
                set_run_font(r, 19, True, TEAL_DEEP)
        paragraph_bottom_border(p, color="EBCDD9", sz=8, space=5)
        return p

    def h2(self, text, number=None):
        p = self.doc.add_paragraph(style="Heading 2")
        if number and not text.startswith(str(number)):
            r = p.add_run(f"{number}  "); set_run_font(r, 14, True, AMBER)
        r = p.add_run(text); set_run_font(r, 14, True, "9D426A")
        return p

    def h3(self, text):
        p = self.doc.add_paragraph(style="Heading 3")
        r = p.add_run(text); set_run_font(r, 11.5, True, "9A6527")
        return p

    def spacer(self, pt=4):
        p = self.doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(0); p.paragraph_format.line_spacing = 1
        r = p.add_run(""); set_run_font(r, pt, False)
        return p

    def page_break(self):
        self.doc.add_page_break()

    def image(self, path, width_cm=None, caption=None, keep=True):
        width_cm = width_cm or (self.content_width - 0.25)
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.keep_with_next = bool(caption) and keep
        p.paragraph_format.line_spacing = 1
        run = p.add_run()
        run.add_picture(str(path), width=Cm(width_cm))
        if caption:
            cp = self.doc.add_paragraph(style="PG Caption")
            cp.add_run(caption)
        return p

    def callout(self, title, body_lines, fill=TEAL_SOFT, border="BDDFD3", title_color=TEAL_DEEP, icon="◆", width_cm=None):
        width_cm = width_cm or self.content_width
        table = self.doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_table_fixed(table, [width_cm])
        cell = table.cell(0, 0)
        shade(cell, fill)
        set_cell_margins(cell, top=130, start=180, bottom=125, end=170)
        set_cell_border(cell, left={"val": "single", "sz": 22, "color": border}, top={"val": "single", "sz": 4, "color": fill}, bottom={"val": "single", "sz": 4, "color": fill}, right={"val": "single", "sz": 4, "color": fill})
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.45
        set_run_font(p.add_run(f"{icon}  "), 10.2, True, title_color)
        set_run_font(p.add_run(title), 10.4, True, title_color)
        for line in (body_lines if isinstance(body_lines, list) else [body_lines]):
            pp = cell.add_paragraph()
            pp.paragraph_format.space_after = Pt(1.5)
            pp.paragraph_format.line_spacing = 1.62
            set_run_font(pp.add_run(line), 9.45, False, "5D4650")
        self.spacer(5)
        return table

    def table(self, headers, rows, widths, header_fill=TEAL_DEEP, header_color=WHITE, font_size=9.0, header_size=9.1, zebra=True, first_col_bold=False, first_col_color=None, align_center_cols=None, keep_rows=True, cell_colors=None):
        align_center_cols = align_center_cols or []
        table = self.doc.add_table(rows=1, cols=len(headers))
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_table_fixed(table, widths)
        set_table_borders(table, color="DCE7E0", sz=5)
        hdr = table.rows[0]
        repeat_header(hdr)
        cant_split(hdr)
        for i, h in enumerate(headers):
            cell = hdr.cells[i]
            shade(cell, header_fill)
            set_cell_margins(cell, top=85, bottom=85, start=85, end=85)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0); p.paragraph_format.line_spacing = 1.35
            if i in align_center_cols: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(str(h)); set_run_font(r, header_size, True, header_color)
        for ri, rowdata in enumerate(rows):
            row = table.add_row()
            if keep_rows: cant_split(row)
            for ci, val in enumerate(rowdata):
                cell = row.cells[ci]
                fill = None
                if cell_colors and (ri, ci) in cell_colors: fill = cell_colors[(ri, ci)]
                elif cell_colors and (ri, None) in cell_colors: fill = cell_colors[(ri, None)]
                elif zebra and ri % 2 == 1: fill = "FDF7F8"
                if fill: shade(cell, fill)
                set_cell_margins(cell, top=65, bottom=65, start=80, end=80)
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                p = cell.paragraphs[0]
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.47
                if ci in align_center_cols: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                text_val = str(val)
                # 支持单元格内加粗前缀：**lead**rest
                if text_val.startswith("**") and "**" in text_val[2:]:
                    lead, rest = text_val[2:].split("**", 1)
                    set_run_font(p.add_run(lead), font_size, True, first_col_color or INK)
                    set_run_font(p.add_run(rest), font_size, False, INK_SOFT)
                else:
                    set_run_font(p.add_run(text_val), font_size, bool(first_col_bold and ci == 0), (first_col_color or TEAL_DEEP) if ci == 0 and first_col_bold else INK_SOFT)
        self.spacer(6)
        return table

    def code_block(self, lines, fill="F2F7F4", font_size=8.1):
        table = self.doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_table_fixed(table, [self.content_width])
        cell = table.cell(0, 0)
        shade(cell, fill)
        set_cell_margins(cell, top=115, bottom=115, start=160, end=150)
        set_cell_border(cell, left={"val": "single", "sz": 10, "color": "C97D9D"}, top={"val": "single", "sz": 4, "color": "F0DCE3"}, bottom={"val": "single", "sz": 4, "color": "F0DCE3"}, right={"val": "single", "sz": 4, "color": "F0DCE3"})
        first = True
        for line in lines:
            p = cell.paragraphs[0] if first else cell.add_paragraph()
            first = False
            p.paragraph_format.space_after = Pt(0); p.paragraph_format.space_before = Pt(0); p.paragraph_format.line_spacing = 1.42
            set_run_font(p.add_run(line), font_size, False, "5A3D4A", font="Consolas")
        self.spacer(6)
        return table

    def save(self, path):
        self.doc.save(str(path))
