# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 31: Thực hành viết chương trình đơn giản
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm phát triển phẩm chất - năng lực
và 10 bài tập SBT được biên soạn công phu kèm mã nguồn Python hoàn chỉnh.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_bai31_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 10 - Bài 31",
        subtitle="Thực hành viết chương trình đơn giản"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 31",
        lesson_name="Thực hành viết chương trình đơn giản",
        topic="Chủ đề 5: Giải quyết vấn đề với sự trợ giúp của máy tính (Lập trình Python)",
        duration="02 tiết (90 phút)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Tổng hợp, kết nối và vận dụng toàn diện các cấu trúc điều khiển (tuần tự, rẽ nhánh if-elif-else, lặp for và while) vào giải quyết các bài toán thực tiễn.", "•")
    engine.add_paragraph_body("Nắm vững kỹ thuật lập trình phòng thủ: kiểm soát tính hợp lệ của dữ liệu đầu vào (Input Validation) bằng vòng lặp while kết hợp điều kiện biên (SBT 31.1).", "•")
    engine.add_paragraph_body("Làm chủ kỹ thuật thiết kế module (hàm con) và định dạng xuất dữ liệu chuyên nghiệp (căn lề, tạo cột bảng cửu chương cân đối - SBT 31.3).", "•")
    engine.add_paragraph_body("Cài đặt thành công các thuật toán kinh điển trong khoa học máy tính: Sắp xếp chèn (Insertion sort), Thuật toán Euclid tìm UCLN, Phân tích thừa số nguyên tố, và Quy hoạch động tìm đoạn con liên tiếp có tổng lớn nhất (SBT 31.2, 31.8, 31.9, 31.10).", "•")
    engine.add_paragraph_body("Vận dụng linh hoạt các phương thức xử lý xâu (split, join, phân loại ký tự) và danh sách (slicing, duyệt tìm mẫu con - SBT 31.4, 31.5, 31.6).", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa): Phân tích được luồng thực thi của chương trình phức tạp có chứa nhiều vòng lặp lồng nhau và nhiều hàm phối hợp.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc): Sử dụng thành thạo môi trường lập trình Python để viết mã, chạy thử, in trung gian gỡ lỗi (debugging) và tối ưu hóa giải thuật.", "•")
    engine.add_paragraph_body("Năng lực giải quyết vấn đề và sáng tạo: Chuyển đổi mô hình bài toán đời sống (quản lý học sinh, kiểm soát ngày tháng năm nhuận, tối ưu lộ trình du lịch) thành thuật toán máy tính chính xác.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự phát hiện và sửa các lỗi sai logic tinh vi (ví dụ nhầm lẫn điều kiện biên j >= 0 trong thuật toán sắp xếp chèn).", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Tính cẩn trọng, tỉ mỉ và tư duy logic chặt chẽ trong từng dòng lệnh.", "•")
    engine.add_paragraph_body("Tác phong làm việc khoa học, kiên trì theo dõi biến và gỡ lỗi tới khi chương trình chạy đúng với 100% các bộ dữ liệu thử nghiệm.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Máy tính giáo viên kết nối TV/máy chiếu, bài giảng PowerPoint Bài 31, môi trường Python 3.10+ (IDLE/VS Code), phiếu học tập số 1 và số 2.", "• Đối với giáo viên:")
    engine.add_paragraph_body("Sách giáo khoa, sách bài tập Tin học 10 Kết nối tri thức; máy tính học sinh cài sẵn Python.", "• Đối với học sinh:")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động: Thách thức xây dựng chương trình thực tế (10 phút)")
    engine.add_paragraph_body("Tạo xung đột nhận thức về việc viết code đúng cú pháp nhưng chương trình lại cho ra kết quả phi lý do thiếu cơ chế kiểm soát đầu vào.", "a) Mục tiêu:")
    engine.add_paragraph_body("GV trình chiếu chương trình tính chu vi và diện tích hình chữ nhật: nhập chiều dài a, chiều rộng b; khi nhập số âm a = -8 và b = 15, chương trình vẫn thản nhiên tính ra diện tích là -120. GV đặt câu hỏi: 'Tại sao code không hề báo lỗi nhưng kết quả lại vô nghĩa? Làm thế nào để phần mềm bắt buộc người dùng nhập lại khi nhập sai?'.", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh phát hiện sự cần thiết của vòng lặp kiểm tra tính hợp lệ dữ liệu (Input Validation) bằng cấu trúc while kết hợp điều kiện biên.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV chuẩn hóa: Một chương trình hoàn chỉnh trong thực tế bắt buộc phải có cơ chế phòng thủ dữ liệu đầu vào và định dạng kết quả chuyên nghiệp. Dẫn dắt vào 'Bài 31: Thực hành viết chương trình đơn giản'.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức & Kỹ năng thực hành
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức & Kỹ năng thực hành (45 phút)")
    engine.add_paragraph_body(
        "Giáo viên hướng dẫn và tổ chức cho học sinh khám phá 4 trụ cột phát triển chương trình thực tế:\n"
        "1. Kỹ thuật kiểm soát đầu vào (Input Validation - SBT 31.1): Vòng lặp while a <= 0 bắt người dùng nhập lại khi a không dương.\n"
        "2. Kỹ thuật định dạng ma trận đầu ra (Output Formatting - SBT 31.3): Thiết kế hàm st(num) và space(k) để in bảng cửu chương 2 hàng x 5 cột thẳng hàng.\n"
        "3. Kỹ thuật xử lý cấu trúc dữ liệu chuỗi và danh sách (SBT 31.4, 31.6): Kỹ thuật split(), join() tách họ tên và kỹ thuật cắt lát A[i:i+3] tìm mẫu.\n"
        "4. Cài đặt thuật toán & Gỡ lỗi bằng printline (SBT 31.2, 31.10): Cài đặt sắp xếp chèn, theo dõi biến để nhận ra lỗi điều kiện biên j >= 0; thuật toán tìm dãy con có tổng lớn nhất.",
        "a) Nội dung trọng tâm:"
    )
    engine.add_paragraph_body("Vở ghi kiến thức của học sinh, mã nguồn thực hành các hàm kiểm tra nhập liệu, hàm in bảng cửu chương và thuật toán sắp xếp chèn.", "b) Sản phẩm:")
    engine.add_paragraph_body("GV trình chiếu slide, giải thích cơ chế hàm hỗ trợ; tổ chức cho học sinh gõ code, thử nghiệm nhập dữ liệu sai lệch để kiểm chứng cơ chế phòng thủ.", "c) Tổ chức thực hiện:")

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập (25 phút)")
    engine.add_paragraph_body("Khắc sâu kiến thức thông qua các bài tập phân loại ký tự (SBT 31.5), tính năm nhuận (SBT 31.7) và thuật toán Euclid tìm UCLN (SBT 31.8).", "a) Mục tiêu:")
    engine.add_paragraph_body("Học sinh thực hiện Phiếu học tập số 1 gồm: Cài đặt hàm đếm số năm nhuận Tinh_nhuan(Y1, Y2), hàm UCLN(a, b), và chương trình phân loại xâu ký tự dồn chữ số sang trái, chữ cái sang phải.", "b) Nội dung:")
    engine.add_paragraph_body("Các file mã nguồn Python: nhuan.py, ucln.py, phan_loai_xau.py chạy chính xác trên máy tính cá nhân.", "c) Sản phẩm:")
    engine.add_paragraph_body("Học sinh làm việc cá nhân -> GV quan sát, trợ giúp các bạn còn gặp lỗi cú pháp -> Đánh giá chéo kết quả giữa các nhóm học sinh.", "d) Tổ chức thực hiện:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng và Mở rộng (10 phút)")
    engine.add_paragraph_body("Học sinh vận dụng kiến thức bài học để giải quyết bài toán quản lý danh sách học sinh và bài toán tìm đoạn con du lịch có tổng lớn nhất (SBT 31.10).", "a) Mục tiêu:")
    engine.add_paragraph_body("Cài đặt bài toán tìm đoạn con liên tục A[i ... j] có tổng lớn nhất (Maximum Subarray Sum) với dãy đánh giá địa điểm du lịch.", "b) Nội dung:")
    engine.add_paragraph_body("Chương trình Python hoàn chỉnh giải bài toán tối ưu và in ra chỉ số imax, jmax cùng giá trị Smax.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV giao nhiệm vụ về nhà (SBT 31.1 đến 31.10) và hướng dẫn chuẩn bị Bài 32: 'Ôn tập lập trình Python'.", "d) Tổ chức thực hiện:")

    # IV. RUBRIC ĐÁNH GIÁ THEO CV 5512
    engine.add_section_header("IV", "Bảng tiêu chí đánh giá năng lực thực hành (Rubric theo CV 5512)")
    
    rubric_headers = ["Tiêu chí đánh giá", "Mức 1 (Chưa đạt)", "Mức 2 (Đạt)", "Mức 3 (Khá)", "Mức 4 (Tốt)"]
    rubric_rows = [
        [
            "Kiểm soát dữ liệu đầu vào (Input Validation)",
            "Không kiểm tra dữ liệu, chương trình văng lỗi khi nhập sai.",
            "Chỉ dùng lệnh if cảnh báo nhưng chưa bắt người dùng nhập lại.",
            "Sử dụng vòng lặp while kiểm tra được điều kiện số dương.",
            "Kiểm soát toàn diện cả lỗi kiểu dữ liệu (try-except) và điều kiện miền giá trị số học."
        ],
        [
            "Thiết kế thuật toán & Xử lý mảng/chuỗi",
            "Không áp dụng được các phương thức xâu và mảng vào bài toán.",
            "Áp dụng được hàm cơ bản nhưng mã nguồn rườm rà, lặp lại nhiều lần.",
            "Cài đặt đúng các thuật toán (sắp xếp chèn, Euclid, tách chuỗi split).",
            "Tổ chức mã nguồn thành các hàm độc lập, thuật toán tối ưu và trình bày sáng sủa."
        ],
        [
            "Kỹ năng gỡ lỗi (Debugging)",
            "Không biết tìm nguyên nhân khi chương trình chạy sai kết quả.",
            "Biết chương trình sai nhưng thụ động chờ giáo viên sửa hộ.",
            "Tự đặt được các lệnh in trung gian printline để theo dõi biến.",
            "Sử dụng thành thạo Breakpoint và Debugger, phát hiện chính xác lỗi biên j >= 0."
        ],
        [
            "Trình bày kết quả & Báo cáo",
            "Màn hình xuất kết quả lộn xộn, khó hiểu.",
            "In được kết quả nhưng chưa căn lề, các cột bị lệch hàng.",
            "Định dạng bảng cột rõ ràng bằng các hàm hỗ trợ st() và khoảng trắng.",
            "Giao diện dòng lệnh đẹp mắt, chuyên nghiệp như phần mềm thương mại."
        ]
    ]
    engine.add_comparison_table(rubric_headers, rubric_rows)

    # V. HƯỚNG DẪN GIẢI CHI TIẾT 10 BÀI TẬP TRONG SÁCH BÀI TẬP (SBT 31.1 - 31.10)
    engine.add_section_header("V", "Hệ thống bài tập Sách bài tập (SBT Tin học 10 KNTT - Trang 63-66)")
    engine.add_paragraph_body("Dưới đây là toàn bộ 10 bài tập trong SBT Tin học 10 Kết nối tri thức, kèm phân tích thuật toán và mã nguồn mẫu được chú thích đầy đủ, đối chiếu chính xác với đáp án tác giả SGK (Trang 131-136):")

    sbt_exercises = [
        (
            "Bài tập 31.1 (Trang 63 SBT) - Kiểm soát nhập số thực dương",
            "Yêu cầu: Viết chương trình yêu cầu nhập số thực dương a từ bàn phím. Kiểm soát lỗi nhập: "
            "Nếu số đã nhập nhỏ hơn hoặc bằng 0 thì thông báo: 'Nhập sai, số a phải lớn hơn 0. Hãy nhập lại.'. "
            "Chương trình cần kiểm soát lỗi nhập cho đến khi nào nhập đúng thì thôi.",
            "Phân tích thuật toán:\n"
            "Để bắt người dùng nhập lại liên tục khi dữ liệu chưa hợp lệ, ta sử dụng vòng lặp while với điều kiện lặp là a <= 0. "
            "Khi người dùng nhập đúng một số thực dương (a > 0), điều kiện vòng lặp trở thành False và chương trình sẽ thoát khỏi vòng lặp.\n\n"
            "Mã nguồn Python chuẩn:\n"
            "a = float(input('Nhập số thực dương a: '))\n"
            "while a <= 0:\n"
            "    print('Nhập sai, số a phải lớn hơn 0. Hãy nhập lại.')\n"
            "    a = float(input('Nhập số thực dương a: '))\n"
            "print('Đã nhập thành công số thực dương a =', a)"
        ),
        (
            "Bài tập 31.2 (Trang 63-64 SBT) - Thuật toán sắp xếp chèn và kỹ thuật gỡ lỗi Printline",
            "Yêu cầu: Cho trước dãy số A = [5, 1, 8, 4, 2]. Đoạn mã sắp xếp chèn ban đầu dùng vòng lặp:\n"
            "while j > 0 and A[j] > A[j+1]:\n"
            "Hãy kiểm thử chương trình bằng công cụ printline in giá trị trung gian, tìm ra lỗi và sửa lại cho chạy đúng.",
            "Phân tích lỗi và thuật toán:\n"
            "1. Kết quả chạy chương trình ban đầu với printline cho thấy: Sau vòng lặp k=1, phần tử số 1 chưa được dịch chuyển về vị trí đầu dãy A[0]. Kết quả cuối cùng là [5, 1, 2, 4, 8] - dãy chưa được sắp xếp xong!\n"
            "2. Nguyên nhân: Khi j giảm về 0, điều kiện j > 0 trở thành False nên vòng lặp dừng ngay lập tức, bỏ qua việc so sánh và tráo đổi giữa A[0] và A[1].\n"
            "3. Sửa lỗi: Đổi điều kiện lặp thành while j >= 0 and A[j] > A[j+1]:\n\n"
            "Mã nguồn Python hoàn chỉnh:\n"
            "dayA = [5, 1, 8, 4, 2]\n"
            "def sap_xep(A):\n"
            "    n = len(A)\n"
            "    for k in range(1, n):\n"
            "        print('Vòng', k, 'số đang xét:', A[k], end=' ')\n"
            "        j = k - 1\n"
            "        while j >= 0 and A[j] > A[j+1]: # Đã sửa thành j >= 0\n"
            "            A[j], A[j+1] = A[j+1], A[j]\n"
            "            j = j - 1\n"
            "        print(A)\n\n"
            "A = dayA.copy()\n"
            "print('Dãy gốc:', dayA)\n"
            "sap_xep(A)\n"
            "print('Dãy đích sau khi sắp xếp:', A)"
        ),
        (
            "Bài tập 31.3 (Trang 64 SBT) - In bảng cửu chương dạng khối 2 hàng x 5 cột cân đối",
            "Yêu cầu: Viết chương trình in bảng cửu chương ra màn hình thành 10 khối gồm 2 hàng, mỗi hàng chứa 5 cột bảng cửu chương. "
            "Yêu cầu căn chỉnh thẳng cột, đều đặn và đẹp mắt.",
            "Phân tích thuật toán & Thiết kế hàm hỗ trợ:\n"
            "1. Hàm st(num): Nếu số có 1 chữ số (< 10), chèn thêm 1 khoảng trắng phía trước để mọi số đều chiếm ít nhất 2 vị trí ký tự.\n"
            "2. Hàm space(k): Trả về chuỗi gồm k dấu cách để phân tách khoảng cách giữa các khối bảng cửu chương.\n"
            "3. Hàng thứ nhất in bảng 1 đến 5 (j chạy từ 1 đến 5). Hàng thứ hai in bảng 6 đến 10 (j chạy từ 6 đến 10).\n\n"
            "Mã nguồn Python chuẩn:\n"
            "def st(n):\n"
            "    return ' ' + str(n) if n < 10 else str(n)\n\n"
            "def space(k):\n"
            "    return ' ' * k\n\n"
            "def printBCC():\n"
            "    # Hàng 1: Bảng cửu chương từ 1 đến 5\n"
            "    for h in range(10):\n"
            "        i = h + 1\n"
            "        for j in range(1, 6):\n"
            "            print(st(j) + ' x ' + st(i) + ' = ' + st(i*j) + space(2), end=' ')\n"
            "        print()\n"
            "    print()\n"
            "    # Hàng 2: Bảng cửu chương từ 6 đến 10\n"
            "    for h in range(10):\n"
            "        i = h + 1\n"
            "        for j in range(6, 11):\n"
            "            print(st(j) + ' x ' + st(i) + ' = ' + st(i*j) + space(2), end=' ')\n"
            "        print()\n\n"
            "# Chương trình chính\n"
            "printBCC()"
        ),
        (
            "Bài tập 31.4 (Trang 64 SBT) - Tìm vị trí xuất hiện đầu tiên của mẫu con 3 số liên tiếp",
            "Yêu cầu: Cho trước dãy số bất kì A. Hãy viết chương trình tìm và chỉ ra vị trí đầu tiên của dãy A mà 3 số hạng liên tiếp "
            "có giá trị là 1, 2, 3 (tổng quát với mẫu 3 số p, q, s bất kì). Nếu tìm thấy thì in vị trí, không thấy thì in 'không tìm thấy mẫu'.",
            "Phân tích thuật toán:\n"
            "Ta có 2 cách tiếp cận:\n"
            "- Cách 1: Sử dụng biểu thức logic: A[i] == p and A[i+1] == q and A[i+2] == s.\n"
            "- Cách 2: Sử dụng so sánh vùng chỉ số (slicing): A[i : i+3] == [p, q, s].\n"
            "Biến pkq khởi tạo bằng -1 để đánh dấu. Duyệt i từ 0 đến len(A) - 3.\n\n"
            "Mã nguồn Python chuẩn:\n"
            "A = [0, 4, 0, 1, 2, 3, 8, 9, 0, 1, 2, 3, 17, -16, 0, 1, 2]\n"
            "p = [1, 2, 3]\n"
            "pkq = -1\n"
            "i = 0\n"
            "while i <= len(A) - 3 and pkq == -1:\n"
            "    if A[i : i+3] == p:\n"
            "        pkq = i\n"
            "    else:\n"
            "        i = i + 1\n\n"
            "if pkq >= 0:\n"
            "    print('Tìm thấy mẫu', p, 'tại vị trí chỉ số:', pkq)\n"
            "else:\n"
            "    print('Không tìm thấy mẫu', p)"
        ),
        (
            "Bài tập 31.5 (Trang 65 SBT) - Phân loại và sắp xếp xâu ký tự",
            "Yêu cầu: Viết chương trình nhập một xâu kí tự bất kì từ bàn phím. Cần sắp xếp lại: các chữ số thì dồn sang trái, "
            "các chữ cái tiếng Anh thì dồn sang phải xâu, các kí tự khác thì giữ nguyên vị trí tương đối.",
            "Phân tích thuật toán:\n"
            "Duyệt qua từng ký tự ch của xâu gốc S và phân loại vào 3 xâu trung gian:\n"
            "- s_tr: gom các chữ số ('0' <= ch <= '9').\n"
            "- s_ph: gom các chữ cái tiếng Anh ('a' <= ch <= 'z' hoặc 'A' <= ch <= 'Z').\n"
            "- s_gi: gom các ký tự còn lại (dấu cách, dấu câu, ký hiệu đặc biệt).\n"
            "Kết quả cuối cùng là phép ghép chuỗi: Skq = s_tr + s_gi + s_ph.\n\n"
            "Mã nguồn Python chuẩn:\n"
            "S = input('Nhập xâu kí tự bất kì: ')\n"
            "s_tr = ''\n"
            "s_ph = ''\n"
            "s_gi = ''\n"
            "for ch in S:\n"
            "    if '0' <= ch <= '9':\n"
            "        s_tr = s_tr + ch\n"
            "    elif ('a' <= ch <= 'z') or ('A' <= ch <= 'Z'):\n"
            "        s_ph = s_ph + ch\n"
            "    else:\n"
            "        s_gi = s_gi + ch\n"
            "Skq = s_tr + s_gi + s_ph\n"
            "print('Xâu kết quả:', Skq)"
        ),
        (
            "Bài tập 31.6 (Trang 65 SBT) - Tách Tên và Họ đệm của danh sách học sinh",
            "Yêu cầu: Viết chương trình nhập số tự nhiên n, sau đó nhập n họ tên đầy đủ học sinh trong lớp. "
            "Khi kết thúc in ra danh sách học sinh với 2 cột: cột 1 là tên, cột 2 là họ đệm của học sinh này.",
            "Phân tích thuật toán:\n"
            "Sử dụng phương thức split() để tách chuỗi họ tên thành danh sách các từ sline.\n"
            "- Tên học sinh là từ cuối cùng: sline[-1].\n"
            "- Họ đệm là các từ phía trước ghép lại: ' '.join(sline[:-1]).\n\n"
            "Mã nguồn Python chuẩn:\n"
            "n = int(input('Nhập số học sinh trong lớp: '))\n"
            "ten = []\n"
            "hodem = []\n"
            "for i in range(n):\n"
            "    s = input('Nhập họ tên học sinh thứ ' + str(i+1) + ': ')\n"
            "    sline = s.split()\n"
            "    m = len(sline) - 1\n"
            "    ten.append(sline[m])\n"
            "    del sline[m]\n"
            "    hodem.append(' '.join(sline))\n\n"
            "print('\\nDanh sách học sinh (Cột 1: Tên | Cột 2: Họ đệm):')\n"
            "for i in range(n):\n"
            "    print(f'{ten[i]:<15} | {hodem[i]}')"
        ),
        (
            "Bài tập 31.7 (Trang 65 SBT) - Đếm số năm nhuận trong khoảng thời gian [Y1, Y2]",
            "Yêu cầu: Nhập hai số tự nhiên Y1, Y2 là số năm (Y2 > Y1). Tính xem trong khoảng từ năm Y1 đến năm Y2 "
            "có bao nhiêu năm nhuận. Áp dụng tính xem trong thế kỉ XXI (2001 đến 2100) có bao nhiêu năm nhuận.",
            "Phân tích thuật toán:\n"
            "Năm dương lịch là năm nhuận nếu: chia hết cho 400 HOẶC (chia hết cho 4 và không chia hết cho 100).\n"
            "Duyệt biến year từ Y1 đến Y2 và đếm số lượng năm thỏa mãn.\n\n"
            "Mã nguồn Python chuẩn:\n"
            "def nhuan(year):\n"
            "    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):\n"
            "        return True\n"
            "    return False\n\n"
            "def Tinh_nhuan(Y1, Y2):\n"
            "    count = 0\n"
            "    for year in range(Y1, Y2 + 1):\n"
            "        if nhuan(year):\n"
            "            count += 1\n"
            "    return count\n\n"
            "Y1 = int(input('Nhập năm đầu Y1: '))\n"
            "Y2 = int(input('Nhập năm cuối Y2: '))\n"
            "print(f'Từ năm {Y1} đến năm {Y2} có {Tinh_nhuan(Y1, Y2)} năm nhuận.')\n"
            "# Áp dụng thế kỉ XXI (2001 - 2100):\n"
            "print('Số năm nhuận trong thế kỉ XXI (2001-2100) là:', Tinh_nhuan(2001, 2100))"
        ),
        (
            "Bài tập 31.8 (Trang 65 SBT) - Cài đặt hàm tính Ước chung lớn nhất (Euclid)",
            "Yêu cầu: Cho biết UCLN(a, b) = UCLN(b, a % b) nếu b > 0 và UCLN(a, 0) = a. "
            "Hãy viết chương trình nhập hai số a, b và tính UCLN của a và b.",
            "Phân tích thuật toán:\n"
            "Sử dụng thuật toán Euclid lặp: Trong khi b > 0, ta lấy số dư r = a % b, sau đó gán a = b và b = r. "
            "Khi b = 0, vòng lặp dừng và giá trị của a chính là ước chung lớn nhất.\n\n"
            "Mã nguồn Python chuẩn:\n"
            "def UCLN(a, b):\n"
            "    while b > 0:\n"
            "        r = a % b\n"
            "        a = b\n"
            "        b = r\n"
            "    return a\n\n"
            "a = int(input('Nhập số nguyên dương a: '))\n"
            "b = int(input('Nhập số nguyên dương b: '))\n"
            "print(f'Ước chung lớn nhất của {a} và {b} là: {UCLN(a, b)}')"
        ),
        (
            "Bài tập 31.9 (Trang 65 SBT) - In tất cả các ước số nguyên tố khác nhau của n",
            "Yêu cầu: Viết chương trình nhập số tự nhiên n > 1, sau đó in ra tất cả các ước số nguyên tố khác nhau của n "
            "theo hàng ngang trên màn hình (Ví dụ: n = 10 in ra 2 5; n = 12 in ra 2 3).",
            "Phân tích thuật toán:\n"
            "Yêu cầu bài toán là mỗi ước số nguyên tố chỉ in MỘT LẦN duy nhất. Do đó, khi tìm được ước nguyên tố k của n "
            "(bắt đầu từ k = 2), ta in k ra màn hình, sau đó dùng vòng lặp while n % k == 0: n = n // k để chia triệt để n cho k, "
            "sau đó tăng k lên kiểm tra tiếp.\n\n"
            "Mã nguồn Python chuẩn:\n"
            "n = int(input('Nhập số tự nhiên n > 1: '))\n"
            "print(f'{n}:', end=' ')\n"
            "k = 2\n"
            "while n > 1:\n"
            "    if n % k == 0:\n"
            "        print(k, end=' ')\n"
            "        while n % k == 0:\n"
            "            n = n // k\n"
            "    k = k + 1\n"
            "print()"
        ),
        (
            "Bài tập 31.10 (Trang 65-66 SBT) - Bài toán tìm tổng con liên tục lớn nhất (Maximum Subarray)",
            "Yêu cầu: Cho trước dãy các đánh giá điểm n địa điểm du lịch A = [1, 7, -5, -9, 3, -1, 10, -6, 5]. "
            "Hãy thiết kế chương trình tìm một đoạn con liên tục A[i ... j] sao cho tổng các phần tử đạt giá trị lớn nhất.",
            "Phân tích thuật toán:\n"
            "Đặt S(i, j) = A[i] + A[i+1] + ... + A[j]. Ta duyệt mọi cặp chỉ số 0 <= i <= j < n. "
            "Khởi tạo Smax = A[0], imax = 0, jmax = 0. "
            "Với mỗi chỉ số bắt đầu i, ta duyệt j từ i đến n-1, cộng dồn phần tử A[j] vào biến tổng S. "
            "Nếu S > Smax, ta cập nhật lại Smax = S, imax = i, jmax = j.\n\n"
            "Mã nguồn Python chuẩn:\n"
            "A = [1, 7, -5, -9, 3, -1, 10, -6, 5]\n"
            "n = len(A)\n"
            "imax = 0\n"
            "jmax = 0\n"
            "Smax = A[0]\n\n"
            "for i in range(n):\n"
            "    S = 0\n"
            "    for j in range(i, n):\n"
            "        S = S + A[j]\n"
            "        if S > Smax:\n"
            "            Smax = S\n"
            "            imax = i\n"
            "            jmax = j\n\n"
            "print('Chương trình du lịch tối ưu có tổng điểm:', Smax)\n"
            "print(f'Đoạn con từ chỉ số {imax} đến {jmax}:', end=' ')\n"
            "for k in range(imax, jmax + 1):\n"
            "    print(A[k], end=' ')\n"
            "print()"
        )
    ]

    for title, q_content, ans_content in sbt_exercises:
        engine.add_subsection_header("•", title)
        engine.add_paragraph_body(q_content)
        engine.add_callout_box("HƯỚNG DẪN THUẬT TOÁN & MÃ NGUỒN", ans_content)

    # Lưu file Word
    output_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "lessons", "lop-10"))
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "bai-31-thuc-hanh-viet-chuong-trinh-don-gian.docx")
    engine.save(output_path)
    print(f"[OK] Da tao thanh cong ke hoach bai day Word tai: {output_path}")

if __name__ == "__main__":
    create_bai31_document()
