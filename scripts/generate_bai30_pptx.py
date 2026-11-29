# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 30: Kiểm thử và gỡ lỗi chương trình (Tin học 10 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_bai30_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 30",
        lesson_title="KIỂM THỬ VÀ GỠ LỖI CHƯƠNG TRÌNH",
        topic_title="CHỦ ĐỀ 5: GIẢI QUYẾT VẤN ĐỀ VỚI SỰ TRỢ GIÚP CỦA MÁY TÍNH (PYTHON)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Hiểu rõ mục đích của kiểm thử chương trình (Software Testing): phát hiện lỗi hiện tại và phòng ngừa lỗi trong tương lai (SBT 30.1).",
            "Nắm vững nguyên lý kiểm thử: kiểm thử chỉ phát hiện sự tồn tại của lỗi, không thể chứng minh chương trình đúng với mọi dữ liệu (SBT 30.2).",
            "Nắm vững phương pháp thiết kế bộ dữ liệu test: dữ liệu ngẫu nhiên, dữ liệu thông thường và dữ liệu vùng biên (Boundary Testing - SBT 30.5, 30.6).",
            "Làm chủ 2 kỹ thuật gỡ lỗi (Debugging) cốt lõi: In dữ liệu trung gian (Printline) và Sử dụng điểm dừng (Breakpoint) trong IDE (SBT 30.4, 30.7, 30.8)."
        ],
        skills_list=[
            "Thiết kế các bộ test case bao phủ các trường hợp biên (số âm, 0, số cực lớn, chuỗi rỗng).",
            "Chèn các câu lệnh print() thông minh để theo dõi biến trung gian và luồng rẽ nhánh.",
            "Đặt điểm dừng Breakpoint và sử dụng chức năng Debugger để chạy từng bước (Step Over, Step Into).",
            "Khắc phục triệt để lỗi ngoại lệ ZeroDivisionError và cài đặt thuật toán chèn sắp xếp khi nhập (SBT 30.3, 30.9)."
        ],
        qualities_list=[
            "Tác phong kỹ thuật viên chuyên nghiệp, luôn chủ động kiểm thử trước khi phát hành.",
            "Tư duy phản biện và tinh thần cẩn trọng trước các trường hợp dữ liệu biên bất thường."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text=(
            "Bạn An viết xong một phần mềm tính điểm trung bình cho lớp học (SBT 30.2):\n\n"
            "• An tạo ra 20 bộ dữ liệu test với điểm số của học sinh từ 5 đến 10 điểm.\n"
            "• Chương trình chạy đúng 100% với cả 20 bộ dữ liệu này.\n"
            "• An tự tin kết luận: 'Chương trình của mình đã hoàn hảo, không còn bất kỳ lỗi nào!'.\n\n"
            "Tuy nhiên, khi mang phần mềm cho cô giáo dùng, cô nhập danh sách có học sinh nghỉ học (0 điểm) hoặc học sinh vắng thi thì phần mềm lập tức bị văng và báo lỗi chia cho 0!"
        ),
        question_text="Có thể kết luận chương trình hết lỗi khi nó chạy đúng với tất cả các bộ dữ liệu test đã tạo hay chưa?",
        options_list=[
            "A. Đã có thể kết luận hết lỗi 100%",
            "B. Chưa thể kết luận, vì kiểm thử chỉ phát hiện lỗi chứ không chứng minh tính đúng đắn tuyệt đối",
            "C. Tuỳ thuộc vào ngôn ngữ lập trình",
            "D. Chỉ cần chạy đúng 3 bộ test là đủ"
        ],
        page_num=3
    )

    # 4. Slide Khám phá 1: Mục đích & Nguyên lý kiểm thử (Testing)
    engine.add_content_comparison_slide(
        title="1. MỤC ĐÍCH & NGUYÊN LÝ KIỂM THỬ CHƯƠNG TRÌNH",
        left_title="🎯 MỤC ĐÍCH CỦA KIỂM THỬ (SBT 30.1)",
        left_points=[
            "Tìm ra các lỗi (bugs) tiềm ẩn trong mã nguồn trước khi đưa vào sử dụng thực tế.",
            "Phòng ngừa và ngăn chặn các lỗi phát sinh trong tương lai khi mở rộng chương trình.",
            "Đảm bảo chương trình xử lý an toàn và tin cậy trong mọi tình huống dữ liệu đầu vào."
        ],
        right_title="⚖️ NGUYÊN LÝ DIJKSTRA (SBT 30.2)",
        right_points=[
            "'Kiểm thử chương trình chỉ có thể chứng minh sự HIỆN DIỆN CỦA LỖI, chứ không thể chứng minh SỰ VẮNG MẶT CỦA LỖI' (Edsger W. Dijkstra).",
            "Dù đã thử 1000 bộ test đúng, vẫn có thể có bộ test thứ 1001 làm chương trình bị lỗi!",
            "Do đó, không bao giờ được chủ quan kết luận chương trình đã hết lỗi tuyệt đối."
        ],
        page_num=4
    )

    # 5. Slide Khám phá 2: Thiết kế bộ dữ liệu test & Kiểm thử biên
    engine.add_code_terminal_slide(
        title="2. THIẾT KẾ BỘ TEST CASE & KIỂM THỬ VÙNG BIÊN",
        code_snippet=(
            "# BÀI TOÁN: Nhập số tự nhiên x >= 0 và tính căn bậc hai math.sqrt(x)\n"
            "import math\n"
            "\n"
            "# 1. Dữ liệu thông thường (Normal test):\n"
            "# x = 4 -> 2.0; x = 25 -> 5.0 (chạy trơn tru)\n"
            "\n"
            "# 2. Dữ liệu VÙNG BIÊN (Boundary test) (SBT 30.5, 30.6):\n"
            "# Biên dưới: x = 0 -> math.sqrt(0) = 0.0\n"
            "# Sát biên: x = 0.00001 -> 0.00316\n"
            "# Biên ngoài (không hợp lệ): x = -1 -> ValueError: math domain error!\n"
            "# Biên cực lớn: x = 10**12 -> 1000000.0\n"
            "\n"
            "# Quy tắc phòng thủ: Luôn kiểm tra biên trước khi tính toán\n"
            "def can_bac_hai_an_toan(x):\n"
            "    if x < 0: return 'Lỗi: Không tính căn số âm'\n"
            "    return math.sqrt(x)"
        ),
        explanation_list=[
            "SBT 30.5: Bộ test cần được sinh ngẫu nhiên và đặc biệt phải phủ kín các trường hợp biên của bài toán.",
            "SBT 30.6: Với miền x >= 0, vùng biên quan trọng nhất là x = 0, x ở lân cận 0 (0.001 hoặc số âm gần 0) và x cực lớn.",
            "Hơn 80% lỗi phần mềm thực tế xuất hiện tại các điểm biên (Off-by-one, chia cho 0, số âm)."
        ],
        output_text="can_bac_hai_an_toan(0) = 0.0\ncan_bac_hai_an_toan(-4) = Lỗi: Không tính căn số âm",
        page_num=5
    )

    # 6. Slide Khám phá 3: Kỹ thuật in thông số trung gian (Printline)
    engine.add_code_terminal_slide(
        title="3. GỠ LỖI BẰNG IN THÔNG SỐ TRUNG GIAN (PRINTLINE)",
        code_snippet=(
            "# BÀI TOÁN: Nhập học sinh và lọc các bạn béo phì (SBT 30.10)\n"
            "def bmi(m, h):\n"
            "    return m / (h * h)\n"
            "\n"
            "danh_sach = [\n"
            "    ['Nam', 68, 1.70],\n"
            "    ['Hoa', 45, 1.55],\n"
            "    ['Tuấn', 85, 1.72]\n"
            "]\n"
            "\n"
            "beo_phi = []\n"
            "for hs in danh_sach:\n"
            "    ten, mass, h = hs[0], hs[1], hs[2]\n"
            "    chi_so = bmi(mass, h)\n"
            "    # [PRINTLINE DEBUG]: In giá trị trung gian để theo dõi\n"
            "    print(f'[DEBUG] Học sinh: {ten} | Cân nặng: {mass} | Cao: {h} | BMI: {chi_so:.2f}')\n"
            "    if chi_so > 25: beo_phi.append(ten)\n"
            "\n"
            "print('Danh sách béo phì:', beo_phi)"
        ),
        explanation_list=[
            "SBT 30.8, 30.10: In thông số trung gian là phương pháp đơn giản nhưng cực kỳ hiệu quả để quan sát biến biến đổi qua từng vòng lặp.",
            "Giúp người lập trình biết ngay dòng lệnh nào tính toán sai hoặc nhánh if nào không được kích hoạt.",
            "Sau khi chương trình hoàn thiện và hết lỗi, ta có thể xoá bỏ hoặc tắt các lệnh print debug."
        ],
        output_text="[DEBUG] Học sinh: Nam | Cân nặng: 68 | Cao: 1.7 | BMI: 23.53\n[DEBUG] Học sinh: Hoa | Cân nặng: 45 | Cao: 1.55 | BMI: 18.73\n[DEBUG] Học sinh: Tuấn | Cân nặng: 85 | Cao: 1.72 | BMI: 28.73\nDanh sách béo phì: ['Tuấn']",
        page_num=6
    )

    # 7. Slide Khám phá 4: Công cụ điểm dừng Breakpoint trong IDE
    engine.add_content_comparison_slide(
        title="4. CÔNG CỤ ĐIỂM DỪNG (BREAKPOINT) TRONG IDE",
        left_title="🔴 KHÁI NIỆM ĐIỂM DỪNG (SBT 30.4)",
        left_points=[
            "Là vị trí trong mã nguồn mà khi chạy chế độ Debug, chương trình sẽ TẠM DỪNG LẠI tại đó.",
            "Trong lúc tạm dừng, người lập trình có thể kiểm tra giá trị của tất cả các biến trên bộ nhớ RAM.",
            "Có thể điều khiển chương trình chạy tiếp từng dòng một (Step Over, Step Into).",
            "Phần mềm lập trình cho phép tạo KHÔNG HẠN CHẾ số lượng điểm dừng (SBT 30.7)."
        ],
        right_title="🛠️ BA PHƯƠNG PHÁP KIỂM THỬ CHÍNH (SBT 30.8)",
        right_points=[
            "1. In dữ liệu trung gian (Printline debugging) (A).",
            "2. Sinh các bộ dữ liệu test bao phủ biên (C).",
            "3. Tạo điểm dừng Breakpoint để quan sát biến (E).",
            "Lưu ý: Viết chú thích (B) hay đặt tên biến (D) là phong cách viết mã sạch, không phải là phương pháp kiểm thử!"
        ],
        page_num=7
    )

    # 8. Slide Thuật toán: Sắp xếp chèn trực tiếp khi nhập dữ liệu (SBT 30.9)
    engine.add_code_terminal_slide(
        title="5. THUẬT TOÁN CHÈN SẮP XẾP KHI NHẬP (SBT 30.9)",
        code_snippet=(
            "# Nhập n số và chèn ngay vào vị trí đúng để dãy luôn tăng dần (SBT 30.9)\n"
            "A = []\n"
            "du_lieu_nhap = [15, 8, 42, 4, 23]  # Giả lập nhập từ bàn phím\n"
            "\n"
            "for num in du_lieu_nhap:\n"
            "    k = 0\n"
            "    # Tìm vị trí k đầu tiên mà A[k] >= num\n"
            "    while k < len(A) and A[k] < num:\n"
            "        k += 1\n"
            "    # Chèn phần tử num vào đúng vị trí k\n"
            "    A.insert(k, num)\n"
            "    # In trung gian kiểm thử trạng thái danh sách sau mỗi lần chèn:\n"
            "    print(f'Sau khi chèn {num:2d} tại vị trí {k}: {A}')\n"
            "\n"
            "print('Kết quả cuối cùng:', A)"
        ),
        explanation_list=[
            "SBT 30.9: Thuật toán chèn trực tiếp (Insertion Sort): Mỗi khi nhận được số mới num, ta quét tìm vị trí k thích hợp rồi dùng A.insert(k, num).",
            "Dãy luôn luôn duy trì tính chất tăng dần qua mọi bước lặp.",
            "In trung gian qua từng bước giúp học sinh hiểu sâu sắc cơ chế dịch chuyển của thuật toán chèn."
        ],
        output_text="Sau khi chèn 15 tại vị trí 0: [15]\nSau khi chèn  8 tại vị trí 0: [8, 15]\nSau khi chèn 42 tại vị trí 2: [8, 15, 42]\nSau khi chèn  4 tại vị trí 0: [4, 8, 15, 42]\nSau khi chèn 23 tại vị trí 3: [4, 8, 15, 23, 42]\nKết quả cuối cùng: [4, 8, 15, 23, 42]",
        page_num=8
    )

    # 9. Slide Luyện tập: Câu hỏi trắc nghiệm 1
    engine.add_quiz_slide(
        quiz_type="LUYỆN TẬP NHANH - CÂU HỎI 1 (SBT 30.3)",
        question_text="Khi chương trình chạy bị lỗi ZeroDivisionError, phương án sửa lỗi nào dưới đây là đúng đắn nhất?",
        options_dict={
            "A": "Đây là lỗi không thể sửa được, phải viết lại từ đầu.",
            "B": "Xoá bỏ hoàn toàn câu lệnh thực hiện phép chia khỏi chương trình.",
            "C": "Thay thế phép chia bằng phép toán cộng trừ khác.",
            "D": "Tìm hiểu nguyên nhân vì sao mẫu số lại bằng 0, bổ sung lệnh if kiểm tra mẫu khác 0 trước khi chia."
        },
        correct_key="D",
        explanation="ZeroDivisionError xảy ra khi mẫu số nhận giá trị 0. Cách khắc phục chuẩn mực trong lập trình là đặt điều kiện rẽ nhánh kiểm tra: if mau_so != 0 thì mới thực hiện phép chia, ngược lại đưa ra thông báo dữ liệu không hợp lệ. Đáp án đúng là D.",
        page_num=9
    )

    # 10. Slide Luyện tập: Câu hỏi trắc nghiệm 2
    engine.add_quiz_slide(
        quiz_type="LUYỆN TẬP NHANH - CÂU HỎI 2 (SBT 30.7)",
        question_text="Trong phần mềm soạn thảo lập trình (IDE), người lập trình có thể tạo bao nhiêu điểm dừng (breakpoint)?",
        options_dict={
            "A": "Tối đa 1 điểm dừng.",
            "B": "Tối đa 5 điểm dừng.",
            "C": "Không hạn chế số lượng điểm dừng.",
            "D": "Tối đa 10 điểm dừng."
        },
        correct_key="C",
        explanation="Các IDE hiện đại (như VS Code, PyCharm, IDLE...) cho phép lập trình viên đặt bao nhiêu điểm dừng Breakpoint tuỳ ý tại bất kỳ dòng lệnh nào cần theo dõi, không có giới hạn số lượng. Đáp án đúng là C.",
        page_num=10
    )

    # 11. Slide Thực hành tại phòng máy
    engine.add_content_comparison_slide(
        title="6. NHIỆM VỤ THỰC HÀNH TẠI PHÒNG MÁY (HANDS-ON LAB)",
        left_title="🎯 NHIỆM VỤ 1: CHÈN SẮP XẾP & PRINT DEBUG (12 PHÚT)",
        left_points=[
            "Cài đặt chương trình nhập n số và dùng A.insert(k, num) để sắp xếp dãy luôn tăng dần (SBT 30.9).",
            "Chèn các câu lệnh print('[DEBUG]...') theo dõi chỉ số k và mảng A sau mỗi bước.",
            "Kiểm thử với các bộ test: dãy tăng dần sẵn, dãy giảm dần, dãy có số trùng nhau.",
            "Lưu tệp: sap_xep_chen_debug.py."
        ],
        right_title="🎯 NHIỆM VỤ 2: KIỂM THỬ BỘ DỮ LIỆU BMI (13 PHÚT)",
        right_points=[
            "Viết chương trình tính BMI học sinh từ danh sách (SBT 30.10).",
            "Thiết kế 4 bộ test kiểm thử biên: cân nặng bình thường, chiều cao cực thấp, chiều cao = 0 (gây ZeroDivisionError), số âm.",
            "Bổ sung câu lệnh rẽ nhánh if để ngăn chặn triệt để lỗi chia cho 0.",
            "Lưu tệp: kiem_thu_bmi.py."
        ],
        page_num=11
    )

    # 12. Slide Bài tập về nhà theo SBT
    engine.add_sbt_homework_slide(
        sbt_page_info="SBT Tin học 10 KNTT • Trang 61-63",
        exercise_items=[
            "30.1: Mục đích của kiểm thử phần mềm (phát hiện lỗi và phòng ngừa).",
            "30.2: Nguyên lý kiểm thử: không chứng minh được tính đúng đắn tuyệt đối.",
            "30.3: Xử lý và phòng chống lỗi ngoại lệ ZeroDivisionError.",
            "30.4: Ý nghĩa của điểm dừng Breakpoint trong quá trình gỡ lỗi.",
            "30.5: Các tính chất của bộ dữ liệu test (ngẫu nhiên và phủ kín vùng biên).",
            "30.6: Xác định dữ liệu vùng biên cho miền giá trị x >= 0.",
            "30.7: Số lượng điểm dừng Breakpoint trong IDE (không hạn chế).",
            "30.8: Ba phương pháp kiểm thử cốt lõi: Printline, Test case, Breakpoint.",
            "30.9: Cài đặt thuật toán sắp xếp chèn trực tiếp khi nhập dữ liệu.",
            "30.10: Chèn lệnh in giá trị trung gian theo dõi bài toán lọc BMI béo phì."
        ],
        answer_hint_info=[
            "Đáp án của tác giả viết sách: Xem tại Trang 130 - 131 của Sách bài tập Tin học 10.",
            "Tra cứu tương tác & Lời giải chi tiết: Mở Mục 8 trên trang web bài giảng VietTeach.",
            "Kỹ năng cốt lõi: Làm chủ kỹ thuật Printline debugging và thiết kế bộ test case biên toàn diện."
        ],
        page_num=12
    )

    # 13. Slide Tóm tắt & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "Kiểm thử để phát hiện lỗi và phòng ngừa lỗi trong tương lai.",
            "Luôn kiểm thử với các trường hợp dữ liệu vùng biên (0, số âm, cực lớn).",
            "Dùng printline để in giá trị trung gian của biến trong các vòng lặp.",
            "Sử dụng điểm dừng Breakpoint trong IDE để quan sát trạng thái bộ nhớ."
        ],
        self_study_tasks=[
            "Hoàn thành toàn bộ 10 bài tập trong Sách bài tập Tin học 10 (Bài 30.1 đến 30.10).",
            "Thực hành đặt Breakpoint và chạy chế độ Debug trên phần mềm VS Code / PyCharm.",
            "Làm bài kiểm tra trắc nghiệm 3 dạng chuẩn GDPT 2018 trên website VietTeach.",
            "Đọc trước Bài 31: 'Thực hành viết chương trình đơn giản' (Cài đặt thuật toán sắp xếp chèn hoàn chỉnh)."
        ],
        page_num=13
    )

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-30-kiem-thu-va-go-loi-chuong-trinh.pptx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong bai giang PowerPoint tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai30_presentation()
