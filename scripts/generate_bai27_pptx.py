# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 27: Tham số của hàm (Tin học 10 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_bai27_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 27",
        lesson_title="THAM SỐ CỦA HÀM",
        topic_title="CHỦ ĐỀ 5: GIẢI QUYẾT VẤN ĐỀ VỚI SỰ TRỢ GIÚP CỦA MÁY TÍNH (PYTHON)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Phân biệt chính xác giữa Tham số (Parameters) khi định nghĩa hàm và Đối số (Arguments) khi gọi hàm.",
            "Nắm vững cơ chế truyền đối số theo vị trí (Positional Arguments) và quy tắc khớp số lượng đối số.",
            "Hiểu rõ hàm trong Python không hạn chế số lượng tham số (SBT 27.1).",
            "Nắm vững cách xây dựng các hàm toán học nhận tham số: tính BMI, chuyển đổi nhiệt độ Celsius sang Kelvin, hàm dấu sign(x), kiểm tra số nguyên tố prime(n), thuật toán Euclid tìm UCLN(m, n)."
        ],
        skills_list=[
            "Thiết kế hàm nhận tham số đầu vào và trả về kết quả chuẩn xác theo yêu cầu bài toán.",
            "Truyền đúng thứ tự và kiểu dữ liệu của đối số khi gọi hàm.",
            "Cài đặt thuật toán Euclid tìm UCLN và ứng dụng đếm số nguyên tố cùng nhau.",
            "Cài đặt thuật toán kiểm tra số nguyên tố tối ưu duyệt đến căn bậc 2 và tìm số nguyên tố kế tiếp."
        ],
        qualities_list=[
            "Tư duy chính xác, logic chặt chẽ trong việc định nghĩa và truyền tham số.",
            "Ý thức viết hàm tổng quát, có khả năng tái sử dụng cho nhiều bộ dữ liệu khác nhau."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text=(
            "Xét đoạn chương trình Python thú vị sau (SBT 27.3):\n\n"
            "def func(m, n):\n"
            "    return 3 * m + n\n\n"
            "m = 10\n"
            "n = 1\n"
            "print(func(n, m))\n\n"
            "Hỏi: Kết quả in ra màn hình sẽ là 31 hay 13?\n"
            "Tại sao tên biến bên ngoài trùng tên tham số nhưng kết quả lại phụ thuộc vào thứ tự truyền đối số?"
        ),
        question_text="Trong lệnh gọi func(n, m), giá trị của biến n (là 1) sẽ được truyền vào tham số nào của hàm?",
        options_list=[
            "A. Truyền vào tham số n (vì cùng tên)",
            "B. Truyền vào tham số m (vì nằm ở vị trí thứ nhất)",
            "C. Truyền vào cả hai tham số m và n",
            "D. Báo lỗi vì trùng tên biến"
        ],
        page_num=3
    )

    # 4. Slide Khám phá 1: Phân biệt Tham số & Đối số
    engine.add_content_comparison_slide(
        title="1. PHÂN BIỆT THAM SỐ (PARAMETER) VÀ ĐỐI SỐ (ARGUMENT)",
        left_title="📥 THAM SỐ (PARAMETER)",
        left_points=[
            "Được định nghĩa khi KHAI BÁO HÀM trong cặp ngoặc đơn sau tên hàm.",
            "Đóng vai trò như các biến đại diện để nhận dữ liệu khi hàm hoạt động.",
            "Hàm có thể không có tham số nào, có 1 tham số, hoặc KHÔNG HẠN CHẾ số lượng tham số (SBT 27.1).",
            "Ví dụ: def f(x, y): -> x và y là các tham số."
        ],
        right_title="📤 ĐỐI SỐ (ARGUMENT)",
        right_points=[
            "Là dữ liệu thực tế được truyền vào bên trong hàm KHI GỌI HÀM (SBT 27.2).",
            "Đối số có thể là giá trị cụ thể (hằng số), biến số hoặc một biểu thức phức tạp.",
            "Số lượng đối số khi gọi hàm phải BẰNG CHÍNH XÁC số lượng tham số đã khai báo.",
            "Ví dụ: f(5, a + 2) -> 5 và a + 2 là các đối số."
        ],
        page_num=4
    )

    # 5. Slide Khám phá 2: Quy tắc truyền đối số theo vị trí & Cảnh báo lỗi
    engine.add_code_terminal_slide(
        title="2. QUY TẮC TRUYỀN ĐỐI SỐ THEO VỊ TRÍ (POSITIONAL)",
        code_snippet=(
            "# 1. Định nghĩa hàm:\n"
            "def func(m, n):\n"
            "    return 3 * m + n\n"
            "\n"
            "m = 10\n"
            "n = 1\n"
            "\n"
            "# 2. Gọi hàm func(n, m):\n"
            "# Đối số thứ nhất là n (giá trị 1) -> truyền vào tham số m\n"
            "# Đối số thứ hai là m (giá trị 10) -> truyền vào tham số n\n"
            "print('func(n, m) =', func(n, m))  # 3 * 1 + 10 = 13 (SBT 27.3)\n"
            "\n"
            "# 3. Gọi hàm func(m, n):\n"
            "print('func(m, n) =', func(m, n))  # 3 * 10 + 1 = 31\n"
            "\n"
            "# 4. Cảnh báo lỗi thiếu/thừa đối số:\n"
            "# func(10) -> TypeError: func() missing 1 required positional argument"
        ),
        explanation_list=[
            "Quy tắc vàng: Python ánh xạ đối số vào tham số hoàn toàn dựa trên THỨ TỰ VỊ TRÍ (từ trái qua phải), không phụ thuộc vào tên của biến ở ngoài chương trình.",
            "SBT 27.3: Gọi func(n, m) thì n=1 vào m, m=10 vào n -> kết quả là 13.",
            "Nếu số lượng đối số không khớp với số tham số, Python sẽ lập tức báo lỗi TypeError."
        ],
        output_text="func(n, m) = 13\nfunc(m, n) = 31",
        page_num=5
    )

    # 6. Slide Ứng dụng 1: Tính BMI & Chuyển đổi nhiệt độ
    engine.add_code_terminal_slide(
        title="3. ỨNG DỤNG THỰC TẾ: HÀM TÍNH BMI & ĐỔI NHIỆT ĐỘ",
        code_snippet=(
            "# BÀI TOÁN 1: Hàm tính BMI và đánh giá thể trạng (SBT 27.5, 27.12)\n"
            "def bmi(m, h):\n"
            "    return m / (h * h)  # m: kg, h: mét\n"
            "\n"
            "chi_so = bmi(65, 1.70)\n"
            "print(f'Chỉ số BMI = {chi_so:.2f}')\n"
            "if chi_so < 18: print('Đánh giá: Bạn gầy')\n"
            "elif chi_so <= 25: print('Đánh giá: Bạn bình thường')\n"
            "else: print('Đánh giá: Bạn bị béo phì')\n"
            "\n"
            "# BÀI TOÁN 2: Chuyển đổi nhiệt độ Celsius sang Kelvin (SBT 27.6)\n"
            "def convertCK(Tc):\n"
            "    Tk = Tc + 273.15\n"
            "    print(f'Nhiệt độ Celsius: {Tc}°C -> Kelvin: {round(Tk)} K')\n"
            "\n"
            "convertCK(25)"
        ),
        explanation_list=[
            "SBT 27.5 & 27.12: Hàm bmi(m, h) nhận 2 tham số khối lượng (kg) và chiều cao (m). Dùng kết quả trả về để rẽ nhánh phân loại gầy, bình thường, béo phì.",
            "SBT 27.6: Thủ tục convertCK(Tc) nhận tham số độ C, áp dụng công thức Tk = Tc + 273.15 và in kết quả làm tròn bằng hàm round()."
        ],
        output_text="Chỉ số BMI = 22.49\nĐánh giá: Bạn bình thường\nNhiệt độ Celsius: 25°C -> Kelvin: 298 K",
        page_num=6
    )

    # 7. Slide Thuật toán 1: Kiểm tra số nguyên tố & Tìm số tiếp theo
    engine.add_code_terminal_slide(
        title="4. THUẬT TOÁN KIỂM TRA SỐ NGUYÊN TỐ (SBT 27.8 & 27.11)",
        code_snippet=(
            "import math\n"
            "\n"
            "# Hàm kiểm tra số nguyên tố tối ưu O(sqrt(n)) (SBT 27.8)\n"
            "def prime(n):\n"
            "    if n < 2:\n"
            "        return False\n"
            "    for k in range(2, int(math.isqrt(n)) + 1):\n"
            "        if n % k == 0:\n"
            "            return False\n"
            "    return True\n"
            "\n"
            "# Tìm số nguyên tố nhỏ nhất không nhỏ hơn n (SBT 27.11)\n"
            "def tim_nguyen_to_tiep_theo(n):\n"
            "    while not prime(n):\n"
            "        n += 1\n"
            "    return n\n"
            "\n"
            "print('prime(17) =', prime(17))\n"
            "print('Số nguyên tố không nhỏ hơn 10 là:', tim_nguyen_to_tiep_theo(10))"
        ),
        explanation_list=[
            "SBT 27.8: Hàm prime(n) trả về True nếu n là số nguyên tố, ngược lại trả về False. Các số <= 1 lập tức trả về False.",
            "Tối ưu hoá: Chỉ cần duyệt k từ 2 đến căn bậc 2 của n (math.isqrt(n)).",
            "SBT 27.11: Dùng vòng lặp while not prime(n): n += 1 để liên tục tăng n cho đến khi gặp số nguyên tố đầu tiên."
        ],
        output_text="prime(17) = True\nSố nguyên tố không nhỏ hơn 10 là: 11",
        page_num=7
    )

    # 8. Slide Thuật toán 2: Thuật toán Euclid tìm UCLN & Đếm cặp
    engine.add_code_terminal_slide(
        title="5. THUẬT TOÁN EUCLID TÌM UCLN (SBT 27.9 & 27.10)",
        code_snippet=(
            "# Thuật toán Euclid tìm UCLN của hai số m, n (SBT 27.9)\n"
            "def UCLN(m, n):\n"
            "    while n != 0:\n"
            "        m, n = n, m % n\n"
            "    return m\n"
            "\n"
            "# Đếm số lượng các số nguyên tố cùng nhau với n từ 1 đến n (SBT 27.10)\n"
            "def dem_coprime(n):\n"
            "    c = 0\n"
            "    for i in range(1, n + 1):\n"
            "        if UCLN(i, n) == 1:\n"
            "            c += 1\n"
            "    return c\n"
            "\n"
            "print('UCLN(48, 18) =', UCLN(48, 18))\n"
            "print('Số các số nguyên tố cùng nhau với 10:', dem_coprime(10))"
        ),
        explanation_list=[
            "SBT 27.9: Thuật toán Euclid kinh điển: liên tục thay (m, n) bằng (n, m % n) cho đến khi n bằng 0. Khi đó UCLN chính là m.",
            "SBT 27.10: Hai số nguyên dương i và n là nguyên tố cùng nhau (coprime) khi và chỉ khi UCLN(i, n) == 1.",
            "Duyệt i từ 1 đến n, kiểm tra UCLN(i, n) == 1 và tăng biến đếm (với n = 10, các số nguyên tố cùng nhau là: 1, 3, 7, 9 -> có 4 số)."
        ],
        output_text="UCLN(48, 18) = 6\nSố các số nguyên tố cùng nhau với 10: 4",
        page_num=8
    )

    # 9. Slide Luyện tập: Câu hỏi trắc nghiệm 1
    engine.add_quiz_slide(
        quiz_type="LUYỆN TẬP NHANH - CÂU HỎI 1 (SBT 27.3)",
        question_text="Cho định nghĩa hàm: def func(m, n): return 3*m + n. Lệnh gọi func(1, 10) sẽ cho kết quả trả về là bao nhiêu?",
        options_dict={
            "A": "13",
            "B": "31",
            "C": "30",
            "D": "Báo lỗi cú pháp"
        },
        correct_key="A",
        explanation="Khi gọi func(1, 10), đối số thứ nhất là 1 được truyền cho tham số m (m = 1), đối số thứ hai là 10 được truyền cho tham số n (n = 10). Biểu thức trả về là 3 * 1 + 10 = 13. Đáp án đúng là A.",
        page_num=9
    )

    # 10. Slide Luyện tập: Câu hỏi trắc nghiệm 2
    engine.add_quiz_slide(
        quiz_type="LUYỆN TẬP NHANH - CÂU HỎI 2 (SBT 27.4)",
        question_text="Cho hàm f(x, y): z = x + y; return x * y * z. Khi thực hiện f(1, 4), kết quả in ra là:",
        options_dict={
            "A": "10",
            "B": "18",
            "C": "20",
            "D": "30"
        },
        correct_key="C",
        explanation="Với x = 1 và y = 4, ta có z = 1 + 4 = 5. Giá trị trả về là x * y * z = 1 * 4 * 5 = 20. Đáp án đúng là C.",
        page_num=10
    )

    # 11. Slide Thực hành tại phòng máy
    engine.add_content_comparison_slide(
        title="6. NHIỆM VỤ THỰC HÀNH TẠI PHÒNG MÁY (HANDS-ON LAB)",
        left_title="🎯 NHIỆM VỤ 1: CHƯƠNG TRÌNH ĐÁNH GIÁ SỨC KHOẺ BMI (12 PHÚT)",
        left_points=[
            "Cài đặt hàm bmi(m, h) nhận cân nặng (kg) và chiều cao (m) (SBT 27.5).",
            "Nhập họ tên, cân nặng và chiều cao từ bàn phím.",
            "Rẽ nhánh in thông báo: 'Bạn gầy' (BMI < 18), 'Bạn bình thường' (18 <= BMI <= 25), 'Bạn bị béo phì' (BMI > 25) (SBT 27.12).",
            "Lưu tệp: danh_gia_bmi.py."
        ],
        right_title="🎯 NHIỆM VỤ 2: THUẬT TOÁN NGUYÊN TỐ & UCLN (13 PHÚT)",
        right_points=[
            "Cài đặt hàm prime(n) kiểm tra số nguyên tố và hàm tim_nguyen_to_tiep_theo(n) (SBT 27.8, 27.11).",
            "Cài đặt hàm UCLN(m, n) theo thuật toán Euclid (SBT 27.9).",
            "Đếm các số nguyên tố cùng nhau với số tự nhiên n nhập từ bàn phím (SBT 27.10).",
            "Lưu tệp: so_hoc_nang_cao.py."
        ],
        page_num=11
    )

    # 12. Slide Bài tập về nhà theo SBT
    engine.add_sbt_homework_slide(
        sbt_page_info="SBT Tin học 10 KNTT • Trang 55-57",
        exercise_items=[
            "27.1: Số lượng tham số của hàm tự định nghĩa (không hạn chế).",
            "27.2: Khái niệm đối số khi gọi hàm.",
            "27.3: Cơ chế truyền đối số theo vị trí trong func(n, m).",
            "27.4: Tính toán giá trị trả về của hàm f(1, 4).",
            "27.5: Viết hàm tính chỉ số thể trọng BMI theo tham số m, h.",
            "27.6: Viết thủ tục convertCK() đổi nhiệt độ Celsius sang Kelvin.",
            "27.7: Viết hàm dấu sign(x) trả về 1, 0, -1.",
            "27.8: Cài đặt hàm prime(n) kiểm tra số nguyên tố.",
            "27.9: Cài đặt hàm UCLN(m, n) theo thuật toán Euclid.",
            "27.10: Đếm các số nguyên tố cùng nhau với n trong khoảng [1, n].",
            "27.11: Tìm số nguyên tố nhỏ nhất không nhỏ hơn n.",
            "27.12: Xây dựng chương trình phân loại thể trạng theo chỉ số BMI."
        ],
        answer_hint_info=[
            "Đáp án của tác giả viết sách: Xem tại Trang 126 - 127 của Sách bài tập Tin học 10.",
            "Tra cứu tương tác & Lời giải chi tiết: Mở Mục 8 trên trang web bài giảng VietTeach.",
            "Kỹ năng cốt lõi: Nắm chắc kỹ thuật truyền đối số theo vị trí và cài đặt thuật toán số học chuẩn mực."
        ],
        page_num=12
    )

    # 13. Slide Tóm tắt & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "Tham số được định nghĩa trong hàm; đối số là dữ liệu truyền vào khi gọi hàm.",
            "Python ánh xạ đối số vào tham số theo thứ tự vị trí từ trái sang phải.",
            "Hàm tự định nghĩa không hạn chế số lượng tham số.",
            "Làm chủ các hàm số học: BMI, convertCK, sign, prime, UCLN."
        ],
        self_study_tasks=[
            "Hoàn thành toàn bộ 12 bài tập trong Sách bài tập Tin học 10 (Bài 27.1 đến 27.12).",
            "Kiểm thử thuật toán Euclid và hàm prime(n) với các số lớn.",
            "Làm bài kiểm tra trắc nghiệm 3 dạng chuẩn GDPT 2018 trên website VietTeach.",
            "Đọc trước Bài 28: 'Phạm vi của biến' (Khái niệm biến cục bộ, biến toàn cục và từ khoá global)."
        ],
        page_num=13
    )

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-27-tham-so-cua-ham.pptx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong bai giang PowerPoint tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai27_presentation()
