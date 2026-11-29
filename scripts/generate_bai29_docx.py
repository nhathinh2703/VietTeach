# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 29: Nhận biết lỗi chương trình
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm hiện đại và 11 bài tập SBT
được biên soạn, diễn giải thuật toán và kèm mã nguồn Python hoàn chỉnh.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_bai29_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 10 - Bài 29",
        subtitle="Nhận biết lỗi chương trình"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 29",
        lesson_name="Nhận biết lỗi chương trình",
        topic="Chủ đề 5: Giải quyết vấn đề với sự trợ giúp của máy tính (Lập trình Python)",
        duration="02 tiết (90 phút)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Phân loại chính xác 3 nhóm lỗi cơ bản trong lập trình Python: Lỗi cú pháp (SyntaxError), Lỗi ngoại lệ khi thực thi (Exception / Runtime Error) và Lỗi ngữ nghĩa / logic (Semantic / Logic Error).", "•")
    engine.add_paragraph_body("Hiểu rõ cơ chế phát hiện lỗi: Lỗi cú pháp được phát hiện trước khi chạy; Lỗi ngoại lệ làm dừng chương trình ngay lập tức kèm thông báo lỗi; Lỗi logic chương trình vẫn chạy hết nhưng kết quả không đúng.", "•")
    engine.add_paragraph_body("Nhận biết nguyên nhân và đọc hiểu các mã lỗi ngoại lệ kinh điển: TypeError (sai kiểu dữ liệu), NameError (gõ sai hoặc chưa khai báo), IndexError (vượt quá chỉ số), ValueError (sai giá trị chuyển đổi), ZeroDivisionError (chia cho 0).", "•")
    engine.add_paragraph_body("Phân tích được các nguy cơ phát sinh lỗi tiềm ẩn trong các chương trình nhập liệu và cấu trúc rẽ nhánh điều kiện (SBT 29.11).", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa): Đọc hiểu và phân tích cấu trúc thông báo lỗi tiếng Anh (Traceback) của Python để định vị chính xác dòng lệnh gây ra sự cố.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc): Tự sửa chữa các lỗi cú pháp (đặt tên biến, thiếu dấu hai chấm, thụt lề) và khắc phục các lỗi ngoại lệ bằng việc ép kiểu dữ liệu chuẩn xác (dùng int/float/str).", "•")
    engine.add_paragraph_body("Năng lực giải quyết vấn đề: Phát hiện và xử lý lỗi logic trong các thuật toán phức tạp như sắp xếp mảng hay kiểm tra tính chất số học.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự thiết lập các tình huống thử nghiệm biên (ví dụ nhập chữ vào số) để kiểm tra độ bền vững (robustness) của chương trình.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Thái độ tích cực, kiên trì và điềm tĩnh khi gặp lỗi thông báo đỏ từ trình thông dịch.", "•")
    engine.add_paragraph_body("Ý thức lập trình cẩn trọng, kiểm tra kỹ lưỡng các ràng buộc miền giá trị của dữ liệu đầu vào.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Máy tính giáo viên kết nối TV/máy chiếu, bài giảng PowerPoint Bài 29, phần mềm Python 3.10+ (IDLE/VS Code), phiếu học tập số 1 và số 2.", "• Đối với giáo viên:")
    engine.add_paragraph_body("Sách giáo khoa, sách bài tập Tin học 10 Kết nối tri thức; máy tính học sinh cài sẵn Python.", "• Đối với học sinh:")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động (Tình huống tạo động cơ học tập - 10 phút)")
    engine.add_paragraph_body("Tạo mâu thuẫn nhận thức khi chương trình chạy không báo lỗi nhưng kết quả lại sai hoàn toàn.", "a) Mục tiêu:")
    engine.add_paragraph_body("GV trình chiếu đoạn code (SBT 29.6):\n"
                              "n = input('Nhập số n: ')\n"
                              "k = int(input('Nhập số k: '))\n"
                              "print('Kết quả:', n * k)\n"
                              "GV cho HS quan sát: Nhập n = 5, k = 3 thì màn hình in ra '555' thay vì 15. GV hỏi: 'Tại sao chương trình không có chữ báo lỗi màu đỏ nào mà kết quả lại sai? Đây là loại lỗi gì?'.", "b) Nội dung:")
    engine.add_paragraph_body("Các câu trả lời của học sinh chỉ ra việc n đang là chuỗi kí tự nên phép nhân thực hiện nhân bản chuỗi thay vì nhân số học.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV phân tích: Có những lỗi máy tính phát hiện được (cú pháp, ngoại lệ) và có những lỗi máy tính không biết (lỗi logic). Dẫn dắt vào bài mới: 'Bài 29: Nhận biết lỗi chương trình'.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (45 phút)")
    
    engine.add_paragraph_body("1. Ba nhóm lỗi trong lập trình Python:\n"
                              "• Lỗi cú pháp (SyntaxError): Viết sai ngữ pháp của ngôn ngữ (ví dụ tên biến 123ab bắt đầu bằng số - SBT 29.2). Bị phát hiện ngay khi phân tích trước khi chạy.\n"
                              "• Lỗi ngoại lệ (Exceptions / Runtime): Cú pháp hợp lệ nhưng khi chạy gặp tình huống không thể thực thi (SBT 29.3). Chương trình dừng ngay lập tức và in thông báo Traceback.\n"
                              "• Lỗi logic / Ngữ nghĩa (Logic / Semantic): Chương trình chạy hoàn chỉnh đến cuối cùng nhưng kết quả đầu ra sai so với bài toán (SBT 29.6, 29.10).\n"
                              "2. Các mã lỗi ngoại lệ phổ biến:\n"
                              "• TypeError: Thao tác không phù hợp với kiểu dữ liệu (gọi list(12) - SBT 29.1, thiếu tham số khi gọi hàm - SBT 29.7).\n"
                              "• NameError: Dùng biến/hàm chưa định nghĩa (ví dụ gõ nhầm Print thay vì print - SBT 29.5).\n"
                              "• IndexError: Chỉ số vượt quá giới hạn (ví dụ s[10] với len(s)=3 - SBT 29.8; duyệt vượt biên danh sách - SBT 29.4).\n"
                              "• ValueError: Giá trị không hợp lệ để chuyển đổi kiểu (ví dụ int('1.5') - SBT 29.9).\n"
                              "• ZeroDivisionError: Phép chia cho số 0.\n"
                              "3. Phân tích kịch bản sinh lỗi (SBT 29.11).", "a) Nội dung trọng tâm:")
    engine.add_paragraph_body("Vở ghi kiến thức của học sinh, bảng tổng hợp phân loại lỗi và nguyên nhân, kết quả thực hiện các ví dụ code gây lỗi trên máy.", "b) Sản phẩm:")
    engine.add_paragraph_body("GV trình chiếu slide, giải thích ý nghĩa các từ khoá trong thông báo Traceback; hướng dẫn HS đọc từ dòng cuối cùng của thông báo lỗi để biết ngay tên lỗi và nguyên nhân.", "c) Tổ chức thực hiện:")

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập (25 phút)")
    engine.add_paragraph_body("Nhận diện chính xác tên lỗi và loại lỗi trong các đoạn mã từ SBT Tin học 10.", "a) Mục tiêu:")
    engine.add_paragraph_body("HS hoàn thành Phiếu học tập số 1 gồm các bài tập: xác định loại lỗi SBT 29.1 (TypeError), 29.2 (SyntaxError), 29.4 (IndexError), 29.5 (NameError), 29.6 (Logic), 29.7 (TypeError), 29.8 (IndexError), 29.9 (ValueError), 29.10 (Logic).", "b) Nội dung:")
    engine.add_paragraph_body("Phiếu trả lời đã điền đầy đủ và kết quả chạy thử nghiệm các đoạn mã trên Python IDLE.", "c) Sản phẩm:")
    engine.add_paragraph_body("HS làm việc cá nhân hoặc nhóm đôi -> GV quan sát, trợ giúp học sinh còn lúng túng khi đọc thông báo tiếng Anh -> Tổ chức đối chiếu kết quả.", "d) Tổ chức thực hiện:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng và Mở rộng (10 phút)")
    engine.add_paragraph_body("Tự chẩn đoán và viết lại chương trình hoàn thiện xử lý lỗi nhập liệu và kiểm tra số nguyên tố (SBT 29.11).", "a) Mục tiêu:")
    engine.add_paragraph_body("Viết chương trình nhập số n, kiểm tra tính hợp lệ và phân loại chính xác: Số nguyên tố, Hợp số, hoặc Số đặc biệt (0, 1 và các số âm), không để xảy ra lỗi logic.", "b) Nội dung:")
    engine.add_paragraph_body("File mã nguồn hoan_thien_nguyen_to.py nộp qua hệ thống.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV giao nhiệm vụ về nhà (SBT 29.1 đến 29.11) và hướng dẫn chuẩn bị Bài 30: 'Kiểm thử và gỡ lỗi chương trình'.", "d) Tổ chức thực hiện:")

    # IV. ĐÁNH GIÁ MA TRẬN
    engine.add_section_header("IV", "Hệ thống câu hỏi đánh giá ma trận (Có đáp án)")
    engine.add_paragraph_body("Câu 1. Lệnh sau có lỗi không? Nếu có thì thuộc loại lỗi nào: 123ab = [1, 2, 3]\nA. Lỗi cú pháp (SyntaxError)\nB. Lỗi ngoại lệ (TypeError)\nC. Lỗi logic\nD. Không có lỗi\n➔ Đáp án đúng: A (SBT 29.2 - Tên biến bắt đầu bằng số vi phạm cú pháp).", "•")
    engine.add_paragraph_body("Câu 2. Cho s = 'abc'. Lệnh gọi s[10] sẽ phát sinh mã lỗi ngoại lệ nào?\nA. SyntaxError\nB. NameError\nC. TypeError\nD. IndexError\n➔ Đáp án đúng: D (SBT 29.8 - Chỉ số 10 vượt quá độ dài chuỗi).", "•")
    engine.add_paragraph_body("Câu 3. Khi nhập giá trị 1.5 vào câu lệnh n = int(input()), chương trình sẽ dừng lại và báo lỗi gì?\nA. SyntaxError\nB. ValueError\nC. TypeError\nD. ZeroDivisionError\n➔ Đáp án đúng: B (SBT 29.9 - int() không ép được chuỗi chứa dấu chấm thập phân).", "•")
    engine.add_paragraph_body("Câu 4. Điểm khác biệt cơ bản nhất giữa lỗi ngoại lệ và lỗi logic là gì?\nA. Lỗi ngoại lệ làm chương trình dừng lại ngay lập tức, còn lỗi logic chương trình vẫn chạy hết nhưng kết quả sai\nB. Lỗi ngoại lệ do người dùng, lỗi logic do máy tính\nC. Lỗi logic luôn có chữ màu đỏ thông báo\nD. Không có điểm khác biệt\n➔ Đáp án đúng: A.", "•")

    # V. BÀI TẬP SBT CHI TIẾT
    engine.add_section_header("V", "Hệ thống bài tập Sách bài tập (SBT Tin học 10 KNTT - Trang 59-61)")
    engine.add_paragraph_body("Dưới đây là toàn bộ 11 bài tập trong SBT Tin học 10 Kết nối tri thức, kèm phân tích thuật toán và mã nguồn mẫu được chú thích đầy đủ, đối chiếu chính xác với đáp án tác giả SGK (Trang 129-130):")

    sbt_exercises = [
        (
            "Bài 29.1 (Trang 59 - SBT)",
            "Đề bài: Xác định loại lỗi của câu lệnh sau: >>> A = list(12)\nA. Lỗi cú pháp.\nB. Lỗi ngoại lệ.\nC. Lỗi khác.\nD. Không có lỗi.",
            "Phân tích giải thuật & Kết quả (Trang 129 SBT):\n"
            "• Hàm list() trong Python yêu cầu đối số truyền vào phải là một đối tượng có thể lặp (iterable) như xâu, danh sách, tuple, range...\n"
            "• Số nguyên 12 là kiểu int (không lặp được). Do đó khi thực thi, Python sẽ phát sinh lỗi ngoại lệ: TypeError: 'int' object is not iterable.\n"
            "➔ Đáp án đúng là B (Lỗi ngoại lệ)."
        ),
        (
            "Bài 29.2 (Trang 60 - SBT)",
            "Đề bài: Lệnh sau có lỗi không? Nếu có thì lỗi thuộc loại nào?\n"
            "123ab = {1, 2, 3}\n"
            "print(123ab)\n"
            "A. Lỗi cú pháp.\nB. Lỗi ngoại lệ.\nC. Lỗi khác.\nD. Không có lỗi.",
            "Phân tích giải thuật & Kết quả (Trang 129 SBT):\n"
            "• Quy tắc đặt tên định danh (tên biến) trong Python: bắt đầu bằng chữ cái hoặc dấu gạch dưới _, không bao giờ được bắt đầu bằng chữ số.\n"
            "• Chuỗi '123ab' bắt đầu bằng chữ số nên trình thông dịch báo lỗi cú pháp ngay khi phân tích: SyntaxError: invalid decimal literal.\n"
            "➔ Đáp án đúng là A (Lỗi cú pháp)."
        ),
        (
            "Bài 29.3 (Trang 60 - SBT)",
            "Đề bài: Lỗi ngoại lệ trong Python là lỗi gì?\n"
            "A. Lỗi khi viết một câu lệnh sai cú pháp của ngôn ngữ lập trình.\n"
            "B. Lỗi khi truy cập một biến chưa được khai báo.\n"
            "C. Lỗi khi không thể thực hiện một lệnh nào đó của chương trình.\n"
            "D. Lỗi khi chương trình biên dịch sang tệp exe.",
            "Phân tích giải thuật & Kết quả (Trang 129 SBT):\n"
            "• Lỗi ngoại lệ (Exception / Runtime Error) là các lỗi phát sinh trong quá trình chương trình đang chạy: câu lệnh viết đúng cú pháp nhưng khi thực thi thì gặp tình huống không thể thực hiện được (như chia cho 0, chỉ số vượt biên, ép kiểu không tương thích...).\n"
            "➔ Đáp án đúng là C."
        ),
        (
            "Bài 29.4 (Trang 60 - SBT)",
            "Đề bài: Chương trình sau có lỗi không? Nếu có thì lỗi thuộc loại nào?\n"
            "A = [1, 2, 3]\n"
            "for i in range(4):\n"
            "    print(A[i])",
            "Phân tích giải thuật & Kết quả (Trang 129 SBT):\n"
            "• Có lỗi. Đó là lỗi ngoại lệ.\n"
            "• Phân tích: Danh sách A gồm 3 phần tử có các chỉ số hợp lệ là 0, 1, 2 (len(A) = 3). Vòng lặp range(4) duyệt i nhận các giá trị 0, 1, 2, 3. Khi i = 3, lệnh truy cập A[3] sẽ làm phát sinh ngoại lệ: IndexError: list index out of range."
        ),
        (
            "Bài 29.5 (Trang 60 - SBT)",
            "Đề bài: Chương trình sau có lỗi không? Nếu có thì lỗi thuộc loại nào?\n"
            "n = 10\n"
            "for i in range(n):\n"
            "    Print(i, end = ' ')",
            "Phân tích giải thuật & Kết quả (Trang 129 SBT):\n"
            "• Có lỗi. Đó là lỗi ngoại lệ.\n"
            "• Phân tích: Python phân biệt chữ hoa và chữ thường. Tên hàm in chuẩn là print (viết thường). Ở đây gõ 'Print' (chữ P viết hoa) dẫn đến Python hiểu nhầm là một biến/hàm tự tạo chưa từng được định nghĩa, gây ra lỗi ngoại lệ: NameError: name 'Print' is not defined."
        ),
        (
            "Bài 29.6 (Trang 60 - SBT)",
            "Đề bài: Đoạn chương trình sau có lỗi không? Nếu có thì lỗi thuộc loại nào?\n"
            "n = input('Nhập số tự nhiên n: ')\n"
            "k = int(input('Nhập số lần cần nhân lên: '))\n"
            "print('Kết quả là:', n * k)",
            "Phân tích giải thuật & Kết quả (Trang 129 SBT):\n"
            "• Có lỗi. Lỗi này thuộc loại ngữ nghĩa (logic), không thuộc lỗi ngoại lệ hay lỗi cú pháp.\n"
            "• Phân tích: Lệnh input() trả về chuỗi str. Khi lấy chuỗi n nhân với số nguyên k, Python sẽ thực hiện phép lặp lại xâu (nhân bản xâu) thay vì nhân toán học. Chương trình chạy bình thường từ đầu đến cuối nhưng kết quả hiển thị sai logic bài toán."
        ),
        (
            "Bài 29.7 (Trang 60 - SBT)",
            "Đề bài: Trong lời gọi hàm, nếu các đối số được truyền vào hàm bị thiếu thì lỗi ngoại lệ phát sinh thuộc loại nào dưới đây?\n"
            "A. SyntaxError.\nB. NameError.\nC. TypeError.\nD. Không phát sinh lỗi ngoại lệ.",
            "Phân tích giải thuật & Kết quả (Trang 129 SBT):\n"
            "• Khi hàm yêu cầu n tham số theo vị trí mà ta truyền thiếu (hoặc thừa) đối số, Python sẽ phát sinh lỗi ngoại lệ kiểu: TypeError: function missing required positional argument.\n"
            "➔ Đáp án đúng là C."
        ),
        (
            "Bài 29.8 (Trang 60 - SBT)",
            "Đề bài: Các lệnh sau sẽ phát sinh lỗi ngoại lệ nào?\n"
            ">>> s = 'abc'\n"
            ">>> s[10]\n"
            "A. SyntaxError.    B. NameError.    C. TypeError.    D. IndexError.",
            "Phân tích giải thuật & Kết quả (Trang 129 SBT):\n"
            "• Chuỗi s có chỉ số tối đa là 2. Chỉ số 10 vượt quá độ dài của chuỗi, phát sinh lỗi ngoại lệ: IndexError: string index out of range.\n"
            "➔ Đáp án đúng là D."
        ),
        (
            "Bài 29.9 (Trang 60-61 - SBT)",
            "Đề bài: Giả sử chương trình có lệnh nhập: n = int(input('Nhập số nguyên n: ')). Khi chúng ta nhập 1.5 thì chương trình có lỗi ngoại lệ không? Đó là lỗi ngoại lệ nào?\n"
            "A. SyntaxError.    B. ValueError.    C. TypeError.    D. IndexError.",
            "Phân tích giải thuật & Kết quả (Trang 130 SBT):\n"
            "• Hàm int() yêu cầu chuỗi truyền vào phải đại diện cho một số nguyên (hệ 10). Chuỗi '1.5' chứa dấu chấm thập phân nên int() không thể ép kiểu, phát sinh lỗi: ValueError: invalid literal for int() with base 10: '1.5'.\n"
            "➔ Đáp án đúng là B."
        ),
        (
            "Bài 29.10 (Trang 61 - SBT)",
            "Đề bài: Bài toán yêu cầu sắp xếp dãy số ban đầu thành dãy tăng dần. Dãy ban đầu là [3, 1, 8, 10, 5]. Kết quả thu được dãy [1, 3, 8, 5, 10]. Chương trình có lỗi không? Nếu có thì lỗi đó thuộc loại gì?",
            "Phân tích giải thuật & Kết quả (Trang 130 SBT):\n"
            "• Có lỗi. Đây là lỗi loại 3, tức là lỗi ngữ nghĩa / logic bên trong chương trình, không phải lỗi ngoại lệ.\n"
            "• Phân tích: Trong kết quả [1, 3, 8, 5, 10], số 8 đứng trước số 5, vi phạm tính tăng dần của dãy số. Thuật toán sắp xếp đã cài đặt sai logic dù code chạy không bị dừng hay báo lỗi."
        ),
        (
            "Bài 29.11 (Trang 61 - SBT)",
            "Đề bài: Các lệnh sau khi thực hiện có thể sinh lỗi không? Nếu có thì lỗi có thể là gì?\n"
            "1. n = int(input('Nhập số nguyên n: '))\n"
            "2. if prime(n):\n"
            "3.     print(n, 'là số nguyên tố')\n"
            "4. else:\n"
            "5.     print(n, 'là hợp số')",
            "Phân tích giải thuật & Kết quả (Trang 130 SBT):\n"
            "• Lệnh 1 có thể phát sinh lỗi ngoại lệ ValueError khi người dùng nhập dữ liệu chưa chính xác (nhập chữ cái hoặc số thực có dấu chấm).\n"
            "• Lệnh 2 (hoặc 3) có thể phát sinh lỗi ngoại lệ NameError nếu hàm prime() chưa được định nghĩa trước đó.\n"
            "• Kết quả của chương trình có thể sai nếu hàm prime() không được viết chính xác, hoặc khi nhập n <= 1 chương trình in ra n 'là hợp số' (trong khi 0, 1 và số âm không phải là hợp số). Khi đó chương trình có lỗi lôgic bên trong."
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
            "1. Phân loại lỗi chương trình",
            "Chưa phân biệt được lỗi cú pháp, ngoại lệ và logic",
            "Nhận diện được lỗi cú pháp cơ bản",
            "Phân biệt rành mạch 3 nhóm lỗi: cú pháp, ngoại lệ và ngữ nghĩa",
            "Phân tích sâu sắc bản chất cơ chế thông dịch và nguồn gốc từng loại lỗi"
        ],
        [
            "2. Đọc hiểu mã lỗi ngoại lệ",
            "Không đọc được thông báo Traceback, hoang mang khi thấy chữ đỏ",
            "Nhận biết được 1-2 lỗi cơ bản (ZeroDivisionError)",
            "Đọc hiểu chính xác: TypeError, NameError, IndexError, ValueError",
            "Định vị tức thì dòng lệnh gây lỗi qua Traceback và sửa lỗi chuẩn xác"
        ],
        [
            "3. Phát hiện lỗi logic & Kiểm thử",
            "Không nhận ra chương trình chạy ra kết quả sai",
            "Nhận biết được lỗi nhân chuỗi (SBT 29.6)",
            "Chẩn đoán đúng lỗi thuật toán sắp xếp (SBT 29.10) và lỗi biên prime (SBT 29.11)",
            "Chủ động thiết kế kịch bản thử nghiệm biên để phòng ngừa lỗi logic toàn diện"
        ]
    ]
    engine.add_comparison_table(rubric_headers, rubric_rows)

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-29-nhan-biet-loi-chuong-trinh.docx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong tai lieu Word tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai29_document()
