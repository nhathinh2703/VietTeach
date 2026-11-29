# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint 16:9 chuẩn Bài 1: Hệ điều hành (Tin học 11 KNTT)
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

def create_lop11_bai01_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 1",
        lesson_title="HỆ ĐIỀU HÀNH",
        topic_title="CHỦ ĐỀ 1: MÁY TÍNH VÀ XÃ HỘI TRI THỨC",
        grade_name="TIN HỌC 11 (KNTT)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Trình bày được sơ lược lịch sử phát triển của các hệ điều hành thông dụng cho PC (từ CLI sang GUI, Plug & Play, Windows, Linux).",
            "Chỉ ra được một số đặc điểm cơ bản và đặc thù của hệ điều hành dành cho thiết bị di động (cảm ứng, cảm biến, năng lượng, kết nối).",
            "Trình bày khái quát mối quan hệ giữa ba thành phần: phần cứng, hệ điều hành và phần mềm ứng dụng trong toàn hệ thống."
        ],
        skills_list=[
            "Phân tích, so sánh được ưu nhược điểm của giao diện dòng lệnh (CLI) và giao diện đồ hoạ (GUI).",
            "Nhận diện và phân biệt được cơ chế vận hành của HĐH máy tính cá nhân (PC) và HĐH thiết bị di động (Mobile).",
            "Khai thác và làm chủ các công cụ giao tiếp người dùng trên môi trường hệ điều hành hiện đại."
        ],
        qualities_list=[
            "Phát triển tư duy logic hệ thống, hiểu rõ bản chất điều phối của phần mềm hệ thống.",
            "Có ý thức tôn trọng bản quyền phần mềm và ủng hộ ứng dụng các giải pháp mã nguồn mở an toàn."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text="Khi bật nguồn máy tính, người dùng luôn phải chờ một khoảng thời gian trước khi có thể bắt đầu sử dụng. Trong khoảng thời gian chờ khởi động đó, máy tính đang làm những công việc gì?",
        question_text="Điều gì sẽ xảy ra nếu một chiếc máy tính không được cài đặt bất kì hệ điều hành nào?",
        options_list=[
            "A. Máy tính vẫn mở được Word, Excel bình thường vì chúng là các phần mềm độc lập.",
            "B. Máy tính chỉ kiểm tra phần cứng rồi dừng lại, không thể nạp hay chạy bất kì phần mềm ứng dụng nào.",
            "C. Màn hình tự động kết nối Internet và tự tìm kiếm hệ điều hành trên mạng đám mây.",
            "D. Người dùng vẫn thao tác được bằng chuột nhưng không gõ được chữ từ bàn phím."
        ],
        page_num=3
    )

    # 4. Slide 5 Nhóm Chức năng Hệ điều hành
    engine.add_content_comparison_slide(
        title="1. LỊCH SỬ PHÁT TRIỂN HỆ ĐIỀU HÀNH MÁY TÍNH CÁ NHÂN",
        left_title="5 NHÓM CHỨC NĂNG CỦA HỆ ĐIỀU HÀNH",
        left_points=[
            "1. Quản lí thiết bị: Kiểm soát và điều phối toàn bộ phần cứng (CPU, bộ nhớ RAM, thiết bị vào/ra, card đồ hoạ).",
            "2. Quản lí lưu trữ dữ liệu: Tổ chức, quản lí cây thư mục và lưu trữ tệp tin trên bộ nhớ ngoài an toàn.",
            "3. Điều phối tài nguyên: Cung cấp môi trường chạy các chương trình ứng dụng, phân bổ thời gian CPU và dung lượng RAM.",
            "4. Cung cấp môi trường giao tiếp: Tạo cầu nối trực quan giữa người dùng với máy tính qua màn hình, bàn phím, chuột.",
            "5. Cung cấp tiện ích hệ thống: Cung cấp các công cụ tối ưu, kiểm tra đĩa, nén tệp, thiết lập mạng và bảo trì."
        ],
        right_title="BƯỚC TIẾN CƠ CHẾ PLUG & PLAY",
        right_points=[
            "Khái niệm: 'Plug and Play' (Cắm và chạy) là cơ chế tự động nhận biết thiết bị ngoại vi ngay khi kết nối vào máy tính.",
            "Thời kì đầu: Mỗi thiết bị cắm vào đều đòi hỏi người dùng phải tìm đĩa cài driver và thiết lập thông số thủ công rất phức tạp.",
            "Bước đột phá: Hệ điều hành tự động quét, nhận dạng phần cứng và tự nạp trình điều khiển (driver) tương ứng trong vài giây.",
            "Ý nghĩa: Giúp người dùng phổ thông dễ dàng kết nối chuột, bàn phím, máy in, ổ cứng rời mà không cần am hiểu kĩ thuật sâu."
        ],
        page_num=4
    )

    # 5. Slide So sánh CLI vs GUI
    engine.add_content_comparison_slide(
        title="1. BƯỚC TIẾN GIAO DIỆN: TỪ DÒNG LỆNH (CLI) ĐẾN ĐỒ HOẠ (GUI)",
        left_title="GIAO DIỆN DÒNG LỆNH (CLI - COMMAND LINE)",
        left_points=[
            "Đại diện tiêu biểu: MS-DOS (Microsoft), UNIX Terminal.",
            "Cách thức tương tác: Người dùng phải gõ chính xác từng câu lệnh bằng bàn phím (ví dụ: dir, copy, erase C:\\dulieu\\danhsach.txt).",
            "Màn hình hiển thị: Màn hình đen chữ trắng đơn điệu, không có hình ảnh trực quan.",
            "Độ khó: Đòi hỏi người dùng phải ghi nhớ cú pháp lệnh, chỉ cần gõ sai một dấu cách hay kí tự là lệnh thất bại.",
            "Hạn chế: Đơn nhiệm (chỉ chạy một công việc tại một thời điểm), thao tác chậm và khó tiếp cận với người dùng phổ thông."
        ],
        right_title="GIAO DIỆN ĐỒ HOẠ (GUI - GRAPHICAL UI)",
        right_points=[
            "Đại diện tiêu biểu: Apple macOS, Microsoft Windows, Ubuntu Desktop.",
            "Thành phần cơ bản: Cửa sổ (Window), Biểu tượng (Icon), Thực đơn (Menu), Con trỏ chuột (Pointer).",
            "Cách thức tương tác: Bấm chuột, kéo thả, chạm lướt và hỗ trợ điều khiển bằng giọng nói trực quan.",
            "Ưu điểm vượt trội: Thân thiện, dễ học, dễ nhớ, người dùng không cần biết câu lệnh vẫn khai thác tốt máy tính.",
            "Đa nhiệm mạnh mẽ: Hiển thị đồng thời nhiều cửa sổ ứng dụng song song, nâng cao hiệu suất làm việc."
        ],
        page_num=5
    )

    # 6. Slide Các Hệ điều hành PC thông dụng
    engine.add_content_comparison_slide(
        title="1. CÁC HỆ ĐIỀU HÀNH MÁY TÍNH CÁ NHÂN PHỔ BIẾN",
        left_title="HỆ ĐIỀU HÀNH WINDOWS & MACOS",
        left_points=[
            "Microsoft Windows: Phát hành lần đầu năm 1985; mốc son Windows 95 tích hợp sâu GUI, Start menu, Taskbar; Windows XP (2001); Windows 10 và 11 hiện đại.",
            "Vị thế Windows: Thống trị thị trường PC toàn cầu, tương thích với hàng triệu phần mềm và thiết bị phần cứng đa dạng.",
            "Apple macOS: Hệ điều hành độc quyền cho dòng máy tính Mac (MacBook, iMac); nổi tiếng với giao diện đồ hoạ mượt mà, đồng bộ hoàn hảo trong hệ sinh thái Apple.",
            "Tính thương mại: Cả Windows và macOS đều là phần mềm mã nguồn đóng, được phát triển và cấp phép thương mại bởi các tập đoàn lớn."
        ],
        right_title="HỆ ĐIỀU HÀNH NGUỒN MỞ LINUX",
        right_points=[
            "Nguồn gốc lịch sử: Phát triển dựa trên nền tảng triết lí của hệ điều hành UNIX (1969); Linus Torvalds khởi xướng viết nhân Linux năm 1991.",
            "Mã nguồn mở (Open Source): Công bố phiên bản Linux 1.0 năm 1994 dưới giấy phép GPL, cho phép cộng đồng toàn cầu tự do nghiên cứu, sửa đổi và phân phối.",
            "Các bản phân phối (Distros): Red Hat, SUSE, Ubuntu, Debian, Linux Mint...",
            "Ứng dụng đa dạng: Không chỉ dùng cho PC mà còn chiếm ưu thế áp đảo trên máy chủ (server), siêu máy tính, và các thiết bị nhúng (Smart TV, ô tô tự lái)."
        ],
        page_num=6
    )

    # 7. Slide Hệ điều hành cho thiết bị di động
    engine.add_content_comparison_slide(
        title="2. HỆ ĐIỀU HÀNH CHO THIẾT BỊ DI ĐỘNG (MOBILE OS)",
        left_title="ĐẶC THÙ THIẾT BỊ DI ĐỘNG",
        left_points=[
            "Bản chất: Điện thoại thông minh và máy tính bảng thực chất là máy tính cá nhân thu nhỏ, di chuyển liên tục theo người dùng.",
            "Giao diện chạm vuốt: Tối ưu cho màn hình cảm ứng đa điểm, bàn phím ảo, nhận diện cử chỉ ngón tay và khuôn mặt.",
            "Tiết kiệm năng lượng: Kiến trúc quản lí điện năng cực kì nghiêm ngặt để tối ưu hoá thời lượng pin cả ngày.",
            "Kết nối không dây thường trực: Luôn duy trì liên lạc qua mạng 4G, 5G, Wi-Fi, Bluetooth, NFC và định vị vệ tinh GPS.",
            "Cảm biến phong phú: Cảm biến gia tốc, con quay hồi chuyển, la bàn số, cảm biến ánh sáng và camera AI tích hợp."
        ],
        right_title="HAI HỆ ĐIỀU HÀNH DI ĐỘNG HÀNG ĐẦU",
        right_points=[
            "Google Android: Phát triển trên lõi nhân Linux; là hệ điều hành mã nguồn mở phổ biến nhất thế giới, được nhiều hãng smartphone tin dùng (Samsung, Xiaomi, Oppo...).",
            "Apple iOS: Hệ điều hành độc quyền của Apple dành riêng cho iPhone và iPad; tối ưu hoá phần cứng - phần mềm xuất sắc, độ mượt mà và bảo mật rất cao.",
            "Kho ứng dụng số (Store): Google Play Store và Apple App Store cung cấp hàng triệu ứng dụng đa dạng mọi lĩnh vực.",
            "Đóng góp xã hội: Thúc đẩy tiến trình số hoá toàn cầu, mang các tiện ích số đến từng công dân mọi lúc mọi nơi."
        ],
        page_num=7
    )

    # 8. Slide Mối quan hệ Phần cứng - HĐH - Ứng dụng
    engine.add_content_comparison_slide(
        title="3. QUAN HỆ GIỮA PHẦN CỨNG, HĐH VÀ PHẦN MỀM ỨNG DỤNG",
        left_title="KIẾN TRÚC PHÂN TẦNG HỆ THỐNG (HÌNH 1.4 SGK)",
        left_points=[
            "Tầng 1 - Người dùng (User): Tương tác trực tiếp với các phần mềm ứng dụng để giải quyết nhu cầu học tập, làm việc, giải trí.",
            "Tầng 2 - Phần mềm ứng dụng (Application): Soạn thảo văn bản, bảng tính, trình duyệt web, trò chơi... gửi yêu cầu dịch vụ (System Call) xuống HĐH.",
            "Tầng 3 - Hệ điều hành (Operating System): Nền tảng trung gian tiếp nhận yêu cầu, phân bổ tài nguyên và điều khiển phần cứng.",
            "Tầng 4 - Phần cứng (Hardware): Các linh kiện vật lí thực thi phép toán (CPU, RAM, ổ đĩa, bàn phím, màn hình)."
        ],
        right_title="VÌ SAO MÁY TÍNH CẦN HỆ ĐIỀU HÀNH?",
        right_points=[
            "Thiết bị chuyên dụng (Lò vi sóng, máy giặt): Chỉ làm một việc cố định, chương trình ghi chết trong ROM, chạy thẳng trên phần cứng không cần HĐH.",
            "Thiết bị đa năng (Máy tính cá nhân, smartphone): Người dùng liên tục cài đặt, chạy và gỡ bỏ hàng nghìn phần mềm khác nhau.",
            "Bảo đảm an toàn: Nếu không có HĐH trung gian, các phần mềm sẽ tranh chấp vùng nhớ, ghi đè dữ liệu lên nhau gây sụp đổ hệ thống.",
            "Kết luận SGK: Hệ điều hành là môi trường để phần mềm ứng dụng khai thác hiệu quả tài nguyên phần cứng."
        ],
        page_num=8
    )

    # 9. Slide Các tính năng nâng cao của HĐH hiện đại
    engine.add_content_comparison_slide(
        title="MỞ RỘNG: 5 TÍNH NĂNG THEN CHỐT CỦA HĐH HIỆN ĐẠI",
        left_title="ĐA CHƯƠNG, PHÂN CHIA THỜI GIAN & ĐA NHIỆM",
        left_points=[
            "1. Đa chương trình (Multi-program): Nạp đồng thời nhiều chương trình vào bộ nhớ; khi một chương trình chờ I/O, CPU tự động chuyển sang xử lí chương trình khác.",
            "2. Phân chia thời gian (Time-sharing): CPU chia thời gian làm việc thành các lát cắt siêu ngắn (vài mili-giây) luân phiên phục vụ từng tiến trình.",
            "3. Đa nhiệm (Multi-tasking): Người dùng có thể vừa soạn thảo văn bản Word, vừa nghe nhạc trực tuyến, vừa tải tài liệu trên mạng cùng một lúc mà không bị gián đoạn."
        ],
        right_title="ĐA NGƯỜI DÙNG & BỘ NHỚ ẢO",
        right_points=[
            "4. Đa người dùng (Multi-user): Cho phép nhiều người dùng đăng nhập đồng thời từ xa và cùng chia sẻ khai thác tài nguyên máy tính chủ (tiêu biểu như Linux, Windows Server).",
            "5. Bộ nhớ ảo (Virtual Memory): Kĩ thuật dùng một phần dung lượng ổ đĩa cứng làm vùng nhớ đệm tạm thời hỗ trợ cho RAM.",
            "Ý nghĩa bộ nhớ ảo: Cho phép nạp và chạy những ứng dụng đồ hoạ hoặc tệp dữ liệu khổng lồ vượt quá dung lượng vật lí của thanh RAM."
        ],
        page_num=9
    )

    # 10. Slide Luyện tập củng cố
    engine.add_content_comparison_slide(
        title="4. HOẠT ĐỘNG LUYỆN TẬP: TRẮC NGHIỆM KHÁCH QUAN",
        left_title="BÀI TẬP PHÂN BIỆT CHỨC NĂNG (SBT 1.2 & 1.3)",
        left_points=[
            "Câu hỏi: Công việc nào sau đây KHÔNG phải là chức năng của hệ điều hành?",
            "A. Quản lí tệp và thư mục.",
            "B. Diệt virus.",
            "C. Soạn thảo văn bản.",
            "D. Duyệt web.",
            "Đáp án đúng: B, C, D đều là phần mềm ứng dụng (Application Software). HĐH chỉ cung cấp nền tảng để chạy các ứng dụng đó chứ không trực tiếp thực hiện."
        ],
        right_title="BÀI TẬP BẢN CHẤT HỆ THỐNG (SBT 1.4)",
        right_points=[
            "Phát biểu đúng: 'Hệ điều hành là phần mềm quản lí máy tính để thực hiện một cách có hiệu quả các phần mềm ứng dụng'.",
            "Phân tích phương án sai:",
            "- Sai lầm 1: Cho rằng mọi thiết bị điều khiển bằng chương trình đều có HĐH (Lò vi sóng chỉ dùng vi điều khiển nhúng ROM).",
            "- Sai lầm 2: Cho rằng người dùng có thể tắt dừng HĐH khi máy đang hoạt động (HĐH phải chạy liên tục cho đến khi tắt máy)."
        ],
        page_num=10
    )

    # 11. Slide Hướng dẫn bài tập về nhà
    engine.add_sbt_homework_slide(
        sbt_page_info="SBT Tin học 11 (Trang 5 – 7, Đáp án Trang 40 – 42) & SGK Trang 9",
        exercise_items=[
            "Bài 1.1 (SBT Trang 5): Quá trình khởi động máy tính, kiểm tra POST và nạp HĐH từ ổ đĩa vào RAM.",
            "Bài 1.2 & 1.3 (SBT Trang 6): Phân biệt chức năng HĐH (diệt virus, duyệt web, soạn thảo văn bản là phần mềm ứng dụng).",
            "Bài 1.4 (SBT Trang 6): Bản chất HĐH là phần mềm quản lí máy tính để thực hiện hiệu quả các phần mềm ứng dụng.",
            "Bài 1.5 (SBT Trang 6): So sánh đặc điểm HĐH máy tính cá nhân (thân thiện, GUI) và HĐH di động (cảm ứng, pin, mạng).",
            "Bài 1.6 (SBT Trang 6): Chức năng giao tiếp người dùng trên Windows (File Explorer, Settings, Control Panel).",
            "Bài 1.7 (SBT Trang 6): Khảo sát hệ điều hành trên ti vi thông minh (Android TV, webOS, Tizen).",
            "Bài 1.8* (SBT Trang 6): 5 tính năng hiện đại: Multi-program, Time-sharing, Multi-task, Multi-user, Virtual Memory.",
            "Luyện tập 1, 2 (SGK Trang 9): Tính thân thiện của HĐH và môi trường giao tiếp trên Windows.",
            "Vận dụng 1, 2 (SGK Trang 9): Thiết bị gia dụng có HĐH và nguồn gốc lịch sử UNIX -> LINUX."
        ],
        answer_hint_info=[
            "Đáp án và hướng dẫn giải chi tiết có đầy đủ trong tài liệu Word CV 5512 và nền tảng Web VietTeach.",
            "Trải nghiệm phòng thực hành ảo trên Web VietTeach: Mô phỏng kiến trúc 3 tầng và chuyển đổi CLI vs GUI.",
            "Thực hành tại nhà: Khảo sát chiếc smartphone của em hoặc Smart TV gia đình để xác định phiên bản HĐH đang chạy."
        ],
        page_num=11
    )

    # 12. Slide Tổng kết
    engine.add_summary_slide(
        key_points=[
            "Hệ điều hành là phần mềm hệ thống cốt lõi quản lí thiết bị, lưu trữ dữ liệu, điều phối tài nguyên và tạo môi trường giao tiếp.",
            "Hệ điều hành PC phát triển theo hướng ngày càng thân thiện, từ dòng lệnh (CLI) sang đồ hoạ (GUI), tích hợp Plug & Play.",
            "Hệ điều hành di động chú trọng tối ưu cảm ứng, tiết kiệm năng lượng, đa dạng cảm biến và duy trì kết nối mạng không dây thường trực.",
            "Hệ điều hành là môi trường trung gian không thể thiếu giúp các phần mềm ứng dụng khai thác an toàn tài nguyên phần cứng."
        ],
        self_study_tasks=[
            "Nắm vững 5 nhóm chức năng của HĐH và sơ đồ mối quan hệ 3 tầng kiến trúc.",
            "Hoàn thành các bài tập 1.1 đến 1.8 trong Sách bài tập Tin học 11 vào vở bài tập.",
            "Chuẩn bị bài học tiếp theo: Bài 2: Thực hành sử dụng hệ điều hành (Chủ đề 1)."
        ],
        page_num=12
    )

    # Lưu bài trình chiếu
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-11")
    os.makedirs(output_dir, exist_ok=True)
    pptx_file = os.path.join(output_dir, "bai-01-he-dieu-hanh.pptx")
    
    engine.save(pptx_file)
    print(f"[OK] Đã tạo thành công Bài giảng PPTX tại: {pptx_file}")

if __name__ == "__main__":
    create_lop11_bai01_presentation()
