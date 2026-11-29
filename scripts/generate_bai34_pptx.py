# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 34: Nghề phát triển phần mềm (Tin học 10 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_bai34_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 34",
        lesson_title="NGHỀ PHÁT TRIỂN PHẦN MỀM",
        topic_title="CHỦ ĐỀ 6: HƯỚNG NGHIỆP VỚI TIN HỌC"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 1 tiết (45 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Hiểu rõ khái niệm nghề phát triển phần mềm (Software Engineering) và vòng đời phát triển phần mềm (SDLC): Khảo sát -> Phân tích -> Thiết kế -> Lập trình -> Kiểm thử -> Chuyển giao & Bảo trì.",
            "Nắm vững các vai trò chuyên môn trong dự án: Lập trình viên (Developer), Kỹ sư kiểm thử (QA/QC), Kỹ sư phân tích nghiệp vụ (Business Analyst - BA), Kiến trúc sư hệ thống (Solution Architect), Quản trị dự án (Project Manager - PM).",
            "Xác định các kiến thức nền tảng thời phổ thông cần tích lũy: Tin học (thuật toán & tư duy lập trình), Toán học (tư duy logic) và Tiếng Anh (đọc hiểu tài liệu quốc tế - SBT 34.1).",
            "Nắm bắt thông tin định hướng đại học và thị trường lao động: các khối thi A00, A01, D01, D07, các trường đại học đào tạo CNTT hàng đầu và Top 10 công ty phần mềm lớn nhất Việt Nam (SBT 34.2, 34.3, 34.4)."
        ],
        skills_list=[
            "Phân tích được yêu cầu của các vị trí việc làm trong ngành kỹ thuật phần mềm.",
            "Tự xây dựng lộ trình học tập, rèn luyện kỹ năng giải quyết vấn đề và năng lực tự học công nghệ mới.",
            "Tra cứu, so sánh các đề án tuyển sinh ngành CNTT/Kỹ thuật phần mềm của các trường đại học."
        ],
        qualities_list=[
            "Ý thức kỷ luật, tính cẩn trọng, tỉ mỉ và tinh thần làm việc nhóm (Teamwork).",
            "Đạo đức nghề nghiệp trong kỷ nguyên số: tôn trọng quyền riêng tư, an toàn bảo mật và sở hữu trí tuệ."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text=(
            "Thế giới hiện đại đang vận hành hoàn toàn trên những dòng mã phần mềm:\n\n"
            "• Từ hệ điều hành Windows, Android trên điện thoại, máy tính chúng ta dùng mỗi ngày.\n"
            "• Đến các siêu ứng dụng gọi xe, thanh toán điện tử VNPAY, mạng xã hội và thương mại điện tử.\n"
            "• Thậm chí trong chiếc ô tô điện, máy bay hay hệ thống vệ tinh định vị toàn cầu GPS.\n\n"
            "Ai là những người đứng sau hậu trường tạo nên những cỗ máy vô hình nhưng quyền năng thay đổi thế giới đó?"
        ),
        question_text="Phát triển phần mềm có phải chỉ đơn thuần là việc ngồi gõ code lập trình hay không?",
        options_list=[
            "A. Đúng, nghề phần mềm chỉ duy nhất có một công việc là gõ mã nguồn",
            "B. Không, đây là một quy trình kỹ thuật toàn diện gồm khảo sát, phân tích, thiết kế, lập trình, kiểm thử và quản lý dự án",
            "C. Chỉ cần máy tính tự động sinh mã là xong",
            "D. Không có công việc nào khác ngoài sửa lỗi"
        ],
        page_num=3
    )

    # 4. Slide So sánh: Vòng đời phần mềm & Các vị trí công việc
    engine.add_content_comparison_slide(
        title="VÒNG ĐỜI DỰ ÁN VÀ CÁC VAI TRÒ NGHỀ NGHIỆP",
        left_title="1. 6 Công đoạn phát triển phần mềm (SDLC)",
        left_points=[
            "• 1. Khảo sát & Phân tích yêu cầu: Lắng nghe bài toán của khách hàng.",
            "• 2. Thiết kế hệ thống: Thiết kế kiến trúc, cơ sở dữ liệu và giao diện.",
            "• 3. Lập trình (Coding): Hiện thực hóa thuật toán bằng ngôn ngữ mã nguồn.",
            "• 4. Kiểm thử (Testing): Tìm lỗi, kiểm tra an ninh và hiệu năng.",
            "• 5. Chuyển giao: Triển khai vận hành lên máy chủ/đám mây.",
            "• 6. Bảo trì: Nâng cấp tính năng mới và vá lỗi phát sinh."
        ],
        right_title="2. Các vai trò chuyên môn đa dạng",
        right_points=[
            "• Lập trình viên (Developer/Coder): Tỉ mỉ, kỷ luật, thành thạo thuật toán.",
            "• Kỹ sư kiểm thử (QA/QC Tester): Cẩn trọng, tư duy phản biện tìm lỗi.",
            "• Chuyên viên phân tích nghiệp vụ (BA): Cầu nối giữa khách hàng và kỹ thuật.",
            "• Quản trị dự án (PM): Kỹ năng lãnh đạo, điều phối nguồn lực và tiến độ."
        ],
        page_num=4
    )

    # 5. Slide Code Terminal: 3 Môn học cốt lõi & Tuyển sinh
    engine.add_code_terminal_slide(
        title="3 TRỤ CỘT NỀN TẢNG & LỘ TRÌNH ĐẠI HỌC (SBT 34.1, 34.2, 34.4)",
        code_snippet=(
            "# BẢN ĐỒ TRI THỨC VÀ HƯỚNG NGHIỆP KỸ SƯ PHẦN MỀM (SBT 34.1 - 34.4)\n"
            "tru_cot_hoc_tap = {\n"
            "    'Tin học': 'Nền tảng cấu trúc dữ liệu, tư duy thuật toán và lập trình',\n"
            "    'Toán học': 'Rèn luyện tư duy logic chặt chẽ, tối ưu hóa và xác suất',\n"
            "    'Tiếng Anh': 'Chìa khóa đọc hiểu tài liệu quốc tế và giao tiếp toàn cầu'\n"
            "}\n\n"
            "khoi_thi_xet_tuyen = ['A00 (Toán-Lý-Hóa)', 'A01 (Toán-Lý-Anh)', 'D01 (Toán-Văn-Anh)', 'D07 (Toán-Hóa-Anh)']\n\n"
            "top_truong_dai_hoc = [\n"
            "    'ĐH Bách khoa Hà Nội / ĐH Bách khoa TP.HCM / Đà Nẵng',\n"
            "    'ĐH Công nghệ (UET - ĐHQGHN) / ĐH CNTT (UIT - ĐHQG TP.HCM)',\n"
            "    'Học viện Kỹ thuật Quân sự / Học viện BCVT (PTIT) / ĐH FPT'\n"
            "]"
        ),
        explanation_list=[
            "Kiềng 3 chân thời phổ thông: Tin học (kỹ năng) + Toán học (tư duy logic) + Tiếng Anh (ngôn ngữ toàn cầu) là bệ phóng vững chắc nhất.",
            "Khối thi phổ biến: A00, A01, D01, D07 mở ra cánh cửa vào các trường đại học công nghệ hàng đầu.",
            "Thị trường việc làm sôi động: Việt Nam là trung tâm phát triển phần mềm hàng đầu khu vực với hàng ngàn cơ hội việc làm toàn cầu."
        ],
        output_text=(
            "=== 3 TRỤ CỘT: Tin học - Toán học - Tiếng Anh ===\n"
            "=== KHỐI THI: A00, A01, D01, D07 ===\n"
            "=== DOANH NGHIỆP: Viettel, FPT, VNPT, VNG, MISA, VNPAY, TMA, KMS ==="
        ),
        page_num=5
    )

    # 6. Slide Quiz tương tác
    engine.add_quiz_slide(
        quiz_type="TRẮC NGHIỆM HƯỚNG NGHIỆP PHẦN MỀM",
        question_text=(
            "Trong quy trình phát triển phần mềm chuyên nghiệp (SBT 34.1):\n"
            "Tại sao năng lực Tiếng Anh lại được coi là một trong những yếu tố sống còn đối với một kỹ sư phần mềm?"
        ),
        options_dict={
            "A": "Vì tất cả các ngôn ngữ lập trình đều được thiết kế trên hệ ký tự tiếng Anh, và 95% tài liệu kỹ thuật, thư viện, diễn đàn gỡ lỗi toàn cầu đều viết bằng tiếng Anh.",
            "B": "Vì lập trình viên chỉ làm việc với khách hàng người nước ngoài.",
            "C": "Vì máy tính không cho phép gõ tiếng Việt có dấu.",
            "D": "Vì tiếng Anh giúp chương trình chạy với tốc độ nhanh hơn."
        },
        correct_key="A",
        explanation=(
            "Giải thích: Trong thế giới công nghệ thay đổi từng ngày, toàn bộ tài liệu chuyên ngành, thư viện mã nguồn mở, "
            "chuẩn kiến trúc và cộng đồng kỹ sư thế giới (như Stack Overflow, GitHub) đều sử dụng tiếng Anh làm ngôn ngữ chính. "
            "Khả năng đọc hiểu tiếng Anh tốt giúp kỹ sư tự học và cập nhật công nghệ mới liên tục."
        ),
        page_num=6
    )

    # 7. Slide Tổng kết
    engine.add_summary_slide(
        key_points=[
            "1. Phát triển phần mềm là công việc kỹ thuật cao, có nhu cầu xã hội cực lớn và không ngừng tăng trưởng.",
            "2. Đa dạng vị trí nghề nghiệp: Lập trình viên (Dev), Kiểm thử viên (Tester), Phân tích nghiệp vụ (BA) và Quản trị dự án (PM).",
            "3. Chuẩn bị vững chắc từ phổ thông: Học tốt Tin học (thuật toán), Toán học (tư duy logic) và Tiếng Anh (tra cứu quốc tế).",
            "4. Hoàn thành 100% chương trình Tin học 10 Kết nối tri thức với cuộc sống!"
        ],
        self_study_tasks=[
            "Tìm hiểu quy trình phát triển phần mềm Agile/Scrum đang được áp dụng tại các công ty CNTT hiện nay.",
            "Tra cứu điểm chuẩn và chỉ tiêu tuyển sinh ngành Kỹ thuật phần mềm của một trường đại học mục tiêu.",
            "Hoàn thành các bài tập 34.1 đến 34.4 trong SBT Tin học 10."
        ],
        page_num=7
    )

    # 8. Slide Bài tập SBT
    engine.add_sbt_homework_slide(
        sbt_page_info="Sách bài tập Tin học 10 (KNTT) - Trang 69 (Bài 34.1 đến 34.4)",
        exercise_items=[
            "34.1: Phân tích vai trò của các môn Tin học, Toán học và Tiếng Anh ở bậc phổ thông đối với nghề phần mềm.",
            "34.2: Khảo sát thông tin về các khối thi tuyển sinh đại học ngành Công nghệ phần mềm (A00, A01, D01, D07).",
            "34.3: Tìm hiểu danh sách 10 công ty phần mềm lớn nhất tại Việt Nam (Viettel, FPT, VNPT, VNG, MISA, VNPAY...).",
            "34.4: Lập danh sách các trường đại học tiêu biểu đào tạo ngành Kỹ thuật phần mềm và Công nghệ thông tin."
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
    output_path = os.path.join(output_dir, "bai-34-nghe-phat-trien-phan-mem.pptx")
    engine.save(output_path)
    print(f"[OK] Da tao thanh cong bai giang PowerPoint tai: {output_path}")

if __name__ == "__main__":
    create_bai34_presentation()
