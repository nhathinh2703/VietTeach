# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 17: Biến và lệnh gán
Chuẩn Công văn 5512/BGDĐT kết hợp cẩm nang sư phạm và toàn bộ 12 bài tập SBT có đáp án của tác giả.
"""

import os
from vietteach_docx_engine import VietTeachDocxEngine

def create_bai17_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 10 - Bài 17",
        subtitle="Biến và lệnh gán"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 17",
        lesson_name="Biến và lệnh gán",
        topic="Chủ đề 5: Giải quyết vấn đề với sự trợ giúp của máy tính (Lập trình Python)",
        duration="02 tiết (90 phút)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Học sinh biết được khái niệm biến trong lập trình, vai trò của biến trong việc lưu trữ và xử lý dữ liệu động.", "•")
    engine.add_paragraph_body("Nắm vững và vận dụng chính xác 4 quy tắc đặt tên biến hợp lệ trong Python (gồm chữ cái, chữ số, dấu gạch dưới; không bắt đầu bằng số; không có khoảng trắng/ký tự đặc biệt; không trùng từ khóa hệ thống).", "•")
    engine.add_paragraph_body("Hiểu rõ cú pháp và cơ chế thực thi của câu lệnh gán (<tên biến> = <biểu thức>), phân biệt bản chất dấu '=' trong lập trình với toán học.", "•")
    engine.add_paragraph_body("Nắm vững kĩ thuật gán đồng thời (multiple assignment) và ứng dụng để hoán đổi giá trị 2 biến mà không cần biến trung gian.", "•")
    engine.add_paragraph_body("Nhận biết được 4 kiểu dữ liệu cơ bản của biến trong Python (int, float, str, bool) và sử dụng thành thạo hàm type() để kiểm tra.", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa): Nhận biết được các thành phần cú pháp của lệnh gán, phân loại tên biến hợp lệ và không hợp lệ.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc): Sử dụng biến để thiết lập các biểu thức tính toán số học, giải quyết các bài toán tính chu vi, diện tích, hóa đơn mua sắm trên máy tính.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự thao tác trên Python IDLE, quan sát sự thay đổi giá trị của biến qua từng dòng lệnh, tự phát hiện và sửa các lỗi sai tên biến.", "•")
    engine.add_paragraph_body("Năng lực giải quyết vấn đề và sáng tạo: Thiết kế thuật toán đổi biến số và quy đổi đơn vị thời gian một cách tối ưu.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Tính chính xác và cẩn thận: Luôn tuân thủ quy tắc cú pháp, phân biệt rạch ròi chữ hoa - chữ thường trong tên biến.", "•")
    engine.add_paragraph_body("Ý thức kỷ luật: Đặt tên biến có ý nghĩa sư phạm, gắn liền với bản chất bài toán, dễ đọc và dễ bảo trì.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Máy tính giáo viên kết nối máy chiếu/màn hình tương tác; phần mềm Python 3.10+ (IDLE); slide bài giảng điện tử PowerPoint Bài 17 chuẩn 16:9; phiếu học tập số 1 và số 2.", "• Đối với giáo viên:")
    engine.add_paragraph_body("Sách giáo khoa Tin học 10 và Sách bài tập Tin học 10 (Bộ sách Kết nối tri thức với cuộc sống); vở ghi bài; phòng máy tính đã cài đặt Python 3.x; truy cập cổng học tập VietTeach.", "• Đối với học sinh:")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học (Chuẩn công văn 5512)")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động - Sự cần thiết của việc lưu trữ giá trị thay đổi (10 phút)")
    engine.add_paragraph_body("Tạo động lực học tập bằng cách đặt học sinh vào tình huống thiết kế trò chơi điện tử: Điểm số, máu nhân vật thay đổi liên tục, làm sao máy tính ghi nhớ được?", "a) Mục tiêu:")
    engine.add_paragraph_body("Giáo viên trình chiếu câu hỏi: 'Trong các trò chơi điện tử, điểm số và cấp độ luôn thay đổi theo thời gian thực. Theo em, máy tính làm thế nào để lưu trữ và cập nhật liên tục các con số này suốt quá trình chơi?'.", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh nêu được khái niệm cần có một 'hộp chứa' trong bộ nhớ được đặt tên gọi là Biến (Variable).", "c) Sản phẩm:")
    engine.add_paragraph_body("Học sinh thảo luận cặp đôi ➔ Đại diện phát biểu ➔ Giáo viên chốt lại khái niệm Biến và dẫn dắt vào bài học.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (50 phút)")
    
    engine.add_paragraph_body("2.1. Tìm hiểu về Biến và Quy tắc đặt tên biến trong Python", "► Hoạt động con:")
    engine.add_paragraph_body("Giáo viên hướng dẫn: Biến là tên gọi của một vùng nhớ dùng để lưu giá trị. Trong Python, biến không cần khai báo trước kiểu dữ liệu mà được tạo ra ngay khi gán giá trị lần đầu.")
    
    headers_rules = ["Quy tắc đặt tên biến", "Đúng (Hợp lệ)", "Sai (Không hợp lệ)", "Nguyên nhân lỗi"]
    rows_rules = [
        ["1. Ký tự cho phép", "x, y1, tong_diem, Ha_Noi", "diem-so, gia#tien", "Chứa ký tự đặc biệt (- , #)"],
        ["2. Ký tự bắt đầu", "a1, diem2, _temp", "1a, 2diem", "Bắt đầu bằng chữ số (SyntaxError)"],
        ["3. Khoảng cách (dấu cách)", "so_luong, donGia", "so luong, don gia", "Chứa dấu cách trống"],
        ["4. Trùng từ khóa hệ thống", "my_print, so_for", "print, if, for, while, def", "Trùng từ khóa chuẩn của Python"]
    ]
    engine.add_comparison_table(headers_rules, rows_rules)

    engine.add_paragraph_body("2.2. Khám phá Lệnh gán và Phép gán đồng thời", "► Hoạt động con:")
    engine.add_paragraph_body("Cú pháp chuẩn: <tên biến> = <biểu thức>. Cơ chế: Tính vế phải trước, sau đó nạp giá trị vào biến ở vế trái.")
    
    engine.add_code_block(
        ">>> a = 15\n"
        ">>> b = 4\n"
        ">>> c = a + b    # c nhan gia tri 19\n"
        ">>> a = a + 1    # a duoc tang them 1, thanh 16\n"
        ">>> print('a =', a, 'b =', b, 'c =', c)\n"
        "a = 16 b = 4 c = 19\n\n"
        "# Phep gan dong thoi:\n"
        ">>> x, y = 5, 8\n"
        ">>> x, y = y, x   # Hoan doi gia tri 2 bien\n"
        ">>> print('x =', x, 'y =', y)\n"
        "x = 8 y = 5",
        caption="Minh họa lệnh gán và hoán đổi giá trị trong Python:"
    )

    engine.add_paragraph_body("2.3. Các kiểu dữ liệu cơ bản và Hàm type()", "► Hoạt động con:")
    headers_types = ["Kiểu dữ liệu", "Tên kiểu trong Python", "Mô tả giá trị", "Ví dụ cụ thể"]
    rows_types = [
        ["Số nguyên", "int (Integer)", "Các số nguyên âm, 0, số nguyên dương", "10, -5, 2026"],
        ["Số thực", "float (Floating-point)", "Các số có phần thập phân", "3.14, 2.5, -0.75"],
        ["Xâu kí tự", "str (String)", "Chuỗi văn bản trong nháy đơn hoặc kép", "'VietTeach', \"Tin học 10\""],
        ["Lôgic", "bool (Boolean)", "Giá trị chân lý đúng hoặc sai", "True, False"]
    ]
    engine.add_comparison_table(headers_types, rows_types)

    engine.add_callout_box(
        "CẠM BẪY PHỔ BIẾN HỌC SINH MỚI CẦN TRÁNH TRONG BÀI 17",
        "1. Dùng biến trước khi gán: Trong Python, nếu gọi một biến chưa từng được gán giá trị ở dòng trên thì chương trình sẽ báo lỗi ngay lập tức: NameError: name '...' is not defined.\n"
        "2. Phép chia / luôn tạo số thực: Ví dụ 4 / 2 cho kết quả là 2.0 (float) chứ không phải số nguyên 2.\n"
        "3. Lỗi hoán đổi biến sai lầm: Khi muốn đổi giá trị của x và y, nếu viết 'x = y' rồi 'y = x' thì cả 2 biến đều sẽ mang giá trị của y. Bắt buộc phải dùng biến tạm hoặc dùng cú pháp Pythonic 'x, y = y, x'."
    )

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập thực hành tại phòng máy (15 phút)")
    engine.add_paragraph_body("Học sinh thực hành khởi động IDLE, thực hiện khai báo các biến tính chu vi, diện tích và tính tiền mua hàng.", "a) Mục tiêu:")
    engine.add_paragraph_body("Nhiệm vụ 1: Gõ các lệnh gán trên Shell và kiểm tra kiểu dữ liệu của biến bằng hàm type().\nNhiệm vụ 2: Mở tệp mới, viết chương trình tính diện tích hình chữ nhật có chiều dài d = 25 và chiều rộng r = 12. In kết quả ra màn hình.", "b) Nội dung:")
    engine.add_paragraph_body("Chương trình chạy chính xác trên máy, in thông tin rõ ràng.", "c) Sản phẩm:")
    engine.add_paragraph_body("Học sinh thao tác cá nhân trên máy. Giáo viên quan sát, uốn nắn các lỗi đặt sai tên biến.", "d) Tổ chức thực hiện:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng kiến thức vào bài toán đổi đơn vị thời gian (10 phút)")
    engine.add_paragraph_body("Viết chương trình cho trước tổng số giây ss = 684500. Hãy tính và in ra số ngày, giờ, phút và giây tương ứng bằng cách sử dụng các phép toán chia lấy nguyên (//) và chia lấy dư (%).", "• Bài toán vận dụng:")

    # Hoạt động 5: Dặn dò
    engine.add_subsection_header("Hoạt động 5:", "Tổng kết và Dặn dò (5 phút)")
    engine.add_paragraph_body("Nắm vững 4 quy tắc tên biến, cơ chế lệnh gán và 4 kiểu dữ liệu cơ bản.", "•")
    engine.add_paragraph_body("Làm đầy đủ 12 bài tập trong Sách bài tập Tin học 10 (trang 36-37).", "•")
    engine.add_paragraph_body("Đọc trước Bài 18: Các lệnh vào ra đơn giản trong SGK.", "•")

    # IV. ĐÁNH GIÁ MA TRẬN
    engine.add_section_header("IV", "Hệ thống câu hỏi đánh giá ma trận (Có đáp án)")
    engine.add_paragraph_body("Câu 1. Tên biến nào sau đây là hợp lệ trong Python?\n    A. 1_diem    B. tong-diem    C. tong_diem    D. tong diem\n➔ Đáp án: C. (Chỉ gồm chữ cái và dấu gạch dưới).", italic=True)
    engine.add_paragraph_body("Câu 2. Sau khi thực hiện lệnh: x = 15 / 3, biến x có kiểu dữ liệu gì?\n    A. int    B. float    C. str    D. bool\n➔ Đáp án: B. (Phép chia / trong Python luôn trả về số thực float).", italic=True)
    engine.add_paragraph_body("Câu 3. Cú pháp nào sau đây dùng để hoán đổi giá trị 2 biến a và b trong Python?\n    A. a = b; b = a    B. a, b = b, a    C. swap(a, b)    D. a == b\n➔ Đáp án: B. (Phép gán đồng thời đặc thù của Python).", italic=True)

    # V. TOÀN BỘ BÀI TẬP TRONG SÁCH BÀI TẬP (SBT) KÈM ĐÁP ÁN CỦA TÁC GIẢ
    engine.add_section_header("V", "Toàn bộ bài tập Sách bài tập (SBT Tin học 10 KNTT) kèm Đáp án tác giả")
    engine.add_paragraph_body("Dưới đây là đầy đủ 12 bài tập trong Sách bài tập Tin học 10 (Chủ đề 5 - Bài 17, trang 36-37) và phần Đáp án / Hướng dẫn giải chuẩn của tác giả viết sách (trang 102 - 103):")

    sbt_data = [
        ("Bài 17.1 (Trắc nghiệm - SBT Trang 36)",
         "Các tên biến nào dưới đây là hợp lệ trong Python?\n"
         "A. L234       B. L234T      C. 1xY\n"
         "D. xY 1       E. xy-a       F. Ha_Noi     G. Ha1x2Noi",
         "Đáp án của tác giả (Trang 102):\n"
         "17.1. Các tên biến hợp lệ là: A, B, D, F, G.\n"
         "- Trường hợp C không hợp lệ vì tên biến không được bắt đầu bằng chữ số (1xY).\n"
         "- Trường hợp E không hợp lệ vì tên biến chứa kí tự đặc biệt '-' (dấu trừ)."),

        ("Bài 17.2 (Xác định kiểu & giá trị - SBT Trang 36)",
         "Em hãy cho biết kiểu dữ liệu và giá trị của biến c trong các câu lệnh sau:\n"
         "a) >>> a = 5.5; b = 4; c = a - b\n"
         "b) >>> a = 5; b = 4; c = a - b\n"
         "c) >>> a = 2.5; b = 4; c = a*b\n"
         "d) >>> a = 2; b = 4; c = b/a",
         "Đáp án của tác giả (Trang 102):\n"
         "a) c = 1.5 (kiểu số thực - float).\n"
         "b) c = 1 (kiểu số nguyên - int).\n"
         "c) c = 10 (kiểu số thực - float: 2.5 * 4 = 10.0).\n"
         "d) c = 2 (kiểu số thực - float: 4 / 2 = 2.0)."),

        ("Bài 17.3 (Dự đoán giá trị - SBT Trang 36)",
         "Sau các lệnh dưới đây, các biến a, b nhận giá trị bao nhiêu?\n"
         ">>> a, b = 2, 3\n"
         ">>> a, b = a + b, a - b",
         "Đáp án của tác giả (Trang 102):\n"
         "17.3. a = 5, b = -1.\n"
         "(Giải thích: a + b = 2 + 3 = 5; a - b = 2 - 3 = -1)."),

        ("Bài 17.4 (Dự đoán giá trị với xâu - SBT Trang 36)",
         "Sau các lệnh dưới đây các biến a, b có giá trị như thế nào?\n"
         ">>> a, b = 2, \"OK\"\n"
         ">>> a, b = 3*a, a*b",
         "Đáp án của tác giả (Trang 102):\n"
         "17.4. Giá trị của a, b tương ứng là 6 và 'OKOK'.\n"
         "(Giải thích: 3*a = 3*2 = 6; a*b = 2 * 'OK' = 'OKOK')."),

        ("Bài 17.5 (Dự đoán giá trị biến - SBT Trang 36)",
         "Sau các lệnh dưới đây các biến a, b có giá trị như thế nào?\n"
         ">>> a, b = 2, \"OK\"\n"
         ">>> a = 2*a\n"
         ">>> b = a*b",
         "Đáp án của tác giả (Trang 102):\n"
         "17.5. Giá trị của a, b tương ứng là 4 và 'OKOKOKOK'.\n"
         "(Giải thích: a = 2*2 = 4; sau đó b = 4 * 'OK' = 'OKOKOKOK')."),

        ("Bài 17.6 (Biểu thức toán học phức tạp - SBT Trang 36)",
         "Em hãy viết các lệnh gán cho x, y giá trị tương ứng là 2 và 3.1 sau đó tính giá trị của biểu thức:\n"
         "[(x^2 + y^2 - xy)(x^2 + y^2 - 2y)]^0.5",
         "Đáp án của tác giả (Trang 102):\n"
         "Nếu thực hiện trong cửa sổ lệnh của Python thì các câu lệnh có thể viết như sau:\n"
         ">>> x, y = 2, 3.1\n"
         ">>> z = x*x + y*y\n"
         ">>> ((z - x*y)*(z - 2*y))**0.5"),

        ("Bài 17.7 (Lệnh gán tính tiền - SBT Trang 37)",
         "Em hãy viết các câu lệnh tương ứng trong Python để tính số tiền (sotien) cần thanh toán khi mua một số thiệp mừng năm mới (kí hiệu là soluong) với đơn giá 1 thiệp là dongia đồng.",
         "Đáp án của tác giả (Trang 102):\n"
         "17.7. sotien = dongia*soluong"),

        ("Bài 17.8 (Chương trình tính tiền thiệp - SBT Trang 37)",
         "Giả sử trong Câu 17.7 đơn giá 1 thiệp mừng năm mới là 8500 đồng, soluong thiệp bạn Lan mua là 15 thiệp. Hãy viết các câu lệnh tương ứng trong Python để tính và in ra màn hình số tiền bạn Lan cần thanh toán.",
         "Đáp án của tác giả (Trang 102):\n"
         "Các câu lệnh đó có thể là:\n"
         "dongia = 8500\n"
         "soluong = 15\n"
         "sotien = dongia*soluong\n"
         "print(\"Số tiền cần thanh toán: \", sotien, \"đồng\")\n\n"
         "Nếu không sử dụng biến sotien để biểu diễn số tiền cần thanh toán thì các câu lệnh giải bài toán trên có thể viết như sau:\n"
         "dongia = 8500\n"
         "soluong = 15\n"
         "print(\"Số tiền cần thanh toán: \", dongia*soluong, \"đồng\")"),

        ("Bài 17.9 (Quy chuẩn đặt tên biến - SBT Trang 37)",
         "Hai bạn Bắc và Nam được yêu cầu viết công thức tính diện tích hình thang trong Python theo mấy câu thơ sau: 'Muốn tìm diện tích hình thang/Đáy trên, đáy dưới ta mang cộng vào/Rồi đem nhân với chiều cao/Chia đôi lấy nửa thế nào cũng ra'. Kết quả như sau:\n"
         "- Bắc: S = (a + b)*h/2\n"
         "- Nam: S_hinhthang = (day_tren + day_duoi)*chieucao/2\n"
         "Cô giáo khen cả hai bạn làm đúng. Tuy nhiên, cô khuyến cáo nên viết như bạn Nam. Vì sao?",
         "Đáp án của tác giả (Trang 102):\n"
         "17.9. Trong lập trình nói chung, người ta thường khuyến cáo đặt tên biến sát với ý nghĩa, tác dụng của nó để giúp việc đọc hiểu chương trình dễ dàng hơn (nếu dùng được tiếng Anh thì càng tốt, ví dụ đáy trên/đáy dưới có thể thay bằng top_base/bottom_base)."),

        ("Bài 17.10 (Phát hiện lỗi đoạn mã - SBT Trang 37)",
         "Hãy xác định các lỗi có thể có trong đoạn chương trình sau:\n"
         "Dòng 1: a = 2.5\n"
         "Dòng 2: b = a*b\n"
         "Dòng 3: b = 3\n"
         "Dòng 4: c = \"a*b\"\n"
         "Dòng 5: a = a - b*c",
         "Đáp án của tác giả (Trang 103):\n"
         "17.10. Câu lệnh 2 sai vì giá trị biến b ở vế bên phải chưa xác định;\n"
         "Câu lệnh thứ 5 sai vì vế bên phải biến c là dữ liệu kiểu xâu kí tự nên không thể tham gia trong phép toán số học với biến b là dữ liệu kiểu số thực."),

        ("Bài 17.11 (Đánh giá thuật toán đổi biến - SBT Trang 37)",
         "Trong bài tập lập trình yêu cầu đổi giá trị của hai biến x, y được cho trước hai bạn Bình và An đã làm như sau:\n"
         "- Bình: x = y; y = x\n"
         "- An: z = x; x = y; y = z\n"
         "Theo em, bạn nào làm đúng, bạn nào làm sai? Vì sao?",
         "Đáp án của tác giả (Trang 103):\n"
         "17.11. Bình sai, An đúng.\n"
         "Sau câu lệnh thứ nhất, giá trị của biến x trong chương trình của Bình bằng giá trị của biến y và do vậy chương trình của Bình cho kết quả cả hai biến x, y cùng có giá trị bằng giá trị biến y được cho từ trước.\n"
         "Trong chương trình của An, sau câu lệnh thứ nhất giá trị của x được lưu lại bằng biến z, sau khi thực hiện câu lệnh thứ hai giá trị của biến y được gán cho biến x; câu lệnh thứ ba trong chương trình của An gán giá trị của biến z (chính là giá trị của x đã được xác định từ trước).\n"
         "Lưu ý, trong Python có thể sử dụng câu lệnh gán sau để đổi giá trị của hai biến x, y cho trước: x, y = y, x."),

        ("Bài 17.12 (Chương trình quy đổi thời gian - SBT Trang 37)",
         "Viết chương trình thực hiện việc đổi số giây ss cho trước (ví dụ ss = 684 500) sang số ngày, giờ, phút, giây, in kết quả ra màn hình.",
         "Đáp án của tác giả (Trang 103):\n"
         "17.12. Dễ dàng thấy rằng 1 ngày = 86 400 giây; 1 giờ = 3 600 giây; 1 phút = 60 giây. Do vậy, chương trình có thể viết như sau:\n"
         "ss = 684500\n"
         "songay = ss // 86400\n"
         "sogiay = ss % 86400\n"
         "sogio = sogiay // 3600\n"
         "sogiay = sogiay % 3600\n"
         "sophut = sogiay // 60\n"
         "sogiay = sogiay % 60\n"
         "print(ss, \"giây =\", songay, \"ngày\", sogio, \"giờ\", sophut, \"phút\", sogiay, \"giây\")")
    ]

    for title, q_content, ans_content in sbt_data:
        engine.add_subsection_header("•", title)
        engine.add_paragraph_body(q_content)
        engine.add_callout_box("ĐÁP ÁN CỦA TÁC GIẢ VIẾT SÁCH", ans_content)

    # VI. PHIẾU HỌC TẬP
    engine.add_section_header("VI", "Phiếu học tập và Bảng tiêu chí đánh giá (Rubric)")
    headers_pht = ["Nhiệm vụ", "Yêu cầu thực hiện", "Điểm tối đa", "Điểm nhóm tự chấm"]
    rows_pht = [
        ["Nhiệm vụ 1", "Nhận diện đúng các tên biến hợp lệ và giải thích nguyên nhân tên biến sai.", "3.0 điểm", "..."],
        ["Nhiệm vụ 2", "Thực hiện thành thạo lệnh gán đơn và giải thích đúng cơ chế lệnh gán x, y = y, x.", "3.0 điểm", "..."],
        ["Nhiệm vụ 3", "Viết đúng chương trình tính tiền mua thiệp hoặc đổi số giây sang ngày giờ.", "2.0 điểm", "..."],
        ["Nhiệm vụ 4", "Tinh thần thảo luận nhóm tích cực, hoàn thành đúng thời gian quy định.", "2.0 điểm", "..."],
        ["TỔNG ĐIỂM", "Đánh giá chung kết quả làm việc nhóm", "10 điểm", "..."]
    ]
    engine.add_comparison_table(headers_pht, rows_pht)

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-17-bien-va-lenh-gan.docx")
    engine.save(out_path)
    return out_path

if __name__ == "__main__":
    create_bai17_document()
