# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 18: Các lệnh vào ra đơn giản
Chuẩn Công văn 5512/BGDĐT kết hợp cẩm nang sư phạm và toàn bộ 11 bài tập SBT có đáp án của tác giả.
"""

import os
from vietteach_docx_engine import VietTeachDocxEngine

def create_bai18_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 10 - Bài 18",
        subtitle="Các lệnh vào ra đơn giản"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 18",
        lesson_name="Các lệnh vào ra đơn giản",
        topic="Chủ đề 5: Giải quyết vấn đề với sự trợ giúp của máy tính (Lập trình Python)",
        duration="02 tiết (90 phút)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Học sinh hiểu được chức năng và cú pháp lệnh xuất dữ liệu print() cùng các tham số mở rộng sep (kí tự phân cách) và end (kí tự kết thúc dòng).", "•")
    engine.add_paragraph_body("Nắm vững cú pháp lệnh nhập dữ liệu input(), hiểu rõ cơ chế chương trình dừng chờ người dùng gõ từ bàn phím.", "•")
    engine.add_paragraph_body("Hiểu được bản chất dữ liệu nhận từ input() luôn là kiểu xâu (str); nắm vững vai trò của các hàm chuyển đổi kiểu dữ liệu int(), float(), str().", "•")
    engine.add_paragraph_body("Sử dụng thành thạo các phép toán số học trong Python: cộng (+), trừ (-), nhân (*), chia thực (/), chia lấy nguyên (//), chia lấy dư (%), lũy thừa (**).", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa): Nhận biết đúng các câu lệnh nhập/xuất, các hàm ép kiểu và các toán tử số học trong Python.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc): Viết được chương trình tương tác người - máy hoàn chỉnh (nhập tham số đầu vào, tính toán và xuất kết quả theo mẫu yêu cầu).", "•")
    engine.add_paragraph_body("Năng lực giải quyết vấn đề: Vận dụng công thức Heron tính diện tích tam giác và bài toán tính tiền điện tiêu thụ bậc thang vào mã nguồn thực tế.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự tra cứu cú pháp, thử nghiệm các trường hợp dữ liệu nhập khác nhau để phát hiện lỗi kiểu dữ liệu (ValueError).", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Tính kiên nhẫn và cẩn trọng khi nhập xuất dữ liệu và kiểm soát kiểu dữ liệu.", "•")
    engine.add_paragraph_body("Ý thức tổ chức giao diện chương trình thân thiện, thông báo rõ ràng cho người dùng.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Máy tính giáo viên, máy chiếu/TV, slide bài giảng PowerPoint Bài 18, phần mềm Python 3.10+ (IDLE), phiếu học tập số 1 và 2.", "• Đối với giáo viên:")
    engine.add_paragraph_body("Sách giáo khoa Tin học 10 và Sách bài tập Tin học 10 (Bộ sách Kết nối tri thức với cuộc sống); vở ghi bài; phòng máy tính đã cài đặt Python 3.x.", "• Đối với học sinh:")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học (Chuẩn công văn 5512)")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động - Sự cần thiết của việc nhập dữ liệu từ bàn phím (10 phút)")
    engine.add_paragraph_body("Gợi mở nhu cầu viết chương trình linh hoạt, có thể nhận dữ liệu tùy biến từ người dùng mà không cần sửa đổi mã nguồn.", "a) Mục tiêu:")
    engine.add_paragraph_body("Giáo viên đặt tình huống: 'Trong các bài trước, ta gán cố định a = 15, b = 4 trong code. Nếu muốn tính với số khác thì phải mở mã nguồn ra sửa. Làm thế nào để chương trình tự hỏi và nhận số liệu từ bàn phím mỗi khi chạy?'.", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh phát hiện cần có lệnh nhập dữ liệu từ bàn phím (lệnh input()).", "c) Sản phẩm:")
    engine.add_paragraph_body("GV dẫn dắt vào bài mới: Các lệnh vào ra đơn giản trong Python.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (50 phút)")
    
    engine.add_paragraph_body("2.1. Lệnh xuất dữ liệu print() và tham số sep, end", "► Hoạt động con:")
    engine.add_paragraph_body("Cú pháp mở rộng: print(giá_trị_1, giá_trị_2, ..., sep=' ', end='\\n'). Mặc định sep là 1 dấu cách và end là xuống dòng.")
    engine.add_code_block(
        ">>> print(1, 2, 3)                # 1 2 3\n"
        ">>> print(1, 2, 3, sep=' - ')     # 1 - 2 - 3\n"
        ">>> print(1, 2, 3, sep='')        # 123\n"
        ">>> print('A', end=' '); print('B') # A B (khong xuong dong)",
        caption="Minh họa tham số sep và end trong hàm print():"
    )

    engine.add_paragraph_body("2.2. Lệnh nhập dữ liệu input() và chuyển đổi kiểu (Ép kiểu)", "► Hoạt động con:")
    engine.add_paragraph_body("Cú pháp: biến = input('Dòng thông báo: '). LƯU Ý SỐNG CÒN: Giá trị trả về của input() luôn là kiểu xâu (str). Do đó để tính toán số học, bắt buộc phải ép kiểu bằng int() hoặc float().")
    
    headers_epkieu = ["Cú pháp ép kiểu", "Mục đích sử dụng", "Ví dụ câu lệnh", "Kết quả / Lưu ý"]
    rows_epkieu = [
        ["int(input())", "Nhập vào một số nguyên", "n = int(input('Nhập n: '))", "Nhập 5 ➔ n = 5 (int). Nhập '5.5' sẽ báo ValueError"],
        ["float(input())", "Nhập vào một số thực", "x = float(input('Nhập x: '))", "Nhập 3.14 ➔ x = 3.14 (float)"],
        ["str(giá_trị)", "Chuyển số sang xâu kí tự", "s = str(2026)", "s nhận xâu '2026'"]
    ]
    engine.add_comparison_table(headers_epkieu, rows_epkieu)

    engine.add_paragraph_body("2.3. Các toán tử số học trong Python", "► Hoạt động con:")
    headers_math = ["Toán tử", "Tên phép toán", "Ví dụ trong Python", "Kết quả thực thi"]
    rows_math = [
        ["+", "Phép cộng", "15 + 4", "19"],
        ["-", "Phép trừ", "15 - 4", "11"],
        ["*", "Phép nhân", "15 * 4", "60"],
        ["/", "Phép chia thực", "15 / 4", "3.75 (luôn là float)"],
        ["//", "Phép chia lấy nguyên", "15 // 4", "3 (lấy phần thương nguyên)"],
        ["%", "Phép chia lấy dư", "15 % 4", "3 (lấy số dư)"],
        ["**", "Phép lũy thừa", "2 ** 3; 16 ** 0.5", "8; 4.0 (căn bậc hai)"]
    ]
    engine.add_comparison_table(headers_math, rows_math)

    engine.add_callout_box(
        "LƯU Ý SƯ PHẠM QUAN TRỌNG KHI DẠY LỆNH INPUT()",
        "1. Hiện tượng 2 * input(): Nếu viết x = input() rồi in 2 * x, khi nhập 5 học sinh thường tưởng kết quả ra 10 nhưng thực tế lại ra '55' vì phép nhân xâu với số nguyên là phép lặp lại xâu.\n"
        "2. Không thể ép kiểu biểu thức chuỗi: Lệnh int('5*2') hoặc float('123+5.5') sẽ báo lỗi cú pháp ValueError vì int() và float() chỉ chuyển đổi chuỗi thuần số chứ không tự tính toán biểu thức bên trong chuỗi."
    )

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập thực hành tại phòng máy (15 phút)")
    engine.add_paragraph_body("Nhiệm vụ 1: Viết chương trình nhập vào giá tiền 1 thiệp và số lượng thiệp cần mua, in ra tổng số tiền cần thanh toán.\nNhiệm vụ 2: Viết chương trình nhập đáy trên, đáy dưới, chiều cao hình thang và tính diện tích.", "• Nội dung:")
    engine.add_paragraph_body("Học sinh hoàn thành 2 bài thực hành, kiểm tra đúng kết quả với dữ liệu thử.", "• Sản phẩm:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng kiến thức vào bài toán tính tiền điện và công thức Heron (10 phút)")
    engine.add_paragraph_body("Viết chương trình tính tiền điện tiêu thụ: 100 kW đầu tính giá đơn giá, các kW vượt quá 100 tính giá tăng thêm 10%.", "• Bài toán 1:")
    engine.add_paragraph_body("Viết chương trình nhập 3 cạnh tam giác a, b, c và tính chu vi, diện tích theo công thức Heron.", "• Bài toán 2:")

    # Hoạt động 5: Dặn dò
    engine.add_subsection_header("Hoạt động 5:", "Tổng kết và Dặn dò (5 phút)")
    engine.add_paragraph_body("Ghi nhớ cú pháp print(sep, end), nguyên tắc ép kiểu int(input()) và float(input()), các phép toán // và %.", "•")
    engine.add_paragraph_body("Làm đầy đủ 11 bài tập trong Sách bài tập Tin học 10 (trang 38-39).", "•")

    # IV. ĐÁNH GIÁ MA TRẬN
    engine.add_section_header("IV", "Hệ thống câu hỏi đánh giá ma trận (Có đáp án)")
    engine.add_paragraph_body("Câu 1. Lệnh nào sau đây dùng để nhập dữ liệu từ bàn phím trong Python?\n    A. print()    B. input()    C. scan()    D. get()\n➔ Đáp án: B. input()", italic=True)
    engine.add_paragraph_body("Câu 2. Để nhập một số thực từ bàn phím, ta viết như thế nào?\n    A. float(input())    B. int(input())    C. input(float)    D. real(input())\n➔ Đáp án: A. float(input())", italic=True)
    engine.add_paragraph_body("Câu 3. Kết quả của phép toán 20 // 6 và 20 % 6 lần lượt là:\n    A. 3 và 2    B. 3.33 và 2    C. 3 và 0    D. 2 và 3\n➔ Đáp án: A. (20 chia 6 được 3 dư 2).", italic=True)

    # V. TOÀN BỘ BÀI TẬP TRONG SÁCH BÀI TẬP (SBT) KÈM ĐÁP ÁN CỦA TÁC GIẢ
    engine.add_section_header("V", "Toàn bộ bài tập Sách bài tập (SBT Tin học 10 KNTT) kèm Đáp án tác giả")
    engine.add_paragraph_body("Dưới đây là đầy đủ 11 bài tập trong Sách bài tập Tin học 10 (Chủ đề 5 - Bài 18, trang 38-39) và phần Đáp án / Hướng dẫn giải chuẩn của tác giả viết sách (trang 103 - 105):")

    sbt_data = [
        ("Bài 18.1 (In hình tam giác sao - SBT Trang 38)",
         "Em hãy viết chương trình in ra hình sau:\n"
         "   *\n"
         "  ***\n"
         " *****\n"
         "*******",
         "Đáp án của tác giả (Trang 103):\n"
         "Có thể dùng các câu lệnh print liên tiếp như sau:\n"
         "print(\"   *\")\n"
         "print(\"  ***\")\n"
         "print(\" *****\")\n"
         "print(\"*******\")\n"
         "(Ở đây dùng dấu cách để căn chỉnh các dấu sao)."),

        ("Bài 18.2 (Ghép và nhân xâu - SBT Trang 38)",
         "Em hãy cho biết kết quả thực hiện các câu lệnh sau:\n"
         "a) print(\"m\" + \"m\" + \"m\")\n"
         "b) print(\"m\" + 3*\"k\")",
         "Đáp án của tác giả (Trang 103):\n"
         "a) mmm.\n"
         "b) mkkk."),

        ("Bài 18.3 (Phát hiện lệnh báo lỗi - SBT Trang 38)",
         "Những lệnh nào trong các lệnh sau sẽ báo lỗi?\n"
         "a) int(\"5*2\")\n"
         "b) float(123)\n"
         "c) str(5)\n"
         "d) float(\"123 + 5.5\")",
         "Đáp án của tác giả (Trang 103):\n"
         "18.3. Lệnh a và d báo lỗi.\n"
         "Lí do: các câu lệnh int(), float() không chuyển đổi xâu dạng biểu thức sang kiểu số."),

        ("Bài 18.4 (Xác định giá trị trả lại - SBT Trang 38)",
         "Em hãy cho biết giá trị mà các câu lệnh sau trả lại:\n"
         "a) int(5 + 3)\n"
         "b) str(5 + 3)\n"
         "c) float(4 + 5)\n"
         "d) int(4.3 + 2)",
         "Đáp án của tác giả (Trang 103):\n"
         "a) 8.\n"
         "b) '8'.\n"
         "c) 9.0.\n"
         "d) 6 (vì 4.3 + 2 = 6.3, lấy phần nguyên là 6)."),

        ("Bài 18.5 (Bản chất lệnh input - SBT Trang 38)",
         "Khi thực hiện câu lệnh x = input(\"Nhập giá trị x: \") bạn Lan gõ vào số 5. Câu lệnh tiếp theo print(2*x) sẽ cho kết quả như thế nào?\n"
         "A. 10       B. 2*x      C. '55'     D. Thông báo câu lệnh sai.",
         "Đáp án của tác giả (Trang 104):\n"
         "18.5. C.\n"
         "Giải thích: Số 5 bạn Lan gõ vào được hiểu là kí tự '5', câu lệnh print(2*x) sẽ in ra trên màn hình xâu kí tự có giá trị là '55' = 2*'5'."),

        ("Bài 18.6 (Tính tiền mua thiệp - SBT Trang 39)",
         "Em hãy viết chương trình để tính số tiền bạn Lan phải trả khi mua thiệp mừng năm mới. Yêu cầu giá tiền 1 thiệp và số thiệp bạn Lan mua là các số nguyên được nhập vào từ bàn phím.",
         "Đáp án của tác giả (Trang 104):\n"
         "Chương trình có thể được viết như sau:\n"
         "#Tính tiền mua hàng\n"
         "dongia = int(input(\"Giá tiền 1 thiệp: \"))\n"
         "soluong = int(input(\"Số thiệp bạn Lan mua: \"))\n"
         "print(\"Số tiền bạn Lan cần thanh toán là: \", dongia*soluong, \"đồng\")"),

        ("Bài 18.7 (Đổi ngày, giờ, phút, giây thành giây - SBT Trang 39)",
         "Em hãy viết chương trình đổi thời gian được tính bằng ngày, giờ, phút, giây được nhập vào từ bàn phím thành thời gian được tính bằng giây.",
         "Đáp án của tác giả (Trang 104):\n"
         "Lưu ý 1 ngày = 24 giờ, 1 giờ = 60 phút, 1 phút = 60 giây. Chương trình có thể viết như sau:\n"
         "#Đổi thời gian ngày, giờ, phút, giây thành giây\n"
         "so_ngay = int(input(\"Số ngày: \"))\n"
         "so_gio = int(input(\"Số giờ: \"))\n"
         "so_phut = int(input(\"Số phút: \"))\n"
         "so_giay = int(input(\"Số giây: \"))\n"
         "ss = ((((so_ngay*24) + so_gio)*60) + so_phut)*60 + so_giay\n"
         "print(so_ngay, \"ngày\", so_gio, \"giờ\", so_phut, \"phút và\", so_giay, \"giây =\", ss, \"giây\")"),

        ("Bài 18.8 (Đổi giây thành ngày, giờ, phút, giây - SBT Trang 39)",
         "Em hãy viết chương trình đổi thời gian được tính bằng số giây được nhập vào từ bàn phím thành thời gian được tính bằng ngày, giờ, phút, giây.",
         "Đáp án của tác giả (Trang 104):\n"
         "(Tham khảo Câu 17.12) Chương trình có thể viết như sau:\n"
         "#Đổi giây thành ngày, giờ, phút, giây\n"
         "ss = int(input(\"Thời gian tính bằng số giây: \"))\n"
         "songay = ss//86400\n"
         "sogiay = ss%86400\n"
         "sogio = sogiay//3600\n"
         "sogiay = sogiay%3600\n"
         "sophut = sogiay//60\n"
         "sogiay = sogiay%60\n"
         "print(ss, \"giây =\", songay, \"ngày\", sogio, \"giờ\", sophut, \"phút\", sogiay, \"giây\")"),

        ("Bài 18.9 (Tính diện tích hình thang - SBT Trang 39)",
         "Em hãy viết chương trình tính diện tích hình thang với độ dài đáy trên, đáy dưới và chiều cao được nhập vào từ bàn phím.",
         "Đáp án của tác giả (Trang 104):\n"
         "Chương trình có thể viết như sau:\n"
         "#Tính diện tích hình thang\n"
         "day_tren = float(input(\"Độ dài đáy trên: \"))\n"
         "day_duoi = float(input(\"Độ dài đáy dưới: \"))\n"
         "chieucao = float(input(\"Độ dài chiều cao: \"))\n"
         "S_hinhthang = (day_tren + day_duoi)*chieucao/2\n"
         "print(\"Diện tích hình thang đã cho: \", S_hinhthang)"),

        ("Bài 18.10 (Tính tiền điện tiêu thụ - SBT Trang 39)",
         "Tiền điện được tính như sau: mỗi 1 kW sau 100 kW đầu tiên phải trả thêm 10% đơn giá điện quy định. Em hãy viết chương trình tính tiền điện, trong đó đơn giá và lượng điện tiêu thụ (lớn hơn 100 kW) là các số nguyên được nhập vào từ bàn phím.",
         "Đáp án của tác giả (Trang 105):\n"
         "Chương trình có thể viết như sau:\n"
         "#Tính tiền điện tiêu thụ\n"
         "don_gia = int(input(\"Đơn giá điện: \"))\n"
         "so_kW_tieuthu = int(input(\"Lượng điện tiêu thụ: \")) # Lớn hơn 100kW\n"
         "tien_dien = 100*don_gia + (so_kW_tieuthu - 100)*don_gia*1.1 # Thêm 10% cho mỗi kW sau 100kW đầu\n"
         "print(\"Tiền điện phải trả là: \", tien_dien, \"đồng\")"),

        ("Bài 18.11 (Tính chu vi & diện tích tam giác theo Heron - SBT Trang 39)",
         "Em hãy viết chương trình nhập ba số thực dương a, b, c và tính chu vi, diện tích của tam giác có độ dài các cạnh là a, b, c (a, b, c > 0 và thoả mãn bất đẳng thức tam giác).",
         "Đáp án của tác giả (Trang 105):\n"
         "Sử dụng công thức Heron tính diện tích tam giác: S = [p(p - a)(p - b)(p - c)]^0.5 với p là nửa chu vi tam giác. Chương trình có thể viết như sau:\n"
         "#Tính diện tích tam giác có ba cạnh a, b, c\n"
         "a = float(input(\"Nhập độ dài cạnh a của tam giác: \"))\n"
         "b = float(input(\"Nhập độ dài cạnh b của tam giác: \"))\n"
         "c = float(input(\"Nhập độ dài cạnh c của tam giác: \"))\n"
         "p = (a + b + c)/2\n"
         "S_tamgiac = (p*(p - a)*(p - b)*(p - c))**0.5\n"
         "print(\"Chu vi tam giác =: \", p*2)\n"
         "print(\"Diện tích tam giác =: \", S_tamgiac)")
    ]

    for title, q_content, ans_content in sbt_data:
        engine.add_subsection_header("•", title)
        engine.add_paragraph_body(q_content)
        engine.add_callout_box("ĐÁP ÁN CỦA TÁC GIẢ VIẾT SÁCH", ans_content)

    # VI. PHIẾU HỌC TẬP
    engine.add_section_header("VI", "Phiếu học tập và Bảng tiêu chí đánh giá (Rubric)")
    headers_pht = ["Nhiệm vụ", "Yêu cầu thực hiện", "Điểm tối đa", "Điểm nhóm tự chấm"]
    rows_pht = [
        ["Nhiệm vụ 1", "Sử dụng đúng hàm print() với tham số sep và end.", "2.5 điểm", "..."],
        ["Nhiệm vụ 2", "Thực hiện đúng lệnh input() kết hợp int() và float() để nhập số liệu.", "3.5 điểm", "..."],
        ["Nhiệm vụ 3", "Viết đúng chương trình tính tiền điện hoặc công thức Heron diện tích tam giác.", "3.0 điểm", "..."],
        ["Nhiệm vụ 4", "Tác phong làm việc nhóm cẩn thận, hoàn thành đúng tiến độ.", "1.0 điểm", "..."],
        ["TỔNG ĐIỂM", "Đánh giá chung kết quả làm việc nhóm", "10 điểm", "..."]
    ]
    engine.add_comparison_table(headers_pht, rows_pht)

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-18-cac-lenh-vao-ra-don-gian.docx")
    engine.save(out_path)
    return out_path

if __name__ == "__main__":
    create_bai18_document()
