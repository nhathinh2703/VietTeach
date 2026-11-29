# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 19: Câu lệnh rẽ nhánh if (Tin học 10 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_bai19_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 19",
        lesson_title="CÂU LỆNH RẼ NHÁNH IF",
        topic_title="CHỦ ĐỀ 5: GIẢI QUYẾT VẤN ĐỀ VỚI SỰ TRỢ GIÚP CỦA MÁY TÍNH (PYTHON)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Hiểu khái niệm biểu thức lôgic (chỉ nhận giá trị True hoặc False).",
            "Nắm vững các phép toán so sánh (==, !=, <, <=, >, >=) và toán tử lôgic (and, or, not).",
            "Hiểu cú pháp và cơ chế hoạt động của câu lệnh điều kiện if dạng thiếu và if - else dạng đủ.",
            "Nắm vững quy tắc thụt lề (Indentation) bắt buộc để xác định khối lệnh trong Python."
        ],
        skills_list=[
            "Viết đúng cú pháp biểu thức điều kiện và câu lệnh rẽ nhánh trong Python.",
            "Lập trình giải quyết các bài toán rẽ nhánh thực tế (chẵn/lẻ, năm nhuận, phân loại BMI, tiền cam).",
            "Biết cách sử dụng các câu lệnh if lồng nhau (nested if) khi giải phương trình bậc nhất và bậc hai."
        ],
        qualities_list=[
            "Rèn luyện tư duy logic chặt chẽ, biết bao quát mọi trường hợp điều kiện có thể xảy ra.",
            "Cẩn thận, tỉ mỉ khi thụt lề câu lệnh và kiểm tra điều kiện."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text=(
            "Trong đời sống, ta thường đưa ra quyết định dựa trên điều kiện thực tế:\n\n"
            "• 'NẾU trời mưa THÌ mang áo mưa, NGƯỢC LẠI THÌ đi bình thường.'\n"
            "• 'NẾU điểm tổng kết >= 8.0 THÌ xếp loại Giỏi, NGƯỢC LẠI THÌ xếp loại Khá.'\n\n"
            "Các chương trình ở Bài 16-18 chỉ chạy tuần tự từ trên xuống dưới. Làm thế nào để máy tính biết 'lựa chọn' hành động tùy theo dữ liệu thực tế?"
        ),
        question_text="Trong lập trình, cấu trúc điều khiển nào giúp chương trình thực hiện các thao tác khác nhau tùy thuộc vào điều kiện?",
        options_list=[
            "A. Cấu trúc lặp tuần hoàn",
            "B. Cấu trúc rẽ nhánh (Câu lệnh điều kiện IF)",
            "C. Cấu trúc chương trình con",
            "D. Cấu trúc rẽ nhánh SWITCH cố định"
        ],
        page_num=3
    )

    # 4. Slide Khám phá 1: Biểu thức logic và các toán tử
    engine.add_content_comparison_slide(
        title="1. BIỂU THỨC LÔGIC VÀ CÁC PHÉP TOÁN SO SÁNH",
        left_title="⚖️ PHÉP TOÁN SO SÁNH (RELATIONAL)",
        left_points=[
            "Biểu thức lôgic chỉ nhận 1 trong 2 giá trị: True (Đúng) hoặc False (Sai).",
            "== : So sánh bằng (Lưu ý: 2 dấu bằng, khác với = là phép gán).",
            "!= : So sánh khác nhau (không bằng).",
            "< , <= : Nhỏ hơn, Nhỏ hơn hoặc bằng.",
            "> , >= : Lớn hơn, Lớn hơn hoặc bằng.",
            "Ví dụ: 15 > 4 ➔ True; 10 == 20 ➔ False."
        ],
        right_title="🔗 TOÁN TỬ LÔGIC KẾT HỢP (BOOLEAN)",
        right_points=[
            "and: Đúng khi CẢ HAI điều kiện cùng đúng.",
            "Ví dụ: (x > 0) and (x < 100) kiểm tra x thuộc (0; 100).",
            "or: Đúng khi ÍT NHẤT MỘT điều kiện đúng.",
            "Ví dụ: (x < 0) or (x > 100) kiểm tra x nằm ngoài đoạn.",
            "not: Phủ định giá trị chân lí (not True ➔ False).",
            "Ví dụ: not (x == 0) tương đương x != 0."
        ],
        page_num=4
    )

    # 5. Slide Khám phá 2: Câu lệnh if dạng thiếu
    engine.add_code_terminal_slide(
        title="2. CÂU LỆNH ĐIỀU KIỆN IF DẠNG THIẾU",
        code_snippet=(
            "# Cú pháp if dạng thiếu:\n"
            "# if <điều kiện>:\n"
            "#     <khối lệnh>\n\n"
            "diem = float(input('Nhập điểm tổng kết: '))\n"
            "if diem >= 8.0:\n"
            "    print('Chúc mừng bạn đạt học sinh Giỏi!')\n"
            "print('Chương trình hoàn thành.')"
        ),
        explanation_list=[
            "Từ khóa 'if' viết thường, cuối dòng điều kiện BẮT BUỘC có dấu hai chấm (:).",
            "Khối lệnh bên trong BẮT BUỘC thụt lề (chuẩn Python là lùi vào 4 dấu cách).",
            "Nếu <điều kiện> là True ➔ thực hiện khối lệnh thụt lề.",
            "Nếu <điều kiện> là False ➔ bỏ qua khối lệnh thụt lề, chuyển sang lệnh tiếp theo."
        ],
        output_text="Nhap diem tong ket: 8.5\nChuc mung ban dat hoc sinh Gioi!\nChuong trinh hoan thanh.",
        page_num=5
    )

    # 6. Slide Khám phá 3: Câu lệnh if-else dạng đủ
    engine.add_code_terminal_slide(
        title="3. CÂU LỆNH ĐIỀU KIỆN IF - ELSE DẠNG ĐỦ",
        code_snippet=(
            "# Cú pháp if - else dạng đủ:\n"
            "# if <điều kiện>:\n"
            "#     <khối lệnh 1>\n"
            "# else:\n"
            "#     <khối lệnh 2>\n\n"
            "n = int(input('Nhập số nguyên n: '))\n"
            "if n % 2 == 0:\n"
            "    print(n, 'là số chẵn')\n"
            "else:\n"
            "    print(n, 'là số lẻ')"
        ),
        explanation_list=[
            "Cả hai dòng 'if <điều kiện>:' và 'else:' đều kết thúc bằng dấu hai chấm (:).",
            "Từ khóa 'else' viết cùng lề thẳng hàng dọc với từ khóa 'if'.",
            "Số chẵn là số chia cho 2 có số dư bằng 0 (n % 2 == 0).",
            "Máy tính chỉ chọn thực hiện DUY NHẤT một trong hai khối lệnh."
        ],
        output_text="Nhap so nguyen n: 17\n17 la so le",
        page_num=6
    )

    # 7. Slide Khám phá 4: Lỗi thường gặp và câu lệnh lồng nhau
    engine.add_content_comparison_slide(
        title="4. CẢNH BÁO BẪY CÚ PHÁP VÀ KỸ THUẬT LỒNG NHAU",
        left_title="⚠️ 3 LỖI THƯỜNG GẶP NHẤT Ở HỌC SINH",
        left_points=[
            "1. Quên dấu hai chấm (:) ở cuối dòng if hoặc else.\n➔ Báo lỗi: SyntaxError: expected ':'.",
            "2. Nhầm dấu gán (=) thay vì so sánh bằng (==).\n➔ Viết 'if a = 5:' sẽ báo lỗi SyntaxError.",
            "3. Lỗi thụt lề (IndentationError):\nKhông thụt lề khối lệnh hoặc thụt lề các dòng không đều nhau."
        ],
        right_title="🪜 CÂU LỆNH IF LỒNG NHAU (NESTED IF)",
        right_points=[
            "Bên trong khối lệnh của if hoặc else lại có thể chứa một câu lệnh if khác.",
            "Giúp giải quyết các bài toán phân nhánh đa tầng (nhiều trường hợp loại trừ).",
            "Ví dụ giải phương trình ax + b = c (SBT 19.10):\n• Nếu a != 0: nghiệm duy nhất x = (c - b) / a.\n• Ngược lại: nếu c - b == 0 thì vô số nghiệm, khác 0 thì vô nghiệm."
        ],
        page_num=7
    )

    # 8. Slide Thực hành 1: Bài toán kiểm tra năm nhuận (SBT 19.6)
    engine.add_code_terminal_slide(
        title="5. THỰC HÀNH: KIỂM TRA NĂM NHUẬN (SBT 19.6)",
        code_snippet=(
            "# Quy tắc năm nhuận dương lịch:\n"
            "# 1. Chia hết cho 400 (m % 400 == 0)\n"
            "# 2. HOẶC (chia hết cho 4 NHƯNG không chia hết cho 100)\n\n"
            "m = int(input('Nhập năm dương lịch m: '))\n"
            "if (m % 400 == 0) or ((m % 4 == 0) and (m % 100 != 0)):\n"
            "    print('Năm', m, 'là năm nhuận')\n"
            "else:\n"
            "    print('Năm', m, 'không phải là năm nhuận')"
        ),
        explanation_list=[
            "Toán tử 'or' kết nối 2 nhóm điều kiện lớn.",
            "Toán tử 'and' kết hợp 2 điều kiện bắt buộc đồng thời.",
            "Năm 2000, 2024: Là năm nhuận (thoả mãn điều kiện).",
            "Năm 1900: Không phải năm nhuận (chia hết cho 100 nhưng không chia hết cho 400)."
        ],
        output_text="Nhap nam duong lich m: 2024\nNam 2024 la nam nhuan",
        page_num=8
    )

    # 9. Slide Câu hỏi tương tác 1: Nhận biết cú pháp
    engine.add_quiz_slide(
        quiz_type="CÂU HỎI TƯƠNG TÁC 1: CÚ PHÁP CÂU LỆNH IF",
        question_text="Trong các câu lệnh sau, câu lệnh nào viết ĐÚNG cú pháp trong Python?",
        options_dict={
            "A": "if x > 0 then: print(x)",
            "B": "if x > 0:\n    print(x)",
            "C": "if (x > 0) do\n    print(x)",
            "D": "if x > 0\n    print(x)"
        },
        correct_key="B",
        explanation="Trong Python không có từ khóa 'then' hay 'do'. Cú pháp chuẩn là 'if <điều kiện>:' và khối lệnh bên dưới phải thụt lề 4 dấu cách.",
        page_num=9
    )

    # 10. Slide Câu hỏi tương tác 2: Biểu thức logic
    engine.add_quiz_slide(
        quiz_type="CÂU HỎI TƯƠNG TÁC 2: BIỂU THỨC ĐIỀU KIỆN",
        question_text="Để biểu diễn điều kiện: 'Biến x có giá trị nằm trong khoảng (50; 100]', ta viết biểu thức Python như thế nào?",
        options_dict={
            "A": "(x > 50) and (x <= 100)",
            "B": "(x >= 50) and (x < 100)",
            "C": "(x > 50) or (x <= 100)",
            "D": "50 < x < 100"
        },
        correct_key="A",
        explanation="Khoảng (50; 100] nghĩa là lớn hơn 50 (x > 50) và nhỏ hơn hoặc bằng 100 (x <= 100). Hai điều kiện phải xảy ra đồng thời nên dùng toán tử 'and'.",
        page_num=10
    )

    # 11. Slide Thực hành tại phòng máy
    engine.add_content_comparison_slide(
        title="6. NHIỆM VỤ THỰC HÀNH TẠI PHÒNG MÁY (HANDS-ON LAB)",
        left_title="🎯 NHIỆM VỤ 1: CHỈ SỐ SỨC KHỎE BMI (12 PHÚT)",
        left_points=[
            "Nhập cân nặng (kg) và chiều cao (m) từ bàn phím bằng float(input()).",
            "Tính chỉ số BMI = can_nang / (chieu_cao ** 2).",
            "Sử dụng if - else phân loại:\n• BMI < 18.5: 'Thiếu cân (gầy)'.\n• 18.5 <= BMI < 23: 'Bình thường'.\n• BMI >= 23: 'Thừa cân'.",
            "Lưu tệp: bmi.py và chạy thử với cân nặng 55kg, cao 1.65m."
        ],
        right_title="🎯 NHIỆM VỤ 2: BÁN CAM KHUYẾN MẠI (13 PHÚT)",
        right_points=[
            "Chủ vườn có chính sách: Nếu mua trên 10kg cam, phần vượt quá 10kg được giảm 10% đơn giá (SBT 19.8).",
            "Nhập đơn giá (đồng/kg) và số lượng cam mua (kg).",
            "Nếu so_luong <= 10: thanh_tien = so_luong * don_gia.",
            "Ngược lại: thanh_tien = 10 * don_gia + (so_luong - 10) * don_gia * 0.9.",
            "Lưu tệp: ban_cam.py và kiểm tra với số lượng 15kg, giá 25000."
        ],
        page_num=11
    )

    # 12. Slide Bài tập về nhà theo SBT
    engine.add_sbt_homework_slide(
        sbt_page_info="SBT Tin học 10 KNTT • Trang 40-41",
        exercise_items=[
            "19.1 - 19.3: Viết biểu thức lôgic và tìm giá trị m, n thỏa mãn điều kiện.",
            "19.4: Xác định giá trị biến a, b, c sau các câu lệnh gán logic.",
            "19.5: Viết chương trình kiểm tra số nguyên n là số chẵn hay số lẻ.",
            "19.6: Chương trình kiểm tra năm dương lịch m có phải năm nhuận.",
            "19.7: Chương trình tính và phân loại chỉ số thể lực BMI.",
            "19.8: Chương trình tính tiền mua cam khuyến mại giảm giá 10% phần vượt.",
            "19.9: Kiểm tra bất đẳng thức tam giác và tính diện tích Heron.",
            "19.10: Giải phương trình bậc nhất ax + b = c (xét đầy đủ các trường hợp).",
            "19.11: Giải phương trình bậc hai ax^2 + bx + c = 0 (dùng nested if).",
            "19.12: Tính tiền điện sinh hoạt tiêu thụ theo 4 bậc thang lũy tiến."
        ],
        answer_hint_info=[
            "Đáp án của tác giả viết sách: Xem tại Trang 105 - 109 của Sách bài tập.",
            "Tra cứu lời giải tương tác: Mở Mục 8 trên trang web VietTeach để xem code mẫu chuẩn.",
            "Hoàn thành các bài tập lập trình vào tệp riêng trong thư mục học tập."
        ],
        page_num=12
    )

    # 13. Slide Tóm tắt & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "Biểu thức lôgic chỉ nhận giá trị True hoặc False.",
            "Cú pháp if dạng thiếu: if <điều kiện>: <khối lệnh>.",
            "Cú pháp if - else dạng đủ: if <điều kiện>: <khối lệnh 1> else: <khối lệnh 2>.",
            "Quy tắc bắt buộc: Phải có dấu hai chấm (:) ở cuối dòng if/else và thụt lề 4 dấu cách."
        ],
        self_study_tasks=[
            "Làm đầy đủ 12 bài tập trong Sách bài tập Tin học 10 (Bài 19.1 đến 19.12).",
            "Luyện tập các bài toán phân nhánh if lồng nhau trên phòng máy tính.",
            "Làm bài kiểm tra trắc nghiệm 3 dạng chuẩn GDPT 2018 trên trang web bài học.",
            "Đọc trước Bài 20: 'Câu lệnh lặp for' trong SGK Tin học 10."
        ],
        page_num=13
    )

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-19-cau-lenh-re-nhanh-if.pptx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong slide tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai19_presentation()
