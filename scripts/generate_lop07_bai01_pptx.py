# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 1: Thiết bị vào – ra (Tin học 7 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_lop07_bai01_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 1",
        lesson_title="THIẾT BỊ VÀO – RA",
        topic_title="CHỦ ĐỀ 1: MÁY TÍNH VÀ CỘNG ĐỒNG",
        grade_name="TIN HỌC 7 (KNTT)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Biết và nhận ra được các thiết bị vào – ra có nhiều loại, hình dạng khác nhau.",
            "Biết được chức năng của các thiết bị vào – ra trong thu nhận, lưu trữ, xử lí và truyền thông tin.",
            "Phân biệt chính xác giữa thiết bị vào, thiết bị ra, thiết bị lưu trữ và thiết bị vừa vào vừa ra.",
            "Nêu được ví dụ cụ thể về những thao tác không đúng cách sẽ gây ra lỗi cho thiết bị và hệ thống."
        ],
        skills_list=[
            "Nhận diện và ghép nối chính xác các đầu cắm với cổng kết nối tương ứng (USB, HDMI, VGA, Audio 3.5mm, LAN, Nguồn).",
            "Thực hiện thành thạo và đúng quy trình các thao tác an toàn: cấp nguồn, bật/tắt máy (Shut down), ngắt an toàn USB (Safely Remove)."
        ],
        qualities_list=[
            "Có ý thức giữ gìn, bảo vệ tài sản công cộng và vệ sinh phòng máy tính gọn gàng, khô ráo.",
            "Hình thành thói quen cẩn trọng, kỷ luật và an toàn điện khi sử dụng thiết bị số hàng ngày."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text="Khi tham gia một buổi học trực tuyến hoặc gọi video trao đổi với bạn bè, chúng ta nhìn thấy hình ảnh bạn trên màn hình, nghe tiếng bạn qua loa/tai nghe, đồng thời nói vào micro và truyền hình ảnh của mình qua camera.",
        question_text="Theo em, các bộ phận như Micro, Loa, Camera và Màn hình đóng vai trò gì trong việc trao đổi thông tin giữa con người và máy tính?",
        options_list=[
            "A. Toàn bộ các bộ phận trên chỉ dùng để lưu trữ dữ liệu lâu dài trong máy tính.",
            "B. Camera & Micro là thiết bị vào (thu nhận), còn Màn hình & Loa là thiết bị ra (xuất dữ liệu).",
            "C. Tất cả các thiết bị trên đều là bộ xử lý trung tâm (CPU) điều khiển máy tính.",
            "D. Không có thiết bị nào truyền dữ liệu, âm thanh tự động phát ra từ bộ nhớ đệm RAM."
        ],
        page_num=3
    )

    # 4. Slide Phân biệt Thiết bị Vào và Thiết bị Ra
    engine.add_content_comparison_slide(
        title="PHÂN BIỆT THIẾT BỊ VÀO (INPUT) VÀ THIẾT BỊ RA (OUTPUT)",
        left_title="THIẾT BỊ VÀO (INPUT DEVICES)",
        left_points=[
            "Chức năng cốt lõi: Thu nhận thông tin từ thế giới bên ngoài (văn bản, hình ảnh, âm thanh, cử chỉ) và chuyển đổi thành dữ liệu số (dãy bit nhị phân 0, 1) để máy tính xử lý.",
            "Thiết bị quen thuộc: Bàn phím (Keyboard), Chuột (Mouse), Máy quét (Scanner), Micro, Webcam.",
            "Thiết bị nhập chuyên dụng: Bút cảm ứng (Stylus), Bàn vẽ điện tử, Máy đọc mã vạch (Barcode Reader), Tay cầm chơi game (Gamepad).",
            "Đặc điểm nhận diện: Luôn gửi tín hiệu dữ liệu THEO CHIỀU TỪ NGOÀI VÀO máy tính."
        ],
        right_title="THIẾT BỊ RA (OUTPUT DEVICES)",
        right_points=[
            "Chức năng cốt lõi: Tiếp nhận dữ liệu số đã xử lý từ máy tính và chuyển đổi thành dạng thông tin mà con người có thể nhận biết và hiểu được.",
            "Thiết bị quen thuộc: Màn hình (Monitor), Máy in (Printer), Loa (Speaker), Tai nghe (Headphone), Máy chiếu (Projector).",
            "Thiết bị xuất hiện đại: Màn hình LED cong, Máy in màu laser, Kính thực tế ảo (VR Headset), Máy in 3D.",
            "Đặc điểm nhận diện: Luôn nhận tín hiệu dữ liệu THEO CHIỀU TỪ MÁY TÍNH RA ngoài cho con người."
        ],
        page_num=4
    )

    # 5. Slide Thiết bị Đa Năng & Thiết bị Thông Minh Tích Hợp
    engine.add_content_comparison_slide(
        title="THIẾT BỊ VỪA VÀO VỪA RA & CÔNG NGHỆ THÔNG MINH TÍCH HỢP",
        left_title="THIẾT BỊ VỪA VÀO VỪA RA (I/O)",
        left_points=[
            "Màn hình cảm ứng (Touchscreen): Tiếp nhận thao tác chạm/vuốt của ngón tay hoặc bút cảm ứng (VÀO), đồng thời hiển thị giao diện hình ảnh sắc nét (RA).",
            "Bộ tai nghe có gắn micro (Headset): Micro thu âm giọng nói (VÀO), củ tai nghe phát âm thanh đàm thoại (RA).",
            "Màn hình tương tác thông minh (Smart Board) trong trường học và cây ATM / Kiosk tra cứu tự động.",
            "Lưu ý quan trọng: Ổ đĩa cứng, thẻ nhớ, USB là THIẾT BỊ LƯU TRỮ, không phải thiết bị vào/ra người-máy."
        ],
        right_title="THIẾT BỊ THÔNG MINH TÍCH HỢP",
        right_points=[
            "Loa thông minh (Smart Speaker): Tích hợp loa (RA) và micro (VÀO) kết nối Wi-Fi, nhận lệnh giọng nói AI (Google Assistant, Maika).",
            "Máy ảnh kỹ thuật số (Digital Camera): Vừa thu hình ảnh (VÀO), vừa có màn hình xem lại (RA) và chip xử lý ảnh độc lập.",
            "Kính thông minh (Smart Glasses): Micro + camera (VÀO), thấu kính hiển thị thông tin thực tế ảo AR + loa mini dẫn truyền xương (RA).",
            "Điện thoại thông minh (Smartphone): Bản chất là một hệ máy tính hoàn chỉnh bỏ túi tích hợp đa thiết bị I/O."
        ],
        page_num=5
    )

    # 6. Slide Cổng Kết Nối Phía Sau Thân Máy (PC Case Back Ports)
    engine.add_content_comparison_slide(
        title="HỆ THỐNG CỔNG KẾT NỐI PHÍA SAU THÂN MÁY TÍNH (CASE)",
        left_title="CỔNG TÍN HIỆU & ÂM THANH",
        left_points=[
            "Cụm Jack Audio 3.5mm: Cổng màu Xanh lá (Line-out kết nối loa/tai nghe), cổng Hồng (Micro in), cổng Xanh dương (Line-in âm thanh ngoài).",
            "Cổng Màn hình (VGA / HDMI / DisplayPort): Cổng VGA màu xanh dương có 15 lỗ chân; Cổng HDMI dẹt hỗ trợ truyền cả hình ảnh chất lượng cao lẫn âm thanh số.",
            "Cổng Mạng LAN (RJ45): Kết nối dây mạng có đầu cáp xoắn 8 sợi, có đèn LED xanh/vàng nhấp nháy báo trạng thái tín hiệu.",
            "Quy tắc cắm: Cắm đúng khớp, thẳng góc, vặn nhẹ vít hai bên cổng VGA nếu có; không dùng sức ép làm cong chân."
        ],
        right_title="CỔNG GIAO TIẾP USB & NGUỒN ĐIỆN",
        right_points=[
            "Cổng USB (Universal Serial Bus): Cổng đa năng hình chữ nhật phổ biến nhất; dùng cho chuột, bàn phím, USB, máy in, webcam, tai nghe số.",
            "Cổng Cấp Nguồn Điện (Power Inlet): Chuẩn 3 chân IEC chịu tải 220V, cung cấp điện cho bộ nguồn máy tính (PSU).",
            "NGUYÊN TẮC THỨ TỰ CẤP NGUỒN CỐT LÕI:",
            "👉 Bước 1: Cắm đầy đủ tất cả dây tín hiệu ngoại vi (chuột, phím, màn hình, tai nghe, mạng LAN).",
            "👉 Bước 2: Cắm dây nguồn vào thân máy, cắm phích vào ổ điện và BẬT NGUỒN CUỐI CÙNG."
        ],
        page_num=6
    )

    # 7. Slide An Toàn Thiết Bị (Nên làm vs Không nên làm)
    engine.add_content_comparison_slide(
        title="QUY TẮC AN TOÀN THIẾT BỊ VÀ PHÒNG MÁY TÍNH (BẢNG 1.1 SGK)",
        left_title="VIỆC NÊN LÀM (BEST PRACTICES)",
        left_points=[
            "Đọc kỹ hướng dẫn sử dụng trước khi kết nối bất kỳ thiết bị mới nào.",
            "Giữ bàn tay luôn khô ráo, sạch sẽ trước khi sử dụng máy tính và chuột/phím.",
            "Gõ bàn phím dứt khoát nhưng nhẹ nhàng; di chuột trên bề mặt phẳng sạch sẽ.",
            "Sử dụng đúng nút lệnh Start -> Shut down của Windows để tắt máy tính an toàn.",
            "Rút phích cắm nguồn điện trước khi lau chùi, vệ sinh hoặc di chuyển máy tính.",
            "Đóng hết ứng dụng và chọn 'Safely Remove Hardware' trước khi rút thẻ nhớ/USB."
        ],
        right_title="VIỆC TUYỆT ĐỐI KHÔNG NÊN LÀM (WARNINGS)",
        right_points=[
            "Thao tác tùy tiện, tự ý cắm nhầm jack âm thanh hoặc cố nhét đầu cắm sai khớp.",
            "Để đồ ăn, nước uống gần bàn phím, chuột, màn hình hay khe thông gió case máy.",
            "Dùng vật cứng, sắc nhọn (bút bi, dao rọc giấy) gõ hoặc chọc lên bề mặt màn hình.",
            "Tắt máy tính đột ngột bằng cách giật phích cắm hoặc bấm giữ nút nguồn cứng.",
            "Chạm tay vào các linh kiện kim loại hở của máy tính khi đang cắm điện.",
            "Kết nối máy tính với máy in khi một trong hai máy đang bật nguồn (dễ gây sốc điện)."
        ],
        page_num=7
    )

    # 8. Slide Quiz 1: Phân loại thiết bị (SBT 1.1 & 1.3)
    engine.add_quiz_slide(
        quiz_type="CÂU HỎI TRẮC NGHIỆM PHÂN LOẠI (SBT 1.3)",
        question_text="Thiết bị nào sau đây KHÔNG PHẢI là thiết bị vào hay thiết bị ra của máy tính?",
        options_dict={
            "A": "Máy quét ảnh (Scanner).",
            "B": "Màn hình máy tính (Monitor).",
            "C": "Bộ tai nghe có micro (Headset).",
            "D": "Ổ đĩa cứng (Hard Disk Drive - HDD/SSD)."
        },
        correct_key="D",
        explanation="Ổ đĩa cứng (HDD/SSD) là thiết bị lưu trữ dữ liệu (Storage), làm nhiệm vụ ghi nhớ thông tin bên trong máy, không trực tiếp trao đổi và chuyển đổi thông tin giữa con người với máy tính.",
        page_num=8
    )

    # 9. Slide Quiz 2: Thao tác an toàn khi ngắt thiết bị (SGK Luyện tập 2)
    engine.add_quiz_slide(
        quiz_type="CÂU HỎI QUY TRÌNH AN TOÀN DỮ LIỆU (SGK TRANG 9)",
        question_text="Máy tính của em đang làm việc với một tệp văn bản lưu trên thẻ nhớ USB. Để rút thẻ nhớ an toàn mà không làm mất dữ liệu, em cần thực hiện theo thứ tự nào?",
        options_dict={
            "A": "Rút ngay thẻ nhớ ra khỏi máy tính -> Đóng tệp -> Tắt máy.",
            "B": "Tắt màn hình máy tính -> Rút thẻ nhớ -> Mở lại máy tính.",
            "C": "Lưu lại nội dung của tệp -> Đóng tệp trên thẻ nhớ -> Chọn 'Safely Remove Hardware and Eject Media' -> Rút thẻ nhớ.",
            "D": "Nhấn nút nguồn tắt máy tính đột ngột -> Rút thẻ nhớ ra."
        },
        correct_key="C",
        explanation="Cần lưu thay đổi trước, đóng chương trình để hệ thống giải phóng file, sau đó dùng lệnh Safely Remove để hệ điều hành xả hết bộ nhớ đệm đĩa ra USB rồi mới rút jack kết nối vật lý.",
        page_num=9
    )

    # 10. Slide Tình huống tư duy phản biện (SBT 1.11 & 1.12)
    engine.add_content_comparison_slide(
        title="TƯ DUY PHẢN BIỆN: GIẢI MÃ TÌNH HUỐNG THỰC TẾ (SBT 1.11 - 1.12)",
        left_title="TÌNH HUỐNG 1: MÀN HÌNH RUNG KHI CHƠI GAME?",
        left_points=[
            "Tranh luận: Khi chơi game đua xe đâm vào vật cản, Minh thấy màn hình rung lên và nói màn hình có động cơ rung, An bảo màn hình không rung mà do đồ họa.",
            "Phân tích chuyên gia: BẠN AN NÓI ĐÚNG!",
            "Lý do kỹ thuật: Màn hình máy tính thông thường chỉ là thiết bị ra quang học, không chứa cơ cấu cơ khí rung lắc.",
            "Cảm giác 'rung' là do phần mềm đồ họa game chớp giật khung hình cực nhanh đánh lừa thị giác; còn rung vật lý thực tế nếu có là do mô tơ rung trong tay cầm Gamepad."
        ],
        right_title="TÌNH HUỐNG 2: LOA THÔNG MINH CÓ GHI ÂM LÉN?",
        right_points=[
            "Tranh luận: Khoa lo ngại loa thông minh có thể bí mật ghi âm các cuộc trò chuyện trong nhà. Hoàng nói loa chỉ phát âm thanh ra.",
            "Phân tích chuyên gia: BẠN KHOA CÓ LÝ!",
            "Lý do kỹ thuật: Loa thông minh không chỉ là củ loa (thiết bị ra) mà là thiết bị tích hợp đa năng có cả MICRO (thiết bị vào) và chip kết nối mạng Internet.",
            "Micro luôn ở chế độ lắng nghe âm thanh nền để nhận diện câu lệnh kích hoạt (Wake-word). Nếu phần mềm có lỗ hổng hoặc bị cài mã độc, dữ liệu âm thanh hoàn toàn có thể bị gửi về máy chủ."
        ],
        page_num=10
    )

    # 11. Slide SBT Homework
    engine.add_sbt_homework_slide(
        sbt_page_info="Trang 3 – 5 Sách Bài Tập Tin học 7 KNTT",
        exercise_items=[
            "1.1 – 1.10: Trắc nghiệm phân loại thiết bị: Máy quét (1.1 - Vào), Tai nghe (1.2 - Ra), Đĩa cứng (1.3 - Lưu trữ), Gamepad (1.4 - Vào), Bàn phím (1.7 - Vào).",
            "1.9: Xử lý sự cố cuộc gọi video (Bật loa của mình và nhắc bạn bật micro).",
            "1.10: Thiết bị thay thế ngón tay trên màn cảm ứng (Bút cảm ứng Stylus).",
            "1.11: Giải thích cơ chế rung hình ảnh màn hình khi chơi game đua xe.",
            "1.12: Phân tích nguy cơ bảo mật thu âm của Loa thông minh (Smart Speaker).",
            "1.13: Phân tích bộ phận Vào – Ra của điện thoại thông minh (Màn hình cảm ứng).",
            "1.14: Thiết bị quét OCR cầm tay có phải là máy tính hoàn chỉnh không? Vì sao?",
            "1.15: Kính thông minh (Smart Glasses) hoạt động Vào – Ra như thế nào?"
        ],
        answer_hint_info=[
            "Đáp án chính thức của Nhóm tác giả: Trang 62 – 64 SBT Tin học 7.",
            "Truy cập nền tảng Web VietTeach để xem lời giải chi tiết và phân tích công nghệ chuyên sâu bằng nút bấm tương tác (Toggle Answer).",
            "Thực hành kiểm tra các cổng kết nối ngoại vi trên máy tính để bàn ở nhà hoặc phòng máy trường học."
        ],
        page_num=11
    )

    # 12. Slide Tổng kết & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "Thiết bị vào giúp máy tính tiếp nhận dữ liệu từ con người và thế giới xung quanh (Bàn phím, chuột, micro, máy quét...).",
            "Thiết bị ra chuyển đổi dữ liệu số thành dạng con người nhận biết được (Màn hình, máy in, loa, tai nghe, máy chiếu...).",
            "Màn hình cảm ứng là thiết bị đa năng vừa vào vừa ra.",
            "Nhận biết đúng các cổng kết nối: USB, HDMI, VGA, Audio 3.5mm, LAN và Cổng nguồn.",
            "Luôn tuân thủ quy tắc an toàn: Cắm ngoại vi trước - cắm nguồn sau; tắt máy bằng lệnh Shut down; ngắt USB an toàn bằng Safely Remove."
        ],
        self_study_tasks=[
            "Hoàn thành toàn bộ 15 bài tập vào vở bài tập theo SBT Tin học 7 (Trang 3 - 5).",
            "Vẽ sơ đồ tư duy phân loại các thiết bị vào, thiết bị ra và thiết bị vừa vào vừa ra.",
            "Chuẩn bị trước Bài 2: Phần mềm máy tính (Tìm hiểu sự khác nhau giữa Hệ điều hành và Phần mềm ứng dụng)."
        ],
        page_num=12
    )

    # Output path
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-07")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "bai-01-thiet-bi-vao-ra.pptx")
    engine.save(out_file)

if __name__ == "__main__":
    create_lop07_bai01_presentation()
