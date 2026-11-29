# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 23: Một số lệnh làm việc với dữ liệu danh sách
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm hiện đại và 10 bài tập SBT
được biên soạn, diễn giải thuật toán và kèm mã nguồn Python hoàn chỉnh.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_bai23_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 10 - Bài 23",
        subtitle="Một số lệnh làm việc với dữ liệu danh sách"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 23",
        lesson_name="Một số lệnh làm việc với dữ liệu danh sách",
        topic="Chủ đề 5: Giải quyết vấn đề với sự trợ giúp của máy tính (Lập trình Python)",
        duration="02 tiết (90 phút)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Biết và sử dụng thành thạo toán tử in để kiểm tra sự tồn tại của một phần tử trong danh sách.", "•")
    engine.add_paragraph_body("Nắm vững cú pháp, ý nghĩa và cơ chế hoạt động của các phương thức danh sách: append(), insert(), remove(), clear().", "•")
    engine.add_paragraph_body("Phân biệt rõ ràng giữa việc xoá theo chỉ số (lệnh del A[i]) và xoá theo giá trị (phương thức A.remove(x)).", "•")
    engine.add_paragraph_body("Hiểu rõ sự nghiêm ngặt về kiểu dữ liệu khi so khớp phần tử với toán tử in (phân biệt số 5 và xâu '5').", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa): Dự đoán chính xác sự biến đổi cấu trúc và vị trí chỉ số của danh sách sau khi thực hiện chèn (insert) hoặc xoá (remove).", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc): Cài đặt được thuật toán tạo dãy số đặc biệt (Dãy số Fibonacci), thuật toán tìm kiếm và chèn địa danh, thuật toán xoá phần tử trùng lặp và bài toán mã hoá/giải mã cổ điển Caesar.", "•")
    engine.add_paragraph_body("Năng lực giải quyết vấn đề: Thiết kế thuật toán lọc dữ liệu, bảo đảm tính toàn vẹn và không trùng lặp cho các tập danh sách thực tế.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự tra cứu và phòng ngừa lỗi ngoại lệ ValueError phát sinh khi gọi remove() trên phần tử không tồn tại.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Tư duy lập trình cẩn trọng, luôn kiểm tra điều kiện an toàn trước khi xoá phần tử dữ liệu.", "•")
    engine.add_paragraph_body("Hứng thú, tích cực khám phá các ứng dụng thực tiễn của danh sách trong mã hoá và giải thuật toán học.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Máy tính giáo viên kết nối TV/máy chiếu, bài giảng PowerPoint Bài 23, phần mềm Python 3.10+ (IDLE/VS Code), phiếu học tập số 1 và số 2.", "• Đối với giáo viên:")
    engine.add_paragraph_body("Sách giáo khoa, sách bài tập Tin học 10 Kết nối tri thức; máy tính học sinh cài sẵn Python.", "• Đối với học sinh:")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học (Chuẩn công văn 5512)")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động - Nhu cầu chèn và xoá linh hoạt trong danh sách (5 phút)")
    engine.add_paragraph_body("Tạo nhu cầu học tập các phương thức chuyên dụng thay vì chỉ dựa vào chỉ số hay phép nối danh sách đơn giản.", "► Mục tiêu:")
    engine.add_paragraph_body("GV nêu tình huống: 'Trong ứng dụng thương mại điện tử, giỏ hàng của người dùng thay đổi liên tục: người dùng muốn xoá một món hàng cụ thể theo tên món, hoặc muốn chèn một sản phẩm ưu tiên vào vị trí thứ hai trong giỏ hàng. Nếu chỉ biết lệnh del theo chỉ số thì ta phải tìm vị trí rất mất thời gian. Python có các phương thức chuyên dụng nào để chèn vào vị trí bất kỳ và xoá trực tiếp theo tên món hàng hay không?'", "► Nội dung:")
    engine.add_paragraph_body("Học sinh thảo luận và nhận thấy cần các công cụ linh hoạt hơn lệnh del.", "► Sản phẩm:")
    engine.add_paragraph_body("GV dẫn dắt vào bài mới: Bài 23 - Một số lệnh làm việc với dữ liệu danh sách.", "► Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức mới
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (50 phút)")
    
    engine.add_paragraph_body("2.1. Toán tử in kiểm tra sự tồn tại của phần tử", "► Hoạt động con:")
    engine.add_paragraph_body("Toán tử in dùng để kiểm tra một giá trị có xuất hiện trong danh sách hay không. Cú pháp: <giá trị> in <danh sách>.")
    engine.add_paragraph_body("Kết quả trả về là True nếu tìm thấy và False nếu không tìm thấy.")
    engine.add_paragraph_body("Lưu ý bản chất kiểu dữ liệu: Số 5 khác xâu '5'; xâu con 'Hà' không được coi là phần tử nếu danh sách chỉ chứa xâu 'Hà Nội' (SBT 23.1).")
    engine.add_code_block(
        "A = [2, 4, '5', 'Hà Nội', 'Việt Nam', 9]\n"
        "print(4 in A)           # In ra: True\n"
        "print(5 in A)           # In ra: False (vì chỉ có xâu '5')\n"
        "print('Hà' in A)         # In ra: False (chỉ có 'Hà Nội')\n"
        "print('Việt Nam' in A)  # In ra: True"
    )

    engine.add_paragraph_body("2.2. Các phương thức thêm và chèn: append() và insert()", "► Hoạt động con:")
    engine.add_paragraph_body("• append(x): Thêm trực tiếp phần tử x vào cuối danh sách. Cú pháp: A.append(x). Độ dài danh sách tăng thêm 1.")
    engine.add_paragraph_body("• insert(i, x): Chèn phần tử x vào vị trí chỉ số i. Cú pháp: A.insert(i, x). Phần tử cũ tại vị trí i và toàn bộ phần tử phía sau sẽ được đẩy lùi sang phải (chỉ số tăng thêm 1 đơn vị).")

    engine.add_paragraph_body("2.3. Các phương thức xoá: remove(), clear() và so sánh với del", "► Hoạt động con:")
    engine.add_paragraph_body("• remove(x): Tìm và xoá phần tử đầu tiên có giá trị bằng x trong danh sách. Nếu x không tồn tại, Python sẽ thông báo lỗi ValueError. Do đó, nên kiểm tra an toàn: if x in A: A.remove(x).")
    engine.add_paragraph_body("• clear(): Xoá sạch toàn bộ các phần tử trong danh sách, đưa danh sách về trạng thái rỗng [].")
    
    headers_sosanh = ["Tiêu chí phân biệt", "Lệnh del A[i]", "Phương thức A.remove(x)", "Phương thức A.clear()"]
    rows_sosanh = [
        ["Cơ chế hoạt động", "Xoá phần tử theo CHỈ SỐ vị trí i", "Xoá phần tử theo GIÁ TRỊ x đầu tiên tìm thấy", "Xoá TOÀN BỘ các phần tử trong danh sách"],
        ["Đầu vào yêu cầu", "Số nguyên chỉ số vị trí (i)", "Giá trị của phần tử cần xoá (x)", "Không cần tham số"],
        ["Khi giá trị không có", "Báo lỗi IndexError nếu i vượt dải", "Báo lỗi ValueError nếu x không có trong list", "Không bao giờ báo lỗi (kể cả list đã rỗng)"],
        ["Trạng thái sau lệnh", "List co lại 1 phần tử", "List co lại 1 phần tử", "List trở thành danh sách rỗng [] (len = 0)"]
    ]
    engine.add_comparison_table(headers_sosanh, rows_sosanh)

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập thực hành tại phòng máy (20 phút)")
    engine.add_paragraph_body("Nhiệm vụ 1: Lập trình sinh n số hạng đầu tiên của Dãy số Fibonacci mô hình đàn thỏ bằng phương thức append() (SBT 23.4).", "•")
    engine.add_paragraph_body("Nhiệm vụ 2: Lập trình chèn xâu 'Số âm' ngay sau phần tử âm đầu tiên bằng insert() (SBT 23.8).", "•")
    engine.add_paragraph_body("Học sinh gõ mã nguồn, chạy thử nghiệm trên IDLE, quan sát sự thay đổi chỉ số sau lệnh insert().", "•")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng kiến thức vào bài toán thực tế (10 phút)")
    engine.add_paragraph_body("Giải quyết bài toán Quản lý địa danh du lịch (SBT 23.9) và Lọc xoá địa danh trùng lặp (SBT 23.10) kết hợp bài toán mã hoá/giải mã thông điệp Caesar (SBT 23.5, 23.6).")

    # Hoạt động 5: Tổng kết
    engine.add_subsection_header("Hoạt động 5:", "Tổng kết và Dặn dò (5 phút)")
    engine.add_paragraph_body("Khắc sâu 5 công cụ cốt lõi: toán tử in, append(), insert(), remove(), clear().", "•")
    engine.add_paragraph_body("Hoàn thành toàn bộ 10 bài tập trong Sách bài tập Tin học 10 (Trang 48 - 51).", "•")
    engine.add_paragraph_body("Chuẩn bị trước Bài 24: Xâu kí tự (String trong Python).", "•")

    # IV. ĐÁNH GIÁ MA TRẬN
    engine.add_section_header("IV", "Hệ thống câu hỏi đánh giá ma trận (Có đáp án)")
    engine.add_paragraph_body("Câu 1. Cho danh sách A = [10, 20, 30]. Lệnh A.insert(1, 15) sẽ cho danh sách A có kết quả là:\nA. [15, 10, 20, 30]\nB. [10, 15, 20, 30]\nC. [10, 20, 15, 30]\nD. [10, 20, 30, 15]\n➔ Đáp án đúng: B (Chèn 15 vào chỉ số 1).", "•")
    engine.add_paragraph_body("Câu 2. Cho danh sách A = [2, 4, '5', 9]. Kết quả của biểu thức 5 in A là:\nA. True\nB. False\nC. Lỗi cú pháp\nD. [5]\n➔ Đáp án đúng: B (Trong A là xâu '5', không phải số nguyên 5).", "•")
    engine.add_paragraph_body("Câu 3. Phát biểu nào sau đây về phương thức remove(x) là ĐÚNG?\nA. Xoá tất cả các phần tử có giá trị x trong danh sách.\nB. Xoá phần tử tại vị trí chỉ số x.\nC. Xoá phần tử đầu tiên có giá trị x tìm thấy trong danh sách.\nD. Xoá phần tử cuối cùng của danh sách.\n➔ Đáp án đúng: C.", "•")
    engine.add_paragraph_body("Câu 4. Sau khi thực hiện lệnh A.clear(), độ dài len(A) bằng bao nhiêu?\nA. 0\nB. 1\nC. Không xác định\nD. Báo lỗi do biến A bị xoá\n➔ Đáp án đúng: A (clear đưa danh sách về rỗng, biến A vẫn tồn tại với len = 0).", "•")

    # V. BÀI TẬP SBT CHI TIẾT
    engine.add_section_header("V", "Hệ thống bài tập Sách bài tập (SBT Tin học 10 KNTT - Trang 48-51)")
    engine.add_paragraph_body("Dưới đây là toàn bộ 10 bài tập trong SBT Tin học 10 Kết nối tri thức, kèm phân tích thuật toán và mã nguồn mẫu được chú thích đầy đủ, đối chiếu chính xác với đáp án tác giả SGK (Trang 120-123):")

    sbt_exercises = [
        (
            "Bài 23.1 (Trang 48 - SBT)",
            "Đề bài: Giả sử A = [2, 4, '5', 'Hà Nội', 'Việt Nam', 9]. Hãy cho biết kết quả các câu lệnh sau:\n"
            "a) 4 in A\n"
            "b) 5 in A\n"
            "c) 'Hà' in A\n"
            "d) 'Việt Nam' in A\n"
            "e) '9' in A",
            "Phân tích giải thuật & Kết quả (Trang 120 SBT):\n"
            "a) True (số 4 là một phần tử có trong danh sách A).\n"
            "b) False (trong A chỉ có phần tử là xâu kí tự '5', không có số nguyên 5).\n"
            "c) False (toán tử in trên danh sách chỉ so khớp toàn bộ giá trị từng phần tử, 'Hà' chỉ là từ con của 'Hà Nội' nên không tìm thấy).\n"
            "d) True (xâu 'Việt Nam' là một phần tử có trong danh sách A).\n"
            "e) False (trong A là số nguyên 9, không phải xâu kí tự '9')."
        ),
        (
            "Bài 23.2 (Trang 48 - SBT)",
            "Đề bài: Cho A là một danh sách gồm các số nguyên. Em hãy viết các câu lệnh xác định và in ra số các phần tử lớn hơn 0 của A.",
            "Phân tích giải thuật & Mã nguồn (Trang 120 SBT):\n"
            "• Khởi tạo biến đếm dem = 0.\n"
            "• Sử dụng vòng lặp for duyệt từng phần tử k trong danh sách A: nếu k > 0 thì tăng biến dem lên 1.\n\n"
            "Mã Python hoàn chỉnh:\n"
            "dem = 0\n"
            "for k in A:\n"
            "    if k > 0:\n"
            "        dem = dem + 1\n"
            "print('Số các phần tử lớn hơn 0 của A =', dem)"
        ),
        (
            "Bài 23.3 (Trang 48 - SBT)",
            "Đề bài: Cho A là một danh sách gồm các số nguyên. Em hãy viết các câu lệnh tạo và in ra danh sách B chỉ gồm các số chẵn có trong A.",
            "Phân tích giải thuật & Mã nguồn (Trang 120 SBT):\n"
            "• Khởi tạo danh sách kết quả B = [].\n"
            "• Duyệt từng phần tử k trong A: nếu k chia hết cho 2 (k % 2 == 0) thì bổ sung k vào B bằng phương thức append().\n\n"
            "Mã Python hoàn chỉnh:\n"
            "B = []\n"
            "for k in A:\n"
            "    if k % 2 == 0:\n"
            "        B.append(k)\n"
            "print('Danh sách các số chẵn có trong A là:', B)"
        ),
        (
            "Bài 23.4 (Trang 48 - SBT)",
            "Đề bài: Dãy Fibonacci được xác định như sau: F0 = 0, F1 = 1, Fn = Fn-1 + Fn-2 (với n >= 2). Bài toán xuất phát từ việc đếm cặp thỏ sinh sản qua từng tháng. Viết chương trình nhập n từ bàn phím (n >= 2), tạo và in ra dãy số Fibonacci gồm n số hạng đầu tiên.",
            "Phân tích giải thuật & Mã nguồn (Trang 120 SBT):\n"
            "• Khởi tạo danh sách Fibonacci chứa sẵn 2 số hạng đầu: Fibonacci = [0, 1].\n"
            "• Dùng vòng lặp while với biến đếm i chạy từ 2 đến n: mỗi bước thêm phần tử mới bằng tổng hai phần tử liền trước: Fibonacci.append(Fibonacci[i - 1] + Fibonacci[i - 2]), sau đó tăng i lên 1.\n\n"
            "Mã Python hoàn chỉnh:\n"
            "# Dãy Fibonacci\n"
            "Fibonacci = [0, 1]\n"
            "n = int(input('Nhập số tự nhiên n >= 2: '))\n"
            "i = 2\n"
            "while i <= n:\n"
            "    Fibonacci.append(Fibonacci[i - 1] + Fibonacci[i - 2])\n"
            "    i = i + 1\n"
            "print('Dãy Fibonacci gồm', n + 1, 'số đầu tiên là:')\n"
            "print(Fibonacci)"
        ),
        (
            "Bài 23.5 (Trang 49 - SBT)",
            "Đề bài: Mã hoá văn bản theo phương pháp tịnh tiến kí tự (mật mã Caesar): Thay thế mỗi kí tự trong văn bản bằng kí tự đứng cách nó k đơn vị trong bảng mã ASCII. Cho bản rõ là danh sách các kí tự, viết chương trình nhập khoá k (k < 5), thực hiện mã hoá danh sách bằng phương pháp tịnh tiến và in bản mã ra màn hình (Gợi ý dùng hàm ord() và chr()).",
            "Phân tích giải thuật & Mã nguồn (Trang 121 SBT):\n"
            "• Duyệt qua từng kí tự trong danh sách bản rõ ban_ro.\n"
            "• Lấy mã ASCII bằng ord(kitu), cộng thêm khoá tịnh tiến: ord(kitu) + khoa, sau đó chuyển ngược lại kí tự bằng chr() và append vào danh sách ban_ma.\n\n"
            "Mã Python hoàn chỉnh:\n"
            "# Chương trình Mã hoá Caesar\n"
            "ban_ro = ['M', 'Y', ' ', 'N', 'A', 'M', 'E', ':', ' ', 'L', 'O', 'N', 'G']\n"
            "khoa = int(input('Nhập số tự nhiên k < 5: '))\n"
            "ban_ma = []\n"
            "for kitu in ban_ro:\n"
            "    ban_ma.append(chr(ord(kitu) + khoa))\n"
            "print('Bản mã thu được là:', ban_ma)"
        ),
        (
            "Bài 23.6 (Trang 50 - SBT)",
            "Đề bài: Giải mã. Giả sử một bản rõ được mã hoá theo phương pháp tịnh tiến kí tự với khoá k < 5 (xem Câu 23.5). Để giải mã (xác định bản rõ), ta chỉ việc đổi các kí tự tương ứng của bản mã thành kí tự đứng trước nó trong bảng mã ASCII k vị trí. Viết chương trình nhập khoá k và in ra bản rõ từ bản mã.",
            "Phân tích giải thuật & Mã nguồn (Trang 121 SBT):\n"
            "• Ngược lại với quá trình mã hoá, khi giải mã ta trừ đi khoá tịnh tiến: chr(ord(kitu) - khoa).\n\n"
            "Mã Python hoàn chỉnh:\n"
            "# Chương trình Giải mã Caesar\n"
            "ban_ma = ['Q', ']', '$', 'R', 'E', 'Q', 'I', '>', '$', 'P', 'S', 'R', 'K']  # Bản mã ứng với k = 4\n"
            "khoa = int(input('Nhập số tự nhiên k < 5: '))\n"
            "ban_ro = []\n"
            "for kitu in ban_ma:\n"
            "    ban_ro.append(chr(ord(kitu) - khoa))\n"
            "print('Bản rõ sau khi giải mã là:', ban_ro)"
        ),
        (
            "Bài 23.7 (Trang 50 - SBT)",
            "Đề bài: Cho A là một danh sách gồm các số nguyên. Em hãy viết các câu lệnh xoá tất cả các phần tử nhỏ hơn 0 trong A và in danh sách nhận được ra màn hình.",
            "Phân tích giải thuật & Mã nguồn (Trang 121 SBT):\n"
            "• Sử dụng vòng lặp for duyệt qua các phần tử k trong danh sách A.\n"
            "• Nếu k < 0 thì gọi phương thức A.remove(k) để xoá phần tử âm đó khỏi danh sách.\n\n"
            "Mã Python hoàn chỉnh:\n"
            "# A là danh sách số nguyên cho trước, ví dụ: A = [10, -5, 20, -3, 0, 7]\n"
            "for k in A:\n"
            "    if k < 0:\n"
            "        A.remove(k)\n"
            "print('Danh sách các số >= 0 của A =', A)"
        ),
        (
            "Bài 23.8 (Trang 50 - SBT)",
            "Đề bài: Cho dãy số [1, 2, -5, 5, 8, -8]. Em hãy viết chương trình chèn xâu 'Số âm' vào sau phần tử nhỏ hơn 0 đầu tiên của dãy đã cho.",
            "Phân tích giải thuật & Mã nguồn (Trang 121 SBT):\n"
            "• Dùng vòng lặp while duyệt qua các chỉ số i từ 0 đến len(A) - 1.\n"
            "• Khi gặp phần tử đầu tiên thoả mãn A[i] < 0, ta chèn xâu 'Số âm' vào ngay sau vị trí i (tức vị trí i + 1) bằng lệnh: A.insert(i + 1, 'Số âm').\n"
            "• Dùng lệnh break để kết thúc vòng lặp ngay lập tức nhằm chỉ chèn sau phần tử âm đầu tiên.\n\n"
            "Mã Python hoàn chỉnh:\n"
            "A = [1, 2, -5, 5, 8, -8]\n"
            "i = 0\n"
            "while i < len(A):\n"
            "    if A[i] < 0:\n"
            "        A.insert(i + 1, 'Số âm')\n"
            "        break\n"
            "    i = i + 1\n"
            "print('Danh sách sau khi chèn:', A)"
        ),
        (
            "Bài 23.9 (Trang 50 - SBT)",
            "Đề bài: Cho danh sách A gồm tên một số địa danh du lịch của Việt Nam. Viết chương trình nhập vào tên một địa danh nào đó, xác định địa danh đó có trong danh sách hay chưa, nếu có thì in ra số thứ tự của địa danh ấy trong danh sách, nếu chưa có thì chèn thêm tên địa danh đó vào cuối danh sách.",
            "Phân tích giải thuật & Mã nguồn (Trang 122 SBT):\n"
            "• Duyệt qua danh sách để tìm kiếm địa danh nhập vào: nếu trùng khớp (ten == dia_danh[i]) thì ghi nhận đã có (da_co = True) và lưu lại số thứ tự (thu_tu_diadanh = i + 1), kết thúc duyệt bằng break.\n"
            "• Nếu duyệt hết mà chưa có (da_co == False) thì dùng dia_danh.append(ten) để bổ sung vào cuối danh sách.\n\n"
            "Mã Python hoàn chỉnh:\n"
            "dia_danh = ['Hồ Gươm', 'Hạ Long', 'Mù Cang Chải', 'Lũng Cú', 'Hội An', 'Nha Trang', 'Mũi Né', 'Bến Nhà Rồng', 'Phú Quốc', 'Mũi Cà Mau']\n"
            "i = 0\n"
            "ten = input('Địa danh cần tìm: ')\n"
            "da_co = False\n"
            "while i < len(dia_danh):\n"
            "    if ten == dia_danh[i]:\n"
            "        da_co = True\n"
            "        thu_tu_diadanh = i + 1\n"
            "        break\n"
            "    i = i + 1\n"
            "if da_co == False:\n"
            "    dia_danh.append(ten)\n"
            "    print('Địa danh', ten, 'chưa có. Đã được thêm vào danh sách.')\n"
            "else:\n"
            "    print('Địa danh', ten, 'đã có ở vị trí thứ', thu_tu_diadanh, 'trong danh sách.')"
        ),
        (
            "Bài 23.10 (Trang 50 - SBT)",
            "Đề bài: Trong danh sách các địa danh du lịch có thể có địa danh xuất hiện nhiều lần. Viết chương trình để xoá bớt các trường hợp trùng lặp, sao cho mỗi địa danh trong danh sách chỉ có 1 lần.",
            "Phân tích giải thuật & Mã nguồn (Trang 122 SBT):\n"
            "• Sử dụng hai vòng lặp lồng nhau: vòng ngoài duyệt từng phần tử ten = dia_danh[i], vòng trong duyệt các phần tử đứng sau từ j = i + 1.\n"
            "• Nếu phần tử phía sau trùng với ten (ten == tentieptheo), ta dùng lệnh dia_danh.remove(tentieptheo) để xoá phần tử trùng đó.\n\n"
            "Mã Python hoàn chỉnh:\n"
            "dia_danh = ['Hồ Gươm', 'Hồ Gươm', 'Hồ Gươm', 'Hạ Long', 'Hồ Gươm', 'Mù Cang Chải', 'Hồ Gươm', 'Mù Cang Chải', 'Mù Cang Chải', 'Mù Cang Chải']\n"
            "i = 0\n"
            "while i < len(dia_danh):\n"
            "    ten = dia_danh[i]\n"
            "    j = i + 1\n"
            "    while j < len(dia_danh):\n"
            "        tentieptheo = dia_danh[j]\n"
            "        if ten == tentieptheo:\n"
            "            dia_danh.remove(tentieptheo)\n"
            "        else:\n"
            "            j = j + 1\n"
            "    i = i + 1\n"
            "print('Danh sách sau khi loại bỏ hoàn toàn trùng lặp:')\n"
            "print(dia_danh)"
        )
    ]

    for title, q_content, ans_content in sbt_exercises:
        engine.add_subsection_header("•", title)
        engine.add_paragraph_body(q_content)
        engine.add_callout_box("HƯỚNG DẪN THUẬT TOÁN & MÃ NGUỒN", ans_content)

    # VI. PHIẾU HỌC TẬP VÀ RUBRIC
    engine.add_section_header("VI", "Phiếu học tập và Bảng tiêu chí đánh giá (Rubric)")
    engine.add_paragraph_body("Bảng tiêu chí đánh giá sản phẩm thực hành các phương thức danh sách:", "► Rubric đánh giá:")
    headers_pht = ["Tiêu chí đánh giá", "Mức 1: Chưa đạt (< 5đ)", "Mức 2: Đạt (5 - 6.5đ)", "Mức 3: Khá (7 - 8.5đ)", "Mức 4: Tốt (9 - 10đ)"]
    rows_pht = [
        ["1. Sử dụng toán tử in", "Chưa phân biệt được kiểu dữ liệu với toán tử in", "Dùng được in kiểm tra phần tử đơn giản", "Hiểu sâu sắc sự phân biệt số/xâu và xâu con", "Áp dụng kiểm tra an toàn trước khi gọi remove()"],
        ["2. Phương thức append và insert", "Không phân biệt được vị trí chèn", "Sử dụng được append() thêm vào cuối", "Sử dụng thành thạo cả append và insert đúng chỉ mục", "Giải thích chính xác sự dịch chuyển chỉ số sau insert"],
        ["3. Xoá remove, clear & Thuật toán lọc trùng", "Bị dừng chương trình do lỗi ValueError khi remove", "Dùng được remove hoặc clear đơn giản", "Cài đặt đúng thuật toán Fibonacci và chèn điều kiện", "Cài đặt xuất sắc thuật toán lọc trùng lặp địa danh (Bài 23.10)"]
    ]
    engine.add_comparison_table(headers_pht, rows_pht)

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-23-mot-so-lenh-lam-viec-voi-du-lieu-danh-sach.docx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong ke hoach bai day Word tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai23_document()
