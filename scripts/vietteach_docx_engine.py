# -*- coding: utf-8 -*-
"""
VietTeach Document Engine (python-docx)
Tạo Kế hoạch bài dạy / Tài liệu giáo án Word chi tiết chuẩn Công văn 5512/BGDĐT và thẩm mỹ cao.
"""

import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def set_cell_background(cell, fill_hex):
    """Đặt màu nền cho ô trong bảng"""
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tc_pr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    """Đặt padding cho ô trong bảng (đơn vị dxa, 20 dxa = 1 pt)"""
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tc_mar.append(node)
    tc_pr.append(tc_mar)

class VietTeachDocxEngine:
    COLOR_PRIMARY = RGBColor(15, 81, 50)       # Deep Emerald #0F5132
    COLOR_SECONDARY = RGBColor(22, 101, 52)     # Emerald #166534
    COLOR_ACCENT = RGBColor(13, 148, 136)       # Teal #0D9488
    COLOR_BLUE = RGBColor(37, 99, 235)          # Python Blue #2563EB
    COLOR_GOLD = RGBColor(180, 83, 9)           # Dark Amber
    COLOR_TEXT_DARK = RGBColor(30, 41, 59)      # Slate 800
    COLOR_GRAY_BG = "F1F5F9"
    COLOR_HEADER_BG = "0F5132"
    COLOR_CALLOUT_BG = "FEF3C7"
    COLOR_GREEN_BG = "F0FDF4"

    def __init__(self, title, subtitle):
        self.doc = docx.Document()
        self.title = title
        self.subtitle = subtitle
        self._setup_page_margins()

    def _setup_page_margins(self):
        """Thiết lập lề trang A4 chuẩn hành chính (Top 2cm, Bottom 2cm, Left 2.5cm, Right 2cm)"""
        for section in self.doc.sections:
            section.top_margin = Inches(0.79)     # ~2.0 cm
            section.bottom_margin = Inches(0.79)  # ~2.0 cm
            section.left_margin = Inches(0.98)    # ~2.5 cm
            section.right_margin = Inches(0.79)   # ~2.0 cm

    def add_administrative_header(self, school_name="SỞ GIÁO DỤC VÀ ĐÀO TẠO ...\nTRƯỜNG THPT ...", teacher_info="GIÁO VIÊN: ...\nTỔ CHUYÊN MÔN: TIN HỌC"):
        """Tạo phần đầu quốc hiệu / đơn vị hành chính theo mẫu công văn"""
        table = self.doc.add_table(rows=1, cols=2)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False

        cell_l = table.cell(0, 0)
        cell_r = table.cell(0, 1)
        cell_l.width = Inches(3.2)
        cell_r.width = Inches(3.5)

        p_l = cell_l.paragraphs[0]
        p_l.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run_l = p_l.add_run(school_name)
        run_l.font.name = "Arial"
        run_l.font.size = Pt(10)
        run_l.font.bold = True
        run_l.font.color.rgb = self.COLOR_TEXT_DARK

        p_r = cell_r.paragraphs[0]
        p_r.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run_r = p_r.add_run("CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM\nĐộc lập - Tự do - Hạnh phúc")
        run_r.font.name = "Arial"
        run_r.font.size = Pt(10)
        run_r.font.bold = True
        run_r.font.color.rgb = self.COLOR_TEXT_DARK

        p_space = self.doc.add_paragraph()
        p_space.paragraph_format.space_after = Pt(6)

    def add_plan_title(self, lesson_id, lesson_name, topic, duration="02 tiết (90 phút)", grade_badge="TIN HỌC 10 (KNTT)"):
        """Tạo tiêu đề chính của Kế hoạch bài dạy"""
        p_main = self.doc.add_paragraph()
        p_main.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_main.paragraph_format.space_before = Pt(4)
        p_main.paragraph_format.space_after = Pt(2)

        r_badge = p_main.add_run(f"KẾ HOẠCH BÀI DẠY THEO CÔNG VĂN 5512/BGDĐT • {grade_badge.upper()}\n")
        r_badge.font.name = "Arial"
        r_badge.font.size = Pt(11)
        r_badge.font.bold = True
        r_badge.font.color.rgb = self.COLOR_GOLD

        r_topic = p_main.add_run(f"{topic.upper()}\n")
        r_topic.font.name = "Arial"
        r_topic.font.size = Pt(12)
        r_topic.font.bold = True
        r_topic.font.color.rgb = self.COLOR_SECONDARY

        r_title = p_main.add_run(f"{lesson_id.upper()}: {lesson_name.upper()}\n")
        r_title.font.name = "Arial"
        r_title.font.size = Pt(16)
        r_title.font.bold = True
        r_title.font.color.rgb = self.COLOR_PRIMARY

        r_dur = p_main.add_run(f"(Thời lượng thực hiện: {duration})")
        r_dur.font.name = "Arial"
        r_dur.font.size = Pt(11)
        r_dur.font.italic = True
        r_dur.font.color.rgb = self.COLOR_TEXT_DARK

        # Gạch ngang phân cách
        p_sep = self.doc.add_paragraph()
        p_sep.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_sep.paragraph_format.space_after = Pt(12)
        r_sep = p_sep.add_run("✦ ✦ ✦ ✦ ✦")
        r_sep.font.color.rgb = self.COLOR_ACCENT

    def add_section_header(self, roman_num, title):
        """Tiêu đề mục lớn cấp I (La Mã: I, II, III...)"""
        p = self.doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run(f"{roman_num}. {title.upper()}")
        run.font.name = "Arial"
        run.font.size = Pt(13)
        run.font.bold = True
        run.font.color.rgb = self.COLOR_PRIMARY

    def add_subsection_header(self, num_str, title):
        """Tiêu đề mục nhỏ cấp II (1., 2., 3. hoặc A., B., C.)"""
        p = self.doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(3)
        run = p.add_run(f"{num_str} {title}")
        run.font.name = "Arial"
        run.font.size = Pt(11.5)
        run.font.bold = True
        run.font.color.rgb = self.COLOR_SECONDARY

    def add_paragraph_body(self, text, bold_prefix="", italic=False):
        """Đoạn văn nội dung thông thường"""
        p = self.doc.add_paragraph()
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.15

        if bold_prefix:
            r_pre = p.add_run(bold_prefix + " ")
            r_pre.font.name = "Arial"
            r_pre.font.size = Pt(10.5)
            r_pre.font.bold = True
            r_pre.font.color.rgb = self.COLOR_TEXT_DARK

        run = p.add_run(text)
        run.font.name = "Arial"
        run.font.size = Pt(10.5)
        run.font.italic = italic
        run.font.color.rgb = self.COLOR_TEXT_DARK

    def add_callout_box(self, title, text_content):
        """Hộp lưu ý sư phạm / cạm bẫy học sinh cần chú ý"""
        table = self.doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = table.cell(0, 0)
        cell.width = Inches(6.7)
        set_cell_background(cell, self.COLOR_CALLOUT_BG)
        set_cell_margins(cell, top=140, bottom=140, left=180, right=180)

        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(2)
        r_title = p.add_run(f"⚠️ {title}\n")
        r_title.font.name = "Arial"
        r_title.font.size = Pt(11)
        r_title.font.bold = True
        r_title.font.color.rgb = self.COLOR_GOLD

        r_body = p.add_run(text_content)
        r_body.font.name = "Arial"
        r_body.font.size = Pt(10)
        r_body.font.color.rgb = self.COLOR_TEXT_DARK

        p_after = self.doc.add_paragraph()
        p_after.paragraph_format.space_after = Pt(4)

    def add_code_block(self, code_text, caption="Đoạn mã nguồn Python:"):
        """Khối mã nguồn Python có nền xám sáng, font Consolas thụt dòng chuẩn"""
        table = self.doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = table.cell(0, 0)
        cell.width = Inches(6.7)
        set_cell_background(cell, self.COLOR_GRAY_BG)
        set_cell_margins(cell, top=120, bottom=120, left=180, right=180)

        p = cell.paragraphs[0]
        if caption:
            r_cap = p.add_run(f"💻 {caption}\n")
            r_cap.font.name = "Arial"
            r_cap.font.size = Pt(9.5)
            r_cap.font.bold = True
            r_cap.font.color.rgb = self.COLOR_BLUE

        r_code = p.add_run(code_text)
        r_code.font.name = "Consolas"
        r_code.font.size = Pt(10)
        r_code.font.color.rgb = self.COLOR_TEXT_DARK

        p_after = self.doc.add_paragraph()
        p_after.paragraph_format.space_after = Pt(4)

    def add_comparison_table(self, headers, rows_data):
        """Bảng so sánh kẻ khung chuẩn, tiêu đề màu xanh lục thương hiệu"""
        table = self.doc.add_table(rows=len(rows_data) + 1, cols=len(headers))
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.style = 'Table Grid'

        # Header Row
        hdr_cells = table.rows[0].cells
        for idx, text in enumerate(headers):
            hdr_cells[idx].text = text
            set_cell_background(hdr_cells[idx], self.COLOR_HEADER_BG)
            set_cell_margins(hdr_cells[idx], top=120, bottom=120, left=140, right=140)
            p = hdr_cells[idx].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in p.runs:
                run.font.name = "Arial"
                run.font.size = Pt(10.5)
                run.font.bold = True
                run.font.color.rgb = RGBColor(255, 255, 255)

        # Body Rows
        for r_idx, row_items in enumerate(rows_data):
            row_cells = table.rows[r_idx + 1].cells
            # Xen kẽ màu dòng
            bg = self.COLOR_GREEN_BG if (r_idx % 2 == 1) else "FFFFFF"
            for c_idx, val in enumerate(row_items):
                row_cells[c_idx].text = str(val)
                set_cell_background(row_cells[c_idx], bg)
                set_cell_margins(row_cells[c_idx], top=100, bottom=100, left=140, right=140)
                p = row_cells[c_idx].paragraphs[0]
                p.paragraph_format.line_spacing = 1.15
                for run in p.runs:
                    run.font.name = "Arial"
                    run.font.size = Pt(10)
                    run.font.color.rgb = self.COLOR_TEXT_DARK

        p_after = self.doc.add_paragraph()
        p_after.paragraph_format.space_after = Pt(6)

    def save(self, filepath):
        """Lưu tài liệu Word"""
        self.doc.save(filepath)
        try:
            print(f"[OK] Da tao thanh cong tai lieu Word tai: {filepath}")
        except Exception:
            pass
