# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint 16:9 chuẩn Bài 3: Phần mềm nguồn mở và phần mềm chạy trên Internet (Tin học 11 KNTT)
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

def create_lop11_bai03_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 3",
        lesson_title="PHẦN MỀM NGUỒN MỞ VÀ PHẦN MỀM CHẠY TRÊN INTERNET",
        topic_title="CHỦ ĐỀ 1: MÁY TÍNH VÀ XÃ HỘI TRI THỨC",
        grade_name="TIN HỌC 11 (KNTT)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Phân biệt phần mềm thương mại (đóng nguồn), phần mềm tự do và phần mềm nguồn mở (OSS, FOSS).",
            "Hiểu vai trò của giấy phép nguồn mở (GNU GPL, Apache, MIT) trong việc hài hòa bản quyền và tự do sử dụng.",
            "Phân tích vai trò và mối quan hệ bổ trợ giữa phần mềm thương mại và phần mềm nguồn mở.",
            "Nắm vững bản chất phần mềm chạy trên Internet (Web App / Cloud), phân tích các ưu thế vượt trội."
        ],
        skills_list=[
            "Tìm kiếm và lựa chọn các giải pháp phần mềm nguồn mở thay thế an toàn cho phần mềm thương mại đắt tiền.",
            "Tuân thủ các điều khoản giấy phép khi kế thừa, phát triển và phân phối mã nguồn số.",
            "Khai thác thành thạo các ứng dụng cộng tác trực tuyến trên nền tảng đám mây trong học tập nhóm."
        ],
        qualities_list=[
            "Ý thức tôn trọng luật Sở hữu trí tuệ, kiên quyết bài trừ phần mềm bẻ khóa (crack) tiềm ẩn mã độc.",
            "Trách nhiệm xã hội và tinh thần chia sẻ tri thức công nghệ cùng cộng đồng."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text="Trong những ngày đầu của lịch sử máy tính, phần mềm thường được chia sẻ công khai không chỉ dưới dạng tệp mã máy (.exe) mà cả tệp mã nguồn (.c, .asm, .py). Lập trình viên khắp thế giới có thể đọc hiểu và cùng nhau nâng cấp phần mềm.",
        question_text="Theo em, việc công khai chia sẻ mã nguồn mang lại lợi ích to lớn gì cho cộng đồng phát triển công nghệ?",
        options_list=[
            "A. Người nhận có thể đọc hiểu thuật toán, học hỏi kinh nghiệm thiết kế từ chuyên gia.",
            "B. Nhanh chóng tìm kiếm và vá lỗi bảo mật nhờ sức mạnh trí tuệ của hàng triệu lập trình viên.",
            "C. Tái sử dụng các đoạn mã có sẵn để xây dựng phần mềm mới nhanh hơn, không phải 'phát minh lại bánh xe'.",
            "D. Tất cả các phương án trên đều là lợi ích to lớn của việc chia sẻ mã nguồn."
        ],
        page_num=3
    )

    # 4. Slide Phân loại phần mềm theo cách chuyển giao
    engine.add_content_comparison_slide(
        title="1. PHÂN LOẠI PHẦN MỀM THEO CÁCH CHUYỂN GIAO SỬ DỤNG",
        left_title="PHẦN MỀM THƯƠNG MẠI (COMMERCIAL)",
        left_points=[
            "Mục đích: Viết ra để bán thu lợi nhuận hoặc khai thác kinh doanh.",
            "Hình thức: Hầu hết là nguồn đóng (Closed Source), phân phối dưới dạng mã máy nhị phân (.exe, .dll).",
            "Bảo vệ bản quyền: Ngăn chặn người dùng đọc mã nguồn, chống sao chép trái phép và chống sửa đổi.",
            "Phân loại nhỏ: Phần mềm 'đóng gói' (MS Office, Photoshop) và phần mềm 'đặt hàng' riêng cho doanh nghiệp."
        ],
        right_title="PHẦN MỀM TỰ DO & NGUỒN MỞ (FOSS)",
        right_points=[
            "Phần mềm tự do (Free Software): Tự do sử dụng không mất phí, có thể ở dạng mã máy (Acrobat Reader).",
            "Phần mềm nguồn mở (OSS): Cung cấp cả mã nguồn (Source Code), cho phép người dùng tự sửa đổi và cải tiến.",
            "FOSS (Free & Open Source): Vừa tự do vừa mở mã, bảo đảm quyền tự chủ tuyệt đối cho người dùng.",
            "Ví dụ nổi tiếng: Hệ điều hành Linux (Ubuntu), Android, LibreOffice, GIMP, Blender, Python, MySQL."
        ],
        page_num=4
    )

    # 5. Slide Giấy phép nguồn mở GNU GPL & Apache
    engine.add_content_comparison_slide(
        title="2. GIẤY PHÉP NGUỒN MỞ (OPEN SOURCE LICENSE)",
        left_title="VAI TRÒ & NGUYÊN TẮC GIẤY PHÉP",
        left_points=[
            "Mâu thuẫn: Tác giả muốn chia sẻ nhưng sợ bị kẻ xấu tư nhân hóa thành sản phẩm đóng mã để trục lợi.",
            "Giải pháp: Sử dụng Giấy phép (License) để quy định rõ quyền hạn và trách nhiệm của người sử dụng.",
            "Bản quyền (Copyright): Vẫn thuộc về tác giả gốc; người dùng không cần phải xin phép riêng lẻ trước khi dùng.",
            "Miễn trừ bảo hành: Tác giả gốc không chịu trách nhiệm pháp lí về các thiệt hại phát sinh khi sử dụng."
        ],
        right_title="GNU GPL v3 vs APACHE / MIT",
        right_points=[
            "Giấy phép GNU GPL (General Public License 3.0): Phổ biến nhất; BẮT BUỘC kế thừa tính mở (Copyleft).",
            "Điều kiện GNU GPL: Nếu sửa đổi và phân phối lại, BẮT BUỘC phải mở mã nguồn phần sửa và dùng giấy phép GPL.",
            "Giấy phép Apache / MIT: Linh hoạt hơn cho giới doanh nghiệp; cho phép ĐÓNG MÃ phần phát sinh mới.",
            "Ý nghĩa: Đảm bảo tính mở bền vững, ngăn ngừa tình trạng biến tài sản công nghệ chung thành sở hữu tư nhân."
        ],
        page_num=5
    )

    # 6. Slide So sánh Nguồn mở vs Thương mại
    engine.add_content_comparison_slide(
        title="3. VAI TRÒ BỔ TRỢ GIỮA NGUỒN MỞ VÀ THƯƠNG MẠI",
        left_title="PHẦN MỀM THƯƠNG MẠI",
        left_points=[
            "Chi phí: Đắt đỏ, phải mua giấy phép hoặc trả phí thuê bao định kì hàng tháng/năm.",
            "Hỗ trợ kĩ thuật: Chuyên nghiệp, bảo hành chính hãng 24/7, có cam kết SLA bồi thường sự cố.",
            "Tính minh bạch: Đóng kín, người dùng không thể kiểm soát mã độc hay cửa sau theo dõi ngầm.",
            "Khách hàng: Ngân hàng, tài chính, quân đội, cơ quan hành chính nhà nước, người dùng phổ thông."
        ],
        right_title="PHẦN MỀM NGUỒN MỞ",
        right_points=[
            "Chi phí: Bản quyền 0 đồng, tiết kiệm hàng triệu USD cho ngân sách mua sắm quốc gia.",
            "Hỗ trợ kĩ thuật: Dựa vào diễn đàn cộng đồng tự nguyện; không có bảo hành pháp lí ràng buộc.",
            "Tính minh bạch: Cực cao, mã nguồn công khai cho toàn thế giới cùng rà soát và vá lỗ hổng cực nhanh.",
            "Khách hàng: Khởi nghiệp công nghệ, giáo dục, viện nghiên cứu, hệ thống máy chủ mạng (Server)."
        ],
        page_num=6
    )

    # 7. Slide Phần mềm chạy trên Internet
    engine.add_content_comparison_slide(
        title="4. PHẦN MỀM CHẠY TRÊN INTERNET (WEB-BASED / SAAS)",
        left_title="BẢN CHẤT & ĐẶC ĐIỂM KĨ THUẬT",
        left_points=[
            "Cài đặt tập trung: Cài trên máy chủ (Web Server / Cloud) kết nối Internet toàn cầu.",
            "Truy cập qua trình duyệt: Người dùng chỉ cần mở Chrome, Edge, Safari là dùng được ngay.",
            "Không tốn dung lượng ổ đĩa: Toàn bộ mã chương trình và tệp dữ liệu được lưu trên đám mây.",
            "Cập nhật tự động: Nhà phát triển cập nhật phiên bản mới trên máy chủ, người dùng hưởng thụ ngay lập tức."
        ],
        right_title="KHẢ NĂNG CỘNG TÁC THỜI GIAN THỰC",
        right_points=[
            "Cộng tác đồng thời (Real-time collaboration): Nhiều người cùng soạn thảo 1 văn bản cùng lúc.",
            "Lịch sử phiên bản (Version History): Dễ dàng xem lại lịch sử chỉnh sửa và khôi phục khi cần.",
            "Đa nền tảng: Chạy mượt mà trên máy tính Windows, Mac, Linux, điện thoại Android, iPhone, iPad.",
            "Ví dụ tiêu biểu: Google Docs/Sheets, Canva, Figma, Office 365 Online, Zoom, Teams."
        ],
        page_num=7
    )

    # 8. Slide Tình huống thực tiễn ATM
    engine.add_content_comparison_slide(
        title="TÌNH HUỐNG THỰC TIỄN: MÁY RÚT TIỀN TỰ ĐỘNG (ATM)",
        left_title="CÂU HỎI TÌNH HUỐNG (SGK TRANG 20)",
        left_points=[
            "Cây ATM cho phép khách hàng rút tiền, kiểm tra số dư và chuyển khoản ở bất kì chi nhánh nào.",
            "Dữ liệu tài khoản của khách hàng được cập nhật liên tục về hệ thống máy chủ ngân hàng.",
            "Vậy phần mềm rút tiền tự động tại cây ATM có phải là 'phần mềm chạy trên Internet' không?",
            "Tại sao ngân hàng lại lựa chọn kiến trúc mạng như vậy?"
        ],
        right_title="ĐÁP ÁN CHUẨN CỦA TÁC GIẢ SGV",
        right_points=[
            "KHÔNG PHẢI phần mềm chạy trên Internet công cộng!",
            "ATM kết nối với máy chủ trung tâm qua mạng diện rộng riêng biệt (mạng WAN / Leased line bảo mật cao).",
            "Lí do an ninh tối mật: Mạng Internet công cộng tiềm ẩn nguy cơ tin tặc (hacker) tấn công, nghe lén gói tin.",
            "Bài học: Phân biệt rõ giữa mạng máy tính truyền thông dữ liệu và mạng Internet công cộng toàn cầu."
        ],
        page_num=8
    )

    # 9. Slide Giải pháp nguồn mở thay thế Adobe & Python
    engine.add_content_comparison_slide(
        title="GIẢI PHÁP NGUỒN MỞ THAY THẾ PHẦN MỀM THƯƠNG MẠI",
        left_title="BỘ PHẦN MỀM ĐỒ HOẠ NGUỒN MỞ",
        left_points=[
            "Inkscape: Phần mềm đồ hoạ vector mã nguồn mở chuyên nghiệp thay thế Adobe Illustrator và CorelDraw.",
            "GIMP: Biên tập và xử lí ảnh điểm (Bitmap) mạnh mẽ, thay thế Adobe Photoshop.",
            "Blender: Bộ công cụ đồ hoạ 3D, hoạt hình và kĩ xảo điện ảnh đỉnh cao, thay thế 3ds Max / Maya.",
            "OpenShot & Shotcut: Biên tập và cắt ghép video 4K miễn phí thay cho Adobe Premiere / VideoPad."
        ],
        right_title="NGÔN NGỮ PYTHON & MÃ NGUỒN MỞ",
        right_points=[
            "Python là ngôn ngữ mã nguồn mở 100%, được quản lí bởi Python Software Foundation (PSF).",
            "Mã nguồn Python hoàn toàn công khai, cho phép bất kì ai kiểm tra, đóng góp thư viện và mở rộng.",
            "Giấy phép PSF License: Cho phép tự do sử dụng trong cả các dự án thương mại đóng mã.",
            "Sức mạnh hệ sinh thái: Hàng triệu thư viện mã nguồn mở AI, Data Science (NumPy, Pandas, PyTorch)."
        ],
        page_num=9
    )

    # 10. Slide Trắc nghiệm Dạng 1
    engine.add_quiz_slide(
        quiz_type="TRẮC NGHIỆM ĐA LỰA CHỌN (SBT 3.1 & 3.3)",
        question_text="Phát biểu nào sau đây là ĐÚNG NHẤT về quy định bắt buộc của giấy phép mã nguồn mở GNU GPL?",
        options_dict={
            "A": "Người dùng phải xin phép tác giả gốc trước khi tải về cài đặt và sử dụng.",
            "B": "Sản phẩm sửa đổi phân phối lại bắt buộc phải công bố mã nguồn và dùng giấy phép GNU GPL.",
            "C": "Người dùng có quyền đóng mã sản phẩm sửa đổi để bán độc quyền thương mại.",
            "D": "Tác giả gốc phải cam kết bảo hành và bồi thường thiệt hại nếu phần mềm có lỗi phát sinh."
        },
        correct_key="B",
        explanation="Giấy phép GNU GPL quy định tính kế thừa bắt buộc (Copyleft): Mọi sản phẩm sửa đổi phân phối lại phải công bố mã nguồn và giữ nguyên giấy phép GPL.",
        page_num=10
    )

    # 11. Slide Trắc nghiệm Dạng 1 câu 2 (hoặc SBT 3.7)
    engine.add_quiz_slide(
        quiz_type="TRẮC NGHIỆM VẬN DỤNG (SBT 3.7)",
        question_text="Phát biểu nào sau đây KHÔNG PHẢI là ưu điểm của phần mềm chạy trên Internet?",
        options_dict={
            "A": "Sử dụng được ở mọi lúc, mọi nơi trên nhiều loại thiết bị khác nhau.",
            "B": "Hoạt động hoàn toàn độc lập, không phụ thuộc vào kết nối mạng Internet.",
            "C": "Tiết kiệm tối đa dung lượng bộ nhớ và không gian lưu trữ đĩa cứng.",
            "D": "Hỗ trợ nhiều người dùng cùng tham gia cộng tác đồng thời trên một tài liệu."
        },
        correct_key="B",
        explanation="Phần mềm chạy trên Internet bắt buộc phải có kết nối mạng ổn định; nếu mất mạng thì không thể tải hoặc đồng bộ dữ liệu về đám mây.",
        page_num=11
    )

    # 12. Slide Bài tập SBT về nhà
    engine.add_sbt_homework_slide(
        sbt_page_info="SBT Tin học 11 KNTT - Trang 10",
        exercise_items=[
            "Bài 3.1 & 3.3: Bản chất phần mềm nguồn mở và điều kiện ràng buộc của GNU GPL.",
            "Bài 3.2: Khái niệm giấy phép phần mềm (License) và 4 lí do bắt buộc tuân thủ.",
            "Bài 3.4: Bảng so sánh 4 tiêu chí giữa phần mềm thương mại và phần mềm nguồn mở.",
            "Bài 3.5 & 3.6: Phần mềm trên nền Web (SaaS) và 5 ứng dụng cộng tác học tập.",
            "Bài 3.7: Phân tích các ưu nhược điểm kỹ thuật của phần mềm đám mây.",
            "Bài 3.8: Đề xuất 3 phần mềm chỉnh sửa video nguồn mở miễn phí thay thế VideoPad."
        ],
        answer_hint_info=[
            "Toàn bộ lời giải chi tiết tác giả SGV đã tích hợp trên VietTeach Web.",
            "Truy cập: lessons/lop-11/bai-03-phan-mem-nguon-mo-va-phan-mem-chay-tren-internet.html.",
            "Nhấn nút 'Xem lời giải' tại Mục 8 để đối chiếu kết quả làm bài tập.",
            "Thực hành Sandbox: Mô phỏng kiểm tra giấy phép GNU GPL và soạn thảo cộng tác."
        ],
        page_num=12
    )

    # Lưu bài trình chiếu ra file pptx
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-11")
    os.makedirs(output_dir, exist_ok=True)
    pptx_file = os.path.join(output_dir, "bai-03-phan-mem-nguon-mo-va-phan-mem-chay-tren-internet.pptx")
    
    engine.save(pptx_file)
    print(f"[OK] Đã tạo thành công Bài giảng PowerPoint PPTX chuẩn thương hiệu VietTeach tại: {pptx_file}")

if __name__ == "__main__":
    create_lop11_bai03_presentation()
