# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 3: Quản lí dữ liệu trong máy tính (Tin học 7 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_lop07_bai03_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 3",
        lesson_title="QUẢN LÍ DỮ LIỆU TRONG MÁY TÍNH",
        topic_title="CHỦ ĐỀ 1: MÁY TÍNH VÀ CỘNG ĐỒNG",
        grade_name="TIN HỌC 7 (KNTT)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Thao tác thành thạo với tệp và thư mục: Tạo, sao chép, di chuyển, đổi tên, xoá tệp và thư mục trên File Explorer.",
            "Hiểu được cấu trúc cây thư mục (thư mục gốc, thư mục mẹ, thư mục con) và quy tắc đặt tên tệp/thư mục khoa học.",
            "Biết được tệp chương trình máy tính cũng là dữ liệu và hiểu lí do không nên tự ý xoá/di chuyển tệp hệ thống.",
            "Nêu được các biện pháp bảo vệ dữ liệu: Sao lưu dự phòng (cục bộ và đám mây), đặt mật khẩu mạnh, dùng phần mềm diệt virus."
        ],
        skills_list=[
            "Sử dụng thành thạo các nút lệnh và phím tắt trong File Explorer (Ctrl+C, Ctrl+X, Ctrl+V, Delete, F2, Ctrl+Shift+N).",
            "Thiết kế cấu trúc cây thư mục phân cấp hợp lí để lưu trữ tài liệu học tập và dự án cá nhân.",
            "Thiết lập mật khẩu an toàn theo quy chuẩn quốc tế (đủ 4 thành phần ký tự)."
        ],
        qualities_list=[
            "Hình thành thói quen sắp xếp dữ liệu ngăn nắp, khoa học trong học tập và đời sống số.",
            "Có ý thức bảo mật thông tin cá nhân và trách nhiệm bảo vệ an toàn dữ liệu số."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text="Sau một chuyến du lịch hè cùng gia đình, em chụp hàng trăm bức ảnh kỷ niệm và ghi chép nhật ký hành trình. Tất cả ảnh và tệp văn bản đều đang nằm lộn xộn trong một thư mục tải về (Downloads).",
        question_text="Làm thế nào để em tổ chức, sắp xếp lại các bức ảnh và tệp tài liệu đó một cách khoa học để sau này có thể tìm kiếm lại bất kỳ bức ảnh nào một cách nhanh chóng nhất?",
        options_list=[
            "A. Cứ để nguyên tất cả trong thư mục Downloads vì máy tính có bộ nhớ rất lớn.",
            "B. Tạo các thư mục có tên riêng theo địa điểm, thời gian (Ví dụ: DuLich > DiemDen > BinhMinh) rồi phân loại ảnh vào đó.",
            "C. Đổi đuôi mở rộng của tất cả ảnh thành đuôi .docx để Word tự động gom lại.",
            "D. Nén toàn bộ ổ đĩa C: lại thành một tệp duy nhất để không ai nhìn thấy."
        ],
        page_num=3
    )

    # 4. Slide Tên tệp và Thư mục trong máy tính
    engine.add_content_comparison_slide(
        title="TỔ CHỨC DỮ LIỆU: CẤU TRÚC CÂY THƯ MỤC VÀ TÊN TỆP",
        left_title="CẤU TRÚC CÂY THƯ MỤC (DIRECTORY TREE)",
        left_points=[
            "Khái niệm: Dữ liệu trong máy tính được tổ chức theo dạng phân cấp hình cây (cây thư mục).",
            "Thư mục gốc (Root): Bắt đầu từ các ổ đĩa (C:\\, D:\\, E:\\).",
            "Thư mục mẹ & Thư mục con: Thư mục chứa các thư mục khác gọi là thư mục mẹ (Parent folder); các thư mục bên trong gọi là thư mục con (Subfolder).",
            "Tính chất quan trọng: Một thư mục có thể chứa nhiều thư mục con và nhiều loại tệp khác nhau; nhưng trong CÙNG MỘT thư mục mẹ thì KHÔNG THỂ có hai thư mục con trùng tên (SBT 3.6)."
        ],
        right_title="QUY TẮC ĐẶT TÊN TỆP & THƯ MỤC",
        right_points=[
            "Tên gợi nhớ: Đặt tên đơn giản, dễ hiểu, phản ánh đúng nội dung chứa bên trong (ví dụ: HocTap, DuLich, CaDao_Lop7.docx).",
            "Lợi ích tổ chức tốt: Tiết kiệm thời gian tìm kiếm, quản lý công việc chuyên nghiệp, tránh nhầm lẫn khi làm việc nhóm (SBT 3.2).",
            "Tệp chương trình máy tính: Các tệp cài đặt (.exe, .com, .msi, .bat) cũng là tệp dữ liệu được lưu trên đĩa.",
            "⚠️ CẢNH BÁO AN TOÀN: Tuyệt đối không xóa hay di chuyển các tệp chương trình/hệ thống trong ổ C:\\ nếu không có lý do xác đáng!"
        ],
        page_num=4
    )

    # 5. Slide Các biện pháp bảo vệ dữ liệu
    engine.add_content_comparison_slide(
        title="CÁC BIỆN PHÁP BẢO VỆ DỮ LIỆU AN TOÀN TRONG MÁY TÍNH",
        left_title="1. SAO LƯU DỰ PHÒNG (DATA BACKUP)",
        left_points=[
            "Bản chất: Tạo ra bản sao của các tệp/thư mục quan trọng và lưu trữ trên một thiết bị khác để khôi phục khi có sự cố.",
            "Sao lưu cục bộ (Local Backup): Lưu vào ổ cứng ngoài, thẻ nhớ, USB. Ưu điểm: Phục hồi nhanh; Nhược điểm: Dễ mất theo nếu thiết bị bị rơi, cháy nổ, thất lạc.",
            "Sao lưu từ xa / Đám mây (Cloud Backup): Đưa lên Google Drive, OneDrive, iCloud. Ưu điểm: Truy cập mọi lúc mọi nơi từ bất kỳ thiết bị nào có Internet, an toàn ngay cả khi máy tính bị hỏng hoàn toàn (Bảng 3.1 SGK).",
            "Nguyên tắc vàng: Thường xuyên sao lưu định kỳ các tài liệu quan trọng."
        ],
        right_title="2. MẬT KHẨU MẠNH & PHẦN MỀM DIỆT VIRUS",
        right_points=[
            "Đặt mật khẩu mạnh cho tài khoản: Dài tối thiểu 8 ký tự, kết hợp đủ 4 loại: chữ hoa, chữ thường, chữ số và ký tự đặc biệt (@, #, $...). Tránh dùng ngày sinh, tên người thân hay dãy số 12345678 (SGK trang 15).",
            "Phần mềm diệt virus (Antivirus): Giúp phát hiện, ngăn chặn và tiêu diệt virus, sâu máy tính (worm), phần mềm gián điệp (spyware).",
            "Tiện ích tích hợp: Windows Defender có sẵn trên hệ điều hành Windows.",
            "Các phần mềm diệt virus uy tín khác: Kaspersky, Bkav, AVG, Avira, Avast. Cần duy trì kích hoạt bảo vệ thời gian thực và cập nhật mẫu nhận diện thường xuyên."
        ],
        page_num=5
    )

    # 6. Slide Ưu và Nhược điểm các thiết bị lưu trữ (Bảng 3.1 SGK)
    engine.add_content_comparison_slide(
        title="SO SÁNH CÁC THIẾT BỊ LƯU TRỮ VÀ SAO LƯU DỮ LIỆU (BẢNG 3.1 SGK)",
        left_title="THẺ NHỚ / USB & Ổ CỨNG NGOÀI",
        left_points=[
            "Thẻ nhớ, USB flash drive:",
            "  • Ưu điểm: Rất nhỏ gọn, tiện mang theo người, dễ sử dụng, khá bền cơ học.",
            "  • Nhược điểm: Rất dễ bị rơi/thất lạc; nguy cơ cao bị lây lan virus qua cổng USB giữa các máy; dữ liệu dễ hỏng nếu rút đột ngột không dùng Safely Remove.",
            "Ổ đĩa cứng ngoài (External HDD / Portable SSD):",
            "  • Ưu điểm: Dung lượng cực lớn (1TB - 4TB), tốc độ truyền tải nhanh, lưu được toàn bộ dữ liệu máy tính.",
            "  • Nhược điểm: Kích thước to và nặng hơn USB; loại HDD cơ học có thể bị hỏng dữ liệu nếu bị rơi hoặc va đập mạnh."
        ],
        right_title="ĐĨA QUANG (CD/DVD) & LƯU TRỮ ĐÁM MÂY",
        right_points=[
            "Đĩa quang (CD / DVD):",
            "  • Ưu điểm: Chi phí sản xuất thấp, khó bị virus chỉnh sửa sau khi ghi (Read-Only).",
            "  • Nhược điểm: Dung lượng nhỏ (700MB / 4.7GB), dễ xước hỏng bề mặt quang học, máy tính hiện đại hầu như không còn ổ đọc đĩa.",
            "Lưu trữ đám mây (Cloud Storage: Google Drive, OneDrive):",
            "  • Ưu điểm: Không sợ hỏng phần cứng; truy cập được từ bất kỳ máy tính/điện thoại nào có mạng; tự động đồng bộ.",
            "  • Nhược điểm: Bắt buộc cần có kết nối Internet; dịch vụ có thể bị tin tặc tấn công nếu mật khẩu tài khoản yếu."
        ],
        page_num=6
    )

    # 7. Slide Kỹ năng thực hành trên File Explorer
    engine.add_content_comparison_slide(
        title="CẨM NANG THAO TÁC QUẢN LÍ TỆP & THƯ MỤC TRÊN FILE EXPLORER",
        left_title="CÁC CÁCH MỞ FILE EXPLORER & TẠO MỚI",
        left_points=[
            "Cách mở File Explorer (SBT 3.5): Nháy chuột vào biểu tượng thư mục trên thanh Taskbar; hoặc nháy đúp biểu tượng This PC trên Desktop; hoặc bấm phím tắt Win + E.",
            "Tạo thư mục mới (New Folder):",
            "  • Cách 1: Nháy chuột phải vào vùng trống -> New -> Folder (SBT 3.9).",
            "  • Cách 2: Chọn nút lệnh New Folder trên thanh công cụ Home.",
            "  • Cách 3: Bấm tổ hợp phím tắt nhanh Ctrl + Shift + N.",
            "Đổi tên (Rename): Nháy chuột phải vào tệp/thư mục -> chọn Rename -> gõ tên mới (hoặc chọn tệp rồi bấm phím F2)."
        ],
        right_title="PHÂN BIỆT SAO CHÉP (COPY) VÀ DI CHUYỂN (CUT)",
        right_points=[
            "Sao chép (Copy - Paste):",
            "  • Quy trình 3 bước (SBT 3.7): Mở File Explorer -> Nháy phải vào thư mục chọn Copy (Ctrl+C) -> Mở thư mục đích, nháy phải chọn Paste (Ctrl+V).",
            "  • Kết quả: Tạo thêm một bản sao ở vị trí mới; TỆP GỐC VẪN GIỮ NGUYÊN (SBT 3.6j).",
            "Di chuyển (Cut - Paste):",
            "  • Quy trình 3 bước (SBT 3.8): Nháy phải chọn Cut (Ctrl+X) -> Mở thư mục đích -> Nháy phải chọn Paste (Ctrl+V).",
            "  • Kết quả: Tệp chuyển sang vị trí mới; TỆP GỐC TẠI VỊ TRÍ CŨ BỊ XÓA ĐI (SBT 3.6k).",
            "Xóa (Delete): Nháy phải chọn Delete (hoặc bấm phím Delete đưa vào Recycle Bin)."
        ],
        page_num=7
    )

    # 8. Slide Quiz 1: Lợi ích quản lí tệp (SBT 3.2 & 3.4)
    engine.add_quiz_slide(
        quiz_type="CÂU HỎI TRẮC NGHIỆM BẢN CHẤT QUẢN LÍ (SBT 3.2)",
        question_text="Phương án nào sau đây KHÔNG PHẢI là lợi ích của việc tổ chức lưu trữ tệp trên máy tính một cách hợp lí?",
        options_dict={
            "A": "Giúp em làm việc chuyên nghiệp, khoa học hơn.",
            "B": "Giúp em tìm kiếm tài liệu nhanh chóng hơn khi dữ liệu ngày càng nhiều.",
            "C": "Làm cho phần cứng máy tính chạy nhanh hơn vượt bậc.",
            "D": "Giúp em dễ dàng quản lí công việc, không bị nhầm lẫn tài liệu."
        },
        correct_key="C",
        explanation="Tổ chức cây thư mục hợp lý là giải pháp quản lý thông tin giúp con người tìm kiếm nhanh và làm việc khoa học, không làm thay đổi tốc độ xung nhịp phần cứng của CPU hay tốc độ đọc vật lý của máy tính.",
        page_num=8
    )

    # 9. Slide Quiz 2: Nhận diện Mật khẩu mạnh (SGK Trang 16)
    engine.add_quiz_slide(
        quiz_type="CÂU HỎI AN TOÀN THÔNG TIN (SGK TRANG 16)",
        question_text="Trong các mật khẩu sau đây, mật khẩu nào là MẬT KHẨU MẠNH NHẤT theo tiêu chuẩn bảo mật?",
        options_dict={
            "A": "12345678",
            "B": "AnMinhKhoa",
            "C": "matkhau",
            "D": "2n#M1nhKh0a."
        },
        correct_key="D",
        explanation="Mật khẩu D đạt chuẩn mạnh nhất vì: dài trên 8 ký tự, kết hợp đầy đủ cả 4 yếu tố: chữ thường (n, nh, a), chữ hoa (M, K), chữ số (2, 1, 0) và ký tự đặc biệt (#, .), đồng thời không phải là từ thông thường trong từ điển.",
        page_num=9
    )

    # 10. Slide Bài tập Thực hành Cây thư mục (SBT 3.10 & SGK Mục 3)
    engine.add_content_comparison_slide(
        title="BÀI TẬP THỰC HÀNH TỔ CHỨC CÂY THƯ MỤC 'DU LỊCH' (SBT 3.10)",
        left_title="CẤU TRÚC BAN ĐẦU (HÌNH 3.1)",
        left_points=[
            "Thư mục gốc: Ổ đĩa C:\\",
            "Các thư mục cùng cấp trên ổ C:\\:",
            "  • C:\\DuLich",
            "  • C:\\HocTap",
            "Bên trong thư mục C:\\DuLich\\DiemDen gồm:",
            "  • Thư mục con: BanNgay, BinhMinh, HoangHon.",
            "  • Các tệp ảnh: PhaoHoa01.jpg, PhaoHoa02.jpg.",
            "Nhiệm vụ 1: Dùng lệnh New Folder tạo cây thư mục chuẩn trên File Explorer."
        ],
        right_title="CÁC BƯỚC BIẾN ĐỔI THEO YÊU CẦU",
        right_points=[
            "Yêu cầu 1 (Đổi tên): Nháy phải chuột vào thư mục 'HoangHon' -> chọn Rename -> gõ tên mới 'ChieuToi' -> nhấn Enter.",
            "Yêu cầu 2 (Di chuyển): Mở thư mục 'BinhMinh', chọn toàn bộ tệp bên trong -> bấm Ctrl + X (Cut) -> mở thư mục 'BanNgay' -> bấm Ctrl + V (Paste).",
            "Yêu cầu 3 (Xóa): Nháy phải chuột vào thư mục 'BinhMinh' vừa dọn rác -> chọn lệnh Delete (hoặc phím Delete trên bàn phím).",
            "👉 Rèn luyện kỹ năng: Giữ cho ổ đĩa luôn ngăn nắp và không có thư mục rác rỗng."
        ],
        page_num=10
    )

    # 11. Slide SBT Homework (10 bài tập từ 3.1 đến 3.10)
    engine.add_sbt_homework_slide(
        sbt_page_info="Trang 9 – 11 Sách Bài Tập Tin học 7 KNTT",
        exercise_items=[
            "3.1: Phần mở rộng của tệp chương trình máy tính (.exe).",
            "3.2: Lợi ích của việc tổ chức lưu trữ tệp hợp lí (Không phải làm máy chạy nhanh hơn).",
            "3.3: Các biện pháp bảo vệ dữ liệu toàn diện (Sao lưu ngoài/đám mây, cài antivirus, đặt mật khẩu mạnh).",
            "3.4: Hành vi không đúng khi quản lí tệp (Tạo nhiều tệp/thư mục giống nhau gây lãng phí dung lượng).",
            "3.5: Các cách mở File Explorer đúng và sai (Nháy vào icon bất kỳ trên desktop là sai).",
            "3.6: Bài tập Đúng/Sai toàn diện 11 nhận định về tệp và thư mục (a, b, d, e, f, h, k: Đúng; c, g, i, j: Sai).",
            "3.7: Sắp xếp thứ tự các bước sao chép thư mục (b -> c -> a).",
            "3.8: Nêu chi tiết 3 bước di chuyển một thư mục bằng lệnh Cut và Paste.",
            "3.9: Điền từ lệnh chính xác: a) New/Folder; b) Delete; c) Rename.",
            "3.10: Thực hành tạo lập, đổi tên, di chuyển và xóa cấu trúc thư mục DuLich trên máy tính."
        ],
        answer_hint_info=[
            "Đáp án chính thức của Nhóm tác giả: Trang 66 – 68 SBT Tin học 7.",
            "Truy cập nền tảng Web VietTeach để trải nghiệm Mô phỏng Cây thư mục ảo (Interactive Folder Tree Sandbox) và xem lời giải chi tiết (Toggle Answer).",
            "Thực hành tại nhà: Tạo cây thư mục 'HocTap' trên ổ đĩa D: phân chia theo từng môn học (Toan, Van, TinHoc, TiengAnh)."
        ],
        page_num=11
    )

    # 12. Slide Tổng kết & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "Tệp và thư mục được tổ chức theo cấu trúc phân cấp hình cây (Thư mục mẹ ↔ Thư mục con ↔ Tệp tin).",
            "Đặt tên tệp và thư mục gợi nhớ, ngắn gọn, phân loại rõ ràng giúp tìm kiếm dữ liệu tức thì.",
            "Nắm vững 5 thao tác cơ bản: Tạo mới (Ctrl+Shift+N), Đổi tên (F2), Sao chép (Ctrl+C), Di chuyển (Ctrl+X), Xóa (Delete).",
            "Luôn bảo vệ dữ liệu số bằng bộ 3 giải pháp: Sao lưu dự phòng (đám mây/ổ cứng ngoài), đặt mật khẩu mạnh (đủ 8 ký tự, 4 loại ký tự), và duy trì phần mềm diệt virus.",
            "Tuyệt đối không tự ý xóa, di chuyển các tệp chương trình (.exe, .com, .msi, .sys) trong ổ đĩa hệ thống."
        ],
        self_study_tasks=[
            "Hoàn thành toàn bộ 10 bài tập vào vở bài tập theo SBT Tin học 7 (Trang 9 - 11).",
            "Thực hành dọn dẹp và sắp xếp lại cây thư mục trên máy tính gia đình hoặc phòng máy.",
            "Chuẩn bị bài học tiếp theo thuộc Chủ đề 2: Mạng xã hội và chia sẻ thông tin."
        ],
        page_num=12
    )

    # Output path
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-07")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "bai-03-quan-li-du-lieu-trong-may-tinh.pptx")
    engine.save(out_file)
    print(f"Successfully generated: {out_file}")

if __name__ == "__main__":
    create_lop07_bai03_presentation()
