# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 20: Câu lệnh lặp for
Chuẩn Công văn 5512/BGDĐT kết hợp cẩm nang sư phạm và toàn bộ 12 bài tập SBT có đáp án của tác giả.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_bai20_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 10 - Bài 20",
        subtitle="Câu lệnh lặp for"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 20",
        lesson_name="Câu lệnh lặp for",
        topic="Chủ đề 5: Giải quyết vấn đề với sự trợ giúp của máy tính (Lập trình Python)",
        duration="02 tiết (90 phút)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Học sinh hiểu được cấu trúc lặp với số lần biết trước trong giải thuật và lập trình.", "•")
    engine.add_paragraph_body("Nắm vững cú pháp và cơ chế sinh dãy số của hàm range(n) (từ 0 đến n-1) và range(m, n) (từ m đến n-1).", "•")
    engine.add_paragraph_body("Hiểu rõ cú pháp câu lệnh lặp for, vai trò của biến chạy (loop variable) và quy tắc thụt lề (Indentation - 4 dấu cách) trong khối lệnh lặp.", "•")
    engine.add_paragraph_body("Thành thạo kỹ thuật sử dụng biến tích lũy để tính tổng, tích, đếm số lượng thỏa mãn điều kiện.", "•")
    engine.add_paragraph_body("Vận dụng cấu trúc lặp for kết hợp câu lệnh rẽ nhánh if hoặc lồng nhau 2 vòng for để giải các bài toán vét cạn kinh điển.", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa): Nhận biết đúng số lần lặp của vòng for, xác định đúng các giá trị mà biến chạy nhận trong quá trình lặp.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc): Viết được chương trình giải quyết các bài toán lặp thực tế: tính tổng dãy số, tính điểm trung bình học tập có trọng số, tìm ước số của số nguyên.", "•")
    engine.add_paragraph_body("Năng lực giải quyết vấn đề và sáng tạo: Lập trình giải các bài toán dân gian như 'Vừa gà vừa chó' (36 con, 100 chân) và 'Trăm trâu trăm cỏ' bằng phương pháp duyệt vét cạn.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự kiểm chứng các giá trị biên của hàm range(), phân biệt sự khác nhau giữa đặt lệnh trong và ngoài khối lệnh lặp.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Tư duy tự động hóa, ý thức sử dụng máy tính để giảm bớt các công việc lặp đi lặp lại tốn thời gian của con người.", "•")
    engine.add_paragraph_body("Tính kiên nhẫn, cẩn trọng khi xác định cận trên của range() để không bị thiếu sót phần tử cuối cùng.", "•")
    engine.add_paragraph_body("Tinh thần say mê khám phá các ứng dụng của tin học trong việc giải quyết các câu đố dân gian truyền thống.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Máy tính giáo viên kết nối TV/máy chiếu, bài giảng PowerPoint 16:9 Bài 20, phần mềm Python 3.10+ (IDLE), phiếu học tập số 1 và 2.", "• Đối với giáo viên:")
    engine.add_paragraph_body("Sách giáo khoa Tin học 10 và Sách bài tập Tin học 10 (Bộ sách Kết nối tri thức với cuộc sống); vở ghi bài; phòng máy tính đã cài đặt Python 3.x.", "• Đối với học sinh:")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học (Chuẩn công văn 5512)")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động - Sự cần thiết của cấu trúc lặp (10 phút)")
    engine.add_paragraph_body("Gợi mở nhu cầu tự động hóa các thao tác lặp lại; giúp học sinh nhận thấy viết lệnh thủ công nhiều lần là không khả thi.", "a) Mục tiêu:")
    engine.add_paragraph_body("Giáo viên đưa tình huống: 'Để in ra màn hình 100 dòng chữ Xin chào hoặc in bảng cửu chương nhân 7, ta có nên gõ 100 dòng lệnh print() không? Làm thế nào để máy tính tự động lặp lại công việc đó chỉ với 2 dòng lệnh?'.", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh nêu ý tưởng cần có câu lệnh ra lệnh cho máy tính thực hiện lặp (vòng lặp for).", "c) Sản phẩm:")
    engine.add_paragraph_body("GV dẫn dắt vào bài mới: Bài 20 - Câu lệnh lặp for.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (50 phút)")
    
    engine.add_paragraph_body("2.1. Hàm sinh dãy số range() trong Python", "► Hoạt động con:")
    engine.add_paragraph_body("Hàm range() được dùng để tạo một dãy số nguyên liên tiếp xác định vùng lặp cho lệnh for.")
    
    headers_range = ["Cú pháp hàm", "Dãy số sinh ra", "Ví dụ cụ thể", "Dãy kết quả nhận được"]
    rows_range = [
        ["range(n)", "Dãy số từ 0 đến n - 1 (gồm n số)", "range(5)", "0, 1, 2, 3, 4"],
        ["range(m, n)", "Dãy số từ m đến n - 1 (với m < n)", "range(1, 11)", "1, 2, 3, 4, 5, 6, 7, 8, 9, 10"],
        ["range(m, n)", "Dãy số có số âm", "range(-2, 9)", "-2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8"]
    ]
    engine.add_comparison_table(headers_range, rows_range)

    engine.add_paragraph_body("2.2. Cú pháp và cơ chế hoạt động của câu lệnh for", "► Hoạt động con:")
    engine.add_paragraph_body("Cú pháp: for <biến chạy> in range(m, n): \\n    <khối lệnh>")
    engine.add_code_block(
        "# In bảng cửu chương 5:\n"
        "for i in range(1, 11):\n"
        "    print('5 x', i, '=', 5 * i)",
        caption="Minh họa cú pháp câu lệnh lặp for:"
    )

    engine.add_paragraph_body("2.3. Kỹ thuật sử dụng biến tích lũy (Tính tổng, tính tích)", "► Hoạt động con:")
    engine.add_paragraph_body("Quy trình 3 bước chuẩn mực:\n• Bước 1: Khởi tạo biến tích lũy ngoài vòng lặp (S = 0 hoặc P = 1).\n• Bước 2: Trong vòng lặp, cập nhật giá trị biến tích lũy (S = S + ... hoặc S += ...).\n• Bước 3: In kết quả ngoài vòng lặp (không thụt lề).")
    engine.add_code_block(
        "# Tính tổng S = 1 + 2 + ... + n\n"
        "n = int(input('Nhập n: '))\n"
        "S = 0\n"
        "for i in range(1, n + 1):\n"
        "    S = S + i\n"
        "print('Tổng S =', S)",
        caption="Minh họa kỹ thuật biến tích lũy:"
    )

    engine.add_callout_box(
        "LƯU Ý SƯ PHẠM VÀ CÁC BẪY LẬP TRÌNH BẮT BUỘC KHẮC SÂU",
        "1. Lỗi thiếu phần tử cuối: Hàm range(1, n) chỉ sinh tới n - 1. Nếu muốn tính tổng từ 1 đến n, bắt buộc phải viết range(1, n + 1).\n"
        "2. Lỗi vị trí đặt lệnh in print(S): Nếu thụt lề lệnh print(S) vào trong thân vòng for, máy tính sẽ in ra kết quả từng bước trung gian n lần thay vì in kết quả tổng kết cuối cùng 1 lần.\n"
        "3. Kết hợp for và if: Câu lệnh if đặt trong vòng for giúp lọc các số thỏa mãn tính chất (ví dụ i % 2 == 0 lọc số chẵn, n % i == 0 lọc ước số)."
    )

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập thực hành tại phòng máy (15 phút)")
    engine.add_paragraph_body("Nhiệm vụ 1 (SBT 20.4): Viết chương trình tính tổng điều hòa S = 1 + 1/2 + 1/3 + ... + 1/n.\nNhiệm vụ 2 (SBT 20.6): Tính tổng các số chẵn và số lẻ không vượt quá n.\nNhiệm vụ 3 (SBT 20.9): Giải bài toán dân gian Vừa gà vừa chó (36 con, 100 chân).", "• Nội dung:")
    engine.add_paragraph_body("Học sinh hoàn thành các chương trình trên máy tính, chạy thử và kiểm chứng kết quả.", "• Sản phẩm:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng kiến thức vào bài toán thực tiễn và dân gian (10 phút)")
    engine.add_paragraph_body("Lập trình giải bài toán Trăm trâu trăm cỏ bằng 2 vòng for lồng nhau (SBT 20.10).\nLập trình tính điểm trung bình năm học có trọng số hệ số (SBT 20.8).", "• Nhiệm vụ:")

    # Hoạt động 5: Dặn dò
    engine.add_subsection_header("Hoạt động 5:", "Tổng kết và Dặn dò (5 phút)")
    engine.add_paragraph_body("Ghi nhớ cơ chế sinh số của range(), quy tắc thụt lề trong for và kỹ thuật biến tích lũy.", "•")
    engine.add_paragraph_body("Làm đầy đủ 12 bài tập trong Sách bài tập Tin học 10 (trang 41-43).", "•")

    # IV. ĐÁNH GIÁ MA TRẬN
    engine.add_section_header("IV", "Hệ thống câu hỏi đánh giá ma trận (Có đáp án)")
    engine.add_paragraph_body("Câu 1. Lệnh range(2, 7) sinh ra dãy các số nguyên nào?\n    A. 2, 3, 4, 5, 6, 7    B. 2, 3, 4, 5, 6\n    C. 3, 4, 5, 6, 7       D. 0, 1, 2, 3, 4, 5, 6\n➔ Đáp án: B. 2, 3, 4, 5, 6 (bắt đầu từ 2, dừng trước 7).", italic=True)
    engine.add_paragraph_body("Câu 2. Để tính tổng S = 1 + 2 + ... + 100, ta dùng hàm range nào sau đây?\n    A. range(100)    B. range(1, 100)    C. range(1, 101)    D. range(0, 100)\n➔ Đáp án: C. range(1, 101).", italic=True)
    engine.add_paragraph_body("Câu 3. Vòng lặp: for i in range(5): print(i) sẽ in ra màn hình các giá trị nào?\n    A. 1, 2, 3, 4, 5    B. 0, 1, 2, 3, 4    C. 0, 1, 2, 3, 4, 5    D. 5 số 5\n➔ Đáp án: B. 0, 1, 2, 3, 4.", italic=True)

    # V. TOÀN BỘ BÀI TẬP TRONG SÁCH BÀI TẬP (SBT) KÈM ĐÁP ÁN CỦA TÁC GIẢ
    engine.add_section_header("V", "Toàn bộ bài tập Sách bài tập (SBT Tin học 10 KNTT) kèm Đáp án tác giả")
    engine.add_paragraph_body("Dưới đây là đầy đủ 12 bài tập trong Sách bài tập Tin học 10 (Chủ đề 5 - Bài 20, trang 41-43) và phần Đáp án / Hướng dẫn giải chuẩn của tác giả viết sách (trang 109 - 114):")

    sbt_data = [
        ("Bài 20.1 (Viết câu lệnh range cho các dãy số - SBT Trang 42)",
         "Hãy viết câu lệnh range cho kết quả là các dãy số sau:\n"
         "a) 0, 1, 2, 3, ..., 11.\n"
         "b) -2, -1, 0, 1, 2, ..., 8.\n"
         "c) 5, 6, 7, ..., 20.",
         "Đáp án của tác giả (Trang 109):\n"
         "20.1.\n"
         "a) range(12) (hoặc range(0, 12)).\n"
         "b) range(-2, 9).\n"
         "c) range(5, 21)."),

        ("Bài 20.2 (Kết quả thực hiện câu lệnh for - SBT Trang 42)",
         "Kết quả thực hiện câu lệnh for dưới đây là gì?\n"
         "for i in range(10):\n"
         "    print(i*i)",
         "Đáp án của tác giả (Trang 109):\n"
         "20.2. Dãy 0, 1, 4, 9,..., 81 (bình phương các số 0, 1, 2,..., 9)."),

        ("Bài 20.3 (Đoạn chương trình tính tổng bình phương - SBT Trang 42)",
         "Cho đoạn chương trình sau:\n"
         "sum=0\n"
         "for i in range(1,11):\n"
         "    sum=sum+i*i\n"
         "print(sum)\n"
         "a) Kết quả thực hiện các câu lệnh trên là gì?\n"
         "b) Nếu thay câu lệnh for i in range(1,11) bằng câu lệnh for i in range(11) thì kết quả thu được có thay đổi không? Vì sao?",
         "Đáp án của tác giả (Trang 109-110):\n"
         "20.3.\n"
         "a) Giá trị trong sum là tổng các bình phương của 1, 2, 3,..., 10 (= 385).\n"
         "b) Kết quả không thay đổi. Vì giá trị i khi đó sẽ bắt đầu từ 0, tổng các bình phương của các số 0, 1, 2,..., 10 vẫn chính là tổng các bình phương của các số 1, 2,..., 10."),

        ("Bài 20.4 (Tính tổng điều hòa S = 1 + 1/2 + ... + 1/n - SBT Trang 42)",
         "Viết chương trình nhập vào từ bàn phím số tự nhiên n và tính tổng: S = 1 + 1/2 + 1/3 + ... + 1/n.",
         "Đáp án của tác giả (Trang 110):\n"
         "20.4. Chương trình có thể viết như sau:\n"
         "S = 0\n"
         "n = int(input(\"Nhập số tự nhiên n: \"))\n"
         "for i in range(1, n + 1):\n"
         "    S = S + 1/i\n"
         "print(\"Tổng nghịch đảo các số từ 1 tới \", n, \" là: \", S)"),

        ("Bài 20.5 (Tính tổng tích liên tiếp S = 1x2 + 2x3 + ... - SBT Trang 42)",
         "Viết chương trình nhập vào từ bàn phím số tự nhiên n và tính tổng: S = 1*2 + 2*3 + 3*4 + ... + (n - 1)*n.",
         "Đáp án của tác giả (Trang 110):\n"
         "20.5. Chương trình có thể viết như sau:\n"
         "S = 0\n"
         "n = int(input(\"Nhập số tự nhiên n: \"))\n"
         "for i in range(2, n + 1):\n"
         "    S = S + (i - 1)*i\n"
         "print(\"Với n = \", n, \", tổng cần tìm là: \", S)"),

        ("Bài 20.6 (Tính tổng số chẵn và số lẻ không vượt quá n - SBT Trang 42)",
         "Viết chương trình tính tổng các số tự nhiên chẵn và tổng các số tự nhiên lẻ không vượt quá n (n là một số tự nhiên được nhập vào từ bàn phím).",
         "Đáp án của tác giả (Trang 110):\n"
         "20.6. Chương trình có thể viết như sau:\n"
         "#Tổng các số lẻ và tổng các số chẵn không lớn hơn n\n"
         "tong_sole = 0\n"
         "tong_sochan = 0\n"
         "n = int(input(\"Nhập số tự nhiên n:\"))\n"
         "for i in range(1, n + 1):\n"
         "    if i%2==0:    # i là số chẵn: thêm i vào tong_sochan\n"
         "        tong_sochan = tong_sochan + i\n"
         "    else:         # i là số lẻ: thêm i vào tong_sole\n"
         "        tong_sole = tong_sole + i\n"
         "print(\"Tổng các số chẵn và các số lẻ không lớn hơn\", n, \"tương ứng là\", tong_sochan, \"và\", tong_sole)"),

        ("Bài 20.7 (Tính tổng và tích các ước số thực sự của n - SBT Trang 42)",
         "Viết chương trình nhập số tự nhiên n từ bàn phím rồi tính tổng và tích các ước số thực sự của n (số k là ước số thực sự của n nếu n%k = 0, k < n).",
         "Đáp án của tác giả (Trang 110-111):\n"
         "20.7. Có thể thấy rằng các ước số thật sự của n không vượt quá giá trị n//2. Chương trình có thể viết như sau:\n"
         "#Tổng và tích các ước số thật sự của n\n"
         "tong_uocso = 0\n"
         "tich_uocso = 1\n"
         "n = int(input(\"Nhập số tự nhiên n: \"))\n"
         "k = n//2 + 1\n"
         "for i in range(1, k):\n"
         "    if n%i == 0:    # i là ước số của n\n"
         "        tong_uocso = tong_uocso + i\n"
         "        tich_uocso = tich_uocso * i\n"
         "print(\"Tổng và tích các ước số thực sự của\", n, \"tương ứng là\", tong_uocso, \"và\", tich_uocso)"),

        ("Bài 20.8 (Tính điểm tổng kết trung bình môn học - SBT Trang 42)",
         "Điểm tổng kết trung bình năm học được tính: (diem1*heso1 + diem2*heso2 + ... + diemk*hesok)/(heso1 + heso2 + ... + hesok). Viết chương trình tính điểm trung bình của em, trong đó số môn học k, điểm số từng môn và hệ số tương ứng được nhập từ bàn phím.\nCâu hỏi mở rộng: Có thể thay câu lệnh:\ndiem = float(input(\"Điểm môn thứ \"+str(i)+\": \"))\nbằng câu lệnh:\ndiem = float(input(\"Điểm môn thứ \", i , \": \")) được không?",
         "Đáp án của tác giả (Trang 111):\n"
         "20.8. Chương trình có thể viết như sau:\n"
         "tong_diem = 0\n"
         "tong_heso = 0\n"
         "n = int(input(\"Nhập số môn học: \"))\n"
         "for i in range(1, n + 1):\n"
         "    diem = float(input(\"Điểm môn thứ \" + str(i) + \": \"))\n"
         "    heso = float(input(\"Hệ số môn thứ \" + str(i) + \": \"))\n"
         "    tong_diem = tong_diem + diem*heso\n"
         "    tong_heso = tong_heso + heso\n"
         "print(\"Điểm trung bình cả năm học của em là:\", tong_diem/tong_heso)\n"
         "Câu hỏi mở rộng: Không thể thay thế được vì hàm input() chỉ nhận tối đa 1 đối số xâu (không giống print nhận nhiều đối số)."),

        ("Bài 20.9 (Giải bài toán dân gian Vừa gà vừa chó - SBT Trang 43)",
         "Viết chương trình giải bài toán dân gian:\n'Vừa gà vừa chó\nBó lại cho tròn\nBa mươi sáu (36) con\nMột trăm (100) chân chẵn\nHỏi có mấy gà, mấy chó?'.",
         "Đáp án của tác giả (Trang 111):\n"
         "20.9. Nếu kí hiệu k là số con gà thì số con chó sẽ là 36 - k và tổng số chân sẽ là so_chan = k*2 + (36 - k)*4. Rõ ràng k <= 36. Như vậy, ta chỉ việc cho k nhận các giá trị lần lượt từ 0 tới 36 và kiểm tra nếu so_chan = 100 thì k và 36 - k chính là số gà và số chó cần tìm. Chương trình có thể viết như sau:\n"
         "print(\"GIẢI BÀI TOÁN GÀ VÀ CHÓ\")\n"
         "for k in range(37):\n"
         "    if ((k * 2 + (36 - k) * 4) == 100):\n"
         "        print(\"Số gà là: \", k)\n"
         "        print(\"Số chó là: \", 36 - k)"),

        ("Bài 20.10 (Lập trình giải bài toán Trăm trâu trăm cỏ - SBT Trang 43)",
         "Lập trình giải bài toán dân gian TRĂM TRÂU TRĂM CỎ:\n'Trâu đứng ăn năm\nTrâu nằm ăn ba\nLụ khụ trâu già\nBa con một bó\nTrăm con ăn cỏ\nTrăm bó no nê.\nHỏi có bao nhiêu trâu đứng, trâu nằm, trâu già?'.",
         "Đáp án của tác giả (Trang 111-112):\n"
         "20.10. Bài toán có thể phát biểu lại như sau: Có một trăm con trâu ăn hết một trăm bó cỏ. Mỗi con trâu đứng ăn được 5 bó. Mỗi con trâu nằm ăn được 3 bó. Ba con trâu già ăn cùng nhau hết 1 bó. Hỏi có bao nhiêu con trâu đứng, bao nhiêu con trâu nằm và bao nhiêu con trâu già?\n"
         "Mỗi trâu đứng ăn 5 bó cỏ nên tối đa số trâu đứng chỉ có thể là 100/5 tức là 20 con.\n"
         "Mỗi trâu nằm ăn 3 bó cỏ nên số trâu nằm nhỏ hơn hoặc bằng 100/3 tức là 33 con.\n"
         "Số trâu già = 100 - số trâu đứng - số trâu nằm.\n"
         "Chương trình có thể viết như sau (dùng 2 vòng for lồng nhau):\n"
         "#Trăm trâu, trăm cỏ\n"
         "for i in range(1, 21):\n"
         "    for j in range(1, 34):\n"
         "        k = 100 - i - j\n"
         "        if 5*i + 3*j + k/3 == 100:\n"
         "            print(\"Trâu đứng \", i, \" trâu nằm \", j, \" trâu già \", k)"),

        ("Bài 20.11 (Bài toán gà và chó tổng quát - SBT Trang 43)",
         "Dựa vào lời giải của Câu 20.9, em hãy viết chương trình giải bài toán gà và chó tổng quát với tổng số gà và chó là m và tổng số chân là n được nhập vào từ bàn phím. Lưu ý: Trong trường hợp tổng quát, không phải với bất kì cặp số m và n nào bài toán cũng có lời giải. Ví dụ nếu m = 2, n = 10 bài toán vô nghiệm.",
         "Đáp án của tác giả (Trang 112):\n"
         "20.11. Nếu kí hiệu k là số gà thì số chó sẽ là m - k. Lời giải của bài toán chính là giá trị k thoả mãn điều kiện k*2 + (m - k)*4 = n. Trong chương trình, ta sẽ sử dụng biến co_nghiem để ghi nhận việc xác định được lời giải. Giá trị ban đầu của co_nghiem được gán bằng False, khi tìm ra nghiệm thì giá trị của nó được đổi thành True. Chương trình có thể viết như sau:\n"
         "print(\"GIẢI BÀI TOÁN GÀ VÀ CHÓ TỔNG QUÁT\")\n"
         "co_nghiem = False\n"
         "m = int(input(\"Tổng số gà và chó là: \"))\n"
         "n = int(input(\"Tổng số chân là: \"))\n"
         "for k in range(m + 1):\n"
         "    if ((k * 2 + (m - k) * 4) == n):\n"
         "        print(\"Số gà là: \", k)\n"
         "        print(\"Số chó là: \", m - k)\n"
         "        co_nghiem = True\n"
         "if co_nghiem == False:\n"
         "    print(\"Bài toán có \", m, \" gà và chó với \", n, \" chân vô nghiệm!\")"),

        ("Bài 20.12 (Bài toán trăm trâu trăm cỏ tổng quát - SBT Trang 43)",
         "Em hãy viết chương trình giải bài toán có m trâu, n bó cỏ, mỗi trâu đứng ăn k1 bó cỏ, trâu nằm ăn k2 bó cỏ, k3 trâu già ăn 1 bó cỏ.",
         "Đáp án của tác giả (Trang 112-113):\n"
         "20.12. Tương tự Câu 20.10, cần sử dụng một biến để ghi nhận tình huống tìm ra nghiệm. Chương trình có thể viết như sau:\n"
         "#Bài toán trăm trâu, trăm cỏ tổng quát\n"
         "m = int(input(\"Số trâu: \"))\n"
         "n = int(input(\"Số bó cỏ: \"))\n"
         "k1 = int(input(\"Số bó cỏ 1 trâu đứng ăn: \"))\n"
         "k2 = int(input(\"Số bó cỏ 1 trâu nằm ăn: \"))\n"
         "k3 = int(input(\"Số trâu già ăn chung 1 bó cỏ: \"))\n"
         "co_nghiem = False\n"
         "max_traudung = m // k1 + 1\n"
         "max_traunam = m // k2 + 1\n"
         "for i in range(1, max_traudung):\n"
         "    for j in range(1, max_traunam):\n"
         "        k = m - i - j\n"
         "        if k1*i + k2*j + k/k3 == n:\n"
         "            print(\"Trâu đứng \", i, \" trâu nằm \", j, \" trâu già \", k)\n"
         "            co_nghiem = True\n"
         "if co_nghiem == False:\n"
         "    print(\"Bài toán vô nghiệm\")")
    ]

    for title, q_content, ans_content in sbt_data:
        engine.add_subsection_header("•", title)
        engine.add_paragraph_body(q_content)
        engine.add_callout_box("ĐÁP ÁN CỦA TÁC GIẢ VIẾT SÁCH", ans_content)

    # VI. PHIẾU HỌC TẬP
    engine.add_section_header("VI", "Phiếu học tập và Bảng tiêu chí đánh giá (Rubric)")
    headers_pht = ["Nhiệm vụ", "Yêu cầu thực hiện", "Điểm tối đa", "Điểm nhóm tự chấm"]
    rows_pht = [
        ["Nhiệm vụ 1", "Sử dụng đúng hàm range(n) và range(m, n) để sinh các dãy số.", "2.5 điểm", "..."],
        ["Nhiệm vụ 2", "Áp dụng đúng kỹ thuật biến tích lũy để tính tổng S = 1 + ... + 1/n.", "3.0 điểm", "..."],
        ["Nhiệm vụ 3", "Lập trình thành công bài toán dân gian Vừa gà vừa chó hoặc Trăm trâu.", "3.5 điểm", "..."],
        ["Nhiệm vụ 4", "Tuân thủ quy tắc thụt lề, tích cực đóng góp trong thảo luận nhóm.", "1.0 điểm", "..."],
        ["TỔNG ĐIỂM", "Đánh giá chung kết quả làm việc nhóm", "10 điểm", "..."]
    ]
    engine.add_comparison_table(headers_pht, rows_pht)

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-20-cau-lenh-lap-for.docx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong tai lieu Word tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai20_document()
