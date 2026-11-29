# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 30: Kiểm thử và gỡ lỗi chương trình
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm hiện đại và 10 bài tập SBT
được biên soạn, diễn giải thuật toán và kèm mã nguồn Python hoàn chỉnh.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_bai30_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 10 - Bài 30",
        subtitle="Kiểm thử và gỡ lỗi chương trình"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 30",
        lesson_name="Kiểm thử và gỡ lỗi chương trình",
        topic="Chủ đề 5: Giải quyết vấn đề với sự trợ giúp của máy tính (Lập trình Python)",
        duration="02 tiết (90 phút)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Hiểu rõ mục đích của kiểm thử chương trình (Software Testing): phát hiện lỗi hiện tại và phòng ngừa, ngăn chặn các lỗi phát sinh trong tương lai (SBT 30.1).", "•")
    engine.add_paragraph_body("Nắm vững nguyên lý kiểm thử của Dijkstra: kiểm thử chỉ phát hiện sự hiện diện của lỗi, không chứng minh được chương trình hoàn toàn không có lỗi (SBT 30.2).", "•")
    engine.add_paragraph_body("Nắm vững phương pháp thiết kế bộ dữ liệu test: sinh ngẫu nhiên và bao phủ kín các trường hợp biên của dữ liệu đầu vào (Boundary Value Analysis - SBT 30.5, 30.6).", "•")
    engine.add_paragraph_body("Làm chủ 2 kỹ thuật gỡ lỗi (Debugging) cốt lõi: In các thông số trung gian (Printline) và Sử dụng công cụ điểm dừng (Breakpoint) trong môi trường lập trình (SBT 30.4, 30.7, 30.8).", "•")
    engine.add_paragraph_body("Xử lý triệt để các lỗi chia cho 0 (ZeroDivisionError) bằng cấu trúc rẽ nhánh phòng thủ (SBT 30.3).", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa): Giải thích được cơ chế hoạt động của trình gỡ lỗi (Debugger), vai trò của điểm dừng Breakpoint và sự thay đổi trạng thái biến trong ngăn xếp.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc): Thiết kế được các bộ test case kiểm thử toàn diện cho các bài toán số học, chuỗi và mảng; chèn lệnh printline hợp lý để truy vết lỗi logic.", "•")
    engine.add_paragraph_body("Năng lực giải quyết vấn đề: Cài đặt và gỡ lỗi thành công thuật toán sắp xếp chèn trực tiếp khi nhập dữ liệu (SBT 30.9).", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự sử dụng công cụ Debugger của các IDE phổ biến (VS Code, PyCharm, IDLE) để thực thi từng bước (step by step) và kiểm tra biến.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Tính kiên nhẫn, khoa học và tỉ mỉ trong quá trình truy vết nguyên nhân gây lỗi.", "•")
    engine.add_paragraph_body("Tác phong làm việc có trách nhiệm, không bao giờ bàn giao sản phẩm phần mềm khi chưa qua quy trình kiểm thử nghiêm ngặt.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Máy tính giáo viên kết nối TV/máy chiếu, bài giảng PowerPoint Bài 30, môi trường Python 3.10+ (IDLE/VS Code), phiếu học tập số 1 và số 2.", "• Đối với giáo viên:")
    engine.add_paragraph_body("Sách giáo khoa, sách bài tập Tin học 10 Kết nối tri thức; máy tính học sinh cài sẵn Python.", "• Đối với học sinh:")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động (Tình huống tạo động cơ học tập - 10 phút)")
    engine.add_paragraph_body("Tạo phản biện về độ tin cậy của chương trình khi đã thử nhiều bộ test đúng.", "a) Mục tiêu:")
    engine.add_paragraph_body("GV trình bày tình huống (SBT 30.2): 'Bạn An tạo 20 bộ dữ liệu test điểm học sinh từ 5 đến 10, phần mềm chạy đúng cả 20 bộ. An khẳng định phần mềm hết lỗi 100%. Khi đưa vào sử dụng, người dùng nhập điểm 0 hoặc để trống thì phần mềm bị văng ngay lập tức'. GV đặt câu hỏi: 'Chương trình chạy đúng với các bộ test đã tạo thì đã hết lỗi chưa? Tại sao?'.", "b) Nội dung:")
    engine.add_paragraph_body("Ý kiến thảo luận của học sinh chỉ ra rằng 20 bộ test của An chỉ thử các trường hợp thuận lợi (Happy path), chưa thử các trường hợp dữ liệu biên hay dữ liệu bất thường.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV chuẩn hoá: Kiểm thử không chứng minh được chương trình hết lỗi tuyệt đối. Dẫn dắt vào bài mới: 'Bài 30: Kiểm thử và gỡ lỗi chương trình'.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (45 phút)")
    
    engine.add_paragraph_body("1. Mục đích và nguyên lý kiểm thử chương trình:\n"
                              "• Mục đích: Phát hiện lỗi của chương trình và phòng ngừa, ngăn chặn các lỗi phát sinh trong tương lai (SBT 30.1).\n"
                              "• Nguyên lý: Kiểm thử chỉ có thể phát hiện sự tồn tại của lỗi, không thể chứng minh chương trình đúng với mọi dữ liệu (SBT 30.2).\n"
                              "2. Thiết kế bộ dữ liệu kiểm thử (Test cases):\n"
                              "• Bộ test cần sinh ngẫu nhiên và phủ kín các trường hợp vùng biên (SBT 30.5).\n"
                              "• Ví dụ: Với miền x >= 0, vùng biên là x = 0, x lân cận 0 và x rất lớn (SBT 30.6).\n"
                              "3. Các phương pháp kiểm thử và gỡ lỗi (Debugging):\n"
                              "• Phương pháp 1: In các dữ liệu trung gian (Printline) - Chèn print() theo dõi biến biến đổi qua các vòng lặp (SBT 30.8, 30.10).\n"
                              "• Phương pháp 2: Điểm dừng (Breakpoint) trong IDE - Tạm dừng chương trình để quan sát biến trên RAM và chạy từng bước (SBT 30.4). Số điểm dừng là không hạn chế (SBT 30.7).\n"
                              "• Xử lý lỗi ngoại lệ chia cho 0: Luôn bổ sung kiểm tra if mau != 0 trước khi chia (SBT 30.3).\n"
                              "4. Thuật toán chèn sắp xếp khi nhập dữ liệu (SBT 30.9).", "a) Nội dung trọng tâm:")
    engine.add_paragraph_body("Vở ghi kiến thức của học sinh, bảng phân tích các bộ test case, mã nguồn thực hành chèn printline debug.", "b) Sản phẩm:")
    engine.add_paragraph_body("GV trình chiếu slide, trực tiếp thao tác minh hoạ đặt Breakpoint trên phần mềm lập trình; tổ chức cho HS thực hành chèn printline theo dõi thuật toán sắp xếp.", "c) Tổ chức thực hiện:")

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập (25 phút)")
    engine.add_paragraph_body("Áp dụng kỹ thuật printline và kiểm thử biên để hoàn thiện các bài toán từ SBT Tin học 10.", "a) Mục tiêu:")
    engine.add_paragraph_body("HS hoàn thành Phiếu học tập số 1 gồm: trả lời các câu hỏi trắc nghiệm SBT 30.1, 30.3, 30.4, 30.5, 30.6, 30.7, 30.8 và cài đặt chương trình sắp xếp chèn trực tiếp khi nhập dữ liệu (SBT 30.9), chèn lệnh in trung gian bài toán BMI (SBT 30.10).", "b) Nội dung:")
    engine.add_paragraph_body("Các file mã nguồn Python: sap_xep_chen.py, debug_bmi.py chạy chính xác trên máy.", "c) Sản phẩm:")
    engine.add_paragraph_body("HS làm việc cá nhân -> GV quan sát, trợ giúp các bạn còn lúng túng khi gỡ lỗi -> Đánh giá chéo kết quả kiểm thử giữa các bàn.", "d) Tổ chức thực hiện:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng và Mở rộng (10 phút)")
    engine.add_paragraph_body("Thiết kế bộ test case hoàn chỉnh kiểm thử cho một bài toán quản lý lớp học thực tế.", "a) Mục tiêu:")
    engine.add_paragraph_body("Thiết kế bảng test case gồm 5 trường hợp: dữ liệu thông thường, dữ liệu rỗng, dữ liệu biên dưới, dữ liệu biên trên và dữ liệu bất thường; chạy kiểm thử và đưa ra báo cáo kết quả.", "b) Nội dung:")
    engine.add_paragraph_body("Bảng báo cáo kiểm thử và mã nguồn hoàn thiện nộp qua hệ thống.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV giao nhiệm vụ về nhà (SBT 30.1 đến 30.10) và hướng dẫn chuẩn bị Bài 31: 'Thực hành viết chương trình đơn giản'.", "d) Tổ chức thực hiện:")

    # IV. ĐÁNH GIÁ MA TRẬN
    engine.add_section_header("IV", "Hệ thống câu hỏi đánh giá ma trận (Có đáp án)")
    engine.add_paragraph_body("Câu 1. Mục đích chính của kiểm thử chương trình là gì?\nA. Để tự động sửa lỗi chương trình\nB. Để tìm ra lỗi của chương trình\nC. Để tìm ra lỗi và tự động sửa chương trình\nD. Để tìm ra lỗi và phòng ngừa, ngăn chặn các lỗi phát sinh trong tương lai\n➔ Đáp án đúng: D (SBT 30.1).", "•")
    engine.add_paragraph_body("Câu 2. Khi kiểm thử một bài toán với miền dữ liệu đầu vào x >= 0, các giá trị nào thuộc vùng dữ liệu biên?\nA. x = 5\nB. x = 10\nC. x = 0, x ở sát gần 0 hoặc x rất lớn\nD. x = 100\n➔ Đáp án đúng: C (SBT 30.6).", "•")
    engine.add_paragraph_body("Câu 3. Trong các phương pháp sau, phương pháp nào KHÔNG PHẢI là phương pháp kiểm thử gỡ lỗi chương trình?\nA. In các dữ liệu trung gian bằng lệnh print\nB. Sinh các bộ dữ liệu test bao phủ biên\nC. Đặt tên biến và hàm thật dài\nD. Sử dụng điểm dừng (breakpoint)\n➔ Đáp án đúng: C (SBT 30.8).", "•")
    engine.add_paragraph_body("Câu 4. Trong môi trường soạn thảo lập trình (IDE), người lập trình có thể đặt tối đa bao nhiêu điểm dừng Breakpoint?\nA. 1\nB. 5\nC. 10\nD. Không hạn chế số lượng\n➔ Đáp án đúng: D (SBT 30.7).", "•")

    # V. BÀI TẬP SBT CHI TIẾT
    engine.add_section_header("V", "Hệ thống bài tập Sách bài tập (SBT Tin học 10 KNTT - Trang 61-63)")
    engine.add_paragraph_body("Dưới đây là toàn bộ 10 bài tập trong SBT Tin học 10 Kết nối tri thức, kèm phân tích thuật toán và mã nguồn mẫu được chú thích đầy đủ, đối chiếu chính xác với đáp án tác giả SGK (Trang 130-131):")

    sbt_exercises = [
        (
            "Bài 30.1 (Trang 61 - SBT)",
            "Đề bài: Mục đích của kiểm thử chương trình là gì?\n"
            "A. Để tự động sửa lỗi chương trình.\n"
            "B. Để tìm ra lỗi của chương trình.\n"
            "C. Để tìm ra lỗi và tự động sửa chương trình.\n"
            "D. Để tìm ra lỗi và phòng ngừa, ngăn chặn các lỗi phát sinh trong tương lai.",
            "Phân tích giải thuật & Kết quả (Trang 130 SBT):\n"
            "• Kiểm thử là quá trình chạy chương trình nhằm phát hiện lỗi hiện có và đánh giá chất lượng phần mềm, từ đó phòng ngừa rủi ro phát sinh trong tương lai.\n"
            "➔ Đáp án đúng là D."
        ),
        (
            "Bài 30.2 (Trang 61 - SBT)",
            "Đề bài: Để kiểm thử một chương trình bạn An đã tạo ra rất nhiều bộ dữ liệu test. Với tất cả các bộ dữ liệu test chương trình đều chạy đúng. Có thể kết luận chương trình hết lỗi hay chưa?",
            "Phân tích giải thuật & Kết quả (Trang 130 SBT):\n"
            "• Đáp án: Chưa.\n"
            "• Giải thích: Kiểm thử chỉ có chức năng phát hiện lỗi (nếu có) ứng với các bộ dữ liệu test cụ thể, không có chức năng chứng minh chương trình chạy đúng với mọi bộ dữ liệu khả dĩ."
        ),
        (
            "Bài 30.3 (Trang 61 - SBT)",
            "Đề bài: Nếu chương trình chạy bị lỗi với thông báo lỗi là ZeroDivisionError thì đó là lỗi gì và em cần sửa lỗi như thế nào? Chọn phương án đúng nhất:\n"
            "A. Đây là lỗi không thể sửa được.\n"
            "B. Đây là lỗi chia cho 0, em cần xoá lệnh này khỏi chương trình.\n"
            "C. Đây là lỗi chia cho 0, em cần thay thế phép toán khác để không xảy ra lỗi này nữa.\n"
            "D. Đây là lỗi chia cho 0, em cần tìm hiểu nguyên nhân vì sao lại xuất hiện 0 khi chia, có thể bổ sung lệnh kiểm tra trước khi thực hiện phép chia.",
            "Phân tích giải thuật & Kết quả (Trang 130 SBT):\n"
            "• ZeroDivisionError là lỗi ngoại lệ chia cho 0. Cách xử lý chuyên nghiệp là tìm hiểu nguồn gốc giá trị mẫu số và thêm câu lệnh rẽ nhánh if mau != 0 trước khi thực hiện phép chia.\n"
            "➔ Đáp án đúng là D."
        ),
        (
            "Bài 30.4 (Trang 62 - SBT)",
            "Đề bài: Điểm dừng (break point) trong các phần mềm soạn thảo lập trình có ý nghĩa gì?\n"
            "A. Đó là vị trí chương trình chạy tới đó thì kết thúc.\n"
            "B. Đó là vị trí chương trình dừng lại để người lập trình quan sát phát hiện lỗi.\n"
            "C. Đó là vị trí chương trình mỗi khi chạy đến dòng lệnh đó sẽ kêu pip pip.\n"
            "D. Đó là vị trí chương trình tạm dừng, người lập trình sẽ quan sát các biến của chương trình và có thể điều khiển để chương trình tiếp tục chạy.",
            "Phân tích giải thuật & Kết quả (Trang 130 SBT):\n"
            "• Điểm dừng Breakpoint cho phép tạm dừng luồng thực thi, giữ nguyên trạng thái bộ nhớ để người lập trình kiểm tra giá trị biến và điều khiển chạy từng bước.\n"
            "➔ Đáp án đúng là D."
        ),
        (
            "Bài 30.5 (Trang 62 - SBT)",
            "Đề bài: Bộ dữ liệu kiểm thử (test) có những tính chất gì?\n"
            "A. Tính chất phát hiện lỗi của chương trình.\n"
            "B. Cần có càng nhiều càng tốt.\n"
            "C. Cần được sinh ngẫu nhiên và phủ kín các trường hợp biên của dữ liệu đầu vào bài toán.\n"
            "D. Không cần có tính chất gì.",
            "Phân tích giải thuật & Kết quả (Trang 130 SBT):\n"
            "• Một bộ test hiệu quả phải được sinh ngẫu nhiên và quan trọng nhất là bao phủ được các trường hợp biên nhạy cảm của dữ liệu đầu vào.\n"
            "➔ Đáp án đúng là C."
        ),
        (
            "Bài 30.6 (Trang 62 - SBT)",
            "Đề bài: Giả sử đầu vào của dữ liệu bài toán là vùng {x >= 0}. Khi đó dữ liệu ở vùng biên là những dữ liệu nào?\n"
            "A. x = 0.\n"
            "B. x = 1000000.\n"
            "C. x ở gần 0.\n"
            "D. x ở gần 0 hoặc x rất lớn.",
            "Phân tích giải thuật & Kết quả (Trang 130 SBT):\n"
            "• Miền xác định là nửa khoảng [0, +∞). Vùng biên bao gồm điểm biên dưới x = 0, lân cận điểm 0 (cả trong và ngoài miền như 0.001, -0.001) và điểm tiến tới vô cùng (x rất lớn).\n"
            "➔ Đáp án đúng là D."
        ),
        (
            "Bài 30.7 (Trang 62 - SBT)",
            "Đề bài: Phần mềm soạn thảo lập trình có thể tạo bao nhiêu điểm dừng?\n"
            "A. 0.    B. 1.    C. Không hạn chế.    D. 10.",
            "Phân tích giải thuật & Kết quả (Trang 130 SBT):\n"
            "• Trình gỡ lỗi hiện đại cho phép đặt bao nhiêu điểm dừng Breakpoint tuỳ ý.\n"
            "➔ Đáp án đúng là C."
        ),
        (
            "Bài 30.8 (Trang 62 - SBT)",
            "Đề bài: Các phương pháp nào dưới đây được coi là phương pháp kiểm thử chương trình?\n"
            "A. In các dữ liệu trung gian.\n"
            "B. Viết chú thích chi tiết trong chương trình.\n"
            "C. Sinh các bộ dữ liệu test để kiểm tra chương trình.\n"
            "D. Đặt tên biến và hàm có ý nghĩa.\n"
            "E. Tạo điểm dừng để quan sát và phát hiện lỗi chương trình.\n"
            "F. Ghi nhớ các mã lỗi ngoại lệ khi phát sinh.",
            "Phân tích giải thuật & Kết quả (Trang 130 SBT):\n"
            "• Các phương pháp kiểm thử và gỡ lỗi chuẩn mực là: A (In dữ liệu trung gian), C (Sinh bộ dữ liệu test), E (Tạo điểm dừng Breakpoint).\n"
            "➔ Đáp án đúng là: A, C, E."
        ),
        (
            "Bài 30.9 (Trang 62 - SBT)",
            "Đề bài: Viết chương trình nhập số n, sau đó lần lượt nhập n số của dãy. Yêu cầu khi nhập vào các số sẽ được sắp xếp ngay theo thứ tự tăng dần. Viết chương trình sau đó thực hiện các công việc kiểm thử.",
            "Phân tích giải thuật & Mã nguồn (Trang 130 SBT):\n"
            "• Khởi tạo danh sách rỗng A = [].\n"
            "• Mỗi khi nhập một số mới num, duyệt tìm vị trí k đầu tiên thoả mãn A[k] >= num, sau đó gọi A.insert(k, num) để chèn vào danh sách.\n\n"
            "Mã nguồn Python mẫu:\n"
            "A = []\n"
            "n = int(input('Nhập số tự nhiên n: '))\n"
            "for i in range(n):\n"
            "    num = eval(input(f'Nhập số thứ {i+1}: '))\n"
            "    k = 0\n"
            "    while k < len(A) and A[k] < num:\n"
            "        k = k + 1\n"
            "    A.insert(k, num)\n"
            "print('Dãy số đã nhập theo thứ tự tăng dần:', A)"
        ),
        (
            "Bài 30.10 (Trang 63 - SBT)",
            "Đề bài: Chương trình sau yêu cầu nhập danh sách học sinh (tên, cân nặng, chiều cao), tính chỉ số BMI và in danh sách các bạn béo phì. Quan sát chương trình và đưa thêm các lệnh in giá trị trung gian để kiểm soát lỗi chương trình.",
            "Phân tích giải thuật & Mã nguồn (Trang 130-131 SBT):\n"
            "• Chèn các lệnh printline để in giá trị trung gian sau khi nhập từng học sinh và sau khi tính chỉ số BMI của từng bạn:\n\n"
            "Mã nguồn Python mẫu:\n"
            "def bmi(m, h):\n"
            "    return m / (h * h)\n\n"
            "def NhapDL():\n"
            "    DS = []\n"
            "    n = int(input('Nhập số học sinh: '))\n"
            "    for k in range(n):\n"
            "        ten = input(f'Nhập tên học sinh thứ {k+1}: ')\n"
            "        mass = float(input('Nhập cân nặng (kg): '))\n"
            "        h = float(input('Nhập chiều cao (m): '))\n"
            "        print(f'[DEBUG Nhập] {ten}: nặng {mass}kg, cao {h}m')\n"
            "        DS.append([ten, mass, h])\n"
            "    return DS\n\n"
            "# Chương trình chính\n"
            "DS = NhapDL()\n"
            "DSBP = []\n"
            "for k in range(len(DS)):\n"
            "    hs = DS[k]\n"
            "    chi_so = bmi(hs[1], hs[2])\n"
            "    print(f'[DEBUG BMI] {hs[0]}: BMI = {chi_so:.2f}')\n"
            "    if chi_so > 25:\n"
            "        DSBP.append(hs[0])\n\n"
            "print('Danh sách học sinh béo phì trong lớp:')\n"
            "for hs in DSBP:\n"
            "    print(hs)"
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
            "1. Nguyên lý & Mục đích kiểm thử",
            "Chưa hiểu mục đích kiểm thử phần mềm",
            "Nêu được kiểm thử để tìm lỗi",
            "Nắm vững nguyên lý Dijkstra và tầm quan trọng của kiểm thử biên",
            "Phân tích chuyên sâu chiến lược kiểm thử tự động và độ bao phủ mã nguồn"
        ],
        [
            "2. Kỹ thuật gỡ lỗi (Debugging)",
            "Chưa biết cách dùng print hoặc điểm dừng",
            "Biết in giá trị biến ra màn hình",
            "Sử dụng thuần thục kỹ thuật Printline và đặt Breakpoint trong IDE",
            "Làm chủ hoàn hảo công cụ Debugger: Step Over, Step Into, Watch Expressions"
        ],
        [
            "3. Cài đặt bài toán chèn sắp xếp",
            "Chưa viết được vòng lặp chèn",
            "Nhập được dữ liệu nhưng mảng chưa tăng dần",
            "Cài đặt hoàn chỉnh thuật toán chèn bằng A.insert(k, num) (SBT 30.9)",
            "Tối ưu hoá thuật toán và thiết kế bộ test case bao phủ toàn bộ trường hợp biên"
        ]
    ]
    engine.add_comparison_table(rubric_headers, rubric_rows)

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-30-kiem-thu-va-go-loi-chuong-trinh.docx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong tai lieu Word tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai30_document()
