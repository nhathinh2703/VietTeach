# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 33: Nghề thiết kế đồ hoạ máy tính (Tin học 10 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_bai33_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 33",
        lesson_title="NGHỀ THIẾT KẾ ĐỒ HOẠ MÁY TÍNH",
        topic_title="CHỦ ĐỀ 6: HƯỚNG NGHIỆP VỚI TIN HỌC"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 1 tiết (45 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Hiểu rõ khái niệm và vai trò của nghề Thiết kế đồ hoạ máy tính (Graphic Design) trong kỷ nguyên số.",
            "Nắm vững các lĩnh vực nghề nghiệp ứng dụng đồ họa: Nhận diện thương hiệu, quảng cáo tiếp thị, giao diện người dùng (UI/UX), đồ hoạ chuyển động, game, xuất bản in ấn và kỹ xảo điện ảnh.",
            "Phân biệt các công cụ đồ họa chuyên nghiệp trả phí và mã nguồn mở miễn phí: Inkscape, GIMP, Blender, Krita, Canva (SBT 33.2).",
            "Nắm bắt các thông tin hướng nghiệp thực tế: 3 tố chất cốt lõi của nhà thiết kế, các cơ sở đào tạo đại học/cao đẳng uy tín và các khối thi tuyển sinh (H00, V00, H01... - SBT 33.3, 33.4, 33.5)."
        ],
        skills_list=[
            "Đánh giá được sở thích, năng khiếu thẩm mỹ và mức độ phù hợp của bản thân với nghề thiết kế đồ họa.",
            "Tìm kiếm và phân tích thông tin tuyển sinh, cơ hội việc làm và lộ trình phát triển nghề nghiệp trong ngành thiết kế sáng tạo.",
            "Sử dụng công cụ thiết kế cơ bản để phác thảo ý tưởng thông điệp truyền thông thị giác."
        ],
        qualities_list=[
            "Tôn trọng bản quyền tác giả và quyền sở hữu trí tuệ đối với các tác phẩm đồ họa số.",
            "Nuôi dưỡng niềm đam mê sáng tạo cái đẹp và tư duy đổi mới không ngừng."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text=(
            "Mỗi ngày khi thức dậy, chúng ta tiếp xúc với hàng trăm sản phẩm thị giác:\n\n"
            "• Logo thương hiệu trên bao bì chai sữa, bìa cuốn sách giáo khoa.\n"
            "• Giao diện ứng dụng di động Facebook, TikTok, Zalo mượt mà, trực quan.\n"
            "• Tấm banner quảng cáo rực rỡ trên đường phố, hay kỹ xảo hoạt hình 3D trong rạp chiếu phim.\n\n"
            "Tất cả những thông điệp thị giác sống động đó đều là thành quả sáng tạo của những chuyên gia Thiết kế đồ hoạ máy tính."
        ),
        question_text="Thiết kế đồ hoạ máy tính là sự kết hợp giữa hai yếu tố nào?",
        options_list=[
            "A. Chỉ là kỹ năng sử dụng thành thạo phần mềm máy tính",
            "B. Chỉ là năng khiếu hội họa vẽ tay đơn thuần",
            "C. Sự giao thoa tuyệt vời giữa Nghệ thuật thẩm mỹ và Công nghệ số",
            "D. Kỹ năng lập trình phần mềm phức tạp"
        ],
        page_num=3
    )

    # 4. Slide So sánh: Các mảng chuyên môn và Công cụ đồ họa
    engine.add_content_comparison_slide(
        title="BỨC TRANH NGHỀ THIẾT KẾ ĐỒ HOẠ MÁY TÍNH",
        left_title="1. Các chuyên ngành nghề nghiệp nổi bật",
        left_points=[
            "• Thiết kế nhận diện thương hiệu: Logo, hệ thống bảng màu, bao bì sản phẩm doanh nghiệp.",
            "• Thiết kế giao diện & trải nghiệm (UI/UX): Thiết kế giao diện app mobile, web hiện đại.",
            "• Đồ họa truyền thông & quảng cáo: Banner, poster, ấn phẩm mạng xã hội, infographic.",
            "• Đồ họa chuyển động & Hoạt hình 3D: Làm kỹ xảo điện ảnh VFX, game visual, trailer."
        ],
        right_title="2. Hệ sinh thái công cụ thiết kế phổ biến",
        right_points=[
            "• Công cụ thương mại trả phí: Bộ Adobe (Photoshop, Illustrator, After Effects), CorelDRAW.",
            "• Công cụ mã nguồn mở miễn phí (SBT 33.2): Inkscape (vector), GIMP (ảnh bitmap), Blender (3D chuyên nghiệp), Krita (vẽ minh họa).",
            "• Nền tảng thiết kế trực tuyến: Canva, Figma, Gravit Designer."
        ],
        page_num=4
    )

    # 5. Slide Code / Phân tích: 3 Tố chất & Lộ trình tuyển sinh
    engine.add_code_terminal_slide(
        title="TỐ CHẤT NHÀ THIẾT KẾ & THÔNG TIN TUYỂN SINH (SBT 33.3, 33.4, 33.5)",
        code_snippet=(
            "# BẢN ĐỒ TỐ CHẤT & TUYỂN SINH NGHỀ ĐỒ HỌA (SBT 33.3 - 33.5)\n"
            "to_chat_cot_loi = [\n"
            "    '1. Năng khiếu cảm thụ thẩm mỹ & Khả năng vẽ phác thảo',\n"
            "    '2. Làm chủ công nghệ và phần mềm đồ họa máy tính',\n"
            "    '3. Tư duy sáng tạo đổi mới & Tinh thần kiên nhẫn trau chuốt tác phẩm'\n"
            "]\n\n"
            "khoi_thi_tuyen_sinh = {\n"
            "    'Khối H': ['H00: Văn - Năng khiếu vẽ 1 - Vẽ 2', 'H01: Toán - Văn - Vẽ mỹ thuật'],\n"
            "    'Khối V': ['V00: Toán - Lý - Vẽ mỹ thuật', 'V01: Toán - Văn - Vẽ mỹ thuật'],\n"
            "    'Khối truyền thống (xét portfolio/phỏng vấn)': ['A00, A01, D01, D07']\n"
            "}\n\n"
            "cac_truong_dai_hoc_tieu_bieu = [\n"
            "    'ĐH Mỹ thuật VN', 'ĐH Kiến trúc HN / TP.HCM', 'ĐH Mỹ thuật Công nghiệp',\n"
            "    'ĐH FPT', 'Học viện BCVT', 'ĐH RMIT', 'ĐH Tôn Đức Thắng', 'ĐH Sư phạm Nghệ thuật TW'\n"
            "]"
        ),
        explanation_list=[
            "Phần mềm chỉ là công cụ: Năng khiếu thẩm mỹ và tư duy truyền thông thị giác mới là yếu tố quyết định giá trị tác phẩm.",
            "Đa dạng phương thức xét tuyển: Học sinh có thể thi các khối năng khiếu (H, V) hoặc các khối truyền thống kết hợp phỏng vấn năng lực sáng tạo.",
            "Cơ hội việc làm rộng mở: Từ các công ty truyền thông quảng cáo, studio game, đài truyền hình đến việc làm tự do (Freelancer) toàn cầu."
        ],
        output_text=(
            "=== 3 TỐ CHẤT CỐT LÕI ===\n"
            "• Thẩm mỹ & Năng khiếu vẽ | • Kỹ năng phần mềm | • Sáng tạo & Kiên nhẫn\n"
            "=== KHỐI THI: H00, H01, V00, V01, D01 ===\n"
            "=== CƠ HỘI: Graphic Designer, UI/UX Designer, 3D Animator, Art Director ==="
        ),
        page_num=5
    )

    # 6. Slide Quiz tương tác
    engine.add_quiz_slide(
        quiz_type="TRẮC NGHIỆM HƯỚNG NGHIỆP TIN HỌC",
        question_text=(
            "Trong nghề thiết kế đồ hoạ máy tính (SBT 33.5):\n"
            "Nhận định nào sau đây là ĐÚNG NHẤT về vai trò của năng khiếu vẽ và phần mềm đồ họa?"
        ),
        options_dict={
            "A": "Chỉ cần cài đặt phần mềm xịn là tự động trở thành nhà thiết kế giỏi, không cần tư duy nghệ thuật.",
            "B": "Phần mềm chỉ đóng vai trò là công cụ hỗ trợ thể hiện; năng khiếu thẩm mỹ, sự sáng tạo và cảm thụ cái đẹp đóng vai trò quyết định tạo nên sản phẩm xuất sắc.",
            "C": "Người làm đồ họa bắt buộc phải biết lập trình viết mã nguồn phần mềm.",
            "D": "Tất cả các trường đại học đều bắt buộc phải thi môn năng khiếu vẽ chì mới được xét tuyển."
        },
        correct_key="B",
        explanation=(
            "Giải thích: Phần mềm đồ hoạ (như Inkscape, Photoshop, Illustrator) là phương tiện kỹ thuật số giúp hiện thực hoá ý tưởng. "
            "Năng khiếu thẩm mỹ, mắt nhìn bố cục, phối màu hài hoà và khả năng truyền tải thông điệp bằng hình ảnh mới chính là linh hồn của tác phẩm."
        ),
        page_num=6
    )

    # 7. Slide Tổng kết
    engine.add_summary_slide(
        key_points=[
            "1. Thiết kế đồ hoạ máy tính là nghề truyền tải thông điệp bằng hình ảnh và công nghệ số.",
            "2. Lĩnh vực ứng dụng phong phú: Nhận diện thương hiệu, thiết kế web/app (UI/UX), ấn phẩm báo chí, quảng cáo và hoạt hình 3D.",
            "3. Công cụ mã nguồn mở miễn phí tuyệt vời: Inkscape, GIMP, Blender giúp học sinh tự học thiết kế ngay từ ghế nhà trường.",
            "4. Đòi hỏi 3 tố chất: Năng khiếu thẩm mỹ, kỹ năng công nghệ và tính kiên nhẫn sáng tạo."
        ],
        self_study_tasks=[
            "Cài đặt phần mềm mã nguồn mở Inkscape hoặc GIMP trên máy tính và tự vẽ một logo biểu trưng cho câu lạc bộ lớp học.",
            "Tìm hiểu đề án tuyển sinh chuyên ngành Thiết kế đồ hoạ của 1 trường đại học yêu thích.",
            "Hoàn thành các câu hỏi bài tập 33.1 đến 33.5 trong SBT Tin học 10."
        ],
        page_num=7
    )

    # 8. Slide Bài tập SBT
    engine.add_sbt_homework_slide(
        sbt_page_info="Sách bài tập Tin học 10 (KNTT) - Trang 68 (Bài 33.1 đến 33.5)",
        exercise_items=[
            "33.1: Kể tên các lĩnh vực công việc cần đến thiết kế đồ hoạ trong đời sống hiện đại.",
            "33.2: Liệt kê và đánh giá 5 phần mềm thiết kế đồ hoạ miễn phí chất lượng cao (Inkscape, GIMP, Blender, Krita, Canva).",
            "33.3: Nêu và phân tích 3 tố chất quan trọng nhất đối với người làm nghề đồ hoạ máy tính.",
            "33.4: Lập danh sách các trường đại học, cao đẳng đào tạo ngành Thiết kế đồ hoạ tiêu biểu tại 3 miền Bắc - Trung - Nam.",
            "33.5: Tìm hiểu các khối thi tuyển sinh năng khiếu vẽ mỹ thuật (khối H, khối V) và cơ hội xét tuyển ngành đồ họa."
        ],
        answer_hint_info=(
            "Toàn bộ hướng dẫn trả lời chi tiết và sổ tay hướng nghiệp đã được tích hợp "
            "trong tài liệu Kế hoạch bài dạy Word (.docx) và trang tương tác HTML (.html) của VietTeach."
        ),
        page_num=8
    )

    # Lưu bài giảng
    output_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "lessons", "lop-10"))
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "bai-33-nghe-thiet-ke-do-hoa-may-tinh.pptx")
    engine.save(output_path)
    print(f"[OK] Da tao thanh cong bai giang PowerPoint tai: {output_path}")

if __name__ == "__main__":
    create_bai33_presentation()
