# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 26: Hàm trong Python (Tin học 10 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_bai26_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 26",
        lesson_title="HÀM TRONG PYTHON",
        topic_title="CHỦ ĐỀ 5: GIẢI QUYẾT VẤN ĐỀ VỚI SỰ TRỢ GIÚP CỦA MÁY TÍNH (PYTHON)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Hiểu khái niệm hàm (chương trình con) trong lập trình và lợi ích của việc sử dụng hàm để tái sử dụng mã nguồn.",
            "Nắm vững cú pháp khai báo và định nghĩa hàm với từ khoá def, quy tắc thụt lề khối lệnh.",
            "Phân biệt rõ ràng hàm có giá trị trả lại (dùng return) và hàm không trả lại giá trị (thủ tục, trả về None).",
            "Nắm vững quy tắc đặt tên hàm: phân biệt hàm có sẵn (built-in) và hàm tự định nghĩa, không đặt tên trùng với từ khoá hệ thống."
        ],
        skills_list=[
            "Biết cách tự định nghĩa hàm thực hiện một chức năng cụ thể và gọi hàm trong chương trình chính.",
            "Sử dụng thành thạo từ khoá return để trả lại kết quả (kể cả trả lại nhiều giá trị cùng lúc dạng tuple).",
            "Cài đặt các hàm toán học: nhập dữ liệu, đếm ước số, tính tổng ước số, thống kê mảng số chẵn lẻ.",
            "Áp dụng nguyên tắc chia để trị (Divide and Conquer) và tái cấu trúc mã nguồn theo hướng mô đun hoá."
        ],
        qualities_list=[
            "Tư duy lập trình có cấu trúc, ngăn nắp và tối ưu hoá mã lệnh.",
            "Tính kiên trì, cẩn trọng trong việc kiểm thử từng hàm độc lập trước khi ráp nối chương trình lớn."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text=(
            "Trong một dự án xây dựng phần mềm quản lý học tập và trò chơi số học:\n\n"
            "• Bạn cần kiểm tra một số có phải số nguyên tố hay không ở 5 màn hình khác nhau.\n"
            "• Bạn cần tính tổng các ước số thực sự của một số tại 3 chức năng khác nhau.\n"
            "• Nếu mỗi lần cần dùng ta lại sao chép - dán (copy-paste) cùng một đoạn mã lặp đi lặp lại 10-15 dòng thì điều gì sẽ xảy ra?\n\n"
            "Chương trình sẽ trở nên cồng kềnh, khó đọc và khi phát hiện lỗi ta phải đi sửa ở tất cả mọi nơi!"
        ),
        question_text="Trong lập trình Python, công cụ nào giúp gom nhóm một khối lệnh để tái sử dụng nhiều lần?",
        options_list=[
            "A. Biến số (Variable)",
            "B. Vòng lặp for / while",
            "C. Hàm (Function / Chương trình con)",
            "D. Kiểu dữ liệu danh sách (List)"
        ],
        page_num=3
    )

    # 4. Slide Khám phá 1: Khái niệm & Cú pháp định nghĩa hàm
    engine.add_code_terminal_slide(
        title="1. KHÁI NIỆM & CÚ PHÁP ĐỊNH NGHĨA HÀM (DEF)",
        code_snippet=(
            "# 1. Cú pháp cơ bản:\n"
            "# def <tên_hàm>(<các tham số>):\n"
            "#     <khối lệnh của hàm>\n"
            "\n"
            "# 2. Ví dụ hàm đơn giản in lời chào:\n"
            "def xin_chao(ten):\n"
            "    print(f'Xin chào bạn {ten}! Chúc một ngày tốt lành.')\n"
            "\n"
            "# 3. Lời gọi hàm (Function Call):\n"
            "xin_chao('Lan Anh')\n"
            "xin_chao('Minh Quân')"
        ),
        explanation_list=[
            "Hàm là một khối lệnh được đặt tên và thực hiện một nhiệm vụ cụ thể.",
            "Từ khoá def (define) mở đầu định nghĩa hàm, sau tên hàm là cặp ngoặc tròn ( ) chứa tham số (nếu có) và kết thúc bằng dấu hai chấm :.",
            "Khối lệnh của hàm bắt buộc phải thụt vào đầu dòng chuẩn 4 dấu cách.",
            "Hàm chỉ thực thi khi được gọi bằng cú pháp: tên_hàm(đối_số)."
        ],
        output_text="Xin chào bạn Lan Anh! Chúc một ngày tốt lành.\nXin chào bạn Minh Quân! Chúc một ngày tốt lành.",
        page_num=4
    )

    # 5. Slide Khám phá 2: Hàm có giá trị trả lại vs Hàm không trả lại giá trị
    engine.add_content_comparison_slide(
        title="2. HÀM CÓ TRẢ LẠI GIÁ TRỊ VÀ HÀM THỦ TỤC",
        left_title="📤 HÀM CÓ GIÁ TRỊ TRẢ LẠI (RETURN)",
        left_points=[
            "Sử dụng từ khoá return <giá trị> để trả kết quả về nơi gọi hàm.",
            "Khi gặp lệnh return, hàm NGAY LẬP TỨC kết thúc, mọi lệnh phía sau bị bỏ qua.",
            "Không hạn chế số lượng từ khoá return trong định nghĩa hàm (SBT 26.2).",
            "Kết quả trả về có thể gán cho biến hoặc đưa vào biểu thức toán học:\nx = tinh_tong(5, 7) + 10"
        ],
        right_title="📥 HÀM KHÔNG TRẢ LẠI GIÁ TRỊ (VOID)",
        right_points=[
            "Thực hiện công việc (như in ra màn hình, ghi file) mà không gửi giá trị về.",
            "Đặc điểm nhận biết (SBT 26.6): Không có return hoặc chỉ có return rỗng.",
            "Trên thực tế, Python tự động trả về giá trị đặc biệt là None.",
            "Trong Python, hàm và thủ tục là HAI KHÁI NIỆM ĐỒNG NHẤT (SBT 26.1). Ví dụ: print() là hàm không trả lại giá trị (SBT 26.5)."
        ],
        page_num=5
    )

    # 6. Slide Khám phá 3: Quy tắc đặt tên và các hàm có sẵn
    engine.add_code_terminal_slide(
        title="3. QUY TẮC ĐẶT TÊN HÀM & CÁC HÀM CÓ SẴN",
        code_snippet=(
            "# 1. Các hàm có sẵn (Built-in functions):\n"
            "print('len =', len([1, 2, 3]))    # len(), abs(), sum(), min(), max()...\n"
            "\n"
            "# 2. Trùng tên với hàm có sẵn (SBT 26.3):\n"
            "# Có thể tạo hàm trùng tên có sẵn, nhưng nó sẽ 'che khuất' hàm gốc!\n"
            "def len(x):\n"
            "    return 100\n"
            "print('len tự định nghĩa:', len('Hello'))  # In ra 100\n"
            "\n"
            "# 3. Tuyệt đối KHÔNG ĐƯỢC đặt tên hàm trùng từ khoá (SBT 26.4):\n"
            "# def for(): -> SyntaxError: invalid syntax (LỖI CÚ PHÁP)"
        ),
        explanation_list=[
            "Tên hàm tuân theo quy tắc đặt tên định danh: bắt đầu bằng chữ cái hoặc _, không chứa dấu cách, phân biệt hoa/thường.",
            "SBT 26.3: Có thể tạo hàm trùng tên hàm có sẵn, nhưng KHÔNG NÊN vì sẽ làm mất tác dụng của hàm gốc trong phạm vi đó.",
            "SBT 26.4: Tuyệt đối KHÔNG THỂ đặt tên hàm trùng với từ khoá hệ thống (def, if, else, for, while, return...)."
        ],
        output_text="len = 3\nlen tự định nghĩa: 100",
        page_num=6
    )

    # 7. Slide Thuật toán 1: Hàm nhập dữ liệu & Hàm đếm ước số
    engine.add_code_terminal_slide(
        title="4. BÀI TOÁN XỬ LÝ SỐ HỌC (SBT 26.9 & 26.10)",
        code_snippet=(
            "# BÀI TOÁN 1: Hàm nhập số nguyên từ bàn phím (SBT 26.9)\n"
            "def NhapDL():\n"
            "    n = int(input('Nhập số nguyên n: '))\n"
            "    return n\n"
            "\n"
            "# BÀI TOÁN 2: Đếm số ước thực sự không tính 1 và n (SBT 26.10)\n"
            "def dem_uoc_thuc_su(n):\n"
            "    c = 0\n"
            "    for k in range(2, n):\n"
            "        if n % k == 0:\n"
            "            c += 1\n"
            "    return c\n"
            "\n"
            "# Thử nghiệm: n = 12 có các ước 2, 3, 4, 6\n"
            "print('Số ước thực sự của 12 là:', dem_uoc_thuc_su(12))"
        ),
        explanation_list=[
            "SBT 26.9: Hàm NhapDL() đóng gói thao tác input() và ép kiểu int() rồi dùng return để đưa giá trị số nguyên ra ngoài.",
            "SBT 26.10: Duyệt k từ 2 đến n-1; nếu n chia hết cho k thì tăng biến đếm c. Hàm trả về đúng số lượng ước số thực sự (khác 1 và n).",
            "Nếu dem_uoc_thuc_su(n) == 0 (với n > 1) thì n chính là số nguyên tố!"
        ],
        output_text="Số ước thực sự của 12 là: 4",
        page_num=7
    )

    # 8. Slide Thuật toán 2: Tính tổng ước số & Trả về nhiều giá trị
    engine.add_code_terminal_slide(
        title="5. TỔNG ƯỚC SỐ & TRẢ VỀ NHIỀU GIÁ TRỊ (SBT 26.11, 26.12)",
        code_snippet=(
            "# BÀI TOÁN 1: Tổng ước số thực sự tính cả 1 (SBT 26.11)\n"
            "def tong_uoc(n):\n"
            "    c = 0\n"
            "    for k in range(1, n):\n"
            "        if n % k == 0:\n"
            "            c += k\n"
            "    return c  # Nếu tong_uoc(n) == n: n là số hoàn hảo!\n"
            "\n"
            "# BÀI TOÁN 2: Hàm trả về 2 giá trị: số chẵn và số lẻ (SBT 26.12)\n"
            "def Number(A):\n"
            "    p, q = 0, 0\n"
            "    for x in A:\n"
            "        if x % 2 == 0: p += 1\n"
            "        else: q += 1\n"
            "    return p, q  # Trả về tuple gồm 2 giá trị (p, q)\n"
            "\n"
            "chan, le = Number([12, 5, 8, 19, 21, 4])\n"
            "print(f'Dãy có {chan} số chẵn và {le} số lẻ')"
        ),
        explanation_list=[
            "SBT 26.11: Duyệt k từ 1 đến n-1, cộng dồn ước số. Với n = 6: 1 + 2 + 3 = 6 (số hoàn hảo đầu tiên).",
            "SBT 26.12: Trong Python, một hàm có thể trả lại nhiều giá trị cùng lúc bằng cách ngăn cách bởi dấu phẩy: return p, q.",
            "Nơi gọi hàm có thể gán đồng thời cho 2 biến: chan, le = Number(A)."
        ],
        output_text="Dãy có 3 số chẵn và 3 số lẻ",
        page_num=8
    )

    # 9. Slide Luyện tập: Câu hỏi trắc nghiệm 1
    engine.add_quiz_slide(
        quiz_type="LUYỆN TẬP NHANH - CÂU HỎI 1 (SBT 26.1)",
        question_text="Trong ngôn ngữ lập trình Python, mệnh đề nào dưới đây mô tả đúng quan hệ giữa hàm và thủ tục?",
        options_dict={
            "A": "Hàm và thủ tục là hai khái niệm hoàn toàn khác nhau.",
            "B": "Hàm là thủ tục nhưng thủ tục có thể không phải là hàm.",
            "C": "Trong Python, hàm và thủ tục là hai khái niệm đồng nhất.",
            "D": "Thủ tục là hàm nhưng hàm có thể không là thủ tục."
        },
        correct_key="C",
        explanation="Trong Python, không có từ khoá riêng để khai báo thủ tục (như procedure trong Pascal). Cả hàm có giá trị trả lại và hàm không có giá trị trả lại đều được định nghĩa bằng từ khoá def. Do đó hàm và thủ tục là hai khái niệm đồng nhất. Đáp án đúng là C.",
        page_num=9
    )

    # 10. Slide Luyện tập: Câu hỏi trắc nghiệm 2
    engine.add_quiz_slide(
        quiz_type="LUYỆN TẬP NHANH - CÂU HỎI 2 (SBT 26.2 & 26.6)",
        question_text="Trong định nghĩa của hàm Python, có thể có bao nhiêu từ khoá return?",
        options_dict={
            "A": "Chỉ duy nhất 1 từ khoá return.",
            "B": "Tối đa 2 từ khoá return.",
            "C": "Tối đa 5 từ khoá return.",
            "D": "Không hạn chế số lượng từ khoá return."
        },
        correct_key="D",
        explanation="Trong Python, lập trình viên có thể đặt bao nhiêu lệnh return tuỳ ý trong thân hàm (ví dụ trong các nhánh rẽ if-elif-else). Tuy nhiên, khi một lệnh return được kích hoạt, hàm lập tức kết thúc và trả kết quả về. Do đó số lượng từ khoá return là không hạn chế (D).",
        page_num=10
    )

    # 11. Slide Thực hành tại phòng máy
    engine.add_content_comparison_slide(
        title="6. NHIỆM VỤ THỰC HÀNH TẠI PHÒNG MÁY (HANDS-ON LAB)",
        left_title="🎯 NHIỆM VỤ 1: ĐÓNG GÓI HÀM NHẬP & TÍNH ƯỚC (12 PHÚT)",
        left_points=[
            "Viết hàm NhapDL() nhập số nguyên dương n từ bàn phím (SBT 26.9).",
            "Viết hàm dem_uoc_thuc_su(n) trả về số ước thực sự khác 1 và n (SBT 26.10).",
            "Viết hàm tong_uoc(n) tính tổng các ước thực sự tính cả 1 (SBT 26.11).",
            "Chương trình chính: Nhập n, in số lượng ước và kết luận n có phải số hoàn hảo hay không."
        ],
        right_title="🎯 NHIỆM VỤ 2: HÀM THỐNG KÊ DÃY SỐ (13 PHÚT)",
        right_points=[
            "Viết hàm Number(A) nhận dãy số nguyên A, đếm và trả về 2 giá trị: số các số chẵn p và số các số lẻ q (SBT 26.12).",
            "Nhập dãy số cách nhau bởi dấu cách từ bàn phím (sử dụng input().split()).",
            "Gọi hàm Number(A) và in kết quả số chẵn, số lẻ ra màn hình theo mẫu.",
            "Lưu tệp: thong_ke_chan_le.py."
        ],
        page_num=11
    )

    # 12. Slide Bài tập về nhà theo SBT
    engine.add_sbt_homework_slide(
        sbt_page_info="SBT Tin học 10 KNTT • Trang 53-55",
        exercise_items=[
            "26.1: Khái niệm đồng nhất giữa hàm và thủ tục trong Python.",
            "26.2: Số lượng từ khoá return trong định nghĩa hàm (không hạn chế).",
            "26.3: Phân tích việc tạo hàm trùng tên với hàm có sẵn (bị che khuất).",
            "26.4: Giải thích vì sao không thể đặt tên hàm trùng từ khoá hệ thống.",
            "26.5 - 26.6: Đặc điểm của hàm không trả lại giá trị (print() trả về None).",
            "26.7: Phân tích ý nghĩa hàm h(x, y) trả về x nếu x > y, ngược lại trả về x + y.",
            "26.8: Phân tích hàm msg(s) trả về xâu/danh sách đảo ngược s[::-1].",
            "26.9: Viết hàm NhapDL() nhập và trả lại số nguyên n.",
            "26.10: Phân tích hàm đếm ước số thực sự không tính 1 và n.",
            "26.11: Phân tích hàm tính tổng các ước thực sự tính cả 1.",
            "26.12: Cài đặt hàm Number(A) đếm số lượng số chẵn và số lẻ."
        ],
        answer_hint_info=[
            "Đáp án của tác giả viết sách: Xem tại Trang 125 - 126 của Sách bài tập Tin học 10.",
            "Tra cứu tương tác & Lời giải chi tiết: Mở Mục 8 trên trang web bài giảng VietTeach.",
            "Kỹ năng cốt lõi: Nắm vững cú pháp def, return và nguyên tắc mô đun hoá chương trình."
        ],
        page_num=12
    )

    # 13. Slide Tóm tắt & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "Cú pháp định nghĩa hàm: def <tên_hàm>(<các tham số>): khối lệnh thụt lề 4 space.",
            "Lệnh return lập tức kết thúc hàm và trả lại một hoặc nhiều giá trị.",
            "Hàm không có return hoặc return rỗng sẽ trả về giá trị None (thủ tục).",
            "Tên hàm không được trùng với từ khoá hệ thống."
        ],
        self_study_tasks=[
            "Hoàn thành toàn bộ 12 bài tập trong Sách bài tập Tin học 10 (Bài 26.1 đến 26.12).",
            "Viết lại các bài toán tìm ước số, số nguyên tố, số hoàn hảo bằng cách đóng gói vào hàm.",
            "Làm bài kiểm tra trắc nghiệm 3 dạng chuẩn GDPT 2018 trên website VietTeach.",
            "Đọc trước Bài 27: 'Tham số của hàm' (Phân biệt tham số và đối số, tham số mặc định)."
        ],
        page_num=13
    )

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-26-ham-trong-python.pptx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong bai giang PowerPoint tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai26_presentation()
