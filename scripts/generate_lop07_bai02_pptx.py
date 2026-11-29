# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 2: Phần mềm máy tính (Tin học 7 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_lop07_bai02_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 2",
        lesson_title="PHẦN MỀM MÁY TÍNH",
        topic_title="CHỦ ĐỀ 1: MÁY TÍNH VÀ CỘNG ĐỒNG",
        grade_name="TIN HỌC 7 (KNTT)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Giải thích được vai trò và các chức năng cơ bản của Hệ điều hành (Operating System).",
            "Phân biệt rõ ràng giữa Hệ điều hành và Phần mềm ứng dụng (Application Software).",
            "Giải thích được mối quan hệ phụ thuộc giữa phần mềm ứng dụng và hệ điều hành.",
            "Nêu được ý nghĩa của phần mở rộng tệp (File Extension) và nhận biết các loại tệp phổ biến."
        ],
        skills_list=[
            "Kể tên được các hệ điều hành phổ biến cho máy tính (Windows, Linux, macOS) và di động (Android, iOS).",
            "Nhận biết tệp thuộc loại nào (văn bản, âm thanh, hình ảnh, video, chương trình) dựa vào đuôi mở rộng.",
            "Thao tác xem đuôi tệp trên File Explorer và biết chọn phần mềm phù hợp để mở tệp."
        ],
        qualities_list=[
            "Có ý thức bảo vệ an toàn phần mềm, không tùy tiện chạy các tệp thực thi (.exe, .msi) từ nguồn lạ.",
            "Tôn trọng bản quyền phần mềm và nâng cao tinh thần tự học, khám phá công nghệ số."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text="Khi bật nút nguồn máy tính, chúng ta phải đợi một khoảng thời gian để màn hình xuất hiện màn hình nền (Desktop) với các biểu tượng. Sau đó, ta nháy đúp chuột vào biểu tượng Word để gõ văn bản hoặc Paint để vẽ tranh.",
        question_text="Theo em, chương trình nào đã giúp máy tính khởi động và quản lý mọi hoạt động ban đầu đó? Nếu không có chương trình này, phần mềm Word hay Paint có thể chạy được không?",
        options_list=[
            "A. Phần mềm Word tự khởi động máy tính và tự quản lý bàn phím, màn hình.",
            "B. Hệ điều hành (ví dụ Windows) khởi động trước, quản lý phần cứng và tạo môi trường cho Word, Paint chạy.",
            "C. Máy tính tự hoạt động nhờ điện năng thuần túy, không cần bất kỳ phần mềm nào quản lý.",
            "D. Trình duyệt Google Chrome chịu trách nhiệm điều khiển toàn bộ chip nhớ và ổ cứng máy tính."
        ],
        page_num=3
    )

    # 4. Slide Phân biệt Hệ điều hành & Phần mềm ứng dụng
    engine.add_content_comparison_slide(
        title="PHÂN BIỆT HỆ ĐIỀU HÀNH VÀ PHẦN MỀM ỨNG DỤNG",
        left_title="HỆ ĐIỀU HÀNH (OPERATING SYSTEM)",
        left_points=[
            "Định nghĩa: Là phần mềm hệ thống quan trọng nhất, trực tiếp điều khiển và quản lý toàn bộ tài nguyên phần cứng máy tính.",
            "Nhiệm vụ cốt lõi: Làm cầu nối giao tiếp giữa người dùng và máy tính; cung cấp môi trường để các phần mềm ứng dụng hoạt động.",
            "Chức năng chính: Quản lý CPU, bộ nhớ RAM, thiết bị vào-ra, quản lý tệp/thư mục, điều phối các tiến trình đang chạy.",
            "Ví dụ điển hình: Windows, Linux, macOS (cho máy tính bàn/laptop); Android, iOS (cho điện thoại/máy tính bảng)."
        ],
        right_title="PHẦN MỀM ỨNG DỤNG (APPLICATION SOFTWARE)",
        right_points=[
            "Định nghĩa: Là các chương trình được cài đặt trên nền hệ điều hành để phục vụ nhu cầu công việc, học tập, giải trí cụ thể của con người.",
            "Nhiệm vụ cốt lõi: Giải quyết một tác vụ chuyên biệt (soạn thảo, tính toán, vẽ tranh, nghe nhạc, duyệt web).",
            "Đặc điểm: Cần môi trường do hệ điều hành cung cấp mới có thể khởi động và vận hành được.",
            "Ví dụ điển hình: MS Word, Excel, PowerPoint, Google Chrome, Paint, Scratch, Windows Media Player, Unikey."
        ],
        page_num=4
    )

    # 5. Slide Mối quan hệ phụ thuộc & Mô hình phân tầng
    engine.add_content_comparison_slide(
        title="MỐI QUAN HỆ GIỮA HỆ ĐIỀU HÀNH VÀ PHẦN MỀM ỨNG DỤNG",
        left_title="MÔ HÌNH PHÂN TẦNG KIẾN TRÚC MÁY TÍNH",
        left_points=[
            "Tầng 1 - Người dùng (User): Tương tác trực tiếp với giao diện phần mềm ứng dụng hoặc hệ điều hành.",
            "Tầng 2 - Phần mềm ứng dụng (Apps): Chạy trên nền hệ điều hành, yêu cầu tài nguyên khi cần.",
            "Tầng 3 - Hệ điều hành (OS): Đóng vai trò 'quản gia' tiếp nhận yêu cầu, phân phối CPU, nạp mã vào RAM, gửi tín hiệu ra màn hình.",
            "Tầng 4 - Phần cứng (Hardware): CPU, RAM, Ổ cứng, Bo mạch chủ, Card đồ họa, Màn hình, Loa, Bàn phím."
        ],
        right_title="TÍNH PHỤ THUỘC CỐT LÕI (SBT 2.15)",
        right_points=[
            "Phần mềm ứng dụng PHỤ THUỘC vào hệ điều hành: Không có HĐH thì phần mềm ứng dụng không thể chạy được.",
            "Hệ điều hành độc lập hơn: Sau khi khởi động xong, HĐH vẫn vận hành bình thường dù chưa có bất kỳ phần mềm ứng dụng nào được mở.",
            "Ví dụ thực tế: Cùng một phần mềm MS Word nhưng phiên bản cài trên Windows sẽ khác phiên bản cho macOS hoặc Android.",
            "Nguyên tắc: Mỗi HĐH cung cấp một bộ giao diện lập trình riêng biệt cho các phần mềm ứng dụng giao tiếp."
        ],
        page_num=5
    )

    # 6. Slide Tệp và Phần mở rộng của tệp (File Extensions)
    engine.add_content_comparison_slide(
        title="CẤU TRÚC TÊN TỆP VÀ Ý NGHĨA CỦA PHẦN MỞ RỘNG (FILE EXTENSION)",
        left_title="CẤU TRÚC TÊN TỆP (FILE NAME)",
        left_points=[
            "Quy tắc đặt tên: <Tên tệp>.<Phần mở rộng> (phân cách nhau bởi dấu chấm '.').",
            "Ví dụ: CaDao.docx, BaiGiang.pptx, BangDiem.xlsx, BaiHat.mp3, AnhKyNiem.png.",
            "Phần tên (File Name): Do người dùng đặt, gợi nhớ nội dung chứa trong tệp.",
            "Phần mở rộng (Extension): Thường gồm 2 - 4 ký tự sau dấu chấm cuối cùng; do phần mềm tự động gán khi lưu tệp."
        ],
        right_title="VAI TRÒ CỦA PHẦN MỞ RỘNG ĐỐI VỚI HĐH",
        right_points=[
            "Xác định định dạng tệp: Giúp HĐH nhận biết tệp thuộc loại văn bản, hình ảnh, âm thanh, video hay chương trình.",
            "Tự động chọn phần mềm mở tệp: HĐH tra cứu bảng liên kết để khởi động ứng dụng phù hợp (ví dụ gặp .docx -> mở bằng Word).",
            "Cảnh báo an toàn: Nhận diện các tệp chương trình máy tính có thể tự thực thi (.exe, .msi, .bat, .com) để phòng ngừa virus, mã độc.",
            "Cách bật hiển thị: File Explorer -> Chọn tab View -> Tích chọn 'File name extensions'."
        ],
        page_num=6
    )

    # 7. Slide Bảng tra cứu các phần mở rộng tệp thông dụng
    engine.add_content_comparison_slide(
        title="BẢNG PHÂN LOẠI CÁC PHẦN MỞ RỘNG TỆP THÔNG DỤNG (SBT 2.8 - 2.10)",
        left_title="VĂN BẢN, CHƯƠNG TRÌNH & ĐỒ HỌA",
        left_points=[
            "Tệp văn bản / tài liệu: .docx (Word), .txt (Văn bản thuần), .pdf (Adobe Acrobat), .pptx (Trình chiếu), .xlsx (Bảng tính Excel).",
            "Tệp chương trình máy tính (SBT 2.8): .com, .exe, .msi, .bat, .sh (Chứa mã lệnh thực thi do HĐH nạp trực tiếp vào CPU).",
            "Tệp hình ảnh (SBT 2.10): .jpg, .jpeg, .png, .bmp, .gif, .svg (Mở bằng Paint, Photos, Photoshop).",
            "Tệp dự án lập trình/học tập: .sb3 (Scratch 3.0), .py (Python), .cpp (C++)."
        ],
        right_title="ÂM THANH, VIDEO & NÉN DỮ LIỆU",
        right_points=[
            "Tệp âm thanh (SBT 2.9, 2.10): .mp3, .wav, .wma, .m4a, .aac (Mở bằng Windows Media Player, Groove Music, Sound Recorder).",
            "Tệp video / phim (SBT 2.10): .mp4, .avi, .flv, .mkv, .wmv, .mov (Mở bằng VLC, Windows Media Player, Movies & TV).",
            "Tệp nén dữ liệu: .zip, .rar, .7z (Mở bằng WinRAR, 7-Zip hoặc tính năng giải nén có sẵn của Windows).",
            "Lưu ý: Không tự ý đổi đuôi mở rộng tùy tiện vì có thể khiến HĐH không nhận diện được phần mềm mở tệp phù hợp."
        ],
        page_num=7
    )

    # 8. Slide Quiz 1: Phân biệt chức năng HĐH vs Ứng dụng (SBT 2.1 - 2.5)
    engine.add_quiz_slide(
        quiz_type="CÂU HỎI TRẮC NGHIỆM CHỨC NĂNG HĐH (SBT 2.2)",
        question_text="Việc nào sau đây KHÔNG THUỘC chức năng của Hệ điều hành?",
        options_dict={
            "A": "Khởi động và nạp phần mềm đồ họa vào bộ nhớ RAM.",
            "B": "Tìm kiếm cụm từ 'quê hương' trong tệp văn bản CaDao.docx.",
            "C": "Quản lý và đồng bộ đồng hồ ngày giờ hệ thống máy tính.",
            "D": "Điều khiển việc gửi dữ liệu ra máy in khi người dùng in tài liệu."
        },
        correct_key="B",
        explanation="Tìm kiếm từ trong tệp văn bản là chức năng chuyên biệt của phần mềm soạn thảo ứng dụng (như MS Word); Hệ điều hành chỉ chịu trách nhiệm quản lý việc lưu trữ tệp CaDao.docx trên ổ đĩa và nạp Word vào bộ nhớ.",
        page_num=8
    )

    # 9. Slide Quiz 2: Mối quan hệ phụ thuộc (SBT 2.15)
    engine.add_quiz_slide(
        quiz_type="CÂU HỎI VỀ MỐI QUAN HỆ KIẾN TRÚC (SBT 2.15)",
        question_text="Khẳng định nào sau đây là ĐÚNG về mối quan hệ giữa Hệ điều hành và Phần mềm ứng dụng?",
        options_dict={
            "A": "Hệ điều hành phụ thuộc vào phần mềm ứng dụng; không có ứng dụng thì HĐH không chạy được.",
            "B": "Phần mềm ứng dụng phụ thuộc vào hệ điều hành; cần môi trường do HĐH cung cấp để hoạt động.",
            "C": "Hệ điều hành và phần mềm ứng dụng hoàn toàn độc lập, không có bất kỳ mối liên hệ nào.",
            "D": "Phần mềm ứng dụng có thể tự giao tiếp trực tiếp với CPU và RAM mà không cần qua hệ điều hành."
        },
        correct_key="B",
        explanation="Phần mềm ứng dụng được xây dựng để chạy trên nền một hệ điều hành cụ thể. HĐH đóng vai trò nền tảng cung cấp tài nguyên phần cứng và các dịch vụ cốt lõi để phần mềm ứng dụng vận hành.",
        page_num=9
    )

    # 10. Slide Tiện ích có sẵn trong Hệ điều hành Windows
    engine.add_content_comparison_slide(
        title="CÁC TIỆN ÍCH PHẦN MỀM CÓ SẴN TRÊN WINDOWS (SBT 2.11 - 2.13)",
        left_title="PAINT & VOICE RECORDER",
        left_points=[
            "Microsoft Paint (SBT 2.11): Phần mềm chỉnh sửa đồ họa và xử lý hình ảnh đơn giản được tích hợp sẵn khi cài Windows.",
            "Định dạng Paint hỗ trợ: Đọc và ghi các tệp ảnh .bmp, .jpg, .png, .gif, .tif.",
            "Voice Recorder / Sound Recorder (SBT 2.12): Tiện ích ghi âm giọng nói có sẵn trên Windows bằng micro máy tính.",
            "Định dạng Voice Recorder: Xuất tệp âm thanh nén chuẩn .m4a hoặc .wma với dung lượng nhỏ và chất lượng rõ ràng."
        ],
        right_title="WINDOWS MEDIA PLAYER & TASK MANAGER",
        right_points=[
            "Windows Media Player (SBT 2.13): Ứng dụng giải trí đa phương tiện tích hợp sẵn, hỗ trợ nghe nhạc, xem ảnh và xem video.",
            "Hỗ trợ định dạng: .mp3, .wma, .mid (nhạc); .mp4, .wmv, .avi (video); .jpg, .png (ảnh).",
            "Đồng hồ & Lịch (Date and Time - SBT 2.14, 2.16): Tính năng quản trị của HĐH, lấy thời gian thực từ chip RTC trên bo mạch chủ.",
            "Task Manager: Công cụ theo dõi hiệu năng CPU, RAM và quản lý tắt các ứng dụng bị treo (Not Responding)."
        ],
        page_num=10
    )

    # 11. Slide SBT Homework (16 bài tập từ 2.1 đến 2.16)
    engine.add_sbt_homework_slide(
        sbt_page_info="Trang 6 – 8 Sách Bài Tập Tin học 7 KNTT",
        exercise_items=[
            "2.1 – 2.5: Trắc nghiệm phân biệt chức năng HĐH (khởi động app, quản lý thiết bị) và chức năng PM ứng dụng (đổi phông chữ, tìm kiếm văn bản).",
            "2.6 – 2.7: Nhận diện HĐH (Windows, Linux, macOS, iOS, Android) và loại bỏ PM ứng dụng (Google Chrome).",
            "2.8 – 2.10: Phân loại phần mở rộng: Chương trình (.com, .exe, .msi), Âm thanh (.mp3, .wav), Video (.mp4, .avi), Hình ảnh (.jpg, .png).",
            "2.11 – 2.13: Khám phá tiện ích có sẵn trong Windows: Paint (xử lý ảnh), Voice Recorder (ghi âm), Windows Media Player (nghe nhạc/xem phim).",
            "2.14 & 2.16: Chức năng sửa ngày giờ máy tính thuộc thẩm quyền của Hệ điều hành.",
            "2.15: Phân tích bản chất mối quan hệ phụ thuộc: Phần mềm ứng dụng phụ thuộc vào Hệ điều hành."
        ],
        answer_hint_info=[
            "Đáp án chính thức của Nhóm tác giả: Trang 64 – 67 SBT Tin học 7.",
            "Truy cập nền tảng Web VietTeach để xem đáp án chi tiết và giải thích bản chất kiến trúc hệ thống bằng nút tương tác (Toggle Answer).",
            "Thực hành trên máy tính: Bật 'File name extensions' trong File Explorer và ghi chép 5 loại đuôi tệp em thường gặp nhất."
        ],
        page_num=11
    )

    # 12. Slide Tổng kết & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "Hệ điều hành là phần mềm hệ thống quan trọng nhất, điều khiển phần cứng và tạo môi trường cho phần mềm ứng dụng.",
            "Phần mềm ứng dụng phục vụ nhu cầu cụ thể của con người và bắt buộc phải phụ thuộc vào hệ điều hành.",
            "Các HĐH phổ biến: Windows, Linux, macOS (máy tính) và Android, iOS (di động).",
            "Phần mở rộng tệp giúp HĐH nhận diện loại tệp và tự động lựa chọn phần mềm mở tệp thích hợp.",
            "Các tệp thực thi chương trình (.exe, .msi, .com) cần kiểm tra nguồn gốc cẩn thận trước khi chạy để đảm bảo an toàn."
        ],
        self_study_tasks=[
            "Hoàn thành toàn bộ 16 bài tập vào vở bài tập theo SBT Tin học 7 (Trang 6 - 8).",
            "Lập bảng đối chiếu 3 cột: Loại tệp - Các đuôi mở rộng thường gặp - Phần mềm mở mặc định.",
            "Chuẩn bị trước Bài 3: Quản lí dữ liệu trong máy tính (Cây thư mục, tệp tin và các thao tác quản lý dữ liệu)."
        ],
        page_num=12
    )

    # Output path
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-07")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "bai-02-phan-mem-may-tinh.pptx")
    engine.save(out_file)
    print(f"Successfully generated: {out_file}")

if __name__ == "__main__":
    create_lop07_bai02_presentation()
