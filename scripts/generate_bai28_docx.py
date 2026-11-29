# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 28: Phạm vi của biến
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm hiện đại và 12 bài tập SBT
được biên soạn, diễn giải thuật toán và kèm mã nguồn Python hoàn chỉnh.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_bai28_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 10 - Bài 28",
        subtitle="Phạm vi của biến"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 28",
        lesson_name="Phạm vi của biến",
        topic="Chủ đề 5: Giải quyết vấn đề với sự trợ giúp của máy tính (Lập trình Python)",
        duration="02 tiết (90 phút)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Hiểu rõ khái niệm phạm vi tác dụng (scope) của biến trong Python: Biến cục bộ (local variable / biến địa phương) và Biến toàn cục (global variable / biến tổng thể).", "•")
    engine.add_paragraph_body("Nắm vững vòng đời của biến: biến cục bộ chỉ tồn tại khi hàm đang chạy, giải phóng khi kết thúc; biến toàn cục tồn tại suốt vòng đời chương trình.", "•")
    engine.add_paragraph_body("Hiểu rõ bản chất các tham số hình thức của hàm chính là các biến cục bộ (SBT 28.5).", "•")
    engine.add_paragraph_body("Hiểu cơ chế đọc biến toàn cục trong hàm và quy tắc bắt buộc phải khai báo từ khoá global khi muốn gán hoặc thay đổi giá trị của biến toàn cục từ trong hàm (SBT 28.6, 28.10).", "•")
    engine.add_paragraph_body("Nhận biết hiện tượng trùng tên và che khuất biến (variable shadowing): biến cục bộ che khuất biến toàn cục cùng tên trong hàm mà không làm biến đổi biến ngoài hàm (SBT 28.1, 28.8).", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa): Phân tích được vùng nhớ Stack và Heap khi các biến cục bộ được cấp phát và giải phóng trong quá trình gọi hàm.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc): Chẩn đoán và sửa chữa thành thạo các lỗi thường gặp về phạm vi biến: NameError (truy cập biến cục bộ ngoài hàm) và UnboundLocalError (gán biến toàn cục không khai báo global).", "•")
    engine.add_paragraph_body("Năng lực giải quyết vấn đề: Thiết kế các hàm xử lý dữ liệu độc lập như Select(A, x) lọc danh sách mà không gây tác dụng phụ (side-effects) làm biến đổi dữ liệu gốc ngoài hàm.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự xây dựng chương trình mô đun hoá có sử dụng biến toàn cục để đếm tần suất thao tác và giám sát tài nguyên tính toán (SBT 28.12).", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Tư duy lập trình an toàn, tôn trọng tính độc lập và đóng gói của từng chương trình con.", "•")
    engine.add_paragraph_body("Ý thức hạn chế lạm dụng biến toàn cục bừa bãi để giữ cho cấu trúc chương trình sáng sủa, dễ bảo trì.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Máy tính giáo viên kết nối TV/máy chiếu, bài giảng PowerPoint Bài 28, môi trường Python 3.10+ (IDLE/VS Code), phiếu học tập số 1 và số 2.", "• Đối với giáo viên:")
    engine.add_paragraph_body("Sách giáo khoa, sách bài tập Tin học 10 Kết nối tri thức; máy tính học sinh cài sẵn Python.", "• Đối với học sinh:")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động (Tình huống tạo động cơ học tập - 10 phút)")
    engine.add_paragraph_body("Kích thích tư duy về sự độc lập giữa biến trong hàm và biến ngoài hàm thông qua câu đố dự đoán kết quả.", "a) Mục tiêu:")
    engine.add_paragraph_body("GV trình chiếu đoạn code (SBT 28.1):\n"
                              "def f(x, y):\n"
                              "    n = x + y\n"
                              "    m = x - y\n"
                              "    return 2 * n * (m + 1)\n"
                              "n = 5; m = 3\n"
                              "f(2, 1)\n"
                              "print(n, m)\n"
                              "GV đặt câu hỏi: 'Lệnh f(2, 1) gán n = 3, m = 1 ở trong hàm. Vậy lệnh print(n, m) bên ngoài sẽ in ra giá trị nào?'. HS thảo luận nhóm bàn.", "b) Nội dung:")
    engine.add_paragraph_body("Các dự đoán của học sinh (nhóm đoán 3 1, nhóm đoán 5 3) và các lập luận giải thích.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV thực thi code trực tiếp trên máy -> In ra: 5 3 -> Giải thích lý do và dẫn dắt vào bài mới: 'Bài 28: Phạm vi của biến'.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (45 phút)")
    
    engine.add_paragraph_body("1. Khái niệm Biến cục bộ và Biến toàn cục:\n"
                              "• Biến cục bộ (Local variable / Biến địa phương): Khai báo bên trong hàm, chỉ có tác dụng trong thân hàm đó. Ra khỏi hàm biến bị giải phóng, nếu cố truy cập từ ngoài sẽ báo lỗi NameError (SBT 28.2). Tham số của hàm cũng là biến cục bộ (SBT 28.5).\n"
                              "• Biến toàn cục (Global variable / Biến tổng thể): Khai báo bên ngoài các hàm, tồn tại suốt chương trình. Tất cả các hàm đều có thể đọc giá trị của biến toàn cục (SBT 28.7).\n"
                              "2. Hiện tượng trùng tên và che khuất biến (Shadowing):\n"
                              "• Có thể khai báo biến trong hàm trùng tên với biến ngoài hàm (SBT 28.4). Khi đó biến cục bộ che khuất biến toàn cục bên trong hàm mà không làm thay đổi biến ngoài hàm (SBT 28.8).\n"
                              "3. Từ khoá global và cảnh báo lỗi UnboundLocalError:\n"
                              "• Nếu trong hàm có phép gán (ví dụ n = n + 1), Python ngầm định n là biến cục bộ. Nếu không khởi tạo n trước đó trong hàm sẽ gây lỗi UnboundLocalError (SBT 28.6, 28.10).\n"
                              "• Muốn thay đổi giá trị biến toàn cục từ trong hàm, bắt buộc phải khai báo: global <tên_biến>.\n"
                              "4. Ứng dụng biến toàn cục đếm thao tác (SBT 28.12).", "a) Nội dung trọng tâm:")
    engine.add_paragraph_body("Vở ghi bài của học sinh, bảng tổng hợp so sánh biến cục bộ và biến toàn cục, kết quả chạy code trên máy tính.", "b) Sản phẩm:")
    engine.add_paragraph_body("GV giảng dạy kết hợp slide mô phỏng vùng nhớ; tổ chức cho HS chạy thử nghiệm các đoạn code gây lỗi và sửa lỗi bằng từ khoá global.", "c) Tổ chức thực hiện:")

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập (25 phút)")
    engine.add_paragraph_body("Vận dụng kiến thức phạm vi biến để giải quyết các bài tập trắc nghiệm và lập trình từ SBT Tin học 10.", "a) Mục tiêu:")
    engine.add_paragraph_body("HS hoàn thành Phiếu học tập số 1: phân tích kết quả SBT 28.1, 28.2, 28.6, 28.7, 28.8, 28.10 và viết mã nguồn hàm Select(A, x) (SBT 28.11).", "b) Nội dung:")
    engine.add_paragraph_body("Các file mã nguồn Python: test_scope.py, select_list.py chạy chính xác trên máy.", "c) Sản phẩm:")
    engine.add_paragraph_body("HS thực hành cá nhân -> GV quan sát, hướng dẫn các bạn gặp lỗi UnboundLocalError -> Tổ chức chữa bài chung trước lớp.", "d) Tổ chức thực hiện:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng và Mở rộng (10 phút)")
    engine.add_paragraph_body("Xây dựng chương trình mô đun hoá hoàn chỉnh có sử dụng biến toàn cục theo yêu cầu SBT 28.12.", "a) Mục tiêu:")
    engine.add_paragraph_body("Thiết kế chương trình gồm các hàm Nhap_Dulieu(), getB(A), getC(A) và sử dụng biến toàn cục t cùng từ khoá global để đếm chính xác tổng số phép gán và so sánh trong toàn bộ chương trình.", "b) Nội dung:")
    engine.add_paragraph_body("File mã nguồn dem_thao_tac.py hoàn chỉnh.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV giao bài tập về nhà trong SBT (28.1 đến 28.12) và hướng dẫn chuẩn bị Bài 29: Nhận biết lỗi chương trình.", "d) Tổ chức thực hiện:")

    # IV. ĐÁNH GIÁ MA TRẬN
    engine.add_section_header("IV", "Hệ thống câu hỏi đánh giá ma trận (Có đáp án)")
    engine.add_paragraph_body("Câu 1. Trong Python, biến được khai báo và sử dụng bên trong một hàm được gọi là gì?\nA. Biến địa phương (cục bộ)\nB. Biến riêng\nC. Biến tổng thể (toàn cục)\nD. Biến thông thường\n➔ Đáp án đúng: A (SBT 28.3).", "•")
    engine.add_paragraph_body("Câu 2. Khi khai báo hàm có tham số (ví dụ def f(x, y):), các tham số này được coi là gì?\nA. Biến toàn cục\nB. Biến địa phương (cục bộ) của hàm\nC. Hằng số\nD. Không phải là biến\n➔ Đáp án đúng: B (SBT 28.5 - Tham số chính là biến cục bộ).", "•")
    engine.add_paragraph_body("Câu 3. Để có thể gán hoặc thay đổi giá trị của một biến toàn cục từ bên trong một hàm, ta cần dùng từ khoá nào?\nA. local\nB. static\nC. global\nD. extern\n➔ Đáp án đúng: C.", "•")
    engine.add_paragraph_body("Câu 4. Cho đoạn mã: def f(): a = 10; f(); print(a). Lệnh print(a) sẽ gây ra lỗi gì?\nA. SyntaxError\nB. TypeError\nC. NameError: name 'a' is not defined\nD. IndexError\n➔ Đáp án đúng: C (Biến a chỉ tồn tại trong hàm f, bên ngoài không nhận biết được).", "•")

    # V. BÀI TẬP SBT CHI TIẾT
    engine.add_section_header("V", "Hệ thống bài tập Sách bài tập (SBT Tin học 10 KNTT - Trang 57-59)")
    engine.add_paragraph_body("Dưới đây là toàn bộ 12 bài tập trong SBT Tin học 10 Kết nối tri thức, kèm phân tích thuật toán và mã nguồn mẫu được chú thích đầy đủ, đối chiếu chính xác với đáp án tác giả SGK (Trang 127-129):")

    sbt_exercises = [
        (
            "Bài 28.1 (Trang 57 - SBT)",
            "Đề bài: Đoạn chương trình sau có lỗi không? Nếu không kết quả lệnh print() sẽ in ra số nào?\n"
            "def f(x, y):\n"
            "    n = x + y\n"
            "    m = x - y\n"
            "    return 2 * n * (m + 1)\n"
            "n = 5\n"
            "m = 3\n"
            "f(2, 1)\n"
            "print(n, m)",
            "Phân tích giải thuật & Kết quả (Trang 127 SBT):\n"
            "• Không lỗi.\n"
            "• Các biến n, m được gán bên trong thân hàm f() là các biến cục bộ, chỉ có tác dụng nội bộ trong hàm f(). Khi hàm kết thúc, các biến cục bộ này được giải phóng.\n"
            "• Các biến n = 5 và m = 3 ở chương trình chính là các biến toàn cục và hoàn toàn không bị ảnh hưởng bởi việc thực thi hàm f().\n"
            "➔ Kết quả in ra là: 5, 3."
        ),
        (
            "Bài 28.2 (Trang 57 - SBT)",
            "Đề bài: Đoạn chương trình sau có lỗi không? Nếu không kết quả lệnh print() sẽ in ra số nào?\n"
            "def f(a):\n"
            "    n = a + 1\n"
            "    n = (3 * n + 1) ** 2\n"
            "    return n\n"
            "f(1)\n"
            "print(n)",
            "Phân tích giải thuật & Kết quả (Trang 127 SBT):\n"
            "• Có lỗi.\n"
            "• Biến n được tạo ra và gán giá trị bên trong hàm f(). Do đó n là biến cục bộ và chỉ có phạm vi tác dụng bên trong thân hàm f().\n"
            "• Khi chương trình chính gọi print(n), biến n bên ngoài hoàn toàn chưa từng được định nghĩa, dẫn tới lỗi thông dịch: NameError: name 'n' is not defined."
        ),
        (
            "Bài 28.3 (Trang 58 - SBT)",
            "Đề bài: Trong Python biến được khai báo và sử dụng bên trong một hàm được gọi là gì?\n"
            "A. Biến địa phương.\n"
            "B. Biến riêng.\n"
            "C. Biến tổng thể.\n"
            "D. Biến thông thường.",
            "Phân tích giải thuật & Kết quả (Trang 127 SBT):\n"
            "• Biến được khai báo và gán giá trị bên trong thân hàm được gọi là biến địa phương (local variable hay biến cục bộ).\n"
            "➔ Đáp án đúng là A."
        ),
        (
            "Bài 28.4 (Trang 58 - SBT)",
            "Đề bài: Có thể khai báo một biến bên trong hàm trùng tên với biến đã khai báo trước đó bên ngoài hàm không?",
            "Phân tích giải thuật & Kết quả (Trang 127 SBT):\n"
            "• Đáp án: Có.\n"
            "• Giải thích: Python hoàn toàn cho phép khai báo biến cục bộ trùng tên với biến toàn cục đã có. Khi đó, biến cục bộ sẽ che khuất biến toàn cục bên trong phạm vi thân hàm đó mà không gây xung đột cú pháp."
        ),
        (
            "Bài 28.5 (Trang 58 - SBT)",
            "Đề bài: Khi khai báo hàm có tham số, các tham số này có thể coi là một biến địa phương của hàm hay không?",
            "Phân tích giải thuật & Kết quả (Trang 127 SBT):\n"
            "• Đáp án: Có.\n"
            "• Giải thích: Các tham số hình thức của hàm được cấp phát bộ nhớ khi gọi hàm và nhận giá trị từ đối số truyền vào. Chúng có phạm vi tác dụng và vòng đời hoàn toàn giống hệt một biến địa phương (biến cục bộ) của hàm."
        ),
        (
            "Bài 28.6 (Trang 58 - SBT)",
            "Đề bài: Đoạn chương trình sau có lỗi không?\n"
            "m, n = 10, 4\n"
            "def f(a):\n"
            "    n = n + m + a\n"
            "    return n\n"
            "f(5)",
            "Phân tích giải thuật & Kết quả (Trang 127 SBT):\n"
            "• Có lỗi.\n"
            "• Giải thích: Bên ngoài hàm có khai báo m, n = 10, 4. Tuy nhiên, trong thân hàm có câu lệnh gán n = n + m + a. Khi Python thấy phép gán cho n, nó tự động coi n là biến cục bộ của hàm f. Do đó, biểu thức vế phải n + m + a sẽ đọc giá trị của biến cục bộ n trước khi nó được khởi tạo, gây ra lỗi nghiêm trọng: UnboundLocalError: local variable 'n' referenced before assignment."
        ),
        (
            "Bài 28.7 (Trang 58 - SBT)",
            "Đề bài: Đoạn chương trình sau có lỗi không?\n"
            "m, n = 10, 4\n"
            "def f(a):\n"
            "    k = n + m + a\n"
            "    return k\n"
            "f(5)",
            "Phân tích giải thuật & Kết quả (Trang 128 SBT):\n"
            "• Không lỗi.\n"
            "• Giải thích: Các biến m, n được khai báo bên ngoài hàm f(). Bên trong hàm chỉ đọc giá trị của m và n để tính toán biểu thức gán cho biến k (k = 4 + 10 + 5 = 19) chứ không hề có phép gán làm thay đổi m hay n. Python cho phép các hàm truy cập đọc giá trị của biến toàn cục mà không gây lỗi."
        ),
        (
            "Bài 28.8 (Trang 58 - SBT)",
            "Đề bài: Đoạn chương trình sau sẽ in ra giá trị gì?\n"
            "def f(s):\n"
            "    m = 'train'\n"
            "    return m + s\n"
            "m = 'baby'\n"
            "s = f(' go')\n"
            "print(s)",
            "Phân tích giải thuật & Kết quả (Trang 128 SBT):\n"
            "• Trong hàm f, biến m được gán bằng 'train'. Đây là biến cục bộ của hàm f và che khuất biến m = 'baby' bên ngoài.\n"
            "• Khi gọi f(' go'), hàm trả về m + s = 'train' + ' go' = 'train go'.\n"
            "➔ Chương trình sẽ in ra: 'train go'."
        ),
        (
            "Bài 28.9 (Trang 58 - SBT)",
            "Đề bài: Mệnh đề nào dưới đây phát biểu sai về phạm vi tác dụng của biến trong Python?\n"
            "A. Biến được khai báo bên trong hàm chỉ có tác dụng trong hàm đó, không có tác dụng bên ngoài.\n"
            "B. Biến được khai báo bên ngoài hàm sẽ không có tác dụng bên trong hàm như một biến.\n"
            "C. Biến khai báo bên ngoài nếu muốn có tác dụng bên trong hàm thì cần khai báo lại trong hàm với từ khoá global.\n"
            "D. Biến trong Python khi đã được khai báo sẽ có tác dụng trong tất cả các hàm và bên ngoài.",
            "Phân tích giải thuật & Kết quả (Trang 128 SBT):\n"
            "• Phát biểu D là sai hoàn toàn, vì biến cục bộ được tạo ra trong một hàm thì không thể có tác dụng ở các hàm khác hay bên ngoài chương trình chính.\n"
            "➔ Đáp án đúng là D."
        ),
        (
            "Bài 28.10 (Trang 59 - SBT)",
            "Đề bài: Chương trình sau có lỗi không? Nếu có, làm thế nào để sửa hết lỗi?\n"
            "def f():\n"
            "    n = n + 1\n"
            "    return n\n"
            "n = 15\n"
            "a = f()\n"
            "print(a)",
            "Phân tích giải thuật & Kết quả (Trang 128 SBT):\n"
            "• Có lỗi: Lỗi UnboundLocalError do n được gán trong hàm f() nên Python xem n là biến cục bộ, dẫn tới vế phải đọc n chưa được khởi tạo.\n"
            "• Có 2 cách sửa chuẩn:\n"
            "  - Cách 1: Đưa n vào danh sách tham số của hàm:\n"
            "    def f(n):\n"
            "        n = n + 1\n"
            "        return n\n"
            "    n = 15; a = f(n); print(a)\n"
            "  - Cách 2: Khai báo biến n là biến toàn cục bằng từ khoá global:\n"
            "    def f():\n"
            "        global n\n"
            "        n = n + 1\n"
            "        return n\n"
            "    n = 15; a = f(); print(a)"
        ),
        (
            "Bài 28.11 (Trang 59 - SBT)",
            "Đề bài: Viết hàm với đầu vào là list A, số thực x. Hàm cần trả về một list B thu được từ list A bằng cách chỉ lấy các phần tử có giá trị >= x.",
            "Phân tích giải thuật & Mã nguồn (Trang 128 SBT):\n"
            "• Khởi tạo danh sách cục bộ B = [].\n"
            "• Duyệt qua các phần tử của A, nếu phần tử nào thoả mãn >= x thì append vào B.\n"
            "• Trả về B sau khi kết thúc vòng lặp.\n\n"
            "Mã nguồn Python mẫu:\n"
            "def Select(A, x):\n"
            "    B = []\n"
            "    for k in range(len(A)):\n"
            "        if A[k] >= x:\n"
            "            B.append(A[k])\n"
            "    return B\n\n"
            "# Kiểm thử hàm:\n"
            "A = [4.5, 7.0, 9.0, 3.5, 8.5, 6.0]\n"
            "print('Các số >= 7.0 là:', Select(A, 7.0))"
        ),
        (
            "Bài 28.12 (Trang 59 - SBT)",
            "Đề bài: Viết chương trình thực hiện: 1. Nhập dãy số nguyên cách nhau bởi dấu cách vào list A và in ra; 2. Tách từ A ra list B gồm các số > 0; 3. Tách từ A ra list C gồm các số < 0; Cuối cùng đưa ra tổng số các lệnh cơ bản (phép gán, so sánh) đã thực hiện trong toàn bộ chương trình.",
            "Phân tích giải thuật & Mã nguồn (Trang 128-129 SBT):\n"
            "• Khởi tạo biến toàn cục t = 0.\n"
            "• Trong mỗi chương trình con, dùng lệnh global t để cộng dồn số phép gán (t = t + 1) và phép so sánh (t = t + 1).\n\n"
            "Mã nguồn Python mẫu:\n"
            "t = 0  # Biến toàn cục đếm số phép toán\n\n"
            "def Nhap_Dulieu():\n"
            "    global t\n"
            "    s = input('Nhập các số nguyên cách nhau bởi dấu cách: ')\n"
            "    A = s.split()\n"
            "    t = t + 2  # 2 phép gán s và A\n"
            "    for k in range(len(A)):\n"
            "        A[k] = int(A[k])\n"
            "        t = t + 1  # phép gán A[k]\n"
            "    return A\n\n"
            "def getB(A):\n"
            "    global t\n"
            "    B = []\n"
            "    t = t + 1\n"
            "    for x in A:\n"
            "        t = t + 1  # phép so sánh x > 0\n"
            "        if x > 0:\n"
            "            B.append(x)\n"
            "            t = t + 1  # thao tác gán/thêm vào B\n"
            "    return B\n\n"
            "def getC(A):\n"
            "    global t\n"
            "    C = []\n"
            "    t = t + 1\n"
            "    for x in A:\n"
            "        t = t + 1  # phép so sánh x < 0\n"
            "        if x < 0:\n"
            "            C.append(x)\n"
            "            t = t + 1\n"
            "    return C\n\n"
            "# Chương trình chính\n"
            "A = Nhap_Dulieu()\n"
            "print('Dãy A:', A)\n"
            "B = getB(A)\n"
            "C = getC(A)\n"
            "print('Dãy B (dương):', B)\n"
            "print('Dãy C (âm):', C)\n"
            "print('Tổng số lượng phép gán và so sánh:', t)"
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
            "1. Phân biệt biến cục bộ & toàn cục",
            "Chưa phân biệt được biến cục bộ và toàn cục",
            "Phân biệt được nhưng chưa giải thích được vòng đời của biến",
            "Giải thích đúng lỗi NameError và hiện tượng che khuất biến (SBT 28.1, 28.8)",
            "Làm chủ hoàn toàn cơ chế scope trong Python, nắm vững thứ tự tìm kiếm biến LEGB"
        ],
        [
            "2. Sử dụng từ khoá global",
            "Không biết cách dùng global, gây lỗi liên tục",
            "Biết dùng từ khoá global nhưng đôi khi đặt sai vị trí",
            "Sử dụng chuẩn xác từ khoá global để sửa lỗi UnboundLocalError (SBT 28.10)",
            "Hiểu sâu về tác dụng phụ (side-effects) và biết cách hạn chế lạm dụng biến toàn cục"
        ],
        [
            "3. Lập trình hàm tách mảng & đếm lệnh",
            "Chưa viết được hàm lọc danh sách",
            "Viết được hàm Select(A, x) nhưng dùng biến ngoài hàm lộn xộn",
            "Viết tốt hàm Select(A, x) độc lập và hàm tách mảng getB, getC",
            "Cài đặt xuất sắc bài toán SBT 28.12 với biến toàn cục t đếm chính xác từng phép toán"
        ]
    ]
    engine.add_comparison_table(rubric_headers, rubric_rows)

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-28-pham-vi-cua-bien.docx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong tai lieu Word tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai28_document()
