# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 16: Ngôn ngữ lập trình bậc cao và Python
Chuẩn Công văn 5512/BGDĐT kết hợp cẩm nang sư phạm và toàn bộ bài tập SBT có đáp án của tác giả.
"""

import os
from vietteach_docx_engine import VietTeachDocxEngine

def create_bai16_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 10 - Bài 16",
        subtitle="Ngôn ngữ lập trình bậc cao và Python"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 16",
        lesson_name="Ngôn ngữ lập trình bậc cao và Python",
        topic="Chủ đề 5: Giải quyết vấn đề với sự trợ giúp của máy tính (Lập trình Python)",
        duration="02 tiết (90 phút)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Học sinh phân biệt được ba thế hệ ngôn ngữ lập trình chính: ngôn ngữ máy (Machine Code), hợp ngữ (Assembly) và ngôn ngữ lập trình bậc cao (High-level Language). Hiểu rõ ưu thế độc lập phần cứng và tính dễ học của ngôn ngữ bậc cao.", "•")
    engine.add_paragraph_body("Hiểu được vai trò không thể thiếu của chương trình dịch; phân biệt tường minh giữa hai cơ chế dịch: Trình biên dịch (Compiler) và Trình thông dịch (Interpreter).", "•")
    engine.add_paragraph_body("Biết được lịch sử ra đời, các đặc điểm ưu việt của ngôn ngữ Python và các lĩnh vực ứng dụng trọng tâm (Trí tuệ nhân tạo AI, Khoa học dữ liệu, Tự động hóa).", "•")
    engine.add_paragraph_body("Hiểu rõ cơ chế và mục đích sử dụng của hai chế độ làm việc trong Python: Chế độ tương tác (Interactive Shell >>>) và Chế độ soạn thảo tệp chương trình (.py Script Mode).", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa): Nhận biết và phân loại được các loại ngôn ngữ lập trình và chương trình dịch; vận hành được môi trường lập trình Python IDLE trên máy tính.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc): Sử dụng đúng môi trường số để giải quyết bài toán tính toán số học và xuất dữ liệu thông điệp cơ bản bằng lệnh print().", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLe): Nhận diện được vai trò của ngôn ngữ lập trình hiện đại đối với cuộc cách mạng công nghiệp 4.0 và chuyển đổi số.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự thao tác cài đặt, khám phá các câu lệnh, tự tra cứu tài liệu và gỡ lỗi cú pháp cơ bản.", "•")
    engine.add_paragraph_body("Năng lực giao tiếp và hợp tác: Làm việc nhóm hiệu quả trong các hoạt động thảo luận phiếu học tập và thực hành tại phòng máy.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Chăm chỉ: Tích cực hoàn thành các bài tập thực hành, kiên trì thử nghiệm lệnh và tìm nguyên nhân khi gặp thông báo lỗi.", "•")
    engine.add_paragraph_body("Trách nhiệm và cẩn trọng: Hình thành thói quen viết mã nguồn khoa học, đặt tên biến có ý nghĩa, lưu trữ tệp bài làm đúng thư mục quy định.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Máy tính xách tay/PC có kết nối mạng Internet, máy chiếu (Projector) hoặc màn hình tương tác thông minh; bộ slide bài giảng điện tử PowerPoint Bài 16 chuẩn 16:9; phần mềm Python 3.10+ (kèm IDLE); hệ thống phiếu học tập (PHT số 1, PHT số 2) đã in sẵn.", "• Đối với giáo viên:")
    engine.add_paragraph_body("Sách giáo khoa Tin học 10 và Sách bài tập Tin học 10 (Bộ sách Kết nối tri thức với cuộc sống); vở ghi bài; phòng máy tính đã cài đặt sẵn Python 3.x; tài khoản truy cập cổng bài giảng tương tác VietTeach.", "• Đối với học sinh:")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học (Chuẩn công văn 5512)")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động - Nhận diện nhu cầu giao tiếp giữa con người và máy tính (10 phút)")
    engine.add_paragraph_body("Tạo tâm thế tò mò, khơi gợi nhu cầu tìm hiểu cách thức con người ra lệnh cho máy tính thực hiện các công việc tự động mà không cần viết các dãy số 0 và 1.", "a) Mục tiêu:")
    engine.add_paragraph_body("Giáo viên trình chiếu tình huống: 'Con người giao tiếp bằng ngôn ngữ tự nhiên. Máy tính chỉ hiểu tín hiệu nhị phân 0 và 1. Làm thế nào để con người ra lệnh cho máy tính một cách dễ dàng và hiệu quả nhất?'. Học sinh suy nghĩ cá nhân trong 2 phút và trả lời câu hỏi trắc nghiệm tình huống.", "b) Nội dung:")
    engine.add_paragraph_body("Câu trả lời của học sinh: Cần có một ngôn ngữ trung gian gần với con người và một phần mềm dịch sang ngôn ngữ máy.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV chuyển giao nhiệm vụ ➔ HS suy nghĩ và thảo luận cặp đôi ➔ Đại diện 2 HS phát biểu ➔ GV nhận xét, chốt lại sự cần thiết của ngôn ngữ bậc cao và chương trình dịch, dẫn dắt vào bài mới.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (50 phút)")
    
    engine.add_paragraph_body("2.1. Tìm hiểu các thế hệ ngôn ngữ lập trình", "► Hoạt động con:")
    engine.add_paragraph_body("Học sinh đọc SGK mục 1, thảo luận nhóm 4 học sinh và hoàn thành bảng phân loại 3 thế hệ ngôn ngữ:")
    
    headers_nnlt = ["Thế hệ ngôn ngữ", "Đặc điểm cú pháp", "Khả năng máy tính hiểu", "Mức độ phụ thuộc phần cứng", "Ví dụ"]
    rows_nnlt = [
        ["Ngôn ngữ máy (Machine Language)", "Dãy số nhị phân gồm 0 và 1", "Hiểu và thực thi trực tiếp", "Phụ thuộc 100% vào từng dòng chip", "01001011 00000001"],
        ["Hợp ngữ (Assembly)", "Sử dụng từ viết tắt tiếng Anh (ADD, SUB...)", "Phải qua Assembler dịch", "Vẫn phụ thuộc cấu trúc vi xử lý", "ADD AX, BX"],
        ["Ngôn ngữ bậc cao (High-level)", "Gần ngôn ngữ tự nhiên, cú pháp tiếng Anh", "Phải qua Chương trình dịch", "Độc lập phần cứng, chạy đa nền tảng", "Python, C++, Java, C#"]
    ]
    engine.add_comparison_table(headers_nnlt, rows_nnlt)

    engine.add_paragraph_body("2.2. Phân biệt Trình biên dịch và Trình thông dịch", "► Hoạt động con:")
    engine.add_paragraph_body("Học sinh đối chiếu cơ chế hoạt động giữa dịch toàn bộ (Biên dịch) và dịch từng dòng (Thông dịch):")

    headers_dich = ["Tiêu chí so sánh", "Trình biên dịch (Compiler)", "Trình thông dịch (Interpreter)"]
    rows_dich = [
        ["Cơ chế hoạt động", "Dịch toàn bộ mã nguồn một lần thành tệp mã máy (.exe)", "Đọc, dịch và thực thi tuần tự từng câu lệnh một"],
        ["Thời điểm báo lỗi", "Phát hiện lỗi sau khi quét toàn bộ mã nguồn; có lỗi thì không chạy", "Gặp dòng lệnh sai ở đâu thì dừng ngay tại đó và báo lỗi"],
        ["Tốc độ thực thi", "Cực kỳ nhanh và tối ưu bộ nhớ sau khi dịch xong", "Chậm hơn do phải vừa dịch vừa thực thi từng bước"],
        ["Tính thuận tiện khi học", "Khắt khe, đòi hỏi cấu trúc chặt chẽ", "Rất trực quan, thuận tiện thử nghiệm ý tưởng và gỡ lỗi"],
        ["Ví dụ ngôn ngữ", "C, C++, Rust, Pascal, Go", "Python, JavaScript, Ruby, PHP"]
    ]
    engine.add_comparison_table(headers_dich, rows_dich)

    engine.add_paragraph_body("2.3. Khám phá ngôn ngữ lập trình Python và môi trường IDLE", "► Hoạt động con:")
    engine.add_paragraph_body("Giáo viên giới thiệu lịch sử: Do Guido van Rossum phát triển từ năm 1989 và công bố năm 1991, đặt tên theo nhóm hài Monty Python. Cú pháp trong sáng, tôn trọng thụt lề, hỗ trợ đa nền tảng.")
    engine.add_paragraph_body("Giáo viên trình chiếu và thao tác mẫu 2 chế độ làm việc trong Python IDLE:")
    
    engine.add_code_block(
        ">>> print('Xin chao cac ban hoc sinh lop 10!')\n"
        "Xin chao cac ban hoc sinh lop 10!\n"
        ">>> 15 + 25 * 2\n"
        "65\n"
        ">>> 100 / 3\n"
        "33.333333333333336",
        caption="1. Chế độ tương tác (Interactive Shell >>>) - Gõ lệnh và nhận kết quả tức thì:"
    )

    engine.add_code_block(
        "# File: tinh_tien_sach.py\n"
        "so_luong = 12\n"
        "don_gia = 15000\n"
        "tong_tien = so_luong * don_gia\n"
        "print('=== HOA DON MUA SACH TIN HOC ===')\n"
        "print('So luong sach:', so_luong)\n"
        "print('Don gia:', don_gia, 'VND')\n"
        "print('Tong thanh toan:', tong_tien, 'VND')",
        caption="2. Chế độ soạn thảo (Script Mode) - Viết thành tệp .py lưu trữ lâu dài:"
    )

    engine.add_callout_box(
        "LƯU Ý SƯ PHẠM QUAN TRỌNG KHI DẠY HỌC SINH MỚI LẬP TRÌNH PYTHON",
        "1. Phân biệt chữ hoa và chữ thường: Python phân biệt hoa/thường rất nghiêm ngặt (Print() hay PRINT() sẽ báo lỗi NameError; phải viết đúng print()).\n"
        "2. Cặp dấu nháy: Chuỗi văn bản phải được bao trong cặp dấu nháy đơn '' hoặc nháy kép \"\". Tránh dùng nháy nghiêng do bộ gõ tiếng Việt gõ lỗi.\n"
        "3. Dấu phẩy trong hàm print(): Dùng để in nhiều đối tượng, Python sẽ tự động chèn khoảng trắng phân cách giữa chúng.\n"
        "4. Đặt tên tệp .py: Không đặt tên tệp trùng với từ khóa hệ thống (như print.py, math.py, string.py) vì sẽ gây xung đột thư viện."
    )

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập thực hành tại phòng máy (15 phút)")
    engine.add_paragraph_body("Củng cố kĩ năng khởi động IDLE, thao tác trên Shell và lưu tệp mã nguồn hoàn chỉnh.", "a) Mục tiêu:")
    engine.add_paragraph_body("Học sinh thực hiện 2 bài tập thực hành theo hướng dẫn trên máy tính:", "b) Nội dung:")
    engine.add_paragraph_body("Bài 1: Khởi động IDLE, dùng Shell tính toán các biểu thức số học: 2026 * 5, (120 - 45) / 5, 2 ** 8.", "•")
    engine.add_paragraph_body("Bài 2: Mở cửa sổ soạn thảo mới, viết chương trình in ra thông tin giới thiệu bản thân (Họ tên, Lớp, Trường, Sở thích) rồi lưu lại với tên thong_tin.py và nhấn F5 chạy thử.", "•")
    engine.add_paragraph_body("Tệp thong_tin.py chạy đúng trên máy tính, hiển thị thông tin đẹp mắt không lỗi.", "c) Sản phẩm:")
    engine.add_paragraph_body("HS làm việc cá nhân trên máy. GV đi quanh quan sát, hỗ trợ học sinh gặp lỗi cú pháp (SyntaxError). Đánh giá nhanh 3 học sinh hoàn thành sớm nhất.", "d) Tổ chức thực hiện:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng kiến thức vào bài toán đời sống (10 phút)")
    engine.add_paragraph_body("Học sinh viết chương trình tính diện tích mảnh vườn hình chữ nhật có chiều dài 25.5m và chiều rộng 14m. In kết quả kèm lời giải thích rõ ràng.", "• Bài toán vận dụng:")
    engine.add_paragraph_body("Khuyến khích học sinh về nhà cài đặt Python trên máy tính cá nhân hoặc chạy thử trên các trang web lập trình online (như Replit, Google Colab) nếu dùng điện thoại/máy tính bảng.", "• Mở rộng:")

    # Hoạt động 5: Dặn dò
    engine.add_subsection_header("Hoạt động 5:", "Tổng kết và Dặn dò (5 phút)")
    engine.add_paragraph_body("Ghi nhớ 3 thế hệ ngôn ngữ, vai trò của thông dịch trong Python và 2 chế độ làm việc trong IDLE.", "•")
    engine.add_paragraph_body("Vào cổng học tập trực tuyến VietTeach để làm bài tập trắc nghiệm và xem sơ đồ tư duy.", "•")
    engine.add_paragraph_body("Làm đầy đủ các bài tập trong Sách bài tập Tin học 10 (Bài 16.1 đến Bài 16.10, trang 34-35).", "•")
    engine.add_paragraph_body("Đọc trước Bài 17: Biến và lệnh gán trong SGK Tin học 10.", "•")

    # IV. HỆ THỐNG CÂU HỎI & ĐÁNH GIÁ MA TRẬN
    engine.add_section_header("IV", "Hệ thống câu hỏi đánh giá ma trận 3 dạng (Có đáp án)")
    
    engine.add_subsection_header("Dạng 1:", "Trắc nghiệm nhiều lựa chọn")
    questions_mcq = [
        ("Câu 1. Ngôn ngữ nào sau đây là ngôn ngữ duy nhất máy tính hiểu và thực thi trực tiếp?", ["A. Python", "B. Ngôn ngữ máy", "C. Hợp ngữ", "D. C++"], "B", "Ngôn ngữ máy gồm dãy bit 0 và 1 phù hợp trực tiếp với phần cứng."),
        ("Câu 2. Ngôn ngữ bậc cao có ưu điểm gì nổi bật?", ["A. Chạy nhanh nhất", "B. Phụ thuộc phần cứng", "C. Cú pháp gần tiếng Anh, độc lập phần cứng", "D. Không có lỗi"], "C", "Ngôn ngữ bậc cao giúp con người dễ đọc, dễ viết."),
        ("Câu 3. Cơ chế hoạt động của trình thông dịch trong Python là gì?", ["A. Dịch toàn bộ tệp một lần", "B. Dịch và chạy từng dòng tuần tự", "C. Không dịch", "D. Nối file"], "B", "Thông dịch đọc và thực thi từng câu lệnh một."),
        ("Câu 4. Trong Python IDLE, dấu nhắc lệnh nào xuất hiện trong Shell?", ["A. >>>", "B. :::", "C. $$$", "D. ==="], "A", "Dấu nhắc '>>>' là biểu tượng của Shell tương tác."),
        ("Câu 5. Lệnh nào sau đây viết ĐÚNG cú pháp để in thông điệp trong Python?", ["A. Print(\"Hello\")", "B. print(\"Hello\")", "C. echo \"Hello\"", "D. output \"Hello\""], "B", "Tên hàm chuẩn là print viết thường toàn bộ.")
    ]
    for q_text, opts, ans, exp in questions_mcq:
        engine.add_paragraph_body(q_text)
        for opt in opts:
            engine.add_paragraph_body(f"    {opt}")
        engine.add_paragraph_body(f"➔ Đáp án: {ans}. ({exp})", italic=True)

    engine.add_subsection_header("Dạng 2:", "Trắc nghiệm Đúng / Sai")
    d2_items = [
        ("a) Python là ngôn ngữ lập trình bậc cao thông dịch.", "ĐÚNG"),
        ("b) Ngôn ngữ máy có thể chạy trên mọi dòng chip mà không cần sửa đổi.", "SAI"),
        ("c) Trình biên dịch tạo ra tệp mã máy (.exe) độc lập để chạy nhiều lần.", "ĐÚNG"),
        ("d) Ở chế độ tương tác (Shell), mọi lệnh và biến được lưu vĩnh viễn trên ổ cứng.", "SAI")
    ]
    for opt, status in d2_items:
        engine.add_paragraph_body(f"    {opt} ➔ [{status}]")

    # V. BÀI TẬP VỀ NHÀ: TOÀN BỘ BÀI TẬP TRONG SÁCH BÀI TẬP (SBT) KÈM ĐÁP ÁN CỦA TÁC GIẢ
    engine.add_section_header("V", "Toàn bộ bài tập Sách bài tập (SBT Tin học 10 KNTT) kèm Đáp án tác giả")
    engine.add_paragraph_body("Dưới đây là đầy đủ 10 bài tập trong Sách bài tập Tin học 10 (Chủ đề 5 - Bài 16, trang 34-35) và phần Đáp án / Hướng dẫn giải chuẩn của tác giả viết sách (trang 101):")

    sbt_data = [
        ("Bài 16.1 (Trắc nghiệm - SBT Trang 34)",
         "Ngôn ngữ lập trình là gì?\n"
         "A. Là ngôn ngữ máy tính.\n"
         "B. Là ngôn ngữ biểu diễn thuật toán dưới dạng dễ hiểu.\n"
         "C. Là ngôn ngữ dùng để viết các chương trình máy tính.\n"
         "D. Là ngôn ngữ dùng để thực hiện các giao tiếp giữa người và máy tính.",
         "Đáp án của tác giả (Trang 101): 16.1. C"),

        ("Bài 16.2 (Trắc nghiệm - SBT Trang 34)",
         "Phát biểu nào sau đây đúng?\n"
         "A. Chương trình dịch là phần mềm để dịch các chương trình máy tính sang ngôn ngữ máy.\n"
         "B. Chương trình dịch là phần mềm để phát hiện lỗi của các chương trình máy tính.\n"
         "C. Chương trình dịch là phần mềm để phát hiện lỗi và thực hiện các chương trình máy tính do người sử dụng viết ra.\n"
         "D. Chương trình dịch là phần mềm để dịch các chương trình máy tính viết bằng ngôn ngữ bậc cao sang ngôn ngữ máy.",
         "Đáp án của tác giả (Trang 101): 16.2. D"),

        ("Bài 16.3 (Tìm hiểu thông tin - SBT Trang 35)",
         "Em hãy truy cập Internet để tìm hiểu một số thông tin về Python và trả lời các câu hỏi sau:\n"
         "a) Người tạo ra phiên bản đầu tiên của ngôn ngữ lập trình Python là người nước nào?\n"
         "b) Em biết những hệ điều hành nào cho phép sử dụng Python?\n"
         "c) Năm đầu tiên Python được xếp là một trong mười ngôn ngữ lập trình phổ biến nhất là năm nào?\n"
         "d) Em có biết Python được chọn là Ngôn ngữ lập trình của năm vào năm nào không? Hãy liệt kê một vài năm mà em biết.",
         "Đáp án của tác giả (Trang 101):\n"
         "Em có thể tìm kiếm với từ khoá 'ngôn ngữ lập trình Python', vào trang Wikipedia là có đầy đủ thông tin liên quan tới các câu hỏi:\n"
         "a) Tác giả của ngôn ngữ lập trình Python là Guido van Rossum – lập trình viên người Hà Lan.\n"
         "b) Unix, Windows, OS/2, Linux,...\n"
         "c) 2003.\n"
         "d) 2007, 2010, 2018, 2020 (Tính tới 2021, Python là ngôn ngữ lập trình duy nhất có 4 lần được công nhận là Ngôn ngữ lập trình của năm)."),

        ("Bài 16.4 (Dự đoán chương trình - SBT Trang 35)",
         "Cú pháp các câu lệnh Python rất gần với ngôn ngữ tự nhiên. Dựa vào đặc điểm này em có thể dự đoán chương trình sau thực hiện việc gì không?\n"
         "a = 5\n"
         "b = 2\n"
         "c = a + b\n"
         "print(c)",
         "Đáp án của tác giả (Trang 101):\n"
         "Chương trình thực hiện việc cho a bằng 5, b bằng 2, tính tổng 2 số đó và in kết quả ra màn hình (bằng 7)."),

        ("Bài 16.5 (Dự đoán chương trình - SBT Trang 35)",
         "Nếu trong chương trình nêu ở Câu 16.4 em thay lệnh thứ ba là c = a - b thì kết quả thực hiện chương trình sẽ như thế nào?",
         "Đáp án của tác giả (Trang 101):\n"
         "Chương trình tính hiệu của 2 số a và b và in kết quả ra màn hình (bằng 3)."),

        ("Bài 16.6 (Tính toán & Kiểu dữ liệu - SBT Trang 35)",
         "Kết quả của mỗi lệnh sau là gì? Kết quả đó có kiểu dữ liệu nào?\n"
         "a) >>> 5/2\n"
         "b) >>> 12 + 1.5\n"
         "c) >>> \"Bạn là học sinh lớp 10\"\n"
         "d) >>> 10 + 7//2",
         "Đáp án của tác giả (Trang 101):\n"
         "Màn hình sẽ in ra các thông tin sau:\n"
         "a) 2.5 (kiểu số thực).\n"
         "b) 13.5 (kiểu số thực).\n"
         "c) Bạn là học sinh lớp 10 (kiểu xâu kí tự).\n"
         "d) 13 (kiểu số nguyên)."),

        ("Bài 16.7 (In kết quả - SBT Trang 35)",
         "Em hãy cho biết kết quả thực hiện các câu lệnh sau:\n"
         "a) >>> print(2.5*4)\n"
         "b) >>> print(\"2.5*4 =\", 2.5*4)",
         "Đáp án của tác giả (Trang 101):\n"
         "a) In ra màn hình số 10 (hoặc 10.0).\n"
         "b) In ra màn hình thông báo: 2.5*4 = 10 (hoặc 2.5*4 = 10.0)."),

        ("Bài 16.8 (In nhiều giá trị - SBT Trang 35)",
         "Em hãy cho biết kết quả thực hiện câu lệnh sau:\n"
         ">>> print(3.4 + 4, \"3.4 + 4\", 15, \"Mùa Xuân\")",
         "Đáp án của tác giả (Trang 101):\n"
         "Đáp án: 7.4 3.4 + 4 15 Mùa Xuân"),

        ("Bài 16.9 (Viết lệnh xuất dữ liệu - SBT Trang 35)",
         "Em hãy viết các lệnh in ra màn hình thông tin như sau:\n"
         "a) 1 x 3 x 5 x 7 = 105.\n"
         "b) Bạn Hoa năm nay 16 tuổi.",
         "Đáp án của tác giả (Trang 101):\n"
         "a) print(\"1 x 3 x 5 x 7 =\", 1*3*5*7)  # hoặc print(\"1 x 3 x 5 x 7 = 105.\")\n"
         "b) print(\"Bạn Hoa năm nay 16 tuổi.\")"),

        ("Bài 16.10 (Viết chương trình - SBT Trang 35)",
         "Viết chương trình in ra bảng nhân 7 với các số tự nhiên nhỏ hơn 10.",
         "Đáp án của tác giả (Trang 101):\n"
         "Chương trình có thể viết như sau:\n"
         "print(\"Bảng nhân 7 với các số nhỏ hơn 10\")\n"
         "print(\"7x1=\", 7*1)\n"
         "print(\"7x2=\", 7*2)\n"
         "print(\"7x3=\", 7*3)\n"
         "print(\"7x4=\", 7*4)\n"
         "print(\"7x5=\", 7*5)\n"
         "print(\"7x6=\", 7*6)\n"
         "print(\"7x7=\", 7*7)\n"
         "print(\"7x8=\", 7*8)\n"
         "print(\"7x9=\", 7*9)")
    ]

    for title, q_content, ans_content in sbt_data:
        engine.add_subsection_header("•", title)
        engine.add_paragraph_body(q_content)
        engine.add_callout_box("ĐÁP ÁN CỦA TÁC GIẢ VIẾT SÁCH", ans_content)

    # VI. PHIẾU HỌC TẬP
    engine.add_section_header("VI", "Phiếu học tập và Bảng tiêu chí đánh giá (Rubric)")
    headers_pht = ["Nhiệm vụ", "Yêu cầu thực hiện", "Điểm tối đa", "Điểm nhóm tự chấm"]
    rows_pht = [
        ["Nhiệm vụ 1", "Liệt kê đúng 3 thế hệ ngôn ngữ lập trình và nêu ưu điểm của ngôn ngữ bậc cao.", "3.0 điểm", "..."],
        ["Nhiệm vụ 2", "So sánh sự khác nhau cốt lõi giữa Trình biên dịch và Trình thông dịch.", "3.0 điểm", "..."],
        ["Nhiệm vụ 3", "Viết đúng lệnh in thông điệp 'Hello Python 10' ở chế độ tương tác và tính 2026 * 10.", "2.0 điểm", "..."],
        ["Nhiệm vụ 4", "Tác phong hoạt động nhóm tích cực, hoàn thành đúng thời gian quy định.", "2.0 điểm", "..."],
        ["TỔNG ĐIỂM", "Đánh giá chung kết quả làm việc nhóm", "10 điểm", "..."]
    ]
    engine.add_comparison_table(headers_pht, rows_pht)

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-16-ngon-ngu-lap-trinh-bac-cao-va-python.docx")
    engine.save(out_path)
    return out_path

if __name__ == "__main__":
    create_bai16_document()
