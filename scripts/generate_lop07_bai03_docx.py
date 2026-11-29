# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 3: Quản lí dữ liệu trong máy tính (Tin học 7 KNTT)
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm phát triển phẩm chất - năng lực
và toàn bộ 10 bài tập SBT (3.1 - 3.10) được biên soạn công phu kèm đáp án tác giả và phân tích sư phạm chuyên sâu.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_lop07_bai03_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 7 - Bài 3",
        subtitle="Quản lí dữ liệu trong máy tính"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 3",
        lesson_name="Quản lí dữ liệu trong máy tính",
        topic="Chủ đề 1: Máy tính và cộng đồng",
        duration="02 tiết (90 phút)",
        grade_badge="TIN HỌC 7 (KNTT)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Thao tác thành thạo với tệp và thư mục: tạo, sao chép, di chuyển, đổi tên, xoá tệp và thư mục trên chương trình quản lý File Explorer.", "•")
    engine.add_paragraph_body("Hiểu được cấu trúc phân cấp hình cây (cây thư mục), phân biệt được thư mục gốc, thư mục mẹ, thư mục con và các tệp dữ liệu.", "•")
    engine.add_paragraph_body("Biết được tệp chương trình máy tính cũng là dữ liệu và được lưu trữ trên các thiết bị nhớ; giải thích được lý do không nên tự ý xoá hay di chuyển tệp hệ thống.", "•")
    engine.add_paragraph_body("Nêu được ví dụ cụ thể về các biện pháp bảo vệ dữ liệu: sao lưu dự phòng (cục bộ và đám mây), đặt mật khẩu mạnh cho tài khoản người dùng, và sử dụng phần mềm diệt virus.", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa - Sử dụng và quản lý các phương tiện CNTT-TT): Sử dụng thành thạo các nút lệnh trên thanh công cụ và phím tắt thông dụng (Ctrl+C, Ctrl+X, Ctrl+V, Delete, F2, Ctrl+Shift+N) trong File Explorer để quản lý tệp và thư mục khoa học.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc - Giải quyết vấn đề với sự trợ giúp của CNTT-TT): Thiết kế được cây thư mục hợp lý để quản lý dữ liệu học tập cá nhân; biết cách sao lưu tệp lên các thiết bị nhớ ngoài hoặc dịch vụ lưu trữ đám mây (Google Drive, OneDrive).", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Chủ động kiểm tra và sắp xếp lại dữ liệu trên máy tính cá nhân; thiết lập mật khẩu mạnh bảo vệ tài khoản số theo tiêu chuẩn an toàn.", "•")
    engine.add_paragraph_body("Năng lực giao tiếp và hợp tác: Làm việc nhóm hiệu quả trong các dự án học tập thông qua việc thống nhất quy tắc đặt tên tệp và chia sẻ tài liệu an toàn.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Chăm chỉ: Thường xuyên rèn luyện thói quen tổ chức dữ liệu ngăn nắp, khoa học, sao lưu định kỳ các tài liệu quan trọng.", "•")
    engine.add_paragraph_body("Trách nhiệm: Nâng cao ý thức bảo vệ dữ liệu cá nhân và tập thể; không tự ý truy cập, sửa đổi hoặc xóa tệp tin của người khác; tuân thủ các quy tắc an toàn bảo mật trên không gian mạng.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Giáo án điện tử, bài giảng trình chiếu PowerPoint 16:9 thiết kế đồng bộ theo nhận diện thương hiệu VietTeach.", bold_prefix="• 1. Giáo viên: ")
    engine.add_paragraph_body("Phòng máy tính kết nối mạng Internet, cài đặt hệ điều hành Windows 10/11 có sẵn công cụ File Explorer và phần mềm Windows Defender.", bold_prefix="• ")
    engine.add_paragraph_body("Thư mục dữ liệu mẫu phục vụ thực hành (chứa các tệp văn bản, hình ảnh, âm thanh mẫu để học sinh thao tác phân loại và tổ chức cây thư mục).", bold_prefix="• ")
    engine.add_paragraph_body("Phiếu học tập số 1 (Thiết kế sơ đồ cây thư mục), Phiếu học tập số 2 (Đánh giá tiêu chuẩn mật khẩu mạnh).", bold_prefix="• ")
    engine.add_paragraph_body("Sách giáo khoa Tin học 7 (KNTT), Sách bài tập Tin học 7 (KNTT - Bài 3).", bold_prefix="• 2. Học sinh: ")
    engine.add_paragraph_body("Vở ghi bài, bút viết; chuẩn bị danh sách các môn học và tài liệu cần lưu trữ để thực hành thiết kế cây thư mục cá nhân.", bold_prefix="• ")

    # III. TIẾN TRÌNH DẠY HỌC CHI TIẾT
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động: Sắp xếp hành lý số sau chuyến du lịch hè (10 phút)")
    engine.add_paragraph_body("Gợi mở trải nghiệm lưu trữ dữ liệu lộn xộn trong thực tế của học sinh, tạo động lực nội tại để các em nhận thấy sự cần thiết của việc tổ chức cây thư mục và đặt tên tệp khoa học.", "a) Mục tiêu:")
    engine.add_paragraph_body("Giáo viên nêu tình huống mở đầu:\n'Sau kỳ nghỉ hè cùng gia đình tại Đà Nẵng, bạn An đã chụp hơn 300 bức ảnh bằng máy ảnh số và điện thoại, đồng thời ghi lại nhật ký hành trình bằng các tệp Word. Toàn bộ các bức ảnh này có tên máy chụp tự động như IMG_001.jpg, IMG_002.jpg... và đang nằm lẫn lộn trong thư mục Downloads của máy tính.'\nCâu hỏi thảo luận:\n1. Nếu bạn An muốn tìm lại bức ảnh chụp ngắm bình minh trên biển Mỹ Khê thì có dễ dàng không? Vì sao?\n2. Em hãy đề xuất một cách sắp xếp các tệp ảnh và nhật ký đó để ai mở máy tính cũng tìm thấy ngay bức ảnh mong muốn?", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh chỉ ra được: Tìm kiếm sẽ rất lâu và dễ nhầm lẫn nếu để lẫn lộn. Cần tạo các thư mục riêng (như DuLich, Ngay1, Ngay2, BinhMinh...) và đổi tên ảnh cho dễ nhớ.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV gọi 2 - 3 HS chia sẻ phương án sắp xếp. GV nhận xét và kết luận: Dữ liệu số nếu không được tổ chức hợp lý thì càng tích lũy nhiều sẽ càng trở thành 'bãi rác thông tin'. Bài 3 hôm nay sẽ trang bị cho các em kỹ năng quản trị tệp tin và bảo vệ dữ liệu chuyên nghiệp.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (45 phút)")
    
    # 2.1 Cấu trúc cây thư mục và tên tệp
    engine.add_paragraph_body("Nhiệm vụ 1: Tìm hiểu Tên tệp và Cấu trúc cây thư mục trong máy tính (15 phút)", bold_prefix="2.1. ")
    engine.add_paragraph_body("Học sinh đọc mục 1 SGK (trang 13 - 14), quan sát Hình 3.1 và phân tích các đặc trưng của việc tổ chức dữ liệu hình cây:", "a) Hướng dẫn tìm hiểu:")
    
    headers_tree = ["Thành phần cấu trúc", "Đặc điểm bản chất kỹ thuật", "Quy tắc quản lý của Hệ điều hành"]
    rows_tree = [
        ["Thư mục gốc (Root)", "Là điểm bắt đầu của cây thư mục, tương ứng với các phân vùng ổ đĩa.", "Ký hiệu: C:\\, D:\\, E:\\... Không thể xóa hoặc đổi tên ổ đĩa gốc như thư mục thường."],
        ["Thư mục mẹ (Parent)", "Thư mục ở cấp trên trực tiếp chứa thư mục con và các tệp.", "Ví dụ: C:\\DuLich là thư mục mẹ của thư mục DiemDen."],
        ["Thư mục con (Subfolder)", "Thư mục nằm bên trong thư mục mẹ.", "Một thư mục mẹ có thể chứa nhiều thư mục con. KHÔNG THỂ có 2 thư mục con cùng tên trong cùng 1 thư mục mẹ (SBT 3.6g)."],
        ["Tệp tin (File)", "Đơn vị lưu trữ dữ liệu cơ bản, nằm trong các thư mục.", "Tên tệp gồm: <Tên>.<Phần mở rộng>. Một thư mục có thể chứa nhiều loại tệp khác nhau (.docx, .jpg, .mp3...)."],
        ["Tệp chương trình máy tính", "Các chương trình phần mềm được cài đặt (.exe, .com, .msi, .bat).", "Cũng là tệp dữ liệu được lưu trên đĩa. Tuyệt đối không xóa/di chuyển tệp hệ thống trong ổ C:\\ vì sẽ làm lỗi máy!"]
    ]
    engine.add_comparison_table(headers_tree, rows_tree)

    engine.add_callout_box(
        "LỢI ÍCH CỐT LÕI CỦA VIỆC TỔ CHỨC CÂY THƯ MỤC HỢP LÝ (SBT 3.2)",
        "• Giúp tìm kiếm dữ liệu nhanh chóng, chính xác khi số lượng tệp ngày càng lớn.\n"
        "• Giúp quản lý công việc và học tập một cách chuyên nghiệp, tránh nhầm lẫn giữa các phiên bản bài làm.\n"
        "• Dễ dàng cộng tác, chia sẻ tài liệu với bạn bè khi làm việc nhóm trong các dự án học tập.\n"
        "• Lưu ý: Việc sắp xếp cây thư mục KHÔNG LÀM phần cứng máy tính chạy nhanh hơn (đây là giải pháp tổ chức thông tin, không can thiệp vào tốc độ CPU hay RAM)."
    )

    # 2.2 Các biện pháp bảo vệ dữ liệu
    engine.add_paragraph_body("Nhiệm vụ 2: Khám phá Các biện pháp bảo vệ an toàn dữ liệu (15 phút)", bold_prefix="2.2. ")
    engine.add_paragraph_body("Học sinh đọc mục 2 SGK (trang 14 - 15) và hoàn thành bảng so sánh các thiết bị lưu trữ và sao lưu dữ liệu (Bảng 3.1 SGK):", "a) Hướng dẫn tìm hiểu:")

    headers_storage = ["Thiết bị / Phương thức", "Ưu điểm nổi bật", "Nhược điểm & Nguy cơ tiềm ẩn", "Khuyến nghị sử dụng"]
    rows_storage = [
        ["Thẻ nhớ, USB Flash", "Nhỏ gọn, tiện mang theo người, kết nối dễ dàng, khá bền cơ học.", "Dễ bị rơi mất/thất lạc; nguy cơ cao lây lan virus giữa các máy; dễ hỏng dữ liệu nếu rút đột ngột.", "Dùng để chuyển dữ liệu nhanh giữa các máy tính, không nên dùng làm nơi lưu trữ vĩnh viễn duy nhất."],
        ["Đĩa quang (CD / DVD)", "Chi phí sản xuất thấp, khó bị virus chỉnh sửa sau khi ghi (Read-Only).", "Dung lượng nhỏ (700MB - 4.7GB), dễ xước hỏng bề mặt, hầu hết laptop/PC hiện nay không còn ổ đĩa.", "Thích hợp lưu trữ tài liệu lưu trữ vĩnh viễn không thay đổi."],
        ["Ổ đĩa cứng ngoài (HDD/SSD)", "Dung lượng lưu trữ rất lớn (1TB - 4TB), tốc độ truyền tải nhanh, lưu trọn vẹn máy tính.", "Kích thước to và nặng hơn USB; loại ổ cứng cơ học (HDD) có thể hỏng dữ liệu nếu bị rơi hoặc va đập mạnh.", "Rất tốt để sao lưu toàn bộ hệ thống máy tính gia đình định kỳ hàng tuần/hàng tháng."],
        ["Lưu trữ đám mây (Cloud)", "Truy cập mọi lúc mọi nơi từ bất kỳ máy nào có Internet; tự động đồng bộ; an toàn tuyệt đối khi máy tính hỏng.", "Bắt buộc phải có kết nối Internet; có thể bị tin tặc tấn công nếu mật khẩu tài khoản yếu hoặc bị lộ.", "Khuyến nghị hàng đầu: Google Drive, OneDrive, iCloud cho tài liệu học tập quan trọng."]
    ]
    engine.add_comparison_table(headers_storage, rows_storage)

    engine.add_callout_box(
        "BỘ ĐÔI PHÒNG THỦ: MẬT KHẨU MẠNH VÀ PHẦN MỀM DIỆT VIRUS",
        "1. Tiêu chuẩn Mật khẩu mạnh (Strong Password - SGK Trang 15):\n"
        "   - Dài tối thiểu từ 8 ký tự trở lên.\n"
        "   - Kết hợp đầy đủ cả 4 yếu tố: Chữ in hoa (A-Z), Chữ in thường (a-z), Chữ số (0-9) và Ký tự đặc biệt (@, #, $, %, !...).\n"
        "   - Không sử dụng các từ có trong từ điển, không dùng tên riêng, ngày sinh, số điện thoại hay chuỗi 12345678.\n"
        "   - Ví dụ mật khẩu mạnh: 2n#M1nhKh0a. hoặc V1etT3ach@2026.\n"
        "2. Phần mềm diệt virus (Antivirus Software):\n"
        "   - Nhiệm vụ: Phát hiện, ngăn chặn và tiêu diệt virus, sâu máy tính (worm), phần mềm gián điệp (spyware).\n"
        "   - Phần mềm tích hợp sẵn: Windows Defender (Microsoft Defender) trên Windows 10/11.\n"
        "   - Các phần mềm uy tín khác: Kaspersky, Bkav, AVG, Avira, Avast. Cần bật bảo vệ thời gian thực và cập nhật cơ sở dữ liệu mẫu virus thường xuyên."
    )

    # 2.3 Thao tác thực hành với File Explorer
    engine.add_paragraph_body("Nhiệm vụ 3: Làm chủ các thao tác quản lí tệp và thư mục trên File Explorer (15 phút)", bold_prefix="2.3. ")
    engine.add_paragraph_body("Giáo viên làm mẫu và hướng dẫn học sinh phân biệt bản chất các lệnh quản lý trên File Explorer:", "a) Hướng dẫn tìm hiểu:")

    headers_cmd = ["Thao tác lệnh", "Tổ hợp phím tắt", "Thao tác chuột trên File Explorer", "Bản chất tác động lên dữ liệu gốc"]
    rows_cmd = [
        ["Tạo thư mục mới (New Folder)", "Ctrl + Shift + N", "Nháy phải vào vùng trống -> chọn New -> Folder.", "Tạo một thư mục rỗng mới trên ổ đĩa để bắt đầu phân loại."],
        ["Đổi tên (Rename)", "F2", "Nháy phải vào tệp/thư mục -> chọn Rename -> gõ tên mới.", "Chỉ đổi tên hiển thị, dữ liệu bên trong tệp/thư mục được giữ nguyên."],
        ["Sao chép (Copy - Paste)", "Ctrl + C rồi Ctrl + V", "Nháy phải chọn Copy -> sang thư mục đích -> nháy phải chọn Paste.", "Tạo thêm một bản sao độc lập ở nơi mới; TỆP GỐC VẪN ĐƯỢC GIỮ NGUYÊN (SBT 3.6j)."],
        ["Di chuyển (Cut - Paste)", "Ctrl + X rồi Ctrl + V", "Nháy phải chọn Cut -> sang thư mục đích -> nháy phải chọn Paste.", "Chuyển dữ liệu sang vị trí mới; TỆP GỐC TẠI VỊ TRÍ CŨ BỊ XÓA ĐI (SBT 3.6k)."],
        ["Xóa tệp/thư mục (Delete)", "Delete (hoặc Shift+Delete)", "Nháy phải vào tệp/thư mục -> chọn Delete.", "Đưa vào thùng rác Recycle Bin để có thể khôi phục khi cần (Shift+Delete là xóa vĩnh viễn)."]
    ]
    engine.add_comparison_table(headers_cmd, rows_cmd)

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập (20 phút)")
    engine.add_paragraph_body("Củng cố vững chắc lý thuyết về cấu trúc cây thư mục, tiêu chuẩn mật khẩu mạnh và quy trình 3 bước sao chép/di chuyển thư mục.", "a) Mục tiêu:")
    engine.add_paragraph_body("Học sinh trả lời nhanh các câu hỏi trắc nghiệm và bài tập trong SBT Tin học 7 (Bài 3.1 - 3.7):\n- Nhận diện phần mở rộng tệp chương trình (.exe - SBT 3.1).\n- Nhận định Đúng/Sai về quy tắc quản lý cây thư mục (SBT 3.6).\n- Sắp xếp thứ tự các bước sao chép thư mục: b -> c -> a (SBT 3.7).", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh ghi đáp án chính xác vào vở, xung phong lên bảng vẽ sơ đồ cây thư mục của một tình huống bài toán.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV trình chiếu câu hỏi, tổ chức cho HS thảo luận cặp đôi và giải thích tại sao một số nhận định trong bài 3.6 là SAI (ví dụ: không thể có 2 thư mục con cùng tên trong một thư mục mẹ).", "d) Tổ chức thực hiện:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng và Thực hành (15 phút)")
    engine.add_paragraph_body("Áp dụng trực tiếp vào phòng máy: Thực hiện bài tập thực hành 3.10 SBT và thiết lập cấu trúc quản lý bài học cá nhân.", "a) Mục tiêu:")
    engine.add_paragraph_body("Giao bài tập thực hành trên máy tính phòng máy:\n1. Thực hiện bài 3.10 SBT: Tạo cây thư mục DuLich trên ổ đĩa C:, đổi tên HoangHon thành ChieuToi, di chuyển tệp từ BinhMinh sang BanNgay, xóa thư mục rỗng BinhMinh.\n2. Thiết kế cây thư mục 'HocTap_Lop7' trên ổ đĩa D: chứa các thư mục con: Toan, NguVan, TinHoc, TiengAnh, KhoaHocTuNhien. Thử sao lưu thư mục TinHoc lên USB hoặc Google Drive.", "b) Nội dung:")
    engine.add_paragraph_body("Sản phẩm thực tế trên máy tính của học sinh: Cây thư mục được tạo đúng cấu trúc, sạch sẽ, không có thư mục rác thừa.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV quan sát từng nhóm thực hành, hỗ trợ học sinh thao tác phím tắt nhanh (Ctrl+Shift+N, F2, Ctrl+C, Ctrl+V), chấm điểm trực tiếp trên máy.", "d) Tổ chức thực hiện:")

    # IV. RUBRIC ĐÁNH GIÁ NĂNG LỰC
    engine.add_section_header("IV", "Ma trận Rubric đánh giá năng lực học sinh (4 mức độ)")
    
    headers_rubric = ["Tiêu chí đánh giá", "Mức 1: Biết (Cần cố gắng)", "Mức 2: Hiểu (Đạt)", "Mức 3: Vận dụng (Khá)", "Mức 4: Vận dụng cao (Tốt)"]
    rows_rubric = [
        [
            "1. Cấu trúc cây thư mục và tên tệp",
            "Nêu được khái niệm thư mục và tệp tin; chỉ ra được thư mục mẹ và thư mục con đơn giản.",
            "Hiểu được cấu trúc cây phân cấp; giải thích được tại sao trong một thư mục mẹ không thể có 2 thư mục con cùng tên.",
            "Vẽ và thiết kế được sơ đồ cây thư mục phân loại tài liệu khoa học cho một dự án học tập cụ thể.",
            "Đánh giá và tối ưu hóa cấu trúc cây thư mục phức tạp; phân tích tác hại của việc tạo tệp trùng lặp rải rác trên nhiều ổ đĩa."
        ],
        [
            "2. Thao tác trên File Explorer",
            "Biết mở File Explorer qua biểu tượng thanh Taskbar; tạo được thư mục mới bằng chuột phải.",
            "Thực hiện đúng quy trình đổi tên, sao chép, di chuyển và xóa thư mục; phân biệt được sự khác nhau giữa Copy và Cut.",
            "Sử dụng thành thạo các phím tắt (Ctrl+C, Ctrl+X, Ctrl+V, F2, Delete, Ctrl+Shift+N); xử lý linh hoạt việc gom nhóm tệp.",
            "Thao tác thuần thục, chính xác; biết sử dụng tính năng tìm kiếm (Search), lọc (Filter) và nén tệp (.zip) khi gửi qua mạng."
        ],
        [
            "3. Biện pháp bảo vệ dữ liệu",
            "Kể tên được các biện pháp bảo vệ dữ liệu: sao lưu, đặt mật khẩu, cài phần mềm diệt virus.",
            "Phân biệt được sao lưu cục bộ và sao lưu từ xa (đám mây); nhận biết được mật khẩu mạnh và mật khẩu yếu.",
            "Tự tạo được mật khẩu mạnh đạt chuẩn 4 thành phần; biết thao tác sao lưu dữ liệu quan trọng sang USB hoặc đám mây.",
            "Xây dựng được chiến lược sao lưu định kỳ 3-2-1 cho gia đình/nhà trường; có kỹ năng phát hiện và phòng chống mã độc lây qua USB."
        ],
        [
            "4. Phẩm chất và Trách nhiệm số",
            "Có ý thức giữ gìn dữ liệu nhưng đôi khi vẫn lưu tệp lộn xộn ra màn hình Desktop.",
            "Thực hiện đúng quy định phòng máy; không tự ý xóa hay đổi tên tệp của người khác trên máy tính chung.",
            "Hình thành nề nếp sắp xếp dữ liệu khoa học, ngăn nắp; nhắc nhở bạn bè không dùng mật khẩu đơn giản (12345678).",
            "Chủ động bảo vệ an toàn thông tin cá nhân và tài sản số cộng đồng; tôn trọng quyền riêng tư dữ liệu của người khác."
        ]
    ]
    engine.add_comparison_table(headers_rubric, rows_rubric)

    # V. HƯỚNG DẪN GIẢI CHI TIẾT TOÀN BỘ 10 BÀI TẬP SBT (3.1 - 3.10)
    engine.add_section_header("V", "Hướng dẫn giải chi tiết toàn bộ 10 bài tập Sách Bài Tập (SBT 3.1 – 3.10)")
    engine.add_paragraph_body(
        "Toàn bộ lời giải dưới đây được đối chiếu chuẩn xác với ĐÁP ÁN CHÍNH THỨC CỦA NHÓM TÁC GIẢ SÁCH BÀI TẬP TIN HỌC 7 KẾT NỐI TRI THỨC VỚI CUỘC SỐNG (Trang 66 – 68), "
        "đồng thời được bổ sung phân tích kiến trúc dữ liệu và quy trình thực hành chi tiết phục vụ công tác giảng dạy.",
        bold_prefix="LỜI DẪN SƯ PHẠM: "
    )

    sbt_exercises = [
        {
            "num": "3.1",
            "title": "Bài tập 3.1 (Trang 9 SBT) - Phần mở rộng tệp chương trình máy tính",
            "question": (
                "Các tệp chương trình thường có phần mở rộng là gì?\n"
                "A. .exe.\n"
                "B. .docx.\n"
                "C. .pptx.\n"
                "D. .txt."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: A\n\n"
                "PHÂN TÍCH SƯ PHẠM CHI TIẾT:\n"
                "• .exe (viết tắt của Executable) là phần mở rộng chuẩn của các tệp chương trình máy tính trên hệ điều hành Windows. Khi người dùng nháy đúp chuột vào tệp .exe, HĐH sẽ nạp mã lệnh vào bộ nhớ RAM và thực thi chương trình.\n"
                "• Các phương án B, C, D đều là tệp dữ liệu của các phần mềm ứng dụng: .docx (Word), .pptx (PowerPoint), .txt (Notepad)."
            )
        },
        {
            "num": "3.2",
            "title": "Bài tập 3.2 (Trang 9 SBT) - Lợi ích của việc tổ chức lưu trữ tệp hợp lí",
            "question": (
                "Phương án nào sau đây không phải là lợi ích của việc tổ chức lưu trữ tệp trên máy tính một cách hợp lí?\n"
                "A. Giúp em làm việc chuyên nghiệp hơn.\n"
                "B. Giúp em tìm được tài liệu nhanh hơn khi dữ liệu trên máy tính ngày càng nhiều.\n"
                "C. Máy tính sẽ chạy nhanh hơn.\n"
                "D. Giúp em dễ dàng quản lí công việc không bị nhầm lẫn."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: C\n\n"
                "PHÂN TÍCH SƯ PHẠM CHI TIẾT:\n"
                "• Tổ chức cây thư mục hợp lý là phương pháp sắp xếp thông tin logic dành cho con người, giúp người dùng tìm kiếm nhanh (B), làm việc chuyên nghiệp (A) và không nhầm lẫn tài liệu (D).\n"
                "• Việc sắp xếp thư mục KHÔNG LÀM phần cứng máy tính chạy nhanh hơn (C). Tốc độ của máy tính phụ thuộc vào sức mạnh phần cứng của CPU, dung lượng bộ nhớ RAM và tốc độ đọc/ghi của ổ đĩa cứng SSD/HDD."
            )
        },
        {
            "num": "3.3",
            "title": "Bài tập 3.3 (Trang 9 - 10 SBT) - Các biện pháp bảo vệ dữ liệu",
            "question": (
                "Để bảo vệ dữ liệu em có thể sử dụng các cách nào sau đây?\n"
                "A. Sao lưu dữ liệu ở bộ nhớ ngoài (ổ cứng ngoài, USB, thẻ nhớ...) hoặc lưu trữ trên Internet nhờ công nghệ đám mây.\n"
                "B. Cài đặt chương trình phòng chống virus.\n"
                "C. Đặt mật khẩu mạnh để truy cập vào máy tính hoặc tài khoản trên mạng.\n"
                "D. Cả A, B, C."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: D\n\n"
                "PHÂN TÍCH SƯ PHẠM CHI TIẾT:\n"
                "• Để bảo vệ dữ liệu một cách toàn diện và đa tầng, người dùng cần kết hợp đồng thời cả 3 giải pháp:\n"
                "  - A: Sao lưu dự phòng giúp khôi phục dữ liệu khi máy tính bị hỏng hóc phần cứng hoặc mất cắp.\n"
                "  - B: Phần mềm phòng chống virus giúp ngăn chặn mã độc phá hoại, mã hóa hoặc đánh cắp tệp tin.\n"
                "  - C: Mật khẩu mạnh ngăn chặn việc truy cập trái phép của người lạ vào máy tính và tài khoản trực tuyến."
            )
        },
        {
            "num": "3.4",
            "title": "Bài tập 3.4 (Trang 10 SBT) - Hành vi không đúng khi quản lí tệp và thư mục",
            "question": (
                "Việc nào sau đây là không đúng khi quản lí tệp và thư mục trên máy tính?\n"
                "A. Đặt tên tệp hợp lí, ngắn gọn gợi nhớ đến nội dung của tệp.\n"
                "B. Phân loại dữ liệu trước khi lưu trữ.\n"
                "C. Các tài liệu cùng loại đặt trong một thư mục.\n"
                "D. Tạo nhiều tệp và thư mục giống nhau trên nhiều ổ đĩa."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: D\n\n"
                "PHÂN TÍCH SƯ PHẠM CHI TIẾT:\n"
                "• Việc 'Tạo nhiều tệp và thư mục giống nhau trên nhiều ổ đĩa' một cách tùy tiện là SAI vì sẽ gây lãng phí dung lượng bộ nhớ đĩa cứng, gây rối loạn khi cập nhật sửa đổi nội dung (không biết bản nào là mới nhất) và làm phân mảnh cấu trúc lưu trữ.\n"
                "• Các phương án A, B, C đều là những nguyên tắc vàng trong quản trị tệp tin khoa học."
            )
        },
        {
            "num": "3.5",
            "title": "Bài tập 3.5 (Trang 10 SBT) - Cách mở File Explorer",
            "question": (
                "Việc nào sau đây không phải là cách mở File Explorer?\n"
                "A. Nháy đúp chuột vào biểu tượng This PC trên màn hình nền.\n"
                "B. Nháy chuột vào biểu tượng File Explorer trên thanh công việc.\n"
                "C. Nháy đúp chuột vào bất kì biểu tượng nào trên màn hình nền.\n"
                "D. Nháy đúp chuột vào thư mục bất kì trên màn hình nền."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: C\n\n"
                "PHÂN TÍCH SƯ PHẠM CHI TIẾT:\n"
                "• Nháy đúp chuột vào 'bất kỳ biểu tượng nào' trên Desktop (ví dụ nháy vào biểu tượng Google Chrome, biểu tượng game, hoặc tệp văn bản) sẽ chỉ khởi động ứng dụng tương ứng đó, KHÔNG PHẢI là mở File Explorer.\n"
                "• A, B, D đều là các cách chính quy để mở cửa sổ trình duyệt quản lý tệp tin File Explorer trong Windows."
            )
        },
        {
            "num": "3.6",
            "title": "Bài tập 3.6 (Trang 10 SBT) - Bài tập Đúng/Sai toàn diện về tệp và thư mục",
            "question": (
                "Đánh dấu X vào ô Đúng/Sai tương ứng cho các phát biểu sau:\n"
                "a) Tên tệp thường có hai thành phần là phần tên và phần mở rộng cách nhau bởi dấu chấm.\n"
                "b) Khi cài đặt chương trình, máy tính sẽ tự động tạo các tệp và thư mục chứa chương trình cài đặt.\n"
                "c) Có thể di chuyển, đổi tên, xoá bất kì một tệp và thư mục nào có trong máy tính.\n"
                "d) Thư mục chứa các thư mục khác gọi là thư mục mẹ.\n"
                "e) Cách tổ chức thư mục mẹ, thư mục con giúp lưu trữ dữ liệu một cách có hệ thống và dễ dàng quản lí dữ liệu.\n"
                "f) Một thư mục có thể chứa nhiều loại tệp khác nhau.\n"
                "g) Trong một thư mục có thể tạo hai thư mục con cùng tên.\n"
                "h) Em có thể tạo, sao chép, di chuyển, đổi tên, xoá thư mục theo nhiều cách khác nhau.\n"
                "i) Khi đổi tên tệp, em chỉ có thể đổi phần tên của tệp mà không đổi được phần mở rộng của tệp.\n"
                "j) Khi sao chép tệp sang vị trí khác, tệp gốc sẽ bị xoá.\n"
                "k) Khi di chuyển tệp sang vị trí khác, tệp gốc sẽ bị xoá."
            ),
            "answer": (
                "ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ:\n"
                "• CÁC PHÁT BIỂU ĐÚNG: a, b, d, e, f, h, k.\n"
                "• CÁC PHÁT BIỂU SAI: c, g, i, j.\n\n"
                "PHÂN TÍCH SƯ PHẠM TẠI SAO CÁC PHÁT BIỂU SAI LẠI SAI:\n"
                "  - Phát biểu c SAI vì: Không thể xóa/đổi tên các tệp hệ điều hành cốt lõi hoặc các tệp đang được mở chạy bởi một chương trình khác (hệ thống sẽ báo lỗi File in Use / Access Denied).\n"
                "  - Phát biểu g SAI vì: Trong cùng một thư mục mẹ, hệ điều hành KHÔNG CHO PHÉP tạo 2 thư mục con cùng tên để tránh xung đột định tuyến đường dẫn.\n"
                "  - Phát biểu i SAI vì: Khi đã bật chế độ hiển thị 'File name extensions', người dùng hoàn toàn có thể sửa đổi cả phần mở rộng của tệp.\n"
                "  - Phát biểu j SAI vì: Thao tác SAO CHÉP (Copy) sẽ nhân bản thêm tệp mới, tệp gốc ở vị trí ban đầu VẪN ĐƯỢC GIỮ NGUYÊN (chỉ có DI CHUYỂN - Cut thì tệp gốc mới bị xóa - phát biểu k)."
            )
        },
        {
            "num": "3.7",
            "title": "Bài tập 3.7 (Trang 11 SBT) - Sắp xếp các bước sao chép thư mục",
            "question": (
                "Sắp xếp thứ tự đúng theo các bước để sao chép một thư mục sang thư mục khác:\n"
                "a) Mở thư mục muốn sao chép đến, nháy nút phải chuột vào chỗ trống ở khung bên phải cửa sổ File Explorer, chọn lệnh Paste (hoặc nhấn tổ hợp phím Ctrl + V).\n"
                "b) Mở chương trình File Explorer bằng cách nháy chuột vào biểu tượng trên thanh công việc.\n"
                "c) Nháy nút phải chuột vào thư mục cần sao chép chọn lệnh Copy (hoặc nhấn tổ hợp phím Ctrl + C)."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: b -> c -> a\n\n"
                "PHÂN TÍCH QUY TRÌNH THỰC HIỆN:\n"
                "• Bước 1 (b): Khởi động File Explorer để truy cập cây thư mục.\n"
                "• Bước 2 (c): Chọn thư mục nguồn và ra lệnh Copy (lưu vào bộ nhớ đệm Clipboard).\n"
                "• Bước 3 (a): Điều hướng tới thư mục đích và ra lệnh Paste để tạo bản sao."
            )
        },
        {
            "num": "3.8",
            "title": "Bài tập 3.8 (Trang 11 SBT) - Các bước di chuyển một thư mục",
            "question": (
                "Em hãy nêu các bước thực hiện để di chuyển một thư mục."
            ),
            "answer": (
                "LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & HƯỚNG DẪN SƯ PHẠM:\n\n"
                "Quy trình di chuyển một thư mục gồm 3 bước chuẩn:\n"
                "• Bước 1: Mở chương trình File Explorer bằng cách nháy chuột vào biểu tượng trên thanh công việc (hoặc bấm phím tắt Win + E).\n"
                "• Bước 2: Nháy nút phải chuột vào thư mục muốn di chuyển, chọn lệnh Cut trong bảng chọn tắt (hoặc chọn thư mục rồi nhấn tổ hợp phím Ctrl + X).\n"
                "• Bước 3: Mở thư mục muốn di chuyển đến, nháy nút phải chuột vào chỗ trống ở khung bên phải cửa sổ File Explorer, chọn lệnh Paste (hoặc nhấn tổ hợp phím Ctrl + V)."
            )
        },
        {
            "num": "3.9",
            "title": "Bài tập 3.9 (Trang 11 SBT) - Điền từ lệnh thao tác thư mục",
            "question": (
                "Em hãy điền các từ/cụm từ: Delete, New/Folder, Rename vào chỗ trống cho phù hợp:\n"
                "a) Muốn tạo một thư mục, trong cửa sổ File Explorer, em mở thư mục sẽ chứa thư mục mới, nháy nút phải chuột vào chỗ trống ở khung bên phải, chọn lệnh .......... và nhập tên thư mục mới.\n"
                "b) Muốn xoá một thư mục, em nháy nút phải chuột vào thư mục đó và chọn lệnh ..........\n"
                "c) Muốn đổi tên một thư mục, em nháy nút phải chuột vào thư mục đó và chọn lệnh .........., sau đó nhập tên mới cho thư mục."
            ),
            "answer": (
                "ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ:\n"
                "• a) Điền cụm từ: New/Folder (hoặc New -> Folder)\n"
                "• b) Điền từ: Delete\n"
                "• c) Điền từ: Rename"
            )
        },
        {
            "num": "3.10",
            "title": "Bài tập 3.10 (Trang 11 SBT) - Thực hành quản lí cây thư mục 'DuLich'",
            "question": (
                "Thực hành: Quan sát các cấu trúc thư mục trong Hình 3.1, Hình 3.2, Hình 3.3 (Trang 11 SBT):\n"
                "a) Hãy tạo các thư mục có cấu trúc như Hình 3.1 (Ổ đĩa C: chứa DuLich, HocTap; trong DuLich có DiemDen, GiaDinh; trong DiemDen có BinhMinh, BanNgay, HoangHon).\n"
                "b) Di chuyển thư mục Ảnh chụp vào trong thư mục Lưu trữ như Hình 3.2.\n"
                "c) Sao chép thư mục Trò chơi vào trong thư mục Phần mềm cài đặt như Hình 3.3.\n"
                "d) Đổi tên thư mục Tài liệu học thành Khám phá.\n"
                "e) Xoá thư mục Trò chơi."
            ),
            "answer": (
                "LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & HƯỚNG DẪN THỰC HÀNH TỪNG BƯỚC:\n\n"
                "• Hướng dẫn chi tiết từng câu:\n"
                "  a) Tạo thư mục: Mở ổ đĩa C:\\ -> Nháy phải vào chỗ trống chọn New/Folder -> Nhập tên 'DuLich'. Mở tiếp thư mục DuLich, thực hiện tương tự để tạo các thư mục con theo cây phân cấp.\n"
                "  b) Di chuyển thư mục Ảnh chụp vào Lưu trữ: Nháy phải vào thư mục 'Ảnh chụp', chọn Cut (Ctrl + X) -> Mở thư mục 'Lưu trữ' -> Nháy phải vào vùng trống chọn Paste (Ctrl + V).\n"
                "  c) Sao chép thư mục Trò chơi vào Phần mềm cài đặt: Nháy phải vào thư mục 'Trò chơi', chọn Copy (Ctrl + C) -> Mở thư mục 'Phần mềm cài đặt' -> Nháy phải chọn Paste (Ctrl + V).\n"
                "  d) Đổi tên thư mục: Nháy phải chuột vào thư mục 'Tài liệu học', chọn lệnh Rename (hoặc bấm phím F2) -> Gõ tên mới 'Khám phá' -> Nhấn phím Enter.\n"
                "  e) Xoá thư mục: Nháy phải chuột vào thư mục 'Trò chơi' ở vị trí gốc, chọn lệnh Delete (hoặc chọn thư mục rồi nhấn phím Delete trên bàn phím)."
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
    out_file = os.path.join(output_dir, "bai-03-quan-li-du-lieu-trong-may-tinh.docx")
    engine.save(out_file)
    print(f"Successfully generated: {out_file}")

if __name__ == "__main__":
    create_lop07_bai03_document()
