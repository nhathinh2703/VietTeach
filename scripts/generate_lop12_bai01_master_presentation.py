import os
import sys
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml import parse_xml

sys.stdout.reconfigure(encoding='utf-8')

# ==============================================================================
# VIETTEACH SIGNATURE DESIGN SYSTEM (DARK KEYNOTE / TECH ECOSYSTEM)
# ==============================================================================
COLOR_BG_DARK       = RGBColor(11, 19, 43)    # Deep Midnight Navy (#0B132B)
COLOR_BG_MODAL_DIM  = RGBColor(6, 11, 25)     # Dimmed Backdrop (#060B19)
COLOR_BG_CARD       = RGBColor(22, 33, 62)    # Slate Card (#16213E)
COLOR_BG_CARD_LIGHT = RGBColor(30, 41, 59)    # Elevated Card (#1E293B)
COLOR_BORDER_MUTED  = RGBColor(51, 65, 85)    # Slate Border (#334155)
COLOR_EMERALD       = RGBColor(16, 185, 129)  # Bright Emerald Mint (#10B981)
COLOR_EMERALD_DARK  = RGBColor(6, 78, 59)     # Deep Emerald Card (#064E3B)
COLOR_CYAN          = RGBColor(56, 189, 248)  # Cyan 400 (#38BDF8)
COLOR_CYAN_DARK     = RGBColor(12, 74, 110)   # Cyan Dark Card
COLOR_AMBER         = RGBColor(245, 158, 11)  # Amber Gold (#F59E0B)
COLOR_AMBER_DARK    = RGBColor(120, 53, 15)   # Amber Dark Card
COLOR_ROSE          = RGBColor(244, 63, 94)   # Rose Red (#F43F5E)
COLOR_TEXT_WHITE    = RGBColor(255, 255, 255)
COLOR_TEXT_MUTED    = RGBColor(148, 163, 184) # Slate 400
COLOR_TEXT_DIM      = RGBColor(100, 116, 139) # Slate 500

FONT_HEADING = "Segoe UI"
FONT_BODY    = "Segoe UI"

ASSETS_DIR = os.path.abspath(r"D:\GitHub\VietTeach\assets\ai_lesson_images")
IMG_HERO_AI = os.path.join(ASSETS_DIR, "ai_hero_core.jpg")
IMG_FACE_ID = os.path.join(ASSETS_DIR, "face_id_scan.jpg")

def apply_transition(slide, trans_type="morph", duration_ms=1000):
    """Applies either Morph or Fade transition cleanly."""
    if trans_type == "morph":
        xml = f"""<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006">
  <mc:Choice xmlns:p16="http://schemas.microsoft.com/office/powerpoint/2015/09/main" Requires="p16">
    <p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" 
                  xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" 
                  spd="med" p14:dur="{duration_ms}">
      <p16:morph option="byObject"/>
    </p:transition>
  </mc:Choice>
  <mc:Fallback xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
    <p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" spd="med">
      <p:fade/>
    </p:transition>
  </mc:Fallback>
</mc:AlternateContent>"""
    else:
        xml = f"""<p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" spd="fast"><p:fade/></p:transition>"""
    elem = parse_xml(xml)
    slide._element.append(elem)

def set_slide_background(slide, color=COLOR_BG_DARK):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_smart_header_footer(slide, title_text, category_text, active_step_index=1, current_slide=1, total_slides=14):
    """
    Standard top header with dynamic gliding stepper & bottom minimalist progress.
    """
    # Top accent highlight line
    top_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.06))
    top_line.fill.solid()
    top_line.fill.fore_color.rgb = COLOR_EMERALD
    top_line.line.fill.background()

    # Category breadcrumb & Title (Left)
    tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.22), Inches(6.0), Inches(0.8))
    tf = tx_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"VIETTEACH • {category_text.upper()}"
    p.font.name = FONT_BODY
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_TEXT_MUTED

    p2 = tf.add_paragraph()
    p2.text = title_text
    p2.font.name = FONT_HEADING
    p2.font.size = Pt(15.5)
    p2.font.bold = True
    p2.font.color.rgb = COLOR_TEXT_WHITE
    p2.space_before = Pt(2)

    # Stepper container (Right)
    steps = ["1. Khởi động", "2. Khám phá", "3. Luyện tập", "4. Vận dụng"]
    step_w = 1.35
    step_gap = 0.12
    start_x = 7.1

    # Stepper background track
    track = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(start_x - 0.08), Inches(0.32), Inches(5.9), Inches(0.45))
    track.fill.solid()
    track.fill.fore_color.rgb = RGBColor(18, 28, 52)
    track.line.color.rgb = COLOR_BORDER_MUTED
    track.line.width = Pt(0.75)

    # Gliding Pill shape (Morph animates this across steps!)
    active_x = start_x + (active_step_index - 1) * (step_w + step_gap)
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(active_x), Inches(0.36), Inches(step_w), Inches(0.37))
    pill.name = "!!active_stepper_pill"
    pill.fill.solid()
    pill.fill.fore_color.rgb = COLOR_EMERALD
    pill.line.fill.background()

    # Labels for all 4 steps
    for i, step_name in enumerate(steps):
        sx = start_x + i * (step_w + step_gap)
        stb = slide.shapes.add_textbox(Inches(sx), Inches(0.36), Inches(step_w), Inches(0.37))
        stf = stb.text_frame
        stf.vertical_anchor = MSO_ANCHOR.MIDDLE
        sp = stf.paragraphs[0]
        sp.alignment = PP_ALIGN.CENTER
        sp.text = step_name
        sp.font.name = FONT_BODY
        sp.font.size = Pt(9.5)
        sp.font.bold = (i + 1 == active_step_index)
        sp.font.color.rgb = COLOR_BG_DARK if (i + 1 == active_step_index) else COLOR_TEXT_MUTED

    # MODERN FOOTER: Bottom Progress Line
    prog_pct = current_slide / total_slides
    prog_w = 13.333 * prog_pct
    prog_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(7.44), Inches(prog_w), Inches(0.06))
    prog_bar.fill.solid()
    prog_bar.fill.fore_color.rgb = COLOR_EMERALD
    prog_bar.line.fill.background()

    # Minimal page indicator pill (Bottom-right)
    page_pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(12.0), Inches(6.98), Inches(0.9), Inches(0.32))
    page_pill.fill.solid()
    page_pill.fill.fore_color.rgb = RGBColor(18, 28, 52)
    page_pill.line.color.rgb = COLOR_BORDER_MUTED
    page_pill.line.width = Pt(0.5)
    ptf = page_pill.text_frame
    ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
    pp = ptf.paragraphs[0]
    pp.alignment = PP_ALIGN.CENTER
    pp.text = f"{current_slide:02d} / {total_slides:02d}"
    pp.font.name = FONT_BODY
    pp.font.size = Pt(9)
    pp.font.bold = True
    pp.font.color.rgb = COLOR_TEXT_MUTED

def add_modal_overlay(slide, modal_title, modal_tag="MODAL POPUP"):
    """
    Renders an elevated, modern web-app style modal dialog box with a darkened backdrop.
    """
    # 1. Dark Backdrop Dimmer (Cover whole slide)
    dimmer = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    dimmer.fill.solid()
    dimmer.fill.fore_color.rgb = COLOR_BG_MODAL_DIM
    dimmer.line.fill.background()

    # 2. Main Elevated Modal Dialog Box
    modal_card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.3), Inches(0.85), Inches(10.7), Inches(5.8))
    modal_card.fill.solid()
    modal_card.fill.fore_color.rgb = RGBColor(15, 23, 42) # Slate 900
    modal_card.line.color.rgb = COLOR_EMERALD
    modal_card.line.width = Pt(2.0)

    # 3. Modal Header Bar
    hdr_bar = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.3), Inches(0.85), Inches(10.7), Inches(0.7))
    hdr_bar.fill.solid()
    hdr_bar.fill.fore_color.rgb = RGBColor(22, 33, 62)
    hdr_bar.line.color.rgb = COLOR_BORDER_MUTED
    hdr_bar.line.width = Pt(1.0)
    htf = hdr_bar.text_frame
    htf.word_wrap = True
    htf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = htf.paragraphs[0]
    p.text = f"  💡 {modal_tag.upper()} • {modal_title.upper()}"
    p.font.name = FONT_HEADING
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD

    # Close button [ ✕ ĐÓNG ] on right of modal header
    btn_close = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(10.6), Inches(0.97), Inches(1.2), Inches(0.42))
    btn_close.fill.solid()
    btn_close.fill.fore_color.rgb = RGBColor(239, 68, 68) # Red close button
    btn_close.line.fill.background()
    ctf = btn_close.text_frame
    ctf.vertical_anchor = MSO_ANCHOR.MIDDLE
    cp = ctf.paragraphs[0]
    cp.alignment = PP_ALIGN.CENTER
    cp.text = "✕ ĐÓNG"
    cp.font.name = FONT_BODY
    cp.font.size = Pt(10)
    cp.font.bold = True
    cp.font.color.rgb = COLOR_TEXT_WHITE

    return modal_card

def build_lop12_bai01_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # ==========================================================================
    # SLIDE 1: HERO TITLE COVER (KEYNOTE CINEMATIC STYLE)
    # ==========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1)

    # Badge Pill
    badge = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.9), Inches(4.7), Inches(0.42))
    badge.fill.solid()
    badge.fill.fore_color.rgb = COLOR_EMERALD_DARK
    badge.line.color.rgb = COLOR_EMERALD
    badge.line.width = Pt(1.0)
    tf = badge.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.text = "⚡ TIN HỌC 12 • CHỦ ĐỀ 1: MÁY TÍNH VÀ XÃ HỘI TRI THỨC"
    p.font.name = FONT_BODY
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p.alignment = PP_ALIGN.CENTER

    # Main Headline
    tb_title = s1.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(7.6), Inches(2.3))
    tf = tb_title.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "BÀI 1: LÀM QUEN VỚI TRÍ TUỆ NHÂN TẠO"
    p.font.name = FONT_HEADING
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = COLOR_TEXT_WHITE

    p2 = tf.add_paragraph()
    p2.text = "Khám Phá Bản Chất, 5 Năng Lực Trí Tuệ & Phép Thử Turing"
    p2.font.name = FONT_HEADING
    p2.font.size = Pt(18)
    p2.font.color.rgb = COLOR_CYAN
    p2.space_before = Pt(6)

    p3 = tf.add_paragraph()
    p3.text = "Chương trình GDPT 2018 (SGK Kết nối tri thức với cuộc sống - Trang 5 đến 8)"
    p3.font.name = FONT_BODY
    p3.font.size = Pt(11.5)
    p3.font.color.rgb = COLOR_TEXT_MUTED
    p3.space_before = Pt(6)

    # 3D AI Brain Hologram Image on the right!
    if os.path.exists(IMG_HERO_AI):
        pic_hero = s1.shapes.add_picture(IMG_HERO_AI, Inches(8.5), Inches(0.9), Inches(4.2), Inches(2.6))
        pic_hero.name = "!!hero_ai_pic"

    # 3 Overview Teaser Cards at the bottom
    c1 = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.7), Inches(3.6), Inches(2.2))
    c1.fill.solid()
    c1.fill.fore_color.rgb = COLOR_BG_CARD
    c1.line.color.rgb = COLOR_BORDER_MUTED
    tf1 = c1.text_frame
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    p.text = "01 • KHÁI NIỆM & LỊCH SỬ"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p2 = tf1.add_paragraph()
    p2.text = "Phép thử Turing (1950) • Hội thảo Dartmouth (1956) • John McCarthy khai sinh thuật ngữ AI."
    p2.font.name = FONT_BODY
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = COLOR_TEXT_MUTED
    p2.space_before = Pt(6)

    c2 = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.8), Inches(4.7), Inches(3.6), Inches(2.2))
    c2.fill.solid()
    c2.fill.fore_color.rgb = COLOR_BG_CARD
    c2.line.color.rgb = COLOR_BORDER_MUTED
    tf2 = c2.text_frame
    tf2.word_wrap = True
    p = tf2.paragraphs[0]
    p.text = "02 • 5 ĐẶC TRƯNG CỐT LÕI"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN
    p2 = tf2.add_paragraph()
    p2.text = "Khả năng học • Suy luận logic • Nhận thức giác quan • Hiểu ngôn ngữ tự nhiên • Giải quyết vấn đề."
    p2.font.name = FONT_BODY
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = COLOR_TEXT_MUTED
    p2.space_before = Pt(6)

    c3 = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.8), Inches(4.7), Inches(3.6), Inches(2.2))
    c3.fill.solid()
    c3.fill.fore_color.rgb = COLOR_BG_CARD
    c3.line.color.rgb = COLOR_BORDER_MUTED
    tf3 = c3.text_frame
    tf3.word_wrap = True
    p = tf3.paragraphs[0]
    p.text = "03 • AI vs TỰ ĐỘNG HÓA"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER
    p2 = tf3.add_paragraph()
    p2.text = "Phân biệt cỗ máy cơ học lặp đi lặp lại với hệ thống có trí tuệ biết tự thích nghi ngữ cảnh."
    p2.font.name = FONT_BODY
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = COLOR_TEXT_MUTED
    p2.space_before = Pt(6)

    # ==========================================================================
    # SLIDE 2: HOẠT ĐỘNG 1 - KHỞI ĐỘNG (PROBLEM HOOK)
    # ==========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2)
    add_smart_header_footer(s2, "Khởi Động: Huyền Thoại Alibaba & Bí Ẩn Trí Tuệ Máy", "Khởi Động Sư Phạm", active_step_index=1, current_slide=2)
    apply_transition(s2, "morph", 1000)

    # Story Card
    c_story = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.25), Inches(11.7), Inches(1.3))
    c_story.fill.solid()
    c_story.fill.fore_color.rgb = COLOR_BG_CARD
    c_story.line.color.rgb = COLOR_CYAN
    c_story.line.width = Pt(1.5)
    tfs = c_story.text_frame
    tfs.word_wrap = True
    p = tfs.paragraphs[0]
    p.text = "★  KHÁT VỌNG NGÀN ĐỜI CỦA CON NGƯỜI:"
    p.font.name = FONT_HEADING
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN
    p2 = tfs.add_paragraph()
    p2.text = "\"Trong truyện cổ tích Ba Tư, Alibaba chỉ cần hô 'Vừng ơi, mở ra!', cửa đá vô tri lập tức mở ra như một người có trí khôn. Con người đã luôn mơ ước biến đồ vật vô tri thành cỗ máy biết lắng nghe và suy nghĩ như chúng ta!\""
    p2.font.name = FONT_BODY
    p2.font.size = Pt(11)
    p2.font.color.rgb = COLOR_TEXT_WHITE
    p2.space_before = Pt(4)

    # Question Box SGK Trang 5
    q_box = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(2.75), Inches(11.7), Inches(3.2))
    q_box.fill.solid()
    q_box.fill.fore_color.rgb = RGBColor(16, 28, 48)
    q_box.line.color.rgb = COLOR_EMERALD
    q_box.line.width = Pt(1.5)
    tfq = q_box.text_frame
    tfq.word_wrap = True
    p = tfq.paragraphs[0]
    p.text = "▶ CÂU HỎI TÌNH HUỐNG (SGK TIN HỌC 12 TRANG 5):"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER
    p = tfq.add_paragraph()
    p.text = "Trong các trường hợp dưới đây, trường hợp nào có ứng dụng của Trí tuệ nhân tạo (AI)?"
    p.font.name = FONT_BODY
    p.font.size = Pt(12)
    p.font.color.rgb = COLOR_TEXT_WHITE
    p.space_before = Pt(4)

    opts = [
        ("[ A ]", "Ấm đun nước tự động ngắt điện khi nước sôi."),
        ("[ B ]", "Máy tìm kiếm Google (Google Search) hiểu ý định và gợi ý thông tin."),
        ("[ C ]", "Cửa kính tự động đóng mở khi có khách bước vào siêu thị, nhà hàng."),
        ("[ D ]", "Guồng nước quay đều đặn để dẫn nước từ suối lên ruộng bậc thang.")
    ]
    for opt, desc in opts:
        p = tfq.add_paragraph()
        p.text = f"  {opt} {desc}"
        p.font.name = FONT_BODY
        p.font.size = Pt(11)
        p.font.color.rgb = COLOR_TEXT_MUTED
        p.space_before = Pt(6)

    # Interactive Modal Trigger Button
    btn_modal = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.1), Inches(11.7), Inches(0.75))
    btn_modal.fill.solid()
    btn_modal.fill.fore_color.rgb = COLOR_EMERALD_DARK
    btn_modal.line.color.rgb = COLOR_EMERALD
    btn_modal.line.width = Pt(1.5)
    tfe = btn_modal.text_frame
    tfe.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tfe.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = "💡 BẤM SANG SLIDE TIẾP THEO ĐỂ MỞ HỘP THOẠI MODAL GỢI Ý & GIẢI MÃ ĐÁP ÁN ➔"
    p.font.name = FONT_HEADING
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD

    # ==========================================================================
    # SLIDE 3: [MODAL 1] HỘP THOẠI GIẢI MÃ KHỞI ĐỘNG (POPUP STATE)
    # ==========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3)
    add_modal_overlay(s3, "GIẢI MÃ CÂU HỎI KHỞI ĐỘNG (SGK TRANG 5)", modal_tag="MODAL POPUP 01")
    apply_transition(s3, "fade", 600)

    # Content inside Modal 1
    modal_tb = s3.shapes.add_textbox(Inches(1.6), Inches(1.7), Inches(10.1), Inches(4.7))
    mtf = modal_tb.text_frame
    mtf.word_wrap = True

    p = mtf.paragraphs[0]
    p.text = "🏆 ĐÁP ÁN CHÍNH XÁC: PHƯƠNG ÁN [ B ] - MÁY TÌM KIẾM GOOGLE SEARCH"
    p.font.name = FONT_HEADING
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD

    p2 = mtf.add_paragraph()
    p2.text = "Google Search dùng các mô hình ngôn ngữ lớn (RankBrain, MUM, Gemini) để hiểu ý định ngữ nghĩa câu hỏi, nhận diện giọng nói, tìm kiếm bằng hình ảnh và tự động sửa lỗi chính tả."
    p2.font.name = FONT_BODY
    p2.font.size = Pt(11)
    p2.font.color.rgb = COLOR_TEXT_WHITE
    p2.space_before = Pt(4)

    explans = [
        ("Tại sao A không phải là AI?", "Ấm ngắt điện dựa trên Rơ-le lưỡng kim nhiệt độ (dãn nở cơ học do nhiệt). Đây là cơ chế tự động hoá cơ học thuần tuý, không có thuật toán hay suy luận."),
        ("Tại sao C không phải là AI?", "Cửa siêu thị mở bằng cảm biến quang học hoặc cảm biến hồng ngoại (PIR). Khi có vật thể cản tia sáng, mạch điện đóng lại và mô-tơ quay. Không hề có năng lực nhận thức hay học tập."),
        ("Tại sao D không phải là AI?", "Guồng nước hoạt động hoàn toàn bằng thuỷ lực cơ học (lực đẩy của dòng nước)."),
        ("Thông điệp cốt lõi mở màn:", "Tự động hoá là thực thi chuỗi lệnh cố định; còn AI là cỗ máy sở hữu các năng lực trí tuệ như con người!")
    ]
    for q_t, ans_t in explans:
        p_t = mtf.add_paragraph()
        p_t.text = f"✔ {q_t}"
        p_t.font.name = FONT_BODY
        p_t.font.size = Pt(11.5)
        p_t.font.bold = True
        p_t.font.color.rgb = COLOR_CYAN
        p_t.space_before = Pt(8)

        p_a = mtf.add_paragraph()
        p_a.text = f"   {ans_t}"
        p_a.font.name = FONT_BODY
        p_a.font.size = Pt(10.5)
        p_a.font.color.rgb = COLOR_TEXT_MUTED

    # ==========================================================================
    # SLIDE 4: HOẠT ĐỘNG 2 - KHÁM PHÁ 1: KHÁI NIỆM & 2 CỘT MỐC LỊCH SỬ
    # ==========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4)
    add_smart_header_footer(s4, "Khám Phá: Khái Niệm AI & Hai Cột Mốc Lịch Sử Khai Sinh", "Khám Phá Kiến Thức Mới", active_step_index=2, current_slide=4)
    apply_transition(s4, "morph", 1000)

    # Definition Card (Top)
    def_card = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.25), Inches(11.7), Inches(1.65))
    def_card.fill.solid()
    def_card.fill.fore_color.rgb = COLOR_BG_CARD
    def_card.line.color.rgb = COLOR_EMERALD
    def_card.line.width = Pt(1.5)
    dtf = def_card.text_frame
    dtf.word_wrap = True
    p = dtf.paragraphs[0]
    p.text = "📌 ĐỊNH NGHĨA CHUẨN (BÁCH KHOA TOÀN THƯ BRITANNICA & SGK):"
    p.font.name = FONT_HEADING
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p2 = dtf.add_paragraph()
    p2.text = "\"Trí tuệ nhân tạo (AI - Artificial Intelligence) là khả năng của máy tính có thể làm những công việc mang tính trí tuệ của con người như đọc chữ, hiểu tiếng nói, dịch thuật, lái xe hay khả năng học và ra quyết định.\""
    p2.font.name = FONT_HEADING
    p2.font.size = Pt(13)
    p2.font.color.rgb = COLOR_TEXT_WHITE
    p2.space_before = Pt(4)

    # 2 History Column Cards (Bottom)
    h1 = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(3.1), Inches(5.7), Inches(3.7))
    h1.fill.solid()
    h1.fill.fore_color.rgb = RGBColor(16, 38, 58)
    h1.line.color.rgb = COLOR_CYAN
    h1.line.width = Pt(1.5)
    htf1 = h1.text_frame
    htf1.word_wrap = True
    p = htf1.paragraphs[0]
    p.text = "⚡ MỐC 1 (1950) • PHÉP THỬ TURING (TURING TEST)"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN
    h1_points = [
        ("Nhà toán học Alan Turing (Anh):", "Đặt câu hỏi lịch sử: 'Liệu máy móc có thể suy nghĩ được không?'"),
        ("Nội dung phép thử:", "Người thẩm vấn ngồi trong phòng kín trò chuyện bằng văn bản với 1 người và 1 máy tính. Nếu người thẩm vấn KHÔNG THỂ PHÂN BIỆT được đâu là người, đâu là máy ➔ Máy tính đó được coi là CÓ TRÍ TUỆ!"),
        ("Ý nghĩa:", "Là tiêu chuẩn đầu tiên trên thế giới để định nghĩa trí thông minh máy móc.")
    ]
    for t, d in h1_points:
        p = htf1.add_paragraph()
        p.text = f"• {t}"
        p.font.name = FONT_BODY
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = COLOR_TEXT_WHITE
        p.space_before = Pt(6)
        p = htf1.add_paragraph()
        p.text = f"  {d}"
        p.font.name = FONT_BODY
        p.font.size = Pt(10)
        p.font.color.rgb = COLOR_TEXT_MUTED

    h2 = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(3.1), Inches(5.7), Inches(3.7))
    h2.fill.solid()
    h2.fill.fore_color.rgb = RGBColor(20, 48, 40)
    h2.line.color.rgb = COLOR_EMERALD
    h2.line.width = Pt(1.5)
    htf2 = h2.text_frame
    htf2.word_wrap = True
    p = htf2.paragraphs[0]
    p.text = "★ MỐC 2 (1956) • HỘI THẢO DARTMOUTH (MỸ)"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    h2_points = [
        ("Khai sinh thuật ngữ:", "Nhà khoa học máy tính John McCarthy chính thức đề xuất thuật ngữ 'Artificial Intelligence' (AI)."),
        ("Tuyên ngôn hội thảo:", "Mọi khía cạnh của việc học và các đặc tính khác của trí tuệ về nguyên tắc đều có thể được mô tả chính xác đến mức máy móc có thể mô phỏng lại."),
        ("Dấu mốc thời đại:", "Được toàn cầu công nhận là sự kiện chính thức khai sinh ngành khoa học Trí tuệ nhân tạo hiện đại.")
    ]
    for t, d in h2_points:
        p = htf2.add_paragraph()
        p.text = f"• {t}"
        p.font.name = FONT_BODY
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = COLOR_TEXT_WHITE
        p.space_before = Pt(6)
        p = htf2.add_paragraph()
        p.text = f"  {d}"
        p.font.name = FONT_BODY
        p.font.size = Pt(10)
        p.font.color.rgb = COLOR_TEXT_MUTED

    # ==========================================================================
    # SLIDE 5: KHÁM PHÁ 2: 5 ĐẶC TRƯNG CỐT LÕI CỦA TRÍ TUỆ NHÂN TẠO
    # ==========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5)
    add_smart_header_footer(s5, "Khám Phá: 5 Đặc Trưng Năng Lực Trí Tuệ Của AI", "Khám Phá Kiến Thức Mới", active_step_index=2, current_slide=5)
    apply_transition(s5, "morph", 1000)

    pillars = [
        ("1. KHẢ NĂNG HỌC", "Learning", "Tự điều chỉnh và hoàn thiện thuật toán từ dữ liệu quá khứ mà không cần lập trình viên can thiệp.", COLOR_EMERALD, COLOR_EMERALD_DARK),
        ("2. KHẢ NĂNG SUY LUẬN", "Reasoning", "Rút ra tri thức, kết luận mới hoặc giả thuyết từ dữ liệu và tiền đề có sẵn.", COLOR_CYAN, COLOR_CYAN_DARK),
        ("3. KHẢ NĂNG NHẬN THỨC", "Perception", "'Mắt' và 'Tai' của máy tính: Cảm nhận thế giới qua Camera (Vision) và Microphone (Speech).", COLOR_AMBER, COLOR_AMBER_DARK),
        ("4. HIỂU NGÔN NGỮ", "Natural Language", "Đọc hiểu ngữ nghĩa, cấu trúc ngữ pháp và sắc thái văn hóa câu nói của con người.", RGBColor(168, 85, 247), RGBColor(59, 7, 100)),
        ("5. GIẢI QUYẾT VẤN ĐỀ", "Problem Solving", "Tìm kiếm lộ trình phương án tối ưu nhất trong không gian trạng thái phức tạp.", COLOR_ROSE, RGBColor(76, 5, 25))
    ]

    card_w = 2.22
    card_gap = 0.15
    for i, (title, sub, desc, border_col, fill_col) in enumerate(pillars):
        cx = 0.8 + i * (card_w + card_gap)
        c = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(cx), Inches(1.3), Inches(card_w), Inches(4.5))
        c.fill.solid()
        c.fill.fore_color.rgb = fill_col
        c.line.color.rgb = border_col
        c.line.width = Pt(1.5)
        tf = c.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.name = FONT_HEADING
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = border_col

        p = tf.add_paragraph()
        p.text = sub.upper()
        p.font.name = FONT_BODY
        p.font.size = Pt(9.5)
        p.font.color.rgb = COLOR_TEXT_MUTED
        p.space_before = Pt(2)

        p = tf.add_paragraph()
        p.text = desc
        p.font.name = FONT_BODY
        p.font.size = Pt(10)
        p.font.color.rgb = COLOR_TEXT_WHITE
        p.space_before = Pt(14)

    # Bottom Modal Trigger Button
    btn_m2 = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.05), Inches(11.7), Inches(0.75))
    btn_m2.fill.solid()
    btn_m2.fill.fore_color.rgb = COLOR_BG_CARD
    btn_m2.line.color.rgb = COLOR_CYAN
    btn_m2.line.width = Pt(1.5)
    tf = btn_m2.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = "🔍 BẤM SANG SLIDE TIẾP THEO ĐỂ MỞ HỘP THOẠI MODAL MỔ XẺ VÍ DỤ THỰC TẾ 5 ĐẶC TRƯNG ➔"
    p.font.name = FONT_HEADING
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN

    # ==========================================================================
    # SLIDE 6: [MODAL 2] MỔ XẺ 5 ĐẶC TRƯNG AI TRONG ĐỜI SỐNG (POPUP STATE)
    # ==========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6)
    add_modal_overlay(s6, "MỔ XẺ VÍ DỤ THỰC TẾ CỦA 5 ĐẶC TRƯNG AI", modal_tag="MODAL POPUP 02")
    apply_transition(s6, "fade", 600)

    # Table inside Modal 2
    tb_m2 = s6.shapes.add_textbox(Inches(1.6), Inches(1.65), Inches(10.1), Inches(4.8))
    tf2 = tb_m2.text_frame
    tf2.word_wrap = True

    m2_rows = [
        ("1. Năng lực Học:", "YouTube/TikTok quan sát các video bạn xem hết và bấm thích, từ đó học sở thích của bạn để đề xuất video tiếp theo chính xác đến kinh ngạc."),
        ("2. Năng lực Suy luận:", "Hệ thống AI y tế Watson Oncology suy luận từ triệu chứng, kết quả xét nghiệm máu và tiền sử bệnh nhân để đưa ra phác đồ điều trị ung thư."),
        ("3. Năng lực Nhận thức:", "Xe tự lái Tesla dùng 8 camera quét 360 độ xung quanh xe, nhận diện người đi bộ, làn đường, biển báo tốc độ và đèn tín hiệu giao thông trong thời gian thực."),
        ("4. Hiểu ngôn ngữ tự nhiên:", "ChatGPT có thể tóm tắt tài liệu 100 trang, làm thơ theo yêu cầu, hoặc Google Translate dịch trực tiếp chữ viết qua camera điện thoại."),
        ("5. Giải quyết vấn đề:", "AlphaGo tính toán hàng triệu nhánh nước đi cờ vây để đánh bại nhà vô địch thế giới Lee Sedol bằng nước cờ sáng tạo số 37 chưa từng có trong lịch sử!")
    ]
    for i, (t_n, d_n) in enumerate(m2_rows):
        p = tf2.paragraphs[0] if i == 0 else tf2.add_paragraph()
        p.text = f"✔ {t_n}"
        p.font.name = FONT_BODY
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_EMERALD
        if i > 0:
            p.space_before = Pt(8)

        p = tf2.add_paragraph()
        p.text = f"   {d_n}"
        p.font.name = FONT_BODY
        p.font.size = Pt(10.5)
        p.font.color.rgb = COLOR_TEXT_WHITE

    # ==========================================================================
    # SLIDE 7: KHÁM PHÁ 3: MA TRẬN PHÂN BIỆT AI vs TỰ ĐỘNG HÓA
    # ==========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7)
    add_smart_header_footer(s7, "Khám Phá: Ma Trận Phân Biệt AI vs Tự Động Hóa Truyền Thống", "Khám Phá Kiến Thức Mới", active_step_index=2, current_slide=7)
    apply_transition(s7, "morph", 1000)

    # 2 Comparison Columns
    col_auto = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.3), Inches(5.7), Inches(5.5))
    col_auto.fill.solid()
    col_auto.fill.fore_color.rgb = RGBColor(35, 25, 30)
    col_auto.line.color.rgb = COLOR_ROSE
    col_auto.line.width = Pt(1.5)
    tfa = col_auto.text_frame
    tfa.word_wrap = True
    p = tfa.paragraphs[0]
    p.text = "⚙ TỰ ĐỘNG HÓA TRUYỀN THỐNG (AUTOMATION)"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_ROSE

    auto_criteria = [
        ("Bản chất hoạt động:", "Chỉ thực hiện lặp đi lặp lại một chuỗi lệnh cố định do lập trình viên định sẵn (If - Then cứng nhắc)."),
        ("Khả năng thích ứng:", "Hoàn toàn KHÔNG THỂ thích ứng. Nếu gặp tình huống nằm ngoài quy tắc định sẵn, hệ thống sẽ báo lỗi hoặc dừng hoạt động."),
        ("Khả năng tự học:", "KHÔNG HỌC ĐƯỢC. Sau 10 năm chạy, hệ thống vẫn giữ nguyên năng lực như ngày đầu tiên."),
        ("Ví dụ điển hình:", "Cửa kính siêu thị dùng cảm biến hồng ngoại; Rơ-le ấm đun nước; Đèn giao thông đếm giây cố định; Máy giặt hẹn giờ.")
    ]
    for c_name, c_val in auto_criteria:
        p = tfa.add_paragraph()
        p.text = f"• {c_name}"
        p.font.name = FONT_BODY
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = COLOR_TEXT_WHITE
        p.space_before = Pt(8)
        p = tfa.add_paragraph()
        p.text = f"  {c_val}"
        p.font.name = FONT_BODY
        p.font.size = Pt(10)
        p.font.color.rgb = COLOR_TEXT_MUTED

    col_ai = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.3), Inches(5.7), Inches(5.5))
    col_ai.fill.solid()
    col_ai.fill.fore_color.rgb = RGBColor(16, 40, 36)
    col_ai.line.color.rgb = COLOR_EMERALD
    col_ai.line.width = Pt(1.5)
    tfai = col_ai.text_frame
    tfai.word_wrap = True
    p = tfai.paragraphs[0]
    p.text = "⚡ HỆ THỐNG TRÍ TUỆ NHÂN TẠO (AI SYSTEM)"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD

    ai_criteria = [
        ("Bản chất hoạt động:", "Tự rút ra quy luật từ dữ liệu lớn (Big Data) thông qua các mô hình học máy (Machine Learning) và mạng nơ-ron."),
        ("Khả năng thích ứng:", "TỰ ĐỘNG THÍCH ỨNG linh hoạt với dữ liệu mới, ngữ cảnh mới chưa từng thấy trong quá trình huấn luyện."),
        ("Khả năng tự học:", "CÀNG DÙNG CÀNG THÔNG MINH HƠN. Tự tối ưu hóa trọng số mô hình qua từng ngày."),
        ("Ví dụ điển hình:", "Cửa nhận diện khuôn mặt Face ID; Hệ thống đèn giao thông AI tự đếm mật độ xe để đổi pha đèn; Trợ lý ảo Siri.")
    ]
    for c_name, c_val in ai_criteria:
        p = tfai.add_paragraph()
        p.text = f"✔ {c_name}"
        p.font.name = FONT_BODY
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = COLOR_TEXT_WHITE
        p.space_before = Pt(8)
        p = tfai.add_paragraph()
        p.text = f"  {c_val}"
        p.font.name = FONT_BODY
        p.font.size = Pt(10)
        p.font.color.rgb = COLOR_TEXT_MUTED

    # ==========================================================================
    # SLIDE 8: KHÁM PHÁ 4: NARROW AI (AI HẸP) vs GENERAL AI (AGI)
    # ==========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8)
    add_smart_header_footer(s8, "Khám Phá: Hai Cấp Độ Phát Triển - Narrow AI vs General AI (AGI)", "Khám Phá Kiến Thức Mới", active_step_index=2, current_slide=8)
    apply_transition(s8, "morph", 1000)

    # Left Column: Narrow AI
    c_narrow = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.3), Inches(5.7), Inches(5.5))
    c_narrow.fill.solid()
    c_narrow.fill.fore_color.rgb = RGBColor(15, 35, 55)
    c_narrow.line.color.rgb = COLOR_CYAN
    c_narrow.line.width = Pt(2.0)
    tfn = c_narrow.text_frame
    tfn.word_wrap = True
    p = tfn.paragraphs[0]
    p.text = "⚡ NARROW AI (AI HẸP / AI YẾU)"
    p.font.name = FONT_HEADING
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN

    p = tfn.add_paragraph()
    p.text = "HIỆN TẠI: 100% CÁC HỆ THỐNG AI ĐANG DÙNG"
    p.font.name = FONT_BODY
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p.space_before = Pt(2)

    n_points = [
        ("Định nghĩa:", "Là hệ thống AI được thiết kế và huấn luyện chuyên sâu để giải quyết một bài toán cụ thể duy nhất."),
        ("Đặc điểm:", "Có thể vượt trội con người trong lĩnh vực chuyên biệt đó (như AlphaGo chơi cờ, thuật toán lọc thư rác Spam Filter)."),
        ("Giới hạn lớn nhất:", "Hoàn toàn 'mù tịt' nếu đưa sang lĩnh vực khác. AlphaGo không thể lái xe; ChatGPT không thể tự chơi cờ vua theo luật vật lý."),
        ("Ví dụ quen thuộc:", "Face ID, Siri, Google Translate, thuật toán lái tự động Tesla, ChatGPT.")
    ]
    for title, desc in n_points:
        p = tfn.add_paragraph()
        p.text = f"• {title}"
        p.font.name = FONT_BODY
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = COLOR_TEXT_WHITE
        p.space_before = Pt(8)
        p = tfn.add_paragraph()
        p.text = f"  {desc}"
        p.font.name = FONT_BODY
        p.font.size = Pt(10)
        p.font.color.rgb = COLOR_TEXT_MUTED

    # Right Column: AGI
    c_agi = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.3), Inches(5.7), Inches(5.5))
    c_agi.fill.solid()
    c_agi.fill.fore_color.rgb = RGBColor(40, 25, 15)
    c_agi.line.color.rgb = COLOR_AMBER
    c_agi.line.width = Pt(2.0)
    tfa = c_agi.text_frame
    tfa.word_wrap = True
    p = tfa.paragraphs[0]
    p.text = "★ GENERAL AI (AGI / AI TỔNG QUÁT)"
    p.font.name = FONT_HEADING
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER

    p = tfa.add_paragraph()
    p.text = "TƯƠNG LAI: MỤC TIÊU NGHIÊN CỨU GIẢ ĐỊNH"
    p.font.name = FONT_BODY
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = RGBColor(253, 224, 71)
    p.space_before = Pt(2)

    agi_points = [
        ("Định nghĩa:", "Cỗ máy sở hữu năng lực trí tuệ toàn diện tương đương hoặc vượt trội trí tuệ con người."),
        ("Đặc điểm:", "Có thể tự học bất kì kĩ năng nào, tự suy luận triết học, sáng tạo nghệ thuật, nghiên cứu khoa học và giải quyết bài toán đa lĩnh vực."),
        ("Hiện trạng thực tế:", "CHƯA TỒN TẠI. Đang là đích đến của các phòng thí nghiệm hàng đầu (OpenAI, Google DeepMind)."),
        ("Lời khuyên nhận thức:", "Học sinh không nên bị ảo tưởng bởi các bộ phim khoa học viễn tưởng mà nhầm lẫn Narrow AI thành AGI.")
    ]
    for title, desc in agi_points:
        p = tfa.add_paragraph()
        p.text = f"• {title}"
        p.font.name = FONT_BODY
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = COLOR_TEXT_WHITE
        p.space_before = Pt(8)
        p = tfa.add_paragraph()
        p.text = f"  {desc}"
        p.font.name = FONT_BODY
        p.font.size = Pt(10)
        p.font.color.rgb = COLOR_TEXT_MUTED

    # ==========================================================================
    # SLIDE 9: THỬ THÁCH TƯ DUY: CÂU HỎI DỪNG SGK TRANG 7 & 8 (FACE ID)
    # ==========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9)
    add_smart_header_footer(s9, "Thử Thách Lớp Học: Mổ Xẻ Công Nghệ Face ID Smartphone", "Luyện Tập Nhanh", active_step_index=2, current_slide=9)
    apply_transition(s9, "morph", 1000)

    # Question Box on Left
    q_box = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.3), Inches(6.8), Inches(4.5))
    q_box.fill.solid()
    q_box.fill.fore_color.rgb = COLOR_BG_CARD
    q_box.line.color.rgb = COLOR_CYAN
    q_box.line.width = Pt(1.5)
    tf = q_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "▶ CÂU HỎI DỪNG (SGK TRANG 8):"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN

    p = tf.add_paragraph()
    p.text = "\"Em hãy nêu một ứng dụng AI mà em biết và cho biết ứng dụng đó có những đặc trưng nào của AI?\""
    p.font.name = FONT_HEADING
    p.font.size = Pt(13.5)
    p.font.color.rgb = COLOR_TEXT_WHITE
    p.space_before = Pt(6)

    p = tf.add_paragraph()
    p.text = "💡 Gợi ý thảo luận nhóm:\nHệ thống mở khoá Face ID trên iPhone / Android thể hiện những năng lực trí tuệ nào sau đây:\n• Nhận thức (Perception)?\n• Khả năng tự học (Learning)?\n• Suy luận (Reasoning)?\n• Giải quyết vấn đề (Problem Solving)?"
    p.font.name = FONT_BODY
    p.font.size = Pt(11)
    p.font.color.rgb = COLOR_TEXT_MUTED
    p.space_before = Pt(10)

    # 3D Face ID Scan Image on Right!
    if os.path.exists(IMG_FACE_ID):
        pic_face = s9.shapes.add_picture(IMG_FACE_ID, Inches(8.0), Inches(1.3), Inches(4.5), Inches(4.5))
        pic_face.name = "!!img_face_id"

    # Bottom Modal Button
    btn_m3 = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.05), Inches(11.7), Inches(0.75))
    btn_m3.fill.solid()
    btn_m3.fill.fore_color.rgb = COLOR_EMERALD_DARK
    btn_m3.line.color.rgb = COLOR_EMERALD
    btn_m3.line.width = Pt(1.5)
    tf = btn_m3.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = "💡 BẤM SANG SLIDE TIẾP THEO ĐỂ MỞ HỘP THOẠI MODAL GIẢI PHẪU TOÀN DIỆN FACE ID ➔"
    p.font.name = FONT_HEADING
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD

    # ==========================================================================
    # SLIDE 10: [MODAL 3] HỘP THOẠI GIẢI PHẪU FACE ID (POPUP STATE)
    # ==========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10)
    add_modal_overlay(s10, "GIẢI PHÃU 4 NĂNG LỰC TRÍ TUỆ TRONG HỆ THỐNG FACE ID", modal_tag="MODAL POPUP 03")
    apply_transition(s10, "fade", 600)

    # Content inside Modal 3
    tb_m3 = s10.shapes.add_textbox(Inches(1.6), Inches(1.65), Inches(10.1), Inches(4.8))
    tf3 = tb_m3.text_frame
    tf3.word_wrap = True

    f_points = [
        ("1. Năng lực Nhận thức (Perception):", "Camera TrueDepth chiếu hơn 30.000 điểm hồng ngoại tàng hình lên khuôn mặt, cảm nhận cấu trúc hình học 3D của khuôn mặt ngay cả trong bóng đêm dày đặc."),
        ("2. Khả năng Học (Learning):", "Mạng nơ-ron sinh học tự động học sự biến đổi tự nhiên của khuôn mặt theo thời gian (khi người dùng trang điểm, đeo kính, mọc râu hoặc già đi) để vẫn nhận ra chủ nhân mà không cần quét lại."),
        ("3. Năng lực Suy luận (Reasoning):", "Hệ thống so sánh mô hình 3D vừa quét với mô hình gốc lưu trong chip bảo mật Secure Enclave, tính toán xác suất trùng khớp và suy luận xem người đối diện có phải chủ máy hay không."),
        ("4. Giải quyết vấn đề (Problem Solving):", "Phân biệt được mắt người dùng có đang mở và chú ý vào màn hình hay không (chống mở khoá khi người dùng đang ngủ say), ra quyết định mở khoá trong 0.1 giây!")
    ]
    for i, (f_title, f_desc) in enumerate(f_points):
        p = tf3.paragraphs[0] if i == 0 else tf3.add_paragraph()
        p.text = f"✔ {f_title}"
        p.font.name = FONT_BODY
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_EMERALD
        if i > 0:
            p.space_before = Pt(8)

        p = tf3.add_paragraph()
        p.text = f"   {f_desc}"
        p.font.name = FONT_BODY
        p.font.size = Pt(10.5)
        p.font.color.rgb = COLOR_TEXT_WHITE

    # ==========================================================================
    # SLIDE 11: HOẠT ĐỘNG 3 - LUYỆN TẬP: MỔ XẺ DỊCH MÁY VS TRỢ LÝ ẢO
    # ==========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    set_slide_background(s11)
    add_smart_header_footer(s11, "Luyện Tập: Mổ Xẻ Năng Lực Trí Tuệ Của Dịch Máy & Trợ Lý Ảo", "Luyện Tập & Củng Cố", active_step_index=3, current_slide=11)
    apply_transition(s11, "morph", 1000)

    # Assignment Box
    t_card = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.3), Inches(11.7), Inches(1.4))
    t_card.fill.solid()
    t_card.fill.fore_color.rgb = COLOR_BG_CARD
    t_card.line.color.rgb = COLOR_EMERALD
    t_card.line.width = Pt(1.5)
    tf = t_card.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "★ NHIỆM VỤ THẢO LUẬN NHÓM (SGK TRANG 8):"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER
    p2 = tf.add_paragraph()
    p2.text = "\"Dịch máy và trợ lí ảo là hai ứng dụng AI phổ biến nhất hiện nay, thể hiện nhiều năng lực trí tuệ của AI. Các nhóm hãy phân tích 5 năng lực (Học, Suy luận, Nhận thức, Hiểu ngôn ngữ, Giải quyết vấn đề) được thể hiện như thế nào trong hai ứng dụng này.\""
    p2.font.name = FONT_HEADING
    p2.font.size = Pt(12.5)
    p2.font.color.rgb = COLOR_TEXT_WHITE
    p2.space_before = Pt(3)

    # 2 Team Cards
    team1 = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(2.9), Inches(5.7), Inches(3.0))
    team1.fill.solid()
    team1.fill.fore_color.rgb = RGBColor(15, 35, 55)
    team1.line.color.rgb = COLOR_CYAN
    team1.line.width = Pt(1.5)
    tft1 = team1.text_frame
    tft1.word_wrap = True
    p = tft1.paragraphs[0]
    p.text = "NHÓM 1: PHẦN MỀM DỊCH MÁY (MACHINE TRANSLATION)"
    p.font.name = FONT_HEADING
    p.font.size = Pt(12.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN
    p = tft1.add_paragraph()
    p.text = "Ví dụ: Google Dịch, DeepL, Microsoft Translator.\n• Làm sao máy tính hiểu được thành ngữ, tục ngữ?\n• Dịch hình ảnh bảng hiệu qua camera thuộc năng lực nào?\n• Tại sao Google Dịch dịch ngày càng tự nhiên và sát nghĩa hơn?"
    p.font.name = FONT_BODY
    p.font.size = Pt(10.5)
    p.font.color.rgb = COLOR_TEXT_MUTED
    p.space_before = Pt(6)

    team2 = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(2.9), Inches(5.7), Inches(3.0))
    team2.fill.solid()
    team2.fill.fore_color.rgb = RGBColor(20, 48, 40)
    team2.line.color.rgb = COLOR_EMERALD
    team2.line.width = Pt(1.5)
    tft2 = team2.text_frame
    tft2.word_wrap = True
    p = tft2.paragraphs[0]
    p.text = "NHÓM 2: TRỢ LÝ ẢO THÔNG MINH (VIRTUAL ASSISTANT)"
    p.font.name = FONT_HEADING
    p.font.size = Pt(12.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p = tft2.add_paragraph()
    p.text = "Ví dụ: Apple Siri, Google Assistant, Amazon Alexa.\n• Làm sao trợ lý ảo nghe hiểu giọng nói vùng miền của bạn?\n• Khi bạn nói 'Đặt báo thức 6h sáng mai', máy xử lý ra sao?\n• Làm sao trợ lý ảo ghi nhớ tên bạn bè và lịch trình cá nhân?"
    p.font.name = FONT_BODY
    p.font.size = Pt(10.5)
    p.font.color.rgb = COLOR_TEXT_MUTED
    p.space_before = Pt(6)

    # Bottom Modal Button
    btn_m4 = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.1), Inches(11.7), Inches(0.75))
    btn_m4.fill.solid()
    btn_m4.fill.fore_color.rgb = COLOR_BG_CARD
    btn_m4.line.color.rgb = COLOR_CYAN
    btn_m4.line.width = Pt(1.5)
    tf = btn_m4.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = "▶ BẤM SANG SLIDE TIẾP THEO ĐỂ MỞ HỘP THOẠI MODAL ĐÁP ÁN MA TRẬN CHUẨN TÁC GIẢ SGV ➔"
    p.font.name = FONT_HEADING
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN

    # ==========================================================================
    # SLIDE 12: [MODAL 4] BẢNG CHUẨN HÓA LUYỆN TẬP (POPUP STATE)
    # ==========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    set_slide_background(s12)
    add_modal_overlay(s12, "MA TRẬN ĐỐI SOÁT CHUẨN 5 NĂNG LỰC: DỊCH MÁY vs TRỢ LÝ ẢO", modal_tag="MODAL POPUP 04")
    apply_transition(s12, "fade", 600)

    # Table inside Modal 4
    tb_m4 = s12.shapes.add_textbox(Inches(1.6), Inches(1.65), Inches(10.1), Inches(4.8))
    tf4 = tb_m4.text_frame
    tf4.word_wrap = True

    matrix = [
        ("1. Năng lực Học (Learning):", "Học sâu từ hàng triệu cặp ngữ liệu song ngữ để tự cải thiện bản dịch.", "Học từ thói quen sử dụng, lịch trình sinh hoạt và ngữ điệu giọng nói chủ nhân."),
        ("2. Năng lực Suy luận (Reasoning):", "Suy luận ngữ cảnh và trường từ vựng để chọn nghĩa chuẩn xác nhất cho câu đa tầng.", "Suy luận ý định người dùng từ câu thoại ngắn gọn để thực thi hành động chính xác."),
        ("3. Năng lực Nhận thức (Perception):", "Nhận dạng chữ viết qua camera (OCR) và quét văn bản từ tệp ảnh tài liệu.", "Cảm nhận âm thanh giọng nói qua microphone với thuật toán lọc nhiễu chủ động."),
        ("4. Khả năng Hiểu ngôn ngữ (NLP):", "Phân tích cấu trúc ngữ pháp sâu và dịch chuyển sắc thái văn hóa ngôn ngữ nguồn ➔ đích.", "Giao tiếp đối thoại tự nhiên hai chiều, phân biệt đại từ nhân xưng và khẩu lệnh phức tạp."),
        ("5. Năng lực Giải quyết vấn đề (Problem Solving):", "Dịch chính xác thành ngữ, tiếng lóng và văn bản chuyên ngành phức tạp.", "Tự động kết nối ứng dụng để đặt xe, hẹn giờ, gửi email và điều khiển thiết bị Smart Home.")
    ]
    for i, (n_name, n_trans, n_ass) in enumerate(matrix):
        p = tf4.paragraphs[0] if i == 0 else tf4.add_paragraph()
        p.text = f"• {n_name}"
        p.font.name = FONT_BODY
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = COLOR_AMBER
        if i > 0:
            p.space_before = Pt(6)

        p = tf4.add_paragraph()
        p.text = f"   - Dịch máy: {n_trans}\n   - Trợ lý ảo: {n_ass}"
        p.font.name = FONT_BODY
        p.font.size = Pt(10)
        p.font.color.rgb = COLOR_TEXT_WHITE

    # ==========================================================================
    # SLIDE 13: HOẠT ĐỘNG 4 - VẬN DỤNG: DỰ ÁN TRẢI NGHIỆM & ĐẠO ĐỨC AI
    # ==========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    set_slide_background(s13)
    add_smart_header_footer(s13, "Vận Dụng: Dự Án Trải Nghiệm Trợ Lý Ảo & Đạo Đức Sử Dụng AI", "Vận Dụng Thực Tế", active_step_index=4, current_slide=13)
    apply_transition(s13, "morph", 1000)

    # 2 Project Cards
    p1 = s13.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.3), Inches(5.7), Inches(4.5))
    p1.fill.solid()
    p1.fill.fore_color.rgb = COLOR_BG_CARD
    p1.line.color.rgb = COLOR_CYAN
    p1.line.width = Pt(1.5)
    tf1 = p1.text_frame
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    p.text = "⚡ NHIỆM VỤ 1 • TRẢI NGHIỆM THỰC TẾ"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN
    p1_items = [
        ("Công cụ:", "Mở Siri, Google Assistant hoặc ChatGPT Voice trên smartphone."),
        ("Thử nghiệm 3 loại câu hỏi:", "\n  1. Tra cứu khoa học: 'Khoảng cách từ Trái Đất đến Mặt Trăng là bao nhiêu?'\n  2. Câu hỏi hài hước: 'Kể cho tôi nghe một câu chuyện cười về AI?'\n  3. Ra lệnh tác vụ: 'Hãy mở ứng dụng Máy tính giúp tôi.'"),
        ("Sản phẩm nộp:", "Chụp màn hình câu trả lời của trợ lý ảo và nhận xét xem nó đã thể hiện năng lực nhận thức và hiểu ngôn ngữ ra sao.")
    ]
    for t, d in p1_items:
        p = tf1.add_paragraph()
        p.text = f"• {t}"
        p.font.name = FONT_BODY
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = COLOR_TEXT_WHITE
        p.space_before = Pt(8)
        p = tf1.add_paragraph()
        p.text = f"  {d}"
        p.font.name = FONT_BODY
        p.font.size = Pt(10)
        p.font.color.rgb = COLOR_TEXT_MUTED

    p2 = s13.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.3), Inches(5.7), Inches(4.5))
    p2.fill.solid()
    p2.fill.fore_color.rgb = COLOR_BG_CARD
    p2.line.color.rgb = COLOR_EMERALD
    p2.line.width = Pt(1.5)
    tf2 = p2.text_frame
    tf2.word_wrap = True
    p = tf2.paragraphs[0]
    p.text = "★ NHIỆM VỤ 2 • BÀI LUẬN ĐẠO ĐỨC AI"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p2_items = [
        ("Chủ đề bài viết:", "'Học sinh THPT nên ứng dụng AI vào việc học như thế nào để phát triển tư duy mà không bị phụ thuộc hoặc gian lận học đường?'"),
        ("Yêu cầu hình thức:", "Đoạn văn ngắn 10 - 15 dòng, lập luận chặt chẽ, có dẫn chứng thực tế."),
        ("Gợi ý dàn ý:", "\n  • Lợi ích của AI: Tóm tắt bài giảng, giải thích khái niệm khó, luyện tập ngoại ngữ.\n  • Nguy cơ tiêu cực: Lười suy nghĩ, sao chép bài tập, đạo văn, mất tư duy phản biện.\n  • Lập trường cá nhân: Dùng AI như trợ thủ khai phóng tư duy, không để AI thay thế bộ não con người.")
    ]
    for t, d in p2_items:
        p = tf2.add_paragraph()
        p.text = f"• {t}"
        p.font.name = FONT_BODY
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = COLOR_TEXT_WHITE
        p.space_before = Pt(8)
        p = tf2.add_paragraph()
        p.text = f"  {d}"
        p.font.name = FONT_BODY
        p.font.size = Pt(10)
        p.font.color.rgb = COLOR_TEXT_MUTED

    # Bottom submission notice banner
    sub_box = s13.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.0), Inches(11.7), Inches(0.8))
    sub_box.fill.solid()
    sub_box.fill.fore_color.rgb = RGBColor(16, 38, 30)
    sub_box.line.color.rgb = COLOR_EMERALD
    tf = sub_box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = "📌 HẠN NỘP BÀI: Nộp tệp ảnh trải nghiệm và bài luận lên hệ thống LMS của lớp trước tiết học tiếp theo."
    p.font.name = FONT_HEADING
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD

    # ==========================================================================
    # SLIDE 14: TỔNG KẾT & THÔNG ĐIỆP: 4 NGUYÊN TẮC CÔNG DÂN SỐ TRONG KỶ NGUYÊN AI
    # ==========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    set_slide_background(s14)
    add_smart_header_footer(s14, "Tổng Kết: 4 Nguyên Tắc Vàng Dành Cho Học Sinh Trong Kỷ Nguyên AI", "Hành Trang Công Dân Số", active_step_index=4, current_slide=14)
    apply_transition(s14, "morph", 1000)

    rules = [
        ("1. AI LÀ ĐÒN BẨY, KHÔNG THAY THẾ BỘ NÃO", "Hãy sử dụng AI để mở rộng tư duy, gợi ý ý tưởng và tự học, tuyệt đối không chép nguyên văn làm bài tập.", COLOR_EMERALD),
        ("2. LUÔN KIỂM CHỨNG NGUỒN TIN (FACT-CHECKING)", "AI tạo sinh có thể gặp hiện tượng 'ảo giác' (Hallucination) - tự bịa ra thông tin sai lệch một cách tự tin. Luôn tra cứu chéo tài liệu gốc.", COLOR_CYAN),
        ("3. BẢO MẬT DỮ LIỆU CÁ NHÂN TUYỆT ĐỐI", "Tuyệt đối không nhập thông tin nhạy cảm, mật khẩu, căn cước công dân hoặc dữ liệu gia đình vào các công cụ AI công cộng.", COLOR_AMBER),
        ("4. LIÊM CHÍNH HỌC THUẬT & ĐẠO ĐỨC", "Khi tham khảo AI trong bài thuyết trình hoặc nghiên cứu khoa học, hãy chủ động trích dẫn nguồn AI minh bạch và trung thực.", COLOR_ROSE)
    ]
    r_w = 2.8
    r_gap = 0.16
    for i, (r_title, r_desc, r_col) in enumerate(rules):
        rx = 0.8 + i * (r_w + r_gap)
        rc = s14.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(rx), Inches(1.3), Inches(r_w), Inches(4.1))
        rc.fill.solid()
        rc.fill.fore_color.rgb = COLOR_BG_CARD
        rc.line.color.rgb = r_col
        rc.line.width = Pt(1.5)
        rtf = rc.text_frame
        rtf.word_wrap = True
        p = rtf.paragraphs[0]
        p.text = r_title
        p.font.name = FONT_HEADING
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = r_col

        p = rtf.add_paragraph()
        p.text = r_desc
        p.font.name = FONT_BODY
        p.font.size = Pt(10)
        p.font.color.rgb = COLOR_TEXT_WHITE
        p.space_before = Pt(10)

    # Bottom Inspirational Quote Card
    quote_card = s14.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.6), Inches(11.7), Inches(1.3))
    quote_card.fill.solid()
    quote_card.fill.fore_color.rgb = COLOR_EMERALD_DARK
    quote_card.line.color.rgb = COLOR_EMERALD
    quote_card.line.width = Pt(1.5)
    tfq = quote_card.text_frame
    tfq.word_wrap = True
    tfq.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tfq.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = "\"Trí tuệ nhân tạo sẽ không thay thế con người — nhưng người biết sử dụng AI sẽ thay thế người không biết sử dụng AI!\""
    p.font.name = FONT_HEADING
    p.font.size = Pt(13.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_TEXT_WHITE

    p2 = tfq.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    p2.text = "VIETTEACH • NỀN TẢNG BÀI GIẢNG TƯƠNG TÁC TIN HỌC GDPT 2018 (KHỐI 6 - 12)"
    p2.font.name = FONT_BODY
    p2.font.size = Pt(10)
    p2.font.bold = True
    p2.font.color.rgb = COLOR_CYAN
    p2.space_before = Pt(3)

    # Save presentation
    output_path = r"D:\GitHub\VietTeach\lessons\lop-12\bai-01-lam-quen-voi-tri-tue-nhan-tao.pptx"
    prs.save(output_path)
    print(f"Successfully generated Master Presentation (14 slides with Modals): {output_path}")

if __name__ == "__main__":
    build_lop12_bai01_presentation()
