# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 8: Mạng máy tính trong cuộc sống hiện đại (Tin học 10 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_bai08_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 8",
        lesson_title="MẠNG MÁY TÍNH TRONG CUỘC SỐNG HIỆN ĐẠI",
        topic_title="CHỦ ĐỀ 2: MẠNG MÁY TÍNH VÀ INTERNET"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Phân biệt được mạng cục bộ (LAN) và mạng diện rộng (WAN) về quy mô địa lý, phương thức kết nối và quyền sở hữu.",
            "Hiểu rõ bản chất của Internet: mạng diện rộng toàn cầu không có chủ sở hữu duy nhất, liên kết tự nguyện qua các nhà cung cấp dịch vụ Internet (ISP).",
            "Nắm vững khái niệm, ưu điểm và các mô hình dịch vụ cơ bản của Điện toán đám mây (Cloud Computing - SaaS, PaaS, IaaS).",
            "Hiểu khái niệm Internet vạn vật (IoT): mạng kết nối các thiết bị thông minh có khả năng thu thập, xử lý và truyền dữ liệu tự động."
        ],
        skills_list=[
            "Nhận diện và phân loại chính xác các dịch vụ đám mây quen thuộc trong đời sống (Web-mail, Google Drive, Zalo/Messenger, Grab, Shopee).",
            "Phân tích được hoạt động của các hệ thống IoT điển hình: IP Camera thông minh, Smart Home, hệ thống cảnh báo sớm thiên tai và y tế số."
        ],
        qualities_list=[
            "Ý thức bảo vệ dữ liệu cá nhân khi sử dụng dịch vụ lưu trữ đám mây và kết nối mạng công cộng.",
            "Tinh thần chủ động tiếp cận các xu hướng công nghệ số hiện đại để nâng cao hiệu quả học tập."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text="Mỗi sáng thức dậy, điện thoại reo chuông, mở ứng dụng xem dự báo thời tiết trực tuyến, nhắn tin nhóm Zalo học tập, và camera cổng tự gửi thông báo có người giao hàng đến smartphone của bố mẹ.",
        question_text="Theo em, những hoạt động quen thuộc hằng ngày trên đang vận hành dựa trên những công nghệ mạng và dịch vụ số cốt lõi nào?",
        options_list=[
            "A. Chỉ sử dụng sóng phát thanh radio và mạng tin nhắn SMS viễn thông cũ.",
            "B. Mạng cục bộ (LAN Wi-Fi), Mạng diện rộng (Internet WAN), Điện toán đám mây (Cloud) và Thiết bị thông minh (IoT).",
            "C. Toàn bộ dữ liệu chỉ lưu trữ cục bộ trong bộ nhớ một chiếc máy tính để bàn tại nhà.",
            "D. Chỉ cần kết nối dây cáp trực tiếp giữa từng điện thoại thông minh với nhau."
        ],
        page_num=3
    )

    # 4. Slide So sánh LAN vs WAN
    engine.add_content_comparison_slide(
        title="SO SÁNH MẠNG CỤC BỘ (LAN) VÀ MẠNG DIỆN RỘNG (WAN)",
        left_title="MẠNG CỤC BỘ (LAN - Local Area Network)",
        left_points=[
            "Quy mô địa lý: Nhỏ hẹp, giới hạn trong một phòng, một tầng, một tòa nhà hay khuôn viên trường học.",
            "Phương thức kết nối: Cáp mạng xoắn (UTP), cáp quang nội bộ hoặc sóng không dây (WLAN / Wi-Fi).",
            "Quyền sở hữu: Thuộc quyền quản lý của một tổ chức, cá nhân, trường học hoặc doanh nghiệp cụ thể.",
            "Đặc điểm kỹ thuật: Băng thông cao, tốc độ truyền dẫn rất nhanh (100 Mbps - 10 Gbps), độ trễ thấp, dễ kiểm soát bảo mật."
        ],
        right_title="MẠNG DIỆN RỘNG (WAN - Wide Area Network)",
        right_points=[
            "Quy mô địa lý: Rộng lớn, kết nối xuyên quận huyện, thành phố, quốc gia hoặc phạm vi toàn cầu.",
            "Phương thức kết nối: Hình thành từ nhiều mạng LAN hoặc máy tính riêng lẻ qua đường truyền viễn thông trung gian.",
            "Quyền sở hữu: Không thuộc sở hữu của một cá nhân đơn lẻ; chia sẻ hạ tầng của nhiều nhà viễn thông.",
            "Đặc điểm kỹ thuật: Tốc độ và độ ổn định phụ thuộc vào hệ thống trạm trung gian, độ trễ thường cao hơn LAN."
        ],
        page_num=4
    )

    # 5. Slide Internet & Quy chế Quản trị Mạng Toàn Cầu
    engine.add_content_comparison_slide(
        title="BẢN CHẤT INTERNET VÀ CƠ CHẾ KẾT NỐI TOÀN CẦU",
        left_title="BẢN CHẤT MẠNG TOÀN CẦU",
        left_points=[
            "Internet là một mạng diện rộng (WAN) có quy mô toàn cầu lớn nhất hiện nay.",
            "Không có quốc gia, chính phủ hay cá nhân duy nhất nào sở hữu hay làm chủ Internet.",
            "Mỗi mạng thành viên tham gia tự nguyện, tuân thủ các chuẩn giao thức mở (TCP/IP).",
            "Hạ tầng liên kết khổng lồ qua hệ thống cáp quang biển, vệ tinh và các trạm trung chuyển (IXP)."
        ],
        right_title="CƠ CHẾ ĐIỀU PHỐI & KẾT NỐI",
        right_points=[
            "Tổ chức điều phối kỹ thuật & chính sách: ICANN (quản lý tên miền/IP), IETF (chuẩn giao thức).",
            "Nhà cung cấp dịch vụ Internet (ISP): Viettel, VNPT, FPT... cấp đường truyền và địa chỉ IP.",
            "Người dùng (tổ chức, cá nhân) kết nối vào Internet thông qua thuê bao dịch vụ với nhà mạng ISP.",
            "Mạng có tính mở và khả năng thích ứng cao: dữ liệu tự động tìm đường đi tối ưu qua nhiều nút mạng."
        ],
        page_num=5
    )

    # 6. Slide Điện toán đám mây (Cloud Computing)
    cloud_ascii = (
        "┌─────────────────────────────────────────────────────────────┐\n"
        "│             DỊCH VỤ ĐIỆN TOÁN ĐÁM MÂY (CLOUD)               │\n"
        "├─────────────────────────────────────────────────────────────┤\n"
        "│ • SaaS (Phần mềm dịch vụ): Gmail, Drive, Office 365, Canva  │\n"
        "│ • PaaS (Nền tảng dịch vụ): Firebase, App Engine, Heroku     │\n"
        "│ • IaaS (Hạ tầng dịch vụ): Máy chủ ảo (VPS), Cloud Storage   │\n"
        "└─────────────────────────────────────────────────────────────┘\n"
        "        ▲                       ▲                      ▲       \n"
        "        │ Internet              │ Internet             │ Internet\n"
        "   [ Smartphone ]          [ Laptop / PC ]         [ Tablet ]  "
    )
    engine.add_code_terminal_slide(
        title="ĐIỆN TOÁN ĐÁM MÂY: MÔ HÌNH THUÊ BAO DỊCH VỤ TIỆN ÍCH",
        code_snippet=cloud_ascii,
        explanation_list=[
            "Khái niệm: Cung cấp tài nguyên máy tính (phần mềm, lưu trữ, năng lực tính toán) qua Internet dưới dạng thuê bao dịch vụ.",
            "Ưu điểm vượt trội: Truy cập từ mọi nơi có kết nối mạng, dữ liệu tự đồng bộ, tiết kiệm chi phí đầu tư phần cứng.",
            "Tính chuyên nghiệp: Được vận hành, bảo mật và sao lưu định kỳ bởi các tập đoàn công nghệ hàng đầu thế giới.",
            "Đa dạng mô hình: Từ dịch vụ miễn phí (Freemium như Gmail, Drive) đến dịch vụ tính phí linh hoạt theo dung lượng sử dụng."
        ],
        output_text="Lợi ích: Giảm 70% chi phí phần cứng • Khả năng mở rộng tức thì • Bảo mật cao cấp",
        page_num=6
    )

    # 7. Slide Internet vạn vật (IoT) & IP Camera Thông Minh
    iot_ascii = (
        "┌───────────────┐     Tín hiệu hình ảnh     ┌─────────────────┐\n"
        "│   CẢM BIẾN    │ ────────────────────────► │  BỘ XỬ LÝ AI    │\n"
        "│ (Camera Lens) │                           │  (Phân tích ảnh)│\n"
        "└───────────────┘                           └────────┬────────┘\n"
        "                                                     │ Phát hiện chuyển động\n"
        "                                                     ▼\n"
        "┌─────────────────────────────────────────────────────────────┐\n"
        "│ • Ghi clip ngắn vào thẻ nhớ / Cloud (Tiết kiệm bộ nhớ)      │\n"
        "│ • Bắn thông báo cảnh báo đẩy về điện thoại chủ nhà (Online) │\n"
        "└─────────────────────────────────────────────────────────────┘"
    )
    engine.add_code_terminal_slide(
        title="INTERNET VẠN VẬT (IoT) & KIẾN TRÚC IP CAMERA THÔNG MINH",
        code_snippet=iot_ascii,
        explanation_list=[
            "Khái niệm IoT: Mạng kết nối máy tính và các thiết bị thông minh nhằm tự động thu thập và xử lý dữ liệu diện rộng.",
            "IP Camera là thiết bị IoT: Tích hợp vi xử lý phân tích hình ảnh, giao tiếp trực tiếp qua giao thức Internet (IP).",
            "Cơ chế tiết kiệm: Chỉ ghi video khi phát hiện khung cảnh chuyển động có nghĩa, tự xoá clip cũ nhất khi thẻ nhớ đầy.",
            "Điều khiển thời gian thực: Cho phép quan sát, đàm thoại 2 chiều và nhận cảnh báo xâm nhập từ xa qua ứng dụng di động."
        ],
        output_text="Ứng dụng mở rộng: Nhà thông minh (Smart Home), Xe tự lái, Cảnh báo sóng thần, Y tế số",
        page_num=7
    )

    # 8. Slide So sánh Camera Truyền Thống vs IP Camera Thông Minh (SBT 8.7)
    engine.add_content_comparison_slide(
        title="BƯỚC NHẢY CÔNG NGHỆ: CAMERA TRUYỀN THỐNG VS IP CAMERA IoT",
        left_title="CAMERA AN NINH TRUYỀN THỐNG (ANALOG)",
        left_points=[
            "Cơ chế ghi hình: Ghi hình liên tục 24/7 vào ổ cứng máy tính tại chỗ, dung lượng lưu trữ cạn kiệt rất nhanh.",
            "Phần cứng bắt buộc: Phải trang bị máy tính để bàn hoặc đầu ghi DVR chuyên dụng cồng kềnh tại hiện trường.",
            "Hạ tầng kết nối: Bắt buộc đi hệ thống dây cáp đồng trục phức tạp, khó thay đổi vị trí lắp đặt.",
            "Khả năng thông minh: Hoàn toàn thụ động, không phân biệt được cảnh tĩnh hay cảnh động; xem lại tốn nhiều thời gian."
        ],
        right_title="IP CAMERA THÔNG MINH (THIẾT BỊ IoT)",
        right_points=[
            "Cơ chế ghi hình: Tự phân tích hình ảnh, chỉ kích hoạt lưu video khi có cảnh động, giảm 80% tải lưu trữ.",
            "Phần cứng tối giản: Hoạt động độc lập, lưu trữ trực tiếp trên thẻ nhớ MicroSD nhỏ gọn hoặc đồng bộ đám mây.",
            "Hạ tầng kết nối: Kết nối mạng không dây Wi-Fi linh hoạt, cắm nguồn là hoạt động.",
            "Khả năng thông minh: Bắn cảnh báo tức thì về smartphone, hỗ trợ AI nhận diện người lạ và theo dõi chuyển động."
        ],
        page_num=8
    )

    # 9. Slide Câu hỏi Trắc nghiệm Kiểm tra Nhận thức (SBT 8.1 - 8.3)
    engine.add_quiz_slide(
        quiz_type="Trắc nghiệm nhiều lựa chọn (GDPT 2018)",
        question_text="Phát biểu nào sau đây là CHÍNH XÁC NHẤT về bản chất của mạng LAN và mạng toàn cầu Internet?",
        options_dict={
            "A": "Mạng LAN bắt buộc các máy tính phải đặt chung trong một phòng và chỉ kết nối bằng sóng Wi-Fi.",
            "B": "Mạng LAN kết nối các máy tính trong quy mô địa lý nhỏ; Internet là mạng WAN toàn cầu không có chủ sở hữu duy nhất.",
            "C": "Internet thuộc quyền sở hữu độc quyền của Chính phủ Mỹ vì được phát triển từ dự án ARPANET.",
            "D": "Internet do Liên Hợp Quốc quản lý và trực tiếp cấp phép kết nối cho từng cá nhân trên thế giới."
        },
        correct_key="B",
        explanation="Theo SBT 8.1 và 8.3: Mạng LAN kết nối trong quy mô địa lý nhỏ (có thể có dây hoặc không dây, nhiều phòng). Internet là mạng WAN toàn cầu không có quốc gia nào làm chủ, vận hành qua các tổ chức điều phối mở (ICANN, IETF) và kết nối qua các nhà cung cấp dịch vụ Internet (ISP).",
        page_num=9
    )

    # 10. Slide Câu hỏi Trắc nghiệm Vận dụng (SBT 8.4 - 8.6)
    engine.add_quiz_slide(
        quiz_type="Trắc nghiệm nhận biết dịch vụ (GDPT 2018)",
        question_text="Dịch vụ nào dưới đây KHÔNG PHẢI là dịch vụ điện toán đám mây (Cloud Computing) chạy qua Internet?",
        options_dict={
            "A": "Hộp thư điện tử Web-mail (Gmail, Outlook Online) và ứng dụng lưu trữ Google Drive.",
            "B": "Gọi điện thoại, nhắn tin miễn phí qua các ứng dụng Zalo, Messenger, Viber.",
            "C": "Dịch vụ nhắn tin ngắn truyền thống SMS trên mạng viễn thông di động của điện thoại.",
            "D": "Nền tảng gọi xe trực tuyến và theo dõi tài xế thời gian thực như Grab, Be, Uber."
        },
        correct_key="C",
        explanation="Theo SBT 8.4 và 8.5: Nhắn tin SMS chạy trên hạ tầng mạng viễn thông tế bào (GSM/2G/3G/4G), không sử dụng phần mềm trên nền Internet hay máy chủ đám mây. Gmail, Zalo call, Grab đều là các dịch vụ đám mây (SaaS) vận hành trên máy chủ Internet.",
        page_num=10
    )

    # 11. Slide Tóm tắt & Ghi nhớ Trọng tâm
    engine.add_summary_slide(
        key_points=[
            "1. Mạng LAN có quy mô địa lý nhỏ (gia đình, phòng máy, cơ quan); Mạng diện rộng WAN kết nối các mạng LAN qua khoảng cách xa; Internet là mạng WAN toàn cầu.",
            "2. Internet không có chủ sở hữu duy nhất; hoạt động dựa trên các chuẩn giao thức mở và người dùng kết nối qua nhà mạng ISP.",
            "3. Điện toán đám mây (Cloud Computing) cho phép người dùng thuê bao phần mềm, hạ tầng và dữ liệu qua Internet từ xa.",
            "4. Internet vạn vật (IoT) là mạng lưới các thiết bị thông minh tích hợp cảm biến nhằm tự động thu thập và xử lý dữ liệu phục vụ cuộc sống."
        ],
        self_study_tasks=[
            "Quan sát và lập danh mục các thiết bị kết nối mạng tại gia đình em (Modem Wi-Fi, Smart TV, Camera, Smartphone).",
            "Phân tích vai trò của dịch vụ đám mây trong việc lưu trữ ảnh chụp gia đình trên Google Photos hoặc iCloud.",
            "Hoàn thành toàn bộ 10 bài tập trong Sách bài tập Tin học 10 (Trang 18 - 20)."
        ],
        page_num=11
    )

    # 12. Slide Bài tập Sách bài tập (SBT)
    engine.add_sbt_homework_slide(
        sbt_page_info="Sách bài tập Tin học 10 (Kết nối tri thức) - Bài 8 (Trang 18, 19, 20)",
        exercise_items=[
            "Bài 8.1 - 8.3: Nhận biết đặc điểm mạng LAN, bài toán ghép nối 2 phòng máy thành LAN/WAN, và bản chất sở hữu của Internet.",
            "Bài 8.4 - 8.5: Phân tích dịch vụ đám mây qua ví dụ Web-mail và gọi thoại miễn phí trên Zalo/Messenger/Viber.",
            "Bài 8.6 - 8.7: Bản chất của IoT và phân tích chuyên sâu sự thông minh của hệ thống IP Camera so với camera truyền thống.",
            "Bài 8.8 (*) - 8.10 (*): Khảo sát ứng dụng thực tế của IoT và mạng máy tính trong cảnh báo thiên tai, nông nghiệp thông minh, gọi xe công nghệ và phòng chống dịch bệnh."
        ],
        answer_hint_info="Xem lời giải chi tiết và phân tích sư phạm của 10 bài tập tại Mục 8 trang Web VietTeach: lessons/lop-10/bai-08-mang-may-tinh-trong-cuoc-song-hien-dai.html",
        page_num=12
    )

    output_path = r"D:\GitHub\VietTeach\lessons\lop-10\bai-08-mang-may-tinh-trong-cuoc-song-hien-dai.pptx"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    engine.save(output_path)
    print(f"[OK] Da sinh thanh cong file PowerPoint: {output_path}")

if __name__ == "__main__":
    create_bai08_presentation()
