# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 29: Nhận biết lỗi chương trình (Tin học 10 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_bai29_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 29",
        lesson_title="NHẬN BIẾT LỖI CHƯƠNG TRÌNH",
        topic_title="CHỦ ĐỀ 5: GIẢI QUYẾT VẤN ĐỀ VỚI SỰ TRỢ GIÚP CỦA MÁY TÍNH (PYTHON)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Phân loại chính xác 3 nhóm lỗi lập trình cơ bản trong Python: Lỗi cú pháp (SyntaxError), Lỗi ngoại lệ khi chạy (Exception/Runtime) và Lỗi ngữ nghĩa / logic (Logic/Semantic Error).",
            "Nhận diện nguyên nhân và đọc hiểu các thông báo lỗi ngoại lệ phổ biến: TypeError, NameError, IndexError, ValueError, ZeroDivisionError.",
            "Phân biệt rõ: Lỗi ngoại lệ làm dừng chương trình ngay lập tức, trong khi lỗi logic chương trình vẫn chạy hết nhưng cho kết quả sai (SBT 29.6, 29.10).",
            "Nắm vững các kịch bản phát sinh lỗi tiềm ẩn khi nhập liệu và gọi hàm chưa định nghĩa (SBT 29.11)."
        ],
        skills_list=[
            "Đọc và giải mã thông báo lỗi tiếng Anh (Traceback) của trình thông dịch Python.",
            "Xác định đúng dòng lệnh gây lỗi và bản chất loại lỗi (SyntaxError, TypeError, IndexError...).",
            "Sửa lỗi cú pháp và kiểm soát lỗi nhập liệu dữ liệu số bằng ép kiểu phù hợp.",
            "Kiểm tra tính đúng đắn logic của thuật toán (sắp xếp, kiểm tra số nguyên tố, phân loại hợp số)."
        ],
        qualities_list=[
            "Tính kiên nhẫn, điềm tĩnh và thái độ tích cực khi đối mặt với lỗi chương trình.",
            "Tác phong lập trình cẩn trọng, luôn lường trước các trường hợp nhập sai dữ liệu."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text=(
            "Một học sinh viết đoạn mã nhân đôi số tự nhiên nhập từ bàn phím (SBT 29.6):\n\n"
            "n = input('Nhập số tự nhiên n: ')\n"
            "k = int(input('Nhập số lần nhân lên: '))\n"
            "print('Kết quả là:', n * k)\n\n"
            "Khi chạy thử, học sinh nhập n = 5 và k = 3.\n"
            "Thay vì nhận được 15, màn hình lại in ra: '555'!\n\n"
            "Chương trình không hề báo lỗi màu đỏ, chạy rất trơn tru từ đầu đến cuối nhưng kết quả lại hoàn toàn sai! Đây là loại lỗi gì?"
        ),
        question_text="Lỗi chương trình vẫn chạy từ đầu đến cuối nhưng cho ra kết quả sai thuộc loại lỗi nào?",
        options_list=[
            "A. Lỗi cú pháp (SyntaxError)",
            "B. Lỗi ngoại lệ (Exception / Runtime Error)",
            "C. Lỗi logic / Ngữ nghĩa (Logic / Semantic Error)",
            "D. Không phải là lỗi của lập trình viên"
        ],
        page_num=3
    )

    # 4. Slide Khám phá 1: Ba loại lỗi cơ bản trong Python
    engine.add_content_comparison_slide(
        title="1. BA NHÓM LỖI CƠ BẢN TRONG LẬP TRÌNH PYTHON",
        left_title="🔴 LỖI CÚ PHÁP & LỖI NGOẠI LỆ",
        left_points=[
            "1. LỖI CÚ PHÁP (SyntaxError):\n• Sai quy tắc ngữ pháp của Python: thiếu dấu :, sai thụt lề, tên biến bắt đầu bằng chữ số (ví dụ 123ab = ... - SBT 29.2).\n• Trình thông dịch phát hiện ngay trước khi chạy.",
            "2. LỖI NGOẠI LỆ (Exceptions / Runtime):\n• Cú pháp đúng nhưng gặp thao tác bất khả thi khi thực thi (SBT 29.3).\n• Chương trình DỪNG NGAY LẬP TỨC và xuất thông báo ngoại lệ màu đỏ."
        ],
        right_title="🟡 LỖI LOGIC / LỖI NGỮ NGHĨA",
        right_points=[
            "3. LỖI NGỮ NGHĨA / LOGIC (Semantic / Logic Error):\n• Chương trình hoàn toàn KHÔNG BỊ DỪNG, chạy trơn tru đến lệnh cuối cùng.\n• Tuy nhiên KẾT QUẢ ĐẦU RA BỊ SAI so với yêu cầu thuật toán thực tế (SBT 29.6, 29.10).\n• Đây là loại lỗi NGUY HIỂM VÀ KHÓ PHÁT HIỆN NHẤT vì máy tính không thể tự cảnh báo lỗi cú pháp hay ngoại lệ."
        ],
        page_num=4
    )

    # 5. Slide Khám phá 2: Các lỗi ngoại lệ phổ biến (TypeError, NameError, IndexError)
    engine.add_code_terminal_slide(
        title="2. CÁC MÃ LỖI NGOẠI LỆ THƯỜNG GẶP (PHẦN 1)",
        code_snippet=(
            "# 1. TypeError: Sai kiểu dữ liệu (SBT 29.1, 29.7)\n"
            "# A = list(12)  # TypeError: 'int' object is not iterable\n"
            "# def f(x, y): return x + y\n"
            "# f(10)         # TypeError: missing 1 required positional argument\n"
            "\n"
            "# 2. NameError: Tên biến/hàm chưa định nghĩa (SBT 29.5)\n"
            "# Print('Hi')   # NameError: name 'Print' is not defined (viết hoa P)\n"
            "\n"
            "# 3. IndexError: Vượt quá chỉ số mảng/xâu (SBT 29.4, 29.8)\n"
            "# s = 'abc'; print(s[10])  # IndexError: string index out of range\n"
            "# A = [1, 2, 3]\n"
            "# for i in range(4): print(A[i])  # IndexError khi i = 3\n"
            "print('Tất cả các lỗi trên đều là LỖI NGOẠI LỆ (Runtime Exceptions) làm dừng chương trình!')"
        ),
        explanation_list=[
            "TypeError: Thao tác không áp dụng được cho kiểu dữ liệu (gọi list() trên số nguyên, gọi hàm thiếu đối số, cộng chuỗi với số).",
            "NameError: Sử dụng biến hoặc hàm chưa khai báo (phổ biến nhất là gõ sai chính tả hoặc gõ chữ hoa Print thay vì print).",
            "IndexError: Truy cập chỉ số nằm ngoài giới hạn [0, len-1] của chuỗi hoặc danh sách."
        ],
        output_text="Tất cả các lỗi trên đều là LỖI NGOẠI LỆ (Runtime Exceptions) làm dừng chương trình!",
        page_num=5
    )

    # 6. Slide Khám phá 3: Lỗi ValueError & ZeroDivisionError
    engine.add_code_terminal_slide(
        title="3. CÁC MÃ LỖI NGOẠI LỆ THƯỜNG GẶP (PHẦN 2)",
        code_snippet=(
            "# 1. ValueError: Đúng kiểu nhưng giá trị không chuyển đổi được (SBT 29.9)\n"
            "# n = int('1.5')  # ValueError: invalid literal for int() with base 10: '1.5'\n"
            "# n = int('abc')  # ValueError: invalid literal for int() with base 10: 'abc'\n"
            "# Cách sửa: dùng float('1.5') nếu muốn nhập số thực\n"
            "\n"
            "# 2. ZeroDivisionError: Phép chia cho số 0\n"
            "# x = 10 / 0      # ZeroDivisionError: division by zero\n"
            "# Cách sửa: bổ sung lệnh if mau_so != 0 trước khi thực hiện phép chia\n"
            "\n"
            "print('Chuyển đổi an toàn:', float('1.5'), 'và tránh chia cho 0 bằng if!')"
        ),
        explanation_list=[
            "ValueError: Hàm int() chỉ ép được chuỗi chứa các chữ số nguyên ('15', '-4'). Nếu nhập '1.5' hoặc chữ cái thì Python báo ValueError.",
            "ZeroDivisionError: Lỗi toán học cơ bản khi thực hiện phép chia / hoặc lấy dư % với số chia bằng 0.",
            "Quy tắc phòng thủ: Luôn kiểm tra điều kiện dữ liệu đầu vào trước khi tính toán."
        ],
        output_text="Chuyển đổi an toàn: 1.5 và tránh chia cho 0 bằng if!",
        page_num=6
    )

    # 7. Slide Phân tích tình huống: Nhận biết lỗi ngữ nghĩa / logic
    engine.add_code_terminal_slide(
        title="4. PHÂN TÍCH LỖI LOGIC & LỖI NGỮ NGHĨA (SBT 29.6, 29.10)",
        code_snippet=(
            "# TÌNH HUỐNG 1: Nhân chuỗi thay vì nhân số (SBT 29.6)\n"
            "n_str = '5'\n"
            "k = 3\n"
            "print('Sai ngữ nghĩa:', n_str * k)        # In ra '555'\n"
            "print('Đúng logic:', int(n_str) * k)       # In ra 15\n"
            "\n"
            "# TÌNH HUỐNG 2: Thuật toán sắp xếp sai logic (SBT 29.10)\n"
            "A_goc = [3, 1, 8, 10, 5]\n"
            "A_sai = [1, 3, 8, 5, 10]  # Số 8 đứng trước số 5 -> Lỗi logic!\n"
            "A_dung = sorted(A_goc)     # [1, 3, 5, 8, 10]\n"
            "print('Mảng sắp xếp đúng:', A_dung)"
        ),
        explanation_list=[
            "SBT 29.6: Lệnh input() luôn trả về chuỗi str. Toán tử * giữa chuỗi và số nguyên là phép lặp lại chuỗi (nhân bản), không phải phép nhân số học. Cần ép int(n) để sửa lỗi.",
            "SBT 29.10: Mảng [1, 3, 8, 5, 10] chưa tăng dần vì 8 > 5. Chương trình chạy không báo lỗi nhưng thuật toán bị sai logic.",
            "Lỗi logic đòi hỏi người lập trình phải kiểm thử bằng các bộ dữ liệu test cụ thể."
        ],
        output_text="Sai ngữ nghĩa: 555\nĐúng logic: 15\nMảng sắp xếp đúng: [1, 3, 5, 8, 10]",
        page_num=7
    )

    # 8. Slide Tình huống tổng hợp: Phân tích kịch bản sinh lỗi (SBT 29.11)
    engine.add_code_terminal_slide(
        title="5. KỊCH BẢN PHÁT SINH LỖI TIỀM ẨN (SBT 29.11)",
        code_snippet=(
            "# Đoạn mã kiểm tra số nguyên tố và phân loại hợp số:\n"
            "# 1. n = int(input('Nhập số nguyên n: '))\n"
            "# 2. if prime(n):\n"
            "# 3.     print(n, 'là số nguyên tố')\n"
            "# 4. else:\n"
            "# 5.     print(n, 'là hợp số')\n"
            "\n"
            "# PHÂN TÍCH CÁC NGUY CƠ LỖI (SBT 29.11):\n"
            "# • Lỗi 1: Người dùng nhập 'abc' hoặc '3.14' -> Lỗi ValueError tại dòng 1.\n"
            "# • Lỗi 2: Nếu chưa định nghĩa hàm prime(n) -> Lỗi NameError tại dòng 2.\n"
            "# • Lỗi 3: Nếu nhập n = 1 hoặc 0 -> In ra 'là hợp số' -> LỖI LOGIC TOÁN HỌC!\n"
            "#   (Vì 0 và 1 không phải là số nguyên tố và cũng không phải là hợp số!)"
        ),
        explanation_list=[
            "Một đoạn mã ngắn 5 dòng có thể tiềm ẩn cả 3 loại lỗi:",
            "1. Lỗi ngoại lệ nhập liệu (ValueError) khi dữ liệu không phải số nguyên.",
            "2. Lỗi ngoại lệ môi trường (NameError) nếu thiếu định nghĩa hàm.",
            "3. Lỗi logic toán học tại nhánh else: không phân biệt số <= 1 với hợp số."
        ],
        output_text="Phân tích hoàn tất: Luôn kiểm tra biên và phân loại điều kiện đầy đủ!",
        page_num=8
    )

    # 9. Slide Luyện tập: Câu hỏi trắc nghiệm 1
    engine.add_quiz_slide(
        quiz_type="LUYỆN TẬP NHANH - CÂU HỎI 1 (SBT 29.2)",
        question_text="Lệnh: 123ab = [1, 2, 3] sẽ phát sinh loại lỗi nào trong Python?",
        options_dict={
            "A": "Lỗi cú pháp (SyntaxError)",
            "B": "Lỗi ngoại lệ (TypeError)",
            "C": "Lỗi ngoại lệ (ValueError)",
            "D": "Không có lỗi"
        },
        correct_key="A",
        explanation="Trong quy tắc định danh của Python, tên biến bắt buộc phải bắt đầu bằng chữ cái hoặc dấu gạch dưới _, không bao giờ được bắt đầu bằng chữ số. Lệnh 123ab = ... vi phạm quy tắc này nên trình biên dịch thông báo lỗi cú pháp: SyntaxError: invalid decimal literal ngay trước khi chạy. Đáp án đúng là A.",
        page_num=9
    )

    # 10. Slide Luyện tập: Câu hỏi trắc nghiệm 2
    engine.add_quiz_slide(
        quiz_type="LUYỆN TẬP NHANH - CÂU HỎI 2 (SBT 29.8)",
        question_text="Cho chuỗi s = 'abc'. Lệnh gọi s[10] sẽ phát sinh mã lỗi ngoại lệ nào?",
        options_dict={
            "A": "SyntaxError",
            "B": "NameError",
            "C": "TypeError",
            "D": "IndexError"
        },
        correct_key="D",
        explanation="Chuỗi s có độ dài bằng 3, gồm các chỉ số hợp lệ là 0, 1, 2. Khi gọi s[10], chỉ số 10 vượt quá giới hạn của chuỗi nên Python phát sinh ngoại lệ: IndexError: string index out of range. Đáp án đúng là D.",
        page_num=10
    )

    # 11. Slide Thực hành tại phòng máy
    engine.add_content_comparison_slide(
        title="6. NHIỆM VỤ THỰC HÀNH TẠI PHÒNG MÁY (HANDS-ON LAB)",
        left_title="🎯 NHIỆM VỤ 1: CHẨN ĐOÁN LỖI NGOẠI LỆ (12 PHÚT)",
        left_points=[
            "Chạy thử các lệnh gây lỗi trong SBT 29.1, 29.4, 29.5, 29.8, 29.9 trên màn hình IDLE.",
            "Quan sát dòng thông báo Traceback và ghi nhận mã lỗi: TypeError, IndexError, NameError, ValueError.",
            "Sửa lại các dòng lệnh để chương trình chạy thành công không bị dừng đột ngột.",
            "Lưu tệp: chandoan_loi.py."
        ],
        right_title="🎯 NHIỆM VỤ 2: PHÁT HIỆN & KHẮC PHỤC LỖI LOGIC (13 PHÚT)",
        right_points=[
            "Chạy đoạn mã nhân số n * k (SBT 29.6) và quan sát hiện tượng nhân bản chuỗi.",
            "Sửa mã nguồn bằng cách ép kiểu n = int(input(...)).",
            "Cài đặt hoàn chỉnh chương trình phân loại số nguyên tố, hợp số và các số đặc biệt (0, 1, số âm) để khắc phục lỗi logic của SBT 29.11.",
            "Lưu tệp: sua_loi_logic.py."
        ],
        page_num=11
    )

    # 12. Slide Bài tập về nhà theo SBT
    engine.add_sbt_homework_slide(
        sbt_page_info="SBT Tin học 10 KNTT • Trang 59-61",
        exercise_items=[
            "29.1: Xác định loại lỗi khi gọi hàm list(12) (TypeError).",
            "29.2: Lỗi đặt tên biến bắt đầu bằng số 123ab (SyntaxError).",
            "29.3: Bản chất của lỗi ngoại lệ (dừng chương trình khi thực thi).",
            "29.4: Phân tích lỗi duyệt vòng lặp vượt biên IndexError.",
            "29.5: Phân tích lỗi viết hoa chữ cái Print (NameError).",
            "29.6: Phân tích lỗi ngữ nghĩa nhân chuỗi n * k khi quên ép kiểu.",
            "29.7: Xác định mã lỗi thiếu đối số khi gọi hàm (TypeError).",
            "29.8: Xác định mã lỗi truy cập chỉ số vượt quá phạm vi s[10] (IndexError).",
            "29.9: Nhập 1.5 vào hàm int() phát sinh lỗi ValueError.",
            "29.10: Phát hiện lỗi logic trong thuật toán sắp xếp mảng.",
            "29.11: Nhận diện 3 nguy cơ lỗi tiềm ẩn trong bài toán phân loại số nguyên tố."
        ],
        answer_hint_info=[
            "Đáp án của tác giả viết sách: Xem tại Trang 129 - 130 của Sách bài tập Tin học 10.",
            "Tra cứu tương tác & Lời giải chi tiết: Mở Mục 8 trên trang web bài giảng VietTeach.",
            "Kỹ năng cốt lõi: Đọc hiểu thông báo lỗi tiếng Anh và phân biệt rạch ròi giữa ngoại lệ và lỗi logic."
        ],
        page_num=12
    )

    # 13. Slide Tóm tắt & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "Lỗi cú pháp: phát hiện trước khi chạy (SyntaxError).",
            "Lỗi ngoại lệ: dừng chương trình khi đang chạy (TypeError, NameError, IndexError, ValueError, ZeroDivisionError).",
            "Lỗi logic: chương trình chạy hết nhưng kết quả sai.",
            "Đọc kỹ thông báo Traceback để tìm đúng dòng gây lỗi."
        ],
        self_study_tasks=[
            "Hoàn thành toàn bộ 11 bài tập trong Sách bài tập Tin học 10 (Bài 29.1 đến 29.11).",
            "Luyện tập tạo ra các đoạn code cố tình gây lỗi ngoại lệ và tự đọc thông báo Traceback.",
            "Làm bài kiểm tra trắc nghiệm 3 dạng chuẩn GDPT 2018 trên website VietTeach.",
            "Đọc trước Bài 30: 'Kiểm thử và gỡ lỗi chương trình' (Phương pháp in giá trị trung gian và dùng điểm dừng Breakpoint)."
        ],
        page_num=13
    )

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-29-nhan-biet-loi-chuong-trinh.pptx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong bai giang PowerPoint tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai29_presentation()
