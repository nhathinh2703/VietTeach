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
# VIETTEACH SIGNATURE DESIGN TOKENS (MODERN TECH KEYNOTE / DARK SLATE THEME)
# ==============================================================================
COLOR_BG_DARK       = RGBColor(11, 19, 43)    # Deep Midnight Navy (#0B132B)
COLOR_BG_CARD       = RGBColor(22, 33, 62)    # Slate Card (#16213E)
COLOR_BG_CARD_LIGHT = RGBColor(30, 41, 59)    # Elevated Card (#1E293B)
COLOR_BORDER_MUTED  = RGBColor(51, 65, 85)    # Slate Border (#334155)
COLOR_EMERALD       = RGBColor(16, 185, 129)  # Bright Emerald Mint (#10B981)
COLOR_EMERALD_DARK  = RGBColor(6, 78, 59)     # Deep Emerald Card (#064E3B)
COLOR_AMBER         = RGBColor(245, 158, 11)  # Accent Amber Gold (#F59E0B)
COLOR_AMBER_DARK    = RGBColor(120, 53, 15)   # Amber Dark Card (#78350F)
COLOR_ROSE          = RGBColor(244, 63, 94)   # Rose Red (#F43F5E)
COLOR_TEXT_WHITE    = RGBColor(255, 255, 255)
COLOR_TEXT_MUTED    = RGBColor(148, 163, 184) # Slate 400
COLOR_TEXT_DIM      = RGBColor(100, 116, 139) # Slate 500
COLOR_CYAN          = RGBColor(56, 189, 248)  # Cyan 400

FONT_HEADING = "Segoe UI"
FONT_BODY    = "Segoe UI"

ASSETS_DIR = os.path.abspath(r"D:\GitHub\VietTeach\assets\morph_demo_images")
IMG_CPU = os.path.join(ASSETS_DIR, "cpu_chip.jpg")
IMG_RAM = os.path.join(ASSETS_DIR, "ram_stick.jpg")
IMG_SSD = os.path.join(ASSETS_DIR, "ssd_drive.jpg")
IMG_CAT = os.path.join(ASSETS_DIR, "cat_unplug.jpg")

def apply_morph_transition(slide, duration_ms=1200, option="byObject"):
    """Injects native Microsoft PowerPoint Morph transition into slide XML."""
    morph_xml = f"""<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006">
  <mc:Choice xmlns:p16="http://schemas.microsoft.com/office/powerpoint/2015/09/main" Requires="p16">
    <p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" 
                  xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" 
                  spd="med" p14:dur="{duration_ms}">
      <p16:morph option="{option}"/>
    </p:transition>
  </mc:Choice>
  <mc:Fallback xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
    <p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" spd="med">
      <p:fade/>
    </p:transition>
  </mc:Fallback>
</mc:AlternateContent>"""
    elem = parse_xml(morph_xml)
    slide._element.append(elem)

def set_slide_background(slide, color=COLOR_BG_DARK):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_smart_header_footer(slide, title_text, category_text, active_step_index=1, current_slide=1, total_slides=10):
    """
    MODERN EDUCATIONAL UI ARCHITECTURE:
    1. HEADER: Smart Minimalist Floating Header with dynamic gliding Morph Stepper.
    2. FOOTER: Zero-clutter policy. No repetitive school/teacher text across content slides!
               Instead: Ultra-thin glowing progress bar (bottom edge) + subtle page pill [04 / 10].
    """
    # Top accent highlight line
    top_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.06))
    top_line.fill.solid()
    top_line.fill.fore_color.rgb = COLOR_EMERALD
    top_line.line.fill.background()

    # Category breadcrumb & Title (Left)
    tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.25), Inches(5.8), Inches(0.75))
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
    p2.font.size = Pt(16)
    p2.font.bold = True
    p2.font.color.rgb = COLOR_TEXT_WHITE
    p2.space_before = Pt(2)

    # Stepper container (Right)
    steps = ["1. Khởi động", "2. Khám phá", "3. Thử thách", "4. Vận dụng"]
    step_w = 1.35
    step_gap = 0.12
    start_x = 7.1

    # Stepper background track
    track = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(start_x - 0.08), Inches(0.35), Inches(5.9), Inches(0.45))
    track.fill.solid()
    track.fill.fore_color.rgb = RGBColor(18, 28, 52)
    track.line.color.rgb = COLOR_BORDER_MUTED
    track.line.width = Pt(0.75)

    # Gliding Pill shape (Morph animates this across steps!)
    active_x = start_x + (active_step_index - 1) * (step_w + step_gap)
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(active_x), Inches(0.39), Inches(step_w), Inches(0.37))
    pill.name = "!!active_stepper_pill"
    pill.fill.solid()
    pill.fill.fore_color.rgb = COLOR_EMERALD
    pill.line.fill.background()

    # Labels for all 4 steps
    for i, step_name in enumerate(steps):
        sx = start_x + i * (step_w + step_gap)
        stb = slide.shapes.add_textbox(Inches(sx), Inches(0.39), Inches(step_w), Inches(0.37))
        stf = stb.text_frame
        stf.vertical_anchor = MSO_ANCHOR.MIDDLE
        sp = stf.paragraphs[0]
        sp.alignment = PP_ALIGN.CENTER
        sp.text = step_name
        sp.font.name = FONT_BODY
        sp.font.size = Pt(9.5)
        sp.font.bold = (i + 1 == active_step_index)
        sp.font.color.rgb = COLOR_BG_DARK if (i + 1 == active_step_index) else COLOR_TEXT_MUTED

    # MODERN FOOTER: Bottom Progress Line (Dynamic width based on slide progression)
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

def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # ==========================================================================
    # SLIDE 1: HERO TITLE & VISUAL TEASER (APPLE KEYNOTE STYLE)
    # ==========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1)

    # Top Pill Badge
    badge = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.9), Inches(4.3), Inches(0.42))
    badge.fill.solid()
    badge.fill.fore_color.rgb = RGBColor(6, 78, 59)
    badge.line.color.rgb = COLOR_EMERALD
    badge.line.width = Pt(1.0)
    tf = badge.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.text = "⚡ BÀI HỌC CHUYÊN ĐỀ • TIN HỌC THCS & THPT"
    p.font.name = FONT_BODY
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p.alignment = PP_ALIGN.CENTER

    # Main Headline
    title_box = s1.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(8.0), Inches(2.2))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "BÊN TRONG CHIẾC MÁY TÍNH"
    p.font.name = FONT_HEADING
    p.font.size = Pt(38)
    p.font.bold = True
    p.font.color.rgb = COLOR_TEXT_WHITE

    p2 = tf.add_paragraph()
    p2.text = "Giải Mã 'Bộ Não' CPU & Dòng Chảy Dữ Liệu Kì Diệu Của Thế Giới Số"
    p2.font.name = FONT_HEADING
    p2.font.size = Pt(18)
    p2.font.color.rgb = COLOR_CYAN
    p2.space_before = Pt(6)

    p3 = tf.add_paragraph()
    p3.text = "Quy trình sư phạm tương tác GDPT 2018: Khởi động ➔ Khám phá ➔ Thử thách ➔ Vận dụng công dân số"
    p3.font.name = FONT_BODY
    p3.font.size = Pt(11.5)
    p3.font.color.rgb = COLOR_TEXT_MUTED
    p3.space_before = Pt(6)

    # Hero Visual: 3D CPU Chip on top right!
    if os.path.exists(IMG_CPU):
        pic_cpu = s1.shapes.add_picture(IMG_CPU, Inches(9.2), Inches(0.9), Inches(3.3), Inches(3.3))
        pic_cpu.name = "!!hero_cpu_pic"

    # 3 Preview Cards at the bottom (Will morph into detailed slides!)
    c1 = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.7), Inches(3.6), Inches(2.3))
    c1.name = "!!card_cpu"
    c1.fill.solid()
    c1.fill.fore_color.rgb = COLOR_BG_CARD
    c1.line.color.rgb = COLOR_BORDER_MUTED
    c1.line.width = Pt(1)
    tf = c1.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "CORE 01 • BỘ VI XỬ LÝ (CPU)"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p2 = tf.add_paragraph()
    p2.text = "Bộ não chỉ huy • Hàng tỷ phép tính mỗi giây • Điều khiển mọi hoạt động phần mềm."
    p2.font.name = FONT_BODY
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = COLOR_TEXT_MUTED
    p2.space_before = Pt(6)

    c2 = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.8), Inches(4.7), Inches(3.6), Inches(2.3))
    c2.name = "!!card_ram"
    c2.fill.solid()
    c2.fill.fore_color.rgb = COLOR_BG_CARD
    c2.line.color.rgb = COLOR_BORDER_MUTED
    c2.line.width = Pt(1)
    tf = c2.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "SPEED 02 • BỘ NHỚ TRONG (RAM)"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Bàn làm việc siêu tốc • Truy xuất dữ liệu tức thì • Bộ nhớ khả biến (mất khi tắt điện)."
    p2.font.name = FONT_BODY
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = COLOR_TEXT_MUTED
    p2.space_before = Pt(6)

    c3 = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.8), Inches(4.7), Inches(3.6), Inches(2.3))
    c3.name = "!!card_storage"
    c3.fill.solid()
    c3.fill.fore_color.rgb = COLOR_BG_CARD
    c3.line.color.rgb = COLOR_BORDER_MUTED
    c3.line.width = Pt(1)
    tf = c3.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "DATA 03 • Ổ CỨNG (SSD / HDD)"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER
    p2 = tf.add_paragraph()
    p2.text = "Nhà kho lưu trữ vĩnh cửu • Chứa Hệ điều hành & Dữ liệu • Tắt điện cả năm vẫn an toàn."
    p2.font.name = FONT_BODY
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = COLOR_TEXT_MUTED
    p2.space_before = Pt(6)

    # ==========================================================================
    # SLIDE 2: HOẠT ĐỘNG 1 - KHỞI ĐỘNG: CÂU HỎI KÍCH THÍCH TƯ DUY
    # ==========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2)
    add_smart_header_footer(s2, "Khởi Động: Điều Gì Diễn Ra Dưới Lớp Vỏ Kim Loại?", "Khởi Động & Kích Thích Tò Mò", active_step_index=1, current_slide=2)
    apply_morph_transition(s2, 1200)

    # Big provocative quote question card
    q_card = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.25), Inches(11.7), Inches(1.3))
    q_card.fill.solid()
    q_card.fill.fore_color.rgb = COLOR_BG_CARD
    q_card.line.color.rgb = COLOR_EMERALD
    q_card.line.width = Pt(1.5)
    tf = q_card.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "❓ CÂU HỎI THÁCH THỨC:"
    p.font.name = FONT_HEADING
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER
    p2 = tf.add_paragraph()
    p2.text = "\"Mỗi giây, chiếc điện thoại hay máy tính của bạn thực hiện hàng TỶ phép tính mà không hề mệt mỏi. Liệu bên trong nó có một bộ não sinh học không? Làm thế nào máy móc có thể 'hiểu' được mệnh lệnh của con người?\""
    p2.font.name = FONT_HEADING
    p2.font.size = Pt(13)
    p2.font.color.rgb = COLOR_TEXT_WHITE
    p2.space_before = Pt(3)

    # 2 Comparison Columns
    col1 = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(2.75), Inches(5.7), Inches(4.0))
    col1.fill.solid()
    col1.fill.fore_color.rgb = RGBColor(30, 27, 46)
    col1.line.color.rgb = COLOR_ROSE
    col1.line.width = Pt(1)
    tf1 = col1.text_frame
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    p.text = "❌  3 NGỘ NHẬN THƯỜNG GẶP CỦA HỌC SINH"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_ROSE

    items_wrong = [
        ("Nghĩ máy tính là một khối duy nhất", "Cho rằng phần cứng chỉ là cái hộp nhựa, bấm nút là chạy chứ không hiểu sự phân tách giữa tính toán và lưu trữ."),
        ("Nhầm lẫn giữa RAM và Ổ CỨNG (SSD/HDD)", "Thấy điện thoại báo 'Bộ nhớ 128GB' tưởng đó là RAM, không biết tại sao máy có 8GB RAM mà vẫn lưu được ngàn tấm ảnh."),
        ("Nghĩ tắt điện máy tính vẫn nhớ", "Tưởng đang gõ văn bản máy đã tự lưu, đến khi mất điện đột ngột thì khóc ròng vì mất trắng dữ liệu.")
    ]
    for title, desc in items_wrong:
        p_t = tf1.add_paragraph()
        p_t.text = f"• {title}:"
        p_t.font.name = FONT_BODY
        p_t.font.size = Pt(11)
        p_t.font.bold = True
        p_t.font.color.rgb = COLOR_TEXT_WHITE
        p_t.space_before = Pt(8)

        p_d = tf1.add_paragraph()
        p_d.text = f"  {desc}"
        p_d.font.name = FONT_BODY
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = COLOR_TEXT_MUTED

    col2 = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(2.75), Inches(5.7), Inches(4.0))
    col2.fill.solid()
    col2.fill.fore_color.rgb = RGBColor(16, 38, 48)
    col2.line.color.rgb = COLOR_EMERALD
    col2.line.width = Pt(1)
    tf2 = col2.text_frame
    tf2.word_wrap = True
    p = tf2.paragraphs[0]
    p.text = "✨  SỰ THẬT KHOA HỌC THÚ VỊ ĐẰNG SAU"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD

    items_right = [
        ("Hàng tỷ bóng bán dẫn (Transistor)", "Bên trong con chip CPU nhỏ bằng ngón tay chứa tới hơn 15 tỷ bóng bán dẫn bật/tắt ở mức nguyên tử."),
        ("Dữ liệu chỉ là số 0 và 1", "Mọi hình ảnh TikTok, video 4K hay tin nhắn bạn gửi suy cho cùng chỉ là dòng tín hiệu điện Có (1) hoặc Không (0)."),
        ("Sự phối hợp 3 chàng ngự lâm", "Máy tính hoạt động trơn tru là nhờ sự ăn ý nhịp nhàng từng micro-giây giữa CPU, RAM và Ổ cứng SSD!")
    ]
    for title, desc in items_right:
        p_t = tf2.add_paragraph()
        p_t.text = f"✔ {title}:"
        p_t.font.name = FONT_BODY
        p_t.font.size = Pt(11)
        p_t.font.bold = True
        p_t.font.color.rgb = COLOR_TEXT_WHITE
        p_t.space_before = Pt(8)

        p_d = tf2.add_paragraph()
        p_d.text = f"  {desc}"
        p_d.font.name = FONT_BODY
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = COLOR_TEXT_MUTED

    # ==========================================================================
    # SLIDE 3: HOẠT ĐỘNG 2 - KHÁM PHÁ: TỔNG QUAN 3 TRỤ CỘT (CÓ HÌNH ẢNH 3D!)
    # ==========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3)
    add_smart_header_footer(s3, "Khám Phá: 3 Trụ Cột Quyết Định Sức Mạnh Máy Tính", "Khám Phá Kiến Thức Cốt Lõi", active_step_index=2, current_slide=3)
    apply_morph_transition(s3, 1200)

    # Card 1: CPU
    c1_s3 = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.25), Inches(3.6), Inches(5.5))
    c1_s3.name = "!!card_cpu"
    c1_s3.fill.solid()
    c1_s3.fill.fore_color.rgb = COLOR_EMERALD_DARK
    c1_s3.line.color.rgb = COLOR_EMERALD
    c1_s3.line.width = Pt(2)

    # CPU Header Box (Top of card)
    tb_cpu_hdr = s3.shapes.add_textbox(Inches(0.95), Inches(1.35), Inches(3.3), Inches(0.8))
    tf_ch = tb_cpu_hdr.text_frame
    tf_ch.word_wrap = True
    p = tf_ch.paragraphs[0]
    p.text = "CORE 01 • BỘ VI XỬ LÝ (CPU)"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p2 = tf_ch.add_paragraph()
    p2.text = "VỊ BẾP TRƯỞNG THIÊN TÀI"
    p2.font.name = FONT_BODY
    p2.font.size = Pt(10)
    p2.font.color.rgb = COLOR_CYAN
    p2.space_before = Pt(2)

    # Embed 3D CPU Image inside card!
    if os.path.exists(IMG_CPU):
        pic1 = s3.shapes.add_picture(IMG_CPU, Inches(1.1), Inches(2.2), Inches(3.0), Inches(1.8))
        pic1.name = "!!img_cpu"

    # CPU bullet points in dedicated text box
    tb_cpu = s3.shapes.add_textbox(Inches(0.95), Inches(4.15), Inches(3.3), Inches(2.4))
    tf_c = tb_cpu.text_frame
    tf_c.word_wrap = True
    cpu_features = [
        "Xử lý mọi lệnh tính toán số học & so sánh logic.",
        "Đơn vị đo GHz (hàng tỷ nhịp đập mỗi giây).",
        "Gồm Khối CU, Khối ALU và các Thanh ghi siêu tốc."
    ]
    for i, feat in enumerate(cpu_features):
        p = tf_c.paragraphs[0] if i == 0 else tf_c.add_paragraph()
        p.text = f"• {feat}"
        p.font.name = FONT_BODY
        p.font.size = Pt(10)
        p.font.color.rgb = COLOR_TEXT_WHITE
        if i > 0:
            p.space_before = Pt(5)

    # Card 2: RAM
    c2_s3 = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.8), Inches(1.25), Inches(3.6), Inches(5.5))
    c2_s3.name = "!!card_ram"
    c2_s3.fill.solid()
    c2_s3.fill.fore_color.rgb = RGBColor(15, 45, 65)
    c2_s3.line.color.rgb = COLOR_CYAN
    c2_s3.line.width = Pt(1.5)

    # RAM Header Box (Top of card)
    tb_ram_hdr = s3.shapes.add_textbox(Inches(4.95), Inches(1.35), Inches(3.3), Inches(0.8))
    tf_rh = tb_ram_hdr.text_frame
    tf_rh.word_wrap = True
    p = tf_rh.paragraphs[0]
    p.text = "SPEED 02 • BỘ NHỚ TRONG (RAM)"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN
    p2 = tf_rh.add_paragraph()
    p2.text = "MẶT BÀN BẾP SIÊU TỐC"
    p2.font.name = FONT_BODY
    p2.font.size = Pt(10)
    p2.font.color.rgb = COLOR_EMERALD
    p2.space_before = Pt(2)

    # Embed 3D RAM Image inside card!
    if os.path.exists(IMG_RAM):
        pic2 = s3.shapes.add_picture(IMG_RAM, Inches(5.1), Inches(2.2), Inches(3.0), Inches(1.8))
        pic2.name = "!!img_ram"

    # RAM bullet points in dedicated text box
    tb_ram = s3.shapes.add_textbox(Inches(4.95), Inches(4.15), Inches(3.3), Inches(2.4))
    tf_r = tb_ram.text_frame
    tf_r.word_wrap = True
    ram_features = [
        "Lưu tạm dữ liệu & phần mềm CPU đang xử lý dở.",
        "Tốc độ hàng chục GB/s, nhanh gấp 50 lần ổ cứng.",
        "Khả biến (Volatile): CÚP ĐIỆN LÀ MẤT SẠCH DỮ LIỆU!"
    ]
    for i, feat in enumerate(ram_features):
        p = tf_r.paragraphs[0] if i == 0 else tf_r.add_paragraph()
        p.text = f"• {feat}"
        p.font.name = FONT_BODY
        p.font.size = Pt(10)
        p.font.color.rgb = COLOR_TEXT_WHITE
        if i > 0:
            p.space_before = Pt(5)

    # Card 3: Storage
    c3_s3 = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.8), Inches(1.25), Inches(3.6), Inches(5.5))
    c3_s3.name = "!!card_storage"
    c3_s3.fill.solid()
    c3_s3.fill.fore_color.rgb = COLOR_AMBER_DARK
    c3_s3.line.color.rgb = COLOR_AMBER
    c3_s3.line.width = Pt(1.5)

    # Storage Header Box (Top of card)
    tb_ssd_hdr = s3.shapes.add_textbox(Inches(8.95), Inches(1.35), Inches(3.3), Inches(0.8))
    tf_sh = tb_ssd_hdr.text_frame
    tf_sh.word_wrap = True
    p = tf_sh.paragraphs[0]
    p.text = "DATA 03 • Ổ CỨNG (SSD / HDD)"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER
    p2 = tf_sh.add_paragraph()
    p2.text = "KHO LƯU TRỮ VĨNH CỬU"
    p2.font.name = FONT_BODY
    p2.font.size = Pt(10)
    p2.font.color.rgb = RGBColor(253, 224, 71)
    p2.space_before = Pt(2)

    # Embed 3D SSD Image inside card!
    if os.path.exists(IMG_SSD):
        pic3 = s3.shapes.add_picture(IMG_SSD, Inches(9.1), Inches(2.2), Inches(3.0), Inches(1.8))
        pic3.name = "!!img_ssd"

    # SSD bullet points in dedicated text box
    tb_ssd = s3.shapes.add_textbox(Inches(8.95), Inches(4.15), Inches(3.3), Inches(2.4))
    tf_s = tb_ssd.text_frame
    tf_s.word_wrap = True
    ssd_features = [
        "Lưu trữ lâu dài Hệ điều hành, Ứng dụng & Game.",
        "Dung lượng khổng lồ (512GB - 2TB), giá thành tối ưu.",
        "Bất biến (Non-volatile): Tắt điện dữ liệu vẫn an toàn."
    ]
    for i, feat in enumerate(ssd_features):
        p = tf_s.paragraphs[0] if i == 0 else tf_s.add_paragraph()
        p.text = f"• {feat}"
        p.font.name = FONT_BODY
        p.font.size = Pt(10)
        p.font.color.rgb = COLOR_TEXT_WHITE
        if i > 0:
            p.space_before = Pt(5)

    # ==========================================================================
    # SLIDE 4: MORPH ZOOM 1 - ĐÀO SÂU CPU (VỚI HÌNH ẢNH 3D PHÓNG TO!)
    # ==========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4)
    add_smart_header_footer(s4, "Khám Phá Sâu: Giải Phẫu Bên Trong 'Bộ Não' CPU", "Đào Sâu Trụ Cột 1", active_step_index=2, current_slide=4)
    apply_morph_transition(s4, 1200)

    # Card CPU EXPANDS to 7.7 inches on the left
    c1_s4 = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.25), Inches(7.7), Inches(5.5))
    c1_s4.name = "!!card_cpu"
    c1_s4.fill.solid()
    c1_s4.fill.fore_color.rgb = COLOR_EMERALD_DARK
    c1_s4.line.color.rgb = COLOR_EMERALD
    c1_s4.line.width = Pt(2.5)
    tf = c1_s4.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "CORE 01 • BÊN TRONG BỘ VI XỬ LÝ (CPU - CENTRAL PROCESSING UNIT)"
    p.font.name = FONT_HEADING
    p.font.size = Pt(15.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD

    p2 = tf.add_paragraph()
    p2.text = "CPU không phải một khối đặc, mà gồm 3 bộ phận tối quan trọng phối hợp đồng bộ:"
    p2.font.name = FONT_BODY
    p2.font.size = Pt(11)
    p2.font.color.rgb = COLOR_TEXT_WHITE
    p2.space_before = Pt(4)

    cpu_deep = [
        ("1. Khối Điều Khiển (CU - Control Unit):", "Đóng vai trò 'Nhạc trưởng'. Đọc các chỉ thị lệnh từ bộ nhớ, giải mã lệnh và chỉ đạo các linh kiện khác biết phải làm gì."),
        ("2. Khối Số Học & Logic (ALU - Arithmetic Logic Unit):", "Cỗ máy tính toán thực thụ. Thực hiện các phép cộng, trừ, nhân, chia số học và các so sánh logic (Lớn hơn, Nhỏ hơn, Bằng, AND, OR, NOT)."),
        ("3. Các Thanh Ghi (Registers):", "Các ô nhớ siêu nhỏ nằm ngay trong lõi CPU. Đây là nơi lưu trữ dữ liệu tạm thời với tốc độ cao nhất trong toàn bộ hệ thống máy tính."),
        ("4. Xung nhịp đồng hồ (Clock Speed):", "Tốc độ nhịp tim của CPU. Một CPU 4.0 GHz phát ra 4 tỷ nhịp đập mỗi giây để đồng bộ hóa từng phép tính.")
    ]
    for title, desc in cpu_deep:
        p_t = tf.add_paragraph()
        p_t.text = title
        p_t.font.name = FONT_BODY
        p_t.font.size = Pt(11)
        p_t.font.bold = True
        p_t.font.color.rgb = COLOR_CYAN
        p_t.space_before = Pt(6)

        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.name = FONT_BODY
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = COLOR_TEXT_WHITE

    # Big 3D Image of CPU in Slide 4!
    if os.path.exists(IMG_CPU):
        pic_cpu_s4 = s4.shapes.add_picture(IMG_CPU, Inches(8.9), Inches(1.25), Inches(3.6), Inches(2.7))
        pic_cpu_s4.name = "!!img_cpu"

    # Bottom Thumbnail of RAM & SSD
    c_sub_s4 = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.9), Inches(4.1), Inches(3.6), Inches(2.65))
    c_sub_s4.fill.solid()
    c_sub_s4.fill.fore_color.rgb = COLOR_BG_CARD
    c_sub_s4.line.color.rgb = COLOR_BORDER_MUTED
    tf_sub = c_sub_s4.text_frame
    tf_sub.word_wrap = True
    p = tf_sub.paragraphs[0]
    p.text = "TIẾP THEO: RAM & Ổ CỨNG"
    p.font.name = FONT_HEADING
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN
    p2 = tf_sub.add_paragraph()
    p2.text = "CPU dù mạnh đến đâu cũng không thể làm việc một mình. Nó cần một 'bàn làm việc' tốc độ tương xứng để không bị nghẽn cổ chai (bottleneck)!"
    p2.font.name = FONT_BODY
    p2.font.size = Pt(10)
    p2.font.color.rgb = COLOR_TEXT_MUTED
    p2.space_before = Pt(6)
    p3 = tf_sub.add_paragraph()
    p3.text = "➔ Bấm để khám phá RAM ở Slide tiếp theo!"
    p3.font.name = FONT_BODY
    p3.font.size = Pt(10)
    p3.font.bold = True
    p3.font.color.rgb = COLOR_EMERALD
    p3.space_before = Pt(8)

    # ==========================================================================
    # SLIDE 5: MORPH GLIDE 2 - ĐÀO SÂU RAM (VỚI HÌNH ẢNH 3D DDR5!)
    # ==========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5)
    add_smart_header_footer(s5, "Khám Phá Sâu: Giải Mã Bí Ẩn 'Bộ Nhớ Tạm' RAM", "Đào Sâu Trụ Cột 2", active_step_index=2, current_slide=5)
    apply_morph_transition(s5, 1200)

    # Big 3D RAM Image on the Left!
    if os.path.exists(IMG_RAM):
        pic_ram_s5 = s5.shapes.add_picture(IMG_RAM, Inches(0.8), Inches(1.25), Inches(3.6), Inches(2.7))
        pic_ram_s5.name = "!!img_ram"

    # CPU recap card under picture
    c_recap_s5 = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.1), Inches(3.6), Inches(2.65))
    c_recap_s5.fill.solid()
    c_recap_s5.fill.fore_color.rgb = COLOR_BG_CARD
    c_recap_s5.line.color.rgb = COLOR_BORDER_MUTED
    tf_rec = c_recap_s5.text_frame
    tf_rec.word_wrap = True
    p = tf_rec.paragraphs[0]
    p.text = "✔ BỘ NÃO CPU ĐÃ SẴN SÀNG"
    p.font.name = FONT_HEADING
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p2 = tf_rec.add_paragraph()
    p2.text = "CPU tính toán cực nhanh, nhưng nếu không có RAM tiếp tế dữ liệu thì CPU sẽ phải ngồi 'chờ' không việc làm."
    p2.font.name = FONT_BODY
    p2.font.size = Pt(10)
    p2.font.color.rgb = COLOR_TEXT_MUTED
    p2.space_before = Pt(6)

    # RAM EXPANDS to 7.7 inches on the right!
    c2_s5 = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.8), Inches(1.25), Inches(7.7), Inches(5.5))
    c2_s5.name = "!!card_ram"
    c2_s5.fill.solid()
    c2_s5.fill.fore_color.rgb = RGBColor(15, 45, 65)
    c2_s5.line.color.rgb = COLOR_CYAN
    c2_s5.line.width = Pt(2.5)
    tf = c2_s5.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "SPEED 02 • BỘ NHỚ TRUY CẬP NGẪU NHIÊN (RAM)"
    p.font.name = FONT_HEADING
    p.font.size = Pt(15.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN

    ram_deep = [
        ("1. Khái niệm 'Truy cập ngẫu nhiên':", "CPU có thể đọc hoặc ghi dữ liệu vào bất kỳ ô nhớ nào trong RAM với tốc độ như nhau, không cần phải tua tuần tự như băng từ ngày xưa."),
        ("2. Đặc tính KHẢ BIẾN (Volatile) — QUY TẮC SỐNG CÒN:", "RAM chỉ duy trì được dữ liệu khi có dòng điện nuôi liên tục. Ngay khi bạn tắt máy hoặc mất điện đột ngột, toàn bộ các hạt điện tích trong tụ điện của RAM biến mất hoàn toàn!"),
        ("3. Tốc độ ánh sáng:", "RAM giao tiếp trực tiếp với CPU qua Bus hệ thống với băng thông 30.000 – 60.000 MB/s (DDR4 / DDR5), nhanh gấp hơn 50 lần một chiếc ổ cứng HDD cơ bản."),
        ("4. Hiện tượng máy tính bị 'Tràn RAM':", "Khi bạn mở quá nhiều tab trình duyệt hoặc render video mà RAM hết chỗ, máy tính buộc phải dùng một phần ổ cứng làm RAM ảo (Virtual Memory), khiến máy giật lag nghiêm trọng!")
    ]
    for title, desc in ram_deep:
        p_t = tf.add_paragraph()
        p_t.text = title
        p_t.font.name = FONT_BODY
        p_t.font.size = Pt(11)
        p_t.font.bold = True
        p_t.font.color.rgb = COLOR_EMERALD
        p_t.space_before = Pt(6)

        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.name = FONT_BODY
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = COLOR_TEXT_WHITE

    # ==========================================================================
    # SLIDE 6: MORPH GLIDE 3 - ĐÀO SÂU Ổ CỨNG (VỚI HÌNH ẢNH 3D SSD M.2!)
    # ==========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6)
    add_smart_header_footer(s6, "Khám Phá Sâu: So Sánh Ổ Cứng SSD Thể Rắn & HDD Cơ Học", "Đào Sâu Trụ Cột 3", active_step_index=2, current_slide=6)
    apply_morph_transition(s6, 1200)

    # Big 3D SSD Image on the Left!
    if os.path.exists(IMG_SSD):
        pic_ssd_s6 = s6.shapes.add_picture(IMG_SSD, Inches(0.8), Inches(1.25), Inches(3.6), Inches(2.7))
        pic_ssd_s6.name = "!!img_ssd"

    # SSD Tip Card under picture
    c_tip_s6 = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.1), Inches(3.6), Inches(2.65))
    c_tip_s6.fill.solid()
    c_tip_s6.fill.fore_color.rgb = COLOR_BG_CARD
    c_tip_s6.line.color.rgb = COLOR_BORDER_MUTED
    tf_tip = c_tip_s6.text_frame
    tf_tip.word_wrap = True
    p = tf_tip.paragraphs[0]
    p.text = "⚡ TỐC ĐỘ ĐỌC GHI KỶ LỤC"
    p.font.name = FONT_HEADING
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER
    p2 = tf_tip.add_paragraph()
    p2.text = "Ổ SSD NVMe PCIe Gen 4 có tốc độ đạt 7000 MB/s! Khởi động máy chỉ 5 giây và tải ứng dụng nặng trong chớp mắt."
    p2.font.name = FONT_BODY
    p2.font.size = Pt(10)
    p2.font.color.rgb = COLOR_TEXT_MUTED
    p2.space_before = Pt(6)

    # Storage EXPANDS to 7.7 inches on the right!
    c3_s6 = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.8), Inches(1.25), Inches(7.7), Inches(5.5))
    c3_s6.name = "!!card_storage"
    c3_s6.fill.solid()
    c3_s6.fill.fore_color.rgb = COLOR_AMBER_DARK
    c3_s6.line.color.rgb = COLOR_AMBER
    c3_s6.line.width = Pt(2.5)
    tf = c3_s6.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "DATA 03 • CUỘC CÁCH MẠNG LƯU TRỮ: SSD THỂ RẮN vs HDD"
    p.font.name = FONT_HEADING
    p.font.size = Pt(15.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER

    ssd_deep = [
        ("1. HDD (Hard Disk Drive) — Công nghệ đĩa từ cơ học:", "• Hoạt động bằng đĩa kim loại quay với tốc độ 5400 - 7200 vòng/phút kèm kim đọc cơ học.\n• Điểm yếu chí mạng: Rất dễ sốc, hỏng hóc khi bị va đập, tốc độ đọc ghi khiêm tốn (80 - 150 MB/s)."),
        ("2. SSD (Solid State Drive) — Kỷ nguyên chip nhớ Flash:", "• Hoàn toàn không có bộ phận chuyển động cơ học nào! Lưu dữ liệu trong các chip nhớ điện tử.\n• Tốc độ siêu việt: SSD NVMe PCIe Gen 4 có tốc độ 3.500 – 7.000 MB/s (nhanh gấp 50 lần HDD!).\n• Khởi động Windows chỉ mất 5 giây, tải màn chơi game tức thì, chống rơi rớt tuyệt đối."),
        ("3. Lời khuyên công nghệ cho học sinh:", "Năm 2026, tuyệt đối KHÔNG cài đặt Hệ điều hành lên ổ cứng HDD. Luôn ưu tiên chọn máy tính chạy ổ SSD làm ổ chính!")
    ]
    for title, desc in ssd_deep:
        p_t = tf.add_paragraph()
        p_t.text = title
        p_t.font.name = FONT_BODY
        p_t.font.size = Pt(11)
        p_t.font.bold = True
        p_t.font.color.rgb = RGBColor(253, 224, 71)
        p_t.space_before = Pt(6)

        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.name = FONT_BODY
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = COLOR_TEXT_WHITE

    # ==========================================================================
    # SLIDE 7: MORPH DATA FLOW - VÒNG TUẦN HOÀN DỮ LIỆU KHI CHẠY ỨNG DỤNG
    # ==========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7)
    add_smart_header_footer(s7, "Mô Phỏng: Dòng Chảy Dữ Liệu Khi Bạn Nháy Kép Chuột Mở Game", "Khám Phá Cơ Chế Phối Hợp", active_step_index=2, current_slide=7)
    apply_morph_transition(s7, 1200)

    # 3 Cards line up horizontally in pipeline order: SSD -> RAM -> CPU
    c3_s7 = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.35), Inches(3.6), Inches(4.3))
    c3_s7.name = "!!card_storage"
    c3_s7.fill.solid()
    c3_s7.fill.fore_color.rgb = COLOR_AMBER_DARK
    c3_s7.line.color.rgb = COLOR_AMBER
    c3_s7.line.width = Pt(1.5)
    tf3 = c3_s7.text_frame
    tf3.word_wrap = True
    p = tf3.paragraphs[0]
    p.text = "BƯỚC 1: XUẤT PHÁT TỪ Ổ SSD"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER
    p = tf3.add_paragraph()
    p.text = "Khi bạn click mở Game/App:\n• Tệp tin game (.exe, hình ảnh, âm thanh) đang ngủ yên trong ổ SSD được đánh thức.\n• Hệ điều hành ra lệnh đọc dữ liệu và nạp thần tốc vào RAM."
    p.font.name = FONT_BODY
    p.font.size = Pt(10.5)
    p.font.color.rgb = COLOR_TEXT_WHITE
    p.space_before = Pt(8)

    c2_s7 = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.8), Inches(1.35), Inches(3.6), Inches(4.3))
    c2_s7.name = "!!card_ram"
    c2_s7.fill.solid()
    c2_s7.fill.fore_color.rgb = RGBColor(15, 45, 65)
    c2_s7.line.color.rgb = COLOR_CYAN
    c2_s7.line.width = Pt(1.5)
    tf2 = c2_s7.text_frame
    tf2.word_wrap = True
    p = tf2.paragraphs[0]
    p.text = "BƯỚC 2: TRUNG CHUYỂN TẠI RAM"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN
    p = tf2.add_paragraph()
    p.text = "Dữ liệu sẵn sàng trên bàn làm việc:\n• RAM giữ toàn bộ dữ liệu đang chạy để CPU có thể bốc lấy bất kỳ micro-giây nào.\n• CPU không bao giờ đọc thẳng từ SSD vì SSD quá chậm so với tốc độ của CPU!"
    p.font.name = FONT_BODY
    p.font.size = Pt(10.5)
    p.font.color.rgb = COLOR_TEXT_WHITE
    p.space_before = Pt(8)

    c1_s7 = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.8), Inches(1.35), Inches(3.6), Inches(4.3))
    c1_s7.name = "!!card_cpu"
    c1_s7.fill.solid()
    c1_s7.fill.fore_color.rgb = COLOR_EMERALD_DARK
    c1_s7.line.color.rgb = COLOR_EMERALD
    c1_s7.line.width = Pt(1.5)
    tf1 = c1_s7.text_frame
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    p.text = "BƯỚC 3: CPU XỬ LÝ & XUẤT ẢNH"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p = tf1.add_paragraph()
    p.text = "Chế biến và phản hồi tức thì:\n• CPU lấy chỉ thị từ RAM, tính toán vật lý, tọa độ nhân vật rồi chuyển sang GPU xuất ra Màn hình.\n• Khi bạn bấm [Ctrl + S], dữ liệu từ RAM được ghi ngược lại vào SSD!"
    p.font.name = FONT_BODY
    p.font.size = Pt(10.5)
    p.font.color.rgb = COLOR_TEXT_WHITE
    p.space_before = Pt(8)

    # Bottom Pipeline summary banner
    pipe_box = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.85), Inches(11.7), Inches(1.0))
    pipe_box.fill.solid()
    pipe_box.fill.fore_color.rgb = COLOR_BG_CARD
    pipe_box.line.color.rgb = COLOR_BORDER_MUTED
    tf = pipe_box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = "DÒNG CHẢY TUẦN HOÀN: [SSD Lưu Trữ Lâu Dài] ➔ [RAM Sẵn Sàng Xử Lý] ➔ [CPU Tính Toán] ➔ [Ctrl+S Ghi Về SSD]"
    p.font.name = FONT_HEADING
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD

    # ==========================================================================
    # SLIDE 8: HOẠT ĐỘNG 3 - THỬ THÁCH ĐẤU TRÍ (CÓ ẢNH CHÚ MÈO RÚT DÂY ĐIỆN!)
    # ==========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8)
    add_smart_header_footer(s8, "Thử Thách: Cứu Nguy Cho Nam Trước Tai Nạn Mất Điện!", "Luyện Tập & Đấu Trí Tình Huống", active_step_index=3, current_slide=8)
    apply_morph_transition(s8, 1200)

    # Scenario Card with cute illustration
    scen_card = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.25), Inches(8.3), Inches(1.6))
    scen_card.fill.solid()
    scen_card.fill.fore_color.rgb = RGBColor(40, 24, 24)
    scen_card.line.color.rgb = COLOR_ROSE
    scen_card.line.width = Pt(1.5)
    tf = scen_card.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "⚡ TÌNH HUỐNG THỰC TẾ KHẨN CẤP:"
    p.font.name = FONT_HEADING
    p.font.size = Pt(12.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_ROSE
    p2 = tf.add_paragraph()
    p2.text = "\"Bạn Nam đang thức trắng đêm làm bài thuyết trình Tin học suốt 3 tiếng nhưng CHƯA TỪNG BẤM LƯU (SAVE). Đột nhiên chú mèo cưng chạy qua làm tuột phích cắm điện máy tính bàn! Theo em, số phận bài làm của Nam sẽ ra sao và dữ liệu đang nằm ở đâu?\""
    p2.font.name = FONT_HEADING
    p2.font.size = Pt(12.5)
    p2.font.color.rgb = COLOR_TEXT_WHITE
    p2.space_before = Pt(3)

    # Cat Unplugging Image on top-right!
    if os.path.exists(IMG_CAT):
        pic_cat = s8.shapes.add_picture(IMG_CAT, Inches(9.3), Inches(1.25), Inches(3.2), Inches(3.2))
        pic_cat.name = "!!img_cat"

    # 3 Choice Cards side by side
    ch_a = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(3.0), Inches(2.7), Inches(3.8))
    ch_a.name = "!!quiz_card_a"
    ch_a.fill.solid()
    ch_a.fill.fore_color.rgb = COLOR_BG_CARD
    ch_a.line.color.rgb = COLOR_BORDER_MUTED
    ch_a.line.width = Pt(1.5)
    tfa = ch_a.text_frame
    tfa.word_wrap = True
    p = tfa.paragraphs[0]
    p.text = "PHƯƠNG ÁN [ A ]"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p = tfa.add_paragraph()
    p.text = "MẤT SẠCH TOÀN BỘ 100%!"
    p.font.name = FONT_HEADING
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_TEXT_WHITE
    p.space_before = Pt(4)
    p = tfa.add_paragraph()
    p.text = "Vì dữ liệu 3 tiếng qua chỉ nằm tạm thời trên các ô nhớ của RAM. Cắt điện đột ngột khiến RAM xả hết điện tích, dữ liệu biến mất hoàn toàn."
    p.font.name = FONT_BODY
    p.font.size = Pt(10)
    p.font.color.rgb = COLOR_TEXT_MUTED
    p.space_before = Pt(6)

    ch_b = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(3.6), Inches(3.0), Inches(2.7), Inches(3.8))
    ch_b.name = "!!quiz_card_b"
    ch_b.fill.solid()
    ch_b.fill.fore_color.rgb = COLOR_BG_CARD
    ch_b.line.color.rgb = COLOR_BORDER_MUTED
    ch_b.line.width = Pt(1.5)
    tfb = ch_b.text_frame
    tfb.word_wrap = True
    p = tfb.paragraphs[0]
    p.text = "PHƯƠNG ÁN [ B ]"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER
    p = tfb.add_paragraph()
    p.text = "CÒN NGUYÊN TRONG CPU"
    p.font.name = FONT_HEADING
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_TEXT_WHITE
    p.space_before = Pt(4)
    p = tfb.add_paragraph()
    p.text = "Vì CPU là 'bộ não' thông minh, nó đã tự động ghi nhớ toàn bộ từng ký tự Nam gõ vào các thanh ghi của nó và giữ lại mãi mãi."
    p.font.name = FONT_BODY
    p.font.size = Pt(10)
    p.font.color.rgb = COLOR_TEXT_MUTED
    p.space_before = Pt(6)

    ch_c = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.4), Inches(3.0), Inches(2.7), Inches(3.8))
    ch_c.name = "!!quiz_card_c"
    ch_c.fill.solid()
    ch_c.fill.fore_color.rgb = COLOR_BG_CARD
    ch_c.line.color.rgb = COLOR_BORDER_MUTED
    ch_c.line.width = Pt(1.5)
    tfc = ch_c.text_frame
    tfc.word_wrap = True
    p = tfc.paragraphs[0]
    p.text = "PHƯƠNG ÁN [ C ]"
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_ROSE
    p = tfc.add_paragraph()
    p.text = "TỰ LƯU VÀO Ổ CỨNG SSD"
    p.font.name = FONT_HEADING
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_TEXT_WHITE
    p.space_before = Pt(4)
    p = tfc.add_paragraph()
    p.text = "Mỗi khi Nam gõ phím, ổ cứng SSD đã âm thầm tự động lưu từng chữ vào đĩa flash mà Nam không cần phải bấm bất kỳ phím nào."
    p.font.name = FONT_BODY
    p.font.size = Pt(10)
    p.font.color.rgb = COLOR_TEXT_MUTED
    p.space_before = Pt(6)

    # Cat Reaction card below cat picture
    c_cat_react = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.3), Inches(4.6), Inches(3.2), Inches(2.2))
    c_cat_react.fill.solid()
    c_cat_react.fill.fore_color.rgb = COLOR_BG_CARD
    c_cat_react.line.color.rgb = COLOR_BORDER_MUTED
    tf_cr = c_cat_react.text_frame
    tf_cr.word_wrap = True
    p = tf_cr.paragraphs[0]
    p.text = "🐾 TAI NẠN BẤT NGỜ!"
    p.font.name = FONT_HEADING
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = COLOR_ROSE
    p2 = tf_cr.add_paragraph()
    p2.text = "Liệu Nam có bảo toàn được công sức 3 tiếng của mình không? Hãy cùng xem giải đáp ở Slide tiếp theo!"
    p2.font.name = FONT_BODY
    p2.font.size = Pt(10)
    p2.font.color.rgb = COLOR_TEXT_MUTED
    p2.space_before = Pt(4)

    # ==========================================================================
    # SLIDE 9: MORPH REVEAL - GIẢI ĐÁP & TỎA SÁNG ĐÁP ÁN ĐÚNG
    # ==========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9)
    add_smart_header_footer(s9, "Giải Đáp: Vinh Danh Phương Án Chính Xác & Bài Học Xương Máu", "Luyện Tập & Củng Cố Kiến Thức", active_step_index=3, current_slide=9)
    apply_morph_transition(s9, 1200)

    # Choice A EXPANDS and GLOWS with victory Emerald color!
    ch_a_s9 = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.25), Inches(7.6), Inches(5.5))
    ch_a_s9.name = "!!quiz_card_a"
    ch_a_s9.fill.solid()
    ch_a_s9.fill.fore_color.rgb = COLOR_EMERALD_DARK
    ch_a_s9.line.color.rgb = COLOR_EMERALD
    ch_a_s9.line.width = Pt(3)
    tfa = ch_a_s9.text_frame
    tfa.word_wrap = True
    p = tfa.paragraphs[0]
    p.text = "CHÍNH XÁC 100%: PHƯƠNG ÁN [ A ]"
    p.font.name = FONT_HEADING
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD

    p2 = tfa.add_paragraph()
    p2.text = "BÀI LÀM CỦA NAM ĐÃ BỊ MẤT SẠCH HOÀN TOÀN!"
    p2.font.name = FONT_HEADING
    p2.font.size = Pt(13.5)
    p2.font.bold = True
    p2.font.color.rgb = RGBColor(253, 224, 71)
    p2.space_before = Pt(4)

    ans_explanations = [
        ("Bản chất kỹ thuật:", "Suốt 3 tiếng làm bài, toàn bộ slide và nội dung Nam soạn thảo chỉ tồn tại trên các transistor của RAM dưới dạng các electron tích điện. RAM là bộ nhớ khả biến (Volatile Memory)."),
        ("Khoảnh khắc định mệnh:", "Khi mèo làm tuột dây điện, máy tính mất nguồn lập tức. Tụ điện xả hết điện tích trong 0.0001 giây ➔ Toàn bộ bài làm biến mất không để lại dấu vết!"),
        ("Tại sao không có trong SSD?:", "Ổ cứng SSD chỉ nhận dữ liệu khi bạn ra lệnh GHI (Save / Ctrl + S). Nếu chưa bấm Save, ổ SSD chưa hề nhận được lệnh copy dữ liệu từ RAM sang."),
        ("Quy tắc vàng của Dân Công Nghệ:", "Hãy tạo phản xạ không điều kiện: Cứ gõ được 2-3 câu là bấm [Ctrl + S], hoặc bật tính năng AutoSave / Cloud Sync (OneDrive, Google Drive)!")
    ]
    for title, desc in ans_explanations:
        p_t = tfa.add_paragraph()
        p_t.text = f"✔ {title}"
        p_t.font.name = FONT_BODY
        p_t.font.size = Pt(11)
        p_t.font.bold = True
        p_t.font.color.rgb = COLOR_CYAN
        p_t.space_before = Pt(6)

        p_d = tfa.add_paragraph()
        p_d.text = desc
        p_d.font.name = FONT_BODY
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = COLOR_TEXT_WHITE

    # Cat image on slide 9 (Named !!img_cat so it glides/morphs smoothly!)
    if os.path.exists(IMG_CAT):
        pic_cat_s9 = s9.shapes.add_picture(IMG_CAT, Inches(8.8), Inches(1.25), Inches(3.7), Inches(2.6))
        pic_cat_s9.name = "!!img_cat"

    # Muted Wrong Choices box
    wrong_box = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.8), Inches(4.0), Inches(3.7), Inches(2.75))
    wrong_box.fill.solid()
    wrong_box.fill.fore_color.rgb = RGBColor(25, 25, 35)
    wrong_box.line.color.rgb = RGBColor(60, 60, 80)
    wrong_box.line.width = Pt(1)
    tfw = wrong_box.text_frame
    tfw.word_wrap = True
    p = tfw.paragraphs[0]
    p.text = "❌ TẠI SAO B VÀ C ĐỀU SAI?"
    p.font.name = FONT_HEADING
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = COLOR_ROSE
    p2 = tfw.add_paragraph()
    p2.text = "• Phương án B: Dung lượng thanh ghi CPU chỉ vài Kilobyte, không bao giờ dùng lưu slide thuyết trình.\n• Phương án C: Máy tính chỉ lưu vào SSD khi bạn chủ động phát lệnh Save hoặc bật Cloud AutoSave."
    p2.font.name = FONT_BODY
    p2.font.size = Pt(10)
    p2.font.color.rgb = COLOR_TEXT_DIM
    p2.space_before = Pt(4)

    # ==========================================================================
    # SLIDE 10: HOẠT ĐỘNG 4 - VẬN DỤNG & CẨM NANG CÔNG DÂN SỐ
    # ==========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10)
    add_smart_header_footer(s10, "Vận Dụng: Cẩm Nang Chọn Mua Máy Tính Học Tập Thông Minh", "Vận Dụng & Hành Trang Tương Lai", active_step_index=4, current_slide=10)
    apply_morph_transition(s10, 1200)

    # 3 Recommendation Cards for Students
    rec1 = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.25), Inches(3.6), Inches(4.2))
    rec1.fill.solid()
    rec1.fill.fore_color.rgb = COLOR_BG_CARD
    rec1.line.color.rgb = COLOR_EMERALD
    rec1.line.width = Pt(1.5)
    tf1 = rec1.text_frame
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    p.text = "💡  CHỌN CPU THẾ NÀO?"
    p.font.name = FONT_HEADING
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    tips_cpu = [
        "Tiêu chuẩn: Tối thiểu 4 nhân 8 luồng (Intel Core i5 hoặc AMD Ryzen 5 thế hệ mới).",
        "Mục đích: Đủ sức chạy mượt mà các ứng dụng học tập, lập trình Python, xử lý đồ họa cơ bản và học AI.",
        "Tránh xa: Các dòng chip quá cũ (Celeron/Pentium đời cũ) vì sẽ giật lag khi họp Zoom/Meet."
    ]
    for tip in tips_cpu:
        p = tf1.add_paragraph()
        p.text = f"• {tip}"
        p.font.name = FONT_BODY
        p.font.size = Pt(10)
        p.font.color.rgb = COLOR_TEXT_WHITE
        p.space_before = Pt(8)

    rec2 = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.8), Inches(1.25), Inches(3.6), Inches(4.2))
    rec2.fill.solid()
    rec2.fill.fore_color.rgb = COLOR_BG_CARD
    rec2.line.color.rgb = COLOR_CYAN
    rec2.line.width = Pt(1.5)
    tf2 = rec2.text_frame
    tf2.word_wrap = True
    p = tf2.paragraphs[0]
    p.text = "💡  CHỌN RAM BAO NHIÊU?"
    p.font.name = FONT_HEADING
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN
    tips_ram = [
        "Mức tối thiểu: 8GB (chỉ đủ lướt web đơn giản, mở 10 tab là bắt đầu nghẽn).",
        "Mức khuyên dùng lý tưởng: 16GB DDR4 / DDR5. Đây là tiêu chuẩn vàng để học tập đa nhiệm 5 năm không lo lỗi thời.",
        "Lưu ý: Ưu tiên chọn máy có 2 khe RAM (chạy Dual Channel) để nhân đôi băng thông truyền dữ liệu tới CPU."
    ]
    for tip in tips_ram:
        p = tf2.add_paragraph()
        p.text = f"• {tip}"
        p.font.name = FONT_BODY
        p.font.size = Pt(10)
        p.font.color.rgb = COLOR_TEXT_WHITE
        p.space_before = Pt(8)

    rec3 = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.8), Inches(1.25), Inches(3.6), Inches(4.2))
    rec3.fill.solid()
    rec3.fill.fore_color.rgb = COLOR_BG_CARD
    rec3.line.color.rgb = COLOR_AMBER
    rec3.line.width = Pt(1.5)
    tf3 = rec3.text_frame
    tf3.word_wrap = True
    p = tf3.paragraphs[0]
    p.text = "💡  CHỌN Ổ CỨNG LOẠI GÌ?"
    p.font.name = FONT_HEADING
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER
    tips_ssd = [
        "Bắt buộc 100%: Ổ cứng SSD chuẩn M.2 NVMe (tốc độ đọc ghi > 2000 MB/s).",
        "Dung lượng tối thiểu: 512GB để thoải mái cài Hệ điều hành, bộ ứng dụng Office, phần mềm lập trình và lưu tài liệu học tập.",
        "Khuyên dùng: Dùng thêm lưu trữ đám mây Google Drive / OneDrive để sao lưu tự động chống mất bài."
    ]
    for tip in tips_ssd:
        p = tf3.add_paragraph()
        p.text = f"• {tip}"
        p.font.name = FONT_BODY
        p.font.size = Pt(10)
        p.font.color.rgb = COLOR_TEXT_WHITE
        p.space_before = Pt(8)

    # Bottom Inspirational Quote & Signature Footer
    quote_card = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.65), Inches(11.7), Inches(1.25))
    quote_card.fill.solid()
    quote_card.fill.fore_color.rgb = RGBColor(6, 78, 59)
    quote_card.line.color.rgb = COLOR_EMERALD
    quote_card.line.width = Pt(1.5)
    tfq = quote_card.text_frame
    tfq.word_wrap = True
    tfq.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tfq.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = "\"Công nghệ không làm bạn trở nên thông minh hơn — chính cách bạn thấu hiểu bản chất và làm chủ công nghệ mới định hình tương lai của bạn!\""
    p.font.name = FONT_HEADING
    p.font.size = Pt(13)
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
    output_path = "D:\\GitHub\\VietTeach\\bai_giang_mau_morph_10_slide.pptx"
    prs.save(output_path)
    print(f"Successfully generated visual-enhanced 10-slide morph presentation: {output_path}")

if __name__ == "__main__":
    build_presentation()
