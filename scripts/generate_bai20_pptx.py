# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 20: Câu lệnh lặp for (Tin học 10 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_bai20_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 20",
        lesson_title="CÂU LỆNH LẶP FOR",
        topic_title="CHỦ ĐỀ 5: GIẢI QUYẾT VẤN ĐỀ VỚI SỰ TRỢ GIÚP CỦA MÁY TÍNH (PYTHON)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Hiểu được khái niệm cấu trúc lặp với số lần biết trước trong lập trình.",
            "Nắm vững cú pháp và quy tắc sinh dãy số của hàm range(n) và range(m, n).",
            "Nắm vững cú pháp câu lệnh lặp for và cơ chế hoạt động của biến chạy qua từng phần tử của vùng lặp.",
            "Sử dụng thành thạo biến tích lũy để tính tổng, tích hoặc đếm số lượng thỏa mãn điều kiện."
        ],
        skills_list=[
            "Viết đúng lệnh for để duyệt qua các dãy số tự nhiên.",
            "Lập trình tính tổng các biểu thức số học phức tạp: tổng chẵn/lẻ, tổng nghịch đảo 1/n, tính điểm trung bình.",
            "Vận dụng vòng lặp for để giải quyết các bài toán dân gian bằng phương pháp duyệt vét cạn (Vừa gà vừa chó, Trăm trâu trăm cỏ)."
        ],
        qualities_list=[
            "Rèn luyện tư duy tự động hóa công việc lặp đi lặp lại của máy tính.",
            "Tính kiên trì, cẩn trọng khi xác định cận trên của hàm range()."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text=(
            "Trong cuộc sống và học tập, chúng ta thường gặp các công việc lặp lại nhiều lần:\n\n"
            "• Đếm số học sinh trong trường: 1, 2, 3, ..., 1000.\n"
            "• In bảng cửu chương: 5 x 1 = 5, 5 x 2 = 10, ..., 5 x 10 = 50.\n"
            "• Tính điểm trung bình của 45 học sinh trong lớp.\n\n"
            "Nếu phải viết 1000 dòng code print() thủ công thì quá mất công! Làm thế nào để ra lệnh cho máy tính lặp lại một hành động nhiều lần chỉ bằng 2 dòng lệnh?"
        ),
        question_text="Trong lập trình, cấu trúc nào cho phép thực hiện lặp lại một khối lệnh với số lần xác định trước?",
        options_list=[
            "A. Câu lệnh rẽ nhánh if - else",
            "B. Cấu trúc lặp với số lần biết trước (Câu lệnh FOR)",
            "C. Cấu trúc rẽ nhánh đa tầng",
            "D. Câu lệnh gán đồng thời"
        ],
        page_num=3
    )

    # 4. Slide Khám phá 1: Lệnh range()
    engine.add_content_comparison_slide(
        title="1. HÀM SINH DÃY SỐ RANGE() TRONG PYTHON",
        left_title="🔢 CÚ PHÁP RANGE(N)",
        left_points=[
            "range(n): Sinh dãy số nguyên liên tiếp từ 0 đến n - 1 (gồm đúng n số).",
            "Ví dụ:\n• range(5) ➔ sinh dãy: 0, 1, 2, 3, 4.\n• range(10) ➔ sinh dãy: 0, 1, ..., 9.",
            "Quy tắc vàng: Luôn bắt đầu từ 0 và KẾT THÚC TẠI n - 1 (không bao gồm n)."
        ],
        right_title="🎯 CÚ PHÁP RANGE(M, N)",
        right_points=[
            "range(m, n): Sinh dãy số nguyên liên tiếp từ m đến n - 1 (với m < n).",
            "Ví dụ (SBT 20.1):\n• range(1, 11) ➔ sinh: 1, 2, 3, ..., 10.\n• range(5, 21) ➔ sinh: 5, 6, ..., 20.\n• range(-2, 9) ➔ sinh: -2, -1, 0, ..., 8.",
            "Lưu ý: Nếu muốn lấy tới số k, giá trị cận trên phải đặt là k + 1."
        ],
        page_num=4
    )

    # 5. Slide Khám phá 2: Cú pháp for
    engine.add_code_terminal_slide(
        title="2. CÚ PHÁP VÀ HOẠT ĐỘNG CỦA CÂU LỆNH FOR",
        code_snippet=(
            "# Cú pháp câu lệnh lặp for:\n"
            "# for <biến chạy> in <vùng lặp>:\n"
            "#     <khối lệnh lặp>\n\n"
            "# Ví dụ in bảng nhân 5:\n"
            "for i in range(1, 11):\n"
            "    print('5 x', i, '=', 5 * i)"
        ),
        explanation_list=[
            "Biến chạy i sẽ lần lượt nhận từng giá trị trong vùng lặp từ trái sang phải.",
            "Mỗi lần nhận một giá trị, khối lệnh thụt lề bên dưới sẽ được thực hiện một lần.",
            "Sau khi i duyệt hết giá trị cuối cùng (n - 1), vòng lặp kết thúc và chương trình chạy lệnh tiếp theo.",
            "Khối lệnh lặp BẮT BUỘC phải thụt lề 4 dấu cách."
        ],
        output_text="5 x 1 = 5\n5 x 2 = 10\n...\n5 x 10 = 50",
        page_num=5
    )

    # 6. Slide Khám phá 3: Kỹ thuật biến tích lũy
    engine.add_code_terminal_slide(
        title="3. KỸ THUẬT BIẾN TÍCH LŨY (TÍNH TỔNG VÀ TÍCH)",
        code_snippet=(
            "# Tính tổng S = 1 + 2 + ... + n\n"
            "n = int(input('Nhập số tự nhiên n: '))\n"
            "tong = 0  # 1. Khởi tạo giá trị ban đầu\n\n"
            "for i in range(1, n + 1):\n"
            "    tong = tong + i  # 2. Cộng dồn từng giá trị\n\n"
            "print('Tổng từ 1 tới', n, 'là:', tong)"
        ),
        explanation_list=[
            "Bước 1: Khởi tạo biến tích lũy trước vòng lặp (tong = 0 đối với phép cộng; tich = 1 đối với phép nhân).",
            "Bước 2: Trong thân vòng lặp, cập nhật biến: tong = tong + i (hoặc viết tắt tong += i).",
            "Bước 3: Lệnh in kết quả print() đặt NGOÀI vòng lặp (không thụt lề) để chỉ in tổng cuối cùng một lần."
        ],
        output_text="Nhap so tu nhien n: 10\nTong tu 1 toi 10 la: 55",
        page_num=6
    )

    # 7. Slide Cảnh báo bẫy lập trình
    engine.add_content_comparison_slide(
        title="4. CẢNH BÁO BẪY CÚ PHÁP VÀ LỖI VÒNG LẶP FOR",
        left_title="⚠️ 2 LỖI BẪY PHỔ BIẾN NHẤT",
        left_points=[
            "1. Lỗi thiếu giá trị cận trên:\nMuốn lặp n lần từ 1 đến n nhưng chỉ viết range(1, n) ➔ Vòng lặp sẽ dừng ở n - 1 (thiếu mất số n).\n➔ Khắc phục: Phải viết range(1, n + 1).",
            "2. Lỗi thụt lề lệnh print(tong):\nNếu thụt lề lệnh print() vào trong for, máy sẽ in ra tổng trung gian sau mỗi lần lặp thay vì kết quả cuối cùng."
        ],
        right_title="🪜 LỒNG NHAU GIỮA FOR VÀ IF",
        right_points=[
            "Bên trong vòng lặp for có thể chứa câu lệnh if để chọn lọc phần tử cần xử lý.",
            "Ví dụ (SBT 20.6): Tính tổng các số chẵn không vượt quá n:\nfor i in range(1, n + 1):\n    if i % 2 == 0:\n        tong_chan += i",
            "Giúp giải quyết các bài toán lọc dữ liệu, tìm ước số, đếm số thỏa mãn điều kiện."
        ],
        page_num=7
    )

    # 8. Slide Thực hành 1: Bài toán Vừa gà vừa chó (SBT 20.9)
    engine.add_code_terminal_slide(
        title="5. THỰC HÀNH: BÀI TOÁN DÂN GIAN VỪA GÀ VỪA CHÓ",
        code_snippet=(
            "# Vừa gà vừa chó / Bó lại cho tròn\n"
            "# 36 con / 100 chân chẵn / Hỏi mấy gà, mấy chó?\n\n"
            "# Gọi k là số gà (0 <= k <= 36) -> số chó là 36 - k\n"
            "for k in range(37):\n"
            "    so_chan = k * 2 + (36 - k) * 4\n"
            "    if so_chan == 100:\n"
            "        print('Số con gà là:', k)\n"
            "        print('Số con chó là:', 36 - k)"
        ),
        explanation_list=[
            "Phương pháp vét cạn (Brute-force): Máy tính thử lần lượt từng trường hợp của số gà k từ 0 đến 36 trong tích tắc.",
            "Điều kiện if so_chan == 100 lọc đúng trường hợp thỏa mãn giả thiết.",
            "Kết quả tìm ra: 22 con gà (44 chân) và 14 con chó (56 chân). Tổng = 36 con, 100 chân."
        ],
        output_text="So con ga la: 22\nSo con cho la: 14",
        page_num=8
    )

    # 9. Slide Câu hỏi tương tác 1: Dãy số range
    engine.add_quiz_slide(
        quiz_type="CÂU HỎI TƯƠNG TÁC 1: HÀM RANGE()",
        question_text="Lệnh range(3, 8) sinh ra dãy các số nguyên nào dưới đây?",
        options_dict={
            "A": "3, 4, 5, 6, 7, 8",
            "B": "3, 4, 5, 6, 7",
            "C": "4, 5, 6, 7, 8",
            "D": "0, 1, 2, 3, 4, 5, 6, 7"
        },
        correct_key="B",
        explanation="range(m, n) bắt đầu từ m và dừng lại ở n - 1. Do đó range(3, 8) bắt đầu từ 3 và kết thúc ở 7 (gồm 5 số: 3, 4, 5, 6, 7).",
        page_num=9
    )

    # 10. Slide Câu hỏi tương tác 2: Số lần lặp
    engine.add_quiz_slide(
        quiz_type="CÂU HỎI TƯƠNG TÁC 2: SỐ LẦN LẶP CỦA FOR",
        question_text="Đoạn chương trình: for i in range(10): print('Python') sẽ in ra chữ 'Python' bao nhiêu lần?",
        options_dict={
            "A": "9 lần",
            "B": "10 lần",
            "C": "11 lần",
            "D": "Vô hạn lần"
        },
        correct_key="B",
        explanation="range(10) sinh ra 10 giá trị từ 0 đến 9, do đó khối lệnh trong vòng lặp for sẽ được thực hiện đúng 10 lần.",
        page_num=10
    )

    # 11. Slide Thực hành tại phòng máy
    engine.add_content_comparison_slide(
        title="6. NHIỆM VỤ THỰC HÀNH TẠI PHÒNG MÁY (HANDS-ON LAB)",
        left_title="🎯 NHIỆM VỤ 1: TỔNG NGHỊCH ĐẢO (12 PHÚT)",
        left_points=[
            "Viết chương trình nhập số tự nhiên n từ bàn phím (SBT 20.4).",
            "Tính tổng điều hòa: S = 1 + 1/2 + 1/3 + ... + 1/n.",
            "Khởi tạo S = 0; duyệt for i in range(1, n + 1): S = S + 1/i.",
            "In tổng S làm tròn 4 chữ số thập phân.",
            "Chạy thử với n = 5 (kết quả xấp xỉ 2.2833)."
        ],
        right_title="🎯 NHIỆM VỤ 2: TÌM ƯỚC SỐ CỦA N (13 PHÚT)",
        right_points=[
            "Viết chương trình nhập số tự nhiên n từ bàn phím (SBT 20.7).",
            "Tìm và tính tổng các ước số thực sự của n (ước k < n mà n chia hết cho k).",
            "Duyệt for i in range(1, n // 2 + 1): nếu n % i == 0 thì cộng dồn.",
            "Kiểm tra với n = 6: các ước 1, 2, 3 có tổng = 6 (Số hoàn hảo!)."
        ],
        page_num=11
    )

    # 12. Slide Bài tập về nhà theo SBT
    engine.add_sbt_homework_slide(
        sbt_page_info="SBT Tin học 10 KNTT • Trang 41-43",
        exercise_items=[
            "20.1: Viết lệnh range sinh các dãy số xác định.",
            "20.2: Xác định kết quả in bình phương các số từ 0 đến 9.",
            "20.3: Tính tổng bình phương các số từ 1 đến 10.",
            "20.4: Chương trình tính tổng nghịch đảo S = 1 + 1/2 + ... + 1/n.",
            "20.5: Tính tổng tích liên tiếp S = 1*2 + 2*3 + ... + (n-1)*n.",
            "20.6: Tính tổng các số chẵn và số lẻ không vượt quá n.",
            "20.7: Tính tổng và tích các ước số thực sự của số tự nhiên n.",
            "20.8: Chương trình tính điểm tổng kết trung bình môn học có trọng số.",
            "20.9: Giải bài toán dân gian Vừa gà vừa chó (36 con, 100 chân).",
            "20.10: Giải bài toán Trăm trâu trăm cỏ bằng 2 vòng for lồng nhau.",
            "20.11 & 20.12: Bài toán gà chó và trăm trâu tổng quát."
        ],
        answer_hint_info=[
            "Đáp án của tác giả viết sách: Xem tại Trang 109 - 114 của Sách bài tập.",
            "Tra cứu lời giải tương tác: Mở Mục 8 trên website VietTeach để xem code mẫu chuẩn.",
            "Làm bài đầy đủ vào vở bài tập và lưu các file code trong thư mục thực hành."
        ],
        page_num=12
    )

    # 13. Slide Tóm tắt & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "Câu lệnh for dùng để lặp với số lần biết trước thông qua vùng lặp range().",
            "range(n) sinh từ 0 đến n - 1 (gồm n số); range(m, n) sinh từ m đến n - 1.",
            "Muốn duyệt tới số k thì cận trên phải đặt là k + 1.",
            "Khối lệnh sau for bắt buộc thụt lề 4 dấu cách; kết thúc dòng for phải có dấu hai chấm (:)."
        ],
        self_study_tasks=[
            "Hoàn thành toàn bộ 12 bài tập trong Sách bài tập Tin học 10 (Bài 20.1 đến 20.12).",
            "Thử nghiệm bài toán Trăm trâu trăm cỏ trên máy tính cá nhân.",
            "Làm bài kiểm tra trắc nghiệm 3 dạng chuẩn GDPT 2018 trên website VietTeach.",
            "Đọc trước Bài 21: 'Câu lệnh lặp while' trong SGK Tin học 10."
        ],
        page_num=13
    )

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-20-cau-lenh-lap-for.pptx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong bai giang PowerPoint tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai20_presentation()
