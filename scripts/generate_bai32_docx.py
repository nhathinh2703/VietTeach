# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 32: Ôn tập lập trình Python
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm phát triển phẩm chất - năng lực
và 10 bài tập SBT được biên soạn công phu kèm mã nguồn Python hoàn chỉnh.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_bai32_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 10 - Bài 32",
        subtitle="Ôn tập lập trình Python"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 32",
        lesson_name="Ôn tập lập trình Python",
        topic="Chủ đề 5: Giải quyết vấn đề với sự trợ giúp của máy tính (Lập trình Python)",
        duration="02 tiết (90 phút)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Hệ thống hóa toàn bộ các kiến thức cốt lõi của Chủ đề 5: Khái niệm biến, các kiểu dữ liệu cơ bản (số nguyên, số thực, lôgic, xâu kí tự, danh sách mảng), cấu trúc rẽ nhánh if-elif-else, cấu trúc lặp for và while, lập trình hàm với tham số và giá trị trả về, phạm vi của biến, các loại lỗi lập trình và phương pháp gỡ lỗi.", "•")
    engine.add_paragraph_body("Vận dụng thành thạo các phương thức xử lý cấu trúc dữ liệu chuỗi và mảng: split(), join(), slicing [i:j], find(), index().", "•")
    engine.add_paragraph_body("Nâng cấp và cài đặt các thuật toán nâng cao: Tách họ tên (SBT 32.1), Giám sát chuỗi thời gian tìm tháng đột biến sản lượng điện (SBT 32.2), Đếm mẫu chuỗi con có chồng lấn và không chồng lấn (SBT 32.3), Tìm dãy con liên tục bằng nhau dài nhất (SBT 32.4).", "•")
    engine.add_paragraph_body("Chuyển đổi dữ liệu ngày tháng theo chuẩn hệ thống phần mềm bảng tính (SBT 32.5, 32.6), thuật toán sắp xếp học sinh theo thứ tự từ điển tiếng Việt có dấu thanh (SBT 32.7, 32.8).", "•")
    engine.add_paragraph_body("Tối ưu hóa thuật toán số học với cận căn bậc hai sqrt(n) (SBT 32.9) và giải quyết bài toán mô phỏng liên môn Vật lý: Quỹ đạo ném xiên với module math (SBT 32.10).", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa): Hệ thống hóa được bức tranh toàn cảnh về tư duy thuật toán và lập trình có cấu trúc (Structured Programming) trong máy tính.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc): Thiết kế và triển khai được các chương trình có quy mô vừa và lớn, phân chia module rõ ràng, tự kiểm thử và tối ưu hóa thời gian thực thi.", "•")
    engine.add_paragraph_body("Năng lực giải quyết vấn đề và sáng tạo: Vận dụng mô hình toán - lý vào bài toán lập trình mô phỏng thực tế chuyển động ném xiên.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tổng kết được sổ tay kiến thức lập trình Python của cá nhân, tự tin tiếp cận các dự án phần mềm tiếp theo.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Ý thức cẩn thận, kỷ luật và trung thực trong việc lập trình và kiểm thử kết quả.", "•")
    engine.add_paragraph_body("Tư duy logic khoa học, tinh thần kiên trì theo đuổi việc tối ưu thuật toán máy tính.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Máy tính giáo viên kết nối TV/máy chiếu, bài giảng PowerPoint Bài 32, sơ đồ tư duy toàn bộ Chủ đề 5, phiếu học tập ôn tập tổng hợp.", "• Đối với giáo viên:")
    engine.add_paragraph_body("Sách giáo khoa, sách bài tập Tin học 10 Kết nối tri thức; máy tính học sinh cài sẵn Python 3.10+.", "• Đối với học sinh:")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động: Nhìn lại hành trình 17 bài học Chủ đề 5 (10 phút)")
    engine.add_paragraph_body("Tạo động lực tổng kết toàn diện kiến thức, khơi dậy niềm tự hào khi học sinh đã làm chủ được ngôn ngữ lập trình Python từ con số 0.", "a) Mục tiêu:")
    engine.add_paragraph_body("GV trình chiếu dòng thời gian (Timeline) từ Bài 16 đến Bài 31, nêu câu hỏi: 'Hãy kể tên 3 công cụ lập trình mà em thấy ấn tượng nhất? Giữa việc viết các câu lệnh rời rạc và việc xây dựng một phần mềm giải quyết trọn vẹn một bài toán đời sống khác nhau ở điểm nào?'.", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh thảo luận, chia sẻ về sự trưởng thành trong tư duy giải thuật từ các cấu trúc rẽ nhánh, vòng lặp đến việc tự thiết kế hàm và gỡ lỗi.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV chuẩn hóa: Ôn tập tổng kết không chỉ là ghi nhớ lý thuyết, mà là nâng tầm tư duy thuật toán và kỹ năng tối ưu mã nguồn. Dẫn dắt vào 'Bài 32: Ôn tập lập trình Python'.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hệ thống hóa kiến thức cốt lõi
    engine.add_subsection_header("Hoạt động 2:", "Hệ thống hóa kiến thức cốt lõi qua Sơ đồ tư duy (35 phút)")
    engine.add_paragraph_body(
        "Giáo viên cùng học sinh tổng kết 4 cụm kiến thức trọng tâm của Chủ đề 5:\n"
        "1. Cụm Cú pháp & Vào/Ra: Biến, định danh, toán tử số học/logic, ép kiểu, hàm input() và print() với end, sep.\n"
        "2. Cụm Cấu trúc điều khiển: Lệnh rẽ nhánh if-elif-else, vòng lặp for (duyệt dãy/chỉ số), vòng lặp while (điều kiện dừng, phòng thủ dữ liệu).\n"
        "3. Cụm Cấu trúc dữ liệu: Kiểu xâu kí tự (str - bất biến) và Danh sách (list - khả biến), các thao tác cắt lát slicing [start:stop:step], các phương thức append, insert, remove, pop, split, join, find.\n"
        "4. Cụm Kiến trúc Module & Gỡ lỗi: Định nghĩa hàm def, tham số mặc định, giá trị trả về return, phạm vi biến cục bộ và biến toàn cục global; phân biệt lỗi cú pháp, ngoại lệ và lỗi logic; kỹ thuật in trung gian printline và đặt Breakpoint trong IDE.",
        "a) Nội dung trọng tâm:"
    )
    engine.add_paragraph_body("Bản đồ tư duy tóm tắt Chủ đề 5 trong vở học sinh, bảng đối chiếu so sánh xâu và mảng.", "b) Sản phẩm:")
    engine.add_paragraph_body("GV trình chiếu slide, đặt câu hỏi kiểm tra nhanh kiến thức từng cụm; học sinh hoàn thiện sơ đồ tư duy cá nhân.", "c) Tổ chức thực hiện:")

    # Hoạt động 3: Luyện tập giải các bài toán tổng hợp
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập: Thực hành giải các bài toán tổng hợp (30 phút)")
    engine.add_paragraph_body("Vận dụng tổng hợp các cấu trúc vào các bài toán nâng cao từ SBT: tìm tháng đột biến sản lượng điện (32.2), đếm mẫu chuỗi con (32.3), tìm dãy con bằng nhau dài nhất (32.4), và tối ưu hóa nguyên tố bằng căn bậc hai (32.9).", "a) Mục tiêu:")
    engine.add_paragraph_body("Học sinh thực hiện Phiếu học tập số 1 gồm 3 bài toán lập trình trên máy tính:\n"
                              "• Bài 1: Quản lý sản lượng điện và lọc ra tháng đột biến A[k-1] < A[k] and A[k] > A[k+1].\n"
                              "• Bài 2: Cài đặt đếm mẫu chuỗi con có chồng lấn và không chồng lấn.\n"
                              "• Bài 3: Tối ưu hóa hàm kiểm tra nguyên tố với vòng lặp k chạy đến int(sqrt(n)).", "b) Nội dung:")
    engine.add_paragraph_body("Mã nguồn chạy đúng của các bài tập được lưu trên máy học sinh.", "c) Sản phẩm:")
    engine.add_paragraph_body("Học sinh lập trình cá nhân -> Thảo luận nhóm đôi tối ưu hóa code -> GV chọn 1 nhóm trình chiếu mã nguồn và phân tích độ phức tạp thời gian.", "d) Tổ chức thực hiện:")

    # Hoạt động 4: Vận dụng liên môn
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng: Dự án mô phỏng Vật lý liên môn (15 phút)")
    engine.add_paragraph_body("Tích hợp tri thức Tin học và Vật lý 10: Mô phỏng chuyển động ném xiên của vật thể trong không gian lý tưởng (SBT 32.10).", "a) Mục tiêu:")
    engine.add_paragraph_body("Cài đặt chương trình flyingrocket.py: Nhập vận tốc ném v, góc ném alpha (độ), độ cao ban đầu h; sử dụng module math để tính thời gian bay T, độ cao cực đại H, và khoảng cách ném xa L.", "b) Nội dung:")
    engine.add_paragraph_body("Chương trình mô phỏng hoàn chỉnh cho kết quả chính xác, giao diện xuất kết quả rõ ràng.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV hướng dẫn công thức phân tích chuyển động theo trục Ox và Oy; học sinh hoàn thiện mã nguồn và nộp bài.", "d) Tổ chức thực hiện:")

    # IV. RUBRIC ĐÁNH GIÁ THEO CV 5512
    engine.add_section_header("IV", "Bảng tiêu chí đánh giá năng lực lập trình tổng hợp (Rubric theo CV 5512)")
    
    rubric_headers = ["Tiêu chí đánh giá", "Mức 1 (Chưa đạt)", "Mức 2 (Đạt)", "Mức 3 (Khá)", "Mức 4 (Tốt)"]
    rubric_rows = [
        [
            "Nắm vững cú pháp & Cấu trúc điều khiển",
            "Còn nhầm lẫn giữa vòng lặp for và while, sai cú pháp if-else.",
            "Viết đúng cú pháp cơ bản nhưng chưa kết hợp được vòng lặp lồng nhau.",
            "Kết hợp nhuần nhuyễn các cấu trúc điều khiển giải quyết trọn vẹn bài toán.",
            "Lựa chọn cấu trúc điều khiển tối ưu, mã nguồn ngắn gọn, tường minh."
        ],
        [
            "Thao tác cấu trúc dữ liệu Chuỗi & Danh sách",
            "Không phân biệt được tính khả biến của list và tính bất biến của str.",
            "Sử dụng được các hàm cơ bản (append, len, split) nhưng còn lúng túng khi cắt lát.",
            "Làm chủ kỹ thuật cắt lát slicing, tìm kiếm mẫu chuỗi và xử lý họ tên tiếng Việt.",
            "Cài đặt được các thuật toán nâng cao như sắp xếp theo bảng chữ cái tiếng Việt có dấu."
        ],
        [
            "Tổ chức hàm & Tối ưu hóa thuật toán",
            "Viết toàn bộ code trong chương trình chính, không dùng hàm con.",
            "Biết tạo hàm def nhưng chưa hiểu rõ phạm vi biến cục bộ và tham số.",
            "Tổ chức chương trình thành các module hàm sáng sủa, độc lập.",
            "Tối ưu hóa thuật toán xuất sắc (áp dụng căn bậc hai, giảm thiểu số phép tính)."
        ],
        [
            "Ứng dụng liên môn & Giải quyết vấn đề",
            "Không hiểu cách chuyển đổi công thức toán/lý sang mã lệnh.",
            "Chuyển đổi được công thức nhưng chưa xử lý được đổi độ sang radian.",
            "Nhập xuất và tính toán chính xác các thông số bài toán Vật lý ném xiên.",
            "Xây dựng được chương trình mô phỏng hoàn chỉnh, kiểm soát tốt mọi dữ liệu biên."
        ]
    ]
    engine.add_comparison_table(rubric_headers, rubric_rows)

    # V. HƯỚNG DẪN GIẢI CHI TIẾT 10 BÀI TẬP TRONG SÁCH BÀI TẬP (SBT 32.1 - 32.10)
    engine.add_section_header("V", "Hệ thống bài tập Sách bài tập (SBT Tin học 10 KNTT - Trang 66-67)")
    engine.add_paragraph_body("Dưới đây là toàn bộ 10 bài tập trong SBT Tin học 10 Kết nối tri thức, kèm phân tích thuật toán và mã nguồn mẫu được chú thích đầy đủ, đối chiếu chính xác với đáp án tác giả SGK (Trang 136-145):")

    sbt_exercises = [
        (
            "Bài tập 32.1 (Trang 66 SBT) - Tách riêng phần Tên, Họ, Đệm từ họ tên đầy đủ",
            "Yêu cầu: Viết chương trình nhập một họ tên đầy đủ từ bàn phím (ví dụ: 'Nguyễn Thị Mai Hương'). "
            "Sau đó tách riêng phần Tên, Họ, Đệm và thông báo ra màn hình.",
            "Phân tích thuật toán:\n"
            "Sử dụng phương thức split() tách xâu họ tên gốc thành danh sách các từ slist:\n"
            "- Họ là từ đầu tiên: slist[0].\n"
            "- Tên là từ cuối cùng: slist[-1].\n"
            "- Đệm là các từ ở giữa: ghép lại bằng ' '.join(slist[1:-1]) (chỉ thực hiện nếu độ dài slist > 2).\n\n"
            "Mã nguồn Python chuẩn:\n"
            "hoten = input('Nhập họ tên đầy đủ của bạn: ')\n"
            "slist = hoten.split()\n"
            "n = len(slist)\n"
            "ho = slist[0]\n"
            "ten = slist[-1]\n"
            "print('Tên của bạn là:', ten)\n"
            "print('Họ của bạn là:', ho)\n"
            "if n > 2:\n"
            "    dem = ' '.join(slist[1:-1])\n"
            "    print('Đệm của bạn là:', dem)"
        ),
        (
            "Bài tập 32.2 (Trang 66 SBT) - Tìm tháng đột biến sản lượng tiêu thụ điện",
            "Yêu cầu: Nhà nước quản lý lượng tiêu thụ điện theo tháng a[0], a[1], ..., a[N-1]. "
            "Tháng được gọi là đột biến nếu sản lượng tiêu thụ của tháng đó lớn hơn cả tháng trước và tháng sau nó. "
            "Nhập dãy số trên một hàng và in ra dãy các tháng (chỉ số và giá trị) đột biến.",
            "Phân tích thuật toán:\n"
            "Tháng thứ k (tính từ 1 đến N-2) là tháng đột biến nếu thỏa mãn điều kiện: a[k-1] < a[k] và a[k] > a[k+1].\n"
            "Duyệt k từ 1 đến len(A) - 2 để kiểm tra điều kiện cực đại địa phương.\n\n"
            "Mã nguồn Python chuẩn:\n"
            "slist = input('Nhập dãy các số là sản lượng tiêu thụ điện: ')\n"
            "A = [int(k) for k in slist.split()]\n"
            "for k in range(1, len(A) - 1):\n"
            "    if A[k-1] < A[k] and A[k] > A[k+1]:\n"
            "        print('Tháng thứ', k+1, 'có sản lượng đột biến là:', A[k])"
        ),
        (
            "Bài tập 32.3 (Trang 66 SBT) - Đếm số lần lặp của mẫu xâu con (chồng lấn & không chồng lấn)",
            "Yêu cầu: Cho trước xâu gốc S và xâu mẫu str. Tìm số lần lặp của str trong S theo 2 kiểu: "
            "1. Có thể chồng lấn (ví dụ '12121' chứa '121' là 2 lần). "
            "2. Không chồng lấn (ví dụ '12121' chứa '121' là 1 lần).",
            "Phân tích thuật toán:\n"
            "- Với kiểu không chồng lấn: Sau mỗi lần tìm thấy mẫu tại vị trí Indx bằng S.find(str, k), "
            "ta tăng biến đếm và bước nhảy tiếp theo sẽ bắt đầu từ k = Indx + len(str).\n"
            "- Với kiểu có chồng lấn: Sau khi tìm thấy, ta chỉ tăng k = Indx + 1.\n\n"
            "Mã nguồn Python chuẩn (kiểu không chồng lấn):\n"
            "S = '12121341212100'\n"
            "str_pat = '121'\n"
            "n = len(S)\n"
            "m = len(str_pat)\n"
            "count = 0\n"
            "k = 0\n"
            "Indx = 0\n"
            "while k <= n - m and Indx >= 0:\n"
            "    Indx = S.find(str_pat, k)\n"
            "    if Indx >= 0:\n"
            "        count += 1\n"
            "        k = Indx + m # Nhảy qua mẫu để không chồng lấn\n"
            "print('Số lần lặp không chồng lấn là:', count)"
        ),
        (
            "Bài tập 32.4 (Trang 66 SBT) - Tìm dãy con liên tục bằng nhau dài nhất",
            "Yêu cầu: Cho trước dãy số A. Tìm ra một dãy con liên tục có độ dài lớn nhất bao gồm các số bằng nhau. "
            "Ví dụ dãy: 1, 1, 2, 3, 0, 0, 0, 7, 10, 10, 5, 1, 1, 6 đưa ra thông báo: "
            "'Dãy con bằng nhau có độ dài nhất là 0, 0, 0 bắt đầu từ chỉ số 4'.",
            "Phân tích thuật toán:\n"
            "Duyệt i từ 0 đến len(A)-1. Với mỗi i, dùng con trỏ j bắt đầu từ i, tăng j lên chừng nào A[j] == A[i]. "
            "Độ dài dãy con bằng nhau là j - i. Nếu lớn hơn lenMax thì cập nhật lenMax và Indx = i.\n\n"
            "Mã nguồn Python chuẩn:\n"
            "A = [1, 1, 2, 3, 0, 0, 0, 7, 10, 10, 5, 1, 1, 6]\n"
            "Indx = 0\n"
            "lenMax = 1\n"
            "for i in range(len(A)):\n"
            "    j = i\n"
            "    while j < len(A) and A[j] == A[i]:\n"
            "        if j - i + 1 > lenMax:\n"
            "            Indx = i\n"
            "            lenMax = j - i + 1\n"
            "        j = j + 1\n"
            "print('Dãy con bằng nhau lớn nhất bắt đầu từ chỉ số:', Indx, 'độ dài:', lenMax)\n"
            "print('Các phần tử:', A[Indx : Indx + lenMax])"
        ),
        (
            "Bài tập 32.5 (Trang 66 SBT) - Quy đổi số ngày tích lũy ra ngày, tháng, năm",
            "Yêu cầu: Trong các phần mềm bảng tính điện tử, dữ liệu ngày tháng được tính bằng số ngày tính từ ngày 1-1-1990. "
            "Viết chương trình nhập số tự nhiên n từ bàn phím và tính xem số đó ứng với ngày, tháng, năm nào.",
            "Phân tích thuật toán:\n"
            "Ta thiết kế các hàm hỗ trợ:\n"
            "- nhuan(year): Kiểm tra năm nhuận.\n"
            "- day_of_year(year): Trả về 366 (nếu năm nhuận) hoặc 365.\n"
            "- tinh_nam(d): Trừ dần số ngày của từng năm từ 1990 trở đi để tìm ra năm tương ứng.\n"
            "- tinh_thang(year, day): Trừ dần số ngày của từng tháng trong năm để tìm ra tháng và ngày.\n\n"
            "Mã nguồn Python chuẩn:\n"
            "month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]\n"
            "def nhuan(year):\n"
            "    return (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0)\n\n"
            "def day_of_year(year):\n"
            "    return 366 if nhuan(year) else 365\n\n"
            "def tinh_nam(d):\n"
            "    year = 1990\n"
            "    while d > day_of_year(year):\n"
            "        d -= day_of_year(year)\n"
            "        year += 1\n"
            "    return year, d\n\n"
            "def tinh_thang(year, day):\n"
            "    m_list = month.copy()\n"
            "    if nhuan(year): m_list[1] = 29\n"
            "    mm = 0\n"
            "    while day > m_list[mm]:\n"
            "        day -= m_list[mm]\n"
            "        mm += 1\n"
            "    return mm + 1, day\n\n"
            "d = int(input('Nhập số ngày tính từ 1/1/1990: '))\n"
            "y, remain_d = tinh_nam(d)\n"
            "m, d_final = tinh_thang(y, remain_d)\n"
            "print(f'Đó là ngày {d_final} tháng {m} năm {y}')"
        ),
        (
            "Bài tập 32.6 (Trang 67 SBT) - Tính số ngày tích lũy từ ngày 1-1-1990 đến ngày nhập vào",
            "Yêu cầu: Chiều ngược lại của bài 32.5: Nhập thời gian theo khuôn dạng ngày - tháng - năm (ví dụ: '8-10-2021'). "
            "Tính giá trị của ngày này theo cách lưu trữ số ngày của phần mềm bảng tính điện tử.",
            "Phân tích thuật toán:\n"
            "Tách chuỗi bằng split('-') lấy dd, mm, year.\n"
            "Tổng số ngày = (Tổng số ngày của các năm từ 1990 đến year-1) + (Tổng số ngày của các tháng từ tháng 1 đến mm-1 trong năm year) + dd.\n\n"
            "Mã nguồn Python chuẩn:\n"
            "month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]\n"
            "def nhuan(year):\n"
            "    return (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0)\n\n"
            "def day_of_year(year):\n"
            "    return 366 if nhuan(year) else 365\n\n"
            "msg = input('Nhập ngày - tháng - năm (ví dụ 8-10-2021): ')\n"
            "dd, mm, year = [int(x) for x in msg.split('-')]\n"
            "D = 0\n"
            "for y in range(1990, year):\n"
            "    D += day_of_year(y)\n"
            "m_list = month.copy()\n"
            "if nhuan(year): m_list[1] = 29\n"
            "for m in range(mm - 1):\n"
            "    D += m_list[m]\n"
            "D += dd\n"
            "print('Số ngày tính từ ngày 1-1-1990 là:', D)"
        ),
        (
            "Bài tập 32.7 (Trang 67 SBT) - Sắp xếp danh sách học sinh theo thứ tự bảng mã Unicode",
            "Yêu cầu: Nhập số n, sau đó nhập danh sách học sinh trong lớp với đầy đủ họ, đệm, tên. "
            "Sau đó sắp xếp học sinh theo thứ tự từ điển bảng mã Unicode và đưa kết quả ra màn hình.",
            "Phân tích thuật toán:\n"
            "Sử dụng thuật toán sắp xếp chèn (Insertion sort) trực tiếp trên các chuỗi họ tên bằng toán tử so sánh <.\n\n"
            "Mã nguồn Python chuẩn:\n"
            "def sap_xep(A):\n"
            "    B = A.copy()\n"
            "    for i in range(1, len(B)):\n"
            "        j = i\n"
            "        while j > 0 and B[j] < B[j-1]:\n"
            "            B[j], B[j-1] = B[j-1], B[j]\n"
            "            j = j - 1\n"
            "    return B\n\n"
            "n = int(input('Nhập số học sinh của lớp: '))\n"
            "A = []\n"
            "for k in range(n):\n"
            "    hoten = input(f'Nhập tên học sinh thứ {k+1}: ')\n"
            "    A.append(hoten)\n"
            "B = sap_xep(A)\n"
            "print('\\nDanh sách học sinh sau khi sắp xếp theo Unicode:')\n"
            "for hs in B:\n"
            "    print(hs)"
        ),
        (
            "Bài tập 32.8 (Trang 67 SBT) - Sắp xếp học sinh theo chuẩn từ điển tiếng Việt có dấu",
            "Yêu cầu: Mở rộng bài 32.7: Sắp xếp danh sách học sinh theo chuẩn từ điển tiếng Việt: "
            "Ưu tiên tính theo Tên trước, rồi đến Họ, rồi đến Đệm; so sánh theo bảng chữ cái tiếng Việt có dấu.",
            "Phân tích thuật toán:\n"
            "1. Định nghĩa chuỗi Alphabet chứa đầy đủ ký tự tiếng Việt có dấu theo đúng thứ tự.\n"
            "2. Viết hàm so_sanh(s1, s2) so sánh thứ tự 2 chuỗi theo chỉ số trong Alphabet (trả về -1 nếu s1 < s2, 1 nếu s1 > s2, 0 nếu bằng).\n"
            "3. Hàm transform(A): Biến đổi mỗi họ tên thành chuỗi khóa có cấu trúc 'Tên + khoảng trắng + Họ tên đầy đủ' để ưu tiên so sánh Tên trước.\n\n"
            "Mã nguồn Python chuẩn:\n"
            "Alphabet = ' AÀÁẢÃẠĂẰẮẲẴẶÂẦẤẨẪẬBCDĐEÈÉẺẼẸÊỀẾỂỄỆGHIÌÍỈĨỊKLMNOÒÓỎÕỌÔỒỐỔỖỘƠỜỚỞỠỢPQRSTUÙÚỦŨỤƯỪỨỬỮỰVXYỲÝỶỸỴ' \\\n"
            "           'aàáảãạăằắẳẵặâầấẩẫậbcdđeèéẻẽẹêềếểễệghiìíỉĩịklmnoòóỏõọôồốổỗộơờớởỡợpqrstuùúủũụưừứửữựvxyỳýỷỹỵ'\n"
            "def so_sanh(s1, s2):\n"
            "    m = min(len(s1), len(s2))\n"
            "    for k in range(m):\n"
            "        i1 = Alphabet.index(s1[k]) if s1[k] in Alphabet else ord(s1[k])\n"
            "        i2 = Alphabet.index(s2[k]) if s2[k] in Alphabet else ord(s2[k])\n"
            "        if i1 < i2: return -1\n"
            "        elif i1 > i2: return 1\n"
            "    if len(s1) < len(s2): return -1\n"
            "    elif len(s1) > len(s2): return 1\n"
            "    return 0\n\n"
            "def sap_xep_tieng_viet(A):\n"
            "    # Sắp xếp theo khóa: Tên trước, họ đệm sau\n"
            "    def get_key(hoten):\n"
            "        words = hoten.split()\n"
            "        return (words[-1], words[0], ' '.join(words[1:-1]))\n"
            "    return sorted(A, key=lambda x: [Alphabet.index(c) if c in Alphabet else ord(c) for c in ' '.join(get_key(x))])"
        ),
        (
            "Bài tập 32.9 (Trang 67 SBT) - Tối ưu hóa kiểm tra số nguyên tố với cận căn bậc hai",
            "Yêu cầu: Nếu n là hợp số thì n phải có ước số nguyên tố nhỏ hơn hoặc bằng căn bậc hai của n. "
            "Hãy viết chương trình tối ưu hóa việc phân tích thừa số nguyên tố, chỉ cần thử các ước k <= sqrt(m).",
            "Phân tích thuật toán:\n"
            "Sử dụng math.isqrt(m) làm cận trên cho biến duyệt k. Nếu k > sqrt(m) mà vẫn không tìm thấy ước nào, "
            "ta kết luận ngay m chính là số nguyên tố và thêm m vào danh sách thừa số, sau đó kết thúc.\n\n"
            "Mã nguồn Python chuẩn:\n"
            "import math\n"
            "n = int(input('Nhập số tự nhiên n > 1: '))\n"
            "m = n\n"
            "k = 2\n"
            "NT = []\n"
            "while m > 1:\n"
            "    while m % k != 0:\n"
            "        if k <= math.isqrt(m):\n"
            "            k += 1\n"
            "        else:\n"
            "            k = m # m là số nguyên tố\n"
            "    NT.append(k)\n"
            "    m = m // k\n"
            "print(f'{n} phân tích ra thừa số nguyên tố: {NT}')"
        ),
        (
            "Bài tập 32.10 (Trang 67 SBT) - Mô phỏng chuyển động ném xiên Vật lý 10",
            "Yêu cầu: Viết chương trình mô tả chuyển động của hòn đá / quả lựu đạn khi được ném lên với góc alpha (0 <= alpha < 90), "
            "độ cao ban đầu h (h > 0) và vận tốc ném v (m/s). Tính và in ra: khoảng cách ném xa L, độ cao cực đại H, và thời gian chuyển động T.",
            "Phân tích thuật toán:\n"
            "Áp dụng định luật động học chất điểm Vật lý 10:\n"
            "- vx = v * cos(alpha), vy = v * sin(alpha).\n"
            "- Thời gian bay T: Nghiệm dương của phương trình h + vy * T - 0.5 * g * T^2 = 0 -> T = (vy + sqrt(vy^2 + 2*g*h)) / g.\n"
            "- Độ cao cực đại H = h + vy^2 / (2*g).\n"
            "- Tầm xa L = vx * T.\n"
            "Sử dụng module math với radians(alpha), sin, cos, sqrt.\n\n"
            "Mã nguồn Python chuẩn:\n"
            "from math import sqrt, radians, sin, cos\n"
            "G = 9.8 # Gia tốc trọng trường\n\n"
            "def Timing(v, alpha, h):\n"
            "    a = radians(alpha)\n"
            "    return (v * sin(a) + sqrt((v*sin(a))**2 + 2 * h * G)) / G\n\n"
            "def Height(v, alpha, h):\n"
            "    a = radians(alpha)\n"
            "    return h + (v * sin(a))**2 / (2 * G)\n\n"
            "def Length(v, alpha, h):\n"
            "    a = radians(alpha)\n"
            "    T = Timing(v, alpha, h)\n"
            "    return v * cos(a) * T\n\n"
            "v = float(input('Nhập vận tốc ném ban đầu (m/s): '))\n"
            "alpha = int(input('Nhập góc ném ban đầu (độ, 0 < alpha < 90): '))\n"
            "h = float(input('Nhập độ cao vị trí ném (m): '))\n\n"
            "H = round(Height(v, alpha, h), 2)\n"
            "T = round(Timing(v, alpha, h), 2)\n"
            "L = round(Length(v, alpha, h), 2)\n\n"
            "print('--- KẾT QUẢ MÔ PHỎNG NÉM XIÊN ---')\n"
            "print('Độ cao lớn nhất đạt được H =', H, 'mét')\n"
            "print('Khoảng cách ném xa L =', L, 'mét')\n"
            "print('Thời gian bay của vật T =', T, 'giây')"
        )
    ]

    for title, q_content, ans_content in sbt_exercises:
        engine.add_subsection_header("•", title)
        engine.add_paragraph_body(q_content)
        engine.add_callout_box("HƯỚNG DẪN THUẬT TOÁN & MÃ NGUỒN", ans_content)

    # Lưu file Word
    output_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "lessons", "lop-10"))
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "bai-32-on-tap-lap-trinh-python.docx")
    engine.save(output_path)
    print(f"[OK] Da tao thanh cong ke hoach bai day Word tai: {output_path}")

if __name__ == "__main__":
    create_bai32_document()
