# -*- coding: utf-8 -*-
"""
Generator: Cẩm nang tra cứu nhanh kiến thức & cú pháp lập trình Python
Chủ đề 5: Giải quyết vấn đề với sự trợ giúp của máy tính (Bài 16 đến Bài 32)
Sách giáo khoa Tin học 10 - Kết nối tri thức với cuộc sống (GDPT 2018)
"""

import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

sys.stdout.reconfigure(encoding='utf-8')

# ==============================================================================
# XML HELPERS FOR ADVANCED WORD FORMATTING
# ==============================================================================
def set_cell_background(cell, fill_hex):
    """Đặt màu nền cho ô trong bảng"""
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tc_pr.append(shd)

def set_cell_margins(cell, top=120, bottom=120, left=160, right=160):
    """Đặt padding cho ô (20 dxa = 1 pt)"""
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tc_mar.append(node)
    tc_pr.append(tc_mar)

def set_cell_border(cell, **kwargs):
    """
    Đặt viền cho ô trong bảng.
    kwargs: top, bottom, left, right có dạng {'val': 'single', 'color': '0F5132', 'sz': '12'}
    """
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_borders = OxmlElement('w:tcBorders')
    for border_name, border_props in kwargs.items():
        node = OxmlElement(f'w:{border_name}')
        node.set(qn('w:val'), border_props.get('val', 'single'))
        node.set(qn('w:sz'), str(border_props.get('sz', 4)))
        node.set(qn('w:space'), '0')
        node.set(qn('w:color'), border_props.get('color', 'auto'))
        tc_borders.append(node)
    tc_pr.append(tc_borders)

def add_page_number_field(run):
    """Chèn trường số trang động vào run"""
    fld = OxmlElement('w:fldSimple')
    fld.set(qn('w:instr'), 'PAGE')
    run._r.append(fld)

def add_numpages_field(run):
    """Chèn trường tổng số trang vào run"""
    fld = OxmlElement('w:fldSimple')
    fld.set(qn('w:instr'), 'NUMPAGES')
    run._r.append(fld)

# ==============================================================================
# MAIN CHEAT SHEET BUILDER CLASS
# ==============================================================================
class PythonCheatSheetDocxBuilder:
    # Bảng màu chủ đạo hệ sinh thái VietTeach (Deep Emerald & Slate Tech)
    COLOR_PRIMARY       = RGBColor(15, 81, 50)     # #0F5132 (Emerald đậm)
    COLOR_SECONDARY     = RGBColor(22, 101, 52)    # #166534 (Emerald trung tính)
    COLOR_TEAL          = RGBColor(13, 148, 136)   # #0D9488 (Teal accent)
    COLOR_BLUE_CODE     = RGBColor(29, 78, 216)    # #1D4ED8 (Xanh dương cho keyword code)
    COLOR_AMBER         = RGBColor(180, 83, 9)     # #B45309 (Vàng hổ phách cảnh báo)
    COLOR_ROSE          = RGBColor(190, 18, 60)    # #BE123C (Đỏ hồng lỗi)
    COLOR_TEXT_MAIN     = RGBColor(30, 41, 59)     # #1E293B (Slate 800 - văn bản chính)
    COLOR_TEXT_MUTED    = RGBColor(100, 116, 139)  # #64748B (Slate 500)
    
    HEX_HEADER_BG       = "0F5132"
    HEX_ROW_EVEN_BG     = "FFFFFF"
    HEX_ROW_ODD_BG      = "F0FDF4"
    HEX_CODE_BG         = "F1F5F9"
    HEX_CALLOUT_BG      = "FEF3C7"
    HEX_BANNER_BG       = "F8FAFC"
    HEX_SYNTAX_BG       = "E2E8F0"

    def __init__(self):
        self.doc = docx.Document()
        self._setup_page()

    def _setup_page(self):
        """Thiết lập lề chuẩn A4, Header & Footer"""
        for s in self.doc.sections:
            s.page_width = Inches(8.27)    # A4 chuẩn 210mm
            s.page_height = Inches(11.69)  # A4 chuẩn 297mm
            s.top_margin = Inches(0.75)    # ~1.9 cm
            s.bottom_margin = Inches(0.75) # ~1.9 cm
            s.left_margin = Inches(0.85)   # ~2.15 cm
            s.right_margin = Inches(0.75)  # ~1.9 cm

            # Header
            header = s.header
            hp = header.paragraphs[0]
            hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            hrun = hp.add_run("VIETTEACH • HỌC LIỆU TRỰC TUYẾN TIN HỌC GDPT 2018 | CẨM NANG TRA CỨU PYTHON 10")
            hrun.font.name = "Arial"
            hrun.font.size = Pt(8)
            hrun.font.color.rgb = self.COLOR_TEXT_MUTED

            # Footer
            footer = s.footer
            fp = footer.paragraphs[0]
            fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            frun1 = fp.add_run("Chủ đề 5: Giải quyết vấn đề với sự trợ giúp của máy tính (Bài 16 – 32)  |  Trang ")
            frun1.font.name = "Arial"
            frun1.font.size = Pt(8.5)
            frun1.font.color.rgb = self.COLOR_TEXT_MUTED
            
            frun_pg = fp.add_run()
            frun_pg.font.name = "Arial"
            frun_pg.font.size = Pt(8.5)
            frun_pg.font.bold = True
            frun_pg.font.color.rgb = self.COLOR_PRIMARY
            add_page_number_field(frun_pg)

            frun2 = fp.add_run(" / ")
            frun2.font.name = "Arial"
            frun2.font.size = Pt(8.5)
            frun2.font.color.rgb = self.COLOR_TEXT_MUTED

            frun_tot = fp.add_run()
            frun_tot.font.name = "Arial"
            frun_tot.font.size = Pt(8.5)
            frun_tot.font.bold = True
            frun_tot.font.color.rgb = self.COLOR_PRIMARY
            add_numpages_field(frun_tot)

    # --------------------------------------------------------------------------
    # FORMATTING COMPONENTS
    # --------------------------------------------------------------------------
    def add_title_banner(self):
        """Khung Header trang bìa chính của tài liệu"""
        table = self.doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = table.cell(0, 0)
        cell.width = Inches(6.67)
        set_cell_background(cell, "F0FDF4")
        set_cell_margins(cell, top=160, bottom=160, left=200, right=200)
        set_cell_border(cell,
            top={'sz': 12, 'color': '0F5132'},
            bottom={'sz': 12, 'color': '0F5132'},
            left={'sz': 12, 'color': '0F5132'},
            right={'sz': 12, 'color': '0F5132'}
        )

        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Badge
        r_badge = p.add_run("⚡ VIETTEACH • SỔ TAY HỌC SINH TIN HỌC 10 (GDPT 2018) ⚡\n")
        r_badge.font.name = "Arial"
        r_badge.font.size = Pt(10)
        r_badge.font.bold = True
        r_badge.font.color.rgb = self.COLOR_TEAL

        # Main Title
        r_title = p.add_run("CẨM NANG TRA CỨU NHANH KIẾN THỨC & CÚ PHÁP PYTHON\n")
        r_title.font.name = "Arial"
        r_title.font.size = Pt(16.5)
        r_title.font.bold = True
        r_title.font.color.rgb = self.COLOR_PRIMARY

        # Subtitle
        r_sub = p.add_run("CHỦ ĐỀ 5: GIẢI QUYẾT VẤN ĐỀ VỚI SỰ TRỢ GIÚP CỦA MÁY TÍNH (BÀI 16 ĐẾN BÀI 32)\n")
        r_sub.font.name = "Arial"
        r_sub.font.size = Pt(11.5)
        r_sub.font.bold = True
        r_sub.font.color.rgb = self.COLOR_SECONDARY

        # Note
        r_desc = p.add_run("Bám sát 100% SGK Kết nối tri thức với cuộc sống • Tóm lược công thức, cú pháp, hàm xử lý dữ liệu và bẫy lỗi lập trình thường gặp")
        r_desc.font.name = "Arial"
        r_desc.font.size = Pt(9.5)
        r_desc.font.italic = True
        r_desc.font.color.rgb = self.COLOR_TEXT_MAIN

        p_sp = self.doc.add_paragraph()
        p_sp.paragraph_format.space_after = Pt(4)

    def add_part_header(self, part_roman, part_name, description=""):
        """Tiêu đề phần lớn (I, II, III, IV, V)"""
        p = self.doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(2)

        run_roman = p.add_run(f"PHẦN {part_roman}: {part_name.upper()}\n")
        run_roman.font.name = "Arial"
        run_roman.font.size = Pt(13)
        run_roman.font.bold = True
        run_roman.font.color.rgb = self.COLOR_PRIMARY

        if description:
            p_desc = self.doc.add_paragraph()
            p_desc.paragraph_format.space_before = Pt(0)
            p_desc.paragraph_format.space_after = Pt(4)
            r_d = p_desc.add_run(f"✦ {description}")
            r_d.font.name = "Arial"
            r_d.font.size = Pt(9.5)
            r_d.font.italic = True
            r_d.font.color.rgb = self.COLOR_TEXT_MUTED

    def add_lesson_header(self, lesson_code, lesson_title, badge_tag="TRỌNG TÂM"):
        """Tiêu đề từng bài học (Bài 16 - 32)"""
        p = self.doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(3)

        r_badge = p.add_run(f"[{badge_tag}] ")
        r_badge.font.name = "Arial"
        r_badge.font.size = Pt(9.5)
        r_badge.font.bold = True
        r_badge.font.color.rgb = self.COLOR_TEAL

        run = p.add_run(f"{lesson_code.upper()}: {lesson_title}")
        run.font.name = "Arial"
        run.font.size = Pt(11.5)
        run.font.bold = True
        run.font.color.rgb = self.COLOR_SECONDARY

    def add_concept_bullets(self, items):
        """Danh sách gạch đầu dòng lý thuyết súc tích"""
        for bold_lead, content in items:
            p = self.doc.add_paragraph()
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.15

            r_bullet = p.add_run("• ")
            r_bullet.font.name = "Arial"
            r_bullet.font.size = Pt(10)
            r_bullet.font.bold = True
            r_bullet.font.color.rgb = self.COLOR_PRIMARY

            if bold_lead:
                r_lead = p.add_run(f"{bold_lead}: ")
                r_lead.font.name = "Arial"
                r_lead.font.size = Pt(10)
                r_lead.font.bold = True
                r_lead.font.color.rgb = self.COLOR_TEXT_MAIN

            r_c = p.add_run(content)
            r_c.font.name = "Arial"
            r_c.font.size = Pt(10)
            r_c.font.color.rgb = self.COLOR_TEXT_MAIN

    def add_syntax_box(self, syntax_title, syntax_code, note=""):
        """Khung Cú pháp chuẩn với font Consolas và nền làm nổi bật"""
        table = self.doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = table.cell(0, 0)
        cell.width = Inches(6.67)
        set_cell_background(cell, "F1F5F9")
        set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
        set_cell_border(cell,
            left={'sz': 16, 'color': '2563EB'},
            top={'sz': 4, 'color': 'CBD5E1'},
            bottom={'sz': 4, 'color': 'CBD5E1'},
            right={'sz': 4, 'color': 'CBD5E1'}
        )

        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2)
        
        r_t = p.add_run(f"📌 CÚ PHÁP CHUẨN: {syntax_title}\n")
        r_t.font.name = "Arial"
        r_t.font.size = Pt(9.5)
        r_t.font.bold = True
        r_t.font.color.rgb = self.COLOR_BLUE_CODE

        r_code = p.add_run(syntax_code)
        r_code.font.name = "Consolas"
        r_code.font.size = Pt(10)
        r_code.font.bold = True
        r_code.font.color.rgb = self.COLOR_TEXT_MAIN

        if note:
            r_note = p.add_run(f"\n💡 {note}")
            r_note.font.name = "Arial"
            r_note.font.size = Pt(9)
            r_note.font.italic = True
            r_note.font.color.rgb = self.COLOR_TEXT_MUTED

        p_after = self.doc.add_paragraph()
        p_after.paragraph_format.space_after = Pt(2)

    def add_code_block(self, code_text, caption="Ví dụ minh họa chuẩn:"):
        """Khối mã nguồn Python có font Consolas, nền xám thanh lịch"""
        table = self.doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = table.cell(0, 0)
        cell.width = Inches(6.67)
        set_cell_background(cell, "F8FAFC")
        set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
        set_cell_border(cell,
            left={'sz': 12, 'color': '0F5132'},
            top={'sz': 4, 'color': 'E2E8F0'},
            bottom={'sz': 4, 'color': 'E2E8F0'},
            right={'sz': 4, 'color': 'E2E8F0'}
        )

        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2)

        if caption:
            r_cap = p.add_run(f"💻 {caption}\n")
            r_cap.font.name = "Arial"
            r_cap.font.size = Pt(9)
            r_cap.font.bold = True
            r_cap.font.color.rgb = self.COLOR_SECONDARY

        r_code = p.add_run(code_text)
        r_code.font.name = "Consolas"
        r_code.font.size = Pt(9.5)
        r_code.font.color.rgb = self.COLOR_TEXT_MAIN

        p_after = self.doc.add_paragraph()
        p_after.paragraph_format.space_after = Pt(2)

    def add_cheat_table(self, headers, rows_data, col_widths=None):
        """Bảng tra cứu nhanh kiểu Cheat Sheet với font Consolas cho cột lệnh"""
        table = self.doc.add_table(rows=len(rows_data) + 1, cols=len(headers))
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.style = 'Table Grid'

        # Header Row
        hdr_cells = table.rows[0].cells
        for idx, text in enumerate(headers):
            hdr_cells[idx].text = text
            set_cell_background(hdr_cells[idx], self.HEX_HEADER_BG)
            set_cell_margins(hdr_cells[idx], top=100, bottom=100, left=120, right=120)
            p = hdr_cells[idx].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            for run in p.runs:
                run.font.name = "Arial"
                run.font.size = Pt(9.5)
                run.font.bold = True
                run.font.color.rgb = RGBColor(255, 255, 255)

        # Body Rows
        for r_idx, row_items in enumerate(rows_data):
            row_cells = table.rows[r_idx + 1].cells
            bg = self.HEX_ROW_ODD_BG if (r_idx % 2 == 1) else self.HEX_ROW_EVEN_BG
            for c_idx, val in enumerate(row_items):
                row_cells[c_idx].text = str(val)
                set_cell_background(row_cells[c_idx], bg)
                set_cell_margins(row_cells[c_idx], top=80, bottom=80, left=120, right=120)
                p = row_cells[c_idx].paragraphs[0]
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.15
                
                # Cột đầu tiên nếu là lệnh/toán tử thì định dạng Consolas
                is_code_col = (c_idx == 0 or (c_idx == 1 and len(row_items) >= 4))
                for run in p.runs:
                    if is_code_col and ("(" in str(val) or "[" in str(val) or "+" in str(val) or "=" in str(val) or len(str(val)) < 25):
                        run.font.name = "Consolas"
                        run.font.size = Pt(9)
                        run.font.bold = True
                        run.font.color.rgb = self.COLOR_TEXT_MAIN
                    else:
                        run.font.name = "Arial"
                        run.font.size = Pt(9)
                        run.font.color.rgb = self.COLOR_TEXT_MAIN

        # Độ rộng cột
        if col_widths:
            for row in table.rows:
                for idx, w in enumerate(col_widths):
                    row.cells[idx].width = Inches(w)

        p_after = self.doc.add_paragraph()
        p_after.paragraph_format.space_after = Pt(4)

    def add_caution_box(self, title, items):
        """Hộp cảnh báo bẫy lỗi thường gặp (Common Pitfalls / Traps)"""
        table = self.doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = table.cell(0, 0)
        cell.width = Inches(6.67)
        set_cell_background(cell, self.HEX_CALLOUT_BG)
        set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
        set_cell_border(cell,
            left={'sz': 16, 'color': 'B45309'},
            top={'sz': 4, 'color': 'FDE68A'},
            bottom={'sz': 4, 'color': 'FDE68A'},
            right={'sz': 4, 'color': 'FDE68A'}
        )

        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2)
        r_t = p.add_run(f"⚠️ {title.upper()}\n")
        r_t.font.name = "Arial"
        r_t.font.size = Pt(9.5)
        r_t.font.bold = True
        r_t.font.color.rgb = self.COLOR_AMBER

        for it in items:
            p_it = cell.add_paragraph()
            p_it.paragraph_format.space_before = Pt(1)
            p_it.paragraph_format.space_after = Pt(1)
            p_it.paragraph_format.line_spacing = 1.15
            
            r_dash = p_it.add_run("✖ ")
            r_dash.font.name = "Arial"
            r_dash.font.size = Pt(9)
            r_dash.font.bold = True
            r_dash.font.color.rgb = self.COLOR_ROSE

            r_text = p_it.add_run(it)
            r_text.font.name = "Arial"
            r_text.font.size = Pt(9)
            r_text.font.color.rgb = self.COLOR_TEXT_MAIN

        p_after = self.doc.add_paragraph()
        p_after.paragraph_format.space_after = Pt(3)

    def save(self, filepath):
        self.doc.save(filepath)
        print(f"Successfully generated Cheat Sheet Word document: {filepath}")

# ==============================================================================
# CONTENT POPULATION: LESSONS 16 TO 32
# ==============================================================================
def build_python_cheat_sheet():
    builder = PythonCheatSheetDocxBuilder()
    builder.add_title_banner()

    # ==========================================================================
    # PHẦN I: KHỞI TẠO MÔI TRƯỜNG, BIẾN, DỮ LIỆU & VÀO - RA (BÀI 16 - 18)
    # ==========================================================================
    builder.add_part_header("I", "Khởi Tạo Môi Trường, Biến, Dữ Liệu & Vào - Ra Cơ Bản", "Nền móng cú pháp, chế độ chạy, lệnh gán và nhập xuất chuẩn trong Python")

    # BÀI 16
    builder.add_lesson_header("Bài 16", "Ngôn ngữ lập trình bậc cao và Python", "NỀN TẢNG")
    builder.add_concept_bullets([
        ("Khái niệm NNLT bậc cao", "Ngôn ngữ gần gũi với ngôn ngữ tự nhiên của con người, có tính độc lập cao, ít phụ thuộc vào phần cứng máy tính và dễ học hơn hợp ngữ / mã máy."),
        ("Cơ chế Thông dịch (Interpreter)", "Python là ngôn ngữ thông dịch (thực thi và dịch từng dòng lệnh khi chạy), khác với các ngôn ngữ biên dịch như C/C++ hay Pascal (phải dịch toàn bộ chương trình sang mã máy trước khi chạy)."),
        ("2 chế độ làm việc trong Python IDLE", "1) Chế độ tương tác (Interactive Mode): Gõ lệnh trực tiếp sau dấu nhắc >>> và nhận kết quả tức thì. 2) Chế độ tệp (Script Mode): Soạn thảo tệp mã nguồn đuôi .py và nhấn F5 để chạy toàn bộ chương trình."),
        ("Quy tắc cú pháp sống còn", "Python phân biệt chữ hoa và chữ thường (case-sensitive). Sử dụng dấu thăng # để viết chú thích (comment). Các khối lệnh được phân tách bằng thụt lề (Indentation - quy chuẩn 4 dấu cách), không dùng ngoặc nhọn { } như C/C++.")
    ])
    builder.add_code_block(
        "# Chú thích: Ví dụ phân biệt hoa - thường và khối lệnh\n"
        "x = 10\n"
        "X = 20  # x và X là hai biến hoàn toàn khác nhau!\n"
        "if x < X:\n"
        "    print('Thụt dòng 4 khoảng trắng xác định khối lệnh trong if')\n"
        "    print('Giá trị x =', x)",
        caption="Phân biệt hoa/thường & quy tắc thụt dòng Indentation:"
    )

    # BÀI 17
    builder.add_lesson_header("Bài 17", "Biến và lệnh gán", "CỐT LÕI")
    builder.add_concept_bullets([
        ("Quy tắc đặt tên biến", "Tên chỉ gồm chữ cái, chữ số và dấu gạch dưới (_); Bắt buộc bắt đầu bằng chữ cái hoặc dấu (_); Tuyệt đối không bắt đầu bằng số, không chứa khoảng trắng hay kí tự đặc biệt (!, @, #, $...); Không được trùng với từ khóa (keywords) của Python."),
        ("Lệnh gán", "Cú pháp: <tên_biến> = <biểu_thức>. Phép gán thực hiện đánh giá biểu thức bên phải trước rồi gán giá trị vào biến bên trái."),
        ("Gán đồng thời & Hoán đổi", "Python cho phép gán nhiều biến cùng lúc: a, b = 1, 2. Hoán đổi giá trị 2 biến cực nhanh không cần biến trung gian: a, b = b, a."),
        ("4 kiểu dữ liệu cơ sở", "int (số nguyên: 10, -5), float (số thực: 3.14, -0.5), bool (logic: True, False), str (xâu kí tự: 'Python', \"Tin hoc\"). Dùng hàm type(x) để kiểm tra kiểu của x.")
    ])
    builder.add_cheat_table(
        headers=["Phép toán", "Kí hiệu", "Ý nghĩa", "Ví dụ minh họa", "Kết quả"],
        rows_data=[
            ["Cộng / Trừ", "+ , -", "Cộng hoặc trừ hai số", "15 + 4  |  15 - 4", "19  |  11"],
            ["Nhân", "*", "Nhân hai số", "6 * 7", "42"],
            ["Chia số thực", "/", "Chia thực (luôn trả về float)", "7 / 2", "3.5"],
            ["Chia lấy nguyên", "//", "Lấy phần nguyên của phép chia", "7 // 2  |  -7 // 2", "3  |  -4"],
            ["Chia lấy phần dư", "%", "Lấy số dư của phép chia", "7 % 2  |  16 % 5", "1  |  1"],
            ["Lũy thừa", "**", "Tính x mũ y (x^y)", "2 ** 3  |  9 ** 0.5", "8  |  3.0"]
        ],
        col_widths=[1.1, 0.9, 1.8, 1.6, 1.27]
    )
    builder.add_syntax_box(
        "Toán tử gán tăng cường (Compound Assignment)",
        "a += 1   # Tương đương: a = a + 1 (Tăng a thêm 1 đơn vị)\n"
        "s -= 5   # Tương đương: s = s - 5 (Giảm s đi 5 đơn vị)\n"
        "p *= 2   # Tương đương: p = p * 2 (Nhân đôi p)\n"
        "x //= 10 # Tương đương: x = x // 10 (Bỏ chữ số tận cùng của x)",
        note="Các toán tử gán rút gọn giúp mã nguồn ngắn gọn và tăng tốc độ xử lý khi thực thi."
    )
    builder.add_caution_box("Bẫy lỗi thường gặp ở Bài 17", [
        "Nhầm lẫn giữa phép chia thực / và chia nguyên //: Phép / luôn luôn trả về kiểu số thực (float), ví dụ 4 / 2 ra 2.0 chứ không phải 2.",
        "Đặt tên biến bắt đầu bằng chữ số (ví dụ: 1a = 10 ➔ Báo lỗi SyntaxError).",
        "Số nguyên trong Python không bị giới hạn độ dài bit (không lo tràn số như C++), nhưng số thực float có giới hạn độ chính xác thập phân."
    ])

    # BÀI 18
    builder.add_lesson_header("Bài 18", "Các lệnh vào - ra đơn giản", "THỰC HÀNH VÀO RA")
    builder.add_concept_bullets([
        ("Lệnh xuất dữ liệu print()", "print(*objects, sep=' ', end='\\n'): In các giá trị ra màn hình. Mặc định các giá trị cách nhau 1 khoảng trắng (sep=' ') và kết thúc bằng kí tự xuống dòng (end='\\n'). Có thể tùy chỉnh sep='' hoặc end=' '."),
        ("Định dạng xâu f-string", "Cách in hiện đại, trực quan: print(f\"Tổng là: {tong}\") hoặc làm tròn số thực 2 chữ số thập phân: print(f\"{dtb:.2f}\")."),
        ("Lệnh nhập dữ liệu input()", "Cú pháp: biến = input(dòng_nhắc). ⚠️ QUY TẮC BẤT DI BẤT DỊCH: Dữ liệu nhận từ input() LUÔN LUÔN là kiểu xâu kí tự (str), kể cả khi người dùng gõ số 123!"),
        ("Ép kiểu dữ liệu (Type Casting)", "Để tính toán số học, bắt buộc phải ép kiểu dữ liệu: int(x) (chuyển sang số nguyên), float(x) (chuyển sang số thực), str(x) (chuyển sang xâu kí tự).")
    ])
    builder.add_syntax_box(
        "Nhập dữ liệu số & Nhập nhiều biến trên 1 dòng",
        "# 1. Nhập số nguyên đơn lẻ:\n"
        "n = int(input('Nhập số nguyên n: '))\n\n"
        "# 2. Nhập số thực đơn lẻ:\n"
        "r = float(input('Nhập bán kính r: '))\n\n"
        "# 3. Nhập hai số nguyên trên CÙNG 1 DÒNG (cách nhau bởi dấu cách):\n"
        "a, b = map(int, input().split())\n\n"
        "# 4. Nhập danh sách nhiều số nguyên trên 1 dòng:\n"
        "arr = list(map(int, input().split()))",
        note="input().split() tách dòng nhập thành các xâu con; map(int, ...) ép từng xâu con sang số nguyên."
    )

    # ==========================================================================
    # PHẦN II: CẤU TRÚC ĐIỀU KHIỂN RẼ NHÁNH VÀ LẶP (BÀI 19 - 21)
    # ==========================================================================
    builder.add_part_header("II", "Cấu Trúc Điều Khiển Rẽ Nhánh Và Lặp", "Cấu trúc ra quyết định if-elif-else, vòng lặp xác định for và vòng lặp vô định while")

    # BÀI 19
    builder.add_lesson_header("Bài 19", "Câu lệnh rẽ nhánh if", "ĐIỀU KIỆN")
    builder.add_concept_bullets([
        ("Phép toán so sánh", "== (so bằng), != (khác nhau), > (lớn hơn), < (nhỏ hơn), >= (lớn hơn hoặc bằng), <= (nhỏ hơn hoặc bằng). Kết quả trả về kiểu bool (True hoặc False)."),
        ("Phép toán logic", "and (đúng khi CẢ HAI đều đúng), or (đúng khi CÓ ÍT NHẤT MỘT điều kiện đúng), not (phủ định: not True thành False, not False thành True)."),
        ("3 Dạng câu lệnh rẽ nhánh", "1) Dạng thiếu: if <đk>: <khối lệnh>. 2) Dạng đủ: if <đk>: <khối 1> else: <khối 2>. 3) Dạng đa nhánh: if <đk 1>: <khối 1> elif <đk 2>: <khối 2> ... else: <khối n>.")
    ])
    builder.add_code_block(
        "# Mẫu cấu trúc rẽ nhánh đa nhánh xếp loại học sinh\n"
        "dtb = float(input('Nhập điểm trung bình: '))\n"
        "if dtb >= 8.0:\n"
        "    print('Xếp loại: Giỏi')\n"
        "elif dtb >= 6.5:\n"
        "    print('Xếp loại: Khá')\n"
        "elif dtb >= 5.0:\n"
        "    print('Xếp loại: Trung bình')\n"
        "else:\n"
        "    print('Xếp loại: Chưa đạt')",
        caption="Mẫu câu lệnh rẽ nhánh đa nhánh chuẩn:"
    )
    builder.add_caution_box("Bẫy lỗi thường gặp ở Bài 19", [
        "Quên dấu hai chấm (:) ở cuối mỗi dòng mệnh đề if, elif, else.",
        "Nhầm lẫn giữa toán tử gán = và toán tử so sánh bằng == (Ví dụ viết if a = 5: sẽ lập tức báo lỗi SyntaxError).",
        "Thụt lề không đều giữa các dòng trong cùng một khối lệnh con."
    ])

    # BÀI 20
    builder.add_lesson_header("Bài 20", "Câu lệnh lặp for", "VÒNG LẶP XÁC ĐỊNH")
    builder.add_concept_bullets([
        ("Bản chất vòng lặp for", "Dùng để lặp với số lần biết trước hoặc duyệt tuần tự qua các phần tử của một vùng dữ liệu (range, list, string)."),
        ("Cú pháp chuẩn", "for <biến_chạy> in <vùng_lặp>: <khối_lệnh_lặp>.")
    ])
    builder.add_cheat_table(
        headers=["Cú pháp range()", "Dãy giá trị sinh ra", "Số lần lặp", "Ví dụ cụ thể"],
        rows_data=[
            ["range(n)", "0, 1, 2, ..., n - 1 (bắt đầu từ 0)", "n lần", "range(5) ➔ 0, 1, 2, 3, 4"],
            ["range(start, stop)", "start, start+1, ..., stop - 1", "stop - start", "range(2, 6) ➔ 2, 3, 4, 5"],
            ["range(start, stop, step)", "start, start+step, ... (dừng trước stop)", "Phụ thuộc step", "range(1, 10, 2) ➔ 1, 3, 5, 7, 9"],
            ["range(start, stop, -step)", "Đếm lùi (start > stop, bước âm)", "Phụ thuộc step", "range(5, 0, -1) ➔ 5, 4, 3, 2, 1"]
        ],
        col_widths=[1.8, 2.3, 1.2, 1.37]
    )
    builder.add_code_block(
        "# Mẫu tính tổng dồn S = 1 + 2 + 3 + ... + n\n"
        "n = int(input('Nhập n: '))\n"
        "tong = 0\n"
        "for i in range(1, n + 1):  # Chú ý phải là n + 1 để lấy đến n\n"
        "    tong += i\n"
        "print('Tổng S =', tong)",
        caption="Thuật toán cộng dồn kinh điển với vòng lặp for:"
    )

    # BÀI 21
    builder.add_lesson_header("Bài 21", "Câu lệnh lặp while", "VÒNG LẶP VÔ ĐỊNH")
    builder.add_concept_bullets([
        ("Bản chất vòng lặp while", "Dùng khi chưa xác định trước số lần lặp, vòng lặp phụ thuộc vào một điều kiện logic."),
        ("Cú pháp & cơ chế", "while <điều_kiện>: <khối_lệnh>. Điều kiện được kiểm tra trước mỗi vòng lặp. Nếu True ➔ thực thi khối lệnh. Khi điều kiện thành False ➔ dừng lặp."),
        ("Lệnh break & continue", "break: Bẻ gãy và thoát lập tức khỏi vòng lặp gần nhất. continue: Bỏ qua phần còn lại của vòng lặp hiện tại, chuyển ngay sang lần lặp kế tiếp.")
    ])
    builder.add_code_block(
        "# Tìm ước chung lớn nhất (UCLN) bằng thuật toán Euclid với while\n"
        "a, b = map(int, input('Nhập 2 số a, b: ').split())\n"
        "while b != 0:\n"
        "    a, b = b, a % b\n"
        "print('Ước chung lớn nhất là:', a)",
        caption="Thuật toán tìm UCLN kinh điển với vòng lặp while:"
    )
    builder.add_caution_box("Cạm bẫy vòng lặp vô tận (Infinite Loop)", [
        "Vòng lặp while sẽ chạy mãi mãi làm treo máy nếu không có câu lệnh làm thay đổi điều kiện lặp bên trong thân vòng lặp.",
        "Nhấn tổ hợp phím Ctrl + C trên bàn phím nếu muốn cưỡng bức dừng chương trình đang bị lặp vô tận."
    ])

    # ==========================================================================
    # PHẦN III: CẤU TRÚC DỮ LIỆU DANH SÁCH (LIST) & XÂU KÍ TỰ (STRING) (BÀI 22 - 25)
    # ==========================================================================
    builder.add_part_header("III", "Cấu Trúc Dữ Liệu Danh Sách (List) & Xâu Kí Tự (String)", "Kỹ thuật chỉ số âm/dương, các phương thức chỉnh sửa danh sách và thao tác xử lý xâu")

    # BÀI 22
    builder.add_lesson_header("Bài 22", "Kiểu dữ liệu danh sách (List)", "DANH SÁCH")
    builder.add_concept_bullets([
        ("Khái niệm danh sách", "Là tập hợp các phần tử có thứ tự, đặt trong cặp ngoặc vuông [ ], các phần tử phân tách bởi dấu phẩy. Danh sách có thể chứa các kiểu dữ liệu khác nhau."),
        ("Đánh chỉ số (Indexing)", "Chiều thuận (từ trái qua phải): bắt đầu từ 0 đến len - 1. Chiều nghịch (từ phải qua trái): bắt đầu từ -1 đến -len."),
        ("Tính chất biến đổi (Mutable)", "Danh sách trong Python là đối tượng có thể thay đổi nội dung: có thể gán giá trị mới a[i] = giá_trị_mới để cập nhật phần tử tại vị trí i."),
        ("Toán tử in và len()", "len(a) trả về số lượng phần tử. x in a trả về True nếu x có trong a, ngược lại trả về False. x not in a trả về True nếu x không có trong a."),
        ("Cắt lát danh sách (Slicing)", "Trích xuất danh sách con tương tự xâu kí tự: a[start:stop] lấy từ chỉ số start đến stop - 1. a[:k] lấy k phần tử đầu; a[-k:] lấy k phần tử cuối; a[::-1] tạo danh sách đảo ngược mới.")
    ])

    # BÀI 23
    builder.add_lesson_header("Bài 23", "Một số lệnh làm việc với dữ liệu danh sách", "PHƯƠNG THỨC LIST")
    builder.add_cheat_table(
        headers=["Lệnh / Phương thức", "Cú pháp mẫu", "Ý nghĩa chức năng", "Ví dụ kết quả"],
        rows_data=[
            ["append()", "a.append(x)", "Thêm phần tử x vào CUỐI danh sách", "[1, 2].append(3) ➔ [1, 2, 3]"],
            ["insert()", "a.insert(i, x)", "Chèn phần tử x vào vị trí chỉ số i", "[1, 3].insert(1, 2) ➔ [1, 2, 3]"],
            ["pop()", "a.pop([i])", "Lấy ra và xóa phần tử tại chỉ số i (mặc định xóa cuối)", "x = [1, 2].pop() ➔ x=2, a=[1]"],
            ["remove()", "a.remove(x)", "Xóa phần tử ĐẦU TIÊN có giá trị bằng x", "[1, 2, 1].remove(1) ➔ [2, 1]"],
            ["del", "del a[i]", "Xóa phần tử tại vị trí chỉ số i", "a = [10, 20, 30]; del a[1] ➔ [10, 30]"],
            ["clear()", "a.clear()", "Xóa sạch toàn bộ phần tử trong danh sách", "[1, 2, 3].clear() ➔ [ ]"],
            ["count()", "a.count(x)", "Đếm số lần xuất hiện của phần tử x", "[1, 2, 1, 1].count(1) ➔ 3"],
            ["reverse()", "a.reverse()", "Đảo ngược thứ tự các phần tử tại chỗ (in-place)", "[1, 2, 3].reverse() ➔ [3, 2, 1]"],
            ["sum()", "sum(a)", "Tính tổng các phần tử số trong danh sách", "sum([1, 2, 3, 4]) ➔ 10"],
            ["min() / max()", "min(a), max(a)", "Tìm giá trị nhỏ nhất / lớn nhất", "min([5, 2, 9]) ➔ 2; max ➔ 9"],
            ["sort()", "a.sort()", "Sắp xếp danh sách tăng dần trực tiếp", "[3, 1, 2].sort() ➔ [1, 2, 3]"]
        ],
        col_widths=[1.3, 1.4, 2.2, 1.77]
    )
    builder.add_code_block(
        "# 2 Cách duyệt danh sách bằng vòng lặp for:\n"
        "ds = [10, 25, 40, 55]\n\n"
        "# Cách 1: Duyệt trực tiếp qua từng phần tử (khi không cần thay đổi vị trí)\n"
        "for x in ds:\n"
        "    print(x, end=' ')\n\n"
        "# Cách 2: Duyệt qua chỉ số (khi cần chỉ số hoặc thay đổi phần tử)\n"
        "for i in range(len(ds)):\n"
        "    if ds[i] % 2 == 0:\n"
        "        ds[i] = ds[i] * 2  # Nhân đôi phần tử chẵn",
        caption="2 kỹ thuật duyệt danh sách cần nắm vững:"
    )

    # BÀI 24
    builder.add_lesson_header("Bài 24", "Xâu kí tự (String)", "XÂU KÍ TỰ")
    builder.add_concept_bullets([
        ("Khái niệm & Chỉ số", "Xâu kí tự là dãy các kí tự đặt trong cặp dấu nháy đơn ' ' hoặc nháy kép \" \". Chỉ số xâu đánh số y hệt danh sách: từ 0 đến len - 1 (hoặc -1 về trước)."),
        ("⚠️ ĐẶC TÍNH BẤT BIẾN (IMMUTABLE)", "Xâu trong Python KHÔNG THỂ THAY ĐỔI trực tiếp từng kí tự! Lệnh s[0] = 'A' sẽ gây lỗi TypeError. Muốn sửa xâu, bắt buộc phải tạo ra một xâu mới."),
        ("Toán tử trên xâu", "Nối xâu (+): 'Tin' + 'hoc' ➔ 'Tinhoc'. Nhân bản (*): 'Hi!' * 3 ➔ 'Hi!Hi!Hi!'. Kiểm tra xâu con (in, not in): 'an' in 'Ha Noi' ➔ True."),
        ("Cắt lát xâu (Slicing)", "Cú pháp: s[start:stop:step]. Cắt từ chỉ số start đến stop - 1. Đảo ngược xâu siêu nhanh: s[::-1]."),
        ("Hàm ord() và chr()", "ord(c): Trả về mã Unicode/ASCII của kí tự c (ví dụ ord('A') ➔ 65, ord('a') ➔ 97). chr(code): Trả về kí tự có mã code tương ứng (ví dụ chr(65) ➔ 'A'). Hữu ích khi duyệt bảng chữ cái hoặc mã hóa.")
    ])

    # BÀI 25
    builder.add_lesson_header("Bài 25", "Một số lệnh làm việc với xâu kí tự", "PHƯƠNG THỨC XÂU")
    builder.add_cheat_table(
        headers=["Phương thức", "Cú pháp mẫu", "Công dụng chức năng", "Ví dụ minh họa"],
        rows_data=[
            ["split()", "s.split(sep)", "Tách xâu thành danh sách các từ", "'a b c'.split() ➔ ['a', 'b', 'c']"],
            ["join()", "sep.join(list_s)", "Nối danh sách xâu con thành một xâu", "'-'.join(['A', 'B']) ➔ 'A-B'"],
            ["find()", "s.find(sub)", "Tìm vị trí đầu tiên của sub (trả về -1 nếu không có)", "'Python'.find('th') ➔ 2"],
            ["count()", "s.count(sub)", "Đếm số lần xuất hiện của xâu con sub", "'banana'.count('an') ➔ 2"],
            ["replace()", "s.replace(old, new)", "Thay thế mọi xâu con old bằng xâu new", "'2025'.replace('5', '6') ➔ '2026'"],
            ["isdigit()", "s.isdigit()", "Kiểm tra xâu chỉ gồm các chữ số (0-9)", "'1234'.isdigit() ➔ True"],
            ["isalpha()", "s.isalpha()", "Kiểm tra xâu chỉ gồm các chữ cái", "'Python'.isalpha() ➔ True"],
            ["lower() / upper()", "s.lower(), s.upper()", "Chuyển thành chữ thường / chữ in hoa", "'Abc'.lower() ➔ 'abc'"],
            ["strip()", "s.strip()", "Cắt bỏ khoảng trắng thừa ở hai đầu xâu", "'  Hello  '.strip() ➔ 'Hello'"]
        ],
        col_widths=[1.2, 1.4, 2.3, 1.77]
    )
    builder.add_code_block(
        "# Tách các từ trong câu và đếm số lượng từ\n"
        "cau = input('Nhập một câu văn: ')\n"
        "danh_sach_tu = cau.split()  # Tự động loại bỏ khoảng trắng thừa\n"
        "print('Số lượng từ trong câu là:', len(danh_sach_tu))\n"
        "print('Từ viết hoa toàn bộ:', [tu.upper() for tu in danh_sach_tu])",
        caption="Ứng dụng xử lý xâu chuẩn bằng split():"
    )

    # ==========================================================================
    # PHẦN IV: HÀM VÀ THIẾT KẾ CHƯƠNG TRÌNH THEO MODULE (BÀI 26 - 28)
    # ==========================================================================
    builder.add_part_header("IV", "Hàm Và Thiết Kế Chương Trình Theo Module", "Định nghĩa hàm def, tham số mặc định, lệnh return và phạm vi biến cục bộ/toàn cục")

    # BÀI 26
    builder.add_lesson_header("Bài 26", "Hàm trong Python", "ĐỊNH NGHĨA HÀM")
    builder.add_concept_bullets([
        ("Khái niệm hàm", "Là một khối lệnh có tên, thực hiện một nhiệm vụ cụ thể, có thể tái sử dụng nhiều lần mà không cần viết lại mã nguồn."),
        ("Cú pháp định nghĩa hàm", "def <tên_hàm>(<danh_sách_tham_số>): <khối_lệnh_của_hàm> return <giá_trị_trả_về>."),
        ("Lệnh return", "Trả về kết quả cho nơi gọi hàm và KẾT THÚC HÀM NGAY LẬP TỨC. Nếu hàm không có lệnh return (hoặc chỉ ghi return), hàm sẽ ngầm định trả về giá trị đặc biệt None."),
        ("Lợi ích của hàm", "Giúp chương trình ngắn gọn, sáng sủa, tránh lặp mã, thuận tiện kiểm thử, dễ bảo trì và phân công nhóm.")
    ])

    # BÀI 27
    builder.add_lesson_header("Bài 27", "Tham số của hàm", "THAM SỐ & ĐỐI SỐ")
    builder.add_concept_bullets([
        ("Tham số vs Đối số", "Tham số (Parameter): Tên biến được khai báo ở phần định nghĩa hàm (def f(x, y):). Đối số (Argument): Giá trị thực tế được truyền vào khi gọi hàm (f(3, 5))."),
        ("Tham số có giá trị mặc định", "Cho phép hàm được gọi với ít đối số hơn. QUY TẮC BẮT BUỘC: Tham số có giá trị mặc định PHẢI ĐẶT SAU các tham số thông thường (ví dụ: def chao(ten, loi_chao='Xin chao'):)."),
        ("Truyền đối số theo tên (Keyword)", "Khi gọi hàm, có thể chỉ định rõ tên tham số để không phụ thuộc vào thứ tự: chao(loi_chao='Hello', ten='Nam').")
    ])

    # BÀI 28
    builder.add_lesson_header("Bài 28", "Phạm vi của biến", "BIẾN CỤC BỘ & TOÀN CỤC")
    builder.add_concept_bullets([
        ("Biến cục bộ (Local variable)", "Được khai báo BÊN TRONG hàm. Chỉ có hiệu lực và được sử dụng bên trong hàm đó. Khi hàm kết thúc, biến cục bộ sẽ tự động bị giải phóng khỏi bộ nhớ."),
        ("Biến toàn cục (Global variable)", "Được khai báo BÊN NGOÀI tất cả các hàm. Có thể truy xuất và đọc giá trị từ bất kì đâu trong chương trình."),
        ("Từ khóa global", "Khi muốn THAY ĐỔI / GÁN LẠI giá trị của biến toàn cục từ BÊN TRONG một hàm, bắt buộc phải khai báo từ khóa global <tên_biến> trước khi gán. Nếu không, Python sẽ ngầm định tạo ra một biến cục bộ mới trùng tên!")
    ])
    builder.add_code_block(
        "dem = 0  # Biến toàn cục (Global)\n\n"
        "def tang_dem():\n"
        "    global dem  # Bắt buộc phải có nếu muốn sửa biến dem toàn cục\n"
        "    dem += 1\n"
        "    x = 100     # Biến cục bộ (Local) - ra ngoài hàm không tồn tại!\n\n"
        "tang_dem()\n"
        "print('dem sau khi tang:', dem)  # In ra 1\n"
        "# print(x) ➔ Sẽ báo lỗi NameError vì x chỉ sống bên trong hàm tang_dem!",
        caption="Phân biệt phạm vi biến và cách dùng từ khóa global:"
    )

    # ==========================================================================
    # PHẦN V: KIỂM THỬ, GỠ LỖI VÀ ÔN TẬP THUẬT TOÁN CƠ BẢN (BÀI 29 - 32)
    # ==========================================================================
    builder.add_part_header("V", "Kiểm Thử, Gỡ Lỗi & Ôn Tập Các Thuật Toán Nền Tảng", "Phân loại lỗi, kỹ thuật gỡ lỗi và 6 mô hình thuật toán trọng tâm thi học kì & HSG")

    # BÀI 29
    builder.add_lesson_header("Bài 29", "Nhận biết lỗi chương trình", "CHẨN ĐOÁN LỖI")
    builder.add_cheat_table(
        headers=["Loại lỗi", "Tên ngoại lệ thường gặp", "Nguyên nhân gây ra", "Cách khắc phục"],
        rows_data=[
            ["Lỗi cú pháp (SyntaxError)", "SyntaxError\nIndentationError", "Viết sai ngữ pháp, quên dấu :, đóng mở ngoặc sai, thụt lề lộn xộn", "Đọc số dòng báo lỗi trong thông báo, kiểm tra dấu : và thụt lề."],
            ["Lỗi chia cho 0 (ZeroDivision)", "ZeroDivisionError", "Thực hiện phép chia (/ , // , %) cho số 0", "Thêm câu lệnh if mẫu != 0: trước khi chia."],
            ["Lỗi kiểu dữ liệu (TypeError)", "TypeError", "Thực hiện phép toán giữa 2 kiểu không tương thích (như 'abc' + 5)", "Ép kiểu dữ liệu đồng nhất bằng int(), float() hoặc str()."],
            ["Lỗi giá trị (ValueError)", "ValueError", "Hàm nhận giá trị đúng kiểu nhưng giá trị không hợp lệ (int('abc'))", "Kiểm tra định dạng chuỗi trước khi ép kiểu."],
            ["Lỗi vượt chỉ số (IndexError)", "IndexError: list index out of range", "Truy cập phần tử có chỉ số vượt quá độ dài danh sách/xâu", "Kiểm tra chỉ số i phải nằm trong khoảng 0 <= i < len(a)."],
            ["Lỗi chưa định nghĩa (NameError)", "NameError: name 'x' is not defined", "Sử dụng biến hoặc gọi hàm chưa được gán hoặc sai chính tả", "Khai báo biến trước khi dùng; kiểm tra hoa/thường tên biến."]
        ],
        col_widths=[1.5, 1.4, 2.2, 1.57]
    )

    # BÀI 30
    builder.add_lesson_header("Bài 30", "Kiểm thử và gỡ lỗi chương trình", "KIỂM THỬ & GỠ LỖI")
    builder.add_concept_bullets([
        ("Kiểm thử (Testing) vs Gỡ lỗi (Debugging)", "Kiểm thử: Quá trình chạy chương trình với các bộ dữ liệu đầu vào khác nhau nhằm PHÁT HIỆN LỖI. Gỡ lỗi: Quá trình TÌM VỊ TRÍ NGUYÊN NHÂN gây lỗi và SỬA CHỮA lỗi đó."),
        ("Thiết kế bộ dữ liệu kiểm thử (Test Cases)", "Phải kiểm tra đủ 3 nhóm: 1) Dữ liệu thông thường. 2) Dữ liệu cực trị / biên (n = 0, n = 1, danh sách rỗng [ ], số âm). 3) Dữ liệu bẫy đặc biệt."),
        ("Kỹ thuật gỡ lỗi bằng lệnh print()", "Chèn các dòng lệnh print() tại các vị trí nghi ngờ để in vết giá trị trung gian của biến sau mỗi bước lặp hoặc sau mỗi nhánh điều kiện.")
    ])

    # BÀI 31
    builder.add_lesson_header("Bài 31", "Thực hành viết chương trình đơn giản", "QUY TRÌNH 4 BƯỚC")
    builder.add_concept_bullets([
        ("Bước 1: Xác định bài toán", "Đọc kĩ đề, xác định rõ ràng ĐẦU VÀO (Input: kiểu gì, giới hạn ra sao) và ĐẦU RA (Output: kết quả cần xuất là gì)."),
        ("Bước 2: Thiết kế thuật toán", "Lựa chọn cấu trúc dữ liệu phù hợp (biến đơn, List hay Xâu); vạch ra các bước xử lý logic chi tiết bằng ngôn ngữ tự nhiên hoặc sơ đồ khối."),
        ("Bước 3: Viết chương trình (Coding)", "Cài đặt thuật toán bằng mã Python chuẩn, chia nhỏ thành các hàm nếu bài toán phức tạp, đặt tên biến có ý nghĩa gợi nhớ."),
        ("Bước 4: Kiểm thử và hoàn thiện", "Chạy thử với bộ test thông thường, test biên; tối ưu hóa thời gian chạy và bổ sung chú thích rõ ràng.")
    ])

    # BÀI 32
    builder.add_lesson_header("Bài 32", "Ôn tập lập trình Python", "6 MÔ HÌNH THUẬT TOÁN KINH ĐIỂN")
    builder.add_syntax_box(
        "Mô hình 1: Đếm & Tính tổng tích lũy (Accumulator Pattern)",
        "# Đếm số lượng và tính tổng các số chẵn trong danh sách a\n"
        "a = [12, 7, 9, 24, 18, 5]\n"
        "dem = 0\n"
        "tong = 0\n"
        "for x in a:\n"
        "    if x % 2 == 0:\n"
        "        dem += 1\n"
        "        tong += x\n"
        "print('Số phần tử chẵn:', dem, '- Tổng:', tong)"
    )

    builder.add_syntax_box(
        "Mô hình 2: Tìm phần tử Lớn nhất (Max) / Nhỏ nhất (Min) thủ công",
        "# Thuật toán tìm giá trị lớn nhất trong danh sách không dùng hàm max() có sẵn\n"
        "a = [15, 42, 8, 91, 23]\n"
        "max_val = a[0]  # Khởi tạo max bằng phần tử đầu tiên\n"
        "for x in a:\n"
        "    if x > max_val:\n"
        "        max_val = x\n"
        "print('Giá trị lớn nhất là:', max_val)"
    )

    builder.add_syntax_box(
        "Mô hình 3: Kỹ thuật đặt lính canh / Cờ hiệu tìm kiếm (Linear Search Flag)",
        "# Kiểm tra xem trong danh sách có số nguyên tố hay không bằng cờ hiệu (flag)\n"
        "def la_nguyen_to(n):\n"
        "    if n < 2:\n"
        "        return False\n"
        "    for i in range(2, int(n**0.5) + 1):\n"
        "        if n % i == 0:\n"
        "            return False\n"
        "    return True\n\n"
        "ds = [4, 6, 8, 11, 14]\n"
        "tim_thay = False\n"
        "for x in ds:\n"
        "    if la_nguyen_to(x):\n"
        "        tim_thay = True\n"
        "        print('Tìm thấy số nguyên tố đầu tiên:', x)\n"
        "        break  # Dừng ngay khi tìm thấy\n"
        "if not tim_thay:\n"
        "    print('Danh sách không chứa số nguyên tố nào!')"
    )

    builder.add_syntax_box(
        "Mô hình 4: Lọc phần tử theo điều kiện (Filtering Pattern)",
        "# Lọc ra danh sách mới chỉ chứa các xâu có độ dài >= 5 kí tự\n"
        "ds_tu = ['Tin', 'Hoc', 'Python', 'Lap', 'Trinh', 'May', 'Tinh']\n"
        "ds_dai = []\n"
        "for tu in ds_tu:\n"
        "    if len(tu) >= 5:\n"
        "        ds_dai.append(tu)\n"
        "print('Các từ dài >= 5 kí tự:', ds_dai)  # ['Python', 'Trinh']"
    )

    builder.add_syntax_box(
        "Mô hình 5: Kiểm tra số nguyên tố tối ưu O(√n)",
        "def la_so_nguyen_to(n):\n"
        "    if n < 2:\n"
        "        return False\n"
        "    # Chỉ cần kiểm tra các ước từ 2 đến căn bậc hai của n\n"
        "    for i in range(2, int(n**0.5) + 1):\n"
        "        if n % i == 0:\n"
        "            return False\n"
        "    return True\n\n"
        "# Ứng dụng: Đếm số lượng số nguyên tố trong đoạn [a, b]\n"
        "a, b = map(int, input('Nhập 2 số a b: ').split())\n"
        "dem_nt = sum(1 for x in range(a, b + 1) if la_so_nguyen_to(x))\n"
        "print(f'Số lượng số nguyên tố trong [{a}, {b}] là:', dem_nt)",
        note="Thuật toán chuẩn tối ưu nhất cho học sinh lớp 10, chạy nhanh gấp hàng trăm lần so với duyệt tới n - 1."
    )

    builder.add_syntax_box(
        "Mô hình 6: Tách các chữ số & Tính tổng chữ số của số nguyên dương n",
        "# Bóc tách từng chữ số từ hàng đơn vị sang trái bằng phép chia % 10 và // 10\n"
        "n = int(input('Nhập số nguyên dương n: '))\n"
        "tong_cs = 0\n"
        "so_luong_cs = 0\n"
        "tam = n\n"
        "while tam > 0:\n"
        "    cs = tam % 10         # Lấy chữ số tận cùng bên phải\n"
        "    tong_cs += cs         # Cộng dồn chữ số\n"
        "    so_luong_cs += 1      # Đếm số lượng chữ số\n"
        "    tam //= 10            # Bỏ chữ số tận cùng bên phải\n"
        "print(f'Số {n} có {so_luong_cs} chữ số, tổng các chữ số = {tong_cs}')",
        note="Mô hình kinh điển xuất hiện trong hầu hết các đề thi học kì, kiểm tra định kì và thi HSG Tin học."
    )

    # Bảng tổng kết các hàm có sẵn quan trọng nhất trong Python 10
    builder.add_cheat_table(
        headers=["Hàm có sẵn", "Cú pháp mẫu", "Ý nghĩa trả về", "Ví dụ kết quả"],
        rows_data=[
            ["len()", "len(s) hoặc len(a)", "Độ dài xâu hoặc số phần tử danh sách", "len('Tin') ➔ 3"],
            ["abs()", "abs(x)", "Giá trị tuyệt đối của số x", "abs(-15.5) ➔ 15.5"],
            ["round()", "round(x, n)", "Làm tròn số thực x đến n chữ số thập phân", "round(3.14159, 2) ➔ 3.14"],
            ["sum()", "sum(iterable)", "Tổng các phần tử trong danh sách / tuple", "sum([1, 2, 3]) ➔ 6"],
            ["min() / max()", "min(a), max(a)", "Phần tử nhỏ nhất / lớn nhất", "max([4, 9, 2]) ➔ 9"],
            ["sorted()", "sorted(a)", "Trả về danh sách mới đã sắp xếp tăng dần", "sorted([3, 1, 2]) ➔ [1, 2, 3]"],
            ["map()", "map(func, iterable)", "Áp dụng hàm func lên từng phần tử", "list(map(int, ['1', '2'])) ➔ [1, 2]"]
        ],
        col_widths=[1.2, 1.5, 2.3, 1.67]
    )

    # Save
    out_path = os.path.abspath(r"D:\GitHub\VietTeach\lessons\lop-10\cam-nang-tra-cuu-nhanh-python-chu-de-5-bai-16-32.docx")
    builder.save(out_path)

if __name__ == "__main__":
    build_python_cheat_sheet()
