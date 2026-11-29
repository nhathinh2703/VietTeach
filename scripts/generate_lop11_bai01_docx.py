# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 1: Hệ điều hành (Tin học 11 KNTT)
Chuẩn Công văn 5512/BGDĐT, tích hợp ma trận Rubric 4 mức độ và giải chi tiết toàn bộ bài tập SGK/SBT 1.1 - 1.8.
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_lop11_bai01_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 11 - Bài 1",
        subtitle="Hệ điều hành"
    )

    # Đầu trang hành chính
    engine.add_administrative_header(
        school_name="SỞ GIÁO DỤC VÀ ĐÀO TẠO ...\nTRƯỜNG THPT ...",
        teacher_info="GIÁO VIÊN: ...\nTỔ CHUYÊN MÔN: TIN HỌC"
    )

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 1",
        lesson_name="Hệ điều hành",
        topic="Chủ đề 1: Máy tính và xã hội tri thức",
        duration="02 tiết (90 phút)",
        grade_badge="TIN HỌC 11 (KNTT)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Trình bày được sơ lược lịch sử phát triển của các hệ điều hành thông dụng cho máy tính cá nhân (PC): từ giao diện dòng lệnh (CLI) thô sơ đến giao diện đồ hoạ (GUI), cơ chế cắm và chạy (Plug & Play), và sự phổ biến của Windows, macOS, Linux.", "•")
    engine.add_paragraph_body("Chỉ ra được các đặc điểm cơ bản và đặc thù của hệ điều hành dành cho thiết bị di động (Android, iOS): tối ưu hoá cảm ứng chạm, tiết kiệm năng lượng, tích hợp nhiều cảm biến thông minh và ưu tiên kết nối mạng không dây tốc độ cao.", "•")
    engine.add_paragraph_body("Trình bày được một cách khái quát mối quan hệ giữa ba thành phần then chốt: phần cứng, hệ điều hành và phần mềm ứng dụng; phân tích được vai trò của hệ điều hành như môi trường trung gian điều phối tài nguyên và phục vụ ứng dụng.", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa - Sử dụng và quản lý các phương tiện CNTT-TT): Hiểu rõ bản chất hoạt động của hệ điều hành đang sử dụng (Windows, macOS, Android, iOS), biết cách thao tác và tương tác hiệu quả với tài nguyên phần cứng qua môi trường hệ điều hành.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc - Tư duy giải quyết vấn đề với sự hỗ trợ của CNTT-TT): Phân tích được nguyên nhân vì sao máy tính đa năng bắt buộc phải có hệ điều hành trong khi các thiết bị chuyên dụng đơn giản chỉ cần vi điều khiển nhúng ROM.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLd - Tự học và học tập suốt đời với sự hỗ trợ của CNTT-TT): Chủ động tra cứu, tìm hiểu các khái niệm công nghệ máy tính chuyên sâu như đa nhiệm (multitasking), bộ nhớ ảo (virtual memory), hệ sinh thái nguồn mở Linux.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự nghiên cứu tài liệu SGK, so sánh đối chiếu giữa các hệ điều hành khác nhau trên máy tính và điện thoại thông minh.", "•")
    engine.add_paragraph_body("Năng lực giao tiếp và hợp tác: Làm việc nhóm sôi nổi trong các hoạt động thảo luận, phân loại chức năng và phản biện ưu nhược điểm của từng hệ điều hành.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Chăm chỉ: Tích cực tìm tòi, khám phá lịch sử công nghệ thông tin; chủ động tìm hiểu các tính năng bảo mật và tiện ích nâng cao của hệ điều hành.", "•")
    engine.add_paragraph_body("Trách nhiệm: Có ý thức bảo vệ tài nguyên máy tính, tôn trọng bản quyền hệ điều hành thương mại và ủng hộ các giải pháp phần mềm nguồn mở văn minh.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Giáo án điện tử, bài giảng trình chiếu PowerPoint 16:9 chuẩn nhận diện VietTeach.", bold_prefix="• 1. Giáo viên: ")
    engine.add_paragraph_body("Máy tính kết nối máy chiếu hoặc màn hình tương tác; máy tính cài sẵn hệ điều hành Windows và máy ảo Linux/Ubuntu (nếu có); thiết bị di động (smartphone/tablet Android hoặc iPhone).", bold_prefix="• ")
    engine.add_paragraph_body("Hình ảnh trực quan: Hình 1.1 (Giao diện lệnh DOS), Hình 1.2 (Giao diện đồ hoạ Windows), Hình 1.3 (Màn hình nền Ubuntu Desktop), Hình 1.4 (Sơ đồ mối quan hệ phần cứng - HĐH - ứng dụng).", bold_prefix="• ")
    engine.add_paragraph_body("Phiếu học tập số 1 (Phân loại 5 nhóm chức năng HĐH), Phiếu học tập số 2 (So sánh hệ điều hành PC và hệ điều hành di động).", bold_prefix="• ")
    engine.add_paragraph_body("Sách giáo khoa Tin học 11 - Định hướng Tin học ứng dụng (KNTT), Sách bài tập Tin học 11.", bold_prefix="• 2. Học sinh: ")
    engine.add_paragraph_body("Vở ghi bài, bút viết; quan sát và ghi nhận hệ điều hành đang chạy trên máy tính hoặc điện thoại của gia đình mình.", bold_prefix="• ")

    # III. TIẾN TRÌNH DẠY HỌC CHI TIẾT
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động: Bí mật khoảnh khắc máy tính thức giấc (10 phút)")
    engine.add_paragraph_body("Khơi gợi tính tò mò của học sinh về quá trình khởi động máy tính, đặt câu hỏi tại sao máy tính phải mất một khoảng thời gian chờ trước khi người dùng có thể thao tác, từ đó dẫn dắt vào vai trò không thể thiếu của hệ điều hành.", "a) Mục tiêu:")
    engine.add_paragraph_body("Giáo viên trình chiếu đoạn video ngắn hoặc bật một máy tính thật trong phòng học và nêu câu hỏi thảo luận:\n- Khi ta vừa nhấn nút nguồn (Power) của máy tính, màn hình thường xuất hiện các dòng chữ kiểm tra phần cứng hoặc logo thương hiệu, sau đó người dùng phải chờ một lát. Trong khoảng thời gian chờ đó, máy tính đang làm những công việc gì?\n- Nếu không có hệ điều hành thì chiếc máy tính có thể chạy được Word, Excel hay trình duyệt Chrome để ta lướt web hay không? Tại sao?", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh thảo luận nhóm bàn, trả lời: Trong thời gian chờ, máy tính kiểm tra phần cứng (POST) rồi nạp hệ điều hành từ ổ cứng vào bộ nhớ RAM. Nếu không có hệ điều hành, máy tính chỉ là một khối kim loại và mạch điện vô tri, các phần mềm ứng dụng hoàn toàn không thể khởi chạy được.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV nhận xét câu trả lời của học sinh, chốt ý và giới thiệu bài mới: Hệ điều hành chính là 'nhạc trưởng' điều phối toàn bộ tài nguyên máy móc và tạo ra môi trường để chúng ta làm việc. Hôm nay chúng ta sẽ tìm hiểu lịch sử ra đời và kiến trúc kì diệu của hệ điều hành qua Bài 1.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức mới
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (45 phút)")

    # 2.1 Lịch sử phát triển HĐH PC
    engine.add_paragraph_body("Nhiệm vụ 1: Lịch sử phát triển của hệ điều hành máy tính cá nhân (18 phút)", bold_prefix="2.1. ")
    engine.add_paragraph_body("GV yêu cầu HS đọc SGK trang 5 - 7, thảo luận nhóm 4 học sinh và thực hiện Hoạt động 1: Phân tích 5 nhóm chức năng của hệ điều hành và sự tiến hoá từ giao diện dòng lệnh sang đồ hoạ.", "a) Hướng dẫn tìm hiểu:")
    
    headers_funcs = ["Nhóm chức năng HĐH", "Nhiệm vụ cụ thể", "Ví dụ thực tế"]
    rows_funcs = [
        ["1. Quản lí thiết bị", "Điều phối, kiểm soát CPU, RAM, ổ đĩa, bàn phím, chuột, máy in, card đồ hoạ.", "Phân bổ dung lượng RAM cho các ứng dụng đang mở, gán quyền truy cập máy in."],
        ["2. Quản lí lưu trữ dữ liệu", "Tổ chức dữ liệu dưới dạng cây thư mục và tệp tin trên bộ nhớ ngoài.", "Tạo cấu trúc thư mục phân cấp, lưu tệp Word, kiểm soát dung lượng ổ đĩa."],
        ["3. Điều phối tài nguyên & môi trường thực thi", "Cung cấp môi trường chạy các tiến trình ứng dụng, phân chia thời gian xử lí của CPU.", "Chạy đa nhiệm đồng thời vừa soạn thảo văn bản, vừa tải tệp vừa nghe nhạc trực tuyến."],
        ["4. Cung cấp môi trường giao tiếp", "Tạo cầu nối trực quan giữa người dùng với máy tính qua màn hình, bàn phím, chuột.", "Giao diện cửa sổ, thanh công việc Taskbar, menu Start, icon ứng dụng."],
        ["5. Cung cấp các tiện ích hệ thống", "Các công cụ tối ưu, bảo trì, cấu hình mạng và an toàn thiết bị.", "Disk Defragmenter, Task Manager, Settings, Network Configuration."]
    ]
    engine.add_comparison_table(headers_funcs, rows_funcs)

    engine.add_paragraph_body("Tiếp theo, GV tổ chức cho HS phân tích hai bước tiến có tính cách mạng trong lịch sử HĐH máy tính cá nhân:", bold_prefix="• Bước tiến lịch sử: ")
    engine.add_paragraph_body("1. Cơ chế Plug & Play ('Cắm và chạy'): Thời kì đầu, mỗi thiết bị ngoại vi đều đòi hỏi người dùng phải tự tìm đĩa cài và cấu hình driver rất phức tạp. Plug & Play cho phép HĐH tự động nhận diện thiết bị ngay khi cắm vào và tự kích hoạt trình điều khiển phù hợp mà người dùng không cần can thiệp kĩ thuật.", "  - ")
    engine.add_paragraph_body("2. Từ giao diện dòng lệnh (CLI) sang giao diện đồ hoạ (GUI):", "  - ")

    headers_gui = ["Đặc tính so sánh", "Giao diện dòng lệnh (CLI - Command Line)", "Giao diện đồ hoạ (GUI - Graphical User Interface)"]
    rows_gui = [
        ["Đại diện tiêu biểu", "MS-DOS (Microsoft), UNIX Shell.", "Windows (3.0, 95, XP, 10, 11), macOS, Ubuntu Desktop."],
        ["Cách tương tác", "Gõ các câu lệnh bằng bàn phím theo đúng cú pháp chính xác (ví dụ: dir, copy, erase C:\\dulieu\\danhsach.txt).", "Dùng chuột hoặc màn hình cảm ứng bấm chọn biểu tượng (icon), cửa sổ (window), thực đơn (menu), kéo thả."],
        ["Độ khó đối với người dùng", "Rất cao: đòi hỏi người dùng phải ghi nhớ cú pháp lệnh, dễ gõ sai chính tả dẫn đến lỗi hệ thống.", "Rất dễ: trực quan, thân thiện, người dùng không cần nhớ lệnh chuyên môn vẫn dùng được máy tính."],
        ["Môi trường thực thi", "Đơn nhiệm (Single-task), màn hình đen chữ trắng đơn điệu.", "Đa nhiệm (Multi-tasking), đa màu sắc, hiển thị đồng thời nhiều cửa sổ ứng dụng song song."]
    ]
    engine.add_comparison_table(headers_gui, rows_gui)

    engine.add_callout_box(
        "KẾT LUẬN CỐT LÕI MỤC 1 (SGK TRANG 7-8)",
        "• Hệ điều hành máy tính cá nhân phát triển theo hướng ngày càng thân thiện, dễ sử dụng: chuyển từ giao diện dòng lệnh (CLI) sang giao diện đồ hoạ (GUI) và hỗ trợ nhận dạng tiếng nói.\n"
        "• Cơ chế Plug & Play giúp tự động nhận biết thiết bị ngoại vi khi kết nối.\n"
        "• Các HĐH PC phổ biến: Windows (Microsoft - chiếm ưu thế tuyệt đối thị phần PC thương mại), macOS (Apple - mượt mà, tối ưu cho dòng máy Mac), và Linux (nguồn mở, an toàn, ổn định cao do Linus Torvalds khởi xướng)."
    )

    # 2.2 HĐH cho thiết bị di động
    engine.add_paragraph_body("Nhiệm vụ 2: Hệ điều hành cho thiết bị di động (15 phút)", bold_prefix="2.2. ")
    engine.add_paragraph_body("GV tổ chức Hoạt động 2: Thảo luận điểm khác biệt giữa điện thoại thông minh (smartphone) và máy tính để bàn (PC).", "a) Hướng dẫn tìm hiểu:")
    
    headers_mobile = ["Tiêu chí phân tích", "Hệ điều hành máy tính cá nhân (PC OS)", "Hệ điều hành thiết bị di động (Mobile OS)"]
    rows_mobile = [
        ["Đối tượng & Thiết bị", "Máy tính để bàn (Desktop), Máy tính xách tay (Laptop).", "Điện thoại thông minh (Smartphone), Máy tính bảng (Tablet)."],
        ["Phương thức nhập liệu & Giao diện", "Bàn phím cơ vật lí, chuột rời, touchpad; làm việc trên nhiều cửa sổ lớn.", "Màn hình cảm ứng đa điểm (chạm, vuốt, véo), bàn phím ảo, nhận diện giọng nói, cử chỉ khuôn mặt."],
        ["Quản lí năng lượng (Pin)", "Cắm điện trực tiếp hoặc pin dung lượng lớn; chú trọng hiệu năng tối đa của CPU.", "Tối ưu hoá nghiêm ngặt tiết kiệm điện năng để kéo dài thời lượng pin suốt cả ngày."],
        ["Khả năng kết nối mạng", "Ưu tiên mạng dây LAN (Ethernet), Wi-Fi cố định trong văn phòng/gia đình.", "Liên tục kết nối mạng không dây di động mọi lúc mọi nơi (4G, 5G, Wi-Fi, Bluetooth, định vị GPS, NFC)."],
        ["Cảm biến tích hợp", "Hạn chế (chủ yếu có webcam, microphone).", "Đa dạng phong phú: cảm biến gia tốc, con quay hồi chuyển, la bàn số, vân tay, quét khuôn mặt 3D, cảm biến ánh sáng."],
        ["Hệ điều hành dẫn đầu", "Windows (Microsoft), macOS (Apple).", "Android (Google - mã nguồn mở nhân Linux), iOS (Apple - đóng kín tối ưu)."]
    ]
    engine.add_comparison_table(headers_mobile, rows_mobile)

    engine.add_callout_box(
        "KẾT LUẬN CỐT LÕI MỤC 2 (SGK TRANG 8)",
        "• Khác biệt then chốt của HĐH di động so với PC: Giao diện tối ưu hoá cho cảm ứng và hành vi người dùng; quản trị tiết kiệm năng lượng triệt để; kết nối không dây đa dạng (3G/4G/5G, GPS, Bluetooth, NFC); tích hợp sâu các cảm biến thông minh.\n"
        "• Hai hệ điều hành di động thống trị thị trường toàn cầu hiện nay là Android (Google) và iOS (Apple)."
    )

    # 2.3 Quan hệ phần cứng - HĐH - Ứng dụng
    engine.add_paragraph_body("Nhiệm vụ 3: Mối quan hệ giữa phần cứng, hệ điều hành và phần mềm ứng dụng (12 phút)", bold_prefix="2.3. ")
    engine.add_paragraph_body("GV chiếu sơ đồ Hình 1.4 (SGK Trang 9) và tổ chức thảo luận Hoạt động 3: Tại sao lò vi sóng, máy giặt chỉ cần vi xử lí nhúng ROM mà không cần HĐH, trong khi máy tính bắt buộc phải có HĐH?", "a) Hướng dẫn tìm hiểu:")
    engine.add_paragraph_body("1. Thiết bị chuyên dụng (Lò vi sóng, máy điều hoà, nồi cơm điện): Chỉ thực hiện một số chức năng cố định đã được lập trình sẵn trong vi mạch nhớ ROM. Bật nguồn là chạy chương trình đó trực tiếp trên phần cứng mà không có nhu cầu cài thêm ứng dụng mới, do đó không cần hệ điều hành.", "  - ")
    engine.add_paragraph_body("2. Thiết bị đa năng (Máy tính cá nhân, smartphone): Có nhu cầu nạp và chạy hàng nghìn chương trình ứng dụng khác nhau theo yêu cầu linh hoạt của người dùng. Mỗi ứng dụng đều cần ghi dữ liệu, xuất màn hình, truy xuất bộ nhớ. Nếu không có hệ điều hành, từng phần mềm ứng dụng sẽ phải tự viết mã điều khiển từng con ốc, cổng giao tiếp phần cứng – điều này là bất khả thi.", "  - ")
    engine.add_paragraph_body("3. Mối quan hệ 3 tầng kiến trúc:\n   • Người dùng (User) ➔ tương tác trực tiếp với Phần mềm ứng dụng (Application).\n   • Phần mềm ứng dụng ➔ gửi yêu cầu dịch vụ (System Call) đến Hệ điều hành (Operating System).\n   • Hệ điều hành ➔ trực tiếp điều khiển, ra lệnh và quản lí Phần cứng máy tính (Hardware: CPU, RAM, Đĩa cứng, Màn hình, Bàn phím).", "  - ")

    engine.add_callout_box(
        "KẾT LUẬN CỐT LÕI MỤC 3 (SGK TRANG 9)",
        "Hệ điều hành là phần mềm hệ thống đóng vai trò môi trường trung gian giúp các phần mềm ứng dụng khai thác hiệu quả tài nguyên phần cứng máy tính và bảo đảm các chương trình hoạt động hài hoà, không xung đột."
    )

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập củng cố kiến thức (15 phút)")
    engine.add_paragraph_body("Học sinh vận dụng kiến thức vừa học để giải quyết các câu hỏi trắc nghiệm khách quan và hoàn thành 2 bài tập phần Luyện tập trong SGK trang 9:", "• Hướng dẫn:")
    
    headers_practice = ["Câu hỏi luyện tập (SGK Trang 9)", "Gợi ý trả lời sư phạm chi tiết"]
    rows_practice = [
        ["Câu 1: Em hiểu thế nào về tính thân thiện của hệ điều hành?", "Tính thân thiện của HĐH thể hiện ở việc hệ thống dễ hiểu, dễ học và dễ sử dụng đối với người dùng phổ thông không chuyên về tin học: giao diện đồ hoạ trực quan (GUI) với các biểu tượng gợi nhớ; thao tác bằng chuột/chạm lướt thay vì phải gõ lệnh; thông báo lỗi bằng ngôn ngữ tự nhiên rõ ràng; cơ chế tự động nhận diện thiết bị cắm và chạy (Plug & Play); hỗ trợ giao tiếp bằng giọng nói."],
        ["Câu 2: Hệ điều hành cung cấp môi trường giao tiếp với người dùng như thế nào? Môi trường giao tiếp đó thể hiện như thế nào trên hệ điều hành Windows?", "• HĐH cung cấp môi trường giao tiếp bằng cách chuyển tải ý định của con người thành các chỉ thị điện tử và phản hồi kết quả trực quan trên màn hình.\n• Trên Windows, môi trường giao tiếp thể hiện rõ nét qua: Bàn làm việc (Desktop), thanh tác vụ (Taskbar), bảng chọn Start, các cửa sổ ứng dụng (Windows) có thể co giãn/di chuyển, hệ thống hộp thoại thông báo, con trỏ chuột, bàn phím ảo và trợ lí giọng nói."]
    ]
    engine.add_comparison_table(headers_practice, rows_practice)

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng và mở rộng (10 phút)")
    engine.add_paragraph_body("GV giao nhiệm vụ dự án nhỏ cho các nhóm học sinh tìm hiểu thực tế tại nhà:\n1. Khảo sát các thiết bị gia dụng thông minh trong gia đình: Kiểm tra Smart TV (TV thông minh), thiết bị giải trí Android Box. Tìm hiểu tên HĐH đang chạy (ví dụ: Google TV/Android TV trên Sony/TCL, webOS trên LG, Tizen trên Samsung).\n2. Tìm hiểu mối liên hệ lịch sử giữa UNIX và LINUX: Tại sao Linus Torvalds lại quyết định viết lại nhân Linux vào năm 1991 dựa trên nền tảng triết lí của UNIX?", "• Nhiệm vụ thực tế:")

    # IV. MA TRẬN VÀ TIÊU CHÍ ĐÁNH GIÁ (RUBRICS)
    engine.add_section_header("IV", "Ma trận và Tiêu chí đánh giá kết quả học tập (Rubrics)")
    
    headers_rubric = ["Tiêu chí đánh giá", "Mức 1: Nhận biết (Chưa đạt)", "Mức 2: Thông hiểu (Đạt)", "Mức 3: Vận dụng (Khá)", "Mức 4: Vận dụng cao (Tốt)"]
    rows_rubric = [
        [
            "1. Lịch sử và đặc điểm HĐH PC",
            "Nêu được tên một số HĐH phổ biến như Windows, Linux nhưng chưa phân biệt được CLI và GUI.",
            "Trình bày được 5 chức năng cơ bản của HĐH; phân biệt được giao diện dòng lệnh và giao diện đồ hoạ.",
            "So sánh rõ ràng ưu nhược điểm của Windows và Linux; giải thích được ý nghĩa cơ chế Plug & Play.",
            "Phân tích sâu sắc xu hướng phát triển HĐH tương lai: trí tuệ nhân tạo tích hợp, giao tiếp đa phương thức."
        ],
        [
            "2. Hệ điều hành thiết bị di động",
            "Chỉ kể được tên 2 hệ điều hành Android và iOS trên điện thoại thông minh.",
            "Nêu được các đặc trưng cơ bản: màn hình cảm ứng, kết nối mạng không dây và thời lượng pin.",
            "Phân tích được nguyên nhân HĐH di động ưu tiên tiết kiệm năng lượng và cách khai thác các cảm biến số.",
            "So sánh kiến trúc mở của Android với hệ sinh thái đóng kín tối ưu của Apple iOS; đề xuất lựa chọn phù hợp."
        ],
        [
            "3. Mối quan hệ Phần cứng - HĐH - Ứng dụng",
            "Nhận ra HĐH nằm giữa máy tính và phần mềm nhưng chưa giải thích được cơ chế.",
            "Vẽ và trình bày được sơ đồ 3 tầng: Phần cứng <-> Hệ điều hành <-> Phần mềm ứng dụng.",
            "Giải thích thuyết phục lí do máy tính đa năng bắt buộc cần HĐH còn lò vi sóng, nồi cơm điện thì không.",
            "Minh hoạ được luồng điều phối tài nguyên của HĐH khi có nhiều ứng dụng cùng tranh chấp CPU và RAM."
        ]
    ]
    engine.add_comparison_table(headers_rubric, rows_rubric)

    # V. ĐÁP ÁN VÀ HƯỚNG DẪN BÀI TẬP SGK VÀ SBT
    engine.add_section_header("V", "Hướng dẫn giải chi tiết bài tập SGK & Sách bài tập (SBT)")

    # 1. Câu hỏi SGK
    engine.add_subsection_header("1.", "Đáp án các câu hỏi dừng (Hộp xanh) trong SGK")
    
    engine.add_callout_box(
        "CÂU HỎI HỘP XANH TRANG 8 (MỤC 1 & MỤC 2 SGK)",
        "• Câu 1 (Mục 1): Các nhóm chức năng chính của HĐH gồm 5 nhóm: (1) Quản lí thiết bị; (2) Quản lí lưu trữ dữ liệu (tệp và thư mục); (3) Điều phối tài nguyên và tạo môi trường thực hiện ứng dụng; (4) Cung cấp môi trường giao tiếp người dùng; (5) Cung cấp các tiện ích hệ thống.\n"
        "• Câu 2 (Mục 1): Đặc điểm cơ bản của HĐH máy tính cá nhân: Phát triển theo hướng ngày càng thân thiện, dễ sử dụng (chuyển từ CLI sang GUI và nhận dạng tiếng nói); tích hợp cơ chế Plug & Play tự động nhận biết thiết bị ngoại vi.\n"
        "• Câu 1 (Mục 2): HĐH di động ưu tiên cao cho giao tiếp thân thiện và kết nối mạng di động vì: Người dùng thao tác trực tiếp trên màn hình nhỏ bằng ngón tay trong khi di chuyển; thiết bị di động có mục đích cốt lõi là liên lạc, cập nhật dữ liệu và chia sẻ thông tin mọi lúc mọi nơi qua sóng vô tuyến.\n"
        "• Câu 2 (Mục 2): Ba tiện ích thường có trên thiết bị di động: (1) Bản đồ định vị GPS - dẫn đường và tìm địa điểm; (2) Ứng dụng Camera chụp ảnh/quay phim kết hợp trí tuệ nhân tạo; (3) Ứng dụng theo dõi sức khoẻ (Health) đếm số bước chân và đo nhịp tim."
    )

    engine.add_callout_box(
        "CÂU HỎI HỘP XANH TRANG 9 (MỤC 3 SGK)",
        "• Câu 1: Thiết bị xử lí đa năng (như máy tính cá nhân, smartphone) cần có hệ điều hành vì người dùng có nhu cầu nạp, lưu trữ và thực thi đồng thời rất nhiều phần mềm ứng dụng khác nhau. Cần có một hệ thống phần mềm trung gian đứng ra quản lí bộ nhớ, phân phối năng lực CPU và ngăn ngừa xung đột giữa các ứng dụng.\n"
        "• Câu 2: Mối quan hệ giữa phần cứng, HĐH và phần mềm ứng dụng: Phần cứng cung cấp tài nguyên vật lí (CPU, RAM, ổ đĩa, màn hình); Hệ điều hành đóng vai trò nền tảng trung gian điều phối tài nguyên phần cứng; Phần mềm ứng dụng hoạt động dựa trên môi trường của hệ điều hành để đáp ứng các nhu cầu cụ thể của người dùng."
    )

    # 2. Bài tập Sách Bài Tập (SBT 1.1 đến 1.8)
    engine.add_subsection_header("2.", "Đáp án tác giả và hướng dẫn giải toàn bộ bài tập Sách Bài Tập (SBT)")

    engine.add_callout_box(
        "BÀI 1.1 (SBT TRANG 5 - ĐÁP ÁN TRANG 40)",
        "• Đề bài: Khi bật máy tính, người dùng cần phải chờ một lát để khởi động máy trước khi thực hiện công việc của mình. Những việc nào được làm trong thời gian khởi động máy?\n"
        "• Đáp án tác giả chuẩn: Khi khởi động máy tính, các phần mềm được ghi sẵn trong ROM (BIOS/UEFI) sẽ chạy để kiểm tra phần cứng (quá trình POST - Power-On Self-Test), sau đó tìm và nạp hệ điều hành từ bộ nhớ ngoài (ổ cứng/SSD) vào bộ nhớ trong (RAM) và khởi động hệ điều hành. Sau đó, máy tính mới sẵn sàng làm việc với các chương trình ứng dụng.\n"
        "• Phân tích sư phạm: Quá trình này gọi là Bootstrapping (Quá trình khởi động máy). Việc nạp HĐH vào RAM là bắt buộc vì CPU chỉ có thể đọc và thực thi trực tiếp các chỉ lệnh nằm trong bộ nhớ trong."
    )

    engine.add_callout_box(
        "BÀI 1.2 (SBT TRANG 6 - ĐÁP ÁN TRANG 40)",
        "• Đề bài: Loại công việc nào sau đây KHÔNG phải là chức năng của hệ điều hành?\n"
        "   A. Quản lí tệp và thư mục.\n"
        "   B. Diệt virus.\n"
        "   C. Điều phối các thiết bị của máy tính để thực hiện các chương trình ứng dụng.\n"
        "   D. Duyệt web.\n"
        "• Đáp án tác giả chuẩn: B và D.\n"
        "• Giải thích chi tiết: Diệt virus và duyệt web không phải là chức năng cốt lõi của hệ điều hành. Chúng là các phần mềm ứng dụng (Application Software). Người dùng có thể cài đặt thêm các ứng dụng duyệt web (Chrome, Firefox, Cốc Cốc) và phần mềm diệt virus độc lập tuỳ theo nhu cầu."
    )

    engine.add_callout_box(
        "BÀI 1.3 (SBT TRANG 6 - ĐÁP ÁN TRANG 40)",
        "• Đề bài: Công việc nào sau đây KHÔNG phải là chức năng của hệ điều hành?\n"
        "   A. Cung cấp môi trường để người sử dụng chạy các chương trình ứng dụng.\n"
        "   B. Soạn thảo văn bản.\n"
        "   C. Sao chép, xoá và chuyển các tệp dữ liệu.\n"
        "   D. Quản lí các thiết bị của máy tính.\n"
        "• Đáp án tác giả chuẩn: B.\n"
        "• Giải thích chi tiết: Soạn thảo văn bản là chức năng của phần mềm ứng dụng chuyên biệt (ví dụ: Microsoft Word, Google Docs). Hệ điều hành chỉ cung cấp môi trường để chương trình soạn thảo đó chạy được trên máy tính."
    )

    engine.add_callout_box(
        "BÀI 1.4 (SBT TRANG 6 - ĐÁP ÁN TRANG 40)",
        "• Đề bài: Phát biểu nào sau đây đúng?\n"
        "   A. Hệ điều hành là phần mềm quản lí máy tính để thực hiện một cách có hiệu quả các phần mềm ứng dụng.\n"
        "   B. Bất cứ một thiết bị nào điều khiển bằng chương trình đều có hệ điều hành.\n"
        "   C. Hệ điều hành chỉ có ở các máy tính để bàn, máy tính xách tay, điện thoại di động hay máy tính bảng.\n"
        "   D. Đối với các chương trình ứng dụng, người sử dụng có thể khởi động hoặc dừng trong khi máy tính đang hoạt động. Hệ điều hành cũng là một chương trình, người sử dụng cũng có thể dừng khi máy tính đang hoạt động.\n"
        "• Đáp án tác giả chuẩn: A.\n"
        "• Phân tích sư phạm các phương án sai:\n"
        "   - Phương án B sai vì không phải thiết bị nào điều khiển bằng chương trình cũng cần HĐH (ví dụ lò vi sóng, máy giặt chỉ cần vi mạch nhúng ROM).\n"
        "   - Phương án C sai vì HĐH còn có mặt trên máy chủ, siêu máy tính, Smart TV, ô tô tự lái, robot công nghiệp.\n"
        "   - Phương án D sai vì HĐH là môi trường nền móng để chạy các ứng dụng nên nó luôn phải hoạt động liên tục, chỉ dừng lại khi tắt nguồn máy tính."
    )

    engine.add_callout_box(
        "BÀI 1.5 (SBT TRANG 6 - ĐÁP ÁN TRANG 40)",
        "• Đề bài: Em hãy nêu đặc điểm của hệ điều hành cho máy tính cá nhân và đặc điểm của hệ điều hành cho thiết bị di động.\n"
        "• Đáp án tác giả chuẩn:\n"
        "   - Hệ điều hành máy tính cá nhân: Thân thiện, dễ dùng đối với người dùng thông qua giao diện đồ hoạ (GUI), cửa sổ đa nhiệm, hỗ trợ chuột và bàn phím vật lí, hỗ trợ đa dạng thiết bị ngoại vi qua Plug & Play.\n"
        "   - Hệ điều hành thiết bị di động: Về thực chất thiết bị di động cũng là một loại máy tính cá nhân nhưng rất nhỏ gọn và di chuyển thường xuyên; vì vậy HĐH di động chú trọng năng lực kết nối mạng không dây (4G/5G, Wi-Fi, GPS) và sử dụng nhiều phương thức giao tiếp tiện lợi dựa trên màn hình cảm ứng và các cảm biến thông minh."
    )

    engine.add_callout_box(
        "BÀI 1.6 (SBT TRANG 6 - ĐÁP ÁN TRANG 40)",
        "• Đề bài: Các chức năng tạo môi trường tương tác với người dùng được thể hiện cụ thể như thế nào trên hệ điều hành Windows?\n"
        "• Đáp án tác giả chuẩn: Trong hệ điều hành Windows, các chức năng liên quan đến giao tiếp người dùng gồm những công việc cụ thể sau:\n"
        "   1. Tổ chức lưu trữ thông tin (tệp và thư mục) trực quan thông qua công cụ File Explorer.\n"
        "   2. Cấu hình phần cứng và thiết lập kết nối mạng thông qua bảng điều khiển Control Panel hoặc ứng dụng Settings.\n"
        "   3. Khởi chạy và quản lí các chương trình ứng dụng bằng cách nhấp chọn biểu tượng (icon) trên Desktop, thanh Taskbar hoặc menu Start."
    )

    engine.add_callout_box(
        "BÀI 1.7 (SBT TRANG 6 - ĐÁP ÁN TRANG 40-41)",
        "• Đề bài: Ngày nay, nhiều loại ti vi thông minh có hệ điều hành. Các chức năng tạo môi trường để chạy ứng dụng và cung cấp môi trường tương tác với người sử dụng được thể hiện như thế nào đối với một loại ti vi cụ thể mà em biết?\n"
        "• Đáp án tác giả chuẩn: Nhiều ti vi thông minh hiện nay có hệ điều hành riêng, ví dụ: Tizen của Samsung, webOS của LG, Android TV/Google TV của Sony... Các hệ điều hành này đều cho phép kết nối Internet và kết nối với các thiết bị ngoại vi qua Bluetooth/HDMI. Việc giao tiếp với người dùng được thực hiện thông qua điều khiển từ xa (remote control) hoặc điều khiển bằng giọng nói.\n"
        "• Minh chứng thực tế: Trên giao diện màn hình ti vi, HĐH hiển thị cửa sổ ứng dụng trực quan (Youtube, Netflix, FPT Play). Người dùng dùng phím điều hướng hoặc con trỏ chuột bay để chọn ứng dụng, điều chỉnh âm lượng và cấu hình kết nối mạng Wi-Fi dễ dàng."
    )

    engine.add_callout_box(
        "BÀI 1.8* (SBT TRANG 6 - ĐÁP ÁN TRANG 41-42)",
        "• Đề bài: Tìm hiểu các tính năng then chốt của hệ điều hành hiện đại bắt đầu xuất hiện từ thế hệ máy tính thứ ba: Đa chương trình (multi-program), Phân chia thời gian (time-sharing), Đa nhiệm (multi-task), Đa người dùng (multi-user), Bộ nhớ ảo (virtual-memory).\n"
        "• Đáp án tác giả chuẩn & Phân tích chuyên sâu:\n"
        "   1. Đa chương trình (Multi-program): Chế độ nạp đồng thời nhiều chương trình vào bộ nhớ và xử lí theo thứ tự ưu tiên nhất định; khi một chương trình chờ I/O, máy tính tự động chuyển sang xử lí chương trình khác nhằm giảm thời gian CPU rỗi.\n"
        "   2. Phân chia thời gian (Time-sharing): Thời gian làm việc của CPU được chia thành các lát cắt siêu ngắn (vài phần nghìn giây), luân phiên cấp phát cho từng chương trình lần lượt.\n"
        "   3. Đa nhiệm (Multi-task): Làm việc trong chế độ phân chia thời gian, cho phép một người dùng chạy cùng lúc nhiều ứng dụng (vừa gõ Word, vừa nghe nhạc, vừa tải tệp) mà không cảm thấy chương trình bị trễ.\n"
        "   4. Đa người dùng (Multi-user): Cho phép nhiều người cùng đăng nhập và làm việc đồng thời trên một máy tính máy chủ (như UNIX, Windows Server).\n"
        "   5. Bộ nhớ ảo (Virtual Memory): Kĩ thuật dùng một phần dung lượng ổ cứng làm vùng đệm bổ sung cho RAM, giúp máy tính có thể chạy được những chương trình lớn hơn rất nhiều so với dung lượng RAM thực tế có sẵn."
    )

    # Lưu tài liệu ra file docx
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-11")
    os.makedirs(output_dir, exist_ok=True)
    docx_file = os.path.join(output_dir, "bai-01-he-dieu-hanh.docx")
    
    engine.save(docx_file)
    print(f"[OK] Đã tạo thành công Kế hoạch bài dạy DOCX chuẩn CV 5512 tại: {docx_file}")

if __name__ == "__main__":
    create_lop11_bai01_document()
