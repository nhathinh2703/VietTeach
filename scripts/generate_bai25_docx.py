# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 25: Một số lệnh làm việc với xâu kí tự
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm hiện đại và 12 bài tập SBT
được biên soạn, diễn giải thuật toán và kèm mã nguồn Python hoàn chỉnh.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_bai25_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 10 - Bài 25",
        subtitle="Một số lệnh làm việc với xâu kí tự"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 25",
        lesson_name="Một số lệnh làm việc với xâu kí tự",
        topic="Chủ đề 5: Giải quyết vấn đề với sự trợ giúp của máy tính (Lập trình Python)",
        duration="02 tiết (90 phút)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Biết và sử dụng thành thạo phương thức find(sub, [start]) để tìm vị trí xuất hiện của xâu con trong xâu mẹ (trả về -1 nếu không tìm thấy).", "•")
    engine.add_paragraph_body("Nắm vững cú pháp, ý nghĩa và cơ chế hoạt động của phương thức split([sep]) để tách xâu thành một danh sách các từ đơn.", "•")
    engine.add_paragraph_body("Nắm vững cú pháp và cơ chế hoạt động của phương thức join() để ghép nối các phần tử của một danh sách thành một xâu duy nhất.", "•")
    engine.add_paragraph_body("Làm chủ kỹ thuật chuẩn hoá văn bản xoá bỏ dấu cách thừa và kỹ thuật tách Họ - Tên đệm - Tên từ họ tên đầy đủ.", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa): Giải thích chính xác sự chuyển đổi qua lại giữa kiểu xâu kí tự (str) và kiểu danh sách (list) thông qua cặp phương thức split() và join().", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc): Cài đặt được các thuật toán xử lý chuỗi thực tế: chuẩn hoá văn bản chỉ với 1 dòng lệnh (' '.join(s.split())), tách Họ - Đệm - Tên, nhập dãy số trên một hàng ngang, tìm vị trí xuất hiện cuối cùng của từ khoá và đếm số lần lặp có chồng lấn.", "•")
    engine.add_paragraph_body("Năng lực giải quyết vấn đề: Thiết kế thuật toán làm sạch dữ liệu (Data Cleaning) tiền xử lý cho các hệ thống phần mềm quản lý học sinh và phân tích dữ liệu.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự tìm hiểu và khai thác các tham số mở rộng của phương thức find(sub, start) để duyệt tìm kiếm từ khoá trong toàn bộ văn bản.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Tư duy thẩm mỹ và chỉn chu trong trình bày văn bản số.", "•")
    engine.add_paragraph_body("Ý thức viết mã nguồn ngắn gọn, tối ưu, tận dụng tối đa các thư viện hàm có sẵn của Python.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Máy tính giáo viên kết nối TV/máy chiếu, bài giảng PowerPoint Bài 25, phần mềm Python 3.10+ (IDLE/VS Code), phiếu học tập số 1 và số 2.", "• Đối với giáo viên:")
    engine.add_paragraph_body("Sách giáo khoa, sách bài tập Tin học 10 Kết nối tri thức; máy tính học sinh cài sẵn Python.", "• Đối với học sinh:")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học (Chuẩn công văn 5512)")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động - Thách thức xử lý và làm sạch dữ liệu văn bản (5 phút)")
    engine.add_paragraph_body("Tạo động cơ học tập các phương thức chuyên dụng xử lý xâu (find, split, join) thay vì duyệt thủ công.", "► Mục tiêu:")
    engine.add_paragraph_body("GV nêu tình huống: 'Khi học sinh điền biểu mẫu trực tuyến, rất nhiều bạn gõ thừa khoảng trắng lung tung: \"   Nguyễn   Văn   An   \". Cơ sở dữ liệu của nhà trường yêu cầu: 1) Chuẩn hoá lại xâu, giữa các từ chỉ có đúng 1 dấu cách; 2) Tách riêng 3 trường: Họ (Nguyễn), Đệm (Văn), Tên (An). Nếu dùng vòng lặp for duyệt từng kí tự thì code sẽ rất dài. Python cung cấp những công cụ nào để làm việc này chỉ trong 1-2 dòng lệnh?'", "► Nội dung:")
    engine.add_paragraph_body("Học sinh thảo luận và nhận thấy sự cần thiết của các hàm tách ghép chuỗi chuyên sâu.", "► Sản phẩm:")
    engine.add_paragraph_body("GV dẫn dắt vào bài mới: Bài 25 - Một số lệnh làm việc với xâu kí tự.", "► Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức mới
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (50 phút)")
    
    engine.add_paragraph_body("2.1. Phương thức tìm kiếm xâu con: find()", "► Hoạt động con:")
    engine.add_paragraph_body("Cú pháp: string.find(sub, [start, end]).")
    engine.add_paragraph_body("• Chức năng: Tìm vị trí chỉ số xuất hiện đầu tiên của xâu con sub trong xâu mẹ string.")
    engine.add_paragraph_body("• Giá trị trả về: Nếu tìm thấy, trả về chỉ số (>= 0); nếu KHÔNG tìm thấy, trả về -1 (không bao giờ báo lỗi dừng chương trình).")
    engine.add_paragraph_body("• Tham số start: Chỉ định vị trí bắt đầu tìm kiếm trong xâu mẹ.")
    engine.add_code_block(
        "s = 'Trường Sơn'\n"
        "print(s.find('Sơn'))     # In ra: 7 (SBT 25.5)\n"
        "print(s.find('Sơn', 8))  # In ra: -1 (tìm từ vị trí 8 trở đi không có - SBT 25.6)\n"
        "print('abcde'.find(''))  # In ra: 0 (xâu rỗng luôn nằm ở đầu - SBT 25.2)"
    )

    engine.add_paragraph_body("2.2. Phương thức tách xâu: split()", "► Hoạt động con:")
    engine.add_paragraph_body("Cú pháp: string.split([sep]).")
    engine.add_paragraph_body("• Chức năng: Tách xâu string thành một danh sách (list) các từ đơn con.")
    engine.add_paragraph_body("• Đặc điểm cực kỳ tiện lợi: Nếu không truyền tham số sep, split() tự động coi mọi khoảng trắng (dấu cách, tab, xuống dòng) là dấu phân cách và TỰ ĐỘNG BỎ QUA toàn bộ các dấu cách thừa liên tiếp (SBT 25.4).")

    engine.add_paragraph_body("2.3. Phương thức ghép xâu: join()", "► Hoạt động con:")
    engine.add_paragraph_body("Cú pháp: <kí tự nối>.join(<danh sách các xâu>).")
    engine.add_paragraph_body("• Chức năng: Nối các phần tử của danh sách thành một xâu duy nhất, xen kẽ giữa các phần tử bằng kí tự nối <kí tự nối>.")
    engine.add_paragraph_body("• Công thức kinh điển chuẩn hoá văn bản: s_chuan_hoa = ' '.join(s.split()) (SBT 25.7).")

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập thực hành tại phòng máy (20 phút)")
    engine.add_paragraph_body("Nhiệm vụ 1: Lập trình chuẩn hoá họ tên và tách Họ, Tên đệm, Tên chính xác (SBT 25.7, 25.8).", "•")
    engine.add_paragraph_body("Nhiệm vụ 2: Lập trình kỹ thuật nhập một dãy số nguyên trên một hàng ngang dùng input().split() và tìm Max/Min kèm chỉ số (SBT 25.11).", "•")
    engine.add_paragraph_body("Học sinh thực hành trực tiếp trên IDLE, kiểm thử với các bộ họ tên có 2, 3, 4 hoặc 5 từ.", "•")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng kiến thức vào bài toán thực tế (10 phút)")
    engine.add_paragraph_body("Cài đặt thuật toán đếm số lần xuất hiện của xâu con có tính đến trường hợp chồng lấn (SBT 25.12) và tìm vị trí xuất hiện cuối cùng của từ khoá (SBT 25.10).")

    # Hoạt động 5: Tổng kết
    engine.add_subsection_header("Hoạt động 5:", "Tổng kết và Dặn dò (5 phút)")
    engine.add_paragraph_body("Ghi nhớ bộ 3 công cụ vàng: find() tìm kiếm, split() tách mảng, join() ghép chuỗi.", "•")
    engine.add_paragraph_body("Hoàn thành toàn bộ 12 bài tập trong Sách bài tập Tin học 10 (Trang 52 - 54).", "•")
    engine.add_paragraph_body("Đọc trước Bài 26: Hàm trong Python (Từ khoá def và return).", "•")

    # IV. ĐÁNH GIÁ MA TRẬN
    engine.add_section_header("IV", "Hệ thống câu hỏi đánh giá ma trận (Có đáp án)")
    engine.add_paragraph_body("Câu 1. Lệnh 'Hà Nội Việt Nam'.find('Đà Nẵng') trả về giá trị gì?\nA. 0\nB. -1\nC. False\nD. Báo lỗi ValueError\n➔ Đáp án đúng: B (Không tìm thấy find trả về -1).", "•")
    engine.add_paragraph_body("Câu 2. Đoạn mã: ' '.join(['Học', 'Python', '10']) cho kết quả là:\nA. 'HọcPython10'\nB. 'Học Python 10'\nC. ['Học', 'Python', '10']\nD. 'Học, Python, 10'\n➔ Đáp án đúng: B.", "•")
    engine.add_paragraph_body("Câu 3. Để chuẩn hoá xâu s xoá toàn bộ dấu cách thừa ở đầu, cuối và giữa các từ, câu lệnh tối ưu nhất là:\nA. s.strip()\nB. s.replace('  ', ' ')\nC. ' '.join(s.split())\nD. s.split(' ')\n➔ Đáp án đúng: C.", "•")
    engine.add_paragraph_body("Câu 4. Cho lệnh: len('   A   B   C   '.split()). Kết quả bằng bao nhiêu?\nA. 3\nB. 9\nC. 12\nD. 1\n➔ Đáp án đúng: A (split tự động gom lại 3 từ 'A', 'B', 'C').", "•")

    # V. BÀI TẬP SBT CHI TIẾT
    engine.add_section_header("V", "Hệ thống bài tập Sách bài tập (SBT Tin học 10 KNTT - Trang 52-54)")
    engine.add_paragraph_body("Dưới đây là toàn bộ 12 bài tập trong SBT Tin học 10 Kết nối tri thức, kèm phân tích thuật toán và mã nguồn mẫu được chú thích đầy đủ, đối chiếu chính xác với đáp án tác giả SGK (Trang 124-125):")

    sbt_exercises = [
        (
            "Bài 25.1 (Trang 52 - SBT)",
            "Đề bài: Biểu thức sau trả lại giá trị gì?\n'' in '0123'\nA. True\nB. False\nC. Báo lỗi",
            "Phân tích giải thuật & Kết quả (Trang 124 SBT):\n"
            "• Xâu rỗng '' được coi là xâu con của bất kì xâu kí tự nào trong Python.\n"
            "• Do đó, biểu thức '' in '0123' luôn trả về True.\n"
            "➔ Đáp án đúng là A."
        ),
        (
            "Bài 25.2 (Trang 52 - SBT)",
            "Đề bài: Lệnh sau trả lại giá trị gì?\n'abcde'.find('')\nA. -1\nB. 0\nC. 1\nD. Báo lỗi",
            "Phân tích giải thuật & Kết quả (Trang 124 SBT):\n"
            "• Phương thức find('') tìm vị trí đầu tiên xuất hiện xâu rỗng.\n"
            "• Vì xâu rỗng luôn xuất hiện ngay tại đầu xâu (chỉ số 0), lệnh trả về giá trị 0.\n"
            "➔ Đáp án đúng là B."
        ),
        (
            "Bài 25.3 (Trang 52 - SBT)",
            "Đề bài: Lệnh sau trả lại giá trị gì?\n'0123456789'.find('012abc')\nA. -1\nB. 0\nC. 1\nD. Báo lỗi",
            "Phân tích giải thuật & Kết quả (Trang 124 SBT):\n"
            "• Xâu con '012abc' hoàn toàn không xuất hiện trong xâu mẹ '0123456789'.\n"
            "• Theo quy ước của phương thức find(), khi không tìm thấy sẽ trả về -1.\n"
            "➔ Đáp án đúng là A."
        ),
        (
            "Bài 25.4 (Trang 52 - SBT)",
            "Đề bài: Lệnh sau trả lại giá trị gì?\nlen('   Hà Nội Việt Nam   '.split())\nA. 0\nB. 4\nC. 5\nD. Báo lỗi",
            "Phân tích giải thuật & Kết quả (Trang 124 SBT):\n"
            "• Phương thức split() khi không truyền đối số sẽ tự động bỏ qua toàn bộ khoảng trắng thừa ở đầu, cuối và giữa các từ.\n"
            "• Danh sách nhận được gồm 4 phần tử: ['Hà', 'Nội', 'Việt', 'Nam'].\n"
            "• Do đó len() trả về 4.\n"
            "➔ Đáp án đúng là B."
        ),
        (
            "Bài 25.5 (Trang 52 - SBT)",
            "Đề bài: Lệnh sau trả lại giá trị gì?\n'Trường Sơn'.find('Sơn', 4)\nA. 5\nB. 6\nC. 7\nD. 8",
            "Phân tích giải thuật & Kết quả (Trang 124 SBT):\n"
            "• Trong xâu 'Trường Sơn', từ 'Sơn' bắt đầu tại chỉ số 7 (T:0, r:1, ư:2, ờ:3, n:4, g:5, cách:6, S:7).\n"
            "• Tham số 4 yêu cầu tìm từ chỉ số 4 trở đi. Vị trí đầu tiên tìm thấy vẫn là 7.\n"
            "➔ Đáp án đúng là C."
        ),
        (
            "Bài 25.6 (Trang 52 - SBT)",
            "Đề bài: Lệnh sau trả lại giá trị gì?\n'Trường Sơn'.find('Sơn', 8)\nA. 5\nB. 6\nC. 7\nD. -1",
            "Phân tích giải thuật & Kết quả (Trang 124 SBT):\n"
            "• Tham số 8 yêu cầu tìm từ chỉ số 8 trở đi. Từ chỉ số 8 chỉ còn lại hai kí tự 'ơn', không chứa từ 'Sơn'.\n"
            "• Do không tìm thấy, find() trả về -1.\n"
            "➔ Đáp án đúng là D."
        ),
        (
            "Bài 25.7 (Trang 52 - SBT)",
            "Đề bài: Cho trước xâu kí tự S, viết đoạn chương trình xoá đi các dấu cách thừa trong xâu S (dấu cách thừa là các dấu cách ở đầu, cuối và giữa các từ. Quy định giữa các từ chỉ có một dấu cách. Ví dụ S = '   baby    table   cloud   ' thì sau khi sửa S sẽ trở thành 'baby table cloud').",
            "Phân tích giải thuật & Mã nguồn (Trang 124 SBT):\n"
            "• Sử dụng kết hợp hai phương thức split() và join():\n"
            "  - A = S.split(): Tách xâu S thành danh sách các từ, tự động loại bỏ toàn bộ khoảng cách thừa.\n"
            "  - S = ' '.join(A): Ghép các từ trong danh sách A lại với nhau, giữa các từ được ngăn cách bởi đúng một dấu cách.\n\n"
            "Mã Python hoàn chỉnh:\n"
            "S = '   baby    table   cloud   '\n"
            "A = S.split()\n"
            "S = ' '.join(A)\n"
            "print('Xâu sau khi chuẩn hoá:', f'\"{S}\"')  # In ra: \"baby table cloud\""
        ),
        (
            "Bài 25.8 (Trang 53 - SBT)",
            "Đề bài: Viết chương trình nhập một xâu là họ tên đầy đủ (gồm họ, đệm, tên) từ bàn phím, sau đó in ra màn hình lần lượt họ, đệm và tên vừa nhập. Ví dụ: Nhập họ tên: 'Nguyễn Xuân Quang Lâm' -> Họ: Nguyễn, Đệm: Xuân Quang, Tên: Lâm.",
            "Phân tích giải thuật & Mã nguồn (Trang 124 SBT):\n"
            "• Dùng split() tách họ tên thành danh sách các từ: A = hoten.split().\n"
            "• Từ đầu tiên A[0] luôn là Họ: ho = A[0].\n"
            "• Từ cuối cùng A[len(A) - 1] luôn là Tên: ten = A[len(A) - 1].\n"
            "• Các từ ở giữa từ chỉ số 1 đến len(A) - 2 là Tên đệm, ghép lại bằng ' '.join(A[1:len(A) - 1]).\n\n"
            "Mã Python hoàn chỉnh:\n"
            "hoten = input('Nhập họ tên đầy đủ: ')\n"
            "A = hoten.split()\n"
            "ho = A[0]\n"
            "ten = A[len(A) - 1]\n"
            "dem = ' '.join(A[1:len(A) - 1])\n"
            "print('Họ:', ho)\n"
            "print('Đệm:', dem)\n"
            "print('Tên:', ten)"
        ),
        (
            "Bài 25.9 (Trang 53 - SBT)",
            "Đề bài: Cho trước xâu kí tự S và xâu subs. Dùng các lệnh nào để biết được vị trí xuất hiện đầu tiên của xâu subs trong xâu S?",
            "Phân tích giải thuật & Kết quả (Trang 124 SBT):\n"
            "• Sử dụng phương thức find(): S.find(subs).\n"
            "• Lệnh này trả về chỉ số vị trí xuất hiện đầu tiên của xâu subs trong S (hoặc trả về -1 nếu subs không có trong S)."
        ),
        (
            "Bài 25.10 (Trang 53 - SBT)",
            "Đề bài: Cho trước xâu kí tự S và xâu substr. Dùng các lệnh nào để biết được vị trí xuất hiện cuối cùng của xâu substr trong xâu S? Ví dụ nếu S = '123321243212', substr = '12' thì vị trí xuất hiện lần cuối của '12' trong xâu S sẽ là 10. Nếu không thấy sẽ trả về -1.",
            "Phân tích giải thuật & Mã nguồn (Trang 124 SBT):\n"
            "• Cách 1 (Theo gợi ý tác giả SGK): Khởi tạo k = -1. Dùng vòng lặp for i in range(len(S) - len(substr) + 1): nếu S.find(substr, i) >= 0 thì cập nhật k = S.find(substr, i).\n"
            "• Cách 2 (Phương thức có sẵn trong Python): S.rfind(substr) (reverse find - tìm từ cuối về đầu).\n\n"
            "Mã Python hoàn chỉnh (theo đáp án SGK):\n"
            "S = '123321243212'\n"
            "substr = '12'\n"
            "n = len(S)\n"
            "m = len(substr)\n"
            "k = -1\n"
            "for i in range(n - m + 1):\n"
            "    if S.find(substr, i) >= 0:\n"
            "        k = S.find(substr, i)\n"
            "print('Vị trí xuất hiện cuối cùng:', k)  # In ra: 10"
        ),
        (
            "Bài 25.11 (Trang 53 - SBT)",
            "Đề bài: Viết chương trình nhập n số nguyên từ bàn phím, các số cách nhau bởi dấu cách, sau đó in ra màn hình: Danh sách số đã nhập trên một hàng ngang; Số lớn nhất và chỉ số của số lớn nhất; Số nhỏ nhất và chỉ số của số nhỏ nhất.",
            "Phân tích giải thuật & Mã nguồn (Trang 125 SBT):\n"
            "• Nhập xâu chứa các số: str_input = input('Nhập các số nguyên cách nhau bởi dấu cách: ').\n"
            "• Tách các số và chuyển thành số nguyên: A = [int(k) for k in str_input.split()].\n"
            "• Dùng hàm max(A), min(A) và tìm chỉ số bằng A.index(max_val).\n\n"
            "Mã Python hoàn chỉnh:\n"
            "str_input = input('Nhập các số nguyên cách nhau bởi dấu cách: ')\n"
            "A = [int(k) for k in str_input.split()]\n"
            "Max, Min = max(A), min(A)\n"
            "imax = A.index(Max)\n"
            "imin = A.index(Min)\n"
            "print('Danh sách số đã nhập:', A)\n"
            "print('Số lớn nhất', Max, 'vị trí:', imax)\n"
            "print('Số nhỏ nhất', Min, 'vị trí:', imin)"
        ),
        (
            "Bài 25.12 (Trang 53 - SBT)",
            "Đề bài: Cho trước xâu kí tự S và xâu substr. Viết đoạn chương trình tính số lần lặp của xâu con substr trong xâu S, cho phép chồng lấn của các xâu con này. Ví dụ nếu S = '1212133212143212', substr = '121' thì số lần lặp là 4.",
            "Phân tích giải thuật & Mã nguồn (Trang 125 SBT):\n"
            "• Để tính được cả các trường hợp chồng lấn (ví dụ '12121' chứa 2 lần '121'), mỗi khi tìm thấy substr tại vị trí k, ta tăng biến đếm count và dời vị trí tìm kiếm tiếp theo là: k = S.find(substr, k) + 1.\n\n"
            "Mã Python hoàn chỉnh:\n"
            "S = '1212133212143212'\n"
            "substr = '121'\n"
            "count = 0\n"
            "k = 0\n"
            "while S.find(substr, k) >= 0:\n"
            "    count = count + 1\n"
            "    k = S.find(substr, k) + 1\n"
            "print('Số lần lặp của xâu con (cho phép chồng lấn) =', count)  # In ra: 4"
        )
    ]

    for title, q_content, ans_content in sbt_exercises:
        engine.add_subsection_header("•", title)
        engine.add_paragraph_body(q_content)
        engine.add_callout_box("HƯỚNG DẪN THUẬT TOÁN & MÃ NGUỒN", ans_content)

    # VI. PHIẾU HỌC TẬP VÀ RUBRIC
    engine.add_section_header("VI", "Phiếu học tập và Bảng tiêu chí đánh giá (Rubric)")
    engine.add_paragraph_body("Bảng tiêu chí đánh giá sản phẩm thực hành các phương thức làm việc với xâu:", "► Rubric đánh giá:")
    headers_pht = ["Tiêu chí đánh giá", "Mức 1: Chưa đạt (< 5đ)", "Mức 2: Đạt (5 - 6.5đ)", "Mức 3: Khá (7 - 8.5đ)", "Mức 4: Tốt (9 - 10đ)"]
    rows_pht = [
        ["1. Phương thức find()", "Chưa hiểu giá trị trả về khi không tìm thấy", "Dùng được find() tìm vị trí đầu tiên", "Sử dụng thành thạo find(sub, start) dời vị trí", "Cài đặt thuật toán đếm xâu con chồng lấn (Bài 25.12)"],
        ["2. Phương thức split() & join()", "Không kết hợp được split và join", "Dùng được split hoặc join đơn giản", "Thành thạo công thức chuẩn hoá ' '.join(s.split())", "Bóc tách Họ - Đệm - Tên chính xác cho mọi cấu trúc tên"],
        ["3. Nhập dãy số & Max/Min", "Không nhập được số trên 1 dòng", "Nhập được nhưng chưa ép kiểu int(k)", "Nhập và ép kiểu chuẩn, tìm đúng Max/Min", "Tối ưu hoá mã nguồn bằng List Comprehension xuất sắc"]
    ]
    engine.add_comparison_table(headers_pht, rows_pht)

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-25-mot-so-lenh-lam-viec-voi-xau-ki-tu.docx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong ke hoach bai day Word tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai25_document()
