# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 2: Phần mềm máy tính (Tin học 7 KNTT)
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm phát triển phẩm chất - năng lực
và toàn bộ 16 bài tập SBT (2.1 - 2.16) được biên soạn công phu kèm đáp án tác giả và phân tích sư phạm chuyên sâu.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_lop07_bai02_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 7 - Bài 2",
        subtitle="Phần mềm máy tính"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 2",
        lesson_name="Phần mềm máy tính",
        topic="Chủ đề 1: Máy tính và cộng đồng",
        duration="02 tiết (90 phút)",
        grade_badge="TIN HỌC 7 (KNTT)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Giải thích được vai trò không thể thiếu và các chức năng nền tảng của Hệ điều hành (Operating System - OS) đối với hệ thống máy tính.", "•")
    engine.add_paragraph_body("Phân biệt rõ ràng giữa Hệ điều hành (phần mềm hệ thống) và Phần mềm ứng dụng (Application Software) về mặt bản chất, mục đích sử dụng và đối tượng quản lý.", "•")
    engine.add_paragraph_body("Giải thích được mối quan hệ phụ thuộc một chiều giữa phần mềm ứng dụng và hệ điều hành thông qua mô hình phân tầng kiến trúc máy tính.", "•")
    engine.add_paragraph_body("Nêu được quy tắc đặt tên tệp, ý nghĩa của phần mở rộng tệp (File Extension) và nhận biết các loại tệp phổ biến (văn bản, bảng tính, hình ảnh, âm thanh, video, chương trình thực thi).", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa - Sử dụng và quản lý các phương tiện CNTT-TT): Kể tên được các hệ điều hành phổ biến trên máy tính (Windows, Linux, macOS) và trên thiết bị di động (Android, iOS); nhận biết được tệp thuộc loại nào dựa vào đuôi mở rộng và biết chọn đúng phần mềm ứng dụng tương ứng để mở tệp.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc - Giải quyết vấn đề với sự trợ giúp của CNTT-TT): Thao tác thành thạo việc bật/tắt hiển thị phần mở rộng tệp (File name extensions) trong File Explorer; xử lý đúng cách khi mở tệp chưa có ứng dụng mặc định liên kết (Open with).", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Chủ động khám phá các tiện ích phần mềm có sẵn trong hệ điều hành Windows như Paint, Voice Recorder, Windows Media Player, Task Manager, Date and Time.", "•")
    engine.add_paragraph_body("Năng lực giao tiếp và hợp tác: Tích cực thảo luận nhóm, biết lắng nghe và phản biện khoa học khi phân tích vai trò của hệ điều hành và nguy cơ an toàn thông tin khi chạy tệp lạ.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Chăm chỉ: Tích cực tìm hiểu cấu trúc hệ thống, chủ động rèn luyện kỹ năng quản lý tệp tin và ứng dụng trên máy tính.", "•")
    engine.add_paragraph_body("Trách nhiệm: Nâng cao ý thức an toàn thông tin, không tùy tiện tải hoặc mở các tệp thực thi lạ (.exe, .msi, .bat); tôn trọng bản quyền phần mềm và sử dụng phần mềm hợp pháp.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Giáo án điện tử, bài giảng trình chiếu PowerPoint 16:9 thiết kế đồng bộ theo nhận diện VietTeach.", bold_prefix="• 1. Giáo viên: ")
    engine.add_paragraph_body("Phòng máy tính kết nối mạng LAN/Internet, cài sẵn hệ điều hành Windows 10/11 cùng các phần mềm ứng dụng học tập thông dụng (MS Office, Google Chrome, Paint, Scratch, Unikey...).", bold_prefix="• ")
    engine.add_paragraph_body("Bộ học liệu trực quan: Sơ đồ phân tầng kiến trúc máy tính 4 lớp, bảng mẫu các phần mở rộng tệp tin và ứng dụng mở mặc định.", bold_prefix="• ")
    engine.add_paragraph_body("Phiếu học tập số 1 (Phân biệt HĐH và Phần mềm ứng dụng), Phiếu học tập số 2 (Giải mã phần mở rộng tệp tin).", bold_prefix="• ")
    engine.add_paragraph_body("Sách giáo khoa Tin học 7 (KNTT), Sách bài tập Tin học 7 (KNTT - Bài 2).", bold_prefix="• 2. Học sinh: ")
    engine.add_paragraph_body("Vở ghi bài, bút viết; chuẩn bị trước thông tin về hệ điều hành đang dùng trên điện thoại hoặc máy tính gia đình.", bold_prefix="• ")

    # III. TIẾN TRÌNH DẠY HỌC CHI TIẾT
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động: Điều gì diễn ra sau khi bấm nút nguồn máy tính? (10 phút)")
    engine.add_paragraph_body("Kích hoạt tư duy tò mò và trải nghiệm thực tiễn của học sinh về quá trình khởi động máy tính, giúp học sinh nhận thức được sự tồn tại của một 'người quản gia vô hình' điều khiển toàn bộ thiết bị trước khi con người mở bất kỳ ứng dụng nào.", "a) Mục tiêu:")
    engine.add_paragraph_body("Giáo viên nêu tình huống thực tế:\n'Mỗi khi bật máy tính, em phải chờ màn hình hiển thị logo, con trỏ quay tròn, rồi mới xuất hiện màn hình Desktop với thanh Taskbar và các biểu tượng icon. Sau đó, em nháy đúp chuột vào biểu tượng Word thì mới bắt đầu gõ văn bản được.'\nCâu hỏi thảo luận:\n1. Chương trình nào đã điều khiển máy tính trong giai đoạn chờ đó?\n2. Nếu không có chương trình này, phần mềm Word hay Paint có thể tự chạy được không?", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh bước đầu trả lời được: Đó là Hệ điều hành (ví dụ Windows). Không có hệ điều hành thì máy tính không thể khởi động được và phần mềm Word không thể tự chạy.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV gọi 2 - 3 HS phát biểu suy nghĩ cá nhân. Cả lớp lắng nghe và nhận xét.\nGV dẫn dắt: Máy tính có phần cứng (thân máy, CPU, RAM, màn hình...), nhưng để phần cứng hoạt động và để con người sử dụng được thì cần có PHẦN MỀM. Trong đó, có phần mềm đóng vai trò chỉ huy toàn diện (Hệ điều hành), có phần mềm phục vụ từng công việc cụ thể (Phần mềm ứng dụng). Bài học hôm nay sẽ giúp các em hiểu rõ bản chất của chúng.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (45 phút)")
    
    # 2.1 Hệ điều hành
    engine.add_paragraph_body("Nhiệm vụ 1: Khám phá Hệ điều hành và các chức năng cơ bản (15 phút)", bold_prefix="2.1. ")
    engine.add_paragraph_body("Học sinh đọc mục 1 SGK (trang 10 - 11), quan sát Hình 2.1 và hoàn thành bảng phân tích chức năng của Hệ điều hành:", "a) Hướng dẫn tìm hiểu:")
    
    headers_os = ["Lĩnh vực chức năng", "Nhiệm vụ cụ thể của Hệ điều hành", "Ví dụ minh họa thực tế"]
    rows_os = [
        ["Quản lý phần cứng", "Điều khiển, phân phối và chia sẻ tài nguyên phần cứng (CPU, bộ nhớ RAM, thiết bị vào-ra, ổ cứng).", "Điều phối lệnh in từ Word ra máy in; phân phối thời gian xử lý CPU cho từng ứng dụng."],
        ["Tổ chức dữ liệu", "Quản lý việc tạo lập, sao chép, di chuyển, xóa và lưu trữ các tệp và thư mục trên ổ đĩa.", "Tổ chức ổ đĩa C:, D: thành các thư mục lồng nhau; đọc/ghi dữ liệu an toàn."],
        ["Giao diện người dùng", "Cung cấp môi trường trực quan để con người ra lệnh cho máy tính thông qua chuột, bàn phím, màn hình.", "Giao diện đồ họa (GUI) với cửa sổ (Window), biểu tượng (Icon), thanh công cụ, menu Start."],
        ["Môi trường thực thi", "Nạp phần mềm ứng dụng từ ổ cứng vào bộ nhớ RAM, khởi động và giám sát quá trình chạy.", "Khi nháy đúp chuột vào biểu tượng Paint, HĐH cấp phát bộ nhớ và kích hoạt Paint chạy."],
        ["Tiện ích hệ thống", "Cung cấp các công cụ quản trị: đồng hồ ngày giờ, quản lý mạng, cài đặt thiết bị, bảo mật, tài khoản.", "Quản lý ngày giờ hệ thống qua chip RTC; công cụ Task Manager tắt ứng dụng bị treo."]
    ]
    engine.add_comparison_table(headers_os, rows_os)

    engine.add_callout_box(
        "KẾT LUẬN CỐT LÕI VỀ HỆ ĐIỀU HÀNH (OPERATING SYSTEM - OS)",
        "• Hệ điều hành là phần mềm hệ thống quan trọng nhất, trực tiếp điều khiển phần cứng máy tính và tạo môi trường để các phần mềm ứng dụng vận hành.\n"
        "• Nếu không có hệ điều hành, máy tính chỉ là một khối linh kiện điện tử vô tri, không thể sử dụng được.\n"
        "• Các hệ điều hành thông dụng hiện nay:\n"
        "  - Máy tính để bàn và máy tính xách tay: Windows (Microsoft), macOS (Apple), Linux (mã nguồn mở Ubuntu, Fedora...).\n"
        "  - Thiết bị di động (điện thoại thông minh, máy tính bảng): Android (Google), iOS (Apple)."
    )

    # 2.2 Phần mềm ứng dụng
    engine.add_paragraph_body("Nhiệm vụ 2: Tìm hiểu Phần mềm ứng dụng (10 phút)", bold_prefix="2.2. ")
    engine.add_paragraph_body("Học sinh đọc mục 2 SGK (trang 11 - 12) và thảo luận theo cặp: Kể tên các phần mềm ứng dụng em đã từng sử dụng và công việc tương ứng mà phần mềm đó thực hiện.", "a) Hướng dẫn tìm hiểu:")

    headers_app = ["Nhóm ứng dụng", "Phần mềm tiêu biểu", "Mục đích sử dụng chính của người dùng"]
    rows_app = [
        ["Soạn thảo văn bản", "Microsoft Word, Google Docs, LibreOffice Writer", "Soạn thảo bài tập làm văn, làm báo cáo, viết thư, tạo tài liệu in ấn."],
        ["Bảng tính điện tử", "Microsoft Excel, Google Sheets", "Tính toán số liệu, lập bảng điểm, vẽ biểu đồ thống kê, quản lý thu chi."],
        ["Trình chiếu đa phương tiện", "Microsoft PowerPoint, Canva, Google Slides", "Thiết kế bài giảng điện tử, bài thuyết trình báo cáo dự án."],
        ["Duyệt web & Tra cứu", "Google Chrome, Microsoft Edge, Cốc Cốc, Firefox", "Duyệt Internet, tra cứu tài liệu học tập, xem video, gửi email."],
        ["Xử lý đồ họa & ảnh", "Microsoft Paint, Adobe Photoshop, GIMP", "Vẽ tranh minh họa, chỉnh sửa ảnh kỷ niệm, thiết kế đồ họa đơn giản."],
        ["Giải trí đa phương tiện", "Windows Media Player, Groove Music, VLC", "Nghe nhạc (.mp3), xem video bài giảng (.mp4), xem ảnh."],
        ["Lập trình & Học tập", "Scratch, Python IDLE, GeoGebra, XMind", "Học tư duy lập trình kéo thả, vẽ hình học động, vẽ sơ đồ tư duy."]
    ]
    engine.add_comparison_table(headers_app, rows_app)

    # 2.3 Mối quan hệ giữa HĐH và PM ứng dụng
    engine.add_paragraph_body("Nhiệm vụ 3: Phân tích mối quan hệ phụ thuộc giữa HĐH và PM ứng dụng (10 phút)", bold_prefix="2.3. ")
    engine.add_paragraph_body("Giáo viên trình chiếu Sơ đồ phân tầng kiến trúc máy tính 4 lớp và đặt câu hỏi kích thích tư duy:", "a) Hướng dẫn tìm hiểu:")

    headers_rel = ["Tầng kiến trúc", "Thành phần tương ứng", "Vai trò và mối quan hệ tương tác"]
    rows_rel = [
        ["Tầng 1 (Cao nhất)", "Người dùng (User)", "Ra lệnh, nhập dữ liệu và nhận kết quả thông qua giao diện phần mềm ứng dụng hoặc HĐH."],
        ["Tầng 2", "Phần mềm ứng dụng (Apps)", "Chạy trên nền hệ điều hành; gửi yêu cầu tài nguyên (bộ nhớ, màn hình, tệp) xuống cho HĐH."],
        ["Tầng 3", "Hệ điều hành (OS)", "Đóng vai trò CẦU NỐI VÀ QUẢN GIA: Tiếp nhận yêu cầu từ ứng dụng, điều phối tài nguyên phần cứng, trả lời kết quả."],
        ["Tầng 4 (Thấp nhất)", "Phần cứng (Hardware)", "CPU, RAM, Ổ cứng, Bo mạch chủ, Bàn phím, Màn hình... thực thi các lệnh vật lý theo sự điều khiển của HĐH."]
    ]
    engine.add_comparison_table(headers_rel, rows_rel)

    engine.add_callout_box(
        "QUY TẮC PHỤ THUỘC BẢN CHẤT (SBT 2.15)",
        "• Phần mềm ứng dụng PHỤ THUỘC vào Hệ điều hành: Phần mềm ứng dụng không thể chạy trực tiếp trên phần cứng thô ráp. Bắt buộc phải có Hệ điều hành nạp ứng dụng vào bộ nhớ và cấp quyền truy cập tài nguyên thì ứng dụng mới chạy được.\n"
        "• Hệ điều hành ĐỘC LẬP hơn: HĐH có thể vận hành ổn định mà không cần có bất kỳ phần mềm ứng dụng nào chạy bên trên (ví dụ màn hình Desktop lúc vừa khởi động xong).\n"
        "• Hệ điều hành đóng vai trò là 'Môi trường sống' và 'Cầu nối trung gian' giữa con người - phần mềm ứng dụng - phần cứng máy tính."
    )

    # 2.4 Quản lý tệp và Phần mở rộng
    engine.add_paragraph_body("Nhiệm vụ 4: Cấu trúc tên tệp và Ý nghĩa của phần mở rộng tệp (10 phút)", bold_prefix="2.4. ")
    engine.add_paragraph_body("Học sinh đọc mục 3 SGK (trang 12 - 13) và làm rõ cấu trúc tên tệp: <Tên tệp>.<Phần mở rộng>.", "a) Hướng dẫn tìm hiểu:")

    headers_ext = ["Nhóm định dạng", "Phần mở rộng phổ biến", "Ứng dụng mở mặc định", "Đặc điểm nhận biết"]
    rows_ext = [
        ["Văn bản & Tài liệu", ".docx, .doc, .txt, .pdf, .rtf", "MS Word, Notepad, Adobe Acrobat Reader", "Lưu trữ chữ viết, định dạng văn bản, báo cáo, bài làm."],
        ["Trình chiếu & Bảng tính", ".pptx, .ppt, .xlsx, .xls", "MS PowerPoint, MS Excel", "Bài thuyết trình nhiều slide; bảng tính chứa công thức số liệu."],
        ["Âm thanh (Audio)", ".mp3, .wav, .wma, .m4a", "Windows Media Player, Voice Recorder", "Bài hát, bản thu âm bài giảng, nhạc chuông."],
        ["Hình ảnh (Image)", ".jpg, .png, .bmp, .gif, .svg", "MS Paint, Photos, Photoshop", "Ảnh chụp kỹ thuật số, tranh vẽ đồ họa, hình ảnh minh họa."],
        ["Video / Phim", ".mp4, .avi, .mkv, .wmv, .flv", "Windows Media Player, Movies & TV, VLC", "Phim, clip ca nhạc, video bài giảng trực tuyến."],
        ["Chương trình thực thi", ".exe, .msi, .com, .bat", "Hệ điều hành trực tiếp nạp và chạy", "Bộ cài đặt phần mềm, chương trình khởi chạy (LƯU Ý AN TOÀN MÃ ĐỘC)."],
        ["Dự án học tập", ".sb3 (Scratch 3), .py (Python)", "Scratch Desktop, Python IDLE", "Mã nguồn chương trình học lập trình."]
    ]
    engine.add_comparison_table(headers_ext, rows_ext)

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập (20 phút)")
    engine.add_paragraph_body("Củng cố vững chắc kiến thức về phân biệt chức năng HĐH vs PM ứng dụng, nhận diện phần mở rộng tệp và mối quan hệ kiến trúc máy tính.", "a) Mục tiêu:")
    engine.add_paragraph_body("Học sinh hoàn thành các bài tập trắc nghiệm nhanh trên lớp (SBT 2.1, 2.2, 2.3, 2.8, 2.10, 2.15):\n- Câu 1: Xác định chức năng của HĐH và PM ứng dụng.\n- Câu 2: Ghép nối phần mở rộng với nhóm tệp tương ứng.\n- Câu 3: Giải thích mối quan hệ phụ thuộc giữa phần mềm ứng dụng và HĐH.", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh ghi đáp án chính xác vào vở hoặc bảng con, giải thích được lý do lựa chọn.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV tổ chức trò chơi 'Ai nhanh hơn': Chiếu từng câu hỏi trắc nghiệm, HS giơ bảng đáp án A, B, C, D. GV gọi 1 học sinh giải thích bản chất kiến trúc đằng sau mỗi đáp án.", "d) Tổ chức thực hiện:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng và mở rộng (15 phút)")
    engine.add_paragraph_body("Vận dụng kiến thức bài học vào thực tế quản lý tệp tin và tìm hiểu các công cụ tiện ích tích hợp sẵn trong máy tính.", "a) Mục tiêu:")
    engine.add_paragraph_body("Giao nhiệm vụ thực hành:\n1. Mở File Explorer trên máy tính, kích hoạt chế độ xem 'File name extensions' (tab View) để quan sát các đuôi tệp trong thư mục Documents.\n2. Mở ứng dụng Task Manager (bấm tổ hợp phím Ctrl + Shift + Esc) để quan sát danh sách các tiến trình ứng dụng đang chạy và tài nguyên CPU/RAM mà chúng đang tiêu thụ do HĐH điều phối.\n3. Tìm hiểu công cụ chỉnh sửa ngày giờ máy tính (Date and Time) và phân tích tại sao đây là chức năng của HĐH mà không phải của ứng dụng.", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh chụp lại màn hình File Explorer hiển thị đuôi tệp và viết đoạn nhận xét ngắn về vai trò của Task Manager trong vở bài tập.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV hướng dẫn học sinh thao tác trên máy tính phòng thực hành hoặc giao về nhà làm trên máy tính cá nhân. Nhắc nhở quy tắc an toàn: Không tự ý xóa các tệp hệ thống có đuôi .sys, .dll trong ổ đĩa C:.", "d) Tổ chức thực hiện:")

    # IV. RUBRIC ĐÁNH GIÁ NĂNG LỰC
    engine.add_section_header("IV", "Ma trận Rubric đánh giá năng lực học sinh (4 mức độ)")
    
    headers_rubric = ["Tiêu chí đánh giá", "Mức 1: Biết (Cần cố gắng)", "Mức 2: Hiểu (Đạt)", "Mức 3: Vận dụng (Khá)", "Mức 4: Vận dụng cao (Tốt)"]
    rows_rubric = [
        [
            "1. Nhận biết Hệ điều hành & Phần mềm ứng dụng",
            "Nêu được định nghĩa sơ lược về HĐH và PM ứng dụng; kể tên được 1 - 2 HĐH quen thuộc.",
            "Phân biệt được sự khác nhau cơ bản giữa HĐH và PM ứng dụng; kể tên đầy đủ các HĐH phổ biến cho máy tính và điện thoại.",
            "Phân tích đúng chức năng cụ thể nào do HĐH thực hiện, chức năng nào do PM ứng dụng đảm nhiệm.",
            "Giải thích sâu sắc mô hình phân tầng kiến trúc máy tính; phân tích tính độc lập của HĐH và tính phụ thuộc của PM ứng dụng."
        ],
        [
            "2. Quản lý tệp và Phần mở rộng",
            "Chỉ ra được phần tên và phần mở rộng trong tên tệp khi có dấu chấm phân cách.",
            "Hiểu được vai trò của phần mở rộng trong việc định dạng loại tệp và gợi ý phần mềm mở tệp.",
            "Phân loại thành thạo các đuôi tệp thông dụng (.docx, .xlsx, .mp3, .mp4, .png, .exe, .sb3) vào đúng nhóm tương ứng.",
            "Giải thích được nguy cơ lây nhiễm virus từ tệp có đuôi giả mạo (ví dụ: BaiTap.docx.exe); biết cách bật tính năng bảo vệ an toàn."
        ],
        [
            "3. Sử dụng tiện ích có sẵn trong HĐH",
            "Biết mở một số tiện ích quen thuộc như Paint hoặc Windows Media Player.",
            "Hiểu được các tiện ích Paint, Voice Recorder, Media Player là phần mềm được cài đặt sẵn cùng HĐH Windows.",
            "Sử dụng thành thạo Paint để xem/sửa ảnh, Voice Recorder để ghi âm và Media Player để phát âm thanh/video.",
            "Sử dụng được Task Manager để giám sát tài nguyên CPU/RAM, biết đóng an toàn các ứng dụng bị treo mà không cần tắt nguồn cưỡng bức."
        ],
        [
            "4. Phẩm chất và Trách nhiệm số",
            "Có ý thức bảo vệ máy tính nhưng đôi khi vẫn mở các tệp lạ không rõ nguồn gốc.",
            "Thực hiện đúng quy tắc sử dụng phần mềm; không tự ý đổi đuôi mở rộng làm hỏng liên kết tệp.",
            "Chủ động cảnh báo bạn bè khi thấy tệp lạ có đuôi .exe; tôn trọng quyền tác giả và bản quyền phần mềm.",
            "Lan tỏa thói quen sử dụng phần mềm có bản quyền và nguồn mở hợp pháp; có tư duy phản biện cao khi tiếp cận công nghệ mới."
        ]
    ]
    engine.add_comparison_table(headers_rubric, rows_rubric)

    # V. HƯỚNG DẪN GIẢI CHI TIẾT TOÀN BỘ 16 BÀI TẬP SBT (2.1 - 2.16)
    engine.add_section_header("V", "Hướng dẫn giải chi tiết toàn bộ 16 bài tập Sách Bài Tập (SBT 2.1 – 2.16)")
    engine.add_paragraph_body(
        "Toàn bộ lời giải dưới đây được đối chiếu chuẩn xác với ĐÁP ÁN CHÍNH THỨC CỦA NHÓM TÁC GIẢ SÁCH BÀI TẬP TIN HỌC 7 KẾT NỐI TRI THỨC VỚI CUỘC SỐNG (Trang 64 – 67), "
        "đồng thời được bổ sung phân tích kiến trúc máy tính chuyên sâu nhằm phục vụ công tác giảng dạy và bồi dưỡng học sinh.",
        bold_prefix="LỜI DẪN SƯ PHẠM: "
    )

    sbt_exercises = [
        {
            "num": "2.1",
            "title": "Bài tập 2.1 (Trang 6 SBT) - Chức năng của Hệ điều hành",
            "question": (
                "Việc nào sau đây thuộc chức năng của hệ điều hành?\n"
                "A. Khởi động phần mềm đồ họa.\n"
                "B. Vẽ tranh bằng phần mềm đồ họa.\n"
                "C. Xóa chi tiết không đẹp trong bức tranh.\n"
                "D. Cắt bớt phần bên phải của bức tranh."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: A\n\n"
                "PHÂN TÍCH SƯ PHẠM CHI TIẾT:\n"
                "• Chức năng của Hệ điều hành là quản lý tài nguyên và điều khiển các tiến trình: Khi người dùng nháy đúp chuột vào biểu tượng phần mềm đồ họa (như Paint hay Photoshop), Hệ điều hành sẽ tiếp nhận lệnh, cấp phát bộ nhớ RAM, nạp các tệp chương trình từ ổ đĩa cứng vào bộ nhớ và chuyển quyền điều khiển CPU để KHỞI ĐỘNG phần mềm đồ họa.\n"
                "• Các phương án B, C, D đều là các thao tác nghiệp vụ chuyên môn (vẽ tranh, xóa chi tiết, cắt ảnh) do chính PHẦN MỀM ĐỒ HỌA (phần mềm ứng dụng) cung cấp cho người dùng, không phải chức năng của hệ điều hành."
            )
        },
        {
            "num": "2.2",
            "title": "Bài tập 2.2 (Trang 6 SBT) - Không phải chức năng của Hệ điều hành",
            "question": (
                "Việc nào sau đây KHÔNG THUỘC chức năng của hệ điều hành?\n"
                "A. Quản lí tệp CaDao.docx lưu trên đĩa.\n"
                "B. Tìm kiếm từ 'quê hương' trong tệp CaDao.docx.\n"
                "C. Quản lí các thiết bị vào – ra.\n"
                "D. Quản lí phần mềm ứng dụng khi chúng đang chạy."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: B\n\n"
                "PHÂN TÍCH SƯ PHẠM CHI TIẾT:\n"
                "• Việc 'Tìm kiếm từ quê hương trong tệp CaDao.docx' là chức năng soạn thảo và xử lý nội dung văn bản chuyên biệt của phần mềm soạn thảo Microsoft Word (hoặc phần mềm ứng dụng tương tự).\n"
                "• Các phương án A, C, D đều là các chức năng nền tảng của Hệ điều hành:\n"
                "  - A: Quản lý hệ thống tệp tin (File System) trên ổ đĩa.\n"
                "  - C: Quản lý và điều phối các thiết bị vào - ra (bàn phím, chuột, màn hình, máy in).\n"
                "  - D: Quản lý và giám sát các tiến trình phần mềm đang chạy trong RAM."
            )
        },
        {
            "num": "2.3",
            "title": "Bài tập 2.3 (Trang 6 SBT) - Chức năng của phần mềm ứng dụng",
            "question": (
                "Việc nào sau đây là chức năng của phần mềm ứng dụng?\n"
                "A. Sao chép tệp CaDao.docx từ đĩa cứng sang thanh nhớ USB.\n"
                "B. Đổi tên tệp CaDao.docx thành TruyenKieu.docx.\n"
                "C. Xóa tệp CaDao.docx khỏi đĩa cứng.\n"
                "D. Thay đổi phông chữ từ Times New Roman sang phông Arial của văn bản trong tệp CaDao.docx."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: D\n\n"
                "PHÂN TÍCH SƯ PHẠM CHI TIẾT:\n"
                "• Thao tác 'Thay đổi phông chữ từ Times New Roman sang phông Arial' là tính năng định dạng văn bản được thực hiện bởi PHẦN MỀM ỨNG DỤNG SOẠN THẢO VĂN BẢN (như MS Word).\n"
                "• Các phương án A, B, C (sao chép tệp, đổi tên tệp, xóa tệp) là các thao tác quản lý dữ liệu trên thiết bị lưu trữ do HỆ ĐIỀU HÀNH đảm nhiệm (thông qua trình quản lý tệp tin File Explorer)."
            )
        },
        {
            "num": "2.4",
            "title": "Bài tập 2.4 (Trang 6 SBT) - Không phải chức năng của phần mềm sơ đồ tư duy",
            "question": (
                "Việc nào sau đây KHÔNG PHẢI là chức năng của phần mềm sơ đồ tư duy?\n"
                "A. Khởi động phần mềm sơ đồ tư duy.\n"
                "B. Tạo một sơ đồ tư duy mới.\n"
                "C. Thay đổi màu sắc của các nhánh sơ đồ.\n"
                "D. Thay đổi phông chữ trong các ô của sơ đồ."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: A\n\n"
                "PHÂN TÍCH SƯ PHẠM CHI TIẾT:\n"
                "• Một phần mềm không thể 'tự khởi động chính nó' từ hư vô. Việc nạp chương trình sơ đồ tư duy từ ổ đĩa cứng vào bộ nhớ RAM và cấp phát quyền xử lý CPU để khởi chạy phần mềm là chức năng của HỆ ĐIỀU HÀNH.\n"
                "• Các phương án B, C, D là các chức năng nghiệp vụ nội tại của phần mềm vẽ sơ đồ tư duy (tạo sơ đồ mới, đổi màu nhánh, định dạng văn bản trong ô)."
            )
        },
        {
            "num": "2.5",
            "title": "Bài tập 2.5 (Trang 6 SBT) - Không thuộc chức năng của Hệ điều hành",
            "question": (
                "Việc nào sau đây KHÔNG THUỘC chức năng của hệ điều hành?\n"
                "A. Cung cấp môi trường giao tiếp giữa người sử dụng và máy tính.\n"
                "B. Soạn thảo nội dung trình chiếu.\n"
                "C. Điều khiển các thiết bị vào – ra.\n"
                "D. Quản lí phần mềm ứng dụng."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: B\n\n"
                "PHÂN TÍCH SƯ PHẠM CHI TIẾT:\n"
                "• Soạn thảo nội dung trình chiếu là chức năng chuyên biệt của phần mềm ứng dụng trình chiếu (như Microsoft PowerPoint, Canva, Google Slides).\n"
                "• A, C, D đều là các chức năng cốt lõi được định nghĩa chuẩn xác của Hệ điều hành."
            )
        },
        {
            "num": "2.6",
            "title": "Bài tập 2.6 (Trang 7 SBT) - Ví dụ về Hệ điều hành",
            "question": (
                "Nhóm nào sau đây chứa các phần mềm đều là hệ điều hành?\n"
                "A. MS Word, MS Excel, Paint.\n"
                "B. Windows, Linux, Scratch.\n"
                "C. Scratch, MS Word, MS PowerPoint.\n"
                "D. Windows, Linux, iOS."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: D\n\n"
                "PHÂN TÍCH SƯ PHẠM CHI TIẾT:\n"
                "• D chứa toàn bộ các hệ điều hành: Windows và Linux (cho máy tính cá nhân/máy chủ), iOS (cho điện thoại iPhone của Apple).\n"
                "• A gồm các phần mềm ứng dụng (Word, Excel, Paint).\n"
                "• B có Scratch là phần mềm ứng dụng học lập trình.\n"
                "• C gồm toàn bộ phần mềm ứng dụng (Scratch, Word, PowerPoint)."
            )
        },
        {
            "num": "2.7",
            "title": "Bài tập 2.7 (Trang 7 SBT) - Nhóm chứa phần mềm không phải Hệ điều hành",
            "question": (
                "Nhóm nào sau đây CHỨA phần mềm KHÔNG PHẢI là hệ điều hành?\n"
                "A. Windows, Linux, macOS.\n"
                "B. Android, iOS, Windows.\n"
                "C. Windows, Google Chrome, Linux.\n"
                "D. iOS, macOS, Windows."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: C\n\n"
                "PHÂN TÍCH SƯ PHẠM CHI TIẾT:\n"
                "• Trong nhóm C, Google Chrome là một TRÌNH DUYỆT WEB (phần mềm ứng dụng), không phải là hệ điều hành.\n"
                "• Các nhóm A, B, D đều chỉ chứa toàn các hệ điều hành danh tiếng."
            )
        },
        {
            "num": "2.8",
            "title": "Bài tập 2.8 (Trang 7 SBT) - Phần mở rộng tệp chương trình máy tính",
            "question": (
                "Nhóm phần mở rộng nào sau đây là của tệp chương trình máy tính?\n"
                "A. .docx, .doc, .txt.\n"
                "B. .mp3, .wma, .wav.\n"
                "C. .jpg, .png, .gif.\n"
                "D. .com, .exe, .msi."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: D\n\n"
                "PHÂN TÍCH SƯ PHẠM CHI TIẾT:\n"
                "• .com, .exe, .msi là các phần mở rộng tiêu chuẩn của các TỆP CHƯƠNG TRÌNH THỰC THI (Executable Files / Windows Installer Package) trên hệ điều hành Windows. Khi người dùng nháy đúp vào các tệp này, HĐH sẽ nạp trực tiếp mã lệnh máy vào CPU để chạy chương trình.\n"
                "• A là tệp tài liệu văn bản; B là tệp âm thanh; C là tệp hình ảnh."
            )
        },
        {
            "num": "2.9",
            "title": "Bài tập 2.9 (Trang 7 SBT) - Phần mở rộng tệp âm thanh",
            "question": (
                "Phần mở rộng nào sau đây là của tệp âm thanh?\n"
                "A. .sb3.\n"
                "B. .mp3.\n"
                "C. .avi.\n"
                "D. .exe."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: B\n\n"
                "PHÂN TÍCH SƯ PHẠM CHI TIẾT:\n"
                "• .mp3 là định dạng nén âm thanh kỹ thuật số phổ biến nhất trên thế giới.\n"
                "• A (.sb3) là tệp dự án phần mềm lập trình Scratch 3.0.\n"
                "• C (.avi) là tệp video / phim.\n"
                "• D (.exe) là tệp chương trình thực thi."
            )
        },
        {
            "num": "2.10",
            "title": "Bài tập 2.10 (Trang 7 SBT) - Ghép nối phần mở rộng với loại tệp",
            "question": (
                "Hãy ghép mỗi phần mở rộng ở cột bên trái với loại tệp tương ứng ở cột bên phải:\n"
                "1. .mp3, .wma, .wav             a) Tệp video\n"
                "2. .jpg, .png, .gif             b) Tệp âm thanh\n"
                "3. .mp4, .avi, .flv             c) Tệp hình ảnh"
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ:\n"
                "• 1 ghép với b: .mp3, .wma, .wav là các định dạng tệp Âm thanh.\n"
                "• 2 ghép với c: .jpg, .png, .gif là các định dạng tệp Hình ảnh.\n"
                "• 3 ghép với a: .mp4, .avi, .flv là các định dạng tệp Video.\n\n"
                "KẾT QUẢ NỐI CHUẨN: 1 - b, 2 - c, 3 - a."
            )
        },
        {
            "num": "2.11",
            "title": "Bài tập 2.11 (Trang 7 SBT) - Phần mềm xử lý ảnh có sẵn khi cài Windows",
            "question": (
                "Khi cài đặt hệ điều hành Windows, có một phần mềm xử lý hình ảnh đơn giản cũng được cài đặt theo. Em hãy cho biết tên của phần mềm đó và các phần mở rộng mà phần mềm đó có thể xử lý."
            ),
            "answer": (
                "LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & HƯỚNG DẪN SƯ PHẠM:\n\n"
                "• TÊN PHẦN MỀM ĐÓ LÀ: MICROSOFT PAINT (hoặc Paint).\n\n"
                "• CÁC PHẦN MỞ RỘNG MÀ PAINT XỬ LÝ ĐƯỢC:\n"
                "  - Các định dạng tệp hình ảnh chính: .bmp (Bitmap), .jpg, .jpeg (JPEG), .png (Portable Network Graphics), .gif (Graphics Interchange Format), .tif, .tiff (TIFF).\n"
                "  - Paint có khả năng mở (đọc) và lưu (ghi) bức tranh ra các định dạng ảnh phổ biến trên nhằm tối ưu hóa dung lượng lưu trữ hoặc bảo toàn chất lượng ảnh."
            )
        },
        {
            "num": "2.12",
            "title": "Bài tập 2.12 (Trang 7 SBT) - Phần mềm ghi âm giọng nói trên Windows",
            "question": (
                "Em hãy chỉ ra một phần mềm ghi âm giọng nói đơn giản có sẵn trên hệ điều hành Windows và cho biết phần mở rộng của tệp âm thanh do phần mềm đó tạo ra."
            ),
            "answer": (
                "LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & HƯỚNG DẪN SƯ PHẠM:\n\n"
                "• TÊN PHẦN MỀM GHI ÂM CÓ SẴN: VOICE RECORDER (trên Windows 10) hoặc SOUND RECORDER (trên Windows 7 / Windows 11).\n\n"
                "• PHẦN MỞ RỘNG CỦA TỆP ÂM THANH ĐƯỢC TẠO RA:\n"
                "  - Trên Windows 10/11, tệp ghi âm mặc định được lưu dưới định dạng: .m4a (MPEG-4 Audio).\n"
                "  - Trên một số phiên bản Windows trước đó, tệp có thể được lưu dưới dạng: .wma (Windows Media Audio).\n"
                "  - Đây là các định dạng nén âm thanh chất lượng tốt, dung lượng nhỏ gọn, được lưu tự động trong thư mục 'Sound recordings' của người dùng."
            )
        },
        {
            "num": "2.13",
            "title": "Bài tập 2.13 (Trang 7 SBT) - Chức năng của Windows Media Player",
            "question": (
                "Em hãy nêu các chức năng của phần mềm Windows Media Player và kể ra một số phần mở rộng của các tệp mà phần mềm đó có thể mở được."
            ),
            "answer": (
                "LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & HƯỚNG DẪN SƯ PHẠM:\n\n"
                "• CÁC CHỨC NĂNG CHÍNH CỦA WINDOWS MEDIA PLAYER:\n"
                "  1. Phát và quản lý tệp âm thanh: Nghe các bài hát ca nhạc, bản ghi âm, podcast với đầy đủ bộ điều khiển âm lượng, chuyển bài, tạo danh sách phát (Playlist).\n"
                "  2. Phát và trình chiếu tệp video: Xem phim, clip ca nhạc với chất lượng cao, hỗ trợ phụ đề và phóng to toàn màn hình.\n"
                "  3. Xem hình ảnh: Trình chiếu các album ảnh số dạng slide show.\n"
                "  4. Sao chép và ghi đĩa CD/DVD nhạc (Rip & Burn CD).\n\n"
                "• CÁC PHẦN MỞ RỘNG MÀ PHẦN MỀM CÓ THỂ MỞ ĐƯỢC:\n"
                "  - Âm thanh: .mp3, .wma, .wav, .mid, .midi, .aac.\n"
                "  - Video: .mp4, .wmv, .avi, .asf, .mpg, .mpeg, .mkv.\n"
                "  - Hình ảnh: .jpg, .jpeg, .png, .bmp, .gif."
            )
        },
        {
            "num": "2.14",
            "title": "Bài tập 2.14 (Trang 8 SBT) - Chức năng sửa ngày giờ máy tính",
            "question": (
                "Để thay đổi ngày giờ của máy tính thì cần sử dụng chức năng của hệ điều hành hay của phần mềm ứng dụng? Tại sao?"
            ),
            "answer": (
                "LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & HƯỚNG DẪN SƯ PHẠM:\n\n"
                "• KHẲNG ĐỊNH: Cần sử dụng chức năng của HỆ ĐIỀU HÀNH!\n\n"
                "• GIẢI THÍCH CHI TIẾT BẢN CHẤT HỆ THỐNG:\n"
                "  1. Đồng hồ thời gian là TÀI NGUYÊN DÙNG CHUNG CỦA TOÀN BỘ HỆ THỐNG: Mọi ứng dụng (từ Word, trình duyệt, phần mềm diệt virus đến việc ghi lại thời điểm tạo/sửa tệp tin) đều cần một mốc thời gian thống nhất và chuẩn xác do máy tính cung cấp.\n"
                "  2. Cấp độ phần cứng: Ngày giờ được duy trì liên tục bởi chip thời gian thực RTC (Real-Time Clock) kèm viên pin CMOS gắn trên bo mạch chủ (Mainboard). Chỉ có HỆ ĐIỀU HÀNH mới có thẩm quyền cao nhất để can thiệp, đọc và ghi lại thông số cấu hình phần cứng RTC này hoặc kết nối máy chủ NTP (Network Time Protocol) qua Internet để đồng bộ giờ.\n"
                "  3. Phần mềm ứng dụng không có quyền và không nên can thiệp làm thay đổi giờ hệ thống của toàn máy, vì sẽ gây xung đột dữ liệu và lỗ hổng bảo mật."
            )
        },
        {
            "num": "2.15",
            "title": "Bài tập 2.15 (Trang 8 SBT) - Mối quan hệ phụ thuộc",
            "question": (
                "Khẳng định nào sau đây là ĐÚNG về mối quan hệ giữa hệ điều hành và phần mềm ứng dụng?\n"
                "A. Hệ điều hành phụ thuộc vào phần mềm ứng dụng.\n"
                "B. Phần mềm ứng dụng phụ thuộc vào hệ điều hành.\n"
                "C. Hệ điều hành và phần mềm ứng dụng không phụ thuộc vào nhau.\n"
                "D. Cả hai cùng phụ thuộc vào một phần mềm thứ ba."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: B\n\n"
                "PHÂN TÍCH SƯ PHẠM CHI TIẾT:\n"
                "• Phần mềm ứng dụng bắt buộc phải PHỤ THUỘC vào hệ điều hành: Phần mềm ứng dụng muốn chạy được phải được viết để tương thích với một hệ điều hành nhất định, cần HĐH nạp vào bộ nhớ RAM, phân phối CPU và làm cầu nối để giao tiếp với phần cứng máy tính (chuột, bàn phím, màn hình, máy in).\n"
                "• Ngược lại, Hệ điều hành có tính độc lập cao hơn: Khi không có bất kỳ phần mềm ứng dụng nào chạy, HĐH vẫn vận hành bình thường."
            )
        },
        {
            "num": "2.16",
            "title": "Bài tập 2.16 (Trang 8 SBT) - Chức năng của Hệ điều hành",
            "question": (
                "Việc nào sau đây là chức năng của hệ điều hành?\n"
                "A. Chỉnh sửa một bức ảnh bị mờ.\n"
                "B. Sửa ngày giờ của máy tính.\n"
                "C. Soạn thảo một bức thư gửi cho bạn.\n"
                "D. Tính tổng các cột điểm trong bảng tính."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: B\n\n"
                "PHÂN TÍCH SƯ PHẠM CHI TIẾT:\n"
                "• 'Sửa ngày giờ của máy tính' là chức năng cấu hình hệ thống của Hệ điều hành (như đã phân tích kỹ ở bài 2.14).\n"
                "• Phương án A (chỉnh sửa ảnh mờ) là của phần mềm xử lý ảnh (Photoshop, Paint).\n"
                "• Phương án C (soạn thư) là của phần mềm soạn thảo văn bản (Word) hoặc ứng dụng email.\n"
                "• Phương án D (tính tổng điểm) là của phần mềm bảng tính điện tử (Excel)."
            )
        }
    ]

    for ex in sbt_exercises:
        engine.add_subsection_header(f"Bài {ex['num']}:", ex["title"])
        engine.add_callout_box(
            f"ĐỀ BÀI BÀI TẬP {ex['num']}",
            ex["question"]
        )
        engine.add_callout_box(
            f"LỜI GIẢI CHÍNH THỨC & PHÂN TÍCH SƯ PHẠM ({ex['num']})",
            ex["answer"]
        )

    # Output path
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-07")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "bai-02-phan-mem-may-tinh.docx")
    engine.save(out_file)
    print(f"Successfully generated: {out_file}")

if __name__ == "__main__":
    create_lop07_bai02_document()
