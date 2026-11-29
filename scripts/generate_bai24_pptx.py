# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 24: Xâu kí tự (Tin học 10 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_bai24_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 24",
        lesson_title="XÂU KÍ TỰ (STRING)",
        topic_title="CHỦ ĐỀ 5: GIẢI QUYẾT VẤN ĐỀ VỚI SỰ TRỢ GIÚP CỦA MÁY TÍNH (PYTHON)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Hiểu được khái niệm kiểu dữ liệu xâu kí tự (string) trong Python dựa trên chuẩn bảng mã Unicode.",
            "Nắm vững cơ chế đánh chỉ số index (từ 0 đến len - 1 và chỉ số âm từ -1), hàm len(), và cú pháp cắt lát s[start:stop].",
            "Nắm vững đặc điểm cốt lõi: Xâu là kiểu dữ liệu BẤT BIẾN (Immutable), không thể gán lại từng kí tự.",
            "Sử dụng thành thạo toán tử in để kiểm tra xâu con, các phép so sánh thứ tự bảng mã và duyệt xâu bằng for."
        ],
        skills_list=[
            "Thao tác thuần thục cắt lát, ghép chuỗi (+), nhân chuỗi (*) và duyệt kí tự.",
            "Lập trình đếm số lượng chữ số, chữ cái tiếng Anh trong xâu văn bản bất kỳ.",
            "Cài đặt thuật toán đan xen hai xâu kí tự và tìm tiền tố chung dài nhất (phần chung đầu tiên cực đại)."
        ],
        qualities_list=[
            "Cẩn thận, chính xác khi xử lý chỉ số cắt lát mảng kí tự.",
            "Ý thức bảo mật thông tin và xử lý dữ liệu văn bản tiếng Việt đúng chuẩn quốc tế Unicode."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text=(
            "Trong thời đại số, dữ liệu văn bản xuất hiện ở khắp mọi nơi:\n\n"
            "• Tin nhắn văn bản, họ tên học sinh, địa chỉ email, mật khẩu đăng nhập tài khoản.\n"
            "• Khi nhập họ tên 'Nguyễn Văn An', làm sao máy tính biết có bao nhiêu kí tự?\n"
            "• Làm thế nào để kiểm tra trong mật khẩu có chứa chữ số hay không?\n\n"
            "Chúng ta đã quen thuộc với số nguyên, số thực và danh sách. Vậy dữ liệu dạng VĂN BẢN được tổ chức và xử lý như thế nào trong Python?"
        ),
        question_text="Trong Python, dãy các kí tự đặt trong cặp dấu nháy đơn hoặc nháy kép được gọi là gì?",
        options_list=[
            "A. Kiểu số nguyên int",
            "B. Kiểu danh sách list",
            "C. Kiểu xâu kí tự str",
            "D. Kiểu số thực float"
        ],
        page_num=3
    )

    # 4. Slide Khám phá 1: Khái niệm Xâu & Bảng mã Unicode
    engine.add_content_comparison_slide(
        title="1. KHÁI NIỆM XÂU KÍ TỰ & BẢNG MÃ UNICODE",
        left_title="🔤 KHÁI NIỆM VÀ KHỞI TẠO XÂU",
        left_points=[
            "Xâu kí tự (string) là một dãy các kí tự trong bảng mã Unicode.",
            "Được đặt trong cặp dấu nháy đơn '...' hoặc nháy kép \"...\":\ns = 'Thời khoá biểu'\ns2 = \"Python 3.10\"",
            "Độ dài xâu: Đo bằng hàm len(s), tính toàn bộ kí tự bao gồm cả DẤU CÁCH và dấu câu.",
            "Ví dụ (SBT 24.1): len('Thời khoá biểu') = 14 kí tự."
        ],
        right_title="🌐 BẢNG MÃ UNICODE QUỐC TẾ (SBT 24.9)",
        right_points=[
            "Python hỗ trợ chuẩn Unicode toàn diện: cho phép xử lý văn bản tiếng Việt có dấu đầy đủ mà không bị lỗi font.",
            "Mỗi kí tự được gán một số nguyên duy nhất gọi là mã điểm Unicode.",
            "• Hàm ord(ch): Lấy mã số của kí tự (ord('A') = 65, ord('0') = 48).",
            "• Hàm chr(code): Chuyển số nguyên thành kí tự tương ứng (chr(65) = 'A')."
        ],
        page_num=4
    )

    # 5. Slide Khám phá 2: Chỉ số, Cắt lát & Tính BẤT BIẾN
    engine.add_code_terminal_slide(
        title="2. CHỈ SỐ, CẮT LÁT VÀ TÍNH BẤT BIẾN (IMMUTABLE)",
        code_snippet=(
            "s = '1234567890'\n"
            "\n"
            "# 1. Truy cập qua chỉ số (Index)\n"
            "print('Kí tự đầu s[0]:', s[0])        # '1'\n"
            "print('Kí tự cuối s[-1]:', s[-1])     # '0'\n"
            "\n"
            "# 2. Cắt lát xâu (Slicing): s[start:stop] lấy từ start đến stop - 1\n"
            "print('Cắt 4 kí tự đầu s[0:4]:', s[0:4])   # '1234' (SBT 24.6)\n"
            "print('Đảo ngược xâu s[::-1]:', s[::-1])   # '0987654321'\n"
            "\n"
            "# 3. ĐẶC ĐIỂM SỐNG CÒN: XÂU LÀ BẤT BIẾN (IMMUTABLE)\n"
            "# s[0] = '9'  # ❌ BÁO LỖI: TypeError: 'str' object does not support item assignment\n"
            "# Muốn đổi, ta phải tạo xâu mới: s_moi = '9' + s[1:]"
        ),
        explanation_list=[
            "Cắt lát: Cú pháp s[start:stop] lấy các kí tự từ chỉ số start đến stop - 1 (không lấy stop).",
            "Đặc điểm bất biến: Khác với list, ta KHÔNG THỂ thay đổi hay gán lại từng kí tự của xâu sau khi đã tạo.",
            "Muốn thay đổi nội dung, bắt buộc phải ghép nối để sinh ra một xâu mới."
        ],
        output_text="Kí tự đầu s[0]: 1\nKí tự cuối s[-1]: 0\nCắt 4 kí tự đầu s[0:4]: 1234\nĐảo ngược xâu s[::-1]: 0987654321",
        page_num=5
    )

    # 6. Slide Khám phá 3: Toán tử in & So sánh kí tự
    engine.add_content_comparison_slide(
        title="3. TOÁN TỬ IN VÀ SO SÁNH KÍ TỰ",
        left_title="🔍 TOÁN TỬ IN KIỂM TRA XÂU CON (SBT 24.2)",
        left_points=[
            "Cú pháp: <xâu con> in <xâu mẹ>",
            "Trả về True nếu xâu con xuất hiện liên tiếp trong xâu mẹ, ngược lại trả về False.",
            "Ví dụ:\n'01' in '10101' ➔ True\n'10110' in '111000101' ➔ False\n'abcab' in 'bcabcabcabcb' ➔ True"
        ],
        right_title="⚖️ SO SÁNH THỨ TỰ KÍ TỰ (SBT 24.3, 24.4)",
        right_points=[
            "Python so sánh các kí tự dựa trên mã số Unicode/ASCII của chúng.",
            "• Kiểm tra chữ số: '0' <= ch <= '9' tương đương ch in '0123456789' hoặc ord('0') <= ord(ch) <= ord('9').",
            "• Kiểm tra chữ cái tiếng Anh:\n('a' <= ch <= 'z') or ('A' <= ch <= 'Z').",
            "Thứ tự so sánh xâu tuân theo thứ tự từ điển (Lexicographical order)."
        ],
        page_num=6
    )

    # 7. Slide Thuật toán 1: Đếm chữ số và chữ cái tiếng Anh
    engine.add_code_terminal_slide(
        title="4. THUẬT TOÁN ĐẾM CHỮ SỐ & CHỮ CÁI (SBT 24.8)",
        code_snippet=(
            "S = 'VietNam2026_TinHoc10'\n"
            "count_digit = 0  # Đếm chữ số\n"
            "count_alpha = 0  # Đếm chữ cái tiếng Anh\n"
            "\n"
            "for ch in S:\n"
            "    # Kiểm tra kí tự chữ số\n"
            "    if '0' <= ch <= '9':\n"
            "        count_digit += 1\n"
            "    # Kiểm tra chữ cái tiếng Anh hoa hoặc thường\n"
            "    elif ('a' <= ch <= 'z') or ('A' <= ch <= 'Z'):\n"
            "        count_alpha += 1\n"
            "\n"
            "print(f'Xâu kiểm tra: \"{S}\"')\n"
            "print(f'Số kí tự chữ số: {count_digit}')\n"
            "print(f'Số kí tự chữ cái: {count_alpha}')"
        ),
        explanation_list=[
            "Duyệt từng kí tự ch trong xâu S bằng vòng lặp for in.",
            "Dùng biểu thức so sánh kép '0' <= ch <= '9' để nhận diện chữ số chuẩn xác.",
            "Dùng điều kiện kết hợp or để nhận diện chữ cái thường và hoa.",
            "Kí tự đặc biệt (dấu gạch dưới _) không phải chữ cái cũng không phải chữ số nên bị bỏ qua."
        ],
        output_text="Xâu kiểm tra: \"VietNam2026_TinHoc10\"\nSố kí tự chữ số: 6\nSố kí tự chữ cái: 13",
        page_num=7
    )

    # 8. Slide Thuật toán 2: Tiền tố chung dài nhất
    engine.add_code_terminal_slide(
        title="5. TÌM TIỀN TỐ CHUNG DÀI NHẤT (SBT 24.12)",
        code_snippet=(
            "# Hai xâu cho trước\n"
            "s1 = 'abcdeghik'\n"
            "s2 = 'abcmnopq'\n"
            "\n"
            "# Độ dài tối đa chỉ bằng xâu ngắn hơn\n"
            "m = min(len(s1), len(s2))\n"
            "s_chung = ''\n"
            "i = 0\n"
            "\n"
            "# Lặp chừng nào 2 kí tự ở cùng vị trí i còn giống hệt nhau\n"
            "while i < m and s1[i] == s2[i]:\n"
            "    s_chung = s_chung + s1[i]\n"
            "    i = i + 1\n"
            "\n"
            "print(f's1 = \"{s1}\"')\n"
            "print(f's2 = \"{s2}\"')\n"
            "print(f'Phần chung đầu tiên cực đại: \"{s_chung}\"')"
        ),
        explanation_list=[
            "Ý tưởng: So sánh từng cặp kí tự s1[i] và s2[i] bắt đầu từ đầu xâu (chỉ số 0).",
            "Điều kiện dừng: Ngay khi gặp cặp kí tự khác nhau đầu tiên hoặc hết độ dài xâu ngắn hơn.",
            "Đây là thuật toán nền tảng trong đối sánh chuỗi, xử lý gen sinh học và nén dữ liệu."
        ],
        output_text="s1 = \"abcdeghik\"\ns2 = \"abcmnopq\"\nPhần chung đầu tiên cực đại: \"abc\"",
        page_num=8
    )

    # 9. Slide Luyện tập: Câu hỏi trắc nghiệm 1
    engine.add_quiz_slide(
        quiz_type="LUYỆN TẬP NHANH - CÂU HỎI 1 (SBT 24.1)",
        question_text="Cho biến xâu s = 'Thời khoá biểu'. Hàm len(s) sẽ trả về kết quả bằng bao nhiêu?",
        options_dict={
            "A": "3",
            "B": "5",
            "C": "14",
            "D": "17"
        },
        correct_key="C",
        explanation="Hàm len() đếm toàn bộ các kí tự trong xâu tính cả dấu cách: 'Thời' (4) + cách (1) + 'khoá' (4) + cách (1) + 'biểu' (4) = 14 kí tự. Đáp án đúng là C.",
        page_num=9
    )

    # 10. Slide Luyện tập: Câu hỏi trắc nghiệm 2
    engine.add_quiz_slide(
        quiz_type="LUYỆN TẬP NHANH - CÂU HỎI 2 (SBT 24.6)",
        question_text="Cho xâu S = '1234567890'. Kết quả của biểu thức cắt lát S[0:4] là gì?",
        options_dict={
            "A": "'123'",
            "B": "'0123'",
            "C": "'01234'",
            "D": "'1234'"
        },
        correct_key="D",
        explanation="Cú pháp S[start:stop] lấy các kí tự từ chỉ số 0 đến trước chỉ số 4 (tức các chỉ số 0, 1, 2, 3). Các kí tự tương ứng là '1', '2', '3', '4'. Kết quả là '1234'. Đáp án là D.",
        page_num=10
    )

    # 11. Slide Thực hành tại phòng máy
    engine.add_content_comparison_slide(
        title="6. NHIỆM VỤ THỰC HÀNH TẠI PHÒNG MÁY (HANDS-ON LAB)",
        left_title="🎯 NHIỆM VỤ 1: ĐAN XEN HAI XÂU KÍ TỰ (12 PHÚT)",
        left_points=[
            "Cho 2 xâu s1, s2 bất kỳ (ví dụ s1='012', s2='abcde') (SBT 24.11).",
            "Tạo xâu kết quả gồm lần lượt các kí tự lấy xen kẽ từ s1 và s2: kí tự 1 của s1, kí tự 1 của s2, kí tự 2 của s1, ...",
            "Nếu một xâu hết trước thì nối toàn bộ phần còn lại của xâu kia vào cuối.",
            "Kết quả mẫu: '0a1b2cde'. Lưu tệp: dan_xen_xau.py."
        ],
        right_title="🎯 NHIỆM VỤ 2: ĐẢO NGƯỢC XÂU KHÔNG DÙNG CẮT LÁT (13 PHÚT)",
        right_points=[
            "Cho trước xâu S bất kỳ, ví dụ S = '01ab' (SBT 24.5).",
            "Viết vòng lặp for ch in S để đảo ngược xâu bằng phép ghép chuỗi: s_nguoc = ch + s_nguoc.",
            "In xâu sau đảo ngược ra màn hình (kết quả 'ba10').",
            "Lưu tệp: dao_nguoc_xau.py và kiểm tra tính đối xứng Palindrom."
        ],
        page_num=11
    )

    # 12. Slide Bài tập về nhà theo SBT
    engine.add_sbt_homework_slide(
        sbt_page_info="SBT Tin học 10 KNTT • Trang 50-52",
        exercise_items=[
            "24.1: Tính độ dài len(s) của xâu tiếng Việt chứa khoảng trắng.",
            "24.2: Xác định kết quả logic của toán tử in với các xâu nhị phân và xâu kí tự.",
            "24.3 - 24.4: So sánh tính tương đương giữa toán tử in, so sánh kí tự và hàm ord().",
            "24.5: Hai phương pháp đảo ngược xâu: vòng lặp ghép chuỗi và cắt lát S[::-1].",
            "24.6 - 24.7: Cắt lát xâu S[0:4] và duyệt xâu theo chỉ số chẵn bước nhảy 2.",
            "24.8: Viết chương trình đếm số kí tự chữ số và chữ cái tiếng Anh trong xâu.",
            "24.9: Nhận biết chuẩn bảng mã Unicode hỗ trợ toàn diện trong Python.",
            "24.10: Kiểm tra biến thuộc kiểu xâu bằng type(s) == str.",
            "24.11: Thuật toán đan xen các kí tự từ 2 xâu s1 và s2.",
            "24.12: Thuật toán tìm tiền tố chung dài nhất (phần chung đầu tiên cực đại)."
        ],
        answer_hint_info=[
            "Đáp án của tác giả viết sách: Xem tại Trang 123 - 124 của Sách bài tập Tin học 10.",
            "Tra cứu tương tác & Lời giải chi tiết: Mở Mục 8 trên trang web bài giảng VietTeach.",
            "Lưu ý: Nắm vững tính bất biến của xâu để không mắc lỗi gán trực tiếp phần tử."
        ],
        page_num=12
    )

    # 13. Slide Tóm tắt & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "Xâu kí tự (str) là dãy các kí tự trong bảng mã Unicode, đặt trong '...' hoặc \"...\".",
            "Đặc điểm cốt lõi: Xâu là BẤT BIẾN (Immutable) - không thể gán lại từng kí tự sau khi tạo.",
            "Cắt lát: s[start:stop] lấy từ start đến stop - 1; s[::-1] đảo ngược xâu.",
            "Toán tử in kiểm tra xâu con; các kí tự có thể so sánh thứ tự theo mã số Unicode."
        ],
        self_study_tasks=[
            "Hoàn thành toàn bộ 12 bài tập trong Sách bài tập Tin học 10 (Bài 24.1 đến 24.12).",
            "Thực hành giải quyết bài toán đan xen xâu và tiền tố chung trên IDLE.",
            "Làm bài kiểm tra trắc nghiệm 3 dạng chuẩn GDPT 2018 trên website VietTeach.",
            "Đọc trước Bài 25: 'Một số lệnh làm việc với xâu kí tự' (find, split, join)."
        ],
        page_num=13
    )

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-24-xau-ki-tu.pptx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong bai giang PowerPoint tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai24_presentation()
