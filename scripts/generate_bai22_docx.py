# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 22: Kiểu dữ liệu danh sách
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm hiện đại và 10 bài tập SBT
được biên soạn, diễn giải thuật toán và kèm mã nguồn Python hoàn chỉnh.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_bai22_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 10 - Bài 22",
        subtitle="Kiểu dữ liệu danh sách"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 22",
        lesson_name="Kiểu dữ liệu danh sách (List)",
        topic="Chủ đề 5: Giải quyết vấn đề với sự trợ giúp của máy tính (Lập trình Python)",
        duration="02 tiết (90 phút)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Hiểu được khái niệm kiểu dữ liệu danh sách (list) trong Python: tập hợp các đối tượng có thứ tự, có thể chứa nhiều kiểu dữ liệu hỗn hợp trong cùng một danh sách.", "•")
    engine.add_paragraph_body("Nắm vững quy tắc đánh chỉ số (index): chỉ số dương từ 0 đến len - 1 (từ trái qua phải) và chỉ số âm từ -1 lùi về -len (từ phải qua trái).", "•")
    engine.add_paragraph_body("Sử dụng thành thạo các thao tác cơ bản: truy cập phần tử, gán lại giá trị, hàm len(), lệnh del xoá phần tử, toán tử nối (+) và nhân bản (*).", "•")
    engine.add_paragraph_body("Phân biệt và áp dụng linh hoạt hai phương pháp duyệt danh sách bằng vòng lặp for: duyệt theo giá trị (for x in A) và duyệt theo chỉ số (for i in range(len(A))).", "•")
    engine.add_paragraph_body("Nắm được tính khả biến (mutable) của danh sách so với các kiểu dữ liệu cơ sở không đổi (immutable).", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa): Nhận biết đúng cấu trúc danh sách, vị trí chỉ số, giải thích chính xác sự biến đổi kích thước danh sách sau các lệnh gán, chèn, xoá.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc): Cài đặt được các thuật toán kinh điển trên danh sách: tính tổng, đếm phần tử theo điều kiện, tìm giá trị lớn nhất (max), nhỏ nhất (min), đảo ngược danh sách.", "•")
    engine.add_paragraph_body("Năng lực giải quyết vấn đề: Thiết kế chương trình quản lý dữ liệu đa trường bằng các danh sách song song (ví dụ danh sách tên chủ hộ và danh sách mức thu nhập tương ứng).", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự tra cứu lỗi IndexError: list index out of range và khắc phục triệt để trong quá trình lập trình.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Tư duy khoa học, cẩn trọng khi làm việc với chỉ mục mảng.", "•")
    engine.add_paragraph_body("Ý thức tổ chức dữ liệu ngăn nắp, tối ưu hoá mã nguồn và biến số.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Máy tính giáo viên kết nối TV/máy chiếu, bài giảng điện tử PowerPoint Bài 22, môi trường lập trình Python 3.10+ (IDLE/VS Code), phiếu học tập số 1 và số 2.", "• Đối với giáo viên:")
    engine.add_paragraph_body("Sách giáo khoa, sách bài tập Tin học 10 Kết nối tri thức; máy tính học sinh cài sẵn Python.", "• Đối với học sinh:")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học (Chuẩn công văn 5512)")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động - Nhu cầu gom dữ liệu vào một biến (5 phút)")
    engine.add_paragraph_body("Tạo động cơ học tập kiểu dữ liệu tập hợp (danh sách) thay vì khai báo hàng chục biến đơn lẻ rời rạc.", "► Mục tiêu:")
    engine.add_paragraph_body("GV đặt vấn đề: 'Để lưu trữ điểm thi Tin học của 45 bạn học sinh trong lớp, nếu dùng biến đơn chúng ta phải đặt: diem1, diem2, ..., diem45. Khi cần tính điểm trung bình cả lớp hoặc tìm bạn có điểm cao nhất, code sẽ dài hàng trăm dòng. Liệu Python có kiểu dữ liệu nào gom toàn bộ 45 điểm này vào MỘT TÊN BIẾN DUY NHẤT và có thể dùng vòng lặp để xử lý tự động hay không?'", "► Nội dung:")
    engine.add_paragraph_body("Học sinh thảo luận cặp đôi và nhận thấy sự bất tiện của biến đơn, mong muốn tìm kiếm cấu trúc dữ liệu mới.", "► Sản phẩm:")
    engine.add_paragraph_body("GV nhận xét và giới thiệu bài mới: Bài 22 - Kiểu dữ liệu danh sách (List).", "► Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức mới
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (50 phút)")
    
    engine.add_paragraph_body("2.1. Khái niệm danh sách và cách khởi tạo", "► Hoạt động con:")
    engine.add_paragraph_body("Danh sách (list) là một tập hợp các phần tử có thứ tự, được đặt trong cặp ngoặc vuông [ ] và phân cách nhau bởi dấu phẩy (,).")
    engine.add_paragraph_body("Đặc điểm quan trọng: Các phần tử trong danh sách có thể cùng kiểu hoặc KHÁC KIỂU dữ liệu (số nguyên, số thực, xâu kí tự, giá trị logic bool).")
    engine.add_code_block(
        "# Khởi tạo danh sách rỗng\n"
        "ds_rong = []\n"
        "# Danh sách số\n"
        "ds_so = [1, 2, 3, 10]\n"
        "# Danh sách đa kiểu dữ liệu (SBT 22.1)\n"
        "A = [1, 2, 3, 10, 'Việt', True]"
    )

    engine.add_paragraph_body("2.2. Chỉ số (Index) và truy cập phần tử", "► Hoạt động con:")
    engine.add_paragraph_body("Mỗi phần tử trong danh sách được gắn với một vị trí xác định gọi là chỉ số (index).")
    engine.add_paragraph_body("• Chỉ số dương: Đánh từ 0 (phần tử đầu tiên) đến len(A) - 1 (phần tử cuối cùng).")
    engine.add_paragraph_body("• Chỉ số âm: Đánh từ -1 (phần tử cuối cùng) đến -len(A) (phần tử đầu tiên).")
    engine.add_paragraph_body("• Hàm len(A) trả về số lượng phần tử hiện có trong danh sách A.")
    engine.add_paragraph_body("• Cú pháp truy cập: A[chiso]. Nếu chỉ số vượt ngoài phạm vi, Python sẽ dừng chương trình và thông báo lỗi: IndexError: list index out of range.")

    engine.add_paragraph_body("2.3. Các thao tác cơ bản trên danh sách", "► Hoạt động con:")
    engine.add_paragraph_body("• Gán lại giá trị: Danh sách có tính khả biến (mutable), giá trị tại bất kỳ vị trí nào có thể được cập nhật trực tiếp: A[1] = A[1] * 2.")
    engine.add_paragraph_body("• Lệnh del xoá phần tử: del A[0] (xoá đầu), del A[-1] (xoá cuối), del A[i] (xoá phần tử tại vị trí i).")
    engine.add_paragraph_body("• Phép nối danh sách (+): A = [0, 2] + A (thêm vào đầu), A = A + [15] (thêm vào cuối).")
    engine.add_paragraph_body("• Phương thức append(): A.append(15) (thêm trực tiếp phần tử 15 vào cuối danh sách).")
    engine.add_paragraph_body("• Phép nhân bản (*): [0] * 5 tạo danh sách gồm 5 số 0: [0, 0, 0, 0, 0].")

    engine.add_paragraph_body("2.4. Duyệt danh sách bằng vòng lặp for", "► Hoạt động con:")
    headers_duyet = ["Tiêu chí so sánh", "Cách 1: Duyệt theo GIÁ TRỊ (for x in A)", "Cách 2: Duyệt theo CHỈ SỐ (for i in range(len(A)))"]
    rows_duyet = [
        ["Cú pháp", "for x in A:\n    <khối lệnh>", "for i in range(len(A)):\n    <khối lệnh với A[i]>"],
        ["Biến lặp", "Nhận trực tiếp từng giá trị phần tử trong A", "Nhận các số nguyên chỉ số từ 0 đến len(A) - 1"],
        ["Mục đích dùng", "Khi chỉ cần đọc giá trị để tính toán (tính tổng, đếm)", "Khi cần biết vị trí hoặc cần THAY ĐỔI giá trị A[i]"],
        ["Ví dụ điển hình", "for diem in ds_diem:\n    tong += diem", "for i in range(len(A)):\n    A[i] = A[i] + 3"]
    ]
    engine.add_comparison_table(headers_duyet, rows_duyet)

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập thực hành tại phòng máy (20 phút)")
    engine.add_paragraph_body("Nhiệm vụ 1: Lập trình đảo ngược danh sách không dùng hàm có sẵn (SBT 22.6).", "•")
    engine.add_paragraph_body("Nhiệm vụ 2: Lập trình tìm phần tử lớn nhất (max) và nhỏ nhất (min) trong danh sách điểm thi.", "•")
    engine.add_paragraph_body("Học sinh thao tác trực tiếp trên máy tính, giáo viên hỗ trợ sửa lỗi cú pháp và kiểm tra kết quả.", "•")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng kiến thức vào bài toán thực tế (10 phút)")
    engine.add_paragraph_body("Giải quyết bài toán quản lý khảo sát xã hội học: Lưu trữ họ tên và mức thu nhập của n hộ gia đình bằng 2 danh sách song song. Tính thu nhập bình quân và phân tích số liệu hộ nghèo (< 20 triệu) theo chuẩn bài tập SBT 22.8 - 22.10.")

    # Hoạt động 5: Tổng kết
    engine.add_subsection_header("Hoạt động 5:", "Tổng kết và Dặn dò (5 phút)")
    engine.add_paragraph_body("Hệ thống hoá kiến thức cốt lõi: Khái niệm list, chỉ số, len(), del, +, append, 2 cách duyệt for.", "•")
    engine.add_paragraph_body("Yêu cầu hoàn thành toàn bộ 10 bài tập trong Sách bài tập Tin học 10 (Trang 46 - 48).", "•")
    engine.add_paragraph_body("Chuẩn bị trước Bài 23: Một số lệnh làm việc với dữ liệu danh sách.", "•")

    # IV. ĐÁNH GIÁ MA TRẬN
    engine.add_section_header("IV", "Hệ thống câu hỏi đánh giá ma trận (Có đáp án)")
    engine.add_paragraph_body("Câu 1. Danh sách trong Python được đặt trong cặp dấu nào sau đây?\nA. ( )\nB. [ ]\nC. { }\nD. < >\n➔ Đáp án đúng: B (Cặp dấu ngoặc vuông).", "•")
    engine.add_paragraph_body("Câu 2. Cho danh sách A = [10, 20, 30, 40, 50]. Giá trị của phần tử A[-2] là bao nhiêu?\nA. 10\nB. 20\nC. 30\nD. 40\n➔ Đáp án đúng: D (Chỉ số -1 là 50, chỉ số -2 là 40).", "•")
    engine.add_paragraph_body("Câu 3. Lệnh nào sau đây xoá phần tử đầu tiên của danh sách A?\nA. del A[0]\nB. del A[-1]\nC. A.pop()\nD. del A\n➔ Đáp án đúng: A (Phần tử đầu tiên có chỉ số bằng 0).", "•")
    engine.add_paragraph_body("Câu 4. Đoạn lệnh sau in ra màn hình kết quả gì?\nA = [1, 2, 3]; A = [0] + A; print(len(A))\nA. 3\nB. 4\nC. [0, 1, 2, 3]\nD. 0\n➔ Đáp án đúng: B (Nối thêm 1 phần tử vào đầu, độ dài tăng từ 3 lên 4).", "•")

    # V. BÀI TẬP SBT CHI TIẾT
    engine.add_section_header("V", "Hệ thống bài tập Sách bài tập (SBT Tin học 10 KNTT - Trang 46-48)")
    engine.add_paragraph_body("Dưới đây là toàn bộ 10 bài tập trong SBT Tin học 10 Kết nối tri thức, kèm phân tích thuật toán và mã nguồn mẫu được chú thích đầy đủ, đối chiếu chính xác với đáp án tác giả SGK (Trang 117-120):")

    sbt_exercises = [
        (
            "Bài 22.1 (Trang 46 - SBT)",
            "Đề bài: Cho danh sách A = [1, 2, 3, 10, 'Việt', True]. Em hãy cho biết câu lệnh sau in gì ra màn hình:\nprint(A[2], A[4], A[5], len(A))",
            "Phân tích giải thuật & Kết quả:\n"
            "• Danh sách A có 6 phần tử với các chỉ số từ 0 đến 5:\n"
            "  - A[0] = 1, A[1] = 2, A[2] = 3\n"
            "  - A[3] = 10, A[4] = 'Việt', A[5] = True\n"
            "• Hàm len(A) trả về độ dài của danh sách là 6.\n"
            "• Kết quả in ra màn hình: 3 Việt True 6\n\n"
            "Mã Python minh hoạ:\n"
            "A = [1, 2, 3, 10, 'Việt', True]\n"
            "print(A[2], A[4], A[5], len(A))  # In ra: 3 Việt True 6"
        ),
        (
            "Bài 22.2 (Trang 46 - SBT)",
            "Đề bài: Giả sử A là danh sách được xác định trong Câu 22.1: A = [1, 2, 3, 10, 'Việt', True]. Các câu lệnh sau cho kết quả gì?\na) del A[0]\nb) A = [0, 2] + A\nc) A[1] = A[1] * 2\nd) A = A + [15]",
            "Phân tích giải thuật & Kết quả:\n"
            "a) del A[0]: Xoá phần tử đầu tiên của danh sách (giá trị 1). Danh sách A còn lại: [2, 3, 10, 'Việt', True].\n"
            "b) A = [0, 2] + A: Ghép nối danh sách [0, 2] vào trước danh sách A, tức thêm hai phần tử 0 và 2 vào đầu danh sách.\n"
            "c) A[1] = A[1] * 2: Nhân đôi giá trị phần tử thứ hai của danh sách. Phần tử A[1] ban đầu là 2, sau lệnh này trở thành 4.\n"
            "d) A = A + [15]: Ghép nối danh sách [15] vào sau danh sách A, tức thêm phần tử có giá trị 15 vào cuối danh sách."
        ),
        (
            "Bài 22.3 (Trang 46 - SBT)",
            "Đề bài: Cho danh sách A = [1, -2, -3.5, 4, 6, -2.5]. Em hãy cho biết kết quả thực hiện các câu lệnh sau:\n"
            "a) s = 0\nfor i in range(len(A)):\n    if A[i] > 0: s = s + A[i]\nprint(s)\n"
            "b) for i in range(len(A)):\n    A[i] = A[i] + 3\n"
            "c) k = 0\nfor i in range(1, 4):\n    if A[i] < 0: k = k + 1\nprint(k)",
            "Phân tích giải thuật & Kết quả:\n"
            "a) Đoạn lệnh tính tổng các phần tử dương trong A. Các số dương là 1, 4, 6. Tổng s = 1 + 4 + 6 = 11.\n"
            "b) Mỗi phần tử của danh sách A được cộng thêm 3 đơn vị. Giá trị mới của A là: [4, 1, -0.5, 7, 9, 0.5].\n"
            "c) Vòng lặp xét chỉ số i từ 1 đến 3 (tức A[1], A[2], A[3] ứng với các giá trị: -2, -3.5, 4). Có 2 phần tử âm (-2 và -3.5), do đó biến đếm k = 2."
        ),
        (
            "Bài 22.4 (Trang 47 - SBT)",
            "Đề bài: Em hãy viết các câu lệnh xoá phần tử đầu tiên và phần tử cuối cùng trong danh sách A cho trước.",
            "Phân tích giải thuật & Mã nguồn:\n"
            "• Phần tử đầu tiên trong danh sách A luôn có chỉ số là 0. Do đó lệnh xoá là: del A[0]\n"
            "• Phần tử cuối cùng trong danh sách có thể xác định qua độ dài len(A) là A[len(A) - 1], hoặc thông qua chỉ số âm là A[-1].\n"
            "• Do đó, lệnh xoá phần tử cuối cùng là: del A[len(A) - 1] (hoặc del A[-1]).\n\n"
            "Chương trình mẫu:\n"
            "A = [10, 20, 30, 40, 50]\n"
            "del A[0]            # Xoá phần tử đầu tiên (10)\n"
            "del A[len(A) - 1]   # Xoá phần tử cuối cùng (50)\n"
            "print('A sau khi xoá đầu và cuối:', A)  # Kết quả: [20, 30, 40]"
        ),
        (
            "Bài 22.5 (Trang 47 - SBT)",
            "Đề bài: Em hãy viết chương trình nhập một số tự nhiên n và tạo một danh sách các ước số thực sự của n (các ước số nhỏ hơn n).",
            "Phân tích giải thuật & Mã nguồn:\n"
            "• Một ước số thực sự của n là ước dương của n và nhỏ hơn n.\n"
            "• Các ước số thực sự của n không bao giờ vượt quá n // 2 (ngoại trừ n = 1 không có ước thực sự).\n"
            "• Thuật toán: Khởi tạo danh sách rỗng day_uocso = []. Duyệt biến i từ 1 đến n // 2, nếu n chia hết cho i (n % i == 0) thì bổ sung i vào danh sách bằng phương thức append().\n\n"
            "Mã Python hoàn chỉnh:\n"
            "# Nhập số tự nhiên n\n"
            "n = int(input('Nhập số tự nhiên n: '))\n"
            "day_uocso = []\n"
            "k = n // 2  # Ước thực sự lớn nhất không vượt quá n // 2\n"
            "for i in range(1, k + 1):\n"
            "    if n % i == 0:\n"
            "        day_uocso.append(i)\n"
            "print(f'Dãy các ước số thực sự của {n} là: {day_uocso}')"
        ),
        (
            "Bài 22.6 (Trang 47 - SBT)",
            "Đề bài: Cho một danh sách A. Viết chương trình tạo danh sách B có các phần tử của A theo trình tự ngược lại.",
            "Phân tích giải thuật & Mã nguồn:\n"
            "• Yêu cầu rèn luyện thao tác cơ bản với danh sách: không dùng cú pháp cắt lát bước nhảy âm A[::-1] hay hàm reversed().\n"
            "• Thuật toán: Khởi tạo danh sách kết quả B = []. Trong khi danh sách A vẫn còn phần tử (while len(A) > 0), ta lấy phần tử cuối cùng của A (A[len(A) - 1]) thêm vào cuối B, rồi dùng lệnh del xoá phần tử cuối đó khỏi A.\n\n"
            "Mã Python hoàn chỉnh:\n"
            "# Danh sách ban đầu (ví dụ minh hoạ)\n"
            "A = ['Long', 'Thế', 'Phạm']\n"
            "B = []\n"
            "while len(A) > 0:\n"
            "    B.append(A[len(A) - 1])  # Thêm phần tử cuối cùng của A vào B\n"
            "    del A[len(A) - 1]        # Xoá phần tử cuối cùng của A\n"
            "print('Danh sách nghịch đảo B =', B)"
        ),
        (
            "Bài 22.7 (Trang 47 - SBT)",
            "Đề bài: Em hãy viết chương trình tạo danh sách gồm các chữ số của một số tự nhiên n được nhập từ bàn phím.",
            "Phân tích giải thuật & Mã nguồn:\n"
            "• Để lấy các chữ số của n từ phải sang trái, ta dùng phép chia lấy dư n % 10.\n"
            "• Để bảo toàn đúng thứ tự các chữ số từ trái sang phải, chữ số tách ra sau sẽ được chèn vào ĐẦU danh sách: ds = [n % 10] + ds.\n"
            "• Sau đó giảm n đi 10 lần: n = n // 10. Lặp lại chừng nào n > 0.\n\n"
            "Mã Python hoàn chỉnh:\n"
            "n = int(input('Nhập số nguyên dương n: '))\n"
            "ds = []\n"
            "luu = n\n"
            "while n > 0:\n"
            "    ds = [n % 10] + ds  # Chèn chữ số vừa tách vào đầu danh sách\n"
            "    n = n // 10\n"
            "print(f'Danh sách các chữ số của {luu} là: {ds}')"
        ),
        (
            "Bài 22.8 (Trang 47 - SBT)",
            "Đề bài: Kết quả khảo sát về tình hình thu nhập của n (n > 0) gia đình được chọn ngẫu nhiên ở một địa phương được nhập từ bàn phím vào hai danh sách: danh sách thứ nhất là họ tên các chủ hộ, danh sách thứ hai là thu nhập tương ứng của từng hộ gia đình tính theo đơn vị triệu đồng. Viết các câu lệnh thực hiện việc tạo hai danh sách đó.",
            "Phân tích giải thuật & Mã nguồn:\n"
            "• Dùng 2 danh sách song song: ds_chuho lưu xâu ký tự họ tên, ds_thunhap lưu số thực thu nhập.\n"
            "• Nhập số hộ so_ho_gd. Cho vòng lặp for chạy từ 0 đến so_ho_gd - 1 để lần lượt nhập họ tên và thu nhập của từng hộ, dùng append() thêm vào từng danh sách.\n\n"
            "Mã Python hoàn chỉnh:\n"
            "so_ho_gd = int(input('Nhập số hộ gia đình được khảo sát: '))\n"
            "ds_chuho = []\n"
            "ds_thunhap = []\n"
            "for i in range(so_ho_gd):\n"
            "    hoten = input(f'Họ tên chủ hộ thứ {i + 1}: ')\n"
            "    ds_chuho.append(hoten)\n"
            "    thunhap = float(input(f'Thu nhập của hộ gia đình thứ {i + 1} (triệu đồng): '))\n"
            "    ds_thunhap.append(thunhap)\n"
            "print('Đã lưu thành công dữ liệu khảo sát của', so_ho_gd, 'hộ gia đình.')"
        ),
        (
            "Bài 22.9 (Trang 47 - SBT)",
            "Đề bài: Với kết quả khảo sát tình hình thu nhập được nêu trong Câu 22.8, em hãy viết chương trình để hỗ trợ cho nhóm tổ chức khảo sát: Xác định mức thu nhập bình quân của tất cả các hộ gia đình được khảo sát; Xác định số các hộ gia đình có thu nhập dưới 20 triệu cùng thu nhập bình quân của các hộ đó.",
            "Phân tích giải thuật & Mã nguồn:\n"
            "• Duyệt qua danh sách ds_thunhap để tính tổng thu nhập của tất cả các hộ -> Thu nhập bình quân chung = tongthunhap / so_ho_gd.\n"
            "• Đồng thời kiểm tra nếu ds_thunhap[i] < 20 thì tăng biến đếm so_ho_ngheo và cộng dồn tongthunhap_ngheo.\n"
            "• Kiểm tra điều kiện so_ho_ngheo > 0 để tránh lỗi chia cho 0 khi tính bình quân hộ nghèo.\n\n"
            "Mã Python hoàn chỉnh:\n"
            "# Tiếp nối dữ liệu nhập từ Bài 22.8\n"
            "tongthunhap = 0\n"
            "so_ho_ngheo = 0\n"
            "tongthunhap_ngheo = 0\n"
            "for i in range(so_ho_gd):\n"
            "    thunhap = ds_thunhap[i]\n"
            "    tongthunhap += thunhap\n"
            "    if thunhap < 20:\n"
            "        tongthunhap_ngheo += thunhap\n"
            "        so_ho_ngheo += 1\n\n"
            "print('=== KẾT QUẢ THỐNG KÊ KHẢO SÁT ===')\n"
            "print(f'Số hộ khảo sát: {so_ho_gd}')\n"
            "print(f'Thu nhập bình quân 1 hộ: {tongthunhap / so_ho_gd:.2f} triệu đồng')\n"
            "if so_ho_ngheo > 0:\n"
            "    print(f'Số hộ nghèo (< 20 triệu): {so_ho_ngheo} hộ')\n"
            "    print(f'Thu nhập bình quân 1 hộ nghèo: {tongthunhap_ngheo / so_ho_ngheo:.2f} triệu đồng')\n"
            "else:\n"
            "    print('Không có hộ gia đình nghèo trong danh sách khảo sát.')"
        ),
        (
            "Bài 22.10 (Trang 47 - SBT)",
            "Đề bài: Viết chương trình in ra họ tên và thu nhập của một hộ gia đình có thu nhập cao nhất và một hộ gia đình có thu nhập ít nhất được khảo sát nêu trong Câu 22.8.",
            "Phân tích giải thuật & Mã nguồn:\n"
            "• Thuật toán tìm Max/Min kết hợp cập nhật chỉ số:\n"
            "  - Ban đầu giả định hộ đầu tiên (chỉ số 0) có thu nhập cao nhất và thấp nhất:\n"
            "    max_thunhap = ds_thunhap[0]; max_chuho = ds_chuho[0]\n"
            "    min_thunhap = ds_thunhap[0]; min_chuho = ds_chuho[0]\n"
            "  - Duyệt i từ 1 đến so_ho_gd - 1: Nếu ds_thunhap[i] > max_thunhap thì cập nhật cả max_thunhap và max_chuho. Tương tự với min.\n\n"
            "Mã Python hoàn chỉnh:\n"
            "# Tiếp nối dữ liệu nhập từ Bài 22.8\n"
            "max_thunhap = ds_thunhap[0]\n"
            "min_thunhap = ds_thunhap[0]\n"
            "max_chuho = ds_chuho[0]\n"
            "min_chuho = ds_chuho[0]\n\n"
            "for i in range(1, so_ho_gd):\n"
            "    if ds_thunhap[i] > max_thunhap:\n"
            "        max_thunhap = ds_thunhap[i]\n"
            "        max_chuho = ds_chuho[i]\n"
            "    if ds_thunhap[i] < min_thunhap:\n"
            "        min_thunhap = ds_thunhap[i]\n"
            "        min_chuho = ds_chuho[i]\n\n"
            "print('=== THÔNG TIN THU NHẬP CAO NHẤT VÀ THẤP NHẤT ===')\n"
            "print(f'Hộ có thu nhập cao nhất: {max_chuho} ({max_thunhap} triệu đồng)')\n"
            "print(f'Hộ có thu nhập thấp nhất: {min_chuho} ({min_thunhap} triệu đồng)')"
        )
    ]

    for title, q_content, ans_content in sbt_exercises:
        engine.add_subsection_header("•", title)
        engine.add_paragraph_body(q_content)
        engine.add_callout_box("HƯỚNG DẪN THUẬT TOÁN & MÃ NGUỒN", ans_content)

    # VI. PHIẾU HỌC TẬP VÀ RUBRIC
    engine.add_section_header("VI", "Phiếu học tập và Bảng tiêu chí đánh giá (Rubric)")
    engine.add_paragraph_body("Bảng tiêu chí đánh giá sản phẩm thực hành lập trình danh sách:", "► Rubric đánh giá:")
    headers_pht = ["Tiêu chí đánh giá", "Mức 1: Chưa đạt (< 5đ)", "Mức 2: Đạt (5 - 6.5đ)", "Mức 3: Khá (7 - 8.5đ)", "Mức 4: Tốt (9 - 10đ)"]
    rows_pht = [
        ["1. Khởi tạo & truy cập index", "Chưa hiểu index, thường xuyên lỗi IndexError", "Khởi tạo được list, truy cập được index dương cơ bản", "Sử dụng thành thạo index dương và âm, hàm len()", "Vận dụng linh hoạt các phép cắt lát và index nâng cao"],
        ["2. Thao tác cơ bản (del, +, append)", "Không biết cách sửa đổi danh sách", "Dùng được append hoặc lệnh del đơn giản", "Thực hiện thành thạo nối list, xoá đầu/cuối, gán lại phần tử", "Tối ưu hoá các thao tác, tránh tạo danh sách thừa"],
        ["3. Duyệt for & Thuật toán Max/Min", "Không duyệt được list bằng vòng for", "Chỉ biết duyệt giá trị (for x in A), chưa sửa được phần tử", "Duyệt thành thạo 2 cách, viết đúng thuật toán tìm Max/Min", "Áp dụng xuất sắc vào hệ danh sách song song (Bài 22.8-22.10)"]
    ]
    engine.add_comparison_table(headers_pht, rows_pht)

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-22-kieu-du-lieu-danh-sach.docx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong ke hoach bai day Word tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai22_document()
