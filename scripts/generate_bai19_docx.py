# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 19: Câu lệnh rẽ nhánh if
Chuẩn Công văn 5512/BGDĐT kết hợp cẩm nang sư phạm và toàn bộ 12 bài tập SBT có đáp án của tác giả.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_bai19_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 10 - Bài 19",
        subtitle="Câu lệnh rẽ nhánh if"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 19",
        lesson_name="Câu lệnh rẽ nhánh if",
        topic="Chủ đề 5: Giải quyết vấn đề với sự trợ giúp của máy tính (Lập trình Python)",
        duration="02 tiết (90 phút)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Học sinh hiểu được khái niệm biểu thức lôgic trong Python, bản chất kiểu dữ liệu Boolean chỉ nhận một trong hai giá trị True hoặc False.", "•")
    engine.add_paragraph_body("Sử dụng thành thạo các toán tử so sánh (==, !=, <, <=, >, >=) và các toán tử lôgic kết hợp (and, or, not) để thiết lập điều kiện rẽ nhánh.", "•")
    engine.add_paragraph_body("Hiểu rõ cú pháp, sơ đồ khối và cơ chế hoạt động của câu lệnh điều kiện if dạng thiếu và if - else dạng đủ.", "•")
    engine.add_paragraph_body("Nắm vững quy tắc bắt buộc về dấu hai chấm (:) ở cuối dòng điều kiện và quy tắc thụt lề (Indentation - 4 dấu cách) để phân định khối lệnh trong Python.", "•")
    engine.add_paragraph_body("Biết cách lồng ghép các câu lệnh if (Nested if-else) để xử lý các bài toán rẽ nhiều nhánh loại trừ lẫn nhau.", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa): Nhận biết đúng điều kiện rẽ nhánh, phát hiện và sửa chữa các lỗi cú pháp về dấu hai chấm, nhầm lẫn giữa '=' và '==', lỗi thụt dòng (IndentationError).", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc): Viết được chương trình tương tác người - máy hoàn chỉnh có xử lý rẽ nhánh (kiểm tra tính chẵn lẻ, kiểm tra năm nhuận, phân loại chỉ số thể lực BMI, tính tiền bán cam khuyến mại).", "•")
    engine.add_paragraph_body("Năng lực giải quyết vấn đề và sáng tạo: Chuyển dịch thuật toán giải phương trình bậc nhất ax + b = c và phương trình bậc hai ax^2 + bx + c = 0 sang mã nguồn Python chuẩn xác.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Chủ động chạy thử các bộ dữ liệu biên (edge cases) để kiểm thử tính đúng đắn của toàn bộ các nhánh rẽ trong chương trình.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Tư duy logic khoa học, tính cẩn trọng, chặt chẽ trong suy luận khi bao quát mọi khả năng của bài toán.", "•")
    engine.add_paragraph_body("Tính kiên nhẫn khi gỡ lỗi thụt lề và cú pháp.", "•")
    engine.add_paragraph_body("Ý thức tổ chức mã nguồn sáng sủa, có chú thích rõ ràng theo chuẩn mực lập trình chuyên nghiệp.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Máy tính giáo viên kết nối máy chiếu/TV, bài giảng điện tử PowerPoint 16:9 Bài 19, phần mềm Python 3.10+ (IDLE), phiếu học tập số 1 và 2.", "• Đối với giáo viên:")
    engine.add_paragraph_body("Sách giáo khoa Tin học 10 và Sách bài tập Tin học 10 (Bộ sách Kết nối tri thức với cuộc sống); vở ghi bài; phòng máy tính đã cài đặt Python 3.x.", "• Đối với học sinh:")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học (Chuẩn công văn 5512)")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động - Sự cần thiết của cấu trúc rẽ nhánh (10 phút)")
    engine.add_paragraph_body("Giúp học sinh nhận ra các chương trình trước đây chỉ thực hiện tuần tự, máy móc; khơi gợi nhu cầu viết chương trình biết 'tự ra quyết định' tùy theo dữ liệu thực tế.", "a) Mục tiêu:")
    engine.add_paragraph_body("GV đưa tình huống: 'Trong đời sống: NẾU trời mưa THÌ mang áo mưa, NGƯỢC LẠI THÌ đi bình thường. Trong trường học: NẾU điểm thi >= 8.0 THÌ xếp loại Giỏi. Nếu máy tính chỉ chạy tuần tự từ trên xuống dưới thì làm sao xử lý được các tình huống phụ thuộc điều kiện như trên?'.", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh phát biểu sự cần thiết phải có câu lệnh kiểm tra điều kiện (câu lệnh if).", "c) Sản phẩm:")
    engine.add_paragraph_body("GV dẫn dắt giới thiệu bài mới: Bài 19 - Câu lệnh rẽ nhánh if.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (50 phút)")
    
    engine.add_paragraph_body("2.1. Biểu thức lôgic và các phép so sánh, toán tử and/or/not", "► Hoạt động con:")
    engine.add_paragraph_body("Biểu thức lôgic là biểu thức chỉ nhận giá trị Đúng (True) hoặc Sai (False).")
    
    headers_sosanh = ["Toán tử so sánh", "Ý nghĩa", "Ví dụ trong Python", "Kết quả (True/False)"]
    rows_sosanh = [
        ["==", "So sánh bằng", "10 == 10; 15 == 20", "True; False"],
        ["!=", "So sánh khác (không bằng)", "15 != 20; 5 != 5", "True; False"],
        ["<, <=", "Nhỏ hơn, Nhỏ hơn hoặc bằng", "5 < 10; 10 <= 10", "True; True"],
        [">, >=", "Lớn hơn, Lớn hơn hoặc bằng", "8 > 12; 15 >= 15", "False; True"]
    ]
    engine.add_comparison_table(headers_sosanh, rows_sosanh)

    headers_logic = ["Toán tử Lôgic", "Ý nghĩa", "Quy tắc chân lí", "Ví dụ thực tế"]
    rows_logic = [
        ["and", "Phép hội (VÀ)", "True khi CẢ HAI điều kiện cùng True", "(x > 0) and (x < 100)"],
        ["or", "Phép tuyển (HOẶC)", "True khi CÓ ÍT NHẤT MỘT điều kiện True", "(x < 0) or (x > 100)"],
        ["not", "Phủ định", "Đảo ngược giá trị: not True = False", "not (x == 0)"]
    ]
    engine.add_comparison_table(headers_logic, rows_logic)

    engine.add_paragraph_body("2.2. Câu lệnh if dạng thiếu", "► Hoạt động con:")
    engine.add_paragraph_body("Cú pháp: if <điều kiện>: \\n    <khối lệnh>. Cơ chế: Nếu <điều kiện> đúng (True) thì thực hiện <khối lệnh>, nếu sai (False) thì bỏ qua.")
    engine.add_code_block(
        "diem = float(input('Nhập điểm thi: '))\n"
        "if diem >= 8.0:\n"
        "    print('Chúc mừng bạn đạt loại Giỏi!')\n"
        "print('Kết thúc đánh giá.')",
        caption="Minh họa câu lệnh if dạng thiếu:"
    )

    engine.add_paragraph_body("2.3. Câu lệnh if - else dạng đủ", "► Hoạt động con:")
    engine.add_paragraph_body("Cú pháp: if <điều kiện>: \\n    <khối lệnh 1> \\nelse: \\n    <khối lệnh 2>.")
    engine.add_code_block(
        "# Kiểm tra tính chẵn lẻ (SBT 19.5)\n"
        "n = int(input('Nhập số nguyên n: '))\n"
        "if n % 2 == 0:\n"
        "    print(n, 'là số chẵn')\n"
        "else:\n"
        "    print(n, 'là số lẻ')",
        caption="Minh họa câu lệnh if - else dạng đủ:"
    )

    engine.add_callout_box(
        "LƯU Ý SƯ PHẠM VÀ BẪY LẬP TRÌNH BẮT BUỘC KHẮC SÂU",
        "1. Dấu hai chấm (:): Cả 'if <điều kiện>:' và 'else:' đều BẮT BUỘC phải có dấu hai chấm ở cuối dòng. Quên dấu hai chấm sẽ báo lỗi SyntaxError: expected ':'.\n"
        "2. Thụt lề (Indentation): Khối lệnh bên trong if và else bắt buộc phải thụt lề cùng cấp (thường là 4 dấu cách). Quên thụt lề hoặc thụt lề so le sẽ bị IndentationError.\n"
        "3. Phân biệt '=' và '==': Dấu '=' là phép gán biến, dấu '==' mới là phép so sánh bằng. Viết if x = 5: là lỗi cú pháp nghiêm trọng."
    )

    engine.add_paragraph_body("2.4. Kỹ thuật câu lệnh if lồng nhau (Nested if-else)", "► Hoạt động con:")
    engine.add_paragraph_body("Khi một bài toán có nhiều hơn 2 nhánh rẽ loại trừ nhau, ta có thể đặt một câu lệnh if-else bên trong khối lệnh của if hoặc else khác.")

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập thực hành tại phòng máy (15 phút)")
    engine.add_paragraph_body("Nhiệm vụ 1 (SBT 19.6): Viết chương trình kiểm tra năm dương lịch m có phải năm nhuận không.\nNhiệm vụ 2 (SBT 19.7): Viết chương trình nhập cân nặng và chiều cao, tính và phân loại chỉ số BMI.\nNhiệm vụ 3 (SBT 19.8): Tính tiền mua cam khuyến mại (> 10kg giảm giá 10% phần vượt).", "• Nội dung:")
    engine.add_paragraph_body("Học sinh hoàn thành code trên IDLE, nhập các bộ dữ liệu thử để kiểm chứng cả 2 nhánh if và else.", "• Sản phẩm:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng kiến thức vào bài toán thực tiễn (10 phút)")
    engine.add_paragraph_body("Giải bài toán kiểm tra 3 cạnh tam giác và tính chu vi, diện tích theo công thức Heron (SBT 19.9).\nGiải phương trình bậc nhất ax + b = c (SBT 19.10) và phương trình bậc hai ax^2 + bx + c = 0 (SBT 19.11).", "• Nhiệm vụ:")

    # Hoạt động 5: Dặn dò
    engine.add_subsection_header("Hoạt động 5:", "Tổng kết và Dặn dò (5 phút)")
    engine.add_paragraph_body("Ghi nhớ cú pháp if, if-else, quy tắc thụt lề và bảng toán tử so sánh / logic.", "•")
    engine.add_paragraph_body("Làm đầy đủ 12 bài tập trong Sách bài tập Tin học 10 (trang 40-41).", "•")

    # IV. ĐÁNH GIÁ MA TRẬN
    engine.add_section_header("IV", "Hệ thống câu hỏi đánh giá ma trận (Có đáp án)")
    engine.add_paragraph_body("Câu 1. Cú pháp câu lệnh điều kiện dạng thiếu trong Python là:\n    A. if <điều kiện> then <khối lệnh>    B. if <điều kiện>: <khối lệnh>\n    C. if (<điều kiện>) do <khối lệnh>    D. if <điều kiện> { <khối lệnh> }\n➔ Đáp án: B. if <điều kiện>: <khối lệnh>", italic=True)
    engine.add_paragraph_body("Câu 2. Để biểu diễn điều kiện 'Số x nằm trong khoảng (0; 50] hoặc lớn hơn 100', ta viết:\n    A. (x > 0 and x <= 50) or (x > 100)    B. (x >= 0 and x < 50) and (x > 100)\n    C. 0 < x <= 50 or x > 100             D. Cả A và C đều đúng\n➔ Đáp án: D.", italic=True)
    engine.add_paragraph_body("Câu 3. Trong Python, khối lệnh sau từ khóa else được thực hiện khi nào?\n    A. Khi điều kiện trong if đúng          B. Khi điều kiện trong if sai\n    C. Luôn luôn được thực hiện             D. Khi chương trình gặp lỗi\n➔ Đáp án: B. Khi điều kiện trong if sai (nhận giá trị False).", italic=True)

    # V. TOÀN BỘ BÀI TẬP TRONG SÁCH BÀI TẬP (SBT) KÈM ĐÁP ÁN CỦA TÁC GIẢ
    engine.add_section_header("V", "Toàn bộ bài tập Sách bài tập (SBT Tin học 10 KNTT) kèm Đáp án tác giả")
    engine.add_paragraph_body("Dưới đây là đầy đủ 12 bài tập trong Sách bài tập Tin học 10 (Chủ đề 5 - Bài 19, trang 40-41) và phần Đáp án / Hướng dẫn giải chuẩn của tác giả viết sách (trang 105 - 109):")

    sbt_data = [
        ("Bài 19.1 (Viết biểu thức lôgic trong Python - SBT Trang 40)",
         "Em hãy viết biểu thức lôgic trong Python tương ứng với mỗi câu sau:\n"
         "a) Số x nhỏ hơn 50.\n"
         "b) Số x nằm trong khoảng (50; 100].\n"
         "c) Số x nằm trong đoạn [0; 50] hoặc lớn hơn 100.",
         "Đáp án của tác giả (Trang 105):\n"
         "19.1.\n"
         "a) x < 50\n"
         "b) (x > 50) and (x <= 100)\n"
         "c) ((x >= 0) and (x <= 50)) or (x > 100)"),

        ("Bài 19.2 (Tìm giá trị m, n thoả mãn biểu thức - SBT Trang 40)",
         "Em hãy tìm một vài giá trị m, n thoả mãn các biểu thức sau:\n"
         "a) 50%m == 0 and n%4 != 0\n"
         "b) m%100 == 0 and m%400 != 0\n"
         "c) n%5 == 0 or (n%5 != 0 and n%3 == 0)",
         "Đáp án của tác giả (Trang 105):\n"
         "19.2.\n"
         "a) m là ước số của 50 và n không chia hết cho 4. Vậy có thể chọn, ví dụ m = 5, 10, 25,...; n = 3, 6, 7, 9,...\n"
         "b) m chia hết cho 100 nhưng không chia hết cho 400. Vậy có thể chọn, ví dụ m = 200, 300, 500,...\n"
         "c) n chia hết cho 5 hoặc n không chia hết cho 5 nhưng phải chia hết cho 3. Vậy có thể chọn, ví dụ n = 5, 6, 9, 10, 12,..."),

        ("Bài 19.3 (Viết biểu thức điều kiện tương ứng phát biểu - SBT Trang 40)",
         "Em hãy viết biểu thức điều kiện tương ứng với các phát biểu sau:\n"
         "a) m chia hết cho 100 nhưng không chia hết cho 400.\n"
         "b) x có giá trị không thuộc đoạn [0; 2].\n"
         "c) x có giá trị thuộc khoảng (2; 4) hoặc thuộc khoảng (5; 6).",
         "Đáp án của tác giả (Trang 105):\n"
         "19.3.\n"
         "a) (m%100==0) and (m%400!=0)\n"
         "b) not(x >= 0 and x <= 2) hoặc (x < 0) or (x > 2)\n"
         "c) (x > 2 and x < 4) or (x > 5 and x < 6)"),

        ("Bài 19.4 (Xác định giá trị các biến a, b, c - SBT Trang 40)",
         "Em hãy xác định giá trị của các biến a, b, c sau khi thực hiện các câu lệnh sau:\n"
         "a, b, c = 1, 2, 3\n"
         "a = (a < b) and (b < c)\n"
         "b = (b < c) or (c%b==0)\n"
         "c = c%2 != 0",
         "Đáp án của tác giả (Trang 105):\n"
         "19.4. a = True, b = True, c = True.\n"
         "(Giải thích:\n"
         "• a = (1 < 2) and (2 < 3) = True and True = True.\n"
         "• b = (2 < 3) or (3%2==0) = True or False = True.\n"
         "• c = 3%2 != 0 ➔ 1 != 0 = True)."),

        ("Bài 19.5 (Câu lệnh điều kiện kiểm tra chẵn/lẻ - SBT Trang 40)",
         "Em hãy viết câu lệnh điều kiện để in ra các thông báo tương ứng tuỳ theo giá trị của số nguyên n là số chẵn hay số lẻ.",
         "Đáp án của tác giả (Trang 105):\n"
         "19.5. Chương trình có thể viết như sau:\n"
         "if n%2 == 0:\n"
         "    print(\"Số chẵn\")\n"
         "else:\n"
         "    print(\"Số lẻ\")"),

        ("Bài 19.6 (Kiểm tra năm nhuận dương lịch - SBT Trang 40)",
         "Cho m là một năm dương lịch. Biết rằng, nếu m chia hết cho 400 hoặc m chia hết cho 4 nhưng không chia hết cho 100 thì năm đó là năm nhuận. Viết câu lệnh điều kiện để in ra thông báo tương ứng.",
         "Đáp án của tác giả (Trang 106):\n"
         "19.6. Chương trình có thể viết như sau:\n"
         "if (m%400==0) or ((m%4==0) and (m%100!=0)):\n"
         "    print(\"Năm\", m, \"là năm nhuận\")\n"
         "else:\n"
         "    print(\"Năm\", m, \"không phải là năm nhuận\")"),

        ("Bài 19.7 (Tính và phân loại chỉ số BMI - SBT Trang 40-41)",
         "Chỉ số BMI (Body Mass Index) được tính: BMI = cân_nặng / (chiều_cao^2) (cân nặng tính bằng kg, chiều cao tính bằng mét). Phân loại chuẩn Châu Á: BMI < 18.5 (Thiếu cân); 18.5 - 22.9 (Bình thường); >= 23 (Thừa cân). Em hãy viết chương trình tính chỉ số BMI và đưa ra thông báo tương ứng.",
         "Đáp án của tác giả (Trang 106):\n"
         "19.7. Chương trình có thể viết như sau:\n"
         "#Tính chỉ số BMI\n"
         "can_nang = float(input(\"Cân nặng của bạn là: \"))\n"
         "chieu_cao = float(input(\"Chiều cao của bạn là: \"))\n"
         "BMI = can_nang/(chieu_cao*chieu_cao)\n"
         "if BMI < 18.5:\n"
         "    print(\"Bạn có vẻ gầy còm! BMI =\", BMI, \"Chịu khó ăn nhiều thêm nhé! : ) \")\n"
         "if (BMI>=18.5) and (BMI < 23):\n"
         "    print(\"Bạn có dáng chuẩn đấy! BMI =\", BMI, \"Tiếp tục phát huy nhé! : ) \")\n"
         "if BMI >= 23:\n"
         "    print(\"Bạn thừa cân rồi! BMI =\", BMI, \"Phải chịu khó tập thể thao và ăn nhiều hoa quả! : ) \")"),

        ("Bài 19.8 (Tính tiền mua cam khuyến mại - SBT Trang 41)",
         "Để khuyến khích tiêu thụ cam, một chủ vườn đưa ra chính sách: Nếu số cam mua lớn hơn 10 kg thì đơn giá mua phần lớn hơn đó chỉ bằng 90% đơn giá cho 10 kg cam đầu tiên. Em hãy viết chương trình tính số tiền mua cam phải trả với đơn giá và số cam mua được nhập từ bàn phím.",
         "Đáp án của tác giả (Trang 106):\n"
         "19.8. Chương trình có thể viết như sau:\n"
         "don_gia = float(input(\"Giá 1 kg cam là: \"))\n"
         "so_luong_mua = float(input(\"Số cam bạn mua: \"))\n"
         "if so_luong_mua <= 10:\n"
         "    thanh_tien = so_luong_mua * don_gia\n"
         "else:\n"
         "    thanh_tien = 10 * don_gia + (so_luong_mua - 10) * don_gia * 0.9\n"
         "print(\"Số tiền phải trả là: \", thanh_tien)"),

        ("Bài 19.9 (Kiểm tra 3 cạnh tam giác và tính Heron - SBT Trang 41)",
         "Em hãy viết chương trình nhập ba số thực dương a, b, c, kiểm tra xem ba số đó có thể là độ dài các cạnh của một tam giác hay không, nếu có thì tính chu vi, diện tích của tam giác đó.",
         "Đáp án của tác giả (Trang 106-107):\n"
         "19.9. Ba số a, b, c là các cạnh của tam giác nếu cả ba bất đẳng thức sau đều thoả mãn:\n"
         "a + b - c > 0; b + c - a > 0; c + a - b > 0\n"
         "Để tính diện tích tam giác cần sử dụng công thức Heron (xem Câu 18.11). Chương trình có thể viết như sau:\n"
         "#Kiểm tra 3 số a, b, c có phải các cạnh một tam giác, tính chu vi, diện tích tam giác đó\n"
         "a = float(input(\"Nhập số a: \"))\n"
         "b = float(input(\"Nhập số b: \"))\n"
         "c = float(input(\"Nhập số c: \"))\n"
         "if (a + b - c > 0) and (b + c - a > 0) and (c + a - b > 0):\n"
         "    p = (a + b + c)/2\n"
         "    S_tamgiac = (p*(p - a)*(p - b)*(p - c))**0.5\n"
         "    print(\"Chu vi tam giác =: \", p*2)\n"
         "    print(\"Diện tích tam giác =: \", S_tamgiac)\n"
         "else:\n"
         "    print(\"Ba số đã cho không phải là độ dài các cạnh của một tam giác\")"),

        ("Bài 19.10 (Giải phương trình bậc nhất ax + b = c - SBT Trang 41)",
         "Em hãy viết chương trình giải phương trình bậc nhất dạng tổng quát ax + b = c, các hệ số a, b, c là các số thực được nhập vào từ bàn phím.",
         "Đáp án của tác giả (Trang 107):\n"
         "19.10. Thuật toán giải phương trình bậc nhất dạng tổng quát có thể nêu ngắn gọn như sau:\n"
         "• Nếu a khác 0, thì phương trình luôn có nghiệm duy nhất x = (c - b)/a.\n"
         "• Nếu a = 0 và c - b = 0 thì phương trình có vô số nghiệm (x có thể nhận giá trị tuỳ ý).\n"
         "• Nếu a = 0 và c - b khác 0 thì phương trình vô nghiệm.\n\n"
         "Chương trình có thể viết theo 2 cách:\n"
         "Cách 1: Dùng các câu lệnh if độc lập:\n"
         "a = float(input(\"Nhập số a: \"))\n"
         "b = float(input(\"Nhập số b: \"))\n"
         "c = float(input(\"Nhập số c: \"))\n"
         "if a != 0:\n"
         "    print(\"Phương trình có nghiệm duy nhất x = \", (c - b)/a)\n"
         "if a==0 and c - b == 0:\n"
         "    print(\"Phương trình có vô số nghiệm (x có thể là một số bất kì)!\")\n"
         "if a==0 and c - b != 0:\n"
         "    print(\"Phương trình đã cho vô nghiệm!\")\n\n"
         "Cách 2: Dùng câu lệnh if lồng nhau (khuyến khích):\n"
         "if a != 0:\n"
         "    print(\"Phương trình có nghiệm duy nhất x = \", (c - b)/a)\n"
         "else:\n"
         "    if c - b == 0:\n"
         "        print(\"Phương trình có vô số nghiệm (x có thể là một số bất kì)!\")\n"
         "    else:\n"
         "        print(\"Phương trình đã cho vô nghiệm!\")"),

        ("Bài 19.11 (Giải phương trình bậc hai ax^2 + bx + c = 0 - SBT Trang 41)",
         "Em hãy viết chương trình giải phương trình bậc hai dạng tổng quát ax^2 + bx + c = 0 (a khác 0). Yêu cầu các giá trị a, b, c là các số thực được nhập vào từ bàn phím.",
         "Đáp án của tác giả (Trang 108):\n"
         "19.11. Thuật toán giải phương trình bậc hai tóm tắt:\n"
         "Tính delta = b^2 - 4ac.\n"
         "• Nếu delta < 0 ➔ phương trình vô nghiệm.\n"
         "• Nếu delta = 0 ➔ phương trình có nghiệm kép x1 = x2 = -b / (2a).\n"
         "• Nếu delta > 0 ➔ phương trình có 2 nghiệm phân biệt: x1,2 = (-b ± delta^0.5) / (2a).\n\n"
         "Chương trình có thể viết như sau (dùng if lồng nhau):\n"
         "a = float(input(\"Nhập số a (a <> 0): \"))\n"
         "b = float(input(\"Nhập số b: \"))\n"
         "c = float(input(\"Nhập số c: \"))\n"
         "delta = b*b - 4*a*c\n"
         "if delta == 0:\n"
         "    print(\"Phương trình có nghiệm kép x1 = x2 = \", -b/(2*a))\n"
         "else:\n"
         "    if delta > 0:\n"
         "        print(\"Phương trình có 2 nghiệm x1 = \", (-b + delta**0.5)/(2*a), \"và x2 = \", (-b - delta**0.5)/(2*a))\n"
         "    else:\n"
         "        print(\"Phương trình đã cho vô nghiệm!\")"),

        ("Bài 19.12 (Tính tiền điện tiêu thụ 4 bậc thang - SBT Trang 41)",
         "Tiền điện được tính theo đơn giá bậc thang như sau: đơn giá 1 áp dụng cho 50 kWh đầu tiên; đơn giá 2 áp dụng cho mỗi 1 kWh từ 51 cho tới 100; đơn giá 3 áp dụng cho mỗi 1 kWh từ 101 cho tới 200 và đơn giá 4 áp dụng cho mỗi kWh từ 201 trở đi. Đơn giá và lượng điện tiêu thụ là các số nguyên được nhập vào từ bàn phím. Em hãy viết chương trình tính tiền điện phải nộp.",
         "Đáp án của tác giả (Trang 108-109):\n"
         "19.12. Chương trình có thể viết như sau (dùng if lồng nhau):\n"
         "don_gia1 = int(input(\"Đơn giá điện 1: \"))\n"
         "don_gia2 = int(input(\"Đơn giá điện 2: \"))\n"
         "don_gia3 = int(input(\"Đơn giá điện 3: \"))\n"
         "don_gia4 = int(input(\"Đơn giá điện 4: \"))\n"
         "so_kW_tieuthu = int(input(\"Lượng điện tiêu thụ: \"))\n"
         "if so_kW_tieuthu <= 50:\n"
         "    tien_dien = don_gia1 * so_kW_tieuthu\n"
         "else:\n"
         "    if so_kW_tieuthu <= 100:\n"
         "        tien_dien = don_gia1 * 50 + don_gia2 * (so_kW_tieuthu - 50)\n"
         "    else:\n"
         "        if so_kW_tieuthu <= 200:\n"
         "            tien_dien = don_gia1 * 50 + don_gia2 * 50 + don_gia3 * (so_kW_tieuthu - 100)\n"
         "        else:\n"
         "            tien_dien = don_gia1 * 50 + don_gia2 * 50 + don_gia3 * 100 + don_gia4 * (so_kW_tieuthu - 200)\n"
         "print(\"Tiền điện phải trả là: \", tien_dien, \"đồng\")")
    ]

    for title, q_content, ans_content in sbt_data:
        engine.add_subsection_header("•", title)
        engine.add_paragraph_body(q_content)
        engine.add_callout_box("ĐÁP ÁN CỦA TÁC GIẢ VIẾT SÁCH", ans_content)

    # VI. PHIẾU HỌC TẬP
    engine.add_section_header("VI", "Phiếu học tập và Bảng tiêu chí đánh giá (Rubric)")
    headers_pht = ["Nhiệm vụ", "Yêu cầu thực hiện", "Điểm tối đa", "Điểm nhóm tự chấm"]
    rows_pht = [
        ["Nhiệm vụ 1", "Viết đúng biểu thức lôgic và câu lệnh if kiểm tra số chẵn/lẻ.", "2.5 điểm", "..."],
        ["Nhiệm vụ 2", "Thực hiện đúng câu lệnh if - else kiểm tra năm nhuận.", "3.0 điểm", "..."],
        ["Nhiệm vụ 3", "Viết chương trình phân loại chỉ số BMI hoặc tính tiền mua cam khuyến mại.", "3.5 điểm", "..."],
        ["Nhiệm vụ 4", "Tuân thủ quy tắc thụt lề, trình bày mã nguồn khoa học, làm việc nhóm tích cực.", "1.0 điểm", "..."],
        ["TỔNG ĐIỂM", "Đánh giá chung kết quả làm việc nhóm", "10 điểm", "..."]
    ]
    engine.add_comparison_table(headers_pht, rows_pht)

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-19-cau-lenh-re-nhanh-if.docx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong tai lieu Word tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai19_document()
