import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.oxml import parse_xml
from pptx.enum.shapes import MSO_SHAPE

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

# Slide 1: 3 cards overview
s1 = prs.slides.add_slide(blank_layout)

c1 = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(2.5), Inches(3.2), Inches(3.5))
c1.name = "!!card_cpu"
c1.fill.solid()
c1.fill.fore_color.rgb = RGBColor(15, 81, 50) # Deep Emerald
c1.text = "1. CPU\nBộ xử lý trung tâm"

c2 = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(5.1), Inches(2.5), Inches(3.2), Inches(3.5))
c2.name = "!!card_ram"
c2.fill.solid()
c2.fill.fore_color.rgb = RGBColor(22, 101, 52)
c2.text = "2. RAM\nBộ nhớ trong"

c3 = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.7), Inches(2.5), Inches(3.2), Inches(3.5))
c3.name = "!!card_disk"
c3.fill.solid()
c3.fill.fore_color.rgb = RGBColor(217, 119, 6) # Amber Gold
c3.text = "3. Ổ CỨNG\nBộ nhớ ngoài"

# Slide 2: Morph focus into CPU!
s2 = prs.slides.add_slide(blank_layout)

# In slide 2, card_cpu enlarges dramatically into a main focus showcase!
c1_s2 = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(1.2), Inches(7.5), Inches(5.3))
c1_s2.name = "!!card_cpu"
c1_s2.fill.solid()
c1_s2.fill.fore_color.rgb = RGBColor(15, 81, 50)
c1_s2.text = "CHI TIẾT: BỘ XỬ LÝ TRUNG TÂM (CPU)\n\n• Đóng vai trò là 'Bộ não' của máy tính.\n• Thực hiện các phép toán số học, logic và điều khiển hệ thống.\n• Tốc độ tính bằng GHz (Gigahertz).\n• Gồm 3 thành phần chính: Khối điều khiển (CU), Khối tính toán (ALU) và Các thanh ghi (Registers)."

# Other cards shrink down to small thumbnail pills on the right side!
c2_s2 = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.0), Inches(1.5), Inches(3.3), Inches(2.2))
c2_s2.name = "!!card_ram"
c2_s2.fill.solid()
c2_s2.fill.fore_color.rgb = RGBColor(22, 101, 52)
c2_s2.text = "2. RAM\n(Xem ở slide tiếp theo)"

c3_s2 = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.0), Inches(4.3), Inches(3.3), Inches(2.2))
c3_s2.name = "!!card_disk"
c3_s2.fill.solid()
c3_s2.fill.fore_color.rgb = RGBColor(217, 119, 6)
c3_s2.text = "3. Ổ CỨNG\n(Xem ở slide tiếp theo)"

# Slide 3: Morph focus into RAM!
s3 = prs.slides.add_slide(blank_layout)

c1_s3 = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(1.5), Inches(3.3), Inches(2.2))
c1_s3.name = "!!card_cpu"
c1_s3.fill.solid()
c1_s3.fill.fore_color.rgb = RGBColor(15, 81, 50)
c1_s3.text = "1. CPU\n(Đã hoàn thành)"

c2_s3 = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.8), Inches(1.2), Inches(7.5), Inches(5.3))
c2_s3.name = "!!card_ram"
c2_s3.fill.solid()
c2_s3.fill.fore_color.rgb = RGBColor(22, 101, 52)
c2_s3.text = "CHI TIẾT: BỘ NHỚ TRONG (RAM)\n\n• Random Access Memory: Bộ nhớ truy cập ngẫu nhiên.\n• Dùng để lưu trữ tạm thời dữ liệu và chương trình đang chạy.\n• Đặc điểm cốt lõi: Dữ liệu sẽ mất sạch khi tắt nguồn điện (Volatile Memory)!\n• Dung lượng phổ biến: 8GB, 16GB, 32GB, 64GB."

c3_s3 = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(4.3), Inches(3.3), Inches(2.2))
c3_s3.name = "!!card_disk"
c3_s3.fill.solid()
c3_s3.fill.fore_color.rgb = RGBColor(217, 119, 6)
c3_s3.text = "3. Ổ CỨNG\n(Xem ở slide tiếp theo)"

def apply_morph(slide, duration_ms=1200):
    morph_xml = f"""<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006">
  <mc:Choice xmlns:p16="http://schemas.microsoft.com/office/powerpoint/2015/09/main" Requires="p16">
    <p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" spd="med" p14:dur="{duration_ms}">
      <p16:morph option="byObject"/>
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

apply_morph(s2, 1200)
apply_morph(s3, 1200)

prs.save("test_morph_demo.pptx")
print("Saved test_morph_demo.pptx successfully!")
