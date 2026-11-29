# -*- coding: utf-8 -*-
"""
Generator: Sổ tay tra cứu nhanh Bài 16 - Ngôn ngữ lập trình bậc cao và Python
Phong cách: Giấy chấm màu kem, ô tra cứu viền bo mềm, bảng tra cứu thực chiến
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

def set_cell_background(cell, fill_hex):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tc_pr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tc_mar.append(node)
    tc_pr.append(tc_mar)

def set_cell_border(cell, **kwargs):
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

class Bai16DocxBuilder:
    def __init__(self):
        self.doc = docx.Document()
        self._setup_page()

    def _setup_page(self):
        for s in self.doc.sections:
            s.page_width = Inches(8.27)
            s.page_height = Inches(11.69)
            s.top_margin = Inches(0.5)
            s.bottom_margin = Inches(0.5)
            s.left_margin = Inches(0.6)
            s.right_margin = Inches(0.6)

            header = s.header
            hp = header.paragraphs[0]
            hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            hrun = hp.add_run("VIETTEACH • SỔ TAY TRA CỨU NHANH TIN HỌC 10 (GDPT 2018)")
            hrun.font.name = "Arial"
            hrun.font.size = Pt(8)
            hrun.font.color.rgb = RGBColor(148, 163, 184)

            footer = s.footer
            fp = footer.paragraphs[0]
            fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            frun = fp.add_run("Bài 16: Ngôn ngữ lập trình bậc cao và Python  |  Trang 1 / 1")
            frun.font.name = "Arial"
            frun.font.size = Pt(8)
            frun.font.color.rgb = RGBColor(148, 163, 184)

    def add_header(self):
        t = self.doc.add_table(rows=1, cols=2)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        row = t.rows[0]
        
        c0 = row.cells[0]
        c0.width = Inches(5.2)
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_before = Pt(0)
        p0.paragraph_format.space_after = Pt(1)

        r_badge = p0.add_run("🐍 CHỦ ĐỀ 5 • BÀI 16  ")
        r_badge.font.name = "Arial"
        r_badge.font.size = Pt(9)
        r_badge.font.bold = True
        r_badge.font.color.rgb = RGBColor(29, 78, 216)

        r_title = p0.add_run("\nNGÔN NGỮ LẬP TRÌNH BẬC CAO VÀ PYTHON")
        r_title.font.name = "Arial"
        r_title.font.size = Pt(14)
        r_title.font.bold = True
        r_title.font.color.rgb = RGBColor(15, 23, 42)

        r_sub = p0.add_run("\nSách giáo khoa Tin học 10 - Kết nối tri thức với cuộc sống")
        r_sub.font.name = "Arial"
        r_sub.font.size = Pt(8.5)
        r_sub.font.italic = True
        r_sub.font.color.rgb = RGBColor(100, 116, 139)

        c1 = row.cells[1]
        c1.width = Inches(1.87)
        p1 = c1.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p1.paragraph_format.space_before = Pt(2)
        p1.paragraph_format.space_after = Pt(1)
        r_logo = p1.add_run("VietTeach\n")
        r_logo.font.name = "Arial"
        r_logo.font.size = Pt(13)
        r_logo.font.bold = True
        r_logo.font.color.rgb = RGBColor(15, 81, 50)
        r_tag = p1.add_run("CẨM NANG THỰC CHIẾN")
        r_tag.font.name = "Arial"
        r_tag.font.size = Pt(8)
        r_tag.font.bold = True
        r_tag.font.color.rgb = RGBColor(180, 83, 9)

        p_div = self.doc.add_paragraph()
        p_div.paragraph_format.space_before = Pt(2)
        p_div.paragraph_format.space_after = Pt(4)

    def add_section_box(self, num, title, subtitle="", bg_color="FFFFFF", border_color="2D3748"):
        t = self.doc.add_table(rows=1, cols=1)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = t.cell(0, 0)
        cell.width = Inches(7.07)
        set_cell_background(cell, bg_color)
        set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
        set_cell_border(cell,
            left={'sz': 12, 'color': border_color},
            top={'sz': 6, 'color': border_color},
            bottom={'sz': 6, 'color': border_color},
            right={'sz': 6, 'color': border_color}
        )
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2)

        r_num = p.add_run(f"[{num}] ")
        r_num.font.name = "Arial"
        r_num.font.size = Pt(10)
        r_num.font.bold = True
        r_num.font.color.rgb = RGBColor(29, 78, 216)

        r_title = p.add_run(f"{title.upper()} ")
        r_title.font.name = "Arial"
        r_title.font.size = Pt(10)
        r_title.font.bold = True
        r_title.font.color.rgb = RGBColor(15, 23, 42)

        if subtitle:
            r_sub = p.add_run(f" • {subtitle}")
            r_sub.font.name = "Arial"
            r_sub.font.size = Pt(8.5)
            r_sub.font.italic = True
            r_sub.font.color.rgb = RGBColor(100, 116, 139)

        return cell

    def build_docx(self, output_path):
        self.add_header()

        # 1. 3 THẾ HỆ NGÔN NGỮ & CHƯƠNG TRÌNH DỊCH
        c1 = self.add_section_box(1, "3 Thế hệ Ngôn ngữ & Bản chất Thông dịch", "Cốt lõi lý thuyết SGK trang 88-89", bg_color="FAF6EE")
        
        # Bảng đối chiếu
        t1 = c1.add_table(rows=4, cols=4)
        t1.alignment = WD_TABLE_ALIGNMENT.CENTER
        headers = ["Thế hệ ngôn ngữ", "Cú pháp & Bản chất", "Khả năng thực thi", "Đại diện"]
        for i, h in enumerate(headers):
            cell = t1.cell(0, i)
            cell.text = h
            set_cell_background(cell, "E2E8F0")
            set_cell_margins(cell, top=40, bottom=40, left=80, right=80)
            p = cell.paragraphs[0]
            p.runs[0].font.name = "Arial"
            p.runs[0].font.size = Pt(8.5)
            p.runs[0].font.bold = True

        data = [
            ["1. Ngôn ngữ máy", "Toàn số nhị phân 0 và 1", "Máy tính chạy trực tiếp", "Mã máy CPU"],
            ["2. Hợp ngữ (Assembly)", "Từ viết tắt (ADD, SUB, MOV...)", "Cần Assembler dịch", "x86, ARM Assembly"],
            ["3. Ngôn ngữ bậc cao", "Gần tiếng Anh & toán học", "Độc lập phần cứng", "Python, C++, Java"]
        ]
        for r_idx, row in enumerate(data):
            for c_idx, val in enumerate(row):
                cell = t1.cell(r_idx + 1, c_idx)
                cell.text = val
                set_cell_background(cell, "FFFFFF" if r_idx % 2 == 0 else "F1F5F9")
                set_cell_margins(cell, top=40, bottom=40, left=80, right=80)
                p = cell.paragraphs[0]
                p.runs[0].font.name = "Arial"
                p.runs[0].font.size = Pt(8.5)
                if c_idx == 0:
                    p.runs[0].font.bold = True

        # So sánh Compiler vs Interpreter
        p_vs = c1.add_paragraph()
        p_vs.paragraph_format.space_before = Pt(4)
        p_vs.paragraph_format.space_after = Pt(2)
        r_c = p_vs.add_run("⚙️ Trình biên dịch (Compiler): Dịch TOÀN BỘ chương trình sang tệp mã máy (.exe) trước khi chạy. (C/C++, Pascal)\n")
        r_c.font.name = "Arial"
        r_c.font.size = Pt(8.5)
        r_c.font.color.rgb = RGBColor(51, 65, 85)
        
        r_i = p_vs.add_run("🐍 Trình thông dịch (Interpreter): Dịch & thực thi TUẦN TỰ TỪNG DÒNG LỆNH một. Lỗi dòng nào dừng ngay dòng đó ➔ Cực kỳ dễ học, dễ gỡ lỗi! (Python)")
        r_i.font.name = "Arial"
        r_i.font.size = Pt(8.5)
        r_i.font.bold = True
        r_i.font.color.rgb = RGBColor(15, 81, 50)

        p_sp1 = self.doc.add_paragraph()
        p_sp1.paragraph_format.space_after = Pt(3)

        # 2 + 3: GRID 2 CỘT (IDLE & QUY TẮC CÚ PHÁP)
        t_grid = self.doc.add_table(rows=1, cols=2)
        t_grid.alignment = WD_TABLE_ALIGNMENT.CENTER
        
        # CỘT TRÁI: IDLE
        col_left = t_grid.cell(0, 0)
        col_left.width = Inches(3.45)
        set_cell_background(col_left, "FAF6EE")
        set_cell_margins(col_left, top=80, bottom=80, left=100, right=100)
        set_cell_border(col_left,
            left={'sz': 10, 'color': '166534'},
            top={'sz': 6, 'color': '166534'},
            bottom={'sz': 6, 'color': '166534'},
            right={'sz': 6, 'color': '166534'}
        )
        p_idle = col_left.paragraphs[0]
        p_idle.paragraph_format.space_before = Pt(0)
        p_idle.paragraph_format.space_after = Pt(2)
        r_id_t = p_idle.add_run("[2] 2 CHẾ ĐỘ LÀM VIỆC TRONG IDLE\n")
        r_id_t.font.name = "Arial"
        r_id_t.font.size = Pt(9.5)
        r_id_t.font.bold = True
        r_id_t.font.color.rgb = RGBColor(15, 81, 50)

        r_id_1 = p_idle.add_run("1. Chế độ tương tác (Shell >>>):\n")
        r_id_1.font.name = "Arial"
        r_id_1.font.size = Pt(8.5)
        r_id_1.font.bold = True
        
        r_id_1_c = p_idle.add_run("• Gõ lệnh sau dấu >>> và Enter để nhận kết quả ngay.\n• Thích hợp tính nhanh, kiểm tra cú pháp ngắn.\n")
        r_id_1_c.font.name = "Arial"
        r_id_1_c.font.size = Pt(8)

        r_id_2 = p_idle.add_run("2. Chế độ tệp / soạn thảo (Script .py):\n")
        r_id_2.font.name = "Arial"
        r_id_2.font.size = Pt(8.5)
        r_id_2.font.bold = True

        r_id_2_c = p_idle.add_run("• File > New File (Ctrl+N) để mở cửa sổ soạn thảo.\n• Viết nhiều dòng, lưu đuôi .py rồi nhấn F5 để chạy.\n")
        r_id_2_c.font.name = "Arial"
        r_id_2_c.font.size = Pt(8)

        r_id_tip = p_idle.add_run("💡 Mẹo Shell: Nhấn Alt + P để lấy lại lệnh vừa gõ; Alt + N để sang lệnh kế tiếp!")
        r_id_tip.font.name = "Arial"
        r_id_tip.font.size = Pt(8)
        r_id_tip.font.italic = True
        r_id_tip.font.color.rgb = RGBColor(180, 83, 9)

        # CỘT PHẢI: 4 QUY TẮC CÚ PHÁP
        col_right = t_grid.cell(0, 1)
        col_right.width = Inches(3.45)
        set_cell_background(col_right, "FAF6EE")
        set_cell_margins(col_right, top=80, bottom=80, left=100, right=100)
        set_cell_border(col_right,
            left={'sz': 10, 'color': '7C3AED'},
            top={'sz': 6, 'color': '7C3AED'},
            bottom={'sz': 6, 'color': '7C3AED'},
            right={'sz': 6, 'color': '7C3AED'}
        )
        p_syn = col_right.paragraphs[0]
        p_syn.paragraph_format.space_before = Pt(0)
        p_syn.paragraph_format.space_after = Pt(2)
        r_syn_t = p_syn.add_run("[3] 4 QUY TẮC CÚ PHÁP SỐNG CÒN\n")
        r_syn_t.font.name = "Arial"
        r_syn_t.font.size = Pt(9.5)
        r_syn_t.font.bold = True
        r_syn_t.font.color.rgb = RGBColor(109, 40, 217)

        bullets = [
            ("1. Phân biệt hoa - thường: ", "print('OK') đúng, Print('OK') báo lỗi! x và X là 2 biến khác nhau."),
            ("2. Thụt lề (Indentation): ", "4 dấu cách xác định khối lệnh bên trong if, for, def. Không thụt lề tùy tiện!"),
            ("3. Chú thích (Comment): ", "Dùng dấu # cho 1 dòng; dùng ''' hoặc \"\"\" cho nhiều dòng chú thích."),
            ("4. Luôn có ngoặc tròn (): ", "Mọi lời gọi hàm (kể cả print(), input()) bắt buộc phải có cặp ngoặc tròn.")
        ]
        for b_title, b_desc in bullets:
            p_b = col_right.add_paragraph()
            p_b.paragraph_format.space_before = Pt(1)
            p_b.paragraph_format.space_after = Pt(1)
            r_bt = p_b.add_run(b_title)
            r_bt.font.name = "Arial"
            r_bt.font.size = Pt(8.5)
            r_bt.font.bold = True
            r_bd = p_b.add_run(b_desc)
            r_bd.font.name = "Arial"
            r_bd.font.size = Pt(8)

        p_sp2 = self.doc.add_paragraph()
        p_sp2.paragraph_format.space_after = Pt(3)

        # 4. BẢNG LỆNH THỬ NGHIỆM ĐẦU TIÊN
        c4 = self.add_section_box(4, "Bảng Lệnh Thử Nghiệm Nhanh Trên Shell", "Tra cứu cú pháp mẫu & phép toán", bg_color="FAF6EE")
        t4 = c4.add_table(rows=5, cols=3)
        t4.alignment = WD_TABLE_ALIGNMENT.CENTER
        t4_data = [
            ["Cú pháp / Phép toán", "Ví dụ minh họa", "Kết quả xuất ra"],
            ["print(*objects)", "print('Xin chao Python!')", "Xin chao Python!"],
            ["print nhiều mục", "print('Tuoi:', 16, 'Lop:', 10)", "Tuoi: 16 Lop: 10"],
            ["Cộng, trừ, nhân", "15 + 25  |  6 * 7", "40  |  42"],
            ["Chia thực / Chia nguyên / Lũy thừa", "7 / 2  ➔ 3.5 (float)  |  7 // 2 ➔ 3", "7 % 2 ➔ 1 (dư)  |  2 ** 3 ➔ 8"]
        ]
        for r_i, r_data in enumerate(t4_data):
            for c_i, val in enumerate(r_data):
                cell = t4.cell(r_i, c_i)
                cell.text = val
                set_cell_background(cell, "E2E8F0" if r_i == 0 else ("FFFFFF" if r_i % 2 == 1 else "F8FAFC"))
                set_cell_margins(cell, top=40, bottom=40, left=80, right=80)
                p = cell.paragraphs[0]
                run = p.runs[0]
                if r_i == 0:
                    run.font.name = "Arial"
                    run.font.size = Pt(8.5)
                    run.font.bold = True
                else:
                    run.font.name = "Consolas" if c_i == 0 else "Arial"
                    run.font.size = Pt(8)
                    if c_i == 0:
                        run.font.bold = True

        p_sp3 = self.doc.add_paragraph()
        p_sp3.paragraph_format.space_after = Pt(3)

        # 5. ⚠️ 4 BẪY LỖI "VỠ LÒNG"
        c5 = self.add_section_box(5, "⚠️ 4 Cạm Bẫy Lỗi 'Vỡ Lòng' Thường Gặp Khi Thi", "Cách nhận biết & khắc phục", bg_color="FFFDF5", border_color="B45309")
        t5 = c5.add_table(rows=2, cols=4)
        t5.alignment = WD_TABLE_ALIGNMENT.CENTER
        traps = [
            ("✖ NameError", "Print('Hello')", "Gõ hoa chữ P ➔ Sửa: print viết thường toàn bộ!"),
            ("✖ Missing ()", "print 'Chao'", "Quên ngoặc tròn ➔ Sửa: print('Chao')"),
            ("✖ Indentation", "  x = 10", "Thụt lề tùy tiện ở dòng đầu ➔ Sửa: Viết sát lề trái 0 space!"),
            ("✖ String EOL", "print('Hello)", "Quên đóng nháy kép ➔ Sửa: Đóng nháy và ngoặc đầy đủ!")
        ]
        for i, (err_name, err_code, err_fix) in enumerate(traps):
            cell_top = t5.cell(0, i)
            cell_top.text = f"{err_name}\n{err_code}"
            set_cell_background(cell_top, "FEF2F2")
            set_cell_margins(cell_top, top=40, bottom=40, left=60, right=60)
            p_top = cell_top.paragraphs[0]
            p_top.runs[0].font.name = "Arial"
            p_top.runs[0].font.size = Pt(8)
            p_top.runs[0].font.bold = True
            p_top.runs[0].font.color.rgb = RGBColor(190, 18, 60)

            cell_bot = t5.cell(1, i)
            cell_bot.text = err_fix
            set_cell_background(cell_bot, "FFFFFF")
            set_cell_margins(cell_bot, top=40, bottom=40, left=60, right=60)
            p_bot = cell_bot.paragraphs[0]
            p_bot.runs[0].font.name = "Arial"
            p_bot.runs[0].font.size = Pt(7.5)

        self.doc.save(output_path)
        print(f"Successfully generated Bai 16 Cheat Sheet DOCX: {output_path}")

if __name__ == "__main__":
    out = os.path.abspath(r"D:\GitHub\VietTeach\lessons\lop-10\cam-nang-bai-16-so-tay-python.docx")
    builder = Bai16DocxBuilder()
    builder.build_docx(out)
