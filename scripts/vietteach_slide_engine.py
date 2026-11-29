# -*- coding: utf-8 -*-
"""
VietTeach Presentation Engine (python-pptx)
Tạo bài giảng PowerPoint 16:9 chuẩn sư phạm GDPT 2018 và đồng nhất giao diện cho các bài học.
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

class VietTeachSlideEngine:
    # Bảng màu chuẩn VietTeach & Python
    C_PRIMARY = RGBColor(15, 81, 50)       # Deep Emerald #0F5132
    C_SECONDARY = RGBColor(22, 101, 52)     # Emerald Green #166534
    C_TEAL = RGBColor(13, 148, 136)         # Teal #0D9488
    C_PYTHON_BLUE = RGBColor(37, 99, 235)   # Python Blue #2563EB
    C_PYTHON_YELLOW = RGBColor(234, 179, 8) # Python Yellow #EAB308
    C_GOLD = RGBColor(245, 158, 11)         # Gold / Amber #F59E0B
    C_BG_LIGHT = RGBColor(248, 250, 252)    # Slate 50
    C_CARD_BG = RGBColor(255, 255, 255)     # White
    C_CARD_BORDER = RGBColor(226, 232, 240) # Slate 200
    C_TEXT_DARK = RGBColor(15, 23, 42)      # Slate 900
    C_TEXT_MUTED = RGBColor(100, 116, 139)  # Slate 500
    C_CODE_BG = RGBColor(15, 23, 42)        # Dark Slate #0F172A
    C_CODE_TEXT = RGBColor(241, 245, 249)   # Slate 100
    C_CODE_GREEN = RGBColor(74, 222, 128)   # Emerald 400
    C_WHITE = RGBColor(255, 255, 255)
    C_CORRECT = RGBColor(22, 163, 74)       # Green 600

    def __init__(self, lesson_id, lesson_title, topic_title="CHỦ ĐỀ 5: GIẢI QUYẾT VẤN ĐỀ VỚI SỰ TRỢ GIÚP CỦA MÁY TÍNH (PYTHON)", grade_name="TIN HỌC 10 (KNTT)"):
        self.lesson_id = lesson_id
        self.lesson_title = lesson_title
        self.topic_title = topic_title
        self.grade_name = grade_name
        self.prs = Presentation()
        self.prs.slide_width = Inches(13.333)
        self.prs.slide_height = Inches(7.5)
        self.blank_layout = self.prs.slide_layouts[6]

    def _add_top_header(self, slide, section_tag="KHÁM PHÁ KIẾN THỨC"):
        """Tạo thanh Header đồng nhất ở đầu mỗi slide nội dung"""
        # Dải viền trên cùng
        top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.1))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = self.C_GOLD
        top_bar.line.fill.background()

        # Header background banner
        banner = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0.1), Inches(13.333), Inches(0.95))
        banner.fill.solid()
        banner.fill.fore_color.rgb = self.C_PRIMARY
        banner.line.fill.background()

        # Header text (Breadcrumb)
        tx_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.18), Inches(9.5), Inches(0.4))
        tf = tx_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = f"VIETTEACH • {self.grade_name.upper()} • {self.lesson_id.upper()}"
        p.font.name = "Arial"
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = self.C_GOLD

        # Subtitle text
        p2 = tf.add_paragraph()
        p2.text = self.lesson_title
        p2.font.name = "Arial"
        p2.font.size = Pt(15)
        p2.font.bold = True
        p2.font.color.rgb = self.C_WHITE

        # Badge Section bên phải
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(10.2), Inches(0.3), Inches(2.5), Inches(0.45))
        badge.fill.solid()
        badge.fill.fore_color.rgb = self.C_SECONDARY
        badge.line.color.rgb = self.C_GOLD
        badge.line.width = Pt(1)
        btf = badge.text_frame
        bp = btf.paragraphs[0]
        bp.alignment = PP_ALIGN.CENTER
        bp.text = section_tag
        bp.font.name = "Arial"
        bp.font.size = Pt(11)
        bp.font.bold = True
        bp.font.color.rgb = self.C_WHITE

    def _add_footer(self, slide, page_num):
        """Tạo chân trang đồng nhất ở cuối slide"""
        footer_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(7.0), Inches(12.133), Inches(0.02))
        footer_line.fill.solid()
        footer_line.fill.fore_color.rgb = self.C_CARD_BORDER
        footer_line.line.fill.background()

        # Left footer
        f_box = slide.shapes.add_textbox(Inches(0.6), Inches(7.05), Inches(9.0), Inches(0.35))
        fp = f_box.text_frame.paragraphs[0]
        fp.text = "VietTeach - Hệ sinh thái Học liệu & Bài giảng số GDPT 2018"
        fp.font.name = "Arial"
        fp.font.size = Pt(9.5)
        fp.font.color.rgb = self.C_TEXT_MUTED

        # Right footer (Page number)
        p_box = slide.shapes.add_textbox(Inches(11.0), Inches(7.05), Inches(1.7), Inches(0.35))
        pp = p_box.text_frame.paragraphs[0]
        pp.alignment = PP_ALIGN.RIGHT
        pp.text = f"Trang {page_num}"
        pp.font.name = "Arial"
        pp.font.size = Pt(10)
        pp.font.bold = True
        pp.font.color.rgb = self.C_PRIMARY

    def add_title_slide(self, duration="Thời lượng: 2 tiết (90 phút)"):
        """Slide Bìa (Trang 1)"""
        slide = self.prs.slides.add_slide(self.blank_layout)

        # Background gradient giả lập bằng khối lớn
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = self.C_PRIMARY
        bg.line.fill.background()

        # Thẻ trang trí bên dưới
        accent_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(7.35), Inches(13.333), Inches(0.15))
        accent_bar.fill.solid()
        accent_bar.fill.fore_color.rgb = self.C_GOLD
        accent_bar.line.fill.background()

        # Top tag
        tag = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(1.1), Inches(6.2), Inches(0.45))
        tag.fill.solid()
        tag.fill.fore_color.rgb = self.C_SECONDARY
        tag.line.color.rgb = self.C_GOLD
        tag.line.width = Pt(1.5)
        tp = tag.text_frame.paragraphs[0]
        tp.alignment = PP_ALIGN.CENTER
        tp.text = "CHƯƠNG TRÌNH GDPT 2018 • BỘ SÁCH KẾT NỐI TRI THỨC"
        tp.font.name = "Arial"
        tp.font.size = Pt(11)
        tp.font.bold = True
        tp.font.color.rgb = self.C_GOLD

        # Topic Title
        tx_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.7), Inches(11.333), Inches(0.8))
        tf = tx_box.text_frame
        tf.word_wrap = True
        p_topic = tf.paragraphs[0]
        p_topic.text = self.topic_title
        p_topic.font.name = "Arial"
        p_topic.font.size = Pt(16)
        p_topic.font.bold = True
        p_topic.font.color.rgb = RGBColor(167, 243, 208)

        # Lesson Title
        p_title = tf.add_paragraph()
        p_title.text = f"{self.lesson_id.upper()}: {self.lesson_title.upper()}"
        p_title.font.name = "Arial"
        p_title.font.size = Pt(32)
        p_title.font.bold = True
        p_title.font.color.rgb = self.C_WHITE

        # Subtitle card
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(3.8), Inches(11.333), Inches(1.8))
        card.fill.solid()
        card.fill.fore_color.rgb = RGBColor(22, 101, 52)
        card.line.color.rgb = RGBColor(74, 222, 128)
        card.line.width = Pt(1)
        ctf = card.text_frame
        ctf.word_wrap = True
        
        cp1 = ctf.paragraphs[0]
        cp1.text = "🎯 TRỌNG TÂM BÀI HỌC"
        cp1.font.name = "Arial"
        cp1.font.size = Pt(14)
        cp1.font.bold = True
        cp1.font.color.rgb = self.C_GOLD

        cp2 = ctf.add_paragraph()
        cp2.text = "• Phân biệt các thế hệ ngôn ngữ lập trình: Ngôn ngữ máy, Hợp ngữ và Ngôn ngữ bậc cao.\n• Hiểu cơ chế hoạt động của Chương trình dịch (Biên dịch và Thông dịch).\n• Làm quen với Python: Cú pháp hiện đại, chế độ tương tác (Shell >>>) và chế độ soạn thảo (.py)."
        cp2.font.name = "Arial"
        cp2.font.size = Pt(13)
        cp2.font.color.rgb = self.C_WHITE

        # Metadata Footer
        meta_box = slide.shapes.add_textbox(Inches(1.0), Inches(6.3), Inches(11.333), Inches(0.5))
        mp = meta_box.text_frame.paragraphs[0]
        mp.text = f"👨‍🏫 Nền tảng dạy học VietTeach   |   ⏱️ {duration}   |   💻 Ngôn ngữ: Python 3.10+"
        mp.font.name = "Arial"
        mp.font.size = Pt(12)
        mp.font.color.rgb = RGBColor(209, 250, 229)

        return slide

    def add_objectives_slide(self, knowledge_list, skills_list, qualities_list, page_num=2):
        """Slide Mục tiêu bài học (3 thẻ cột)"""
        slide = self.prs.slides.add_slide(self.blank_layout)
        self._add_top_header(slide, "1. YÊU CẦU CẦN ĐẠT")
        self._add_footer(slide, page_num)

        # Title
        t_box = slide.shapes.add_textbox(Inches(0.6), Inches(1.15), Inches(12.133), Inches(0.45))
        tp = t_box.text_frame.paragraphs[0]
        tp.text = "🎯 MỤC TIÊU BÀI HỌC (CHUẨN CHƯƠNG TRÌNH GDPT 2018)"
        tp.font.name = "Arial"
        tp.font.size = Pt(18)
        tp.font.bold = True
        tp.font.color.rgb = self.C_PRIMARY

        # 3 Cột: Kiến thức, Kĩ năng, Phẩm chất
        cols_data = [
            ("📖 VỀ KIẾN THỨC", self.C_PRIMARY, RGBColor(240, 253, 244), knowledge_list),
            ("⚙️ VỀ KĨ NĂNG", self.C_PYTHON_BLUE, RGBColor(239, 246, 255), skills_list),
            ("🌟 NĂNG LỰC & PHẨM CHẤT", self.C_GOLD, RGBColor(254, 243, 199), qualities_list)
        ]

        col_w = Inches(3.8)
        spacing = Inches(0.35)
        start_x = Inches(0.6)

        for i, (col_title, header_col, bg_col, items) in enumerate(cols_data):
            x = start_x + i * (col_w + spacing)
            card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.8), col_w, Inches(5.0))
            card.fill.solid()
            card.fill.fore_color.rgb = bg_col
            card.line.color.rgb = header_col
            card.line.width = Pt(1.5)

            ctf = card.text_frame
            ctf.word_wrap = True
            
            # Header card
            hp = ctf.paragraphs[0]
            hp.text = col_title
            hp.font.name = "Arial"
            hp.font.size = Pt(13)
            hp.font.bold = True
            hp.font.color.rgb = header_col

            for item in items:
                ip = ctf.add_paragraph()
                ip.text = f"• {item}"
                ip.font.name = "Arial"
                ip.font.size = Pt(12)
                ip.font.color.rgb = self.C_TEXT_DARK
                ip.space_before = Pt(8)

        return slide

    def add_warmup_slide(self, situation_text, question_text, options_list, page_num=3):
        """Slide Khởi động tương tác (Linh hoạt câu hỏi)"""
        slide = self.prs.slides.add_slide(self.blank_layout)
        self._add_top_header(slide, "2. HOẠT ĐỘNG KHỞI ĐỘNG")
        self._add_footer(slide, page_num)

        # Situation Box (Trái)
        box_left = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.3), Inches(5.8), Inches(5.5))
        box_left.fill.solid()
        box_left.fill.fore_color.rgb = RGBColor(254, 243, 199)
        box_left.line.color.rgb = self.C_GOLD
        box_left.line.width = Pt(1.5)

        ltf = box_left.text_frame
        ltf.word_wrap = True
        lp = ltf.paragraphs[0]
        lp.text = "💡 TÌNH HUỐNG KHỞI ĐỘNG"
        lp.font.name = "Arial"
        lp.font.size = Pt(14)
        lp.font.bold = True
        lp.font.color.rgb = RGBColor(180, 83, 9)

        lp2 = ltf.add_paragraph()
        lp2.text = situation_text
        lp2.font.name = "Arial"
        lp2.font.size = Pt(13)
        lp2.font.color.rgb = self.C_TEXT_DARK
        lp2.space_before = Pt(12)

        # Question & Options Box (Phải - Linh hoạt câu hỏi tương tác)
        box_right = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.3), Inches(5.9), Inches(5.5))
        box_right.fill.solid()
        box_right.fill.fore_color.rgb = self.C_CARD_BG
        box_right.line.color.rgb = self.C_PRIMARY
        box_right.line.width = Pt(1.5)

        rtf = box_right.text_frame
        rtf.word_wrap = True
        rp = rtf.paragraphs[0]
        rp.text = "❓ CÂU HỎI SUY NGẪM NHANH"
        rp.font.name = "Arial"
        rp.font.size = Pt(14)
        rp.font.bold = True
        rp.font.color.rgb = self.C_PRIMARY

        rp2 = rtf.add_paragraph()
        rp2.text = question_text
        rp2.font.name = "Arial"
        rp2.font.size = Pt(13)
        rp2.font.bold = True
        rp2.font.color.rgb = self.C_TEXT_DARK
        rp2.space_before = Pt(8)

        for opt in options_list:
            op = rtf.add_paragraph()
            op.text = opt
            op.font.name = "Arial"
            op.font.size = Pt(12)
            op.font.color.rgb = self.C_TEXT_DARK
            op.space_before = Pt(8)

        return slide

    def add_content_comparison_slide(self, title, left_title, left_points, right_title, right_points, page_num=4):
        """Slide So sánh / Đối chiếu 2 cột"""
        slide = self.prs.slides.add_slide(self.blank_layout)
        self._add_top_header(slide, "3. HÌNH THÀNH KIẾN THỨC")
        self._add_footer(slide, page_num)

        t_box = slide.shapes.add_textbox(Inches(0.6), Inches(1.15), Inches(12.133), Inches(0.45))
        tp = t_box.text_frame.paragraphs[0]
        tp.text = title
        tp.font.name = "Arial"
        tp.font.size = Pt(17)
        tp.font.bold = True
        tp.font.color.rgb = self.C_PRIMARY

        col_w = Inches(5.9)
        # Left card
        card_l = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.7), col_w, Inches(5.1))
        card_l.fill.solid()
        card_l.fill.fore_color.rgb = RGBColor(240, 253, 244)
        card_l.line.color.rgb = self.C_PRIMARY
        card_l.line.width = Pt(1.5)
        ltf = card_l.text_frame
        ltf.word_wrap = True
        lp = ltf.paragraphs[0]
        lp.text = left_title
        lp.font.name = "Arial"
        lp.font.size = Pt(14)
        lp.font.bold = True
        lp.font.color.rgb = self.C_PRIMARY

        for pt in left_points:
            p = ltf.add_paragraph()
            p.text = f"• {pt}"
            p.font.name = "Arial"
            p.font.size = Pt(12)
            p.font.color.rgb = self.C_TEXT_DARK
            p.space_before = Pt(6)

        # Right card
        card_r = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.7), col_w, Inches(5.1))
        card_r.fill.solid()
        card_r.fill.fore_color.rgb = RGBColor(239, 246, 255)
        card_r.line.color.rgb = self.C_PYTHON_BLUE
        card_r.line.width = Pt(1.5)
        rtf = card_r.text_frame
        rtf.word_wrap = True
        rp = rtf.paragraphs[0]
        rp.text = right_title
        rp.font.name = "Arial"
        rp.font.size = Pt(14)
        rp.font.bold = True
        rp.font.color.rgb = self.C_PYTHON_BLUE

        for pt in right_points:
            p = rtf.add_paragraph()
            p.text = f"• {pt}"
            p.font.name = "Arial"
            p.font.size = Pt(12)
            p.font.color.rgb = self.C_TEXT_DARK
            p.space_before = Pt(6)

        return slide

    def add_code_terminal_slide(self, title, code_snippet, explanation_list, output_text="", page_num=5):
        """Slide Demo Lập trình Python (Dark Terminal phong cách chuẩn IDE)"""
        slide = self.prs.slides.add_slide(self.blank_layout)
        self._add_top_header(slide, "💻 THỰC HÀNH LẬP TRÌNH PYTHON")
        self._add_footer(slide, page_num)

        t_box = slide.shapes.add_textbox(Inches(0.6), Inches(1.15), Inches(12.133), Inches(0.45))
        tp = t_box.text_frame.paragraphs[0]
        tp.text = title
        tp.font.name = "Arial"
        tp.font.size = Pt(17)
        tp.font.bold = True
        tp.font.color.rgb = self.C_PRIMARY

        # Cột trái: Hộp Code Dark Terminal
        term_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.7), Inches(6.6), Inches(5.1))
        term_box.fill.solid()
        term_box.fill.fore_color.rgb = self.C_CODE_BG
        term_box.line.color.rgb = RGBColor(51, 65, 85)
        term_box.line.width = Pt(1.5)

        ttf = term_box.text_frame
        ttf.word_wrap = True
        # Terminal Header Bar
        tp0 = ttf.paragraphs[0]
        tp0.text = "🔴 🟡 🟢  Python 3.10 Interactive Shell (IDLE)"
        tp0.font.name = "Consolas"
        tp0.font.size = Pt(10)
        tp0.font.color.rgb = RGBColor(148, 163, 184)

        # Code Body
        tp1 = ttf.add_paragraph()
        tp1.text = code_snippet
        tp1.font.name = "Consolas"
        tp1.font.size = Pt(12)
        tp1.font.color.rgb = self.C_CODE_GREEN
        tp1.space_before = Pt(10)

        if output_text:
            tp_out_lbl = ttf.add_paragraph()
            tp_out_lbl.text = "--- KẾT QUẢ OUTPUT HIỂN THỊ ---"
            tp_out_lbl.font.name = "Consolas"
            tp_out_lbl.font.size = Pt(10)
            tp_out_lbl.font.color.rgb = RGBColor(234, 179, 8)
            tp_out_lbl.space_before = Pt(12)

            tp_out = ttf.add_paragraph()
            tp_out.text = output_text
            tp_out.font.name = "Consolas"
            tp_out.font.size = Pt(11)
            tp_out.font.color.rgb = RGBColor(241, 245, 249)

        # Cột phải: Phân tích & Hướng dẫn
        exp_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.5), Inches(1.7), Inches(5.2), Inches(5.1))
        exp_box.fill.solid()
        exp_box.fill.fore_color.rgb = self.C_CARD_BG
        exp_box.line.color.rgb = self.C_PRIMARY
        exp_box.line.width = Pt(1.5)

        etf = exp_box.text_frame
        etf.word_wrap = True
        ep0 = etf.paragraphs[0]
        ep0.text = "🔍 PHÂN TÍCH CHI TIẾT DÒNG LỆNH"
        ep0.font.name = "Arial"
        ep0.font.size = Pt(13)
        ep0.font.bold = True
        ep0.font.color.rgb = self.C_PRIMARY

        for pt in explanation_list:
            p = etf.add_paragraph()
            p.text = f"• {pt}"
            p.font.name = "Arial"
            p.font.size = Pt(12)
            p.font.color.rgb = self.C_TEXT_DARK
            p.space_before = Pt(8)

        return slide

    def add_quiz_slide(self, quiz_type, question_text, options_dict, correct_key, explanation, page_num=6):
        """Slide Câu hỏi tương tác đa dạng (Trắc nghiệm / Dự đoán output / Đúng-Sai)"""
        slide = self.prs.slides.add_slide(self.blank_layout)
        self._add_top_header(slide, f"🎯 {quiz_type.upper()}")
        self._add_footer(slide, page_num)

        # Card câu hỏi
        q_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.25), Inches(12.133), Inches(1.6))
        q_box.fill.solid()
        q_box.fill.fore_color.rgb = RGBColor(240, 253, 244)
        q_box.line.color.rgb = self.C_PRIMARY
        q_box.line.width = Pt(1.5)

        qtf = q_box.text_frame
        qtf.word_wrap = True
        qp = qtf.paragraphs[0]
        qp.text = f"CÂU HỎI: {question_text}"
        qp.font.name = "Arial"
        qp.font.size = Pt(14)
        qp.font.bold = True
        qp.font.color.rgb = self.C_TEXT_DARK

        # 4 Options Layout (2x2 Grid)
        opt_w = Inches(5.9)
        opt_h = Inches(1.4)
        coords = [
            (Inches(0.6), Inches(3.05)),
            (Inches(6.8), Inches(3.05)),
            (Inches(0.6), Inches(4.65)),
            (Inches(6.8), Inches(4.65))
        ]

        for (opt_key, opt_text), (x, y) in zip(options_dict.items(), coords):
            is_correct = (opt_key == correct_key)
            card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, opt_w, opt_h)
            card.fill.solid()
            # Highlight đáp án đúng với viền xanh lục đậm
            card.fill.fore_color.rgb = RGBColor(240, 253, 244) if is_correct else self.C_CARD_BG
            card.line.color.rgb = self.C_CORRECT if is_correct else self.C_CARD_BORDER
            card.line.width = Pt(2.0 if is_correct else 1.0)

            ctf = card.text_frame
            ctf.word_wrap = True
            p = ctf.paragraphs[0]
            prefix = "✅ " if is_correct else "🔘 "
            p.text = f"{prefix}[{opt_key}]  {opt_text}"
            p.font.name = "Arial"
            p.font.size = Pt(12)
            p.font.bold = is_correct
            p.font.color.rgb = self.C_CORRECT if is_correct else self.C_TEXT_DARK

        # Explanation box bottom
        exp_box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(6.25), Inches(12.133), Inches(0.65))
        exp_box.fill.solid()
        exp_box.fill.fore_color.rgb = RGBColor(254, 243, 199)
        exp_box.line.color.rgb = self.C_GOLD
        exp_box.line.width = Pt(1)

        etf = exp_box.text_frame
        etf.word_wrap = True
        ep = etf.paragraphs[0]
        ep.text = f"💡 GIẢI THÍCH: {explanation}"
        ep.font.name = "Arial"
        ep.font.size = Pt(11)
        ep.font.bold = True
        ep.font.color.rgb = RGBColor(146, 64, 14)

        return slide

    def add_summary_slide(self, key_points, self_study_tasks, page_num=7):
        """Slide Tóm tắt & Hướng dẫn tự học"""
        slide = self.prs.slides.add_slide(self.blank_layout)
        self._add_top_header(slide, "5. TỔNG KẾT & DẶN DÒ")
        self._add_footer(slide, page_num)

        # Trái: Cốt lõi ghi nhớ
        card_l = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.3), Inches(6.5), Inches(5.5))
        card_l.fill.solid()
        card_l.fill.fore_color.rgb = RGBColor(240, 253, 244)
        card_l.line.color.rgb = self.C_PRIMARY
        card_l.line.width = Pt(1.5)

        ltf = card_l.text_frame
        ltf.word_wrap = True
        lp = ltf.paragraphs[0]
        lp.text = "📌 KIẾN THỨC CỐT LÕI CẦN GHI NHỚ"
        lp.font.name = "Arial"
        lp.font.size = Pt(14)
        lp.font.bold = True
        lp.font.color.rgb = self.C_PRIMARY

        for pt in key_points:
            p = ltf.add_paragraph()
            p.text = f"✔ {pt}"
            p.font.name = "Arial"
            p.font.size = Pt(12)
            p.font.color.rgb = self.C_TEXT_DARK
            p.space_before = Pt(8)

        # Phải: Nhiệm vụ tự học
        card_r = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.5), Inches(1.3), Inches(5.2), Inches(5.5))
        card_r.fill.solid()
        card_r.fill.fore_color.rgb = RGBColor(254, 243, 199)
        card_r.line.color.rgb = self.C_GOLD
        card_r.line.width = Pt(1.5)

        rtf = card_r.text_frame
        rtf.word_wrap = True
        rp = rtf.paragraphs[0]
        rp.text = "📝 NHIỆM VỤ TỰ HỌC & CHUẨN BỊ"
        rp.font.name = "Arial"
        rp.font.size = Pt(14)
        rp.font.bold = True
        rp.font.color.rgb = RGBColor(180, 83, 9)

        for task in self_study_tasks:
            p = rtf.add_paragraph()
            p.text = f"👉 {task}"
            p.font.name = "Arial"
            p.font.size = Pt(12)
            p.font.color.rgb = self.C_TEXT_DARK
            p.space_before = Pt(8)

        return slide

    def add_sbt_homework_slide(self, sbt_page_info, exercise_items, answer_hint_info, page_num=8):
        """Slide Bài tập về nhà theo Sách bài tập (SBT) có tra cứu đáp án"""
        slide = self.prs.slides.add_slide(self.blank_layout)
        self._add_top_header(slide, "📖 BÀI TẬP VỀ NHÀ (SBT)")
        self._add_footer(slide, page_num)

        # Cột Trái: Danh sách bài tập SBT
        card_l = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.3), Inches(6.8), Inches(5.5))
        card_l.fill.solid()
        card_l.fill.fore_color.rgb = RGBColor(255, 247, 237) # Orange 50
        card_l.line.color.rgb = RGBColor(234, 88, 12)       # Orange 600
        card_l.line.width = Pt(1.5)

        ltf = card_l.text_frame
        ltf.word_wrap = True
        lp = ltf.paragraphs[0]
        lp.text = f"📚 HỆ THỐNG BÀI TẬP SBT ({sbt_page_info})"
        lp.font.name = "Arial"
        lp.font.size = Pt(13)
        lp.font.bold = True
        lp.font.color.rgb = RGBColor(194, 65, 12)

        for ex in exercise_items:
            p = ltf.add_paragraph()
            p.text = f"• {ex}"
            p.font.name = "Arial"
            p.font.size = Pt(11)
            p.font.color.rgb = self.C_TEXT_DARK
            p.space_before = Pt(5)

        # Cột Phải: Tra cứu đáp án tác giả & VietTeach Web
        card_r = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.8), Inches(1.3), Inches(4.9), Inches(5.5))
        card_r.fill.solid()
        card_r.fill.fore_color.rgb = RGBColor(240, 253, 244)
        card_r.line.color.rgb = self.C_PRIMARY
        card_r.line.width = Pt(1.5)

        rtf = card_r.text_frame
        rtf.word_wrap = True
        rp = rtf.paragraphs[0]
        rp.text = "🔑 ĐÁP ÁN & HƯỚNG DẪN GIẢI"
        rp.font.name = "Arial"
        rp.font.size = Pt(13)
        rp.font.bold = True
        rp.font.color.rgb = self.C_PRIMARY

        for info in answer_hint_info:
            p = rtf.add_paragraph()
            p.text = f"✔ {info}"
            p.font.name = "Arial"
            p.font.size = Pt(11.5)
            p.font.color.rgb = self.C_TEXT_DARK
            p.space_before = Pt(8)

        return slide

    def save(self, filepath):
        """Lưu bài giảng PowerPoint"""
        self.prs.save(filepath)
        try:
            print(f"[OK] Da tao thanh cong bai giang PowerPoint tai: {filepath}")
        except Exception:
            pass
