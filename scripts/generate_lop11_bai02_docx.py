# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 2: Thực hành sử dụng hệ điều hành (Tin học 11 KNTT)
Chuẩn Công văn 5512/BGDĐT, tích hợp ma trận Rubric 4 mức độ và giải chi tiết toàn bộ bài tập SGK và SBT 2.1 - 2.7.
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_lop11_bai02_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 11 - Bài 2",
        subtitle="Thực hành sử dụng hệ điều hành"
    )

    # Đầu trang hành chính
    engine.add_administrative_header(
        school_name="SỞ GIÁO DỤC VÀ ĐÀO TẠO ...\nTRƯỜNG THPT ...",
        teacher_info="GIÁO VIÊN: ...\nTỔ CHUYÊN MÔN: TIN HỌC"
    )

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 2",
        lesson_name="Thực hành sử dụng hệ điều hành",
        topic="Chủ đề 1: Máy tính và xã hội tri thức",
        duration="02 tiết (90 phút)",
        grade_badge="TIN HỌC 11 (KNTT)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Sử dụng được một số chức năng cơ bản của hệ điều hành cho máy tính cá nhân: môi trường giao tiếp đồ hoạ (GUI), thanh công việc (Taskbar), bảng chọn Start, thanh trạng thái (Status bar), quản lí tệp và thư mục bằng File Explorer (trên Windows) hoặc tiện ích Files (trên Ubuntu).", "•")
    engine.add_paragraph_body("Sử dụng được một vài tiện ích của hệ điều hành nhằm nâng cao hiệu quả của máy tính cá nhân: hiểu bản chất cấu trúc lưu trữ đĩa từ (track, sector, cluster), hiện tượng phân mảnh đĩa cứng (fragmentation); thực hiện kiểm tra lỗi đĩa (Check Disk), tối ưu hoá và hợp mảnh đĩa cứng (Defragment and Optimize), tiện ích dọn đĩa (Disk Cleanup).", "•")
    engine.add_paragraph_body("Sử dụng được một vài tiện ích cơ bản của hệ điều hành trên thiết bị di động: quản lí danh bạ theo nhóm, đặt lịch hẹn giờ nhắc việc, đồng hồ bấm giờ thể thao chính xác 1% giây, quản lí gỡ cài đặt ứng dụng, cấu hình các phương thức mở khoá sinh trắc học (vân tay, khuôn mặt, mã PIN).", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa - Sử dụng và quản lý các phương tiện CNTT-TT): Thao tác thành thạo các tính năng quản lí tệp, thư mục, phím tắt hệ thống, nén tệp ZIP và tạo biểu tượng lối tắt (shortcut) trên máy tính và điện thoại thông minh.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc - Tư duy giải quyết vấn đề với sự hỗ trợ của CNTT-TT): Phân tích nguyên nhân vì sao máy tính dùng lâu ngày bị chậm (do phân mảnh đĩa cứng, rác hệ thống) và biết cách kích hoạt các tiện ích bảo trì phù hợp để phục hồi hiệu năng.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLd - Ứng dụng CNTT-TT trong học và tự học): Tự tìm hiểu và khai thác các cảm biến thông minh trên điện thoại (gia tốc kế, con quay hồi chuyển, cảm biến ánh sáng, GPS) phục vụ cuộc sống.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự thao tác theo quy trình thực hành trong SGK, ghi chép kết quả và xử lí các lỗi phát sinh trong quá trình tương tác phần mềm.", "•")
    engine.add_paragraph_body("Năng lực giao tiếp và hợp tác: Hỗ trợ bạn bè trong nhóm thực hành phòng máy, chia sẻ kinh nghiệm sử dụng phím tắt và tiện ích bảo dưỡng máy tính.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Chăm chỉ: Tích cực rèn luyện kĩ năng thao tác chuột, bàn phím và sử dụng phím tắt thành thạo.", "•")
    engine.add_paragraph_body("Trách nhiệm: Có ý thức giữ gìn vệ sinh, bảo quản thiết bị phòng máy; định kì bảo trì và sao lưu dữ liệu học tập cá nhân an toàn.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Giáo án điện tử, bài giảng trình chiếu PowerPoint 16:9 chuẩn thương hiệu VietTeach.", bold_prefix="• 1. Giáo viên: ")
    engine.add_paragraph_body("Phòng máy vi tính có kết nối mạng LAN/Internet, cài sẵn hệ điều hành Windows 10/11 và máy ảo Ubuntu (nếu có); máy chiếu hoặc màn hình tương tác.", bold_prefix="• ")
    engine.add_paragraph_body("Hình ảnh và sơ đồ trực quan: Hình 2.1 (Màn hình nền Windows), Hình 2.2 (Màn hình Ubuntu), Hình 2.3 (File Explorer), Hình 2.6 (Tổ chức dữ liệu trên đĩa từ: Track, Sector, Cluster), Hình 2.7 (Cửa sổ Disk Properties, Check Disk và Optimize).", bold_prefix="• ")
    engine.add_paragraph_body("Phiếu hướng dẫn thực hành số 1 (Tổ chức tệp & nén ZIP), Phiếu thực hành số 2 (Bảo trì đĩa cứng và khảo sát cảm biến di động).", bold_prefix="• ")
    engine.add_paragraph_body("Sách giáo khoa Tin học 11 (KNTT), Sách bài tập Tin học 11.", bold_prefix="• 2. Học sinh: ")
    engine.add_paragraph_body("Vở ghi bài, bút; điện thoại thông minh (nếu được phép) để thực hành quản lí danh bạ nhóm và khảo sát cảm biến.", bold_prefix="• ")

    # III. TIẾN TRÌNH DẠY HỌC CHI TIẾT
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động: Điểm tương đồng giữa giao diện PC và Di động (10 phút)")
    engine.add_paragraph_body("Kích hoạt kiến thức thực tế của học sinh về giao diện người dùng trên máy tính và điện thoại di động; tạo hứng thú khám phá các chức năng và tiện ích hệ điều hành.", "a) Mục tiêu:")
    engine.add_paragraph_body("GV nêu câu hỏi khởi động (SGK trang 10):\n'Các thiết bị di động thực tế cũng là máy tính cá nhân. Hệ điều hành của các loại máy tính cá nhân có nhiều tiện ích khác nhau nhưng giao diện người dùng có nhiều điểm tương đồng. Em hãy chỉ ra một vài điểm tương đồng đó?'\nGV cho học sinh quan sát màn hình desktop máy tính và màn hình chính của một chiếc smartphone để tìm điểm chung.", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh thảo luận cặp đôi, chỉ ra các điểm tương đồng:\n- Cả hai đều có màn hình nền (Desktop / Home screen).\n- Cả hai đều dùng các biểu tượng (Icon) để đại diện cho ứng dụng, tệp, thư mục.\n- Cả hai đều có thanh trạng thái (Status bar) hiển thị giờ, thời lượng pin, kết nối mạng Wi-Fi/sóng.\n- Cả hai đều có thanh công việc hoặc thanh ứng dụng nhanh (Taskbar / Dock) ghim các ứng dụng thường dùng.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV nhận xét, tổng hợp ý kiến và dẫn dắt: Dù trên máy tính hay điện thoại, hệ điều hành đều cung cấp môi trường làm việc trực quan và các tiện ích bảo trì mạnh mẽ. Hôm nay chúng ta sẽ cùng thực hành làm chủ các công cụ này qua Bài 2.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức & Thực hành
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức & Thực hành theo nhiệm vụ (45 phút)")

    # 2.1 Nhiệm vụ 1: Chức năng cơ bản HĐH PC
    engine.add_paragraph_body("Nhiệm vụ 1: Sử dụng một số chức năng cơ bản của hệ điều hành cho máy tính cá nhân (15 phút)", bold_prefix="2.1. ")
    engine.add_paragraph_body("GV hướng dẫn HS quan sát giao diện Windows và Ubuntu; thực hành duyệt thư mục, quản lí tệp và sử dụng các thao tác chuột, phím tắt:", "a) Hướng dẫn thực hiện:")

    headers_task1 = ["Thành phần / Thao tác", "Mô tả chức năng trên Windows", "Mô tả chức năng trên Ubuntu Linux"]
    rows_task1 = [
        ["Thanh công việc (Taskbar / Dock)", "Nằm ở đáy màn hình, chứa nút Start, ô tìm kiếm Search, icon ứng dụng ghim và khay hệ thống.", "Thanh Dock nằm ở cạnh trái màn hình, hiển thị danh mục ứng dụng ưa thích và các phần mềm đang chạy."],
        ["Thanh trạng thái (Status bar)", "Góc phải dưới cùng: hiển thị ngày giờ, pin, kết nối mạng Wi-Fi/Ethernet, âm lượng, ngôn ngữ bàn phím.", "Nằm ở góc trên bên phải màn hình: hiển thị giờ, pin, mạng, âm lượng và menu nguồn tắt máy."],
        ["Quản lí tệp & thư mục", "Sử dụng tiện ích File Explorer (phím tắt Win + E): hiển thị cây thư mục phân cấp, vùng ngăn truy cập nhanh Quick Access.", "Sử dụng tiện ích Files: quản lí thư mục Home, Documents, Downloads; cho phép mở nhiều tab trực quan."],
        ["Thao tác chuột cơ bản", "Nháy đơn: chọn đối tượng; Nháy đúp: mở tệp/chạy ứng dụng; Nháy phải: mở bảng chọn ngữ cảnh (Context menu).", "Thao tác tương đồng hoàn toàn; có bảng chọn ngữ cảnh mở ứng dụng bằng Open With."],
        ["Phím tắt thông dụng", "Ctrl+C (Copy), Ctrl+X (Cut), Ctrl+V (Paste), Ctrl+Shift+N (Tạo thư mục mới), F2 (Đổi tên), Alt+Tab (Chuyển cửa sổ).", "Ctrl+C, Ctrl+V, Ctrl+X tương tự; Ctrl+H (Ẩn/Hiện tệp ẩn), F2 (Đổi tên tệp)."]
    ]
    engine.add_comparison_table(headers_task1, rows_task1)

    # 2.2 Nhiệm vụ 2: Tiện ích nâng cao hiệu quả PC
    engine.add_paragraph_body("Nhiệm vụ 2: Sử dụng một số tiện ích nâng cao hiệu quả sử dụng máy tính cá nhân (15 phút)", bold_prefix="2.2. ")
    engine.add_paragraph_body("GV phân tích cơ chế vật lí của đĩa từ HDD và nguyên nhân gây phân mảnh dữ liệu (SGK trang 12 - 13):", "a) Hướng dẫn tìm hiểu:")

    headers_disk = ["Khái niệm lưu trữ đĩa từ", "Đặc điểm kĩ thuật", "Ý nghĩa vận hành"]
    rows_disk = [
        ["1. Đường ghi (Track)", "Các đường tròn đồng tâm trên bề mặt đĩa kim loại phủ từ tính.", "Đầu từ dịch chuyển cơ học qua lại giữa các đường ghi để đọc/ghi dữ liệu."],
        ["2. Cung (Sector)", "Phần cung nhỏ được chia trên mỗi đường ghi, có dung lượng chuẩn 512 bytes.", "Đơn vị vật lí nhỏ nhất có thể định vị được trên bề mặt đĩa."],
        ["3. Liên cung (Cluster)", "Đơn vị cấp phát bộ nhớ của hệ điều hành, thường gom 8 cung liên tiếp (dung lượng 4096 bytes = 4KB).", "Hệ điều hành luôn cấp phát dung lượng theo bội số của cluster."],
        ["4. Hiện tượng phân mảnh (Fragmentation)", "Dữ liệu của một tệp lớn bị ghi rải rác trên nhiều cluster không liên tục ở các track khác nhau.", "Làm đầu đọc phải dịch chuyển cơ học nhảy qua nhảy lại liên tục, gây chậm máy và giảm tuổi thọ đĩa."],
        ["5. Tiện ích hợp mảnh (Defragment & Optimize)", "Sắp xếp lại các cluster của từng tệp nằm liền kề nhau và dồn khoảng trống về cuối ổ đĩa.", "Tăng tốc độ truy xuất tệp đáng kể, giảm tải cho đầu từ cơ học."],
        ["6. Tiện ích kiểm tra đĩa (Check Disk)", "Quét bề mặt đĩa để phát hiện bad sector (cung hỏng vật lí) và sửa lỗi liên kết tệp mồ côi.", "Bảo đảm tính toàn vẹn của hệ thống tệp tin (File System)."]
    ]
    engine.add_comparison_table(headers_disk, rows_disk)

    engine.add_paragraph_body("Quy trình 3 bước kiểm tra và tối ưu hoá đĩa cứng trên Windows:", bold_prefix="• Quy trình thực hành: ")
    engine.add_paragraph_body("Bước 1: Mở File Explorer, nháy nút phải chuột vào ổ đĩa muốn xử lí (ví dụ ổ C: hoặc D:), chọn Properties.", "  - ")
    engine.add_paragraph_body("Bước 2: Trong cửa sổ Properties, chọn thẻ Tools.", "  - ")
    engine.add_paragraph_body("Bước 3: Tại mục Error checking, nháy nút Check để quét sửa lỗi đĩa. Tại mục Optimize and defragment drive, nháy nút Optimize để hợp mảnh và dồn dữ liệu.", "  - ")
    engine.add_paragraph_body("Lưu ý sư phạm quan trọng: Tiện ích hợp mảnh (Defragment) có ý nghĩa sống còn với đĩa từ HDD; với ổ đĩa thể rắn (SSD), hệ điều hành sẽ tự động chuyển sang cơ chế Trim để tối ưu hoá tế bào nhớ Flash mà không cần di dời cluster liên tục.", "  * ")

    # 2.3 Nhiệm vụ 3: Tiện ích HĐH trên di động
    engine.add_paragraph_body("Nhiệm vụ 3: Sử dụng một số tiện ích của hệ điều hành trên thiết bị di động (15 phút)", bold_prefix="2.3. ")
    engine.add_paragraph_body("GV hướng dẫn HS thực hành 4 tiện ích thiết yếu trên Android / iOS:", "a) Hướng dẫn thực hành:")
    engine.add_paragraph_body("1. Quản lí danh bạ: Tạo nhóm danh bạ mới ('Tổ 1', 'Đội bóng đá'), thêm liên hệ kèm số điện thoại, email, ảnh đại diện; chia sẻ danh bạ qua mã QR hoặc tệp VCF.", "  - ")
    engine.add_paragraph_body("2. Đặt lịch và nhắc hẹn: Sử dụng ứng dụng Clock / Calendar để thiết lập chuông báo thức lặp lại theo ngày trong tuần, đặt lịch hẹn kiểm tra môn Tin học.", "  - ")
    engine.add_paragraph_body("3. Đồng hồ bấm giờ (Stopwatch / Timer): Sử dụng tính năng đếm tiến ghi lại các mốc thời gian (Lap) chính xác 1% giây phục vụ đo thành tích chạy thể dục.", "  - ")
    engine.add_paragraph_body("4. Quản lí ứng dụng & Bảo mật: Vào Cài đặt (Settings) -> Quản lí ứng dụng (Apps) để kiểm tra dung lượng chiếm dụng, xoá bộ nhớ đệm (Cache) hoặc gỡ cài đặt ứng dụng không dùng; thiết lập mở khoá vân tay hoặc Face ID.", "  - ")

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập: Thao tác tệp nâng cao & Tiện ích di động (20 phút)")
    engine.add_paragraph_body("Củng cố và rèn luyện kĩ năng tạo cây thư mục phân cấp, nén tệp ZIP, tạo biểu tượng tắt (Shortcut) và thiết lập danh bạ nhóm.", "a) Mục tiêu:")
    engine.add_paragraph_body("GV giao 3 bài tập thực hành trên máy và điện thoại:\n1. Bài tập PC 1: Xây dựng cây thư mục theo yêu cầu Bài 2.1 SBT: Tạo thư mục 'Tai_lieu', bên trong có 'Bai_hoc' (chứa 'Toan', 'Tin_hoc', 'Vat_li') và 'Giai_tri' (chứa 'Nhac', 'Video'). Tạo các tệp mẫu và nén thư mục 'Tin_hoc' thành tệp 'Tin_hoc.zip'.\n2. Bài tập PC 2: Tạo biểu tượng tắt (Shortcut) của thư mục 'Tin_hoc' ra màn hình nền Desktop; đổi tên shortcut và kiểm tra đặc điểm mũi tên nhỏ ở góc dưới icon.\n3. Bài tập Di động: Tạo nhóm danh bạ 'Nhom_Hoc_Tap_Tin11' trên smartphone, thêm ít nhất 3 số điện thoại của bạn cùng bàn và dùng tiện ích bấm giờ thể thao đo 3 mốc thời gian.", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh thực hiện độc lập trên máy tính phòng thực hành và smartphone cá nhân; GV quan sát, hướng dẫn kịp thời các học sinh thao tác chậm.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV đánh giá sản phẩm thực hành của từng nhóm bàn, nhận xét các lỗi phổ biến (như đặt tên tệp tiếng Việt có dấu khi nén ZIP, nhầm lẫn giữa sao chép tệp và tạo shortcut).", "d) Tổ chức thực hiện:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng: Dọn đĩa Disk Cleanup & Khảo sát cảm biến di động (15 phút)")
    engine.add_paragraph_body("Nâng cao kĩ năng bảo trì hệ thống và tìm hiểu sâu về các công nghệ cảm biến thông minh trên thiết bị cầm tay.", "a) Mục tiêu:")
    engine.add_paragraph_body("GV giao nhiệm vụ dự án nhỏ:\n1. Tìm hiểu thẻ General trong cửa sổ Properties ổ đĩa C: của Windows, chạy thử tiện ích Dọn đĩa (Disk Cleanup), phân tích các loại tệp rác có thể xoá an toàn (Temporary files, Recycle Bin, Thumbnails).\n2. Lập bảng so sánh ưu nhược điểm của 4 phương pháp đăng nhập trên thiết bị di động: Mật khẩu kí tự, Mã PIN số, Cảm biến vân tay và Nhận diện khuôn mặt (Face ID).", "b) Nội dung:")
    engine.add_paragraph_body("Báo cáo kết quả bằng phiếu học tập hoặc trình bày trực tiếp trên máy chiếu.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV nhận xét, chuẩn hoá kiến thức và khuyến khích học sinh duy trì thói quen dọn dẹp bộ nhớ máy tính định kì mỗi tháng một lần.", "d) Tổ chức thực hiện:")

    # IV. MA TRẬN RUBRIC ĐÁNH GIÁ 4 MỨC ĐỘ
    engine.add_section_header("IV", "Ma trận Rubric đánh giá năng lực học sinh (Chuẩn 4 mức độ)")

    headers_rubric = ["Tiêu chí đánh giá", "Mức 1: Chưa đạt", "Mức 2: Đạt", "Mức 3: Khá", "Mức 4: Tốt"]
    rows_rubric = [
        [
            "1. Thao tác giao diện và quản lí tệp",
            "Chưa biết cách mở File Explorer hoặc không tạo được cây thư mục phân cấp.",
            "Tạo được cây thư mục cơ bản; biết copy, cut, paste tệp bằng chuột.",
            "Thao tác tệp nhanh nhẹn; sử dụng thành thạo các phím tắt (Ctrl+C, Ctrl+V, F2, Win+E).",
            "Tổ chức cấu trúc tệp khoa học; thành thạo nén/giải nén ZIP và tạo biểu tượng tắt Shortcut."
        ],
        [
            "2. Sử dụng tiện ích bảo trì đĩa cứng",
            "Không định vị được cửa sổ Properties của ổ đĩa hoặc không hiểu phân mảnh là gì.",
            "Mở được Properties -> Tools; biết bấm nút Check Disk và Optimize theo hướng dẫn.",
            "Hiểu rõ khái niệm Track, Sector, Cluster; giải thích được vì sao đĩa từ bị phân mảnh.",
            "Phân tích chuyên sâu sự khác biệt bảo trì giữa HDD và SSD; chạy thành thạo Disk Cleanup."
        ],
        [
            "3. Sử dụng tiện ích trên di động",
            "Chưa biết cách tạo nhóm danh bạ hoặc không dùng được đồng hồ bấm giờ.",
            "Tạo được nhóm danh bạ mới; đặt được báo thức và bấm giờ đo thời gian.",
            "Khai thác tốt chức năng ghi mốc thời gian (Lap) 1% giây; biết xoá cache ứng dụng.",
            "Thành thạo cấu hình bảo mật sinh trắc học; quản lí toàn diện ứng dụng và bộ nhớ di động."
        ],
        [
            "4. Hiểu biết về cảm biến thông minh",
            "Chưa kể tên được các cảm biến có trên điện thoại thông minh.",
            "Kể tên được 2 - 3 cảm biến: cảm ứng màn hình, cảm biến vân tay, GPS.",
            "Giải thích được nguyên lí của cảm biến tiệm cận (tắt màn hình khi áp tai) và gia tốc kế.",
            "Mô tả chi tiết tác dụng của con quay hồi chuyển, cảm biến ánh sáng và từ kế la bàn."
        ],
        [
            "5. Ý thức an toàn và bảo quản thiết bị",
            "Thao tác thô bạo, tắt máy tính không đúng quy trình, để tệp bừa bãi ngoài Desktop.",
            "Có ý thức bảo quản máy tính; tắt máy đúng quy trình qua nút Start -> Shut down.",
            "Chủ động dọn rác thùng rác (Recycle Bin), không cài phần mềm lạ không rõ nguồn gốc.",
            "Định kì quét virus, bảo trì đĩa cứng, sao lưu dữ liệu quan trọng lên đám mây an toàn."
        ]
    ]
    engine.add_comparison_table(headers_rubric, rows_rubric)

    # V. HƯỚNG DẪN GIẢI CHI TIẾT CÂU HỎI SGK VÀ SBT
    engine.add_section_header("V", "Đáp án tác giả và hướng dẫn giải chi tiết toàn bộ câu hỏi SGK & SBT (2.1 - 2.7)")

    # 1. Câu hỏi SGK
    engine.add_subsection_header("1.", "Hướng dẫn giải Hoạt động SGK (Trang 10, 14)")

    engine.add_callout_box(
        "CÂU HỎI KHỞI ĐỘNG (SGK TRANG 10) & LUYỆN TẬP 1, 2 (SGK TRANG 14)",
        "• Khởi động (SGK Trang 10): Điểm tương đồng giữa giao diện HĐH PC và di động:\n"
        "  - Cả hai đều có màn hình chính (Desktop / Home screen) chứa các biểu tượng đại diện cho ứng dụng và dữ liệu.\n"
        "  - Đều có thanh trạng thái (Status bar) hiển thị giờ, thời lượng pin, kết nối mạng Wi-Fi/4G.\n"
        "  - Đều có thanh truy cập nhanh các ứng dụng ưa thích (Taskbar trên PC, thanh Dock trên smartphone).\n"
        "  - Đều hỗ trợ hệ thống thông báo (Notification Center) và bảng điều khiển cài đặt nhanh (Control Center / Action Center).\n\n"
        "• Luyện tập 1 (SGK Trang 14): Quản lí nhóm danh bạ trên di động:\n"
        "  - Mở ứng dụng Danh bạ (Contacts) -> Chọn tab Nhóm (Groups) -> Nhấn dấu '+' (Tạo nhóm mới) -> Nhập tên nhóm (ví dụ: 'Lớp 11A1') -> Chọn Thêm thành viên từ danh bạ có sẵn -> Lưu lại.\n"
        "  - Khi muốn gửi tin nhắn hoặc gọi điện cho cả nhóm, chỉ cần chọn tên nhóm rất tiện lợi.\n\n"
        "• Luyện tập 2 (SGK Trang 14): Ứng dụng đồng hồ bấm giờ thể thao 1% giây:\n"
        "  - Trong ứng dụng Đồng hồ (Clock), chọn thẻ Bấm giờ (Stopwatch).\n"
        "  - Nhấn Bắt đầu (Start) để tính giờ. Mỗi khi một vận động viên về đích hoặc hoàn thành 1 vòng chạy, nhấn nút Vòng (Lap) để ghi nhận mốc thời gian chính xác đến một phần trăm giây (0.01s).\n"
        "  - Nhấn Dừng (Stop) khi kết thúc và nhấn Đặt lại (Reset) để trở về 00:00.00."
    )

    engine.add_callout_box(
        "HOẠT ĐỘNG VẬN DỤNG 1 & 2 (SGK TRANG 14)",
        "• Vận dụng 1: Tiện ích dọn đĩa (Disk Cleanup) trong thẻ General của cửa sổ Properties:\n"
        "  - Nháy chuột phải vào ổ đĩa C: -> Chọn Properties -> Tại thẻ General, nháy chọn nút Disk Cleanup.\n"
        "  - Chức năng: Quét và xoá bỏ an toàn các tệp không cần thiết chiếm dụng dung lượng đĩa, bao gồm: Temporary Internet Files, Tệp cài đặt Windows Update cũ, Tệp kết xuất bộ nhớ lỗi, Thùng rác (Recycle Bin), Tệp hình thu nhỏ (Thumbnails).\n\n"
        "• Vận dụng 2: So sánh 4 phương pháp đăng nhập trên thiết bị di động:\n"
        "  1. Mật khẩu chữ & số (Password): Độ an toàn cao nhất nếu đặt dài và phức tạp, nhưng gõ chậm và dễ bị nhìn trộm.\n"
        "  2. Mã PIN số (4 - 6 số): Gõ nhanh hơn mật khẩu chữ, nhưng độ an toàn trung bình.\n"
        "  3. Cảm biến vân tay (Fingerprint): Rất nhanh (dưới 0.3s), bảo mật sinh trắc học cao; nhược điểm: khó nhận khi ngón tay bị ướt, trầy xước hoặc đeo găng tay.\n"
        "  4. Nhận diện khuôn mặt (Face ID / Face Unlock): Tiện lợi chỉ cần nhìn vào máy; camera 3D hồng ngoại bảo mật rất cao, nhưng camera 2D thông thường dễ bị đánh lừa bởi ảnh chụp."
    )

    # 2. SBT 2.1 đến 2.7
    engine.add_subsection_header("2.", "Đáp án tác giả và hướng dẫn giải toàn bộ bài tập Sách Bài Tập (SBT 2.1 - 2.7)")

    engine.add_callout_box(
        "BÀI 2.1 & 2.2 (SBT TRANG 7 - ĐÁP ÁN TRANG 42)",
        "• Bài 2.1: Tạo cây thư mục trên máy tính:\n"
        "  - Mở File Explorer, chọn ổ đĩa D: hoặc C:\\Users\\...\\Documents.\n"
        "  - Tạo thư mục gốc 'Tai lieu'. Bên trong 'Tai lieu', tạo 2 thư mục con: 'Cac bai hoc' và 'Nhac va video'.\n"
        "  - Trong 'Cac bai hoc', tạo các thư mục môn học: 'Toan', 'Tin hoc', 'Vat li'.\n"
        "  - Thực hành tạo tệp Word trong thư mục 'Tin hoc', thử sao chép sang thư mục 'Toan', đổi tên tệp (F2) và xoá tệp (Delete).\n\n"
        "• Bài 2.2: Tiện ích tìm kiếm tệp và tìm toàn văn (Full text search) trong File Explorer:\n"
        "  - Hướng dẫn tác giả chuẩn: Để tìm kiếm tệp, mở thư mục cần tìm qua File Explorer (hoặc chọn This PC để tìm trên toàn bộ máy tính).\n"
        "  - Nhập từ khoá vào ô Search ở góc trên bên phải cửa sổ rồi nhấn Enter.\n"
        "  - Đặc biệt: File Explorer hỗ trợ tìm kiếm toàn văn - không chỉ tìm các tệp có chứa từ khoá ở tên tệp, mà còn tìm cả các tệp có từ khoá nằm bên trong nội dung văn bản (đối với tệp docx, txt, pdf đã được lập chỉ mục Indexing)."
    )

    engine.add_callout_box(
        "BÀI 2.3 & 2.4 (SBT TRANG 7 - 8 - ĐÁP ÁN TRANG 43)",
        "• Bài 2.3: Tiện ích tìm kiếm chung nằm trên thanh công việc (Taskbar Search Box):\n"
        "  - Nháy vào biểu tượng kính lúp trên Taskbar (hoặc nhấn phím Windows + S).\n"
        "  - Nhập từ khoá cần tìm (ví dụ: 'Messenger', 'Word', 'Settings').\n"
        "  - HĐH cho phép lọc phạm vi tìm kiếm theo các tab: All (tất cả), Apps (chỉ tìm ứng dụng), Documents (chỉ tìm tệp tài liệu), Web (tìm trên Internet bằng Bing/Edge), Settings (cài đặt hệ thống).\n"
        "  - Người dùng có thể chạy ứng dụng, mở vị trí tệp hoặc ghim vào Start/Taskbar ngay tại menu kết quả.\n\n"
        "• Bài 2.4: Tiện ích nén tệp (ZIP, 7-Zip, RAR):\n"
        "  - Bản chất: Nén tệp giúp giảm dung lượng lưu trữ trên đĩa và giảm thời gian truyền tải qua mạng Internet.\n"
        "  - Tỉ lệ nén: Tuỳ thuộc bản chất tệp. Với tệp ảnh JPEG đã nén sẵn thì nén zip chỉ giảm được khoảng 10 - 15%; nhưng với tệp văn bản (DOCX, TXT, LOG) có thể nén giảm tới 70 - 80% dung lượng.\n"
        "  - Thao tác: Chọn các tệp/thư mục cần nén -> Nhấn chuột phải -> Chọn 'Compress to ZIP file' (trên Windows 11) hoặc 'Send to -> Compressed (zipped) folder' (trên Windows 10).\n"
        "  - Lưu ý tác giả SGV: Nên đặt tên tệp nén bằng tiếng Anh hoặc tiếng Việt không dấu để tránh lỗi khi giải nén trên các hệ điều hành khác."
    )

    engine.add_callout_box(
        "BÀI 2.5 (SBT TRANG 8 - ĐÁP ÁN TRANG 44)",
        "• Đề bài: Đường dẫn tệp, thư mục và biểu tượng tắt (Shortcut).\n"
        "• Đáp án tác giả chuẩn:\n"
        "  - Đường dẫn đầy đủ: Bắt đầu từ tên ổ đĩa, đi qua các thư mục phân cấp đến tệp tin đích. Ví dụ: C:\\tailieu\\baihoc\\tinhoc\\baitap.docx.\n"
        "  - Biểu tượng tắt (Shortcut): Là một tệp liên kết đặc biệt (phần mở rộng .lnk) chỉ chứa đường dẫn trỏ đến tệp hoặc thư mục gốc chứ không chứa dữ liệu thực.\n"
        "  - Dấu hiệu nhận biết trên Windows: Biểu tượng Shortcut luôn có một mũi tên nhỏ màu xanh uốn cong ở góc dưới bên trái icon.\n"
        "  - Cách tạo Shortcut: Nháy nút phải chuột vào tệp/thư mục -> Chọn 'Show more options' -> Chọn 'Send to -> Desktop (create shortcut)' hoặc 'Create shortcut'."
    )

    engine.add_callout_box(
        "BÀI 2.6* (SBT TRANG 9 - ĐÁP ÁN TRANG 44 - 45)",
        "• Đề bài: Tìm hiểu các cảm biến thường có trên điện thoại di động và tác dụng của chúng.\n"
        "• Đáp án tác giả chuẩn & Phân tích chuyên sâu:\n"
        "  1. Màn hình cảm ứng (Touch screen): Cảm ứng điện dung nhận diện cử chỉ chạm, vuốt, chụm mở ngón tay để phóng to thu nhỏ.\n"
        "  2. Cảm biến gia tốc (Accelerometer): Đo gia tốc chuyển động trong không gian 3 chiều; tự động xoay màn hình ngang/dọc, đếm bước chân khi đi bộ.\n"
        "  3. Con quay hồi chuyển (Gyroscope): Xác định sự thay đổi góc quay và định hướng chính xác; dùng trong chơi game đua xe nghiêng máy, ứng dụng thực tế ảo (VR).\n"
        "  4. Cảm biến tiệm cận (Proximity sensor): Phát hiện vật ở cự li gần; tự động tắt màn hình khi người dùng áp điện thoại lên tai để nghe cuộc gọi nhằm tiết kiệm pin và tránh chạm nhầm má.\n"
        "  5. Cảm biến ánh sáng (Ambient light sensor): Đo độ sáng môi trường xung quanh để tự động điều chỉnh độ sáng màn hình thích ứng (Auto-brightness).\n"
        "  6. Cảm biến định vị GPS & Từ kế (Magnetometer): Bắt sóng vệ tinh và đo từ trường Trái Đất làm la bàn chỉ hướng trên Google Maps.\n"
        "  7. Cảm biến vân tay & Cảm biến nhiệt: Xác thực sinh trắc học mở khoá và kiểm soát nhiệt độ bên trong máy để điều chỉnh xung nhịp chip tránh quá nhiệt."
    )

    engine.add_callout_box(
        "BÀI 2.7* (SBT TRANG 9 - ĐÁP ÁN TRANG 45)",
        "• Đề bài: Trải nghiệm phím tắt hệ thống thao tác với tệp và thư mục trên Windows.\n"
        "• Đáp án tác giả chuẩn:\n"
        "  - Ctrl + C: Sao chép (Copy) các tệp hoặc thư mục đang chọn vào Clipboard.\n"
        "  - Ctrl + X: Cắt (Cut) các tệp hoặc thư mục đang chọn.\n"
        "  - Ctrl + V: Dán (Paste) các tệp hoặc thư mục đã sao chép/cắt vào thư mục hiện hành.\n"
        "  - Ctrl + Shift + N: Phím tắt tạo nhanh một thư mục mới (New Folder).\n"
        "  - F2: Đổi tên (Rename) nhanh tệp hoặc thư mục đang được chọn.\n"
        "  - Delete: Xoá tệp đưa vào thùng rác (Recycle Bin); Shift + Delete: Xoá vĩnh viễn không qua thùng rác.\n"
        "  - Ctrl + Z: Hoàn tác (Undo) thao tác vừa thực hiện; Ctrl + Y: Làm lại (Redo).\n"
        "  - Windows + E: Khởi chạy nhanh cửa sổ File Explorer; Windows + D: Ẩn tất cả cửa sổ để về ngay màn hình Desktop."
    )

    # Lưu tài liệu ra file docx
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-11")
    os.makedirs(output_dir, exist_ok=True)
    docx_file = os.path.join(output_dir, "bai-02-thuc-hanh-su-dung-he-dieu-hanh.docx")
    
    engine.save(docx_file)
    print(f"[OK] Đã tạo thành công Kế hoạch bài dạy DOCX chuẩn CV 5512 tại: {docx_file}")

if __name__ == "__main__":
    create_lop11_bai02_document()
