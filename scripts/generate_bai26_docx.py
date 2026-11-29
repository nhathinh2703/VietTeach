# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 26: Hàm trong Python
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm hiện đại và 12 bài tập SBT
được biên soạn, diễn giải thuật toán và kèm mã nguồn Python hoàn chỉnh.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_bai26_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 10 - Bài 26",
        subtitle="Hàm trong Python"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 26",
        lesson_name="Hàm trong Python",
        topic="Chủ đề 5: Giải quyết vấn đề với sự trợ giúp của máy tính (Lập trình Python)",
        duration="02 tiết (90 phút)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Hiểu rõ khái niệm hàm (chương trình con) trong lập trình và vai trò của hàm trong việc tái sử dụng mã nguồn, chia nhỏ bài toán phức tạp.", "•")
    engine.add_paragraph_body("Nắm vững cú pháp định nghĩa hàm với từ khoá def, quy tắc đặt tên hàm, danh sách tham số và khối lệnh thụt lề 4 dấu cách.", "•")
    engine.add_paragraph_body("Phân biệt rõ ràng giữa hàm có giá trị trả lại (sử dụng return) và hàm không trả lại giá trị (thủ tục, ngầm định trả về None).", "•")
    engine.add_paragraph_body("Hiểu rõ trong Python hàm và thủ tục là hai khái niệm đồng nhất, print() là ví dụ điển hình của hàm không trả lại giá trị.", "•")
    engine.add_paragraph_body("Nắm vững quy tắc đặt tên hàm: phân biệt hàm có sẵn (built-in functions) và hàm tự định nghĩa; hiểu rõ việc che khuất hàm có sẵn khi đặt trùng tên và điều cấm kỵ khi đặt tên hàm trùng từ khoá hệ thống.", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa): Giải thích được cơ chế hoạt động của lệnh gọi hàm, cách thức truyền đối số vào tham số và quy trình nhận giá trị trả về qua lệnh return.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc): Tự thiết kế và cài đặt được các hàm xử lý tính toán cụ thể: hàm nhập dữ liệu chuẩn hoá, hàm đếm ước số thực sự, hàm tính tổng ước số, hàm thống kê mảng trả về nhiều giá trị đồng thời (dạng tuple).", "•")
    engine.add_paragraph_body("Năng lực giải quyết vấn đề: Vận dụng tư duy 'chia để trị' (Divide and Conquer), tái cấu trúc (refactoring) các chương trình lớn thành các hàm nhỏ độc lập, dễ kiểm thử và gỡ lỗi.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự đọc tài liệu kĩ thuật, làm chủ kỹ thuật trả về nhiều giá trị và ứng dụng lát cắt chuỗi s[::-1] trong hàm đảo xâu.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Tính cẩn trọng, ngăn nắp và tuân thủ chuẩn quy ước viết mã (PEP 8) khi trình bày cấu trúc hàm.", "•")
    engine.add_paragraph_body("Ý thức tối ưu hoá mã nguồn, tránh sao chép mã dư thừa (nguyên lý DRY - Don't Repeat Yourself).", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Máy tính giáo viên kết nối TV/máy chiếu, bài giảng PowerPoint Bài 26, môi trường Python 3.10+ (IDLE/VS Code), phiếu học tập số 1 và số 2.", "• Đối với giáo viên:")
    engine.add_paragraph_body("Sách giáo khoa, sách bài tập Tin học 10 Kết nối tri thức; máy tính học sinh cài sẵn Python.", "• Đối với học sinh:")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động (Tình huống tạo động cơ học tập - 10 phút)")
    engine.add_paragraph_body("Kích thích tư duy về sự cần thiết của việc đóng gói và tái sử dụng mã lệnh trong các dự án lập trình thực tế.", "a) Mục tiêu:")
    engine.add_paragraph_body("GV đưa ra bài toán: 'Giả sử một phần mềm quản lý học tập cần kiểm tra số nguyên tố và tính tổng ước số của một số ở 5 màn hình khác nhau. Nếu mỗi lần dùng ta lại sao chép 15 dòng lệnh thì sẽ gặp khó khăn gì khi cần sửa đổi hoặc mở rộng?'. HS thảo luận nhóm đôi và rút ra kết luận.", "b) Nội dung:")
    engine.add_paragraph_body("Bản trả lời của các nhóm chỉ ra nhược điểm: code quá dài, dễ nhầm lẫn, khó bảo trì; đồng thời đề xuất giải pháp 'đóng gói khối lệnh và đặt tên để gọi lại'.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV chuyển giao nhiệm vụ -> HS trao đổi -> Đại diện phát biểu -> GV chuẩn hoá kiến thức và dẫn dắt vào bài mới: 'Bài 26: Hàm trong Python'.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (45 phút)")
    
    engine.add_paragraph_body("1. Khái niệm và cú pháp định nghĩa hàm bằng từ khoá def:\n"
                              "• Hàm (Function) là một chương trình con, khối lệnh được đặt tên để giải quyết một nhiệm vụ độc lập.\n"
                              "• Cú pháp:\n"
                              "    def <tên_hàm>(<các tham số>):\n"
                              "        <khối lệnh của hàm>\n"
                              "• Lời gọi hàm: <tên_hàm>(<đối số>).\n"
                              "2. Hàm có giá trị trả lại vs Hàm không trả lại giá trị:\n"
                              "• Hàm có giá trị trả lại: sử dụng từ khoá return <giá trị>. Gặp return hàm dừng ngay lập tức. Số lượng return trong hàm là không hạn chế (SBT 26.2).\n"
                              "• Hàm không trả lại giá trị (thủ tục): không có return hoặc return rỗng. Giá trị nhận được khi gọi là None (ví dụ print() - SBT 26.5).\n"
                              "• Trong Python, hàm và thủ tục là hai khái niệm đồng nhất (SBT 26.1).\n"
                              "3. Quy tắc đặt tên và các hàm có sẵn:\n"
                              "• Python có nhiều hàm có sẵn: print, input, len, abs, sum, min, max...\n"
                              "• Lập trình viên có thể tạo hàm trùng tên với hàm có sẵn (khi đó hàm mới sẽ che khuất hàm cũ - SBT 26.3), nhưng TUYỆT ĐỐI KHÔNG ĐƯỢC đặt tên trùng với từ khoá hệ thống (SBT 26.4).", "a) Nội dung trọng tâm:")
    engine.add_paragraph_body("Vở ghi của học sinh, kết quả thực hiện các ví dụ code mẫu trên máy tính học sinh.", "b) Sản phẩm:")
    engine.add_paragraph_body("GV trình chiếu slide, giải thích cơ chế luồng thực thi (Execution Flow) khi nhảy vào hàm và quay về nơi gọi; tổ chức cho HS thực hành viết hàm chào hỏi và hàm tính diện tích.", "c) Tổ chức thực hiện:")

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập (25 phút)")
    engine.add_paragraph_body("Áp dụng cú pháp def và return để giải quyết các bài toán số học và danh sách từ SBT Tin học 10.", "a) Mục tiêu:")
    engine.add_paragraph_body("HS hoàn thành Phiếu học tập số 1 gồm các câu hỏi trắc nghiệm SBT 26.1, 26.2, 26.6 và viết các hàm: NhapDL() (SBT 26.9), đếm ước số thực sự (SBT 26.10), tính tổng ước số (SBT 26.11), và thống kê chẵn lẻ Number(A) (SBT 26.12).", "b) Nội dung:")
    engine.add_paragraph_body("Các file mã nguồn Python: nhap_dl.py, dem_uoc.py, tong_uoc.py, number_list.py chạy chính xác trên máy.", "c) Sản phẩm:")
    engine.add_paragraph_body("HS làm việc cá nhân trên máy -> GV quan sát, trợ giúp học sinh còn yếu -> Tổ chức đánh giá chéo giữa các bàn.", "d) Tổ chức thực hiện:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng và Mở rộng (10 phút)")
    engine.add_paragraph_body("Vận dụng hàm Number(A) và đếm ước số để xây dựng chương trình kiểm tra số hoàn hảo (Perfect Number) và phân loại dãy số trong thực tiễn.", "a) Mục tiêu:")
    engine.add_paragraph_body("Viết chương trình nhập vào một danh sách các số nguyên từ bàn phím (dùng input().split()), sau đó sử dụng hàm tong_uoc(n) để in ra tất cả các số hoàn hảo có trong danh sách.", "b) Nội dung:")
    engine.add_paragraph_body("Mã nguồn chương trình hoàn chỉnh được lưu trên máy tính học sinh.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV giao nhiệm vụ về nhà, hướng dẫn học sinh đọc trước Bài 27 về tham số của hàm.", "d) Tổ chức thực hiện:")

    # IV. ĐÁNH GIÁ MA TRẬN
    engine.add_section_header("IV", "Hệ thống câu hỏi đánh giá ma trận (Có đáp án)")
    engine.add_paragraph_body("Câu 1. Trong Python, mệnh đề nào sau đây mô tả đúng nhất về quan hệ giữa hàm và thủ tục?\nA. Hàm và thủ tục là hai khái niệm hoàn toàn khác nhau.\nB. Hàm là thủ tục nhưng thủ tục có thể không phải là hàm.\nC. Trong Python, hàm và thủ tục là hai khái niệm đồng nhất.\nD. Thủ tục là hàm nhưng hàm có thể không là thủ tục.\n➔ Đáp án đúng: C (Python đều định nghĩa bằng def, hàm không trả lại giá trị thực chất trả về None).", "•")
    engine.add_paragraph_body("Câu 2. Trong định nghĩa của hàm Python, có thể có bao nhiêu từ khoá return?\nA. Đúng 1\nB. Tối đa 2\nC. Tối đa 5\nD. Không hạn chế\n➔ Đáp án đúng: D (Lập trình viên có thể dùng nhiều lệnh return ở các nhánh rẽ điều kiện).", "•")
    engine.add_paragraph_body("Câu 3. Khi hàm tự định nghĩa không chứa lệnh return hoặc có return nhưng không có giá trị sau đó, hàm sẽ trả về giá trị gì?\nA. 0\nB. Chuỗi rỗng ''\nC. False\nD. Giá trị None\n➔ Đáp án đúng: D.", "•")
    engine.add_paragraph_body("Câu 4. Trong các tên hàm sau đây, tên hàm nào là KHÔNG HỢP LỆ trong Python?\nA. tinh_tong\nB. _uoc_so_2\nC. for\nD. Len\n➔ Đáp án đúng: C ('for' là từ khoá của hệ thống, không được dùng làm tên hàm).", "•")

    # V. BÀI TẬP SBT CHI TIẾT
    engine.add_section_header("V", "Hệ thống bài tập Sách bài tập (SBT Tin học 10 KNTT - Trang 53-55)")
    engine.add_paragraph_body("Dưới đây là toàn bộ 12 bài tập trong SBT Tin học 10 Kết nối tri thức, kèm phân tích thuật toán và mã nguồn mẫu được chú thích đầy đủ, đối chiếu chính xác với đáp án tác giả SGK (Trang 125-126):")

    sbt_exercises = [
        (
            "Bài 26.1 (Trang 53 - SBT)",
            "Đề bài: Trong ngôn ngữ lập trình Python, hàm có phải thủ tục hay không? Mệnh đề nào dưới đây mô tả đúng quan hệ giữa hàm và thủ tục?\n"
            "A. Hàm và thủ tục là hai khái niệm hoàn toàn khác nhau.\n"
            "B. Hàm là thủ tục nhưng thủ tục có thể không phải là hàm.\n"
            "C. Trong Python, hàm và thủ tục là hai khái niệm đồng nhất.\n"
            "D. Thủ tục là hàm nhưng hàm có thể không là thủ tục.",
            "Phân tích giải thuật & Kết quả (Trang 125 SBT):\n"
            "• Trong nhiều ngôn ngữ cổ điển (như Pascal), hàm (function) và thủ tục (procedure) được phân biệt bằng hai từ khoá khác nhau.\n"
            "• Tuy nhiên trong Python, cả hàm và thủ tục đều được định nghĩa thống nhất bằng từ khoá def. Thủ tục chỉ là trường hợp đặc biệt của hàm: hàm không có lệnh return (hoặc return rỗng) và luôn trả về giá trị None.\n"
            "➔ Đáp án đúng là C."
        ),
        (
            "Bài 26.2 (Trang 54 - SBT)",
            "Đề bài: Trong định nghĩa của hàm có thể có bao nhiêu từ khoá return?\n"
            "A. 1.\n"
            "B. 2.\n"
            "C. 5.\n"
            "D. Không hạn chế.",
            "Phân tích giải thuật & Kết quả (Trang 125 SBT):\n"
            "• Trong thân hàm, người lập trình có thể đặt từ khoá return ở nhiều nhánh điều kiện khác nhau (ví dụ if-elif-else) để trả về các giá trị tương ứng.\n"
            "• Python không giới hạn số lượng câu lệnh return trong một định nghĩa hàm.\n"
            "➔ Đáp án đúng là D."
        ),
        (
            "Bài 26.3 (Trang 54 - SBT)",
            "Đề bài: Trong Python có thể tự tạo hàm trùng tên với một hàm có sẵn hay không?",
            "Phân tích giải thuật & Kết quả (Trang 125 SBT):\n"
            "• Đáp án: Có.\n"
            "• Giải thích: Lập trình viên hoàn toàn có thể định nghĩa hàm trùng tên với một hàm tích hợp sẵn (ví dụ def len(x): ... hay def print(x): ...). Khi đó, hàm tự định nghĩa sẽ che khuất (override/shadow) hàm có sẵn trong phạm vi làm việc hiện tại.\n"
            "• Lưu ý: Dù cú pháp cho phép, ta không nên làm như vậy để tránh gây nhầm lẫn và làm mất chức năng của hàm tích hợp."
        ),
        (
            "Bài 26.4 (Trang 54 - SBT)",
            "Đề bài: Trong Python có thể định nghĩa hàm với tên trùng với từ khoá hay không?",
            "Phân tích giải thuật & Kết quả (Trang 125 SBT):\n"
            "• Đáp án: Không thể.\n"
            "• Giải thích: Từ khoá hệ thống (keywords) như def, return, if, else, for, while, in, import... là các từ dành riêng của trình thông dịch Python để phân tích cú pháp chương trình. Việc đặt tên hàm trùng từ khoá sẽ dẫn tới lỗi cú pháp biên dịch ngay lập tức (SyntaxError: invalid syntax)."
        ),
        (
            "Bài 26.5 (Trang 54 - SBT)",
            "Đề bài: Trong Python lệnh print() có phải là hàm không?",
            "Phân tích giải thuật & Kết quả (Trang 125 SBT):\n"
            "• Đáp án: Có. print() là hàm có sẵn và là hàm không trả lại giá trị.\n"
            "• Giải thích: Lệnh print() là một hàm tích hợp sẵn (built-in function). Khi gọi print(), nó in nội dung ra màn hình và trả về giá trị None (nếu gán x = print('Hi') thì x sẽ nhận giá trị None)."
        ),
        (
            "Bài 26.6 (Trang 54 - SBT)",
            "Đề bài: Mệnh đề nào dưới đây mô tả đúng về hàm tự định nghĩa không trả lại giá trị?\n"
            "A. Trong mô tả hàm không có từ khoá return.\n"
            "B. Trong mô tả hàm chỉ có một từ khoá return.\n"
            "C. Trong mô tả hàm phải có tối thiểu hai từ khoá return.\n"
            "D. Trong mô tả hàm hoặc không có return hoặc có return nhưng không có giá trị sau từ khoá return.",
            "Phân tích giải thuật & Kết quả (Trang 125 SBT):\n"
            "• Một hàm được coi là không trả lại giá trị nếu trong thân hàm hoàn toàn không có lệnh return, hoặc có lệnh return nhưng phía sau không có biểu thức/giá trị nào (return rỗng).\n"
            "➔ Đáp án đúng là D."
        ),
        (
            "Bài 26.7 (Trang 54 - SBT)",
            "Đề bài: Hàm sau có ý nghĩa gì?\n"
            "def h(x, y):\n"
            "    if x > y:\n"
            "        return x\n"
            "    else:\n"
            "        return x + y",
            "Phân tích giải thuật & Kết quả (Trang 125 SBT):\n"
            "• Khảo sát luồng điều kiện: Nếu tham số x lớn hơn y, hàm lập tức trả về giá trị x. Ngược lại (khi x <= y), hàm thực hiện cộng x với y và trả về tổng x + y.\n"
            "• Kết luận: Hàm trả lại x nếu x là số lớn hơn y, ngược lại trả về tổng của x và y."
        ),
        (
            "Bài 26.8 (Trang 54 - SBT)",
            "Đề bài: Hàm sau có ý nghĩa gì?\n"
            "def msg(s):\n"
            "    return s[::-1]",
            "Phân tích giải thuật & Kết quả (Trang 125 SBT):\n"
            "• Kỹ thuật lát cắt (slicing) s[::-1] với bước nhảy (step) bằng -1 có tác dụng đảo ngược thứ tự các phần tử từ cuối lên đầu.\n"
            "• Kết luận: Hàm nhận đối số s (xâu kí tự hoặc danh sách) và trả về xâu (hoặc danh sách) đảo ngược của s."
        ),
        (
            "Bài 26.9 (Trang 54 - SBT)",
            "Đề bài: Viết hàm nhập số nguyên n từ bàn phím. Hàm sẽ trả lại số đã nhập.",
            "Phân tích giải thuật & Mã nguồn (Trang 125 SBT):\n"
            "• Đóng gói thao tác input() và ép kiểu int() vào thân hàm, sau đó dùng lệnh return n để trả giá trị về cho chương trình gọi.\n\n"
            "Mã nguồn Python mẫu:\n"
            "def NhapDL():\n"
            "    n = int(input('Nhập số nguyên n: '))\n"
            "    return n\n\n"
            "# Kiểm thử hàm:\n"
            "x = NhapDL()\n"
            "print('Số bạn vừa nhập là:', x)"
        ),
        (
            "Bài 26.10 (Trang 54 - SBT)",
            "Đề bài: Hàm sau thực hiện công việc gì?\n"
            "def func(n):\n"
            "    c = 0\n"
            "    for k in range(2, n):\n"
            "        if n % k == 0:\n"
            "            c = c + 1\n"
            "    return c",
            "Phân tích giải thuật & Kết quả (Trang 125 SBT):\n"
            "• Biến c khởi tạo bằng 0 để đếm.\n"
            "• Vòng lặp for k in range(2, n) duyệt qua các số nguyên từ 2 đến n-1.\n"
            "• Nếu n chia hết cho k (n % k == 0) thì k chính là một ước số của n.\n"
            "• Do không xét 1 và n, c chính là số lượng các ước số thực sự khác 1 và n của số nguyên n.\n"
            "• Kết luận: Hàm trả lại số các ước số thực sự của n, không tính 1 và chính nó."
        ),
        (
            "Bài 26.11 (Trang 55 - SBT)",
            "Đề bài: Hàm sau thực hiện công việc gì?\n"
            "def func(n):\n"
            "    c = 0\n"
            "    for k in range(1, n):\n"
            "        if n % k == 0:\n"
            "            c = c + k\n"
            "    return c",
            "Phân tích giải thuật & Kết quả (Trang 125 SBT):\n"
            "• Biến c khởi tạo bằng 0 để tính tổng tích luỹ.\n"
            "• Vòng lặp duyệt k từ 1 đến n-1; mỗi khi n chia hết cho k thì cộng dồn k vào c (c = c + k).\n"
            "• Kết luận: Hàm trả lại tổng các ước số thực sự của n, tính cả 1 (nhưng không tính chính nó n).\n"
            "• Ý nghĩa toán học mở rộng: Nếu func(n) == n thì n được gọi là 'Số hoàn hảo' (Perfect number, ví dụ 6 = 1 + 2 + 3, 28 = 1 + 2 + 4 + 7 + 14)."
        ),
        (
            "Bài 26.12 (Trang 55 - SBT)",
            "Đề bài: Viết hàm số Number() có tính năng sau:\n"
            "- Tham số của hàm là dãy các số nguyên A.\n"
            "- Hàm sẽ trả lại giá trị là 2 số p, q với ý nghĩa sau: p - số các số chẵn của dãy A, q - số các số lẻ của dãy A.",
            "Phân tích giải thuật & Mã nguồn (Trang 125-126 SBT):\n"
            "• Khởi tạo 2 biến đếm p = 0 (chẵn) và q = 0 (lẻ).\n"
            "• Dùng vòng lặp for duyệt từng phần tử n trong dãy A. Nếu n % 2 == 0 tăng p lên 1, ngược lại tăng q lên 1.\n"
            "• Trả về đồng thời 2 giá trị: return p, q.\n\n"
            "Mã nguồn Python mẫu:\n"
            "def Number(A):\n"
            "    p = 0\n"
            "    q = 0\n"
            "    for n in A:\n"
            "        if n % 2 == 0:\n"
            "            p = p + 1\n"
            "        else:\n"
            "            q = q + 1\n"
            "    return p, q\n\n"
            "# Chương trình kiểm thử:\n"
            "A = [10, 3, 7, 8, 12, 15, 20]\n"
            "so_chan, so_le = Number(A)\n"
            "print(f'Dãy {A} có {so_chan} số chẵn và {so_le} số lẻ.')"
        )
    ]

    for title, q_content, ans_content in sbt_exercises:
        engine.add_subsection_header("•", title)
        engine.add_paragraph_body(q_content)
        engine.add_callout_box("HƯỚNG DẪN THUẬT TOÁN & MÃ NGUỒN", ans_content)

    # VI. RUBRICS ĐÁNH GIÁ
    engine.add_section_header("VI", "Bảng tiêu chí đánh giá kết quả học tập (Rubrics)")
    rubric_headers = ["Tiêu chí", "Mức 1 (Chưa đạt)", "Mức 2 (Đạt)", "Mức 3 (Khá)", "Mức 4 (Tốt)"]
    rubric_rows = [
        [
            "Cú pháp định nghĩa hàm",
            "Chưa nắm được từ khoá def, sai thụt lề liên tục",
            "Viết đúng cú pháp def nhưng hay quên dấu hai chấm : hoặc thụt lề sai",
            "Khai báo hàm đúng cú pháp, thụt lề chuẩn xác",
            "Khai báo hàm hoàn hảo, đặt tên gợi nhớ chuẩn PEP 8 và có docstring"
        ],
        [
            "Sử dụng lệnh return",
            "Không hiểu vai trò của return, nhầm lẫn với print",
            "Sử dụng được return đơn giản cho hàm trả về 1 giá trị",
            "Phân biệt rành mạch hàm void và hàm return; làm chủ nhiều return",
            "Sử dụng thuần thục return trả về đa giá trị (tuple) và xử lý gọn gàng"
        ],
        [
            "Giải bài tập số học SBT",
            "Chưa viết được hàm theo yêu cầu đề bài",
            "Viết được hàm NhapDL() và hàm đếm ước số cơ bản",
            "Hoàn thành tốt các hàm tính ước số, tổng ước và Number(A)",
            "Tối ưu hoá thuật toán duyệt ước số (duyệt đến căn bậc 2) và ứng dụng linh hoạt"
        ]
    ]
    engine.add_comparison_table(rubric_headers, rubric_rows)

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-26-ham-trong-python.docx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong KHDN Word tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai26_document()
