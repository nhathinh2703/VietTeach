# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 1: Thiết bị vào – ra (Tin học 7 KNTT)
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm phát triển phẩm chất - năng lực
và toàn bộ 15 bài tập SBT (1.1 - 1.15) được biên soạn công phu kèm đáp án tác giả và phân tích sư phạm chuyên sâu.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_lop07_bai01_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 7 - Bài 1",
        subtitle="Thiết bị vào – ra"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 1",
        lesson_name="Thiết bị vào – ra",
        topic="Chủ đề 1: Máy tính và cộng đồng",
        duration="02 tiết (90 phút)",
        grade_badge="TIN HỌC 7 (KNTT)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Biết và nhận ra được các thiết bị vào – ra có nhiều loại và hình dạng khác nhau trong đời sống công nghệ hiện đại.", "•")
    engine.add_paragraph_body("Biết được chức năng cốt lõi của các thiết bị vào – ra trong việc thu nhận, lưu trữ, xử lí và truyền đạt thông tin giữa con người và máy tính.", "•")
    engine.add_paragraph_body("Phân biệt chính xác giữa thiết bị vào (nhập dữ liệu: chuột, bàn phím, micro, máy quét...), thiết bị ra (xuất dữ liệu: màn hình, loa, máy in, máy chiếu...), thiết bị lưu trữ (ổ đĩa cứng, thẻ nhớ, USB) và thiết bị đa năng vừa vào vừa ra (màn hình cảm ứng, tai nghe có gắn micro).", "•")
    engine.add_paragraph_body("Nêu được ví dụ cụ thể về những thao tác không đúng cách sẽ gây ra sự cố hỏng hóc phần cứng và mất an toàn dữ liệu hệ thống.", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa - Sử dụng và quản lý các phương tiện CNTT-TT): Thực hiện đúng các thao tác kết nối thiết bị thông dụng của máy tính để bàn (chuột, bàn phím, màn hình, tai nghe, dây nguồn); nhận biết đúng vị trí và chuẩn cắm các cổng kết nối (USB, HDMI, VGA, Audio 3.5mm, LAN RJ45, Nguồn).", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc - Giải quyết vấn đề với sự trợ giúp của CNTT-TT): Xử lý đúng cách các tình huống kỹ thuật phổ biến (cắm nhầm cổng âm thanh, thiết bị không nhận tín hiệu, ngắt an toàn bộ nhớ ngoài bằng lệnh Safely Remove Hardware).", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Chủ động tìm hiểu chức năng của các thiết bị số thông minh xung quanh như loa thông minh, máy ảnh số, kính thông minh, điện thoại thông minh.", "•")
    engine.add_paragraph_body("Năng lực giao tiếp và hợp tác: Tích cực thảo luận nhóm, chia sẻ kinh nghiệm xử lý lỗi kết nối và xây dựng quy tắc an toàn phòng máy.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Chăm chỉ: Có tinh thần ham học hỏi, yêu thích khám phá cấu tạo và công nghệ của các thiết bị điện tử số.", "•")
    engine.add_paragraph_body("Trách nhiệm: Có ý thức bảo vệ tài sản công cộng, giữ gìn vệ sinh phòng thực hành máy tính; tuân thủ nghiêm ngặt các quy tắc an toàn điện và sử dụng thiết bị đúng quy trình.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Giáo án điện tử, bài giảng PowerPoint 16:9 thiết kế đồng bộ theo nhận diện VietTeach.", bold_prefix="• 1. Giáo viên: ")
    engine.add_paragraph_body("Bộ máy tính để bàn (PC) có đầy đủ màn hình, case, bàn phím, chuột, tai nghe; hoặc mô hình/hình ảnh trực quan phóng to mặt sau thân máy tính với các cổng kết nối đánh số rõ ràng.", bold_prefix="• ")
    engine.add_paragraph_body("Một số thiết bị ngoại vi mẫu: Chuột có dây/không dây, bàn phím, webcam, tai nghe có micro, máy quét cầm tay, cáp USB, cáp HDMI, cáp VGA, dây mạng LAN.", bold_prefix="• ")
    engine.add_paragraph_body("Phiếu học tập số 1 (Phân loại thiết bị vào - ra), Phiếu học tập số 2 (Ghép nối cổng kết nối và quy tắc an toàn).", bold_prefix="• ")
    engine.add_paragraph_body("Sách giáo khoa Tin học 7 (KNTT), Sách bài tập Tin học 7 (KNTT - Bài 1).", bold_prefix="• 2. Học sinh: ")
    engine.add_paragraph_body("Vở ghi bài, bút viết; điện thoại thông minh (nếu có điều kiện) để trải nghiệm ứng dụng Web VietTeach và làm bài tập trắc nghiệm trực tuyến.", bold_prefix="• ")

    # III. TIẾN TRÌNH DẠY HỌC CHI TIẾT
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động: Một cuộc gọi video kết nối tri thức (10 phút)")
    engine.add_paragraph_body("Khơi gợi trải nghiệm thực tế của học sinh trong việc tương tác với máy tính và điện thoại thông minh, nhận thức được vai trò không thể thiếu của các thiết bị ngoại vi trong việc trao đổi thông tin người - máy.", "a) Mục tiêu:")
    engine.add_paragraph_body("Giáo viên chiếu video ngắn hoặc nêu tình huống: 'Bạn Lan và bạn Hùng đang gọi video call trên máy tính để cùng nhau ôn tập nhóm. Lan nhìn thấy gương mặt bạn Hùng trên màn hình, nghe thấy tiếng Hùng nói qua tai nghe, đồng thời nói qua micro và camera của Lan thu hình ảnh truyền sang máy bạn Hùng.'\nCâu hỏi: Em hãy chỉ ra các bộ phận phần cứng tham gia vào quá trình thu nhận dữ liệu từ người dùng và xuất dữ liệu ra ngoài cho người dùng tiếp nhận?", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh chỉ ra được: Camera và Micro thu nhận thông tin (vào); Màn hình và Loa/Tai nghe xuất thông tin (ra).", "c) Sản phẩm:")
    engine.add_paragraph_body("GV trình chiếu tình huống, cho HS suy nghĩ cá nhân trong 1 phút và thảo luận nhanh với bạn bên cạnh.\nGV gọi 2 - 3 HS trả lời, định hướng câu hỏi: 'Nếu thiếu chuột, bàn phím, màn hình hay loa thì con người có thể làm việc được với máy tính không?'.\nGV chốt lại: Để con người trao đổi được với máy tính, bắt buộc phải có cầu nối trung gian là các THIẾT BỊ VÀO – RA, từ đó dẫn dắt chính thức vào Bài 1.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (45 phút)")
    
    # 2.1 Thiết bị vào - ra
    engine.add_paragraph_body("Nhiệm vụ 1: Khám phá Thiết bị vào – ra và sự đa dạng của chúng (25 phút)", bold_prefix="2.1. ")
    engine.add_paragraph_body("Học sinh đọc mục 1 SGK (trang 5 - 7), quan sát Hình 1.1, 1.2, 1.3, 1.4 và hoàn thành Phiếu học tập số 1 theo nhóm 4 học sinh:", "a) Hướng dẫn tìm hiểu:")
    
    headers_io = ["Nhóm thiết bị", "Khái niệm bản chất", "Ví dụ thiết bị điển hình", "Dạng thông tin làm việc", "Vai trò đối với dữ liệu"]
    rows_io = [
        ["Thiết bị vào (Input)", "Thu nhận thông tin từ thế giới thực, mã hóa thành dãy bit nhị phân chuyển vào máy tính.", "Bàn phím, chuột, máy quét (scanner), micro, webcam, bút cảm ứng, tay cầm game.", "Văn bản, số liệu, tọa độ/chỉ thị, âm thanh, hình ảnh, cử chỉ.", "Tiếp nhận và chuyển dữ liệu VÀO cho bộ xử lý trung tâm (CPU)."],
        ["Thiết bị ra (Output)", "Nhận dữ liệu nhị phân từ máy tính, giải mã thành dạng thông tin con người nhận biết được.", "Màn hình, máy in, máy chiếu, loa, tai nghe, máy in 3D.", "Hình ảnh trực quan, chữ viết trên giấy, âm thanh tiếng nói, vật thể nổi.", "Xuất dữ liệu RA ngoài môi trường cho con người tiếp nhận."],
        ["Thiết bị vừa vào vừa ra (I/O)", "Tích hợp cả chức năng thu nhận tín hiệu vào và xuất tín hiệu ra trên cùng một thiết bị.", "Màn hình cảm ứng (touchscreen), bộ tai nghe có gắn micro (headset), máy ảnh số.", "Chạm vuốt đa điểm, âm thanh đàm thoại 2 chiều, video.", "Đóng vai trò 2 chiều: vừa tiếp nhận lệnh người dùng, vừa phản hồi hiển thị."],
        ["Thiết bị lưu trữ (Storage)", "Lưu trữ dữ liệu nhị phân lâu dài bên trong hoặc ngoài máy tính (LƯU Ý: KHÔNG PHẢI THIẾT BỊ VÀO/RA).", "Ổ cứng HDD/SSD, USB flash drive, thẻ nhớ SD/microSD, đĩa quang CD/DVD.", "Dãy bit nhị phân (tệp tin, thư mục, hệ điều hành).", "Lưu trữ dữ liệu số, không trực tiếp giao tiếp chuyển đổi người - máy."]
    ]
    engine.add_comparison_table(headers_io, rows_io)

    engine.add_callout_box(
        "ĐIỂM NHẤN CÔNG NGHỆ CHUYÊN SÂU: THIẾT BỊ THÔNG MINH HIỆN ĐẠI",
        "1. Loa thông minh (Smart Speaker): Không đơn thuần là thiết bị ra (phát nhạc), mà tích hợp cả cụm micro đa hướng độ nhạy cao (thiết bị vào) cùng chip vi xử lý kết nối Internet. Nó liên tục phân tích âm thanh môi trường để nhận diện câu lệnh kích hoạt (Wake-word như 'Hey Google', 'Alexa') nhằm trả lời người dùng.\n"
        "2. Máy ảnh kỹ thuật số (Digital Camera): Vừa là thiết bị vào (cảm biến quang học thu ánh sáng), vừa có màn hình LCD xem lại (thiết bị ra), đồng thời tích hợp cả bộ xử lý hình ảnh và thẻ nhớ lưu trữ độc lập.\n"
        "3. Kính thông minh (Smart Glasses): Thiết bị đeo thông minh tích hợp micro/camera/touchpad gọng kính (Vào) cùng lăng kính chiếu HUD thực tế tăng cường AR trước võng mạc và loa dẫn truyền xương (Ra)."
    )

    # 2.2 An toàn thiết bị
    engine.add_paragraph_body("Nhiệm vụ 2: Tìm hiểu An toàn thiết bị và quy tắc kết nối máy tính (20 phút)", bold_prefix="2.2. ")
    engine.add_paragraph_body("Học sinh quan sát Hình 1.5 SGK (Mặt sau thân máy tính PC để bàn và các đầu nối thiết bị). Giáo viên hướng dẫn phân tích từng cổng kết nối và quy tắc an toàn điện:", "a) Hướng dẫn tìm hiểu:")
    
    headers_ports = ["Cổng kết nối (Hình 1.5)", "Loại cổng & Ký hiệu", "Thiết bị kết nối tương ứng", "Đặc điểm nhận diện & Lưu ý cắm an toàn"]
    rows_ports = [
        ["Cổng 1, 2, 4, 5", "Cụm Jack Audio 3.5mm", "Tai nghe (e), Loa, Micro thoại", "Cổng màu Xanh lá (4) cắm tai nghe/loa ngoài; Cổng Hồng (5) cắm micro; Cổng Xanh dương cắm nguồn âm thanh vào."],
        ["Cổng 3", "Cổng xuất hình ảnh VGA (15 chân)", "Dây nối màn hình (d)", "Đầu cắm hình thang màu xanh dương có 15 chân kim nhọn; phải cắm đúng chiều và siết nhẹ 2 vít vặn cố định."],
        ["Cổng 6", "Cổng mạng LAN (RJ45)", "Dây cáp mạng Internet (b)", "Đầu hạt mạng nhựa trong suốt có lẫy gà đàn hồi; cắm vào nghe tiếng 'tách' nhẹ là đã khớp chặt."],
        ["Cổng 7", "Cổng USB (Universal Serial Bus)", "Bàn phím (a), Chuột (c), USB, Máy in", "Cổng hình chữ nhật dẹt phổ biến nhất; chỉ cắm được 1 chiều, nếu thấy kẹt tuyệt đối không cố ấn mạnh."],
        ["Cổng 8", "Cổng cấp nguồn điện 220V", "Dây nguồn máy tính (f)", "Cổng 3 chân chuẩn IEC; chịu điện áp lưới 220V, là cổng CẮM CUỐI CÙNG sau khi đã kết nối hết ngoại vi."]
    ]
    engine.add_comparison_table(headers_ports, rows_ports)

    engine.add_callout_box(
        "NGUYÊN TẮC CỐT LÕI VỀ THỨ TỰ CẤP NGUỒN ĐIỆN",
        "• Việc cấp nguồn điện cho máy tính phải được thực hiện SAU KHI tất cả các thiết bị ngoại vi (chuột, bàn phím, màn hình, tai nghe, cáp mạng) đã được kết nối hoàn chỉnh vào thân máy.\n"
        "• Lý do: Đảm bảo an toàn tính mạng cho người thao tác (tránh nguy cơ điện giật nếu vỏ máy bị rò rỉ điện), đồng thời triệt tiêu hiện tượng sốc điện, phóng tia lửa hồ quang gây chập cháy vi mạch và chip điều khiển ngoại vi."
    )

    engine.add_paragraph_body("Quy tắc ứng xử với thiết bị máy tính (Bảng 1.1 SGK trang 9):", "b) Bảng quy tắc an toàn:")
    headers_safety = ["NÊN LÀM (Khuyến khích thực hiện)", "KHÔNG NÊN LÀM (Tuyệt đối phòng tránh)"]
    rows_safety = [
        ["Đọc kĩ hướng dẫn của nhà sản xuất trước khi kết nối hoặc sử dụng bất kỳ thiết bị số nào.", "Thao tác tuỳ tiện, cắm đầu cáp sai chiều hoặc dùng lực bẻ cong chân cắm."],
        ["Giữ bàn tay luôn khô ráo, sạch sẽ khi chạm vào bàn phím, chuột và thân máy tính.", "Để đồ ăn, cốc nước uống hoặc chất lỏng gần máy tính, bàn phím, thẻ nhớ."],
        ["Gõ bàn phím dứt khoát nhưng nhẹ nhàng; di chuột trên lót chuột phẳng.", "Tác động lên màn hình bằng các vật cứng, sắc nhọn (bút bi, kéo, dao rọc giấy)."],
        ["Sử dụng đúng nút lệnh Start -> Shut down của hệ điều hành để tắt máy tính an toàn.", "Tắt máy tính đột ngột bằng cách giật phích cắm nguồn hoặc bấm giữ nút nguồn cơ học."],
        ["Rút phích cắm nguồn điện trước khi lau chùi, vệ sinh hoặc di chuyển vị trí máy tính.", "Chạm tay vào các phần kim loại hở, bảng mạch hoặc khe quạt gió khi máy đang có điện."],
        ["Đóng tất cả tài liệu/ứng dụng và chọn 'Safely Remove' trước khi rút USB/thẻ nhớ.", "Nối máy tính với máy in khi một trong hai máy đang bật nguồn (dễ gây cháy bo mạch giao tiếp)."]
    ]
    engine.add_comparison_table(headers_safety, rows_safety)

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập: Củng cố kiến thức và kỹ năng thực hành (15 phút)")
    engine.add_paragraph_body("Học sinh làm việc cá nhân giải quyết 2 bài tập phần Luyện tập trong SGK (trang 9):", "a) Nội dung luyện tập:")
    
    engine.add_paragraph_body(
        "Câu 1 (SGK trang 9): Một bộ tai nghe có gắn micro sử dụng cho máy tính là loại thiết bị gì?\n"
        "A. Thiết bị vào.          B. Thiết bị ra.          C. Thiết bị vừa vào vừa ra.          D. Không phải thiết bị vào – ra.\n"
        "👉 Lời giải chuẩn: ĐÁP ÁN C. Vì củ tai nghe thực hiện chức năng xuất âm thanh ra ngoài (thiết bị ra), còn cần micro gắn kèm thực hiện chức năng thu nhận giọng nói của người sử dụng chuyển vào máy tính (thiết bị vào). Do tích hợp cả hai chức năng trên cùng một sản phẩm nên đây là thiết bị vừa vào vừa ra.",
        bold_prefix="• "
    )
    engine.add_paragraph_body(
        "Câu 2 (SGK trang 9): Máy tính của em đang làm việc với một tệp trên thẻ nhớ. Em hãy sắp xếp lại thứ tự các thao tác sau để tắt máy tính an toàn, không làm mất dữ liệu:\n"
        "a) Chọn nút lệnh Shut down để tắt máy tính.\n"
        "b) Đóng tệp đang mở trên thẻ nhớ.\n"
        "c) Chọn 'Safe To Remove Hardware' để ngắt kết nối với thẻ nhớ.\n"
        "d) Lưu lại nội dung của tệp.\n"
        "👉 Lời giải chuẩn: THỨ TỰ AN TOÀN ĐÚNG LÀ: d) -> b) -> c) -> a).\n"
        "Phân tích quy trình: Đầu tiên phải lưu lại nội dung mới nhất của tệp (d) để tránh mất dữ liệu vừa chỉnh sửa; sau đó đóng ứng dụng đang mở tệp (b) để hệ thống giải phóng việc truy cập tệp; tiếp theo chọn 'Safe To Remove Hardware and Eject Media' (c) để hệ điều hành xả toàn bộ dữ liệu còn nằm trong bộ nhớ đệm đĩa ra thẻ nhớ rồi ngắt nguồn cổng giao tiếp an toàn; cuối cùng mới chọn Shut down (a) để tắt máy tính.",
        bold_prefix="• "
    )

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng: Giải quyết các tình huống công nghệ thực tiễn (10 phút)")
    engine.add_paragraph_body("Học sinh thảo luận nhóm giải quyết 3 tình huống phần Vận dụng SGK (trang 9):", "a) Nhiệm vụ vận dụng:")
    
    engine.add_paragraph_body(
        "Tình huống 1: Trên màn hình theo dõi, em thấy một người đứng trước camera an ninh. Người đó có biết em đang theo dõi không? Tại sao?\n"
        "👉 Trả lời sư phạm: Thông thường người đó KHÔNG BIẾT mình đang bị theo dõi. Lý do: Camera an ninh là thiết bị vào (thu nhận hình ảnh) truyền tín hiệu một chiều về máy tính/màn hình theo dõi của người giám sát. Bản thân camera thông thường không có màn hình hiển thị để người đứng trước nhìn thấy hình ảnh hay biết ai đang xem, trừ khi camera có đèn tín hiệu thông báo đang hoạt động hoặc người theo dõi chủ động bật loa đàm thoại hai chiều phát tiếng nói ra ngoài.",
        bold_prefix="• "
    )
    engine.add_paragraph_body(
        "Tình huống 2: Máy in của em in ra những kí hiệu không mong muốn và em biết lỗi này là do virus gây ra. Em cần phải diệt virus ở máy in hay máy tính? Tại sao?\n"
        "👉 Trả lời sư phạm: Cần phải diệt virus ở MÁY TÍNH! Lý do: Máy in thông thường chỉ là thiết bị ra thụ động, nó chỉ in ra những gì nhận được từ máy tính thông qua lệnh in và trình điều khiển (driver). Bản thân máy in không có hệ điều hành đa nhiệm độc lập để virus cư trú hay lây nhiễm. Virus thực sự đang nằm trong bộ nhớ hoặc hệ điều hành của máy tính, nó can thiệp vào tiến trình in hoặc phá hoại bộ mã hóa phông chữ khiến máy tính gửi các dòng lệnh sai/ký hiệu rác sang máy in.",
        bold_prefix="• "
    )
    engine.add_paragraph_body(
        "Tình huống 3: Em hãy đề xuất một số quy tắc để giúp các bạn sử dụng phòng máy tính an toàn.\n"
        "👉 Đề xuất nội quy phòng máy: 1. Không mang đồ ăn, nước uống vào phòng máy; 2. Không tự ý cắm/rút các dây nối điện phía sau thân máy; 3. Không dùng vật cứng, nhọn chạm vào màn hình; 4. Không tự ý cài đặt phần mềm lạ hoặc cắm USB chưa quét virus; 5. Tắt máy tính bằng lệnh Shut down và xếp ghế ngay ngắn trước khi rời phòng.",
        bold_prefix="• "
    )

    # IV. MA TRẬN RUBRIC ĐÁNH GIÁ NĂNG LỰC
    engine.add_section_header("IV", "Ma trận Rubric đánh giá năng lực học sinh")
    
    headers_rubric = ["Tiêu chí đánh giá", "Mức 1: Chưa đạt", "Mức 2: Đạt (Nhận biết)", "Mức 3: Khá (Thông hiểu)", "Mức 4: Tốt (Vận dụng sáng tạo)"]
    rows_rubric = [
        [
            "1. Nhận biết và phân loại thiết bị",
            "Chưa phân biệt được thiết bị vào và thiết bị ra; nhầm lẫn giữa thiết bị vào/ra với thiết bị lưu trữ.",
            "Nêu được ví dụ cơ bản về bàn phím, chuột là thiết bị vào; màn hình, loa là thiết bị ra.",
            "Phân biệt chính xác thiết bị vào, ra, thiết bị lưu trữ và thiết bị vừa vào vừa ra (màn hình cảm ứng).",
            "Phân tích sâu sắc các thiết bị thông minh đa năng: loa thông minh, máy ảnh số, kính thông minh AR."
        ],
        [
            "2. Thao tác kết nối thiết bị",
            "Không nhận biết được các cổng kết nối; cắm nhầm jack âm thanh hoặc dùng lực ép sai khớp cắm.",
            "Nhận ra vị trí cổng USB và cổng cắm màn hình cơ bản phía sau thân máy.",
            "Ghép nối đúng tất cả các đầu cắm với cổng tương ứng (Audio, VGA, LAN, USB, Nguồn) theo đúng chỉ dẫn.",
            "Thực hiện thành thạo quy trình cấp nguồn chuẩn: cắm toàn bộ ngoại vi trước, cắm nguồn và bật máy sau."
        ],
        [
            "3. Kỹ năng an toàn và xử lý sự cố",
            "Tắt máy bằng cách rút phích cắm; giật thẻ nhớ USB trực tiếp khi tệp vẫn đang mở.",
            "Biết dùng nút lệnh Shut down để tắt máy nhưng đôi khi quên lưu tệp tin trước khi tắt.",
            "Thực hiện đúng trình tự an toàn khi ngắt kết nối USB: Lưu tệp -> Đóng ứng dụng -> Safely Remove.",
            "Giải thích cặn kẽ nguyên nhân kỹ thuật của các quy tắc an toàn; phát hiện và hướng dẫn bạn bè cùng phòng tránh lỗi."
        ],
        [
            "4. Phẩm chất và ý thức kỷ luật",
            "Thường xuyên để đồ ăn, nước uống gần máy tính; không giữ gìn vệ sinh chung.",
            "Có ý thức giữ bàn tay sạch sẽ và không tác động vật nhọn lên màn hình khi được nhắc nhở.",
            "Luôn tự giác tuân thủ nội quy phòng thực hành máy tính; sắp xếp bàn ghế gọn gàng sau buổi học.",
            "Tích cực tuyên truyền, xây dựng văn hóa sử dụng thiết bị số an toàn, văn minh và tiết kiệm năng lượng."
        ]
    ]
    engine.add_comparison_table(headers_rubric, rows_rubric)

    # V. HƯỚNG DẪN GIẢI CHI TIẾT TOÀN BỘ 15 BÀI TẬP SBT (1.1 - 1.15)
    engine.add_section_header("V", "Hướng dẫn giải chi tiết toàn bộ bài tập Sách Bài Tập (SBT Tin học 7 - Bài 1)")
    engine.add_paragraph_body(
        "Dưới đây là hệ thống toàn bộ 15 bài tập từ Bài 1.1 đến Bài 1.15 trong Sách bài tập Tin học 7 (Bộ sách Kết nối tri thức với cuộc sống, trang 3 – 5). "
        "Mỗi bài tập đều được giải chi tiết dựa trên đáp án chính thức của Nhóm tác giả (trang 62 – 64 SBT) kết hợp phần phân tích sư phạm và công nghệ chuyên sâu từ VietTeach.",
        "Lời tựa biên soạn:"
    )

    sbt_exercises = [
        {
            "num": "1.1",
            "title": "Bài tập 1.1 (Trang 3 SBT) - Nhận diện thiết bị quét ảnh",
            "question": (
                "Máy quét ảnh là:\n"
                "A. Thiết bị vào.          B. Thiết bị ra.          C. Thiết bị lưu trữ.          D. Thiết bị vừa vào vừa ra."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: A\n\n"
                "PHÂN TÍCH CHI TIẾT & BẢN CHẤT SƯ PHẠM:\n"
                "• Máy quét ảnh (Scanner) sử dụng cơ cấu cảm biến quang học (CIS hoặc CCD) để chiếu quét qua bề mặt bức ảnh hoặc tài liệu giấy, chuyển đổi thông tin hình ảnh thực tế thành dữ liệu số (dãy bit nhị phân) rồi truyền vào bộ nhớ máy tính để xử lý và lưu trữ.\n"
                "• Vì luồng thông tin đi THEO CHIỀU TỪ NGOÀI VÀO MÁY TÍNH nên máy quét là một thiết bị vào điển hình."
            )
        },
        {
            "num": "1.2",
            "title": "Bài tập 1.2 (Trang 3 SBT) - Nhận diện tai nghe cá nhân",
            "question": (
                "Tai nghe là:\n"
                "A. Thiết bị vào.          B. Thiết bị ra.          C. Thiết bị lưu trữ.          D. Thiết bị vừa vào vừa ra."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: B\n\n"
                "PHÂN TÍCH CHI TIẾT & BẢN CHẤT SƯ PHẠM:\n"
                "• Tai nghe (Headphone / Earphone) là thiết bị tiếp nhận tín hiệu âm thanh dạng số từ bo mạch âm thanh (Sound Card) của máy tính, sau đó màng loa dao động để chuyển đổi thành sóng âm thanh truyền đến tai người nghe.\n"
                "• Luồng tín hiệu đi THEO CHIỀU TỪ MÁY TÍNH RA NGOÀI cho con người cảm nhận, do đó tai nghe là thiết bị ra (Lưu ý: bài tập nêu tai nghe đơn thuần không có micro, khác với bộ headset)."
            )
        },
        {
            "num": "1.3",
            "title": "Bài tập 1.3 (Trang 3 SBT) - Phân biệt thiết bị vào/ra với thiết bị lưu trữ",
            "question": (
                "Thiết bị nào sau đây KHÔNG PHẢI là thiết bị vào hay thiết bị ra?\n"
                "A. Màn hình.          B. Bàn phím.          C. Chuột.          D. Đĩa cứng."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: D\n\n"
                "PHÂN TÍCH CHI TIẾT & BẢN CHẤT SƯ PHẠM:\n"
                "• Học sinh rất hay nhầm lẫn coi đĩa cứng là thiết bị vào/ra vì thấy dữ liệu có thể ghi vào và đọc ra từ đĩa cứng. Tuy nhiên, về mặt cấu trúc hệ thống máy tính:\n"
                "  - Thiết bị vào và thiết bị ra đóng vai trò là CẦU NỐI GIAO TIẾP giữa người sử dụng (thế giới thực) và máy tính (thế giới số).\n"
                "  - Đĩa cứng (Hard Disk - HDD/SSD) là THIẾT BỊ LƯU TRỮ (Storage Device), nó nằm bên trong máy tính làm nhiệm vụ lưu giữ dữ liệu số lâu dài, không thực hiện việc mã hóa/giải mã thông tin giữa con người và máy tính."
            )
        },
        {
            "num": "1.4",
            "title": "Bài tập 1.4 (Trang 3 SBT) - Nhận diện bộ điều khiển chơi game (Gamepad)",
            "question": (
                "Bộ điều khiển chơi game là loại thiết bị nào?\n"
                "A. Thiết bị vào.          B. Thiết bị ra.          C. Thiết bị lưu trữ.          D. Thiết bị vừa vào vừa ra."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: A\n\n"
                "PHÂN TÍCH CHI TIẾT & BẢN CHẤT SƯ PHẠM:\n"
                "• Bộ điều khiển chơi game (Gamepad / Joystick) có các nút bấm, cần gạt analog và cảm biến chuyển động dùng để người chơi truyền các mệnh lệnh, thao tác điều khiển nhân vật vào trong trò chơi máy tính.\n"
                "• Chức năng cốt lõi của nó là đưa dữ liệu điều khiển vào máy tính, do đó nó là thiết bị vào.\n"
                "• Mở rộng chuyên sâu: Mặc dù một số tay cầm game hiện đại có mô-tơ rung phản hồi xúc giác (Haptic Feedback) để tạo cảm giác rung khi va chạm, nhưng chức năng định danh chính của thiết bị này trong chương trình GDPT 2018 vẫn là Thiết bị vào."
            )
        },
        {
            "num": "1.5",
            "title": "Bài tập 1.5 (Trang 3 SBT) - Loại trừ thiết bị không phải là thiết bị ra",
            "question": (
                "Thiết bị nào sau đây KHÔNG PHẢI là thiết bị ra?\n"
                "A. Loa.          B. Màn hình.          C. Máy in.          D. Máy quét."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: D\n\n"
                "PHÂN TÍCH CHI TIẾT & BẢN CHẤT SƯ PHẠM:\n"
                "• Loa xuất âm thanh (Ra), Màn hình xuất hình ảnh (Ra), Máy in xuất văn bản/hình ảnh lên giấy (Ra).\n"
                "• Máy quét (Scanner) dùng để chụp/quét dữ liệu hình ảnh từ giấy đưa vào máy tính, nên máy quét là THIẾT BỊ VÀO, không phải thiết bị ra."
            )
        },
        {
            "num": "1.6",
            "title": "Bài tập 1.6 (Trang 4 SBT) - Thuật ngữ chỉ thiết bị vào – ra của máy tính",
            "question": (
                "Thuật ngữ chung chỉ các thiết bị vào – ra của máy tính là gì?\n"
                "A. Phần mềm.          B. Thiết bị số.          C. Phần cứng.          D. Thiết bị ngoại vi."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: C\n\n"
                "PHÂN TÍCH CHI TIẾT & BẢN CHẤT SƯ PHẠM:\n"
                "• Tất cả các thiết bị vật lý cụ thể như bàn phím, chuột, màn hình, máy in... mà ta có thể nhìn thấy và cầm nắm được đều thuộc thành phần PHẦN CỨNG (Hardware) của máy tính.\n"
                "• Chú ý thuật ngữ: Mặc dù trong thực tế người ta cũng hay gọi là 'thiết bị ngoại vi' (Peripheral), nhưng trong phân loại nhị phân cơ bản của hệ thống máy tính (Phần cứng - Hardware và Phần mềm - Software) theo SGK thì các thiết bị vào - ra chính là Phần cứng."
            )
        },
        {
            "num": "1.7",
            "title": "Bài tập 1.7 (Trang 4 SBT) - Thiết bị nhập số và văn bản phổ biến nhất",
            "question": (
                "Thiết bị phổ biến nhất được sử dụng để nhập dữ liệu văn bản và số vào máy tính là gì?\n"
                "A. Chuột.          B. Bàn phím.          C. Máy quét.          D. Màn hình cảm ứng."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: B\n\n"
                "PHÂN TÍCH CHI TIẾT & BẢN CHẤT SƯ PHẠM:\n"
                "• Bàn phím (Keyboard) là thiết bị đầu vào tiêu chuẩn lâu đời và hiệu quả nhất chứa đầy đủ các phím chữ cái (A-Z), phím số (0-9) và các ký tự đặc biệt, giúp người dùng gõ văn bản và nhập số liệu với tốc độ cao và độ chính xác tuyệt đối."
            )
        },
        {
            "num": "1.8",
            "title": "Bài tập 1.8 (Trang 4 SBT) - Phương án chỉ gồm các thiết bị vào",
            "question": (
                "Phương án nào sau đây CHỈ GỒM các thiết bị vào?\n"
                "A. Bàn phím, màn hình.          B. Chuột, máy in.\n"
                "C. Máy quét, loa.               D. Bàn phím, chuột."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: D\n\n"
                "PHÂN TÍCH CHI TIẾT & BẢN CHẤT SƯ PHẠM:\n"
                "• Xét từng phương án:\n"
                "  - A có màn hình là thiết bị ra -> Loại.\n"
                "  - B có máy in là thiết bị ra -> Loại.\n"
                "  - C có loa là thiết bị ra -> Loại.\n"
                "  - D gồm Bàn phím và Chuột: cả hai đều là thiết bị vào tiêu chuẩn -> CHỌN D."
            )
        },
        {
            "num": "1.9",
            "title": "Bài tập 1.9 (Trang 4 SBT) - Xử lý sự cố trong cuộc gọi video",
            "question": (
                "Em đang nói chuyện video với bạn nhưng bạn không nghe thấy em nói. Em sẽ làm gì?\n"
                "A. Bật micro của mình và nhắc bạn bật loa.\n"
                "B. Bật loa của mình và nhắc bạn bật micro.\n"
                "C. Cắm lại dây màn hình.\n"
                "D. Khởi động lại máy tính."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: A (Lưu ý: trong đề bài SBT trang 4 có phương án: Bật micro của mình và nhắc bạn bật loa)\n\n"
                "PHÂN TÍCH CHI TIẾT & BẢN CHẤT SƯ PHẠM:\n"
                "• Để bạn nghe thấy tiếng mình nói, cần có sự thông suốt ở hai đầu kết nối âm thanh:\n"
                "  1. Đầu phát (phía em): Thiết bị vào là Micro phải được bật (Unmute) và hoạt động tốt để thu giọng nói của em đưa vào máy tính.\n"
                "  2. Đầu nhận (phía bạn): Thiết bị ra là Loa hoặc Tai nghe của bạn phải được bật âm lượng (Volume on) để phát ra âm thanh.\n"
                "• Do đó, giải pháp kỹ thuật chính xác nhất là: Kiểm tra/bật micro của mình và đồng thời nhắc bạn kiểm tra/bật loa hoặc cắm lại tai nghe của bạn."
            )
        },
        {
            "num": "1.10",
            "title": "Bài tập 1.10 (Trang 4 SBT) - Thiết bị thay thế ngón tay trên màn hình cảm ứng",
            "question": (
                "Thiết bị vào nào được sử dụng để thay thế ngón tay khi tương tác với màn hình cảm ứng?\n"
                "A. Chuột.          B. Bút cảm ứng.          C. Bàn phím.          D. Bàn rê cảm ứng (touchpad)."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: B\n\n"
                "PHÂN TÍCH CHI TIẾT & BẢN CHẤT SƯ PHẠM:\n"
                "• Bút cảm ứng (Stylus Pen) có đầu bút được thiết kế bằng vật liệu dẫn điện đặc biệt hoặc tích hợp cảm ứng lực/tần số sóng, cho phép người dùng chấm, vuốt, viết chữ và vẽ đồ họa trực tiếp lên màn hình cảm ứng một cách vô cùng chuẩn xác, thay thế hoàn hảo cho ngón tay vốn có tiết diện lớn."
            )
        },
        {
            "num": "1.11",
            "title": "Bài tập 1.11 (Trang 4 SBT) - Tranh luận về màn hình rung khi chơi game đua xe",
            "question": (
                "An và Minh tranh luận về việc màn hình rung lên khi chơi game đua xe. An nói màn hình không rung mà là do hình ảnh chuyển động nhanh tạo cảm giác rung, Minh nói màn hình có bộ phận rung. Em đồng ý với ai? Tại sao?"
            ),
            "answer": (
                "LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & HƯỚNG DẪN SƯ PHẠM:\n\n"
                "• KHẲNG ĐỊNH: Em ĐỒNG Ý VỚI BẠN AN!\n\n"
                "• GIẢI THÍCH CHI TIẾT BẢN CHẤT CÔNG NGHỆ:\n"
                "  1. Về cấu tạo phần cứng màn hình: Màn hình máy tính thông thường (LCD, LED, OLED) là một THIẾT BỊ RA QUANG HỌC thuần túy. Nó được cấu tạo từ các tấm nền tinh thể lỏng, đèn nền và vi mạch hiển thị pixel, hoàn toàn không được trang bị bất kỳ động cơ hay cơ cấu cơ khí tạo rung chấn vật lý nào.\n"
                "  2. Về cơ chế tạo cảm giác rung: Khi xe trong game va chạm vào chướng ngại vật, bộ xử lý đồ họa (GPU) kết xuất liên tiếp các khung hình bị lệch vị trí, chớp nháy và rung giật với tần số cao (khoảng 30 - 60 lần/giây). Tốc độ biến đổi khung hình nhanh này đã đánh lừa hệ thống thị giác và não bộ của người xem, tạo ra ảo giác rằng màn hình đang rung bần bật.\n"
                "  3. Mở rộng: Nếu người chơi thực sự cảm nhận được độ rung vật lý truyền vào tay thì đó là do mô-tơ rung lệch tâm bên trong TAY CẦM ĐIỀU KHIỂN CHƠI GAME (Gamepad) tạo ra, chứ không phải từ màn hình."
            )
        },
        {
            "num": "1.12",
            "title": "Bài tập 1.12 (Trang 5 SBT) - Loa thông minh có ghi âm tiếng động xung quanh không?",
            "question": (
                "Khoa lo ngại loa thông minh có thể bí mật ghi âm các cuộc trò chuyện trong nhà. Hoàng nói loa chỉ phát âm thanh ra ngoài. Em đồng ý với ai? Tại sao?"
            ),
            "answer": (
                "LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & HƯỚNG DẪN SƯ PHẠM:\n\n"
                "• KHẲNG ĐỊNH: BẠN KHOA CÓ LÝ (Em đồng ý với nỗi lo ngại của Khoa)!\n\n"
                "• GIẢI THÍCH CHI TIẾT BẢN CHẤT CÔNG NGHỆ & AN TOÀN SỐ:\n"
                "  1. Loa thông minh (Smart Speaker) không đơn thuần chỉ là một chiếc loa (thiết bị ra) như bạn Hoàng nghĩ. Bên trong chiếc loa thông minh bắt buộc phải tích hợp ít nhất một hoặc một cụm MICRO THU ÂM (thiết bị vào), một bộ vi xử lý và mô-đun kết nối mạng Wi-Fi/Internet.\n"
                "  2. Để hoạt động được, cụm micro này luôn ở trạng thái 'thường trực lắng nghe' (Always-on listening) mọi âm thanh trong phòng nhằm phát hiện từ khóa kích hoạt (Wake-word, ví dụ 'Hey Google', 'Alexa').\n"
                "  3. Rủi ro bảo mật: Khi micro luôn mở và thiết bị kết nối mạng liên tục, nếu phần mềm có lỗi bảo mật hoặc thiết bị bị tin tặc cài mã độc, nó hoàn toàn có khả năng bí mật thu âm toàn bộ các cuộc trò chuyện xung quanh và gửi dữ liệu âm thanh về máy chủ từ xa mà người dùng không hề hay biết."
            )
        },
        {
            "num": "1.13",
            "title": "Bài tập 1.13 (Trang 5 SBT) - Bộ phận vào – ra của điện thoại thông minh (Smartphone)",
            "question": (
                "Bộ phận nào của điện thoại thông minh đóng vai trò là thiết bị vào và ra?"
            ),
            "answer": (
                "LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & HƯỚNG DẪN SƯ PHẠM:\n\n"
                "• BỘ PHẬN ĐÓ CHÍNH LÀ: MÀN HÌNH CẢM ỨNG (TOUCHSCREEN)!\n\n"
                "• PHÂN TÍCH TÍNH CHẤT HAI CHIỀU (VÀO VÀ RA):\n"
                "  1. Đóng vai trò là THIẾT BỊ RA: Màn hình hiển thị toàn bộ giao diện đồ họa người dùng, hình ảnh, video, văn bản, thông báo và các kết quả xử lý của ứng dụng để mắt người dùng quan sát được.\n"
                "  2. Đóng vai trò là THIẾT BỊ VÀO: Lớp kính cảm ứng điện dung bên trên có khả năng định vị chính xác vị trí và chuyển động của ngón tay (chạm, vuốt, phóng to/thu nhỏ) hoặc bút cảm ứng. Khi người dùng chạm vào các biểu tượng ứng dụng hoặc gõ trên bàn phím ảo hiển thị trên màn hình, màn hình cảm ứng sẽ chuyển các thao tác cơ học đó thành các lệnh điều khiển và dữ liệu văn bản đưa vào hệ điều hành xử lý.\n"
                "• Ngoài ra, điện thoại còn có các cặp thiết bị vào - ra âm thanh: Micro (Vào) và Loa đàm thoại/Loa ngoài (Ra)."
            )
        },
        {
            "num": "1.14",
            "title": "Bài tập 1.14 (Trang 5 SBT) - Thiết bị quét OCR cầm tay có phải máy tính hoàn chỉnh không?",
            "question": (
                "Một thiết bị quét văn bản cầm tay có khả năng nhận dạng chữ quang học (OCR), lưu vào bộ nhớ trong hoặc gửi sang máy tính. Có thể coi đây là một máy tính hoàn chỉnh không? Tại sao?"
            ),
            "answer": (
                "LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & HƯỚNG DẪN SƯ PHẠM:\n\n"
                "• KHẲNG ĐỊNH: KHÔNG THỂ coi thiết bị này là một máy tính hoàn chỉnh!\n\n"
                "• GIẢI THÍCH CHI TIẾT BẢN CHẤT KIẾN TRÚC MÁY TÍNH:\n"
                "  1. Về phân loại: Thiết bị này bản chất chỉ là một THIẾT BỊ VÀO THÔNG MINH CHUYÊN DỤNG (Specialized Smart Input Device).\n"
                "  2. So sánh với một hệ thống máy tính hoàn chỉnh:\n"
                "     - Một máy tính hoàn chỉnh là một hệ thống đa chức năng, đa mục đích (General-purpose Computer), có khả năng chạy một hệ điều hành đa nhiệm, cho phép người dùng tự do cài đặt và thực thi vô số ứng dụng phần mềm khác nhau (soạn thảo văn bản, lập trình, chơi game, duyệt web, xử lý ảnh...).\n"
                "     - Trong khi đó, chiếc máy quét cầm tay tuy có bộ vi xử lý nhúng và bộ nhớ đệm, nhưng nó chỉ được lập trình cố định duy nhất cho một tác vụ: quét ảnh ký tự -> nhận dạng chữ OCR -> lưu vào bộ nhớ. Người sử dụng không thể cài đặt thêm các ứng dụng phần mềm khác vào máy quét này để giải quyết các bài toán tính toán tổng quát khác."
            )
        },
        {
            "num": "1.15",
            "title": "Bài tập 1.15 (Trang 5 SBT) - Cơ chế vào – ra của Kính thông minh (Smart Glasses)",
            "question": (
                "Kính thông minh (Smart glasses) hoạt động như thế nào về mặt thiết bị vào – ra?"
            ),
            "answer": (
                "LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & HƯỚNG DẪN SƯ PHẠM:\n\n"
                "• Kính thông minh (Smart Glasses) là một thiết bị đeo thông minh tích hợp cao độ cả THIẾT BỊ VÀO và THIẾT BỊ RA ngay trên gọng và tròng kính:\n\n"
                "1. Các THIẾT BỊ VÀO trên kính thông minh:\n"
                "   - Cụm Micro thu âm siêu nhỏ: Thu nhận giọng nói của người đeo để nhận diện khẩu lệnh điều khiển bằng trợ lý ảo (Voice Command).\n"
                "   - Camera tí hon: Thu hình ảnh, video môi trường phía trước theo góc nhìn của người đeo (First-person view) phục vụ nhận diện vật thể, quét mã QR hoặc chụp ảnh.\n"
                "   - Bàn chạm cảm ứng (Touchpad): Được tích hợp ở phần gọng kính bên thái dương, giúp người dùng dùng ngón tay gõ, vuốt để chuyển bài hát, nhận cuộc gọi hoặc điều chỉnh âm lượng.\n"
                "   - Cảm biến chuyển động (Gia tốc kế, Con quay hồi chuyển - IMU): Nhận diện cử động nghiêng, lắc đầu của người đeo để kích hoạt các lệnh điều khiển.\n\n"
                "2. Các THIẾT BỊ RA trên kính thông minh:\n"
                "   - Màn hình hiển thị quang học (Micro-display / HUD): Máy chiếu laser hoặc màn hình OLED siêu nhỏ chiếu hình ảnh, bản đồ dẫn đường, thông báo trực tiếp lên tròng kính trước mắt người đeo dưới dạng thực tế tăng cường (AR - Augmented Reality).\n"
                "   - Loa dẫn truyền âm thanh (Loa truyền xương - Bone Conduction hoặc Loa định hướng mini): Phát âm thanh chỉ dẫn, cuộc gọi thoại trực tiếp vào tai người đeo mà không làm cản trở việc nghe âm thanh của môi trường xung quanh."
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
    out_file = os.path.join(output_dir, "bai-01-thiet-bi-vao-ra.docx")
    engine.save(out_file)

if __name__ == "__main__":
    create_lop07_bai01_document()
