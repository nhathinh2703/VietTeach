# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 24: Xâu kí tự
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm hiện đại và 12 bài tập SBT
được biên soạn, diễn giải thuật toán và kèm mã nguồn Python hoàn chỉnh.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_bai24_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 10 - Bài 24",
        subtitle="Xâu kí tự"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 24",
        lesson_name="Xâu kí tự (String)",
        topic="Chủ đề 5: Giải quyết vấn đề với sự trợ giúp của máy tính (Lập trình Python)",
        duration="02 tiết (90 phút)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Hiểu được khái niệm kiểu dữ liệu xâu kí tự (string) trong Python, biểu diễn dãy các kí tự trong chuẩn bảng mã quốc tế Unicode.", "•")
    engine.add_paragraph_body("Nắm vững cơ chế đánh chỉ số (index): chỉ số dương từ 0 đến len - 1 và chỉ số âm từ -1; hàm len() đo độ dài xâu (tính cả khoảng trắng).", "•")
    engine.add_paragraph_body("Hiểu sâu sắc và phân biệt được đặc điểm cốt lõi: Xâu kí tự là kiểu dữ liệu BẤT BIẾN (Immutable), không thể thay đổi hay gán lại từng kí tự sau khi khởi tạo.", "•")
    engine.add_paragraph_body("Sử dụng thành thạo cú pháp cắt lát xâu s[start:stop], phép ghép xâu (+), nhân xâu (*), toán tử in kiểm tra xâu con và các phép so sánh kí tự theo mã Unicode.", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa): Nhận biết đúng kiểu dữ liệu xâu, phân tích nguyên nhân lỗi TypeError: 'str' object does not support item assignment khi cố tình gán lại kí tự.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc): Cài đặt được các thuật toán xử lý xâu cơ bản: đếm số lượng chữ số và chữ cái tiếng Anh, đảo ngược xâu bằng nhiều cách, đan xen hai xâu kí tự (SBT 24.11), tìm tiền tố chung dài nhất (SBT 24.12).", "•")
    engine.add_paragraph_body("Năng lực giải quyết vấn đề: Thiết kế thuật toán bóc tách dữ liệu chuỗi, kiểm tra định dạng dữ liệu đầu vào (ví dụ kiểm tra xâu chỉ chứa toàn chữ số).", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự tra cứu bảng mã Unicode/ASCII, sử dụng hàm ord() và chr() để chuyển đổi linh hoạt giữa kí tự và mã số.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Cẩn trọng, tỉ mỉ khi xử lý chỉ số và phạm vi cắt lát của chuỗi.", "•")
    engine.add_paragraph_body("Ý thức tôn trọng chuẩn mực quốc tế Unicode khi xử lý tiếng Việt trong công nghệ phần mềm.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Máy tính giáo viên kết nối TV/máy chiếu, bài giảng PowerPoint Bài 24, phần mềm Python 3.10+ (IDLE/VS Code), phiếu học tập số 1 và số 2.", "• Đối với giáo viên:")
    engine.add_paragraph_body("Sách giáo khoa, sách bài tập Tin học 10 Kết nối tri thức; máy tính học sinh cài sẵn Python.", "• Đối với học sinh:")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học (Chuẩn công văn 5512)")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động - Thế giới dữ liệu dạng văn bản (5 phút)")
    engine.add_paragraph_body("Khơi gợi nhu cầu xử lý dữ liệu văn bản (họ tên, tin nhắn, mật khẩu, tài liệu) trong lập trình máy tính.", "► Mục tiêu:")
    engine.add_paragraph_body("GV nêu tình huống: 'Trong các bài trước, chúng ta đã làm việc với các con số (int, float) và tập hợp (list). Nhưng trong thực tế, các ứng dụng như mạng xã hội, tin nhắn Zalo, hay cổng dịch vụ công đều xử lý phần lớn dữ liệu ở dạng CHỮ VIẾT (văn bản). Làm thế nào để máy tính đo được độ dài một mật khẩu, kiểm tra trong mật khẩu có chữ số hay không, và bóc tách họ tên người dùng?'", "► Nội dung:")
    engine.add_paragraph_body("Học sinh thảo luận và nhận ra cần có một kiểu dữ liệu chuyên biệt để biểu diễn dãy kí tự.", "► Sản phẩm:")
    engine.add_paragraph_body("GV dẫn dắt vào bài mới: Bài 24 - Xâu kí tự (String trong Python).", "► Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức mới
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (50 phút)")
    
    engine.add_paragraph_body("2.1. Khái niệm Xâu kí tự và Bảng mã Unicode", "► Hoạt động con:")
    engine.add_paragraph_body("Xâu kí tự (str) là dãy các kí tự trong bảng mã quốc tế Unicode, được đặt trong cặp dấu nháy đơn '...' hoặc nháy kép \"...\".")
    engine.add_paragraph_body("Python hỗ trợ Unicode toàn diện, cho phép hiển thị và xử lý văn bản tiếng Việt có dấu đầy đủ mà không bị lỗi mã.")
    engine.add_paragraph_body("Hàm len(s) trả về tổng số kí tự của xâu s, tính toàn bộ các kí tự khoảng trắng (dấu cách).")
    engine.add_code_block(
        "s = 'Thời khoá biểu'\n"
        "print('Độ dài len(s):', len(s))  # Kết quả là 14 kí tự (SBT 24.1)\n"
        "print('Mã Unicode chữ A:', ord('A'))  # In ra: 65\n"
        "print('Kí tự có mã 65:', chr(65))    # In ra: 'A'"
    )

    engine.add_paragraph_body("2.2. Chỉ số (Index), Cắt lát (Slicing) và Tính BẤT BIẾN", "► Hoạt động con:")
    engine.add_paragraph_body("• Đánh chỉ số: Giống như danh sách, chỉ số dương từ 0 đến len(s) - 1, chỉ số âm từ -1 lùi về -len(s).")
    engine.add_paragraph_body("• Cắt lát: Cú pháp s[start:stop] lấy đoạn con từ chỉ số start đến trước stop (không bao gồm stop). Ví dụ: '1234567890'[0:4] cho kết quả '1234' (SBT 24.6).")
    engine.add_paragraph_body("• ĐẶC ĐIỂM SỐNG CÒN - TÍNH BẤT BIẾN (IMMUTABLE): Không thể thay đổi hay gán lại giá trị cho từng kí tự trong xâu (s[0] = 'H' sẽ báo lỗi TypeError). Muốn đổi xâu, ta phải tạo một xâu mới bằng phép ghép xâu (+).")

    headers_sosanh = ["Tiêu chí phân biệt", "Kiểu Danh sách (List)", "Kiểu Xâu kí tự (String)"]
    rows_sosanh = [
        ["Bản chất dữ liệu", "Tập hợp các phần tử có thứ tự (đa kiểu)", "Dãy các kí tự trong bảng mã Unicode"],
        ["Kí hiệu khởi tạo", "Đặt trong cặp ngoặc vuông [ ]", "Đặt trong cặp dấu nháy '...' hoặc \"...\""],
        ["Tính biến đổi (Mutability)", "KHẢ BIẾN (Mutable) - Cho phép gán A[i] = ...", "BẤT BIẾN (Immutable) - KHÔNG cho phép s[i] = ..."],
        ["Lệnh chèn / xoá", "Hỗ trợ append(), insert(), remove(), del", "Không có append/insert/remove trực tiếp, phải ghép xâu (+)"],
        ["Toán tử in", "Kiểm tra giá trị có là 1 phần tử hay không", "Kiểm tra xâu con có xuất hiện liên tiếp hay không"]
    ]
    engine.add_comparison_table(headers_sosanh, rows_sosanh)

    engine.add_paragraph_body("2.3. Toán tử in và các phép so sánh kí tự", "► Hoạt động con:")
    engine.add_paragraph_body("• <xâu con> in <xâu mẹ>: Trả về True nếu xâu con xuất hiện liên tiếp trong xâu mẹ. Ví dụ: '01' in '10101' ➔ True; '10110' in '111000101' ➔ False (SBT 24.2).")
    engine.add_paragraph_body("• So sánh kí tự: Python so sánh kí tự dựa trên mã số Unicode/ASCII. Biểu thức '0' <= ch <= '9' kiểm tra kí tự ch có phải chữ số hay không (tương đương ch in '0123456789' hoặc ord('0') <= ord(ch) <= ord('9') - SBT 24.3, 24.4).")

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập thực hành tại phòng máy (20 phút)")
    engine.add_paragraph_body("Nhiệm vụ 1: Lập trình đếm số lượng chữ số và chữ cái tiếng Anh trong một xâu văn bản (SBT 24.8).", "•")
    engine.add_paragraph_body("Nhiệm vụ 2: Lập trình đảo ngược xâu kí tự bằng vòng lặp ghép chuỗi (SBT 24.5).", "•")
    engine.add_paragraph_body("Học sinh thao tác trực tiếp trên máy tính, quan sát lỗi TypeError khi gán s[0] để khắc sâu tính bất biến.", "•")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng kiến thức vào bài toán thực tế (10 phút)")
    engine.add_paragraph_body("Cài đặt thuật toán đan xen hai xâu kí tự s1 và s2 (SBT 24.11) và thuật toán tìm tiền tố chung dài nhất giữa hai xâu (SBT 24.12) ứng dụng trong nén dữ liệu và đối sánh chuỗi.")

    # Hoạt động 5: Tổng kết
    engine.add_subsection_header("Hoạt động 5:", "Tổng kết và Dặn dò (5 phút)")
    engine.add_paragraph_body("Khắc sâu: Xâu là bất biến (immutable), cắt lát s[start:stop], toán tử in, so sánh mã Unicode.", "•")
    engine.add_paragraph_body("Hoàn thành toàn bộ 12 bài tập trong Sách bài tập Tin học 10 (Trang 50 - 52).", "•")
    engine.add_paragraph_body("Chuẩn bị trước Bài 25: Một số lệnh làm việc với xâu kí tự (find, split, join).", "•")

    # IV. ĐÁNH GIÁ MA TRẬN
    engine.add_section_header("IV", "Hệ thống câu hỏi đánh giá ma trận (Có đáp án)")
    engine.add_paragraph_body("Câu 1. Cho xâu s = 'Học Python'. Độ dài len(s) bằng bao nhiêu?\nA. 9\nB. 10\nC. 8\nD. 11\n➔ Đáp án đúng: B (Đếm cả dấu cách: 'Học' 3 + cách 1 + 'Python' 6 = 10 kí tự).", "•")
    engine.add_paragraph_body("Câu 2. Điều gì xảy ra khi thực hiện lệnh s = 'abc'; s[0] = 'A' trong Python?\nA. s trở thành 'Abc'\nB. Báo lỗi cú pháp SyntaxError\nC. Báo lỗi kiểu TypeError vì xâu là kiểu dữ liệu bất biến\nD. Python tự động chuyển xâu thành danh sách\n➔ Đáp án đúng: C.", "•")
    engine.add_paragraph_body("Câu 3. Kết quả của biểu thức cắt lát '0123456789'[2:6] là gì?\nA. '23456'\nB. '2345'\nC. '12345'\nD. '3456'\n➔ Đáp án đúng: B (Lấy từ chỉ số 2 đến trước chỉ số 6, tức 2, 3, 4, 5).", "•")
    engine.add_paragraph_body("Câu 4. Biểu thức logic nào sau đây kiểm tra kí tự ch là một chữ số (từ '0' đến '9')?\nA. '0' <= ch <= '9'\nB. ch in '0123456789'\nC. ord('0') <= ord(ch) <= ord('9')\nD. Cả 3 phương án A, B, C đều đúng\n➔ Đáp án đúng: D.", "•")

    # V. BÀI TẬP SBT CHI TIẾT
    engine.add_section_header("V", "Hệ thống bài tập Sách bài tập (SBT Tin học 10 KNTT - Trang 50-52)")
    engine.add_paragraph_body("Dưới đây là toàn bộ 12 bài tập trong SBT Tin học 10 Kết nối tri thức, kèm phân tích thuật toán và mã nguồn mẫu được chú thích đầy đủ, đối chiếu chính xác với đáp án tác giả SGK (Trang 123-124):")

    sbt_exercises = [
        (
            "Bài 24.1 (Trang 50 - SBT)",
            "Đề bài: Giả sử s = 'Thời khoá biểu' thì len(s) bằng bao nhiêu?\nA. 3\nB. 5\nC. 14\nD. 17",
            "Phân tích giải thuật & Kết quả (Trang 123 SBT):\n"
            "• Hàm len(s) đếm toàn bộ số lượng kí tự trong xâu s, bao gồm cả các kí tự dấu cách (khoảng trắng).\n"
            "• Đếm cụ thể:\n"
            "  - Từ 'Thời': 4 kí tự (T, h, ờ, i)\n"
            "  - Dấu cách: 1 kí tự\n"
            "  - Từ 'khoá': 4 kí tự (k, h, o, á)\n"
            "  - Dấu cách: 1 kí tự\n"
            "  - Từ 'biểu': 4 kí tự (b, i, ể, u)\n"
            "• Tổng số kí tự: 4 + 1 + 4 + 1 + 4 = 14 kí tự.\n"
            "➔ Đáp án đúng là C."
        ),
        (
            "Bài 24.2 (Trang 50 - SBT)",
            "Đề bài: Các biểu thức logic sau trả về giá trị gì?\na) '01' in '10101'\nb) '10110' in '111000101'\nc) 'abcab' in 'bcabcabcabcb'",
            "Phân tích giải thuật & Kết quả (Trang 123 SBT):\n"
            "a) True (xâu con '01' xuất hiện ngay tại vị trí chỉ số 1 trong '10101').\n"
            "b) False (trong xâu mẹ không có cụm 5 kí tự '10110' xuất hiện liên tiếp).\n"
            "c) True (xâu con 'abcab' xuất hiện liên tiếp trong xâu mẹ: bc[abcab]cabcabcb)."
        ),
        (
            "Bài 24.3 (Trang 51 - SBT)",
            "Đề bài: Hai biểu thức sau có tương đương không?\na) ch in '0123456789'\nb) '0' <= ch <= '9'",
            "Phân tích giải thuật & Kết quả (Trang 123 SBT):\n"
            "• Có, hai biểu thức trên là hoàn toàn tương đương nhau.\n"
            "• Cả hai đều kiểm tra xem kí tự ch có phải là một trong các chữ số thập phân từ '0' đến '9' hay không.\n"
            "• Trong biểu thức b, Python so sánh thứ tự từ điển dựa trên mã Unicode/ASCII liên tiếp của các chữ số từ 48 ('0') đến 57 ('9')."
        ),
        (
            "Bài 24.4 (Trang 51 - SBT)",
            "Đề bài: Hai biểu thức sau có tương đương không?\na) '0' <= ch <= '9'\nb) ord('0') <= ord(ch) <= ord('9')",
            "Phân tích giải thuật & Kết quả (Trang 123 SBT):\n"
            "• Có, hai biểu thức trên là tương đương nhau.\n"
            "• Biểu thức a so sánh trực tiếp các kí tự xâu, cơ chế bên dưới của Python chính là so sánh mã số Unicode của từng kí tự như trong biểu thức b."
        ),
        (
            "Bài 24.5 (Trang 51 - SBT)",
            "Đề bài: Cho trước xâu kí tự S, có cách nào để nhận được xâu bao gồm các kí tự lấy từ S nhưng với thứ tự ngược lại hay không? Ví dụ nếu S = '01ab' thì xâu nhận được phải là 'ba10'.",
            "Phân tích giải thuật & Mã nguồn (Trang 123 SBT):\n"
            "Có nhiều cách để giải bài toán này:\n"
            "• Cách 1: Duyệt vòng lặp for ch in S và chèn kí tự duyệt được vào ĐẦU xâu kết quả:\n"
            "  S1 = ''\n"
            "  for ch in S:\n"
            "      S1 = ch + S1\n"
            "• Cách 2: Sử dụng cú pháp cắt lát bước nhảy âm nhanh chóng:\n"
            "  S1 = S[::-1]\n\n"
            "Mã Python hoàn chỉnh:\n"
            "S = '01ab'\n"
            "S1 = S[::-1]  # Đảo ngược chỉ bằng 1 dòng\n"
            "print('Xâu nghịch đảo là:', S1)  # In ra: 'ba10'"
        ),
        (
            "Bài 24.6 (Trang 51 - SBT)",
            "Đề bài: Nếu S = '1234567890' thì S[0:4] là gì?\nA. '123'\nB. '0123'\nC. '01234'\nD. '1234'",
            "Phân tích giải thuật & Kết quả (Trang 123 SBT):\n"
            "• Cú pháp cắt lát S[start:stop] lấy các kí tự từ chỉ số start đến stop - 1.\n"
            "• Với S[0:4], các chỉ số được lấy là 0, 1, 2, 3.\n"
            "• Kí tự tại các vị trí đó lần lượt là '1', '2', '3', '4'. Do đó xâu kết quả là '1234'.\n"
            "➔ Đáp án đúng là D."
        ),
        (
            "Bài 24.7 (Trang 51 - SBT)",
            "Đề bài: Kết quả đoạn chương trình sau là gì?\nS = '0123456789'\nT = ''\nfor i in range(0, len(S), 2):\n    T = T + S[i]\nprint(T)\nA. ''\nB. '02468'\nC. '13579'\nD. '0123456789'",
            "Phân tích giải thuật & Kết quả (Trang 123 SBT):\n"
            "• Hàm range(0, len(S), 2) sinh ra các chỉ số chẵn: 0, 2, 4, 6, 8.\n"
            "• Kí tự tại các chỉ số này trong xâu S lần lượt là: S[0]='0', S[2]='2', S[4]='4', S[6]='6', S[8]='8'.\n"
            "• Đoạn lệnh nối các kí tự này vào xâu T, kết quả in ra là '02468'.\n"
            "➔ Đáp án đúng là B."
        ),
        (
            "Bài 24.8 (Trang 51 - SBT)",
            "Đề bài: Cho trước xâu kí tự S bất kì. Viết đoạn chương trình có chức năng sau:\na) Đếm số các kí tự là chữ số trong S.\nb) Đếm số các kí tự là chữ cái tiếng Anh trong S.",
            "Phân tích giải thuật & Mã nguồn (Trang 123 SBT):\n"
            "• Câu a: Duyệt từng kí tự ch trong S, nếu '0' <= ch <= '9' thì tăng biến đếm chữ số.\n"
            "• Câu b: Duyệt từng kí tự ch trong S, nếu ('a' <= ch <= 'z') hoặc ('A' <= ch <= 'Z') thì tăng biến đếm chữ cái.\n\n"
            "Mã Python hoàn chỉnh:\n"
            "S = 'HaNoi_2026_Olympic'\n"
            "# a) Đếm chữ số\n"
            "count_digit = 0\n"
            "for ch in S:\n"
            "    if '0' <= ch <= '9':\n"
            "        count_digit += 1\n"
            "print('Số kí tự chữ số trong S:', count_digit)\n\n"
            "# b) Đếm chữ cái tiếng Anh\n"
            "count_alpha = 0\n"
            "for ch in S:\n"
            "    if ('a' <= ch <= 'z') or ('A' <= ch <= 'Z'):\n"
            "        count_alpha += 1\n"
            "print('Số kí tự chữ cái tiếng Anh trong S:', count_alpha)"
        ),
        (
            "Bài 24.9 (Trang 51 - SBT)",
            "Đề bài: Mệnh đề nào dưới đây đúng?\nA. Xâu kí tự trong Python là xâu chỉ gồm các kí tự nằm trong bảng mã ASCII.\nB. Xâu kí tự trong Python là xâu bao gồm các kí tự nằm trong bảng mã ASCII và một số kí tự tiếng Việt trong bảng mã Unicode.\nC. Xâu kí tự trong Python là xâu bao gồm các kí tự nằm trong bảng mã Unicode.\nD. Xâu kí tự trong Python là xâu bao gồm các kí tự số và chữ trong bảng mã Unicode.",
            "Phân tích giải thuật & Kết quả (Trang 123 SBT):\n"
            "• Python 3 thiết kế kiểu dữ liệu str sử dụng chuẩn bảng mã quốc tế Unicode đầy đủ, chứa mọi kí tự chữ, số, kí hiệu đặc biệt, biểu tượng cảm xúc (emoji) của tất cả các ngôn ngữ trên thế giới.\n"
            "➔ Đáp án đúng là C."
        ),
        (
            "Bài 24.10 (Trang 51 - SBT)",
            "Đề bài: Muốn biết biến s thuộc kiểu xâu kí tự hay không thì cần kiểm tra bằng lệnh gì?",
            "Phân tích giải thuật & Mã nguồn (Trang 123 SBT):\n"
            "• Để kiểm tra biến s có thuộc kiểu xâu kí tự (str) hay không, ta có thể dùng biểu thức logic so sánh kiểu:\n"
            "  type(s) == str hoặc type(s) == type('')\n"
            "• Hoặc có thể dùng hàm chuẩn: isinstance(s, str)\n"
            "• Cả hai cách đều trả về True nếu s là kiểu xâu và False nếu s là kiểu khác."
        ),
        (
            "Bài 24.11 (Trang 51 - SBT)",
            "Đề bài: Cho trước hai xâu kí tự s1, s2. Viết đoạn chương trình in ra xâu kí tự bao gồm lần lượt các kí tự được lấy ra từ s1, s2. Nếu một trong hai xâu s1, s2 hết trước thì lấy tiếp từ xâu còn lại. Ví dụ nếu s1 = '012', s2 = 'abcde' thì xâu kết quả sẽ là '0a1b2cde'.",
            "Phân tích giải thuật & Mã nguồn (Trang 123 SBT):\n"
            "• Gợi ý từ tác giả: Đặt m = min(len(s1), len(s2)). Chương trình gồm hai phần:\n"
            "  - Phần 1: Lặp m lần, mỗi lần lấy 1 kí tự của s1 rồi lấy 1 kí tự của s2 đưa vào xâu kết quả s.\n"
            "  - Phần 2: Nối phần còn lại của xâu có độ dài lớn hơn vào cuối xâu s.\n\n"
            "Mã Python hoàn chỉnh:\n"
            "s1 = '012'\n"
            "s2 = 'abcde'\n"
            "m1 = len(s1)\n"
            "m2 = len(s2)\n"
            "m = min(m1, m2)\n"
            "s = ''\n"
            "# Phần 1: Lấy xen kẽ m kí tự đầu\n"
            "for i in range(m):\n"
            "    s = s + s1[i] + s2[i]\n"
            "# Phần 2: Nối phần còn lại của xâu dài hơn\n"
            "if m1 > m2:\n"
            "    s = s + s1[m:]\n"
            "else:\n"
            "    s = s + s2[m:]\n"
            "print('Xâu đan xen kết quả là:', s)  # In ra: '0a1b2cde'"
        ),
        (
            "Bài 24.12 (Trang 51 - SBT)",
            "Đề bài: Cho trước hai xâu kí tự s1, s2. Viết đoạn chương trình tính in ra xâu kí tự là phần chung đầu tiên cực đại của hai xâu s1, s2. Ví dụ nếu s1 = 'abcdeghik', s2 = 'abcmnopq' thì xâu cần tính là 'abc'.",
            "Phân tích giải thuật & Mã nguồn (Trang 124 SBT):\n"
            "• Tìm tiền tố chung dài nhất: So sánh từng cặp kí tự s1[i] và s2[i] bắt đầu từ vị trí 0.\n"
            "• Dùng vòng lặp while i < m and s1[i] == s2[i]: liên tục cộng dồn s = s + s1[i] và tăng i lên 1. Ngay khi gặp kí tự khác nhau thì vòng lặp dừng.\n\n"
            "Mã Python hoàn chỉnh:\n"
            "s1 = 'abcdeghik'\n"
            "s2 = 'abcmnopq'\n"
            "m = min(len(s1), len(s2))\n"
            "i = 0\n"
            "s = ''\n"
            "while i < m and s1[i] == s2[i]:\n"
            "    s = s + s1[i]\n"
            "    i = i + 1\n"
            "print('Phần chung đầu tiên cực đại của hai xâu là:', s)  # In ra: 'abc'"
        )
    ]

    for title, q_content, ans_content in sbt_exercises:
        engine.add_subsection_header("•", title)
        engine.add_paragraph_body(q_content)
        engine.add_callout_box("HƯỚNG DẪN THUẬT TOÁN & MÃ NGUỒN", ans_content)

    # VI. PHIẾU HỌC TẬP VÀ RUBRIC
    engine.add_section_header("VI", "Phiếu học tập và Bảng tiêu chí đánh giá (Rubric)")
    engine.add_paragraph_body("Bảng tiêu chí đánh giá sản phẩm thực hành xử lý xâu kí tự:", "► Rubric đánh giá:")
    headers_pht = ["Tiêu chí đánh giá", "Mức 1: Chưa đạt (< 5đ)", "Mức 2: Đạt (5 - 6.5đ)", "Mức 3: Khá (7 - 8.5đ)", "Mức 4: Tốt (9 - 10đ)"]
    rows_pht = [
        ["1. Hiểu tính bất biến & Cắt lát", "Vẫn cố tình gán s[0] gây lỗi TypeError", "Hiểu xâu là bất biến, thực hiện được cắt lát cơ bản", "Cắt lát thành thạo s[start:stop], đảo ngược s[::-1]", "Vận dụng linh hoạt các phép cắt lát bước nhảy âm"],
        ["2. Toán tử in & So sánh kí tự", "Không so sánh được kí tự theo bảng mã", "Dùng được toán tử in kiểm tra xâu con", "Viết đúng điều kiện '0' <= ch <= '9' và chữ cái", "Áp dụng tối ưu trong kiểm tra và xác thực dữ liệu"],
        ["3. Thuật toán đan xen & Tiền tố chung", "Không cài đặt được vòng lặp so sánh xâu", "Cài đặt được đan xen nhưng bỏ sót phần dư thừa", "Cài đặt hoàn chỉnh thuật toán đan xen xâu (Bài 24.11)", "Cài đặt xuất sắc thuật toán tìm tiền tố chung cực đại (Bài 24.12)"]
    ]
    engine.add_comparison_table(headers_pht, rows_pht)

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-24-xau-ki-tu.docx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong ke hoach bai day Word tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai24_document()
