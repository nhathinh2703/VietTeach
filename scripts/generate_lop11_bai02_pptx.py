# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint 16:9 chuẩn Bài 2: Thực hành sử dụng hệ điều hành (Tin học 11 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ nhận diện thương hiệu VietTeach (Emerald Green & Amber Gold).
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_lop11_bai02_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 2",
        lesson_title="THỰC HÀNH SỬ DỤNG HỆ ĐIỀU HÀNH",
        topic_title="CHỦ ĐỀ 1: MÁY TÍNH VÀ XÃ HỘI TRI THỨC",
        grade_name="TIN HỌC 11 (KNTT)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Sử dụng được một số chức năng cơ bản của HĐH PC: giao tiếp đồ hoạ, thanh công việc, quản lí tệp bằng File Explorer (Windows) và Files (Ubuntu).",
            "Sử dụng được các tiện ích nâng cao hiệu quả PC: hiểu cấu trúc đĩa từ (Track, Sector, Cluster), kiểm tra đĩa (Check Disk), hợp mảnh (Defragment) và dọn đĩa (Disk Cleanup).",
            "Sử dụng được các tiện ích thiết thực trên di động: quản lí danh bạ nhóm, đặt lịch hẹn giờ nhắc việc, đồng hồ bấm giờ 1% giây, quản lí gỡ ứng dụng.",
            "Nhận biết các cảm biến thông minh và các phương thức đăng nhập sinh trắc học trên thiết bị di động."
        ],
        skills_list=[
            "Thao tác thuần thục chuột, bàn phím và vận dụng hiệu quả các tổ hợp phím tắt hệ thống (Ctrl+C, Ctrl+V, F2, Win+E).",
            "Tổ chức cây thư mục phân cấp khoa học, thành thạo kĩ năng nén tệp ZIP và tạo biểu tượng lối tắt (Shortcut).",
            "Thực hiện đúng quy trình 3 bước bảo dưỡng, kiểm tra lỗi và tối ưu hoá đĩa cứng định kì."
        ],
        qualities_list=[
            "Chăm chỉ thực hành, kiên trì xử lí các tình huống phát sinh trên môi trường máy tính thực tế.",
            "Có ý thức giữ gìn thiết bị phòng máy, bảo vệ dữ liệu học tập và bảo trì hệ điều hành an toàn."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text="Thiết bị di động (smartphone, tablet) thực chất cũng là một loại máy tính cá nhân thu nhỏ. Dù môi trường phần cứng khác biệt, giao diện người dùng của HĐH máy tính và di động có nhiều nét tương đồng thú vị.",
        question_text="Em hãy chỉ ra những điểm tương đồng cơ bản giữa màn hình desktop máy tính và màn hình chính smartphone?",
        options_list=[
            "A. Đều có màn hình chính (Desktop / Home screen) chứa các biểu tượng (Icon) ứng dụng và tệp tin.",
            "B. Đều có thanh trạng thái (Status bar) hiển thị ngày giờ, dung lượng pin, kết nối mạng Wi-Fi/sóng.",
            "C. Đều có thanh truy cập nhanh các ứng dụng ưa thích (Taskbar trên PC, Dock trên smartphone).",
            "D. Tất cả các phương án trên đều là điểm tương đồng đúng đắn."
        ],
        page_num=3
    )

    # 4. Slide Giao diện đồ hoạ & Quản lí tệp
    engine.add_content_comparison_slide(
        title="1. CHỨC NĂNG CƠ BẢN CỦA HỆ ĐIỀU HÀNH MÁY TÍNH CÁ NHÂN",
        left_title="GIAO DIỆN ĐỒ HOẠ TRÊN WINDOWS",
        left_points=[
            "Màn hình nền (Desktop): Không gian làm việc chứa biểu tượng đối tượng (tệp, thư mục, icon ứng dụng).",
            "Thanh công việc (Taskbar): Nằm ở đáy màn hình, chứa nút Start, ô Search, biểu tượng ghim và khay hệ thống.",
            "Thanh trạng thái (Status bar): Hiển thị đồng hồ, pin, kết nối mạng, âm lượng, ngôn ngữ gõ bàn phím.",
            "File Explorer (Win + E): Công cụ quản lí tệp theo cây thư mục phân cấp trực quan và ngăn truy cập nhanh Quick Access."
        ],
        right_title="GIAO DIỆN TRÊN UBUNTU LINUX",
        right_points=[
            "Màn hình Desktop: Giao diện trực quan hiện đại của môi trường GNOME Desktop.",
            "Thanh Dock (Launcher): Nằm ở cạnh trái màn hình hiển thị danh mục ứng dụng ưa thích và tiến trình đang mở.",
            "Thanh trạng thái đỉnh: Nằm ở góc trên bên phải hiển thị thời gian, mạng, âm lượng và menu nguồn tắt máy.",
            "Tiện ích Files: Trình quản lí thư mục đa tab thuận tiện, hỗ trợ phím tắt Ctrl+H ẩn/hiện tệp hệ thống."
        ],
        page_num=4
    )

    # 5. Slide Phím tắt & Thao tác tệp thông minh
    engine.add_content_comparison_slide(
        title="BỘ PHÍM TẮT HỆ THỐNG & KĨ THUẬT TÌM KIẾM TỆP",
        left_title="CÁC TỔ HỢP PHÍM TẮT THÔNG DỤNG (SBT 2.7)",
        left_points=[
            "Ctrl + C / Ctrl + X / Ctrl + V: Bộ ba sao chép (Copy), cắt (Cut) và dán (Paste) tệp/thư mục.",
            "Ctrl + Shift + N: Phím tắt tạo nhanh thư mục mới (New Folder) trong nháy mắt.",
            "F2: Đổi tên (Rename) nhanh đối tượng đang chọn mà không cần bấm chuột phải.",
            "Windows + E: Mở ngay cửa sổ File Explorer; Windows + D: Thu nhỏ tất cả cửa sổ để về Desktop.",
            "Shift + Delete: Xoá vĩnh viễn tệp/thư mục mà không chuyển vào thùng rác Recycle Bin."
        ],
        right_title="TÌM KIẾM TOÀN VĂN (FULL-TEXT SEARCH)",
        right_points=[
            "Tìm kiếm trong File Explorer (SBT 2.2): Nhập từ khoá vào ô Search góc trên bên phải để tìm tệp.",
            "Tìm kiếm toàn văn: Không chỉ tìm theo tên tệp mà còn quét nội dung bên trong tệp văn bản (Word, txt, pdf).",
            "Tìm kiếm trên Taskbar (SBT 2.3): Bấm Win + S để tìm nhanh ứng dụng, tài liệu, cài đặt Settings hoặc web.",
            "Biểu tượng Shortcut (SBT 2.5): Tệp trỏ đường dẫn (.lnk) có hình mũi tên nhỏ màu xanh ở góc dưới icon."
        ],
        page_num=5
    )

    # 6. Slide Cấu trúc đĩa từ & Phân mảnh
    engine.add_content_comparison_slide(
        title="2. CẤU TRÚC LƯU TRỮ ĐĨA TỪ & NGUYÊN NHÂN PHÂN MẢNH",
        left_title="CẤU TRÚC VẬT LÍ CỦA ĐĨA TỪ (HDD)",
        left_points=[
            "Đường ghi (Track): Các đường tròn đồng tâm trên bề mặt đĩa kim loại phủ từ tính.",
            "Cung (Sector): Phần cung nhỏ trên mỗi đường ghi, có dung lượng chuẩn 512 bytes.",
            "Liên cung (Cluster): Đơn vị cấp phát bộ nhớ của HĐH, thường gồm 8 cung liên tiếp (4096 bytes = 4KB).",
            "Đầu đọc/ghi: Cần cơ học dịch chuyển qua lại giữa các track để truy xuất dữ liệu."
        ],
        right_title="HIỆN TƯỢNG PHÂN MẢNH (FRAGMENTATION)",
        right_points=[
            "Nguyên nhân: Khi ghi/xoá tệp liên tục, các khoảng trống bị chia nhỏ; tệp mới bị chia thành nhiều mảnh rải rác.",
            "Hậu quả: Đầu từ phải dịch chuyển cơ học liên tục qua nhiều track để ghép đủ dữ liệu của một tệp.",
            "Biểu hiện: Thời gian nạp tệp và mở ứng dụng tăng lên nhiều lần, máy tính phát tiếng kêu lạch cạch và chạy chậm.",
            "Giải pháp: Cần sử dụng định kì tiện ích Hợp mảnh (Defragment and Optimize)."
        ],
        page_num=6
    )

    # 7. Slide Check Disk & Defragment
    engine.add_content_comparison_slide(
        title="QUY TRÌNH BẢO DƯỠNG & TỐI ƯU HOÁ ĐĨA CỨNG",
        left_title="TIỆN ÍCH HỢP MẢNH (DEFRAGMENT & OPTIMIZE)",
        left_points=[
            "Bản chất: Tự động gom và sắp xếp lại các cluster của từng tệp nằm kề nhau trên các track liên tục.",
            "Dồn khoảng trống: Gom toàn bộ vùng trống đĩa về cuối ổ đĩa giúp ghi các tệp mới không bị xé nhỏ.",
            "Cách mở: Nháy phải ổ đĩa -> Properties -> Thẻ Tools -> Nháy nút 'Optimize'.",
            "Lưu ý quan trọng: Defrag chỉ áp dụng cho đĩa từ HDD. Với ổ SSD, HĐH dùng lệnh Trim tối ưu tế bào nhớ Flash."
        ],
        right_title="TIỆN ÍCH KIỂM TRA ĐĨA (CHECK DISK)",
        right_points=[
            "Bản chất: Quét toàn diện bề mặt đĩa để phát hiện lỗi logic hệ thống tệp và bad sector (cung hỏng vật lí).",
            "Khắc phục: Tự động cô lập các bad sector khỏi danh sách cấp phát và sửa liên kết tệp mồ côi.",
            "Cách mở: Nháy phải ổ đĩa -> Properties -> Thẻ Tools -> Nháy nút 'Check' tại mục Error checking.",
            "Ý nghĩa: Bảo đảm tính toàn vẹn và an toàn cho hệ thống dữ liệu học tập quan trọng."
        ],
        page_num=7
    )

    # 8. Slide Disk Cleanup & Nén tệp ZIP
    engine.add_content_comparison_slide(
        title="DỌN RÁC BỘ NHỚ & TIỆN ÍCH NÉN TỆP (ZIP)",
        left_title="TIỆN ÍCH DỌN ĐĨA (DISK CLEANUP)",
        left_points=[
            "Vị trí: Nằm ngay trong thẻ General của cửa sổ Properties ổ đĩa C:.",
            "Chức năng: Quét và giải phóng hàng gigabyte dung lượng ổ đĩa bị chiếm dụng bởi các tệp tạm vô ích.",
            "Các mục xoá an toàn: Temporary Internet Files, Tệp cài đặt Windows Update cũ, Tệp kết xuất lỗi Memory Dump.",
            "Thùng rác (Recycle Bin): Cho phép xoá sạch các tệp đã bỏ đi chỉ bằng một nút bấm duy nhất."
        ],
        right_title="TIỆN ÍCH NÉN TỆP (ZIP / 7-ZIP / RAR)",
        right_points=[
            "Bản chất: Dùng thuật toán nén dữ liệu để giảm dung lượng lưu trữ và tăng tốc độ gửi tệp qua Internet (SBT 2.4).",
            "Tỉ lệ nén khác biệt: Tệp văn bản (DOCX, TXT, mã nguồn) có thể nén giảm tới 70 - 80%; tệp ảnh JPEG chỉ giảm 10 - 15%.",
            "Cách nén trên Windows: Chọn các tệp -> Nháy chuột phải -> Chọn 'Compress to ZIP file'.",
            "Kinh nghiệm vàng: Đặt tên tệp nén bằng tiếng Anh hoặc tiếng Việt không dấu để tránh lỗi khi giải nén."
        ],
        page_num=8
    )

    # 9. Slide Tiện ích HĐH trên Di động
    engine.add_content_comparison_slide(
        title="3. TIỆN ÍCH HỆ ĐIỀU HÀNH TRÊN THIẾT BỊ DI ĐỘNG",
        left_title="QUẢN LÍ DANH BẠ NHÓM & NHẮC VIỆC",
        left_points=[
            "Danh bạ nhóm: Tạo các nhóm chuyên biệt ('Gia đình', 'Nhóm học Tin', 'CLB Thể thao') trong ứng dụng Contacts.",
            "Tiện ích nhóm: Cho phép gửi tin nhắn SMS, email hoặc gọi điện thoại cùng lúc cho cả nhóm chỉ với 1 chạm.",
            "Đặt lịch & Nhắc hẹn: Ứng dụng Lịch (Calendar) hỗ trợ đặt hẹn kèm chuông báo nhắc việc định kì theo ngày/tuần.",
            "Quản lí ứng dụng: Vào Cài đặt -> Apps để kiểm tra dung lượng chiếm dụng, xoá bộ nhớ đệm Cache và gỡ cài đặt app."
        ],
        right_title="ĐỒNG HỒ BẤM GIỜ THỂ THAO (1% GIÂY)",
        right_points=[
            "Ứng dụng Đồng hồ (Clock): Tích hợp tính năng Bấm giờ thể thao (Stopwatch) có độ chính xác cao đến 0.01 giây.",
            "Chức năng ghi vòng (Lap): Bấm nút Lap để lưu lại từng mốc thời gian hoàn thành vòng đua mà không làm gián đoạn bộ đếm.",
            "Hẹn giờ đếm lùi (Timer): Báo chuông kết thúc khi làm bài thi thử nghiệm hoặc nấu ăn.",
            "Ý nghĩa: Minh chứng cho năng lực xử lí thời gian thực chuẩn xác của hệ điều hành di động."
        ],
        page_num=9
    )

    # 10. Slide Cảm biến di động & Phương thức mở khoá
    engine.add_content_comparison_slide(
        title="KHẢO SÁT CẢM BIẾN THÔNG MINH & BẢO MẬT SINH TRẮC HỌC",
        left_title="7 CẢM BIẾN DI ĐỘNG PHỔ BIẾN (SBT 2.6)",
        left_points=[
            "1. Cảm ứng điện dung: Nhận diện cử chỉ chạm, vuốt, chụm mở ngón tay phóng to thu nhỏ.",
            "2. Gia tốc kế (Accelerometer): Đo chuyển động 3 chiều, tự động xoay màn hình ngang/dọc, đếm bước chân.",
            "3. Con quay hồi chuyển (Gyroscope): Xác định góc quay chuyển hướng, chơi game nghiêng máy, kính VR.",
            "4. Cảm biến tiệm cận (Proximity): Tự tắt màn hình khi áp tai nghe gọi để tiết kiệm pin và chống chạm nhầm.",
            "5. Cảm biến ánh sáng: Tự điều chỉnh độ sáng màn hình thích ứng với môi trường xung quanh."
        ],
        right_title="4 PHƯƠNG PHÁP ĐĂNG NHẬP THIẾT BỊ (VẬN DỤNG 2)",
        right_points=[
            "Mật khẩu kí tự (Password): Độ an toàn cao nhất nếu phức tạp, nhưng gõ lâu và dễ bị nhìn trộm.",
            "Mã PIN số (4 - 6 số): Gõ nhanh tiện lợi, độ an toàn mức trung bình.",
            "Cảm biến vân tay (Fingerprint): Mở khoá cực nhanh dưới 0.3s, bảo mật cao; hạn chế khi tay ướt.",
            "Khuôn mặt (Face ID): Mở khoá tự nhiên khi nhìn vào máy; camera 3D hồng ngoại bảo mật vượt trội."
        ],
        page_num=10
    )

    # 11. Slide Hướng dẫn bài tập về nhà
    engine.add_sbt_homework_slide(
        sbt_page_info="SBT Tin học 11 (Trang 7 – 9, Đáp án Trang 42 – 45) & SGK Trang 14",
        exercise_items=[
            "Bài 2.1 (SBT Trang 7): Thực hành tạo cây thư mục phân cấp 'Tai lieu' -> 'Bai hoc' (Toan, Tin, Li) trên máy tính.",
            "Bài 2.2 & 2.3 (SBT Trang 7): Tìm kiếm toàn văn trong File Explorer và tìm kiếm chung trên Taskbar.",
            "Bài 2.4 (SBT Trang 8): Nén tệp ZIP và so sánh tỉ lệ nén giữa ảnh JPEG với văn bản DOCX/TXT.",
            "Bài 2.5 (SBT Trang 8): Đường dẫn tệp và phân biệt biểu tượng lối tắt (Shortcut) có mũi tên nhỏ ở góc.",
            "Bài 2.6* (SBT Trang 9): 7 loại cảm biến thông minh trên điện thoại di động và tác dụng thực tế.",
            "Bài 2.7* (SBT Trang 9): Thuần thục bộ phím tắt hệ thống (Ctrl+C, Ctrl+V, Ctrl+Shift+N, F2, Win+E).",
            "Luyện tập 1, 2 (SGK Trang 14): Tạo nhóm danh bạ trên smartphone và dùng đồng hồ đếm giờ 1% giây.",
            "Vận dụng 1, 2 (SGK Trang 14): Chạy thử Disk Cleanup và so sánh 4 phương thức mở khoá máy."
        ],
        answer_hint_info=[
            "Hướng dẫn giải chi tiết toàn bộ bài tập có đầy đủ trong giáo án Word CV 5512 và Web VietTeach.",
            "Trải nghiệm phòng thực hành ảo trên Web: Giả lập Hợp mảnh đĩa cứng Defrag và Mô phỏng cảm biến di động.",
            "Dự án tại nhà: Thực hiện kiểm tra lỗi và tối ưu hoá ổ đĩa trên máy tính gia đình em."
        ],
        page_num=11
    )

    # 12. Slide Tổng kết
    engine.add_summary_slide(
        key_points=[
            "Thành thạo giao diện đồ hoạ GUI, quản lí tệp bằng File Explorer và sử dụng linh hoạt các tổ hợp phím tắt hệ thống.",
            "Hiểu bản chất đĩa từ (Track, Sector, Cluster) và định kì chạy Check Disk và Optimize (Defragment) để máy luôn mượt mà.",
            "Khai thác hiệu quả tiện ích di động: quản lí danh bạ nhóm, đặt lịch hẹn giờ, bấm giờ 1% giây và dọn dẹp bộ nhớ ứng dụng.",
            "Làm chủ các phương thức đăng nhập sinh trắc học (vân tay, Face ID) và hiểu nguyên lí các cảm biến thông minh."
        ],
        self_study_tasks=[
            "Hoàn thành các bài tập thực hành 2.1 đến 2.7 trong Sách bài tập Tin học 11.",
            "Thực hành dọn dẹp các tệp tin rác và nén các tệp học tập cũ thành file ZIP trên máy tính cá nhân.",
            "Chuẩn bị bài học tiếp theo: Bài 3: Phần mềm nguồn mở và phần mềm chạy trên Internet."
        ],
        page_num=12
    )

    # Lưu bài trình chiếu
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-11")
    os.makedirs(output_dir, exist_ok=True)
    pptx_file = os.path.join(output_dir, "bai-02-thuc-hanh-su-dung-he-dieu-hanh.pptx")
    
    engine.save(pptx_file)
    print(f"[OK] Đã tạo thành công Bài giảng PPTX tại: {pptx_file}")

if __name__ == "__main__":
    create_lop11_bai02_presentation()
