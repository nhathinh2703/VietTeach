# -*- coding: utf-8 -*-
r"""
VietTeach - Export Sổ Tay Python 10 (11 Chuyên đề) sang file Word (.docx) chuẩn A4.
- Nguồn dữ liệu: LESSON_PAGES trong generate_11_so_tay_lessons.py
- Đầu ra:
  1. D:\GitHub\VietTeach\so-tay-python\so-tay-python-10.docx
  2. D:\GitHub\VietTeach\lessons\lop-10\cam-nang-tra-cuu-nhanh-python-chu-de-5-bai-16-32.docx
- Cỡ chữ lớn dễ đọc (11.5pt văn bản, 10.5pt code/bảng), toàn bộ ký hiệu/icon dùng
  ký tự chuẩn có mặt 100% trong Arial & Consolas để không bao giờ bị lỗi ô vuông.
"""

import os
import re
import sys
from bs4 import BeautifulSoup, Comment, NavigableString, Tag
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(SCRIPT_DIR)
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from generate_11_so_tay_lessons import LESSON_PAGES


# ==============================================================================
# CHUẨN HÓA KÝ HIỆU / ICON AN TOÀN 100% CHO WORD (ARIAL & CONSOLAS)
# ==============================================================================
SYMBOL_REPLACEMENTS = [
    ("➔", "→"),
    ("👉 ", "► "),
    ("👉", "► "),
    ("✅ Kết quả:", "► Kết quả:"),
    ("✅ ", "[ĐÚNG] "),
    ("❌ ", "[SAI] "),
    ("✔️ ", "■ "),
    ("⚠️ ", "[LƯU Ý] "),
    ("⚠️", "[LƯU Ý]"),
    ("💡 Mẹo", "► Mẹo"),
    ("💡 ", "► "),
    ("💡", "►"),
    ("⏱️ ", "▲ "),
    ("🚫 ", "▲ "),
    ("🛑 ", "■ "),
    ("⏩ ", "► "),
    ("⌨️", ""),
    ("📥", ""),
    ("⚙️ ", "► "),
    ("⚙️", ""),
    ("📒 ", ""),
    ("📑 ", "■ "),
    ("📘 ", ""),
    ("📂 ", ""),
    ("🎯 ", ""),
    ("🧠 ", "► "),
    ("🐍 ", "► "),
    ("🔠 ", "► "),
    ("📐 ", "► "),
    ("📝 ", "► "),
    ("⭕ ", "► "),
    ("💻 ", "► "),
    ("🏷️ ", "► "),
    ("📦 ", "► "),
    ("🔄 ", "► "),
    ("⚡ ", "► "),
    ("⚖️ ", "► "),
    ("🔗 ", "► "),
    ("📍 ", "► "),
    ("🔪 ", "► "),
    ("🔍 ", "► "),
    ("📊 ", "► "),
    ("🔤 ", "► "),
    ("🏠 ", "► "),
    ("🌍 ", "► "),
    ("🧪 ", "► "),
    ("🖨️ ", "► "),
    ("📁 ", "► "),
    ("\ufe0f", ""),
]


def sanitize_for_word(text):
    if not text:
        return text
    for old, new in SYMBOL_REPLACEMENTS:
        text = text.replace(old, new)
    # Loại bỏ các emoji ngoài BMP còn sót lại (nếu có trong tương lai)
    text = re.sub(r'[\U00010000-\U0010FFFF]', '', text)
    return text


# ==============================================================================
# XML HELPERS CHO WORD
# ==============================================================================
def set_cell_background(cell, fill_hex):
    tc_pr = cell._tc.get_or_add_tcPr()
    for child in list(tc_pr):
        if child.tag == qn('w:shd'):
            tc_pr.remove(child)
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tc_pr.append(shd)


def set_cell_margins(cell, top=110, bottom=110, left=150, right=150):
    tc_pr = cell._tc.get_or_add_tcPr()
    for child in list(tc_pr):
        if child.tag == qn('w:tcMar'):
            tc_pr.remove(child)
    tc_mar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tc_mar.append(node)
    tc_pr.append(tc_mar)


def set_cell_borders(cell, **kwargs):
    tc_pr = cell._tc.get_or_add_tcPr()
    for child in list(tc_pr):
        if child.tag == qn('w:tcBorders'):
            tc_pr.remove(child)
    tc_borders = OxmlElement('w:tcBorders')
    for side in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        if side in kwargs:
            props = kwargs[side]
            node = OxmlElement(f'w:{side}')
            node.set(qn('w:val'), props.get('val', 'single'))
            node.set(qn('w:sz'), str(props.get('sz', 4)))
            node.set(qn('w:space'), '0')
            node.set(qn('w:color'), props.get('color', 'CBD5E1'))
            tc_borders.append(node)
    tc_pr.append(tc_borders)


def set_row_cant_split(row):
    tr_pr = row._tr.get_or_add_trPr()
    tr_pr.append(OxmlElement('w:cantSplit'))


def set_row_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tr_pr.append(OxmlElement('w:tblHeader'))


def set_paragraph_shading(p, fill_hex):
    p_pr = p._p.get_or_add_pPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    p_pr.append(shd)


def set_paragraph_bottom_border(p, color_hex="1E293B", sz=12):
    p_pr = p._p.get_or_add_pPr()
    p_bdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), str(sz))
    bottom.set(qn('w:space'), '4')
    bottom.set(qn('w:color'), color_hex)
    p_bdr.append(bottom)
    p_pr.append(p_bdr)


def set_run_shading(run, fill_hex):
    r_pr = run._r.get_or_add_rPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    r_pr.append(shd)


def add_field(run, instr):
    fld = OxmlElement('w:fldSimple')
    fld.set(qn('w:instr'), instr)
    run._r.append(fld)


def set_table_fixed_widths(table, col_widths_inches):
    table.autofit = False
    tbl_pr = table._tbl.tblPr
    tbl_layout = OxmlElement('w:tblLayout')
    tbl_layout.set(qn('w:type'), 'fixed')
    tbl_pr.append(tbl_layout)
    for row in table.rows:
        for idx, width in enumerate(col_widths_inches):
            row.cells[idx].width = Inches(width)


# ==============================================================================
# BẢNG MÀU & CỠ CHỮ CHUẨN DỄ ĐỌC
# ==============================================================================
FONT_BODY = "Arial"
FONT_CODE = "Consolas"

SIZE_BODY = 11.5
SIZE_CODE = 10.5
SIZE_TABLE = 10.5
SIZE_TABLE_CODE = 10.0

C_NAVY = RGBColor(15, 23, 42)         # #0F172A
C_SLATE = RGBColor(30, 41, 59)        # #1E293B
C_MUTED = RGBColor(100, 116, 139)     # #64748B
C_BLUE = RGBColor(29, 78, 216)        # #1D4ED8
C_TEAL = RGBColor(15, 118, 110)       # #0F766E
C_EMERALD = RGBColor(4, 120, 87)      # #047857
C_ROSE = RGBColor(190, 18, 60)        # #BE123C
C_AMBER = RGBColor(180, 83, 9)        # #B45309
C_PURPLE = RGBColor(109, 40, 217)     # #6D28D9
C_WHITE = RGBColor(255, 255, 255)

CONTENT_WIDTH_IN = 6.77  # A4 (8.27) - 0.75 - 0.75
INLINE_TAGS = {"strong", "b", "em", "i", "u", "code", "kbd", "span", "sup", "br", "a"}


def clean_text(text):
    return sanitize_for_word(re.sub(r'\s+', ' ', text))


def pick_color_from_classes(classes, default_color=None):
    cls_str = " ".join(classes) if classes else ""
    if "rose" in cls_str or "red" in cls_str:
        return C_ROSE
    if "emerald" in cls_str or "green" in cls_str:
        return C_EMERALD
    if "blue" in cls_str or "indigo" in cls_str:
        return C_BLUE
    if "amber" in cls_str or "yellow" in cls_str:
        return C_AMBER
    if "purple" in cls_str:
        return C_PURPLE
    if "slate-400" in cls_str or "slate-500" in cls_str:
        return C_MUTED
    return default_color


class SoTayDocxExporter:
    def __init__(self):
        self.doc = docx.Document()
        self._configure_document()

    def _configure_document(self):
        for s in self.doc.sections:
            s.page_width = Inches(8.27)
            s.page_height = Inches(11.69)
            s.top_margin = Inches(0.7)
            s.bottom_margin = Inches(0.7)
            s.left_margin = Inches(0.75)
            s.right_margin = Inches(0.75)
            s.different_first_page_header_footer = True

            # Header trang 2 trở đi
            hp = s.header.paragraphs[0]
            hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            hr = hp.add_run("VIETTEACH  •  SỔ TAY TRA CỨU NHANH PYTHON 10 (GDPT 2018)")
            hr.font.name = FONT_BODY
            hr.font.size = Pt(9)
            hr.font.color.rgb = C_MUTED

            # Footer trang 2 trở đi
            fp = s.footer.paragraphs[0]
            fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            fr1 = fp.add_run("Tin học 10 - Kết nối tri thức (Bài 16 – 32)   |   Trang ")
            fr1.font.name = FONT_BODY
            fr1.font.size = Pt(9)
            fr1.font.color.rgb = C_MUTED

            fr_pg = fp.add_run()
            fr_pg.font.name = FONT_BODY
            fr_pg.font.size = Pt(9)
            fr_pg.font.bold = True
            fr_pg.font.color.rgb = C_TEAL
            add_field(fr_pg, "PAGE")

            fr2 = fp.add_run(" / ")
            fr2.font.name = FONT_BODY
            fr2.font.size = Pt(9)
            fr2.font.color.rgb = C_MUTED

            fr_tot = fp.add_run()
            fr_tot.font.name = FONT_BODY
            fr_tot.font.size = Pt(9)
            fr_tot.font.bold = True
            fr_tot.font.color.rgb = C_TEAL
            add_field(fr_tot, "NUMPAGES")

        normal = self.doc.styles['Normal']
        normal.font.name = FONT_BODY
        normal.font.size = Pt(SIZE_BODY)
        normal.font.color.rgb = C_SLATE
        normal.paragraph_format.space_after = Pt(5)
        normal.paragraph_format.line_spacing = 1.22

        h1 = self.doc.styles['Heading 1']
        h1.font.name = FONT_BODY
        h1.font.size = Pt(17)
        h1.font.bold = True
        h1.font.color.rgb = C_NAVY
        h1.paragraph_format.space_before = Pt(4)
        h1.paragraph_format.space_after = Pt(5)
        h1.paragraph_format.keep_with_next = True

        h2 = self.doc.styles['Heading 2']
        h2.font.name = FONT_BODY
        h2.font.size = Pt(13.5)
        h2.font.bold = True
        h2.font.color.rgb = C_BLUE
        h2.paragraph_format.space_before = Pt(12)
        h2.paragraph_format.space_after = Pt(5)
        h2.paragraph_format.keep_with_next = True

    def add_cover_and_toc(self):
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        set_table_fixed_widths(tbl, [CONTENT_WIDTH_IN])
        set_cell_background(cell, "F0FDFA")
        set_cell_margins(cell, top=190, bottom=190, left=220, right=220)
        set_cell_borders(
            cell,
            top={'val': 'single', 'sz': 14, 'color': '0F766E'},
            bottom={'val': 'single', 'sz': 14, 'color': '0F766E'},
            left={'val': 'single', 'sz': 14, 'color': '0F766E'},
            right={'val': 'single', 'sz': 14, 'color': '0F766E'},
        )

        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(3)

        r1 = p.add_run("VIETTEACH  •  TÀI LIỆU HỌC TẬP TIN HỌC 10 (GDPT 2018)\n")
        r1.font.name = FONT_BODY
        r1.font.size = Pt(10.5)
        r1.font.bold = True
        r1.font.color.rgb = C_TEAL

        r2 = p.add_run("SỔ TAY TRA CỨU NHANH LẬP TRÌNH PYTHON 10\n")
        r2.font.name = FONT_BODY
        r2.font.size = Pt(20)
        r2.font.bold = True
        r2.font.color.rgb = C_NAVY

        r3 = p.add_run("11 Chuyên đề trọng tâm  •  Bám sát SGK Kết nối tri thức (Bài 16 – 32)")
        r3.font.name = FONT_BODY
        r3.font.size = Pt(11.5)
        r3.font.bold = True
        r3.font.color.rgb = C_BLUE

        p_intro = self.doc.add_paragraph()
        p_intro.paragraph_format.space_before = Pt(9)
        p_intro.paragraph_format.space_after = Pt(7)
        ri = p_intro.add_run(
            "Tài liệu tổng hợp toàn bộ cú pháp cốt lõi, bảng tra cứu hàm, mô hình thuật toán "
            "và các bẫy lỗi thường gặp khi lập trình Python lớp 10. Học sinh có thể dùng để ôn tập nhanh "
            "trước giờ thực hành và kỳ kiểm tra."
        )
        ri.font.size = Pt(11)
        ri.font.italic = True
        ri.font.color.rgb = C_MUTED

        p_toc_title = self.doc.add_paragraph()
        p_toc_title.paragraph_format.space_before = Pt(4)
        p_toc_title.paragraph_format.space_after = Pt(5)
        p_toc_title.paragraph_format.keep_with_next = True
        rt = p_toc_title.add_run("■ MỤC LỤC 11 CHUYÊN ĐỀ")
        rt.font.name = FONT_BODY
        rt.font.size = Pt(12.5)
        rt.font.bold = True
        rt.font.color.rgb = C_NAVY

        toc_tbl = self.doc.add_table(rows=1, cols=3)
        toc_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        widths = [0.65, 4.82, 1.30]

        hdr_cells = toc_tbl.rows[0].cells
        set_row_header(toc_tbl.rows[0])
        set_row_cant_split(toc_tbl.rows[0])
        headers = ["CĐ", "Tên chuyên đề", "SGK KNTT"]
        for i, h_text in enumerate(headers):
            c = hdr_cells[i]
            set_cell_background(c, "1E293B")
            set_cell_margins(c, top=80, bottom=80, left=100, right=100)
            set_cell_borders(
                c,
                top={'sz': 6, 'color': '1E293B'},
                bottom={'sz': 8, 'color': '1E293B'},
                left={'sz': 4, 'color': '334155'},
                right={'sz': 4, 'color': '334155'},
            )
            cp = c.paragraphs[0]
            cp.paragraph_format.space_after = Pt(0)
            if i in (0, 2):
                cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
            cr = cp.add_run(h_text)
            cr.font.name = FONT_BODY
            cr.font.size = Pt(10.5)
            cr.font.bold = True
            cr.font.color.rgb = C_WHITE

        for idx, l in enumerate(LESSON_PAGES):
            row = toc_tbl.add_row()
            set_row_cant_split(row)
            bg = "FFFFFF" if idx % 2 == 0 else "F8FAFC"
            vals = [l['id'], f"Chuyên đề {l['id']}: {sanitize_for_word(l['title'])}", f"Bài {l['sgk']}"]
            for i, val in enumerate(vals):
                c = row.cells[i]
                set_cell_background(c, bg)
                set_cell_margins(c, top=70, bottom=70, left=100, right=100)
                set_cell_borders(
                    c,
                    top={'sz': 4, 'color': 'E2E8F0'},
                    bottom={'sz': 4, 'color': 'E2E8F0'},
                    left={'sz': 4, 'color': 'E2E8F0'},
                    right={'sz': 4, 'color': 'E2E8F0'},
                )
                c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                cp = c.paragraphs[0]
                cp.paragraph_format.space_after = Pt(0)
                if i in (0, 2):
                    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
                cr = cp.add_run(val)
                cr.font.name = FONT_BODY
                cr.font.size = Pt(10.5)
                if i == 0:
                    cr.font.bold = True
                    cr.font.color.rgb = C_BLUE
                elif i == 1:
                    cr.font.bold = True
                    cr.font.color.rgb = C_SLATE
                else:
                    cr.font.color.rgb = C_MUTED

        set_table_fixed_widths(toc_tbl, widths)

    # --------------------------------------------------------------------------
    # INLINE RUNS PARSER
    # --------------------------------------------------------------------------
    def _append_inline_runs(
        self,
        p,
        node,
        bold=False,
        italic=False,
        underline=False,
        is_code=False,
        superscript=False,
        color=None,
        base_size=SIZE_BODY,
        code_size=SIZE_CODE,
        highlight_bg=None,
    ):
        if isinstance(node, Comment):
            return

        if isinstance(node, NavigableString):
            txt = clean_text(str(node))
            if not txt:
                return
            if len(p.runs) == 0 and txt == " ":
                return
            run = p.add_run(txt)
            run.font.name = FONT_CODE if is_code else FONT_BODY
            run.font.size = Pt(code_size if is_code else base_size)
            run.font.bold = bold
            run.font.italic = italic
            run.font.underline = underline
            if superscript:
                run.font.superscript = True
            if color:
                run.font.color.rgb = color
            elif is_code:
                run.font.color.rgb = C_NAVY
            if highlight_bg:
                set_run_shading(run, highlight_bg)
            return

        if not isinstance(node, Tag):
            return

        name = node.name.lower()
        classes = node.get("class") or []

        if name == "i" and any(c.startswith("ph") for c in classes):
            return
        if name == "br":
            p.add_run("\n")
            return

        new_bold = bold or (name in ("strong", "b")) or ("font-bold" in classes) or ("font-extrabold" in classes)
        new_italic = italic or (name in ("em", "i"))
        new_underline = underline or (name == "u") or ("underline" in classes)
        new_code = is_code or (name in ("code", "kbd")) or ("code-font" in classes)
        new_sup = superscript or (name == "sup")
        new_color = pick_color_from_classes(classes, color)

        new_bg = highlight_bg
        if "highlighter-yellow" in classes:
            new_bg = "FEF08A"
        elif name == "code" and not is_code and new_bg is None:
            new_bg = "F1F5F9"
        elif name == "kbd":
            new_bg = "E2E8F0"

        for child in node.children:
            self._append_inline_runs(
                p,
                child,
                bold=new_bold,
                italic=new_italic,
                underline=new_underline,
                is_code=new_code,
                superscript=new_sup,
                color=new_color,
                base_size=base_size,
                code_size=code_size,
                highlight_bg=new_bg,
            )

    def _flush_inline_buffer(self, container, buf, space_after=4, base_size=SIZE_BODY, code_size=SIZE_CODE, keep_with_next=False):
        if not buf:
            return None
        p = container.add_paragraph()
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.2
        if keep_with_next:
            p.paragraph_format.keep_with_next = True
        for node in buf:
            self._append_inline_runs(p, node, base_size=base_size, code_size=code_size)
        if not p.text.strip():
            p._element.getparent().remove(p._element)
            return None
        return p

    def _add_paragraph_from_node(self, container, node, space_after=4, base_size=SIZE_BODY, code_size=SIZE_CODE, keep_with_next=False):
        p = container.add_paragraph()
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.2
        if keep_with_next:
            p.paragraph_format.keep_with_next = True
        self._append_inline_runs(p, node, base_size=base_size, code_size=code_size)
        if not p.text.strip():
            p._element.getparent().remove(p._element)
            return None
        return p

    # --------------------------------------------------------------------------
    # CODE BLOCK EXTRACTOR (GIỮ NGUYÊN THỤT LỀ PYTHON pl-4 / pl-8)
    # --------------------------------------------------------------------------
    def _extract_code_lines(self, code_div):
        lines = []
        direct_divs = [ch for ch in code_div.children if isinstance(ch, Tag) and ch.name == "div"]
        if direct_divs:
            for d in direct_divs:
                classes = d.get("class") or []
                indent = ""
                if "pl-8" in classes:
                    indent = "        "
                elif "pl-4" in classes:
                    indent = "    "
                elif "pl-2" in classes:
                    indent = "  "
                lines.append((indent, d))
        else:
            lines.append(("", code_div))
        return lines

    def _add_code_box(self, container, code_div):
        lines = self._extract_code_lines(code_div)
        tbl = container.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        row = tbl.rows[0]
        set_row_cant_split(row)
        cell = row.cells[0]

        if container is self.doc:
            set_table_fixed_widths(tbl, [CONTENT_WIDTH_IN])

        set_cell_background(cell, "F1F5F9")
        set_cell_margins(cell, top=100, bottom=100, left=160, right=140)
        set_cell_borders(
            cell,
            top={'val': 'single', 'sz': 4, 'color': 'CBD5E1'},
            bottom={'val': 'single', 'sz': 4, 'color': 'CBD5E1'},
            right={'val': 'single', 'sz': 4, 'color': 'CBD5E1'},
            left={'val': 'single', 'sz': 18, 'color': '2563EB'},
        )

        first = True
        for indent, line_node in lines:
            p = cell.paragraphs[0] if first else cell.add_paragraph()
            first = False
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.18
            if indent:
                r_ind = p.add_run(indent)
                r_ind.font.name = FONT_CODE
                r_ind.font.size = Pt(SIZE_CODE)
            self._append_code_line_runs(p, line_node)

        sp = container.add_paragraph()
        sp.paragraph_format.space_before = Pt(0)
        sp.paragraph_format.space_after = Pt(4)
        sp.paragraph_format.line_spacing = 1.0

    def _append_code_line_runs(self, p, node, color=None, bold=False):
        if isinstance(node, Comment):
            return
        if isinstance(node, NavigableString):
            txt = sanitize_for_word(str(node).replace("\r", "").replace("\n", ""))
            if not txt.strip() and len(p.runs) == 0:
                return
            txt = re.sub(r'[ \t]{2,}', ' ', txt) if txt.strip() == "" else txt
            if not txt:
                return
            r = p.add_run(txt)
            r.font.name = FONT_CODE
            r.font.size = Pt(SIZE_CODE)
            r.font.bold = bold
            r.font.color.rgb = color if color else C_NAVY
            return

        if not isinstance(node, Tag):
            return
        if node.name == "br":
            p.add_run("\n")
            return

        classes = node.get("class") or []
        new_bold = bold or (node.name in ("strong", "b")) or ("font-bold" in classes)
        cls_str = " ".join(classes)
        new_color = color
        if "slate-400" in cls_str or "slate-500" in cls_str:
            new_color = C_MUTED
        elif "rose" in cls_str:
            new_color = C_ROSE
        elif "emerald" in cls_str:
            new_color = C_EMERALD
        elif "blue" in cls_str:
            new_color = C_BLUE
        elif "amber" in cls_str:
            new_color = C_AMBER if "amber-700" in cls_str or "amber-800" in cls_str else C_BLUE
        elif "white" in cls_str or "slate-100" in cls_str or "slate-200" in cls_str:
            new_color = C_NAVY

        for child in node.children:
            self._append_code_line_runs(p, child, color=new_color, bold=new_bold)

    # --------------------------------------------------------------------------
    # TABLE RENDERER
    # --------------------------------------------------------------------------
    def _add_html_table(self, table_tag):
        rows_data = []

        thead = table_tag.find("thead")
        if thead:
            for tr in thead.find_all("tr", recursive=False):
                cells = tr.find_all(["th", "td"], recursive=False)
                if cells:
                    rows_data.append((True, cells))

        tbody = table_tag.find("tbody") or table_tag
        for tr in tbody.find_all("tr", recursive=False):
            if thead and tr.parent == thead:
                continue
            cells = tr.find_all(["th", "td"], recursive=False)
            if cells:
                is_hdr = all(c.name == "th" for c in cells)
                rows_data.append((is_hdr, cells))

        if not rows_data:
            return

        num_cols = max(len(r[1]) for r in rows_data)
        tbl = self.doc.add_table(rows=len(rows_data), cols=num_cols)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER

        col_scores = [10] * num_cols
        for _, cells in rows_data:
            for i, c in enumerate(cells):
                txt_len = len(clean_text(c.get_text()))
                col_scores[i] = max(col_scores[i], min(txt_len, 45))
        total_score = sum(col_scores)
        col_widths = [max(0.9, CONTENT_WIDTH_IN * (s / total_score)) for s in col_scores]
        scale = CONTENT_WIDTH_IN / sum(col_widths)
        col_widths = [w * scale for w in col_widths]

        for r_idx, (is_hdr, cells) in enumerate(rows_data):
            row = tbl.rows[r_idx]
            set_row_cant_split(row)
            if is_hdr:
                set_row_header(row)
            bg_row = "1E293B" if is_hdr else ("FFFFFF" if r_idx % 2 == 1 else "F8FAFC")

            for c_idx in range(num_cols):
                wcell = row.cells[c_idx]
                wcell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                set_cell_background(wcell, bg_row)
                set_cell_margins(wcell, top=80, bottom=80, left=105, right=105)
                set_cell_borders(
                    wcell,
                    top={'sz': 4, 'color': '1E293B' if is_hdr else 'CBD5E1'},
                    bottom={'sz': 8 if is_hdr else 4, 'color': '1E293B' if is_hdr else 'CBD5E1'},
                    left={'sz': 4, 'color': '334155' if is_hdr else 'E2E8F0'},
                    right={'sz': 4, 'color': '334155' if is_hdr else 'E2E8F0'},
                )
                p = wcell.paragraphs[0]
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.15
                if c_idx < len(cells):
                    self._append_inline_runs(
                        p,
                        cells[c_idx],
                        bold=is_hdr,
                        color=C_WHITE if is_hdr else C_SLATE,
                        base_size=SIZE_TABLE,
                        code_size=SIZE_TABLE_CODE,
                    )

        set_table_fixed_widths(tbl, col_widths)

        sp = self.doc.add_paragraph()
        sp.paragraph_format.space_before = Pt(0)
        sp.paragraph_format.space_after = Pt(5)
        sp.paragraph_format.line_spacing = 1.0

    # --------------------------------------------------------------------------
    # CALLOUT / PIPELINE / MINI-QUIZ / BLOCK RENDERER
    # --------------------------------------------------------------------------
    def _detect_callout_theme(self, tag):
        classes = " ".join(tag.get("class") or [])
        txt_head = re.sub(r'\s+', ' ', tag.get_text())[:80]
        if "rose" in classes or "⚠️" in txt_head or "❌" in txt_head or "🚫" in txt_head or "🛑" in txt_head:
            return ("FEF2F2", "E11D48")
        if "amber" in classes or "💡" in txt_head or "⏱️" in txt_head or "⚡" in txt_head:
            return ("FFFBEB", "D97706")
        if "emerald" in classes or "✅" in txt_head or "✔️" in txt_head:
            return ("ECFDF5", "059669")
        if "blue" in classes or "indigo" in classes:
            return ("EFF6FF", "2563EB")
        return (None, None)

    def _is_pure_code_box(self, div_tag):
        classes = " ".join(div_tag.get("class") or [])
        if "code-font" not in classes:
            return False
        if any(k in classes for k in ("bg-slate-900", "bg-slate-100", "bg-black", "bg-white")):
            return True
        if div_tag.parent and isinstance(div_tag.parent, Tag):
            p_classes = " ".join(div_tag.parent.get("class") or [])
            if "bg-slate-900" in p_classes:
                return True
        return False

    def _has_code_box_inside(self, tag):
        if tag.name == "div" and self._is_pure_code_box(tag):
            return True
        for d in tag.find_all("div"):
            if self._is_pure_code_box(d):
                return True
        return False

    def _render_pipeline_box(self, div_tag):
        title_div = div_tag.find("div", recursive=False)
        if title_div:
            p = self.doc.add_paragraph()
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            self._append_inline_runs(p, title_div, bold=True, color=C_BLUE, base_size=SIZE_BODY)

        grid = div_tag.find("div", class_=lambda c: c and "grid" in c)
        if not grid:
            return
        steps = [ch for ch in grid.children if isinstance(ch, Tag) and ch.name == "div"]
        if not steps:
            return

        tbl = self.doc.add_table(rows=1, cols=len(steps))
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_row_cant_split(tbl.rows[0])
        bgs = ["EEF2FF", "FFFBEB", "ECFDF5"]
        bdrs = ["4F46E5", "D97706", "059669"]

        for idx, st in enumerate(steps):
            c = tbl.rows[0].cells[idx]
            bg = bgs[idx % len(bgs)]
            bc = bdrs[idx % len(bdrs)]
            set_cell_background(c, bg)
            set_cell_margins(c, top=95, bottom=95, left=110, right=110)
            set_cell_borders(
                c,
                top={'sz': 6, 'color': bc},
                bottom={'sz': 6, 'color': bc},
                left={'sz': 6, 'color': bc},
                right={'sz': 6, 'color': bc},
            )
            c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.18

            inner_divs = st.find_all("div")
            texts = [d for d in inner_divs if not d.find("div")]
            if texts:
                for t_idx, td in enumerate(texts):
                    if t_idx > 0:
                        p.add_run("\n")
                    self._append_inline_runs(
                        p, td,
                        bold=(t_idx == 0),
                        is_code=(t_idx > 0),
                        color=C_NAVY if t_idx == 0 else C_BLUE,
                        base_size=SIZE_TABLE,
                        code_size=SIZE_TABLE_CODE,
                    )
            else:
                self._append_inline_runs(p, st, base_size=SIZE_TABLE)

        col_w = CONTENT_WIDTH_IN / len(steps)
        set_table_fixed_widths(tbl, [col_w] * len(steps))

        sp = self.doc.add_paragraph()
        sp.paragraph_format.space_before = Pt(0)
        sp.paragraph_format.space_after = Pt(5)
        sp.paragraph_format.line_spacing = 1.0

    def _render_quiz_card(self, div_tag):
        for ch in div_tag.children:
            if not isinstance(ch, Tag):
                continue
            classes = " ".join(ch.get("class") or [])
            if ch.name == "div" and "justify-between" in classes:
                spans = ch.find_all("span", recursive=False)
                p = self.doc.add_paragraph()
                p.paragraph_format.space_before = Pt(5)
                p.paragraph_format.space_after = Pt(3)
                p.paragraph_format.keep_with_next = True
                if spans:
                    r_q = p.add_run(clean_text(spans[0].get_text()))
                    r_q.font.name = FONT_BODY
                    r_q.font.bold = True
                    r_q.font.size = Pt(SIZE_BODY)
                    r_q.font.color.rgb = C_NAVY
                    if len(spans) > 1:
                        r_b = p.add_run(f"  [{clean_text(spans[1].get_text())}]")
                        r_b.font.name = FONT_BODY
                        r_b.font.size = Pt(10)
                        r_b.font.bold = True
                        r_b.font.color.rgb = C_BLUE
                else:
                    self._append_inline_runs(p, ch, bold=True)
            elif ch.name == "div" and self._is_pure_code_box(ch):
                self._add_code_box(self.doc, ch)
            elif ch.name == "details":
                ans_div = ch.find("div")
                if ans_div:
                    self._add_callout_container(ans_div, bg_hex="ECFDF5", border_hex="059669")

    def _add_callout_container(self, tag, bg_hex, border_hex):
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_row_cant_split(tbl.rows[0])
        cell = tbl.rows[0].cells[0]
        set_table_fixed_widths(tbl, [CONTENT_WIDTH_IN])
        set_cell_background(cell, bg_hex)
        set_cell_margins(cell, top=95, bottom=95, left=150, right=150)
        set_cell_borders(
            cell,
            top={'sz': 4, 'color': 'E2E8F0'},
            bottom={'sz': 4, 'color': 'E2E8F0'},
            right={'sz': 4, 'color': 'E2E8F0'},
            left={'sz': 18, 'color': border_hex},
        )
        self._render_children_into_container(cell, tag, in_callout=True)
        if len(cell.paragraphs) > 1 and not cell.paragraphs[0].text.strip():
            cell.paragraphs[0]._element.getparent().remove(cell.paragraphs[0]._element)

        sp = self.doc.add_paragraph()
        sp.paragraph_format.space_before = Pt(0)
        sp.paragraph_format.space_after = Pt(5)
        sp.paragraph_format.line_spacing = 1.0

    def _render_list(self, container, list_tag, ordered=False):
        items = list_tag.find_all("li", recursive=False)
        for idx, li in enumerate(items, 1):
            p = container.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.24)
            p.paragraph_format.first_line_indent = Inches(-0.16)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.2
            prefix = f"{idx}. " if ordered else "•  "
            rp = p.add_run(prefix)
            rp.font.name = FONT_BODY
            rp.font.size = Pt(SIZE_BODY)
            rp.font.bold = True
            rp.font.color.rgb = C_BLUE if ordered else C_TEAL
            self._append_inline_runs(p, li, base_size=SIZE_BODY, code_size=SIZE_CODE)

    def _render_children_into_container(self, container, parent_tag, in_callout=False):
        inline_buf = []
        for ch in parent_tag.children:
            if isinstance(ch, Comment):
                continue

            if isinstance(ch, NavigableString):
                if clean_text(str(ch)).strip() or inline_buf:
                    inline_buf.append(ch)
                continue

            if not isinstance(ch, Tag):
                continue

            name = ch.name.lower()
            classes = ch.get("class") or []
            cls_str = " ".join(classes)

            if name in INLINE_TAGS:
                inline_buf.append(ch)
                continue

            self._flush_inline_buffer(container, inline_buf, space_after=4, base_size=SIZE_BODY, code_size=SIZE_CODE)
            inline_buf = []

            if name == "table":
                if container is self.doc:
                    self._add_html_table(ch)
                continue

            if name == "div" and "overflow-x-auto" in cls_str:
                tbl = ch.find("table")
                if tbl and container is self.doc:
                    self._add_html_table(tbl)
                continue

            if name == "div" and "from-indigo-50" in cls_str and container is self.doc:
                self._render_pipeline_box(ch)
                continue

            if name == "div" and "grid" in cls_str:
                for sub in ch.children:
                    if isinstance(sub, Tag):
                        self._render_block(container, sub, in_callout=in_callout)
                continue

            if name == "div" and ch.find("details") and container is self.doc:
                self._render_quiz_card(ch)
                continue

            self._render_block(container, ch, in_callout=in_callout)

        self._flush_inline_buffer(container, inline_buf, space_after=4, base_size=SIZE_BODY, code_size=SIZE_CODE)

    def _render_block(self, container, tag, in_callout=False):
        name = tag.name.lower()
        classes = tag.get("class") or []
        cls_str = " ".join(classes)

        if name == "p":
            self._add_paragraph_from_node(container, tag, space_after=4, base_size=SIZE_BODY, code_size=SIZE_CODE)
            return

        if name in ("ul", "ol"):
            self._render_list(container, tag, ordered=(name == "ol"))
            return

        if name in INLINE_TAGS:
            self._add_paragraph_from_node(
                container, tag, space_after=4, base_size=SIZE_BODY, code_size=SIZE_CODE, keep_with_next=(name == "span")
            )
            return

        if name != "div":
            self._add_paragraph_from_node(container, tag, space_after=4)
            return

        if tag.find("details") and container is self.doc:
            self._render_quiz_card(tag)
            return

        if self._is_pure_code_box(tag):
            self._add_code_box(container, tag)
            return

        if not in_callout and container is self.doc and "bg-slate-900" not in cls_str and not self._has_code_box_inside(tag):
            is_subcard = any(k in cls_str for k in ("rounded-xl", "rounded-2xl")) and any(
                k in cls_str for k in ("border", "bg-rose", "bg-amber", "bg-emerald", "bg-blue")
            )
            if is_subcard:
                bg_hex, border_hex = self._detect_callout_theme(tag)
                head_txt = re.sub(r'\s+', ' ', tag.get_text())[:60]
                is_alert_box = (
                    bg_hex in ("FEF2F2", "FFFBEB")
                    or any(em in head_txt for em in ("⚠️", "💡", "⏱️", "❌", "✅", "🚫", "🎯", "⚡"))
                )
                if bg_hex and is_alert_box:
                    self._add_callout_container(tag, bg_hex, border_hex)
                    return

        if "justify-between" in cls_str and tag.find("span"):
            spans = tag.find_all("span", recursive=False)
            p = container.add_paragraph()
            p.paragraph_format.space_before = Pt(5)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.keep_with_next = True
            for idx, sp_tag in enumerate(spans):
                if idx == 0:
                    self._append_inline_runs(p, sp_tag, bold=True, color=C_NAVY, base_size=SIZE_BODY)
                else:
                    r_b = p.add_run(f"  [{clean_text(sp_tag.get_text())}]")
                    r_b.font.name = FONT_BODY
                    r_b.font.size = Pt(10)
                    r_b.font.color.rgb = C_MUTED
            return

        if "code-font" in cls_str and not self._is_pure_code_box(tag):
            child_divs = [c for c in tag.children if isinstance(c, Tag) and c.name == "div"]
            if child_divs:
                for cd in child_divs:
                    p = container.add_paragraph()
                    p.paragraph_format.left_indent = Inches(0.18)
                    p.paragraph_format.space_after = Pt(3)
                    p.paragraph_format.line_spacing = 1.18
                    self._append_inline_runs(p, cd, base_size=SIZE_TABLE, code_size=SIZE_CODE)
                return

        has_block_children = any(
            isinstance(c, Tag) and c.name in ("div", "p", "ul", "ol", "table", "details")
            for c in tag.children
        )
        if not has_block_children:
            self._add_paragraph_from_node(container, tag, space_after=4, base_size=SIZE_BODY, code_size=SIZE_CODE)
            return

        self._render_children_into_container(container, tag, in_callout=in_callout)

    # --------------------------------------------------------------------------
    # XUẤT 11 CHUYÊN ĐỀ
    # --------------------------------------------------------------------------
    def build_all(self):
        self.add_cover_and_toc()

        for lesson in LESSON_PAGES:
            self.doc.add_page_break()

            h1 = self.doc.add_heading(
                f"Chuyên đề {lesson['id']}: {sanitize_for_word(lesson['title'])}", level=1
            )
            set_paragraph_bottom_border(h1, color_hex="0F766E", sz=12)

            p_meta = self.doc.add_paragraph()
            p_meta.paragraph_format.space_before = Pt(3)
            p_meta.paragraph_format.space_after = Pt(7)
            set_paragraph_shading(p_meta, "F8FAFC")

            r_sgk = p_meta.add_run(
                f"SGK Bài {lesson['sgk']} KNTT   |   Nhóm: {sanitize_for_word(lesson['category'])}"
            )
            r_sgk.font.name = FONT_BODY
            r_sgk.font.size = Pt(10.5)
            r_sgk.font.bold = True
            r_sgk.font.color.rgb = C_TEAL

            if lesson.get("summary"):
                r_sum = p_meta.add_run(f"\nTrọng tâm: {sanitize_for_word(lesson['summary'])}")
                r_sum.font.name = FONT_BODY
                r_sum.font.size = Pt(10.5)
                r_sum.font.italic = True
                r_sum.font.color.rgb = C_SLATE

            for card in lesson["cards"]:
                h2_text = f"{card['num']}. {sanitize_for_word(card['title'])}"
                h2 = self.doc.add_heading(h2_text, level=2)
                if card.get("badge"):
                    rb = h2.add_run(f"   [{sanitize_for_word(card['badge'])}]")
                    rb.font.name = FONT_BODY
                    rb.font.size = Pt(10)
                    rb.font.bold = False
                    rb.font.color.rgb = C_MUTED

                soup = BeautifulSoup(card["content"], "html.parser")
                self._render_children_into_container(self.doc, soup, in_callout=False)

    def save(self, paths):
        for p in paths:
            os.makedirs(os.path.dirname(p), exist_ok=True)
            self.doc.save(p)
            print(f"✓ Saved Word document: {p}")


if __name__ == "__main__":
    out_paths = [
        os.path.join(ROOT_DIR, "so-tay-python", "so-tay-python-10.docx"),
        os.path.join(ROOT_DIR, "lessons", "lop-10", "cam-nang-tra-cuu-nhanh-python-chu-de-5-bai-16-32.docx"),
    ]
    exporter = SoTayDocxExporter()
    exporter.build_all()
    exporter.save(out_paths)
    print("DONE EXPORTING 11 CHUYEN DE TO WORD!")
