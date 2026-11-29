# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 27: Tham số của hàm
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm hiện đại và 12 bài tập SBT
được biên soạn, diễn giải thuật toán và kèm mã nguồn Python hoàn chỉnh.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_bai27_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 10 - Bài 27",
        subtitle="Tham số của hàm"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 27",
        lesson_name="Tham số của hàm",
        topic="Chủ đề 5: Giải quyết vấn đề với sự trợ giúp của máy tính (Lập trình Python)",
        duration="02 tiết (90 phút)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Phân biệt chính xác giữa Tham số (Parameters) được định nghĩa khi khai báo hàm và Đối số (Arguments) được truyền vào khi gọi hàm.", "•")
    engine.add_paragraph_body("Nắm vững cơ chế truyền đối số theo vị trí (Positional Arguments) và quy tắc ánh xạ tuần tự từ trái sang phải.", "•")
    engine.add_paragraph_body("Hiểu rõ trong Python hàm tự định nghĩa không hạn chế số lượng tham số (SBT 27.1), và số lượng đối số khi gọi hàm phải khớp với số tham số đã khai báo.", "•")
    engine.add_paragraph_body("Xây dựng thành thạo các hàm toán học và thực tế có tham số: hàm tính BMI, thủ tục convertCK() đổi nhiệt độ Celsius sang Kelvin, hàm dấu sign(x), hàm kiểm tra số nguyên tố prime(n) và hàm tìm UCLN(m, n) theo thuật toán Euclid.", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa): Giải thích được cơ chế truyền giá trị của đối số vào tham số theo vị trí trong bộ nhớ khi chương trình thực thi.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc): Cài đặt được các thuật toán xử lý dữ liệu phức tạp: kiểm tra số nguyên tố tối ưu O(sqrt(n)), thuật toán chia dư Euclid tìm UCLN, đếm số lượng số nguyên tố cùng nhau và tìm số nguyên tố nhỏ nhất >= n.", "•")
    engine.add_paragraph_body("Năng lực giải quyết vấn đề: Vận dụng hàm tính chỉ số BMI để xây dựng ứng dụng y tế học đường đánh giá tình trạng dinh dưỡng của học sinh.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự nghiên cứu, tìm tòi và ứng dụng vòng lặp while kết hợp lời gọi hàm prime(n) để sinh dãy số nguyên tố liên tục.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Tính cẩn thận, chính xác khi xác định thứ tự và kiểu dữ liệu của đối số truyền vào hàm.", "•")
    engine.add_paragraph_body("Tư duy tối ưu hoá thuật toán, giảm thiểu độ phức tạp thời gian khi giải quyết các bài toán số học lớn.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Máy tính giáo viên kết nối TV/máy chiếu, bài giảng PowerPoint Bài 27, môi trường Python 3.10+ (IDLE/VS Code), phiếu học tập số 1 và số 2.", "• Đối với giáo viên:")
    engine.add_paragraph_body("Sách giáo khoa, sách bài tập Tin học 10 Kết nối tri thức; máy tính học sinh cài sẵn Python.", "• Đối với học sinh:")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động (Tình huống tạo động cơ học tập - 10 phút)")
    engine.add_paragraph_body("Nhận diện sự khác biệt giữa tên tham số trong hàm và tên biến bên ngoài thông qua câu đố logic.", "a) Mục tiêu:")
    engine.add_paragraph_body("GV trình chiếu đoạn mã (SBT 27.3):\n"
                              "def func(m, n): return 3 * m + n\n"
                              "m = 10; n = 1\n"
                              "print(func(n, m))\n"
                              "GV đặt câu hỏi: 'Kết quả in ra là 31 hay 13? Biến n bên ngoài sẽ gán vào tham số m hay tham số n?'. HS thảo luận nhóm bàn và dự đoán.", "b) Nội dung:")
    engine.add_paragraph_body("Câu trả lời của các nhóm và sự tranh luận về việc gán giá trị theo tên biến hay theo vị trí xuất hiện.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV chạy trực tiếp đoạn code trên Python Shell -> Màn hình in ra 13 -> Dẫn dắt vào bài mới: 'Bài 27: Tham số của hàm'.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (45 phút)")
    
    engine.add_paragraph_body("1. Phân biệt Tham số (Parameter) và Đối số (Argument):\n"
                              "• Tham số (Parameter): Là các biến được khai báo bên trong cặp ngoặc đơn khi định nghĩa hàm (def f(x, y):). Hàm có thể có 0, 1 hoặc nhiều tham số không hạn chế (SBT 27.1).\n"
                              "• Đối số (Argument): Là giá trị, biến hoặc biểu thức thực tế được truyền vào bên trong hàm khi gọi hàm (SBT 27.2).\n"
                              "2. Cơ chế truyền đối số theo vị trí (Positional Arguments):\n"
                              "• Python ánh xạ đối số vào tham số theo thứ tự vị trí từ trái sang phải, không phụ thuộc vào tên của biến ở chương trình chính.\n"
                              "• Số lượng đối số phải bằng chính xác số lượng tham số đã khai báo, nếu thiếu hoặc thừa sẽ gây lỗi TypeError.\n"
                              "3. Xây dựng các hàm ứng dụng có tham số:\n"
                              "• Hàm tính chỉ số thể trọng BMI: def bmi(m, h): return m / (h * h) (SBT 27.5).\n"
                              "• Thủ tục đổi nhiệt độ: def convertCK(Tc): Tk = Tc + 273.15; print(round(Tk)) (SBT 27.6).\n"
                              "• Hàm dấu: def sign(x): return 1 if x > 0 else (0 if x == 0 else -1) (SBT 27.7).\n"
                              "• Hàm kiểm tra số nguyên tố prime(n) và hàm tìm UCLN(m, n) (SBT 27.8, 27.9).", "a) Nội dung trọng tâm:")
    engine.add_paragraph_body("Vở ghi kiến thức của học sinh, kết quả thực hiện các ví dụ code mẫu trên máy tính.", "b) Sản phẩm:")
    engine.add_paragraph_body("GV thuyết giảng, minh hoạ slide tương tác; giao nhiệm vụ viết hàm tính BMI và chuyển đổi nhiệt độ trên máy tính cá nhân.", "c) Tổ chức thực hiện:")

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập (25 phút)")
    engine.add_paragraph_body("Cài đặt thành thạo các hàm toán học nhận tham số và xử lý thuật toán từ SBT Tin học 10.", "a) Mục tiêu:")
    engine.add_paragraph_body("HS hoàn thành Phiếu học tập số 1 gồm: giải thích kết quả SBT 27.3, 27.4 và viết mã nguồn cho các bài tập 27.7 (hàm sign), 27.8 (hàm prime), 27.9 (hàm UCLN), 27.10 (đếm số nguyên tố cùng nhau) và 27.11 (tìm số nguyên tố kế tiếp).", "b) Nội dung:")
    engine.add_paragraph_body("Các file mã nguồn Python: bmi.py, prime.py, ucln.py, coprime.py chạy chính xác trên máy tính.", "c) Sản phẩm:")
    engine.add_paragraph_body("HS làm việc cá nhân -> GV theo dõi, hỗ trợ các học sinh gặp lỗi TypeError -> Nhận xét và chấm điểm ngẫu nhiên.", "d) Tổ chức thực hiện:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng và Mở rộng (10 phút)")
    engine.add_paragraph_body("Tích hợp hàm bmi(m, h) vào chương trình đánh giá thể lực toàn diện học sinh (SBT 27.12).", "a) Mục tiêu:")
    engine.add_paragraph_body("Viết chương trình nhập vào họ tên, cân nặng và chiều cao của nhiều học sinh; gọi hàm bmi() và in ra kết luận thể trạng: Gầy, Bình thường hoặc Béo phì.", "b) Nội dung:")
    engine.add_paragraph_body("Chương trình hoàn chỉnh danh_gia_the_trang.py nộp qua hệ thống thực hành.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV hướng dẫn mở rộng sang Bài 28 về phạm vi hoạt động của biến (biến cục bộ và biến toàn cục).", "d) Tổ chức thực hiện:")

    # IV. ĐÁNH GIÁ MA TRẬN
    engine.add_section_header("IV", "Hệ thống câu hỏi đánh giá ma trận (Có đáp án)")
    engine.add_paragraph_body("Câu 1. Hàm tự định nghĩa trong Python có thể có bao nhiêu tham số?\nA. 0\nB. 1\nC. 2\nD. Không hạn chế\n➔ Đáp án đúng: D (SBT 27.1 - Hàm có thể có 0 tham số hoặc bao nhiêu tham số tuỳ ý).", "•")
    engine.add_paragraph_body("Câu 2. Khi gọi hàm, các giá trị hoặc biến được truyền vào bên trong hàm được gọi là gì?\nA. Tham số\nB. Đối số\nC. Biến toàn cục\nD. Chỉ số\n➔ Đáp án đúng: B (SBT 27.2 - Tham số ở nơi khai báo, đối số ở nơi gọi hàm).", "•")
    engine.add_paragraph_body("Câu 3. Cho hàm: def f(x, y): return x**2 + y. Khi thực hiện f(2, 5), kết quả là bao nhiêu?\nA. 7\nB. 9\nC. 20\nD. 25\n➔ Đáp án đúng: B (x=2, y=5 -> 2^2 + 5 = 4 + 5 = 9).", "•")
    engine.add_paragraph_body("Câu 4. Nếu định nghĩa hàm def tinh(a, b): return a - b, nhưng khi gọi lại truyền tinh(10), chương trình sẽ xảy ra điều gì?\nA. Tự động coi b = 0\nB. Báo lỗi cú pháp SyntaxError\nC. Báo lỗi TypeError vì thiếu 1 đối số theo vị trí\nD. Trả về giá trị 10\n➔ Đáp án đúng: C.", "•")

    # V. BÀI TẬP SBT CHI TIẾT
    engine.add_section_header("V", "Hệ thống bài tập Sách bài tập (SBT Tin học 10 KNTT - Trang 55-57)")
    engine.add_paragraph_body("Dưới đây là toàn bộ 12 bài tập trong SBT Tin học 10 Kết nối tri thức, kèm phân tích thuật toán và mã nguồn mẫu được chú thích đầy đủ, đối chiếu chính xác với đáp án tác giả SGK (Trang 126-127):")

    sbt_exercises = [
        (
            "Bài 27.1 (Trang 55 - SBT)",
            "Đề bài: Hàm tự định nghĩa trong Python có thể có bao nhiêu tham số?\n"
            "A. 0.\n"
            "B. 1.\n"
            "C. 2.\n"
            "D. Không hạn chế.",
            "Phân tích giải thuật & Kết quả (Trang 126 SBT):\n"
            "• Khi định nghĩa hàm bằng từ khoá def, Python không áp đặt bất kỳ giới hạn cứng nào về số lượng tham số.\n"
            "• Một hàm có thể không có tham số (ví dụ def hello():), có 1 tham số, 2 tham số hoặc hàng chục tham số tuỳ theo nhu cầu bài toán.\n"
            "➔ Đáp án đúng là D."
        ),
        (
            "Bài 27.2 (Trang 55 - SBT)",
            "Đề bài: Khi gọi hàm, dữ liệu được truyền vào hàm được gọi là gì?\n"
            "A. Tham số.\n"
            "B. Hiệu số.\n"
            "C. Đối số.\n"
            "D. Hàm số.",
            "Phân tích giải thuật & Kết quả (Trang 126 SBT):\n"
            "• Cần phân biệt rõ: Các biến khai báo trong định nghĩa hàm def f(a, b): được gọi là Tham số (parameters). Dữ liệu thực tế đưa vào trong lời gọi hàm f(10, 20) được gọi là Đối số (arguments).\n"
            "➔ Đáp án đúng là C."
        ),
        (
            "Bài 27.3 (Trang 55 - SBT)",
            "Đề bài: Hàm func(m, n) được định nghĩa như sau:\n"
            "def func(m, n):\n"
            "    return 3 * m + n\n"
            "Giả sử chúng ta thực hiện các lệnh sau:\n"
            ">>> m = 10\n"
            ">>> n = 1\n"
            ">>> print(func(n, m))\n"
            "Kết quả sẽ in ra số nào?",
            "Phân tích giải thuật & Kết quả (Trang 126 SBT):\n"
            "• Khảo sát lệnh gọi func(n, m): Đối số thứ nhất là biến n (có giá trị 1), đối số thứ hai là biến m (có giá trị 10).\n"
            "• Theo cơ chế truyền tham số theo vị trí:\n"
            "  - Tham số m của hàm nhận giá trị của đối số thứ nhất -> m = 1.\n"
            "  - Tham số n của hàm nhận giá trị của đối số thứ hai -> n = 10.\n"
            "• Biểu thức trả về: 3 * m + n = 3 * 1 + 10 = 13.\n"
            "➔ Kết quả in ra là 13."
        ),
        (
            "Bài 27.4 (Trang 56 - SBT)",
            "Đề bài: Đoạn chương trình sau sẽ in ra số nào?\n"
            ">>> def f(x, y):\n"
            "...     z = x + y\n"
            "...     return x * y * z\n"
            ">>> f(1, 4)\n"
            "A. 10.    B. 18.    C. 20.    D. 30.",
            "Phân tích giải thuật & Kết quả (Trang 126 SBT):\n"
            "• Khi gọi f(1, 4): x = 1, y = 4.\n"
            "• Biến z = x + y = 1 + 4 = 5.\n"
            "• Lệnh return x * y * z = 1 * 4 * 5 = 20.\n"
            "➔ Đáp án đúng là C."
        ),
        (
            "Bài 27.5 (Trang 56 - SBT)",
            "Đề bài: Chỉ số sức khoẻ BMI của con người được định nghĩa theo công thức: BMI = m / (h^2), trong đó m là khối lượng cơ thể tính bằng kg, h là chiều cao tính theo mét. Viết hàm số tính chỉ số BMI theo các tham số m, h.",
            "Phân tích giải thuật & Mã nguồn (Trang 126 SBT):\n"
            "• Định nghĩa hàm nhận 2 tham số m và h, trả về giá trị m / (h * h).\n\n"
            "Mã nguồn Python mẫu:\n"
            "def bmi(m, h):\n"
            "    return m / (h * h)\n\n"
            "# Kiểm thử hàm với m = 60 kg, h = 1.65 m:\n"
            "print('Chỉ số BMI:', round(bmi(60, 1.65), 2))"
        ),
        (
            "Bài 27.6 (Trang 56 - SBT)",
            "Đề bài: Cho quan hệ toán học giữa các thang nhiệt độ: Tc = 5/9 * (Tf - 32), Tk = Tc + 273.15. Viết thủ tục convertCK() thực hiện:\n"
            "- Yêu cầu nhập từ màn hình giá trị nhiệt độ Tc tính theo C.\n"
            "- Tính toán và đưa ra màn hình nhiệt độ Tk tính theo K.",
            "Phân tích giải thuật & Mã nguồn (Trang 126 SBT):\n"
            "• Thủ tục không trả lại giá trị, thực hiện nhập Tc, tính Tk và in ra màn hình có làm tròn bằng round(Tk).\n\n"
            "Mã nguồn Python mẫu:\n"
            "def convertCK():\n"
            "    Tc = float(input('Nhập giá trị nhiệt độ tính theo Celsius: '))\n"
            "    Tk = Tc + 273.15\n"
            "    print('Nhiệt độ trên tính theo Kelvin là:', round(Tk))\n\n"
            "# Gọi thủ tục:\n"
            "convertCK()"
        ),
        (
            "Bài 27.7 (Trang 56 - SBT)",
            "Đề bài: Viết hàm số (hàm dấu) sign(x) trả lại 1 nếu x > 0, trả lại 0 nếu x == 0 và trả lại -1 nếu x < 0.",
            "Phân tích giải thuật & Mã nguồn (Trang 126 SBT):\n"
            "• Sử dụng cấu trúc rẽ nhánh if - elif - else để kiểm tra dấu của x.\n\n"
            "Mã nguồn Python mẫu:\n"
            "def sign(x):\n"
            "    if x > 0:\n"
            "        return 1\n"
            "    elif x == 0:\n"
            "        return 0\n"
            "    else:\n"
            "        return -1\n\n"
            "# Kiểm thử:\n"
            "print(sign(15), sign(0), sign(-8))  # Kết quả: 1 0 -1"
        ),
        (
            "Bài 27.8 (Trang 56 - SBT)",
            "Đề bài: Viết hàm prime(n) với n là số nguyên bất kì. Hàm sẽ trả lại giá trị False nếu n không là số nguyên tố và trả lại True nếu n là số nguyên tố. Lưu ý rằng các số âm, số 0 và 1 không được coi là số nguyên tố.",
            "Phân tích giải thuật & Mã nguồn (Trang 126 SBT):\n"
            "• Nếu n < 2 lập tức trả về False.\n"
            "• Duyệt k từ 2 đến căn bậc 2 của n: nếu n chia hết cho k thì không phải số nguyên tố (return False).\n"
            "• Nếu duyệt hết mà không chia hết cho số nào thì return True.\n\n"
            "Mã nguồn Python mẫu:\n"
            "def prime(n):\n"
            "    if n < 2:\n"
            "        return False\n"
            "    for k in range(2, int(n**0.5) + 1):\n"
            "        if n % k == 0:\n"
            "            return False\n"
            "    return True\n\n"
            "# Kiểm thử:\n"
            "print(prime(17))  # True\n"
            "print(prime(15))  # False"
        ),
        (
            "Bài 27.9 (Trang 56 - SBT)",
            "Đề bài: Viết hàm UCLN(m, n) để tính ước chung lớn nhất của hai số nguyên không âm m và n.",
            "Phân tích giải thuật & Mã nguồn (Trang 126 SBT):\n"
            "• Áp dụng thuật toán trừ dần Euclid (như SGK) hoặc thuật toán chia dư hiện đại:\n\n"
            "Mã nguồn Python mẫu (theo đáp án SBT):\n"
            "def UCLN(m, n):\n"
            "    while m != n:\n"
            "        if m > n:\n"
            "            m = m - n\n"
            "        else:\n"
            "            n = n - m\n"
            "    return m\n\n"
            "# Hoặc phiên bản chia lấy dư tối ưu:\n"
            "# def UCLN_mod(m, n):\n"
            "#     while n != 0: m, n = n, m % n\n"
            "#     return m\n\n"
            "print('UCLN(48, 18) =', UCLN(48, 18))"
        ),
        (
            "Bài 27.10 (Trang 56 - SBT)",
            "Đề bài: Hai số tự nhiên m, n được gọi là nguyên tố cùng nhau nếu UCLN(m, n) = 1. Viết chương trình thực hiện: Nhập từ bàn phím số tự nhiên n và đếm số các số nguyên tố cùng nhau với n trong khoảng từ 1 đến n.",
            "Phân tích giải thuật & Mã nguồn (Trang 127 SBT):\n"
            "• Tận dụng hàm UCLN(m, n) đã viết ở Bài 27.9.\n"
            "• Duyệt vòng lặp for i in range(1, n + 1), nếu UCLN(i, n) == 1 thì tăng biến đếm c lên 1.\n\n"
            "Mã nguồn Python mẫu:\n"
            "def UCLN(m, n):\n"
            "    while n != 0:\n"
            "        m, n = n, m % n\n"
            "    return m\n\n"
            "n = int(input('Nhập số tự nhiên n: '))\n"
            "c = 0\n"
            "for i in range(1, n + 1):\n"
            "    if UCLN(i, n) == 1:\n"
            "        c = c + 1\n"
            "print(f'Số các số nguyên tố cùng nhau với {n} là: {c}')"
        ),
        (
            "Bài 27.11 (Trang 56 - SBT)",
            "Đề bài: Viết chương trình nhập số tự nhiên n từ bàn phím và in ra số nguyên tố nhỏ nhất không nhỏ hơn n. Ví dụ nếu nhập n = 10 thì chương trình sẽ in ra số 11.",
            "Phân tích giải thuật & Mã nguồn (Trang 127 SBT):\n"
            "• Tái sử dụng hàm prime(n) từ Bài 27.8.\n"
            "• Sử dụng vòng lặp while not prime(n): n = n + 1. Vòng lặp sẽ dừng ngay khi n là số nguyên tố.\n\n"
            "Mã nguồn Python mẫu:\n"
            "def prime(n):\n"
            "    if n < 2: return False\n"
            "    for k in range(2, int(n**0.5) + 1):\n"
            "        if n % k == 0: return False\n"
            "    return True\n\n"
            "n = int(input('Nhập số tự nhiên n: '))\n"
            "while not prime(n):\n"
            "    n = n + 1\n"
            "print('Số nguyên tố nhỏ nhất không nhỏ hơn n là:', n)"
        ),
        (
            "Bài 27.12 (Trang 57 - SBT)",
            "Đề bài: Chỉ số sức khoẻ BMI có ý nghĩa sau: BMI < 18: gầy; 18 <= BMI <= 25: bình thường; BMI > 25: béo phì. Viết chương trình yêu cầu người dùng nhập họ tên, cân nặng (kg), chiều cao (m), sau đó thông báo 'Bạn gầy' hoặc 'Bạn bình thường' hoặc 'Bạn bị béo phì'.",
            "Phân tích giải thuật & Mã nguồn (Trang 127 SBT):\n"
            "• Gọi hàm bmi(m, h) đã thiết lập ở Bài 27.5, sau đó kết hợp câu lệnh rẽ nhánh if-elif-else để in thông báo tương ứng.\n\n"
            "Mã nguồn Python mẫu:\n"
            "def bmi(m, h):\n"
            "    return m / (h * h)\n\n"
            "ten = input('Nhập họ tên: ')\n"
            "mass = float(input('Nhập cân nặng (kg): '))\n"
            "h = float(input('Nhập chiều cao (m): '))\n"
            "chi_so = bmi(mass, h)\n\n"
            "if chi_so < 18:\n"
            "    print(ten, 'Bạn gầy')\n"
            "elif chi_so <= 25:\n"
            "    print(ten, 'Bạn bình thường')\n"
            "else:\n"
            "    print(ten, 'Bạn bị béo phì')"
        )
    ]

    for title, q_content, ans_content in sbt_exercises:
        engine.add_subsection_header("•", title)
        engine.add_paragraph_body(q_content)
        engine.add_callout_box("HƯỚNG DẪN THUẬT TOÁN & MÃ NGUỒN", ans_content)

    # VI. RUBRICS ĐÁNH GIÁ
    engine.add_section_header("VI", "Bảng tiêu chí đánh giá kết quả học tập (Rubrics)")
    rubric_headers = ["Tiêu chí đánh giá", "Mức 1: Chưa đạt (< 5đ)", "Mức 2: Đạt (5 - 6.5đ)", "Mức 3: Khá (7 - 8.5đ)", "Mức 4: Tốt (9 - 10đ)"]
    rubric_rows = [
        [
            "1. Phân biệt tham số & đối số",
            "Còn nhầm lẫn giữa tham số và đối số",
            "Phân biệt được nhưng chưa giải thích được cơ chế truyền theo vị trí",
            "Nắm vững cơ chế truyền đối số theo vị trí, giải thích đúng func(n, m)",
            "Làm chủ hoàn hảo việc truyền đối số, biết cách xử lý lỗi TypeError khi không khớp"
        ],
        [
            "2. Xây dựng hàm có tham số",
            "Chưa viết được hàm nhận tham số",
            "Viết được hàm 1 tham số đơn giản (convertCK, sign)",
            "Viết tốt hàm nhiều tham số (bmi(m, h), UCLN(m, n))",
            "Tự thiết kế các hàm linh hoạt, có kiểm tra tính hợp lệ của tham số đầu vào"
        ],
        [
            "3. Thuật toán số học (prime, UCLN)",
            "Chưa cài đặt được thuật toán",
            "Cài đặt được thuật toán duyệt kiểm tra số nguyên tố cơ bản",
            "Cài đặt thuật toán Euclid và hàm prime tối ưu duyệt đến căn bậc hai",
            "Vận dụng xuất sắc kết hợp vòng lặp và hàm để giải bài toán đếm coprime và sinh số nguyên tố"
        ]
    ]
    engine.add_comparison_table(rubric_headers, rubric_rows)

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-27-tham-so-cua-ham.docx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong tai lieu Word tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai27_document()
