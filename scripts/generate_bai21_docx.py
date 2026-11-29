# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 21: Câu lệnh lặp while
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm hiện đại và 14 bài tập SBT
được biên soạn, diễn giải thuật toán và kèm mã nguồn Python hoàn chỉnh.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_bai21_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 10 - Bài 21",
        subtitle="Câu lệnh lặp while"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 21",
        lesson_name="Câu lệnh lặp while",
        topic="Chủ đề 5: Giải quyết vấn đề với sự trợ giúp của máy tính (Lập trình Python)",
        duration="02 tiết (90 phút)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Học sinh hiểu được cấu trúc lặp với số lần chưa biết trước, hoạt động phụ thuộc vào một điều kiện cụ thể.", "•")
    engine.add_paragraph_body("Nắm vững cú pháp, sơ đồ khối và cơ chế thực thi của câu lệnh lặp while trong Python.", "•")
    engine.add_paragraph_body("Hiểu rõ nguyên nhân và cách phòng tránh lỗi vòng lặp vô tận (Infinite Loop), biết cách cập nhật biến điều kiện trong thân vòng lặp.", "•")
    engine.add_paragraph_body("Nắm vững ba cấu trúc điều khiển cơ bản cấu thành mọi phần mềm máy tính: tuần tự, rẽ nhánh và lặp.", "•")
    engine.add_paragraph_body("Biết cách chuyển đổi tương đương giữa câu lệnh for và câu lệnh while.", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa): Nhận biết đúng điều kiện lặp, phát hiện và khắc phục lỗi lặp vô tận.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc): Viết được chương trình giải quyết các bài toán lặp theo điều kiện dừng (tính tổng chữ số của số nguyên, tách số, kiểm tra số đối xứng Palindrom, tìm số hoàn hảo).", "•")
    engine.add_paragraph_body("Năng lực giải quyết vấn đề: Thiết kế thuật toán nhập dữ liệu liên tục cho tới khi gặp giá trị kết thúc (nhập số 0 hoặc số âm).", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Phân tích và lựa chọn cấu trúc lặp (for hay while) tối ưu nhất cho từng bài toán.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Tư duy thuật toán cẩn trọng, tỉ mỉ khi thiết lập điều kiện dừng.", "•")
    engine.add_paragraph_body("Ý thức kiểm tra tính đúng đắn và an toàn của mã nguồn trước khi thực thi.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Máy tính giáo viên kết nối TV/máy chiếu, bài giảng PowerPoint Bài 21, phần mềm Python 3.10+ (IDLE), phiếu học tập.", "• Đối với giáo viên:")
    engine.add_paragraph_body("Sách giáo khoa, sách bài tập Tin học 10 Kết nối tri thức; máy tính học sinh cài sẵn Python.", "• Đối với học sinh:")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học (Chuẩn công văn 5512)")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động - Khi nào cần lặp mà không biết trước số lần? (10 phút)")
    engine.add_paragraph_body("Tạo nhu cầu học tập cấu trúc lặp theo điều kiện thay vì lặp số lần cố định của hàm range().", "a) Mục tiêu:")
    engine.add_paragraph_body("GV nêu tình huống: 'Khi nhập mã PIN ở cây ATM hoặc nhập dữ liệu khảo sát thu nhập đến khi nhập số 0 thì dừng lại, chúng ta có biết trước người dùng sẽ nhập bao nhiêu lần không? Tại sao không dùng được lệnh for range() trong trường hợp này?'.", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh phát hiện cần có câu lệnh lặp dựa trên việc kiểm tra điều kiện (câu lệnh while).", "c) Sản phẩm:")
    engine.add_paragraph_body("GV dẫn dắt vào bài mới: Bài 21 - Câu lệnh lặp while.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (50 phút)")
    
    engine.add_paragraph_body("2.1. Cú pháp và cơ chế hoạt động của câu lệnh while", "► Hoạt động con:")
    engine.add_paragraph_body("Cú pháp: while <điều kiện>: \\n    <khối lệnh lặp>.")
    engine.add_paragraph_body("Cơ chế: Trước mỗi vòng lặp, Python đánh giá <điều kiện>. Nếu True thì thực hiện khối lệnh bên trong, nếu False thì kết thúc vòng lặp.")
    engine.add_code_block(
        "# In các số từ 1 đến 5:\n"
        "i = 1\n"
        "while i <= 5:\n"
        "    print(i, end=' ')\n"
        "    i = i + 1  # Cập nhật điều kiện",
        caption="Minh họa cú pháp câu lệnh lặp while:"
    )

    engine.add_paragraph_body("2.2. So sánh và chuyển đổi giữa for và while", "► Hoạt động con:")
    headers_sosanh = ["Tiêu chí so sánh", "Vòng lặp for", "Vòng lặp while"]
    rows_sosanh = [
        ["Số lần lặp", "Xác định trước (dựa trên range hoặc tập hợp)", "Chưa biết trước (phụ thuộc vào điều kiện dừng)"],
        ["Biến điều khiển", "Tự động nhận giá trị qua từng phần tử", "Lập trình viên phải tự khởi tạo và tự cập nhật"],
        ["Nguy cơ lặp vô tận", "Rất hiếm khi xảy ra", "Dễ xảy ra nếu quên lệnh cập nhật biến"]
    ]
    engine.add_comparison_table(headers_sosanh, rows_sosanh)

    engine.add_paragraph_body("2.3. Ba cấu trúc lập trình cơ bản", "► Hoạt động con:")
    engine.add_paragraph_body("Định lý Böhm-Jacopini khẳng định mọi phần mềm đều cấu thành từ 3 cấu trúc:\n• Cấu trúc tuần tự: Thực hiện từng lệnh từ trên xuống dưới.\n• Cấu trúc rẽ nhánh: Lựa chọn khối lệnh theo điều kiện (if, if-else).\n• Cấu trúc lặp: Thực hiện lặp lại khối lệnh (for, while).")

    engine.add_callout_box(
        "LƯU Ý SƯ PHẠM VỀ VÒNG LẶP VÔ HẠN (INFINITE LOOP)",
        "1. Lỗi quên cập nhật biến đếm: Nếu trong thân vòng lặp không có câu lệnh làm thay đổi giá trị điều kiện (ví dụ i = i + 1), điều kiện lặp luôn True khiến chương trình chạy mãi mãi không dừng.\n"
        "2. Cách ngắt chương trình: Hướng dẫn học sinh sử dụng phím tắt Ctrl + C để dừng ngay lập tức chương trình bị treo vòng lặp vô tận."
    )

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập thực hành tại phòng máy (15 phút)")
    engine.add_paragraph_body("Nhiệm vụ 1: Lập trình tính tổng các chữ số của một số nguyên n (SBT 21.9).\nNhiệm vụ 2: Chuyển đổi đoạn mã for sang while (SBT 21.4).\nNhiệm vụ 3: Tìm số tự nhiên n nhỏ nhất để tổng nghịch đảo S = 1 + 1/2 + ... + 1/n >= 2 (SBT 21.6).", "• Nội dung:")
    engine.add_paragraph_body("Học sinh hoàn thành code, gỡ lỗi và ghi nhận kết quả.", "• Sản phẩm:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng kiến thức vào bài toán thực tiễn (10 phút)")
    engine.add_paragraph_body("Lập trình kiểm tra số Palindrom (số đối xứng - SBT 21.13).\nLập trình chương trình khảo sát hộ nghèo và tính thu nhập bình quân (SBT 21.11).", "• Nhiệm vụ:")

    # Hoạt động 5: Dặn dò
    engine.add_subsection_header("Hoạt động 5:", "Tổng kết và Dặn dò (5 phút)")
    engine.add_paragraph_body("Ghi nhớ cú pháp while, điều kiện dừng và cách chuyển đổi tương đương for - while.", "•")
    engine.add_paragraph_body("Làm đầy đủ 14 bài tập trong Sách bài tập Tin học 10 (trang 43-45).", "•")

    # IV. ĐÁNH GIÁ MA TRẬN
    engine.add_section_header("IV", "Hệ thống câu hỏi đánh giá ma trận (Có đáp án)")
    engine.add_paragraph_body("Câu 1. Vòng lặp while kiểm tra điều kiện lặp khi nào?\n    A. Sau khi thực hiện khối lệnh    B. Trước khi thực hiện khối lệnh\n    C. Ở giữa khối lệnh             D. Khi chương trình kết thúc\n➔ Đáp án: B. Trước khi thực hiện khối lệnh.", italic=True)
    engine.add_paragraph_body("Câu 2. Để tránh vòng lặp vô tận trong while, thân vòng lặp bắt buộc phải:\n    A. Chứa lệnh rẽ nhánh if        B. Chứa lệnh làm thay đổi giá trị của biểu thức điều kiện\n    C. Chứa lệnh print()             D. Không cần làm gì thêm\n➔ Đáp án: B.", italic=True)
    engine.add_paragraph_body("Câu 3. Đoạn mã: i = 5; while i < 5: print(i); i += 1 sẽ in ra kết quả gì?\n    A. 5    B. 0 1 2 3 4    C. Không in gì    D. Lặp vô tận\n➔ Đáp án: C. Không in gì vì điều kiện i < 5 nhận giá trị False ngay từ đầu.", italic=True)

    # V. HỆ THỐNG BÀI TẬP SBT KÈM LỜI GIẢI THUẬT TOÁN
    engine.add_section_header("V", "Hệ thống bài tập Sách bài tập (SBT Tin học 10 KNTT) kèm Lời giải chi tiết")
    engine.add_paragraph_body("Dưới đây là 14 bài tập trọng tâm trong SBT Tin học 10 (Chủ đề 5 - Bài 21, trang 43-45) được biên soạn sư phạm kèm mã nguồn Python hoàn chỉnh:")

    sbt_data = [
        ("Bài 21.1: Phân tích hoạt động vòng lặp while (SBT Trang 43-44)",
         "Cho hai đoạn chương trình sau, hãy xác định kết quả in ra màn hình và thời điểm kết thúc:\n"
         "a) i = 1; while i < 5: print(1/(i + 2), end=' '); i = i + 1\n"
         "b) i = 5; while i < 5: print(1/(i + 2), end=' '); i = i + 1",
         "Lời giải thuật toán & Mã nguồn:\n"
         "a) Vòng lặp in ra các phân số gần đúng 1/3, 1/4, 1/5, 1/6 trên cùng một dòng. Quá trình dừng lại khi i = 5.\n"
         "b) Chương trình không in ra gì và kết thúc ngay, vì điều kiện ban đầu (5 < 5) là False."),

        ("Bài 21.2: Xác định điều kiện kết thúc nhập dữ liệu (SBT Trang 44)",
         "Đoạn chương trình sau thực hiện công việc gì và khi nào vòng lặp kết thúc?\n"
         "x = 1\nwhile x > 0:\n    x = int(input('Thu nhập của hộ tiếp theo: '))",
         "Lời giải thuật toán & Mã nguồn:\n"
         "Chương trình cho phép nhập liên tục thu nhập của các hộ gia đình.\n"
         "Vòng lặp kết thúc khi người dùng nhập vào một số không dương (x <= 0)."),

        ("Bài 21.3: So sánh tính tương đương giữa for và while (SBT Trang 44)",
         "So sánh kết quả thực hiện của hai đoạn chương trình tính tổng từ 1 đến 10 bằng vòng for và vòng while.",
         "Lời giải thuật toán & Mã nguồn:\n"
         "Cả hai đoạn chương trình đều cho ra kết quả s = 55.\n"
         "Đoạn mã while mô phỏng chính xác hành vi của for range(1, 11) khi biến i được khởi tạo từ 1, tăng mỗi lần 1 đơn vị và dừng khi i = 11."),

        ("Bài 21.4: Viết lại vòng for bằng vòng while (SBT Trang 44)",
         "Hãy sử dụng câu lệnh lặp while để thay thế câu lệnh for sau:\n"
         "s = 0\nfor i in range(5, 11):\n    s = s + i*i\nprint(s)",
         "Lời giải thuật toán & Mã nguồn:\n"
         "s = 0\ni = 5\nwhile i < 11:\n    s = s + i*i\n    i = i + 1\nprint(s)"),

        ("Bài 21.5: Mô hình tổng quát chuyển đổi for sang while (SBT Trang 44)",
         "Hãy nêu quy tắc tổng quát để chuyển đổi câu lệnh: for <biến> in range(gia_tri1, gia_tri2): <khối lệnh> sang while.",
         "Lời giải thuật toán & Mã nguồn:\n"
         "Mô hình tương đương:\n"
         "<biến> = gia_tri1\nwhile <biến> < gia_tri2:\n    <khối lệnh>\n    <biến> = <biến> + 1"),

        ("Bài 21.6: Tìm số tự nhiên nhỏ nhất để tổng nghịch đảo vượt ngưỡng (SBT Trang 45)",
         "Viết chương trình tìm số tự nhiên i nhỏ nhất sao cho: s = 1 + 1/2 + 1/3 + ... + 1/i >= 2.",
         "Lời giải thuật toán & Mã nguồn:\n"
         "s = 0\ni = 0\nwhile s < 2:\n    i = i + 1\n    s = s + 1/i\nprint('Giá trị i cần tìm =', i)\n# Kết quả tìm được là i = 4 (s = 1 + 1/2 + 1/3 + 1/4 = 2.0833 >= 2)"),

        ("Bài 21.7: Đếm các số thỏa mãn điều kiện chia hết (SBT Trang 45)",
         "Viết chương trình đếm xem trong 100 số tự nhiên đầu tiên (1 đến 100) có bao nhiêu số chia hết cho 5 hoặc chia cho 3 dư 1.",
         "Lời giải thuật toán & Mã nguồn:\n"
         "dem = 0\ni = 1\nwhile i <= 100:\n    if (i % 5 == 0) or (i % 3 == 1):\n        dem = dem + 1\n    i = i + 1\nprint('Số các số cần tìm =', dem)"),

        ("Bài 21.8: Giải bài toán Vừa gà vừa chó bằng vòng lặp while (SBT Trang 45)",
         "Sử dụng câu lệnh while để giải bài toán dân gian Vừa gà vừa chó (36 con, 100 chân).",
         "Lời giải thuật toán & Mã nguồn:\n"
         "k = 0\nwhile k <= 36:\n    if (k * 2 + (36 - k) * 4 == 100):\n        print('Số gà là:', k)\n        print('Số chó là:', 36 - k)\n    k = k + 1"),

        ("Bài 21.9: Tính tổng các chữ số của số nguyên dương n (SBT Trang 45)",
         "Viết chương trình nhập số tự nhiên n từ bàn phím và tính tổng các chữ số của nó.",
         "Lời giải thuật toán & Mã nguồn:\n"
         "n = int(input('Nhập số nguyên dương n: '))\ntong = 0\ntam = n\nwhile tam > 0:\n    tong = tong + tam % 10\n    tam = tam // 10\nprint('Tổng các chữ số của', n, 'là:', tong)"),

        ("Bài 21.10: In bảng số 10x10 từ 1 đến 100 (SBT Trang 45)",
         "Viết chương trình in các số tự nhiên từ 1 tới 100 thành 1 bảng gồm 10 hàng, mỗi hàng 10 số bằng vòng lặp while.",
         "Lời giải thuật toán & Mã nguồn:\n"
         "i = 0\nwhile i < 10:\n    j = 1\n    while j <= 10:\n        print(i * 10 + j, end='\\t')\n        j = j + 1\n    print()\n    i = i + 1"),

        ("Bài 21.11: Khảo sát xã hội học về mức thu nhập hộ nghèo (SBT Trang 45)",
         "Viết chương trình nhập thu nhập từng hộ gia đình (kết thúc khi nhập 0). Xác định số hộ nghèo (< 20 triệu) và thu nhập bình quân.",
         "Lời giải thuật toán & Mã nguồn:\n"
         "so_ho = 0\nso_ho_ngheo = 0\ntong_thunhap = 0\ntong_thunhap_ngheo = 0\nthunhap = float(input('Thu nhập hộ gia đình (triệu đồng, nhập 0 để dừng): '))\nwhile thunhap > 0:\n    so_ho += 1\n    tong_thunhap += thunhap\n    if thunhap < 20:\n        so_ho_ngheo += 1\n        tong_thunhap_ngheo += thunhap\n    thunhap = float(input('Thu nhập hộ tiếp theo: '))\nif so_ho > 0:\n    print('Tổng số hộ khảo sát:', so_ho, '- Thu nhập bình quân:', tong_thunhap/so_ho)\n    if so_ho_ngheo > 0:\n        print('Số hộ nghèo:', so_ho_ngheo, '- Bình quân hộ nghèo:', tong_thunhap_ngheo/so_ho_ngheo)"),

        ("Bài 21.12: Phân tích 3 cấu trúc lập trình trong bài toán khảo sát (SBT Trang 45)",
         "Chỉ ra các khối lệnh tương ứng với 3 cấu trúc lập trình cơ bản trong bài toán khảo sát thu nhập.",
         "Lời giải thuật toán & Mã nguồn:\n"
         "• Cấu trúc tuần tự: Các lệnh khởi tạo biến ban đầu và xuất kết quả cuối cùng.\n"
         "• Cấu trúc lặp: Vòng lặp while thunhap > 0 lặp lại quá trình nhập và tích lũy.\n"
         "• Cấu trúc rẽ nhánh: Lệnh if thunhap < 20 để phân loại hộ nghèo."),

        ("Bài 21.13: Kiểm tra số đối xứng Palindrom (SBT Trang 45)",
         "Số Palindrom là số đọc xuôi hay đọc ngược đều có giá trị bằng nhau (ví dụ 121, 135531). Viết chương trình kiểm tra một số có phải Palindrom.",
         "Lời giải thuật toán & Mã nguồn:\n"
         "n = int(input('Nhập số tự nhiên n: '))\nso_dao = 0\ntam = n\nwhile tam > 0:\n    so_dao = so_dao * 10 + tam % 10\n    tam = tam // 10\nif so_dao == n:\n    print(n, 'là số Palindrom')\nelse:\n    print(n, 'không phải là số Palindrom')"),

        ("Bài 21.14: Tìm số hoàn hảo đầu tiên lớn hơn n (SBT Trang 45)",
         "Số hoàn hảo là số tự nhiên bằng tổng các ước số thực sự của nó (ví dụ 6 = 1 + 2 + 3, 28 = 1 + 2 + 4 + 7 + 14). Viết chương trình tìm số hoàn hảo đầu tiên lớn hơn n.",
         "Lời giải thuật toán & Mã nguồn:\n"
         "n = int(input('Nhập số tự nhiên n: '))\ntim_thay = False\ns = n + 1\nwhile not tim_thay:\n    tong_uoc = 0\n    for i in range(1, s // 2 + 1):\n        if s % i == 0:\n            tong_uoc += i\n    if tong_uoc == s:\n        tim_thay = True\n        print('Số hoàn hảo đầu tiên lớn hơn', n, 'là:', s)\n    else:\n        s = s + 1")
    ]

    for title, q_content, ans_content in sbt_data:
        engine.add_subsection_header("•", title)
        engine.add_paragraph_body(q_content)
        engine.add_callout_box("HƯỚNG DẪN THUẬT TOÁN & MÃ NGUỒN", ans_content)

    # VI. PHIẾU HỌC TẬP
    engine.add_section_header("VI", "Phiếu học tập và Bảng tiêu chí đánh giá (Rubric)")
    headers_pht = ["Nhiệm vụ", "Yêu cầu thực hiện", "Điểm tối đa", "Điểm nhóm tự chấm"]
    rows_pht = [
        ["Nhiệm vụ 1", "Viết đúng câu lệnh while và điều khiển biến lặp chính xác.", "2.5 điểm", "..."],
        ["Nhiệm vụ 2", "Chuyển đổi thành thạo giữa vòng lặp for và while.", "2.5 điểm", "..."],
        ["Nhiệm vụ 3", "Lập trình bài toán tính tổng chữ số hoặc kiểm tra số Palindrom.", "3.5 điểm", "..."],
        ["Nhiệm vụ 4", "Không để xảy ra lỗi lặp vô tận, tinh thần làm việc nhóm nghiêm túc.", "1.5 điểm", "..."],
        ["TỔNG ĐIỂM", "Đánh giá chung kết quả làm việc nhóm", "10 điểm", "..."]
    ]
    engine.add_comparison_table(headers_pht, rows_pht)

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-21-cau-lenh-lap-while.docx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong tai lieu Word tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai21_document()
