# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 21: Câu lệnh lặp while (Tin học 10 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_bai21_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 21",
        lesson_title="CÂU LỆNH LẶP WHILE",
        topic_title="CHỦ ĐỀ 5: GIẢI QUYẾT VẤN ĐỀ VỚI SỰ TRỢ GIÚP CỦA MÁY TÍNH (PYTHON)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Hiểu được cấu trúc lặp với số lần chưa biết trước phụ thuộc vào điều kiện trong giải thuật.",
            "Nắm vững cú pháp, cơ chế hoạt động của câu lệnh while và quy tắc bắt buộc cập nhật điều kiện lặp.",
            "Nắm vững ba cấu trúc lập trình cơ bản cấu thành mọi phần mềm máy tính: tuần tự, rẽ nhánh, lặp.",
            "Biết cách chuyển đổi linh hoạt giữa vòng lặp for và vòng lặp while."
        ],
        skills_list=[
            "Lập trình xử lý các bài toán lặp theo điều kiện: tính tổng các chữ số của một số nguyên, tìm số đảo ngược (Palindrom), kiểm tra số hoàn hảo.",
            "Viết chương trình nhập dữ liệu lặp lại cho tới khi gặp tín hiệu dừng (nhập số 0 hoặc số âm).",
            "Biết cách phát hiện và xử lý lỗi vòng lặp vô tận (Infinite loop)."
        ],
        qualities_list=[
            "Tư duy thuật toán chặt chẽ, luôn kiểm soát điều kiện dừng của vòng lặp.",
            "Cẩn thận, kiên nhẫn khi theo dõi sự biến đổi của các biến trong từng vòng lặp."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text=(
            "Trong thực tế, có rất nhiều công việc lặp lại nhưng ta KHÔNG THỂ BIẾT TRƯỚC sẽ phải lặp bao nhiêu lần:\n\n"
            "• Rút tiền tại cây ATM: Nhập mã PIN lặp lại cho tới khi nhập đúng (hoặc quá 3 lần thì khóa thẻ).\n"
            "• Khảo sát dân cư: Nhập thu nhập của từng hộ gia đình cho tới khi người điều tra gõ số 0 để kết thúc.\n"
            "• Trò chơi đoán số: Người chơi đoán lặp đi lặp lại cho tới khi trúng số bí mật.\n\n"
            "Vì chưa biết trước số lần lặp, ta không thể dùng lệnh for range()! Cần câu lệnh nào để lặp theo ĐIỀU KIỆN?"
        ),
        question_text="Trong Python, câu lệnh nào cho phép lặp lại một khối lệnh chừng nào điều kiện vẫn còn đúng (True)?",
        options_list=[
            "A. Câu lệnh rẽ nhánh if - else",
            "B. Câu lệnh lặp while",
            "C. Câu lệnh lặp for",
            "D. Câu lệnh gán đồng thời"
        ],
        page_num=3
    )

    # 4. Slide Khám phá 1: Cú pháp và cơ chế while
    engine.add_code_terminal_slide(
        title="1. CÚ PHÁP VÀ HOẠT ĐỘNG CỦA LỆNH WHILE",
        code_snippet=(
            "# Cú pháp câu lệnh while:\n"
            "# while <điều kiện>:\n"
            "#     <khối lệnh lặp>\n\n"
            "# Ví dụ in các số từ 1 đến 5:\n"
            "i = 1\n"
            "while i <= 5:\n"
            "    print(i, end=' ')\n"
            "    i = i + 1  # BƯỚC CẬP NHẬT ĐIỀU KIỆN SỐNG CÒN"
        ),
        explanation_list=[
            "Bước 1: Máy tính kiểm tra <điều kiện>.",
            "Bước 2: Nếu điều kiện là True ➔ thực hiện khối lệnh thụt lề bên dưới.",
            "Bước 3: Quay lại Bước 1 kiểm tra điều kiện.",
            "Bước 4: Quá trình lặp dừng lại ngay khi điều kiện nhận giá trị False.",
            "BẮT BUỘC: Trong thân vòng lặp phải có lệnh làm thay đổi giá trị điều kiện (như i = i + 1) để vòng lặp có điểm dừng!"
        ],
        output_text="1 2 3 4 5 ",
        page_num=4
    )

    # 5. Slide Khám phá 2: So sánh for và while & chuyển đổi
    engine.add_content_comparison_slide(
        title="2. SO SÁNH VÒNG LẶP FOR VÀ WHILE",
        left_title="🔄 VÒNG LẶP FOR (RANGE)",
        left_points=[
            "Sử dụng khi BIẾT TRƯỚC số lần lặp.",
            "Biến chạy tự động tăng/nhận giá trị từ vùng range().",
            "Rất ít khi bị lỗi vòng lặp vô tận.",
            "Ví dụ:\nfor i in range(1, 11):\n    s += i"
        ],
        right_title="♾️ VÒNG LẶP WHILE",
        right_points=[
            "Sử dụng khi CHƯA BIẾT TRƯỚC số lần lặp (lặp theo sự kiện / điều kiện dừng).",
            "Lập trình viên PHẢI tự khởi tạo biến và tự cập nhật biến đếm.",
            "Quy tắc chuyển for sang while (SBT 21.5):\n<biến> = start\nwhile <biến> < stop:\n    <khối lệnh>\n    <biến> = <biến> + 1"
        ],
        page_num=5
    )

    # 6. Slide Khám phá 3: 3 Cấu trúc lập trình cơ bản
    engine.add_content_comparison_slide(
        title="3. BA CẤU TRÚC LẬP TRÌNH CƠ BẢN (ĐỊNH LÝ BÖHM-JACOPINI)",
        left_title="🏛️ ĐẶC TRƯNG 3 CẤU TRÚC",
        left_points=[
            "Khoa học máy tính chứng minh: Mọi thuật toán trên đời đều chỉ được xây dựng từ 3 cấu trúc:\n1. Cấu trúc tuần tự (Sequence): Các lệnh thực hiện nối tiếp từ trên xuống dưới.\n2. Cấu trúc rẽ nhánh (Selection): Chọn thực hiện khối lệnh dựa theo điều kiện (if, if-else).\n3. Cấu trúc lặp (Iteration): Thực hiện lặp lại khối lệnh (for, while)."
        ],
        right_title="🎯 MINH HỌA TRONG BÀI TOÁN KHẢO SÁT (SBT 21.12)",
        right_points=[
            "• Khởi tạo biến ban đầu: Cấu trúc tuần tự.",
            "• Vòng lặp nhập thu nhập while thunhap > 0: Cấu trúc lặp.",
            "• Kiểm tra hộ nghèo if thunhap < 20: Cấu trúc rẽ nhánh.",
            "➔ Đây là nền tảng cốt lõi của lập trình có cấu trúc (Structured Programming)."
        ],
        page_num=6
    )

    # 7. Slide Cảnh báo bẫy lập trình: Vòng lặp vô tận
    engine.add_content_comparison_slide(
        title="4. CẢNH BÁO BẪY LẬP TRÌNH: VÒNG LẶP VÔ HẠN (INFINITE LOOP)",
        left_title="⚠️ NGUYÊN NHÂN GÂY LỖI TREO MÁY",
        left_points=[
            "Quên lệnh cập nhật biến: Nếu quên viết 'i = i + 1' trong thân vòng lặp, giá trị của i không đổi, điều kiện 'i <= 5' luôn luôn True!",
            "Chương trình sẽ chạy mãi mãi, ngốn CPU và gây đơ ứng dụng.",
            "Ví dụ lỗi:\ni = 1\nwhile i <= 5:\n    print(i)  # Treo máy in số 1 vô tận!"
        ],
        right_title="🛠️ CÁCH XỬ LÝ VÀ PHÒNG TRÁNH",
        right_points=[
            "1. Phím tắt khẩn cấp: Nhấn tổ hợp phím Ctrl + C trong cửa sổ Terminal/IDLE để ngắt cưỡng bức chương trình.",
            "2. Luôn kiểm tra kỹ thân vòng lặp: Đảm bảo có câu lệnh đưa trạng thái tiến gần về điều kiện sai (False).",
            "3. Kiểm tra các trường hợp biên đặc biệt trước khi chạy."
        ],
        page_num=7
    )

    # 8. Slide Thực hành 1: Tính tổng chữ số của số nguyên (SBT 21.9)
    engine.add_code_terminal_slide(
        title="5. THỰC HÀNH: TÍNH TỔNG CÁC CHỮ SỐ CỦA N",
        code_snippet=(
            "# Nhập n = 12345 -> Tổng các chữ số = 1 + 2 + 3 + 4 + 5 = 15\n"
            "n = int(input('Nhập số nguyên dương n: '))\n"
            "tong = 0\n"
            "tam = n\n\n"
            "while tam > 0:\n"
            "    chu_so = tam % 10  # Lấy chữ số hàng đơn vị\n"
            "    tong = tong + chu_so\n"
            "    tam = tam // 10    # Cắt bỏ chữ số cuối cùng\n\n"
            "print('Tổng các chữ số của', n, 'là:', tong)"
        ),
        explanation_list=[
            "tam % 10: Lấy phần dư khi chia cho 10, chính là chữ số cuối cùng bên phải.",
            "tam // 10: Phép chia lấy nguyên cho 10, giúp xóa đi chữ số vừa lấy.",
            "Vòng lặp while tam > 0 tiếp tục chạy cho tới khi không còn chữ số nào (tam = 0)."
        ],
        output_text="Nhap so nguyen duong n: 12345\nTong cac chu so cua 12345 la: 15",
        page_num=8
    )

    # 9. Slide Câu hỏi tương tác 1: Điều kiện dừng while
    engine.add_quiz_slide(
        quiz_type="CÂU HỎI TƯƠNG TÁC 1: CƠ CHẾ VÒNG LẶP WHILE",
        question_text="Vòng lặp: i = 5; while i < 5: print(i); i = i + 1 sẽ in ra màn hình những giá trị nào?",
        options_dict={
            "A": "0 1 2 3 4",
            "B": "5",
            "C": "Không in ra gì cả (vòng lặp không chạy)",
            "D": "In ra số 5 vô hạn lần"
        },
        correct_key="C",
        explanation="Ban đầu i = 5, máy kiểm tra điều kiện i < 5 nhận giá trị False ngay từ đầu, do đó khối lệnh bên trong không được thực hiện lần nào.",
        page_num=9
    )

    # 10. Slide Câu hỏi tương tác 2: Chuyển for sang while
    engine.add_quiz_slide(
        quiz_type="CÂU HỎI TƯƠNG TÁC 2: CHUYỂN FOR THÀNH WHILE",
        question_text="Đoạn lệnh 'for i in range(1, 10):' tương đương với đoạn lệnh while nào sau đây?",
        options_dict={
            "A": "i = 1\nwhile i < 10:\n    i = i + 1",
            "B": "i = 1\nwhile i <= 10:\n    i = i + 1",
            "C": "i = 0\nwhile i < 10:\n    i = i + 1",
            "D": "i = 1\nwhile i == 10:\n    i = i + 1"
        },
        correct_key="A",
        explanation="range(1, 10) bắt đầu từ 1 và kết thúc ở 9, do đó điều kiện lặp tương đương là while i < 10 với i bắt đầu bằng 1.",
        page_num=10
    )

    # 11. Slide Thực hành tại phòng máy
    engine.add_content_comparison_slide(
        title="6. NHIỆM VỤ THỰC HÀNH TẠI PHÒNG MÁY (HANDS-ON LAB)",
        left_title="🎯 NHIỆM VỤ 1: SỐ ĐỐI XỨNG PALINDROM (12 PHÚT)",
        left_points=[
            "Số Palindrom là số đọc xuôi hay đọc ngược đều giống nhau (ví dụ: 121, 135531).",
            "Dùng while đảo ngược số: so_nghichdao = so_nghichdao * 10 + k % 10; k = k // 10.",
            "So sánh so_nghichdao == so_bandau để kết luận.",
            "Lưu tệp: palindrom.py và kiểm tra với số 12321."
        ],
        right_title="🎯 NHIỆM VỤ 2: TỔNG NGHỊCH ĐẢO ĐẠT NGƯỠNG (13 PHÚT)",
        right_points=[
            "Tìm số tự nhiên i nhỏ nhất sao cho S = 1 + 1/2 + 1/3 + ... + 1/i >= 2 (SBT 21.6).",
            "Khởi tạo S = 0; i = 0.",
            "while S < 2: i = i + 1; S = S + 1/i.",
            "In kết quả i tìm được ra màn hình (kết quả là i = 4)."
        ],
        page_num=11
    )

    # 12. Slide Bài tập về nhà theo SBT
    engine.add_sbt_homework_slide(
        sbt_page_info="SBT Tin học 10 KNTT • Trang 43-45",
        exercise_items=[
            "21.1: Xác định kết quả và thời điểm dừng của vòng lặp while.",
            "21.2: Xác định ý nghĩa đoạn chương trình nhập thu nhập hộ gia đình.",
            "21.3 & 21.4: So sánh và chuyển đổi giữa câu lệnh for và while.",
            "21.5: Mô hình tổng quát chuyển đổi for sang while.",
            "21.6: Tìm số tự nhiên i nhỏ nhất để tổng nghịch đảo vượt ngưỡng 2.",
            "21.7: Đếm số trong 100 số đầu tiên chia hết cho 5 hoặc chia 3 dư 1.",
            "21.8: Dùng vòng lặp while giải bài toán Vừa gà vừa chó.",
            "21.9: Tính tổng các chữ số của một số tự nhiên n.",
            "21.10: In bảng số 10x10 từ 1 đến 100 bằng vòng while lồng nhau.",
            "21.11 - 21.12: Khảo sát xã hội học hộ nghèo và 3 cấu trúc lập trình.",
            "21.13: Kiểm tra số đối xứng Palindrom.",
            "21.14: Tìm số hoàn hảo (Perfect Number) đầu tiên lớn hơn n."
        ],
        answer_hint_info=[
            "Đáp án của tác giả viết sách: Xem tại Trang 113 - 117 của Sách bài tập.",
            "Tra cứu lời giải tương tác: Mở Mục 8 trên trang web VietTeach để xem code mẫu chuẩn.",
            "Làm bài đầy đủ vào vở bài tập và lưu các file code trong thư mục thực hành."
        ],
        page_num=12
    )

    # 13. Slide Tóm tắt & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "Câu lệnh while dùng để lặp với số lần chưa biết trước, lặp chừng nào điều kiện còn True.",
            "Bắt buộc phải cập nhật biến điều kiện trong thân vòng lặp để tránh lỗi lặp vô tận.",
            "Ba cấu trúc cơ bản cấu thành mọi phần mềm: Tuần tự, Rẽ nhánh, Lặp.",
            "Mọi vòng lặp for đều có thể chuyển đổi được sang vòng lặp while."
        ],
        self_study_tasks=[
            "Hoàn thành toàn bộ 14 bài tập trong Sách bài tập Tin học 10 (Bài 21.1 đến 21.14).",
            "Thử nghiệm bài toán số Palindrom và số hoàn hảo trên IDLE.",
            "Làm bài kiểm tra trắc nghiệm 3 dạng chuẩn GDPT 2018 trên website VietTeach.",
            "Đọc trước Bài 22: 'Kiểu dữ liệu danh sách' trong SGK Tin học 10."
        ],
        page_num=13
    )

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-21-cau-lenh-lap-while.pptx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong bai giang PowerPoint tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai21_presentation()
