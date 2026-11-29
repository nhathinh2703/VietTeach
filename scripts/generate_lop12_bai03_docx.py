# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 3: Một số thiết bị mạng thông dụng (Tin học 12 KNTT)
Chuẩn Công văn 5512/BGDĐT, tích hợp ma trận Rubric 4 mức độ và giải chi tiết toàn bộ câu hỏi SGK và SGV.
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_lop12_bai03_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 12 - Bài 3",
        subtitle="Một số thiết bị mạng thông dụng"
    )

    # Đầu trang hành chính
    engine.add_administrative_header(
        school_name="SỞ GIÁO DỤC VÀ ĐÀO TẠO ...\nTRƯỜNG THPT ...",
        teacher_info="GIÁO VIÊN: ...\nTỔ CHUYÊN MÔN: TIN HỌC"
    )

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 3",
        lesson_name="Một số thiết bị mạng thông dụng",
        topic="Chủ đề 2: Mạng máy tính và Internet",
        duration="02 tiết (90 phút)",
        grade_badge="TIN HỌC 12 (KNTT)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Nêu được định nghĩa và chức năng chính của các thiết bị mạng thông dụng: Bộ chia tín hiệu (Hub), Bộ chuyển mạch (Switch), Điểm truy cập không dây (Wireless Access Point - WAP), Bộ định tuyến (Router), và Bộ điều chế/giải điều chế (Modem).", "•")
    engine.add_paragraph_body("Phân tích và chỉ rõ được sự khác biệt cốt lõi giữa Hub và Switch: Hub hoạt động theo cơ chế phát tán quảng bá (broadcast) dễ gây xung đột tín hiệu (collision), trong khi Switch chuyển mạch theo địa chỉ MAC đích, thiết lập kênh truyền tạm thời, mỗi cổng là một miền xung đột độc lập giúp tăng hiệu năng toàn mạng.", "•")
    engine.add_paragraph_body("Hiểu rõ vai trò của WAP trong việc mở rộng mạng LAN có dây sang môi trường không dây (sóng Wi-Fi), giải quyết bài toán linh hoạt cho thiết bị di động mà không cần đi dây cáp mạng.", "•")
    engine.add_paragraph_body("Nắm vững chức năng định tuyến gói tin của Router dựa trên địa chỉ IP để liên kết các mạng LAN khác nhau qua mạng diện rộng WAN / Internet; phân biệt cổng LAN và cổng WAN trên Router.", "•")
    engine.add_paragraph_body("Giải thích được chức năng chuyển đổi qua lại giữa tín hiệu số (digital) của máy tính và tín hiệu tương tự (analog)/quang của đường truyền viễn thông của Modem; hiểu nguồn gốc tên gọi Modem (Modulation & Demodulation) và các loại modem (ADSL, Quang, GSM 3G/4G/5G).", "•")
    engine.add_paragraph_body("Thực hành thành thạo các bước kết nối máy tính với thiết bị mạng bằng cáp mạng UTP đầu cắm RJ45 và kết nối không dây qua Wi-Fi trên hệ điều hành Windows, Android, iOS.", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa - Sử dụng và quản lý các phương tiện CNTT-TT): Biết cách thao tác cắm giắc mạng RJ45 chuẩn xác, dò quét trạm Wi-Fi, nhập mật khẩu và thiết lập kết nối tự động trên máy tính và thiết bị di động.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc - Tư duy giải quyết vấn đề với sự hỗ trợ của CNTT-TT): Phân tích nhu cầu thực tế để đề xuất mô hình mạng tối ưu (khi nào dùng Hub, khi nào dùng Switch, cấu hình Router Wi-Fi cho gia đình nhiều tầng hoặc trường học).", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự tìm hiểu, quan sát các cổng kết nối vật lý trên router gia đình, khảo sát hệ thống mạng LAN thực tế của nhà trường.", "•")
    engine.add_paragraph_body("Năng lực giao tiếp và hợp tác: Tích cực thảo luận nhóm để so sánh các giải pháp kết nối mạng có dây và không dây, phản biện và đóng góp giải pháp xây dựng sơ đồ mạng.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Chăm chỉ: Chủ động thực hiện các thao tác cắm nối cáp vật lý và cấu hình mạng cẩn thận, an toàn.", "•")
    engine.add_paragraph_body("Trách nhiệm: Có ý thức bảo vệ tài sản thiết bị mạng công cộng, bảo mật mật khẩu Wi-Fi và tuân thủ nội quy an toàn đường truyền mạng tại phòng thực hành.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Đối với giáo viên: Kế hoạch bài dạy chuẩn CV 5512, Slide bài giảng điện tử VietTeach 16:9, máy chiếu/màn hình tương tác; mẫu vật thật: 1 Switch 8-cổng, 1 Hub (nếu có), 1 WAP, 1 Router Wi-Fi, 1 Modem quang/GSM, các sợi cáp UTP bấm sẵn đầu giắc RJ45.", "•")
    engine.add_paragraph_body("Đối với học sinh: SGK Tin học 12 (KNTT), vở ghi, máy tính phòng thực hành có cổng LAN RJ45 cắm vào switch trường, điện thoại thông minh/laptop để thực hành quét và kết nối mạng Wi-Fi.", "•")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học")

    # Hoạt động 1
    engine.add_subsection_header("Hoạt động 1:", "Khởi động - Tiếp cận vấn đề truyền dữ liệu và thiết bị kết nối mạng (10 phút)")
    engine.add_paragraph_body("a) Mục tiêu: Kích thích sự tò mò của HS về cách dữ liệu số (văn bản, hình ảnh, video) di chuyển trong không gian và dây dẫn qua các thiết bị mạng; phân biệt giữa thiết bị đầu cuối và thiết bị kết nối.", "")
    engine.add_paragraph_body("b) Nội dung: GV đưa ra câu hỏi: Dữ liệu mạng được truyền tải bằng những dạng tín hiệu vật lý nào? Ngoài máy tính và điện thoại (thiết bị đầu cuối), tại sao cần có những thiết bị kết nối như Hub, Switch, WAP, Router, Modem?", "")
    engine.add_paragraph_body("c) Sản phẩm: Câu trả lời của HS: Tín hiệu điện (cáp đồng LAN), tín hiệu ánh sáng (cáp quang), sóng vô tuyến điện (Wi-Fi, 4G/5G). Thiết bị kết nối đóng vai trò trung chuyển, định tuyến để dữ liệu đến đúng đích.", "")
    engine.add_paragraph_body("d) Tổ chức thực hiện: GV cho xem hình ảnh các thiết bị mạng thực tế, yêu cầu HS gọi tên nhanh các thiết bị thường thấy ở gia đình và lớp học. GV dẫn dắt vào bài học mới.", "")

    # Hoạt động 2
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (50 phút)")
    engine.add_paragraph_body("2.1. Tìm hiểu Hub và Switch (15 phút):", "")
    engine.add_paragraph_body("• GV cho HS phân tích Hoạt động 1 SGK (hiện tượng nhiều người cùng nói gây ồn ào và xung đột tín hiệu).", "")
    engine.add_paragraph_body("• Cơ chế hoạt động của Hub: Nhận tín hiệu từ 1 cổng -> phát tán (broadcast) ra tất cả các cổng còn lại. Nhược điểm: xung đột tín hiệu (collision domain chung toàn bộ các cổng), lãng phí băng thông.", "")
    engine.add_paragraph_body("• Cơ chế hoạt động của Switch: Đọc địa chỉ MAC của khung dữ liệu -> tra bảng MAC address table -> chỉ chuyển tiếp dữ liệu đến đúng cổng đích. Ưu điểm: mỗi cổng là 1 miền xung đột độc lập, các cặp máy tính có thể truyền nhận đồng thời mà không nghẽn mạng.", "")
    engine.add_paragraph_body("• Mô hình phối hợp nhiều tầng: Mạng quy mô lớn sử dụng switch ở các tầng phân phối và trung tâm, có thể dùng hub ở tầng biên nhánh nhỏ nếu muốn tiết kiệm chi phí.", "")

    engine.add_paragraph_body("2.2. Điểm truy cập không dây (Wireless Access Point - WAP) (10 phút):", "")
    engine.add_paragraph_body("• Khái niệm Wi-Fi (Wireless Fidelity): Bộ tiêu chuẩn kĩ thuật IEEE 802.11 truyền dữ liệu bằng sóng vô tuyến trong mạng cục bộ.", "")
    engine.add_paragraph_body("• Chức năng WAP: Thu phát sóng Wi-Fi, kết nối các thiết bị di động (smartphone, laptop, tablet) vào mạng LAN có dây. Coi WAP như một 'Switch không dây'.", "")
    engine.add_paragraph_body("• Phân biệt WAP có anten ngoài và WAP có anten ngầm tích hợp thẩm mỹ gắn trần/tường.", "")

    engine.add_paragraph_body("2.3. Bộ định tuyến (Router) và Bộ điều chế/giải điều chế (Modem) (15 phút):", "")
    engine.add_paragraph_body("• Phân tích Hoạt động 3 SGK: Tại sao không thể nối trực tiếp 2 máy ở 2 mạng LAN cách xa hàng nghìn km chỉ bằng Hub hay Switch? (Vì Hub/Switch chỉ hoạt động trong mạng cục bộ dựa trên MAC).", "")
    engine.add_paragraph_body("• Chức năng Router: Hoạt động ở tầng mạng, sử dụng địa chỉ IP để chọn tuyến đường tối ưu (định tuyến - routing) chuyển tiếp các gói tin qua mạng diện rộng (WAN/Internet). Router có các cổng LAN và cổng WAN.", "")
    engine.add_paragraph_body("• Phân tích Hoạt động 4 SGK: Tín hiệu máy tính là tín hiệu số (digital: 0 và 1), trong khi đường truyền viễn thông đường dài dùng tín hiệu tương tự (analog) hoặc xung ánh sáng quang.", "")
    engine.add_paragraph_body("• Chức năng Modem: Modulation (điều chế số -> tương tự) + Demodulation (giải điều chế tương tự -> số). Các loại modem: Dial-up, ADSL, Modem quang (PON), Modem GSM (SIM 3G/4G/5G).", "")
    engine.add_paragraph_body("• Thiết bị tích hợp hiện đại: Modem Router Wi-Fi 'All-in-One' phổ biến trong gia đình (vừa là modem quang, vừa là router định tuyến, vừa là bộ phát Wi-Fi và có 4 cổng switch LAN).", "")

    engine.add_paragraph_body("2.4. Thực hành kết nối máy tính với thiết bị mạng (10 phút):", "")
    engine.add_paragraph_body("• Nhiệm vụ 1: Nhận diện cáp mạng UTP 4 đôi xoắn, đầu cắm RJ45, thao tác bấm lẫy an toàn cắm vào cổng RJ45 của máy tính và switch.", "")
    engine.add_paragraph_body("• Nhiệm vụ 2: Dò quét SSID mạng Wi-Fi trên Windows/Android/iOS, nhập mật khẩu bảo mật (WPA2/WPA3), kiểm tra tính năng tự động kết nối lại (Connect automatically).", "")

    # Hoạt động 3
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập củng cố kiến thức (15 phút)")
    engine.add_paragraph_body("a) Mục tiêu: Củng cố chức năng của 5 thiết bị mạng cốt lõi; giải quyết các bài tập thực tiễn trong SGK trang 18 và 20.", "")
    engine.add_paragraph_body("b) Nội dung: HS làm việc cá nhân và cặp đôi trả lời 3 câu hỏi củng cố trang 18, 1 câu hỏi phòng thực hành trang 20, và 2 câu hỏi Luyện tập trang 20.", "")
    engine.add_paragraph_body("c) Sản phẩm: Bài làm trên phiếu học tập: Bảng so sánh Hub - Switch - WAP; nguyên lý định tuyến của Router; cơ chế hoạt động của Modem; phân tích lý do phòng máy dùng mạng dây thay vì Wi-Fi; giải pháp lắp đặt mạng gia đình 2-3 tầng.", "")
    engine.add_paragraph_body("d) Tổ chức thực hiện: GV mời đại diện các nhóm trình bày, điều phối tranh biện và chuẩn hoá kết luận.", "")

    # Hoạt động 4
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng và mở rộng (15 phút)")
    engine.add_paragraph_body("a) Mục tiêu: Vận dụng kiến thức thiết bị mạng vào thực tế trường học và cuộc sống số (xe khách đường dài, Wi-Fi di động).", "")
    engine.add_paragraph_body("b) Nội dung: Thực hiện 2 nhiệm vụ Vận dụng trang 20: Vẽ sơ đồ cấu trúc mạng trường học; Tìm hiểu nguyên lý phát Wi-Fi Internet trên xe khách đường dài.", "")
    engine.add_paragraph_body("c) Sản phẩm: Bản vẽ sơ đồ mạng trường học (Đường cáp quang -> Modem quang ISP -> Router chính -> Core Switch -> Switch phòng máy -> Máy trạm PC + WAP gắn trần); Báo cáo giải pháp phát Wi-Fi xe khách dùng Modem Router GSM 4G/5G cắm nguồn xe.", "")
    engine.add_paragraph_body("d) Tổ chức thực hiện: GV hướng dẫn HS khảo sát thực tế tủ mạng trường, phân công bài tập về nhà và đánh giá năng lực.", "")

    # IV. MA TRẬN ĐÁNH GIÁ NĂNG LỰC HỌC SINH (RUBRIC)
    engine.add_section_header("IV", "Ma trận đánh giá mức độ đạt chuẩn (Rubric 4 mức độ)")
    
    headers_rubric = ["Tiêu chí đánh giá", "Mức 1 (Cần cố gắng)", "Mức 2 (Đạt)", "Mức 3 (Khá)", "Mức 4 (Tốt - Xuất sắc)"]
    rows_rubric = [
        [
            "1. Nhận biết chức năng thiết bị mạng",
            "Chưa phân biệt được các thiết bị mạng cơ bản; nhầm lẫn giữa Hub và Switch.",
            "Nêu được tên và chức năng cơ bản của Hub, Switch, WAP, Router, Modem.",
            "Phân biệt rõ ràng chức năng và cơ chế hoạt động của từng thiết bị mạng.",
            "Phân tích chuyên sâu cơ chế truyền gói tin, miền xung đột MAC và cơ chế định tuyến IP liên mạng."
        ],
        [
            "2. So sánh Hub và Switch",
            "Chỉ nhận xét về mặt ngoại hình giống nhau, không nêu được điểm khác biệt bên trong.",
            "Nêu được Hub phát tán mọi cổng còn Switch chuyển đúng cổng nhận.",
            "Giải thích được nguy cơ xung đột (collision) của Hub và cơ chế khử xung đột nhờ địa chỉ MAC của Switch.",
            "Đánh giá chính xác hiệu năng mạng, chi phí kinh tế và đề xuất được mô hình phân tầng Switch - Hub tối ưu."
        ],
        [
            "3. Kỹ năng thực hành kết nối mạng",
            "Cắm giắc RJ45 sai cách hoặc lúng túng khi dò quét và nhập mật khẩu Wi-Fi.",
            "Thực hiện được thao tác cắm cáp RJ45 và kết nối Wi-Fi trên 1 thiết bị dưới sự hướng dẫn.",
            "Tự thao tác thành thạo kết nối mạng có dây và không dây trên nhiều hệ điều hành (Windows, Android, iOS).",
            "Thao tác thuần thục, giải quyết được sự cố kết nối (sai mật khẩu, lỏng cáp, IP conflict) và hướng dẫn được cho bạn khác."
        ],
        [
            "4. Vận dụng thiết kế sơ đồ mạng",
            "Chưa hình dung được cách kết nối các thiết bị mạng với nhau.",
            "Vẽ được sơ đồ mạng gia đình đơn giản với 1 Modem Router Wi-Fi.",
            "Thiết kế được sơ đồ mạng trường học hợp lý gồm Modem, Router, Switch tầng và WAP.",
            "Đề xuất mô hình mạng tối ưu về băng thông, độ chịu tải và vùng phủ sóng (Mesh Wi-Fi, Core Switch, Router cân bằng tải)."
        ]
    ]
    engine.add_comparison_table(headers_rubric, rows_rubric)

    # V. HƯỚNG DẪN GIẢI CHI TIẾT TOÀN BỘ CÂU HỎI SGK VÀ SGV
    engine.add_section_header("V", "Hướng dẫn giải chi tiết câu hỏi & bài tập SGK - SGV")

    engine.add_callout_box(
        "HOẠT ĐỘNG 1 (SGK TRANG 14): HUB HAY SWITCH?",
        "• Câu hỏi: Hub hay switch, thiết bị nào dễ gây ra xung đột tín hiệu hơn? Khi nào nên dùng hub, khi nào nên dùng switch?\n"
        "• Lời giải chi tiết từ Ban tác giả SGV:\n"
        "- Thiết bị dễ gây xung đột hơn: HUB. Khi 1 máy gửi dữ liệu qua cổng của hub, tín hiệu sẽ bị phát tán ra toàn bộ tất cả các cổng còn lại (broadcast). Nếu hai hay nhiều máy đồng thời gửi tín hiệu, các dao động điện sẽ va chạm nhau trên đường truyền chung gây xung đột (collision) làm hỏng gói tin, buộc các máy phải dừng lại và gửi lại từ đầu, làm nghẽn mạng.\n"
        "- Switch không gây xung đột: Switch đọc địa chỉ MAC đích của khung dữ liệu và chỉ thiết lập kênh truyền riêng biệt tạm thời giữa cổng nguồn và cổng đích. Mỗi cổng của switch là một miền xung đột riêng biệt, các cặp cổng khác nhau truyền đồng thời hoàn toàn độc lập.\n"
        "- Khi nào nên dùng Hub: Khi mạng chỉ có rất ít máy (mạng gia đình 2 - 3 máy tính), nhu cầu lưu lượng mạng thấp và muốn tiết kiệm chi phí tối đa (hub rẻ hơn switch).\n"
        "- Khi nào nên dùng Switch: Khi mạng có từ vài chục đến hàng trăm máy (trường học, doanh nghiệp), yêu cầu tốc độ cao và truyền dữ liệu liên tục; thậm chí dùng mạng phân tầng nhiều switch kết nối với nhau."
    )

    engine.add_callout_box(
        "HOẠT ĐỘNG 2 (SGK TRANG 15): ĐIỂM TRUY CẬP KHÔNG DÂY (WAP) LÀ GÌ?",
        "• Ý nghĩa của WAP:\n"
        "- WAP (Wireless Access Point - Điểm truy cập không dây) là thiết bị thu phát sóng Wi-Fi (chuẩn IEEE 802.11) đóng vai trò làm đầu mối kết nối các thiết bị đầu cuối không dây (smartphone, laptop, máy tính bảng) vào mạng LAN có dây.\n"
        "- Nhờ có WAP, người dùng có thể di chuyển tự do trong vùng phủ sóng mà vẫn duy trì kết nối mạng ổn định, không phải kéo dây cáp rườm rà tới từng chỗ ngồi, tiết kiệm chi phí lắp đặt hạ tầng mạng."
    )

    engine.add_callout_box(
        "HOẠT ĐỘNG 3 (SGK TRANG 16): KẾT NỐI HAI LAN QUA INTERNET BẰNG HUB/SWITCH ĐƯỢC KHÔNG?",
        "• Câu hỏi: Có thể sử dụng hub hay switch để kết nối hai máy tính thuộc hai LAN khác nhau qua Internet được không?\n"
        "• Lời giải chi tiết từ Ban tác giả SGV:\n"
        "- KHÔNG THỂ! Hub và Switch chỉ hoạt động trong phạm vi một mạng cục bộ (LAN) dựa vào cáp mạng vật lý trực tiếp và địa chỉ MAC. Địa chỉ MAC không có tính phân cấp và không thể định tuyến qua không gian hàng nghìn kilomet trên mạng viễn thông toàn cầu.\n"
        "- Để kết nối liên mạng giữa các LAN qua Internet, bắt buộc phải sử dụng BỘ ĐỊNH TUYẾN (ROUTER). Router hoạt động ở tầng mạng, sử dụng địa chỉ logic IP và các thuật toán chọn đường (routing algorithm) để dẫn đường gói tin đi qua hàng loạt router trung chuyển cho đến khi tới đúng LAN nhận."
    )

    engine.add_callout_box(
        "HOẠT ĐỘNG 4 (SGK TRANG 17): MÁY TÍNH CÓ SỬ DỤNG TRỰC TIẾP TÍN HIỆU ĐƯỜNG TRUYỀN ĐIỆN THOẠI ĐƯỢC KHÔNG?",
        "• Câu hỏi: Máy tính có thể sử dụng trực tiếp tín hiệu điện thoại hay không?\n"
        "• Lời giải chi tiết:\n"
        "- KHÔNG THỂ! Máy tính chỉ hiểu và xử lý tín hiệu số (digital) bao gồm các mức điện áp đại diện cho các giá trị nhị phân logic 0 hoặc 1. Trong khi đó, đường truyền dây điện thoại truyền tín hiệu tương tự (analog) là các dao động sóng điện áp liên tục thể hiện âm thanh; còn cáp quang truyền các xung ánh sáng.\n"
        "- Do đó, bắt buộc phải có MODEM (Modulator/Demodulator) đặt ở giữa: Đầu gửi thực hiện điều chế (Modulation) chuyển đổi số sang tương tự; Đầu nhận thực hiện giải điều chế (Demodulation) chuyển tương tự về dạng số ban đầu cho máy tính."
    )

    engine.add_callout_box(
        "CÂU HỎI CỦNG CỐ 1, 2, 3 (SGK TRANG 18)",
        "• Câu 1 (So sánh Hub, Switch, WAP):\n"
        "  - Giống nhau: Đều là các thiết bị kết nối mạng cục bộ (LAN), giúp truyền tải dữ liệu giữa các thiết bị đầu cuối.\n"
        "  - Khác nhau:\n"
        "    + Hub: Phát tán tín hiệu đến mọi cổng, nguy cơ xung đột tín hiệu cao, dùng cáp có dây.\n"
        "    + Switch: Chuyển tiếp tín hiệu đúng cổng đích theo địa chỉ MAC, không gây xung đột giữa các luồng truyền, dùng cáp có dây.\n"
        "    + WAP: Thu phát dữ liệu bằng sóng vô tuyến điện (Wi-Fi), cho phép các thiết bị di động kết nối không dây vào mạng LAN.\n"
        "• Câu 2 (Cách thức hoạt động của Router và ý nghĩa từ 'định tuyến'):\n"
        "  - Cách thức: Router nằm ở vùng biên giữa các mạng LAN và mạng WAN/Internet. Khi nhận được gói tin từ cổng LAN hoặc cổng WAN, Router đọc địa chỉ IP đích, tra cứu trong bảng định tuyến (routing table) để quyết định chọn cổng WAN nào tối ưu nhất gửi gói tin đi tiếp.\n"
        "  - Ý nghĩa 'định tuyến' (routing): Nghĩa đen là 'chọn đường', tức là tìm và quyết định lộ trình chuyển tiếp gói tin từ mạng nguồn đi qua các mạng trung gian đến đúng mạng đích một cách nhanh chóng và tin cậy nhất.\n"
        "• Câu 3 (Chức năng Modem và các loại modem):\n"
        "  - Chức năng: Chuyển đổi qua lại giữa tín hiệu số (digital) trong mạng LAN và tín hiệu tương tự (analog) hoặc quang trên đường truyền viễn thông ngoài Internet.\n"
        "  - Các loại modem: Modem quay số (Dial-up - cáp điện thoại tốc độ chậm), Modem ADSL (cáp đồng băng thông rộng tần số cao), Modem quang (chuyển đổi tín hiệu số sang xung ánh sáng trên sợi quang), Modem GSM (gắn thẻ SIM để thu phát Internet di động qua sóng 3G, 4G, 5G)."
    )

    engine.add_callout_box(
        "CÂU HỎI CỦNG CỐ TRANG 20: VÌ SAO PHÒNG THỰC HÀNH DÙNG CÁP MẠNG?",
        "• Câu hỏi: Kết nối không dây tiện hơn kết nối có dây rất nhiều. Tại sao các máy tính ở phòng thực hành lại dùng cáp mạng?\n"
        "• Lời giải toàn diện từ Ban tác giả SGV:\n"
        "1. Độ ổn định và băng thông: Cáp mạng UTP nối switch cung cấp tốc độ cao (1 Gbps ổn định) cho từng máy, không bị ảnh hưởng bởi can nhiễu sóng vô tuyến hay vật cản tường bê tông.\n"
        "2. Giới hạn truy cập đồng thời của Wi-Fi: Mỗi thiết bị WAP thông thường chỉ chịu tải tốt từ 20 - 30 kết nối đồng thời. Trong phòng thực hành có 40 - 50 máy tính cùng tải dữ liệu nặng hoặc thi trực tuyến, sóng Wi-Fi sẽ bị nghẽn mạng nghiêm trọng (packet loss, độ trễ cao).\n"
        "3. Trang bị phần cứng máy để bàn (PC): Hầu hết máy tính để bàn PC trong trường học trang bị sẵn cổng mạng LAN RJ45 onboard. Để dùng Wi-Fi phải mua thêm card cắm PCI hoặc USB Wi-Fi cho từng máy, gây tốn kém chi phí bảo trì và dễ bị học sinh tháo rút thất lạc."
    )

    engine.add_callout_box(
        "LUYỆN TẬP 1 & 2 (SGK TRANG 20)",
        "• Câu 1: Muốn kết nối các máy tính trong phạm vi gia đình thành một mạng, nên dùng loại thiết bị kết nối nào?\n"
        "- Giải pháp tối ưu: Sử dụng một ROUTER WI-FI (thường do nhà mạng cung cấp dạng Modem Router Wi-Fi tích hợp sẵn). Thiết bị này vừa làm modem chuyển đổi tín hiệu quang, vừa cấp phát địa chỉ IP nội bộ, vừa phát sóng Wi-Fi cho điện thoại, máy tính bảng, vừa có 4 cổng LAN cắm dây cho TV thông minh hoặc PC cố định.\n"
        "- Nếu nhà cao tầng (2 - 3 tầng) hoặc diện tích rộng bị tường bê tông cản sóng: Bố trí thêm các bộ phụ Wireless Access Point (WAP) hoặc hệ thống Mesh Wi-Fi kết nối dây cáp mạng về Router chính để phủ sóng đều khắp nhà.\n"
        "• Câu 2: Máy tính xách tay không có SIM, làm thế nào để kết nối Internet qua mạng điện thoại di động?\n"
        "- Cách 1 (Phổ biến nhất): Sử dụng tính năng 'Điểm phát sóng di động' (Personal Hotspot / Wi-Fi Hotspot) trên điện thoại smartphone (đã có đăng ký 4G/5G) để phát Wi-Fi, sau đó dùng laptop kết nối vào mạng Wi-Fi đó.\n"
        "- Cách 2: Sử dụng bộ phát Wi-Fi di động dùng SIM (Modem Router GSM 4G di động) hoặc USB D-Com 4G cắm trực tiếp vào cổng USB laptop.\n"
        "- Cách 3: Kết nối điện thoại với laptop qua dây cáp sạc USB và bật chế độ 'Chia sẻ mạng qua USB' (USB Tethering)."
    )

    engine.add_callout_box(
        "VẬN DỤNG 1 & 2 (SGK TRANG 20)",
        "• Câu 1: Khảo sát và vẽ sơ đồ mạng trường học:\n"
        "- Sơ đồ kiến trúc chuẩn mạng trường học:\n"
        "  Đường cáp quang ISP -> Modem quang -> Router chính (phòng Server) -> Core Switch (Bộ chuyển mạch trung tâm) -> Các Switch nhánh tầng tại Phòng thực hành Tin học (nối cáp RJ45 đến 40-50 máy PC) và Văn phòng trường -> Cáp mạng dẫn đến các WAP (Wi-Fi Access Point) gắn trần tại hành lang các dãy phòng học để giáo viên, học sinh truy cập mạng không dây.\n"
        "• Câu 2: Truy cập Internet qua Wi-Fi trên xe khách đường dài:\n"
        "- Thực tế: Hoàn toàn có thể và đang được triển khai rất rộng rãi trên các xe Limousine, xe khách giường nằm.\n"
        "- Cơ chế hoạt động: Trên xe được lắp đặt một thiết bị MODEM GSM ROUTER 4G/5G chuyên dụng (có cắm SIM data dung lượng lớn của Viettel, VinaPhone,...). Thiết bị này lấy nguồn điện từ hệ thống ắc-quy 12V/24V của xe, liên tục thu nhận sóng di động từ các trạm BTS dọc tuyến quốc lộ, giải điều chế và phát lại sóng Wi-Fi cục bộ bên trong xe để hành khách tự do kết nối lướt web, nghe nhạc."
    )

    # Lưu file
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-12")
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-03-mot-so-thiet-bi-mang-thong-dung.docx")
    engine.save(out_path)
    print(f"[OK] Đã tạo thành công file Kế hoạch bài dạy Word: {out_path}")

if __name__ == "__main__":
    create_lop12_bai03_document()
