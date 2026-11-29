# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 8: Mạng máy tính trong cuộc sống hiện đại
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm phát triển phẩm chất - năng lực
và toàn bộ 10 bài tập SBT được biên soạn công phu kèm đáp án tác giả và phân tích sư phạm chuyên sâu.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_bai08_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 10 - Bài 8",
        subtitle="Mạng máy tính trong cuộc sống hiện đại"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 8",
        lesson_name="Mạng máy tính trong cuộc sống hiện đại",
        topic="Chủ đề 2: Mạng máy tính và Internet",
        duration="02 tiết (90 phút)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Phân biệt được mạng cục bộ (LAN) và mạng diện rộng (WAN) dựa trên các tiêu chí: quy mô địa lý, phương thức kết nối vật lý/không dây, và quyền sở hữu.", "•")
    engine.add_paragraph_body("Hiểu rõ bản chất của Internet là mạng diện rộng (WAN) quy mô toàn cầu, không thuộc quyền sở hữu của bất kỳ một quốc gia hay cá nhân đơn lẻ nào; được điều phối bởi các tổ chức kỹ thuật mở (ICANN, IETF) và kết nối qua các nhà cung cấp dịch vụ Internet (ISP).", "•")
    engine.add_paragraph_body("Trình bày được khái niệm, ưu thế vượt trội và các mô hình dịch vụ cơ bản của Điện toán đám mây (Cloud Computing): Phần mềm dịch vụ (SaaS), Nền tảng dịch vụ (PaaS), Hạ tầng dịch vụ (IaaS).", "•")
    engine.add_paragraph_body("Nắm vững khái niệm Internet vạn vật (Internet of Things - IoT): mạng lưới kết nối máy tính và các thiết bị thông minh nhằm tự động thu thập và xử lý dữ liệu diện rộng.", "•")
    engine.add_paragraph_body("Phân tích được hoạt động của các hệ thống IoT điển hình trong đời sống (IP Camera thông minh, nhà thông minh Smart Home, hệ thống cảnh báo sớm thiên tai và ứng dụng y tế số).", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa - Sử dụng và quản lý các phương tiện CNTT-TT): Nhận diện đúng các thành phần mạng cơ bản, phân biệt được mạng có dây và mạng không dây Wi-Fi; biết cách khai thác các dịch vụ lưu trữ đám mây và ứng dụng số trực tuyến an toàn.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc - Giải quyết vấn đề với sự trợ giúp của CNTT-TT): Đánh giá được ưu thế của các giải pháp công nghệ mới (như chuyển đổi từ camera analog sang IP Camera thông minh, chuyển từ lưu trữ cục bộ sang lưu trữ đám mây).", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLe - Hợp tác trong môi trường số): Sử dụng thành thạo các công cụ cộng tác trực tuyến trên nền tảng đám mây (Google Drive, Docs, Zalo/Teams) trong học tập nhóm.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Chủ động tìm hiểu các xu hướng công nghệ kết nối vạn vật, xe tự lái và ứng dụng thông minh trong thực tiễn.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Chăm chỉ: Tích cực nghiên cứu tài liệu, hào hứng tham gia các hoạt động trải nghiệm, giải quyết tình huống kỹ thuật mạng.", "•")
    engine.add_paragraph_body("Trách nhiệm: Có ý thức bảo vệ tài khoản, dữ liệu cá nhân trên không gian mạng và các dịch vụ đám mây; sử dụng tài nguyên mạng văn minh và hợp pháp.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Giáo án điện tử, bài giảng PowerPoint 16:9 thiết kế đồng bộ theo nhận diện VietTeach.", bold_prefix="• 1. Giáo viên: ")
    engine.add_paragraph_body("Mô hình minh họa mạng (hoặc thiết bị mạng thực tế: Switch, Router Wi-Fi, IP Camera thông minh) và các video phóng sự ngắn về IoT trong nông nghiệp, thành phố thông minh và xe tự hành.", bold_prefix="• ")
    engine.add_paragraph_body("Phiếu học tập số 1 (So sánh mạng LAN và WAN), Phiếu học tập số 2 (Phân loại dịch vụ đám mây và thiết bị IoT).", bold_prefix="• ")
    engine.add_paragraph_body("Sách giáo khoa Tin học 10 (KNTT), Sách bài tập Tin học 10 (KNTT - Bài 8).", bold_prefix="• 2. Học sinh: ")
    engine.add_paragraph_body("Điện thoại thông minh hoặc máy tính bảng/laptop có kết nối Internet để trải nghiệm trực tiếp các dịch vụ đám mây và làm bài tập trắc nghiệm tương tác.", bold_prefix="• ")

    # III. TIẾN TRÌNH DẠY HỌC CHI TIẾT
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động: Một buổi sáng số hóa trong thời đại kết nối (10 phút)")
    engine.add_paragraph_body("Tạo tâm thế hứng thú học tập, kích hoạt trải nghiệm thực tế của học sinh về sự hiện diện của mạng máy tính, dịch vụ đám mây và các thiết bị thông minh xung quanh đời sống.", "a) Mục tiêu:")
    engine.add_paragraph_body("Giáo viên chiếu tình huống: 'Bạn Nam thức dậy vào buổi sáng: Chuông báo thức điện thoại reo, mở ứng dụng thời tiết xem dự báo mưa nắng trong ngày, nhắn tin vào nhóm Zalo học tập của lớp, và camera gắn ở cổng nhà tự động gửi thông báo đến điện thoại của bố mẹ khi có người giao báo đến.'\nCâu hỏi: Những hoạt động thường nhật trên của gia đình bạn Nam đang sử dụng những công nghệ mạng và dịch vụ số nào?", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh nêu được các công nghệ liên quan: Mạng Wi-Fi gia đình (LAN), Mạng 4G/Internet (WAN), Ứng dụng Zalo/thời tiết (Cloud), Camera thông minh (IoT).", "c) Sản phẩm:")
    engine.add_paragraph_body("GV trình chiếu tình huống, yêu cầu HS thảo luận nhanh theo cặp đôi trong 2 phút.\nĐại diện 2 học sinh phát biểu ý kiến, các bạn khác bổ sung.\nGV tổng kết, chỉ ra rằng chúng ta đang sống trong một thế giới được kết nối chặt chẽ bởi mạng máy tính, điện toán đám mây và IoT, từ đó chính thức dẫn dắt vào Bài 8.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (45 phút)")
    
    # 2.1 Mạng LAN và WAN
    engine.add_paragraph_body("Nhiệm vụ 1: Tìm hiểu Mạng cục bộ (LAN), Mạng diện rộng (WAN) và Internet (18 phút)", bold_prefix="2.1. ")
    engine.add_paragraph_body("Học sinh đọc SGK mục 1 và quan sát bảng so sánh trên slide để làm rõ các khái niệm:", "a) Hướng dẫn tìm hiểu:")
    
    headers_lan_wan = ["Tiêu chí so sánh", "Mạng cục bộ (LAN)", "Mạng diện rộng (WAN)", "Mạng toàn cầu (Internet)"]
    rows_lan_wan = [
        ["Tên viết tắt & Đầy đủ", "LAN (Local Area Network)", "WAN (Wide Area Network)", "Internet (Mạng của các mạng)"],
        ["Phạm vi địa lý", "Nhỏ hẹp: trong một phòng, một tầng, một tòa nhà, cơ quan, trường học.", "Rộng lớn: liên quận huyện, tỉnh thành, quốc gia hoặc toàn cầu.", "Quy mô toàn cầu, bao phủ khắp thế giới."],
        ["Phương thức kết nối", "Dùng cáp mạng (UTP, cáp quang nội bộ) hoặc không dây (WLAN / Wi-Fi).", "Kết hợp nhiều mạng LAN hoặc máy tính riêng lẻ qua đường truyền viễn thông trung gian.", "Liên kết hàng triệu mạng qua cáp quang biển, vệ tinh, trạm định tuyến quốc tế."],
        ["Quyền sở hữu", "Thuộc quyền sở hữu của một cá nhân, trường học, doanh nghiệp cụ thể.", "Thường không thuộc sở hữu của một cá nhân; chia sẻ hạ tầng nhiều nhà viễn thông.", "HOÀN TOÀN KHÔNG CÓ CHỦ SỞ HỮU DUY NHẤT. Vận hành theo nguyên tắc mở, tự nguyện."],
        ["Tốc độ & Độ ổn định", "Băng thông rất cao (100Mbps - 10Gbps), độ trễ cực thấp, đường truyền rất ổn định.", "Tốc độ và độ ổn định phụ thuộc vào các trạm viễn thông trung gian.", "Đường truyền có thể biến động do dữ liệu phải đi qua nhiều nút mạng quốc tế."]
    ]
    engine.add_comparison_table(headers_lan_wan, rows_lan_wan)

    engine.add_callout_box(
        "TÌNH HUỐNG SƯ PHẠM ĐIỂN HÌNH (SBT 8.2 & 8.3)",
        "1. Bài toán ghép 2 phòng máy thực hành (SBT 8.2): Nếu trường có 2 phòng máy cạnh nhau, mỗi phòng là một mạng LAN:\n"
        "   - Trường hợp 1: Nếu nối thiết bị mạng (Switch/HUB/Wi-Fi) của 2 phòng qua một Switch/HUB trung gian thì hai phòng nhập thành một mạng LAN lớn hơn của trường.\n"
        "   - Trường hợp 2: Nếu mỗi phòng kết nối độc lập ra Internet và truyền dữ liệu cho nhau thông qua Internet thì ta có mạng WAN.\n"
        "2. Bản chất sở hữu Internet (SBT 8.3): Không có bất kỳ quốc gia nào (kể cả Mỹ) hay tổ chức nào làm chủ sở hữu Internet. Internet có các tổ chức điều phối kỹ thuật mở (như ICANN phân bổ IP/tên miền, IETF chuẩn hóa giao thức). Các thành viên tự nguyện tham gia và kết nối qua các nhà mạng ISP."
    )

    # 2.2 Điện toán đám mây
    engine.add_paragraph_body("Nhiệm vụ 2: Khám phá Điện toán đám mây (Cloud Computing) (15 phút)", bold_prefix="2.2. ")
    engine.add_paragraph_body("GV đặt câu hỏi: Trước đây khi muốn soạn thảo văn bản hay lưu ảnh, em phải cài Microsoft Office và mua ổ cứng USB. Ngày nay, em dùng Google Docs và Google Photos trên trình duyệt mà không cần cài đặt hay mang theo USB. Đó chính là điện toán đám mây!", "a) Tiếp cận khái niệm:")
    engine.add_paragraph_body("Điện toán đám mây là mô hình cung cấp các tài nguyên máy tính (phần mềm, lưu trữ, năng lực xử lý) qua Internet dưới hình thức thuê bao dịch vụ. Người dùng có thể sử dụng từ xa ở bất cứ đâu có mạng Internet mà không cần tự đầu tư máy chủ.", "b) Khái niệm chuẩn:")
    engine.add_paragraph_body("Phân loại các tầng dịch vụ điện toán đám mây cơ bản:", "c) Các mô hình dịch vụ:")
    engine.add_paragraph_body("Phần mềm như một dịch vụ (SaaS - Software as a Service): Người dùng thuê bao sử dụng trực tiếp ứng dụng phần mềm chạy trên máy chủ đám mây (Gmail, Google Docs, Office 365, Canva, Zalo, Zoom).", "•")
    engine.add_paragraph_body("Nền tảng như một dịch vụ (PaaS - Platform as a Service): Cung cấp môi trường máy chủ và công cụ lập trình sẵn có để phát triển ứng dụng (Google App Engine, Firebase, Heroku).", "•")
    engine.add_paragraph_body("Hạ tầng như một dịch vụ (IaaS - Infrastructure as a Service): Cung cấp máy chủ ảo, dung lượng ổ đĩa và mạng máy tính thô (Amazon Web Services EC2, Google Compute Engine, Microsoft Azure).", "•")

    engine.add_callout_box(
        "PHÂN TÍCH BẢN CHẤT DỊCH VỤ ĐÁM MÂY (SBT 8.4 & 8.5)",
        "• Tại sao Web-mail (Gmail) là dịch vụ đám mây (SBT 8.4)? Vì người dùng thuê bao dịch vụ phần mềm thư điện tử chạy trên máy chủ của Google qua Internet. Ngược lại, xem báo điện tử chỉ là đọc dữ liệu web, không phải thuê bao dịch vụ. Nhắn tin SMS chạy trên mạng viễn thông GSM không cần Internet.\n"
        "• Gọi điện miễn phí qua Zalo, Messenger, Viber có phải dịch vụ đám mây không (SBT 8.5)? CHẮC CHẮN LÀ CÓ. Trong trường hợp này, người dùng đang thuê bao và vận hành phần mềm liên lạc chạy trên hệ thống máy chủ đám mây của nhà cung cấp trên nền Internet, dù người dùng không phải trả phí trực tiếp (mô hình Freemium)."
    )

    # 2.3 Internet vạn vật (IoT)
    engine.add_paragraph_body("Nhiệm vụ 3: Tìm hiểu Internet vạn vật (IoT) và Thiết bị thông minh (12 phút)", bold_prefix="2.3. ")
    engine.add_paragraph_body("Internet vạn vật (IoT) là mạng kết nối máy tính và các thiết bị thông minh tích hợp cảm biến nhằm tự động thu thập và xử lý dữ liệu trên diện rộng mà không cần sự can thiệp thủ công liên tục của con người.", "a) Khái niệm IoT:")
    engine.add_paragraph_body("Cấu trúc của một hệ thống IoT điển hình gồm 3 thành phần chính: (1) Cảm biến thu nhận dữ liệu thực tế -> (2) Bộ vi xử lý phân tích và số hóa -> (3) Kết nối mạng Internet truyền dữ liệu và nhận lệnh hành động tức thời.", "b) Cấu trúc 3 thành phần:")

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập: Phân tích kỹ thuật và Xử lý tình huống (20 phút)")
    engine.add_paragraph_body("Khắc sâu kiến thức lý thuyết thông qua các bài tập trắc nghiệm và bài toán phân tích so sánh kỹ thuật.", "a) Mục tiêu:")
    engine.add_paragraph_body("Giáo viên tổ chức cho học sinh giải quyết phiếu học tập gồm các câu hỏi trắc nghiệm khách quan chuẩn GDPT 2018 (tương ứng SBT 8.1, 8.4, 8.6) và phân tích so sánh chuyển đổi công nghệ camera an ninh (SBT 8.7).", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh hoàn thành phiếu trả lời, bảo vệ phương án đã chọn trước lớp.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV chia lớp thành 4 nhóm tương ứng 4 tổ. Mỗi nhóm thảo luận và hoàn thiện câu trả lời trong 7 phút. Đại diện nhóm lên thuyết trình, giáo viên chốt đáp án chuẩn.", "d) Tổ chức thực hiện:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng: Khảo sát thực tế công nghệ số trong đời sống (15 phút)")
    engine.add_paragraph_body("Phát triển năng lực vận dụng tri thức công nghệ vào khảo sát đời sống thực tiễn và nhận biết vai trò của CNTT trong giải quyết các thách thức xã hội.", "a) Mục tiêu:")
    engine.add_paragraph_body("Học sinh thực hiện nhiệm vụ khảo sát (tương ứng SBT 8.8, 8.9, 8.10):\n1. Kể tên các dịch vụ đám mây đặt xe, thương mại điện tử em và gia đình đang dùng.\n2. Phân tích vai trò của mạng máy tính và ứng dụng IoT trong công tác phòng chống dịch bệnh (Bluezone, PC-Covid, khai báo y tế điện tử, bản đồ dịch tễ).\n3. Đề xuất một ý tưởng ứng dụng IoT trong trường học (như điểm danh thông minh bằng nhận diện khuôn mặt, tưới cây tự động trong vườn trường).", "b) Nội dung:")
    engine.add_paragraph_body("Bản báo cáo khảo sát ngắn dạng sơ đồ tư duy hoặc slide thuyết trình của nhóm học sinh.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV giao nhiệm vụ dự án nhỏ theo nhóm, học sinh thực hiện trên lớp và hoàn thiện tại nhà, nộp sản phẩm qua Google Classroom/Drive của lớp.", "d) Tổ chức thực hiện:")

    # IV. RUBRIC ĐÁNH GIÁ THEO CV 5512
    engine.add_section_header("IV", "Bảng tiêu chí đánh giá năng lực theo Công văn 5512")
    
    rubric_headers = ["Tiêu chí đánh giá", "Mức 1 (Chưa đạt)", "Mức 2 (Đạt)", "Mức 3 (Khá)", "Mức 4 (Tốt)"]
    rubric_rows = [
        [
            "Phân biệt mạng LAN, WAN và bản chất Internet",
            "Chưa phân biệt được mạng LAN và WAN; nhầm lẫn Internet thuộc sở hữu của một quốc gia.",
            "Nêu được định nghĩa LAN và WAN; hiểu Internet là mạng toàn cầu nhưng chưa giải thích được cơ chế kết nối qua ISP.",
            "Phân biệt rõ ràng tiêu chí quy mô, kết nối và sở hữu giữa LAN và WAN; hiểu tính phi tập trung của Internet.",
            "Giải thích xuất sắc các tình huống mạng thực tế (như ghép 2 phòng máy); phân tích thấu đáo vai trò của ICANN, IETF và ISP."
        ],
        [
            "Hiểu và nhận diện Điện toán đám mây",
            "Không hiểu bản chất dịch vụ đám mây, nhầm lẫn việc xem tin tức web là điện toán đám mây.",
            "Nêu được khái niệm điện toán đám mây; nhận diện được các dịch vụ quen thuộc như Google Drive, Gmail.",
            "Phân tích được tính chất thuê bao dịch vụ qua Internet; hiểu vì sao gọi điện qua Zalo/Messenger là dịch vụ đám mây.",
            "Phân biệt thành thạo 3 mô hình dịch vụ SaaS, PaaS, IaaS; đánh giá được hiệu quả kinh tế và an toàn thông tin khi ứng dụng Cloud."
        ],
        [
            "Hiểu bản chất và phân tích hệ thống IoT",
            "Chưa nêu được định nghĩa IoT hoặc nhầm IoT là mạng máy tính thông thường.",
            "Nêu được khái niệm IoT; kể tên được một vài thiết bị thông minh (IP Camera, Smart TV).",
            "Trình bày được 3 thành phần của hệ thống IoT (cảm biến, vi xử lý AI, kết nối mạng); hiểu cơ chế hoạt động của IP Camera.",
            "Phân tích sâu sắc bước nhảy vọt công nghệ giữa camera analog truyền thống và IP Camera IoT; mở rộng phân tích các hệ thống xe tự lái và cảnh báo thiên tai."
        ],
        [
            "Vận dụng công nghệ số vào thực tiễn xã hội",
            "Thụ động, chưa liên hệ được công nghệ mạng với các tiện ích đời sống hàng ngày.",
            "Kể tên được các ứng dụng đặt xe, mua sắm online và app y tế nhưng chưa phân tích được vai trò của mạng máy tính.",
            "Chỉ ra được mối liên kết giữa mạng máy tính với công tác phòng chống dịch bệnh (khai báo y tế, bản đồ dịch tễ, truy vết Bluetooth).",
            "Đề xuất được các giải pháp sáng tạo ứng dụng IoT và đám mây trong trường học hoặc quản trị gia đình thông minh."
        ]
    ]
    engine.add_comparison_table(rubric_headers, rubric_rows)

    # V. HỆ THỐNG BÀI TẬP SÁCH BÀI TẬP (SBT 8.1 - 8.10)
    engine.add_section_header("V", "Hệ thống bài tập Sách bài tập (SBT Tin học 10 KNTT - Trang 18-20)")

    sbt_exercises = [
        {
            "num": "8.1",
            "title": "Bài tập 8.1 (Trang 18) - Nhận biết định nghĩa chuẩn của mạng cục bộ (LAN)",
            "question": (
                "Phát biểu nào dưới đây là đúng?\n"
                "A. Mạng LAN là mạng mà các máy tính được kết nối trực tiếp với nhau qua cáp truyền tín hiệu.\n"
                "B. Mạng LAN là mạng kết nối các máy tính trong một quy mô địa lí nhỏ.\n"
                "C. Các máy tính trong mạng LAN cần được đặt trong một phòng.\n"
                "D. Mạng LAN là mạng mà các máy tính được kết nối qua cùng một bộ thu phát wifi."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG: B\n\n"
                "PHÂN TÍCH CHI TIẾT & BẢN CHẤT SƯ PHẠM:\n"
                "• Phương án B đúng hoàn toàn: Bản chất định nghĩa của Mạng cục bộ (Local Area Network - LAN) là mạng kết nối các máy tính và thiết bị trong một phạm vi quy mô địa lý nhỏ (như một gia đình, một phòng máy, một trường học hoặc một tòa nhà văn phòng). Trong mạng LAN, phương thức kết nối có thể sử dụng cáp mạng có dây hoặc sóng vô tuyến không dây (WLAN/Wi-Fi).\n"
                "• Phương án A sai vì: Mạng LAN không bắt buộc phải kết nối trực tiếp và không bắt buộc phải dùng cáp tín hiệu vật lý. Mạng LAN hiện đại ngày nay kết nối phổ biến bằng sóng không dây (Wi-Fi) hoặc kết nối gián tiếp qua thiết bị mạng trung tâm như Switch/Access Point.\n"
                "• Phương án C sai vì: Các máy tính trong mạng LAN không nhất thiết phải đặt chung trong một phòng. Một mạng LAN của trường học có thể kết nối hàng trăm máy tính đặt ở nhiều phòng học, phòng ban giám hiệu, thư viện và các dãy nhà khác nhau trong khuôn viên.\n"
                "• Phương án D sai vì: Máy tính có thể kết nối vào mạng LAN bằng cáp mạng xoắn UTP cắm vào Switch, không nhất thiết phải dùng chung một bộ thu phát Wi-Fi."
            )
        },
        {
            "num": "8.2",
            "title": "Bài tập 8.2 (Trang 18) - Tình huống ghép nối mạng thực hành giữa hai phòng máy",
            "question": (
                "Trường em có hai phòng máy thực hành cạnh nhau, các máy tính trong mỗi phòng kết nối với nhau qua một mạng LAN.\n"
                "Nếu kết nối hai phòng lại với nhau, trường hợp nào tạo ra một mạng LAN? trường hợp nào tạo ra một mạng WAN?"
            ),
            "answer": (
                "LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & HƯỚNG DẪN SƯ PHẠM:\n\n"
                "1. Trường hợp tạo ra một mạng LAN:\n"
                "   - Nếu nối các thiết bị mạng trung tâm (HUB, Switch hoặc bộ định tuyến Wi-Fi) của hai phòng máy qua một Switch hoặc HUB trung gian khác (dùng dây cáp mạng nội bộ kết nối trực tiếp trong trường), thì toàn bộ máy tính của hai phòng sẽ liên kết nội bộ trực tiếp với nhau, nhập thành một mạng LAN lớn hơn của nhà trường.\n"
                "   - Đặc điểm: Dữ liệu trao đổi trực tiếp nội bộ qua cáp mạng, không phải đi ra ngoài Internet, tốc độ truyền dẫn cực nhanh và hoàn toàn miễn phí cước viễn thông.\n\n"
                "2. Trường hợp tạo ra một mạng WAN:\n"
                "   - Nếu mỗi phòng máy đều kết nối độc lập ra Internet qua các modem riêng biệt của nhà cung cấp dịch vụ mạng (ISP), và các máy tính giữa hai phòng trao đổi dữ liệu với nhau thông qua mạng Internet (ví dụ gửi tệp qua email, chia sẻ qua đám mây, hoặc kết nối qua mạng riêng ảo VPN chạy trên Internet), thì khi đó ta có một mạng WAN.\n"
                "   - Bản chất: Mạng WAN được hình thành khi liên kết các mạng LAN cách xa nhau thông qua hệ thống kết nối viễn thông trung gian."
            )
        },
        {
            "num": "8.3",
            "title": "Bài tập 8.3 (Trang 18) - Bản chất quyền sở hữu và quản trị mạng toàn cầu Internet",
            "question": (
                "Phương án nào dưới đây là đúng?\n"
                "A. Mỹ là quốc gia sáng tạo ra Internet nên cũng là chủ sở hữu Internet. Các quốc gia khác muốn tham gia vào Internet đều phải được phép của Chính phủ Mỹ.\n"
                "B. Internet do Liên hợp quốc quản lí. Các quốc gia đều có quyền sử dụng Internet. Ai cũng có thể tự kết nối vào mạng Internet.\n"
                "C. Internet không có chủ nhưng có một tổ chức điều phối kĩ thuật và chính sách. Các tổ chức hay cá nhân tự nguyện tham gia vào Internet. Để được kết nối, họ sử dụng dịch vụ kết nối của các nhà cung cấp dịch vụ Internet.\n"
                "D. Internet được hình thành một cách tự phát, các tổ chức hay cá nhân tự thoả thuận với nhau hoặc thuê qua một nhà cung cấp dịch vụ đường truyền để kết nối với nhau."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG: C\n\n"
                "PHÂN TÍCH CHI TIẾT & BẢN CHẤT SƯ PHẠM:\n"
                "• Phương án C đúng hoàn toàn và thể hiện đúng tinh thần kiến trúc Internet: Internet là một mạng lưới toàn cầu phi tập trung (Decentralized Network). Không có một cá nhân, công ty, chính phủ hay quốc gia nào (kể cả Mỹ hay Liên Hợp Quốc) làm chủ sở hữu Internet. Thay vào đó, Internet vận hành dựa trên các tổ chức điều phối kỹ thuật và chính sách phi lợi nhuận (tiêu biểu như ICANN quản lý tên miền và địa chỉ IP toàn cầu; IETF xây dựng các chuẩn giao thức mở như TCP/IP, HTTP). Các thành viên trên thế giới tham gia hoàn toàn tự nguyện và kết nối hạ tầng thông qua các nhà cung cấp dịch vụ Internet (ISP - Internet Service Provider như VNPT, Viettel, FPT, AT&T...).\n"
                "• Phương án A sai vì: Dù tiền thân của Internet là mạng ARPANET do Bộ Quốc phòng Mỹ tài trợ nghiên cứu từ những năm 1969, nhưng khi Internet thương mại hóa và phát triển toàn cầu, Chính phủ Mỹ không sở hữu và không có quyền cấp phép cho các quốc gia khác tham gia.\n"
                "• Phương án B sai vì: Liên Hợp Quốc không quản lý hạ tầng hay vận hành Internet, và cá nhân không thể tự ý cắm nối vào mạng toàn cầu mà bắt buộc phải thông qua nhà mạng ISP.\n"
                "• Phương án D sai vì: Internet không hình thành tự phát vô chính phủ; nếu không có sự thống nhất về chuẩn giao thức kỹ thuật và phân bổ tài nguyên địa chỉ mạng thì các máy tính không thể nào tìm thấy và trao đổi dữ liệu với nhau."
            )
        },
        {
            "num": "8.4",
            "title": "Bài tập 8.4 (Trang 19) - Nhận diện dịch vụ điện toán đám mây (Cloud Computing)",
            "question": (
                "Phát biểu nào đúng?\n"
                "A. Bất cứ dịch vụ trực tuyến nào (dịch vụ tương tác qua Internet) đều là dịch vụ đám mây.\n"
                "B. Báo điện tử đăng tin tức hàng ngày là dịch vụ đám mây.\n"
                "C. Nhắn tin ngắn trên điện thoại (SMS) là sử dụng dịch vụ đám mây.\n"
                "D. Web-mail (thư điện tử trên giao diện web) là dịch vụ đám mây."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG: D\n\n"
                "PHÂN TÍCH CHI TIẾT & BẢN CHẤT SƯ PHẠM:\n"
                "• Phương án D đúng: Web-mail (như Gmail, Microsoft Outlook Web, Yahoo Mail) là một dịch vụ điện toán đám mây điển hình thuộc mô hình Phần mềm dạng dịch vụ (SaaS). Người sử dụng không cần cài đặt phần mềm máy chủ thư điện tử, không cần mua ổ cứng lưu trữ thư mà sử dụng trực tiếp qua giao diện web; toàn bộ dữ liệu email và thuật toán lọc thư rác đều được xử lý và lưu trên đám mây của nhà cung cấp.\n"
                "• Phương án A sai: Không phải mọi dịch vụ trên Internet đều là dịch vụ đám mây. Dịch vụ đám mây phải thỏa mãn tính chất cung cấp tài nguyên tính toán/lưu trữ/phần mềm theo mô hình thuê bao dịch vụ tiện ích.\n"
                "• Phương án B sai: Báo điện tử chỉ là dịch vụ cung cấp nội dung thông tin (website tin tức), người đọc chỉ truy cập đọc dữ liệu chứ không thuê bao tài nguyên tính toán hay phần mềm ứng dụng đám mây.\n"
                "• Phương án C sai: Dịch vụ tin nhắn ngắn SMS (Short Message Service) chạy trên hạ tầng báo hiệu của mạng viễn thông tế bào (GSM/2G/3G), không chạy trên nền tảng mạng Internet và hoàn toàn không sử dụng công nghệ điện toán đám mây."
            )
        },
        {
            "num": "8.5",
            "title": "Bài tập 8.5 (Trang 19) - Phân tích tính chất đám mây của cuộc gọi miễn phí qua Zalo, Messenger, Viber",
            "question": (
                "Gọi điện thoại miễn phí qua Zalo, Messenger trên Facebook hay Viber có phải là dịch vụ đám mây không? Tại sao?"
            ),
            "answer": (
                "LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & HƯỚNG DẪN SƯ PHẠM:\n\n"
                "• KHẲNG ĐỊNH: Gọi điện thoại qua Zalo, Messenger, Viber CHẮC CHẮN LÀ DỊCH VỤ ĐÁM MÂY (Cloud Computing).\n\n"
                "• GIẢI THÍCH TẠI SAO:\n"
                "  1. Bản chất kiến trúc: Để thực hiện được cuộc gọi thoại/video trực tuyến giữa hai hay nhiều người, luồng dữ liệu âm thanh và hình ảnh không truyền trực tiếp qua cáp điện thoại analog truyền thống mà phải được nén, mã hóa và truyền tải thông qua hệ thống máy chủ trung gian (VoIP Server / Media Gateway) được đặt trên đám mây của nhà cung cấp (VNG, Meta, Rakuten).\n"
                "  2. Bản chất dịch vụ: Người sử dụng đang thực hiện 'thuê bao' và sử dụng tài nguyên phần mềm ứng dụng viễn thông trên nền Internet của nhà cung cấp.\n"
                "  3. Vấn đề chi phí: Mặc dù người dùng cuối không phải trả tiền trực tiếp cho mỗi phút gọi (được miễn phí cuộc gọi), nhưng đây là mô hình kinh doanh dịch vụ Freemium. Nhà cung cấp dịch vụ bù đắp chi phí vận hành máy chủ đám mây thông qua các dịch vụ quảng cáo, tài khoản doanh nghiệp hoặc bán các tiện ích số đi kèm. Dù miễn phí hay trả tiền thì về mặt kiến trúc kỹ thuật, đây hoàn toàn là dịch vụ điện toán đám mây (SaaS)."
            )
        },
        {
            "num": "8.6",
            "title": "Bài tập 8.6 (Trang 19) - Khái niệm cốt lõi của Internet vạn vật (IoT)",
            "question": (
                "Phát biểu nào đúng?\n"
                "A. IoT là mạng kết nối các thiết bị thông minh thông qua mạng Internet nhằm thu thập dữ liệu trên phạm vi toàn cầu.\n"
                "B. IoT là mạng của các thiết bị thông minh nhằm thu thập và xử lí dữ liệu tự động.\n"
                "C. IoT là mạng của các thiết bị tiếp nhận tín hiệu.\n"
                "D. IoT là mạng của các máy tính, nhằm trao đổi dữ liệu với nhau."
            ),
            "answer": (
                "ĐÁP ÁN ĐÚNG: B\n\n"
                "PHÂN TÍCH CHI TIẾT & BẢN CHẤT SƯ PHẠM:\n"
                "• Phương án B đúng chính xác bản chất: IoT (Internet of Things) là mạng lưới liên kết các thiết bị thông minh (được tích hợp cảm biến, bộ vi xử lý và phần mềm) nhằm tự động thu thập và xử lý dữ liệu phục vụ các mục đích điều khiển, tối ưu hóa cuộc sống mà không cần sự can thiệp thủ công liên tục của con người.\n"
                "• Phương án A chưa chuẩn: Không phải bất cứ mạng IoT nào cũng phải kết nối qua mạng Internet công cộng và có phạm vi toàn cầu. Nhiều hệ thống IoT công nghiệp (IIoT) hoặc hệ thống Smart Home chỉ kết nối và xử lý dữ liệu tự động trong phạm vi mạng cục bộ gia đình (Local IoT qua sóng Zigbee, Z-Wave, BLE) để đảm bảo tốc độ và bảo mật, không nhất thiết phải đưa dữ liệu lên toàn cầu.\n"
                "• Phương án C sai: Tiếp nhận tín hiệu mới chỉ là giai đoạn đầu vào của cảm biến. Nếu thiết bị chỉ nhận tín hiệu mà không có khả năng số hóa, tính toán và truyền dữ liệu cho nhau thì không thể tạo thành một hệ thống IoT.\n"
                "• Phương án D sai: Đây là định nghĩa cổ điển của mạng máy tính thông thường (Computer Network), không làm nổi bật được đặc trưng của 'vạn vật thông minh' (Things) có gắn cảm biến trong IoT."
            )
        },
        {
            "num": "8.7",
            "title": "Bài tập 8.7 (Trang 19-20) - Phân tích chuyển đổi công nghệ: Hệ thống IP Camera thông minh",
            "question": (
                "Camera an ninh trước đây thường hiển thị hình ảnh trực tiếp lên màn hình giám sát và ghi hình liên tục vào đĩa cứng máy tính để lúc cần có thể xem lại.\n"
                "Ngày nay các gia đình thường dùng IP camera có gắn thẻ nhớ và có kết nối với Internet. Chúng hoạt động như sau:\n"
                "- Camera có bộ xử lí, luôn phân tích hình ảnh nhận được, chỉ khi nào thấy ảnh động mới ghi hình và lưu thành từng clip ngắn khoảng vài phút. Nếu thẻ đã đầy thì camera tự động xoá clip cũ nhất để lấy chỗ cho clip mới.\n"
                "- Người sử dụng cài đặt trên điện thoại thông minh một app giám sát.\n"
                "- Trong chế độ trực tuyến (online), có thể đặt chế độ cảnh báo online, khi nào có ảnh động thì camera gửi cảnh báo về điện thoại di động. Khi thấy có cảnh báo, nếu muốn xem, người sử dụng chọn chế độ xem, video được gửi tới điện thoại.\n"
                "- Trong chế độ ngoại tuyến (offline), lúc mở app, người sử dụng sẽ thấy danh sách các clip theo trình tự thời gian, có thể mở để xem.\n\n"
                "Hệ thống camera an ninh này có phải là hệ thống IoT không? Vì sao? Em hãy nêu lợi ích của nó so với giải pháp trước đây (dùng máy tính tại chỗ ghi hình vào ổ cứng và mở máy tính để xem lại video)."
            ),
            "answer": (
                "LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & HƯỚNG DẪN SƯ PHẠM:\n\n"
                "1. Khẳng định: Hệ thống IP Camera an ninh gia đình này CHÍNH LÀ MỘT HỆ THỐNG IoT.\n"
                "   - Giải thích vì sao: Hệ thống hội tụ đầy đủ các tiêu chí cốt lõi của IoT:\n"
                "     + Thiết bị thông minh: Bản thân IP Camera là một thiết bị số độc lập, tích hợp cảm biến quang học và bộ vi xử lý riêng (Embedded CPU).\n"
                "     + Thu thập và xử lý tự động: Camera không ghi hình thụ động mà có thuật toán phân tích hình ảnh (Computer Vision / AI Detection); chỉ khi phát hiện khung cảnh có biến đổi (chuyển động có nghĩa) thì mới kích hoạt ghi hình và tự động quản lý bộ nhớ xoay vòng (xoá clip cũ khi thẻ đầy).\n"
                "     + Giao tiếp và kết nối mạng diện rộng: Camera giao tiếp trực tiếp qua địa chỉ IP trên nền tảng Internet, chủ động gửi dữ liệu và cảnh báo đẩy đến smartphone của gia chủ từ xa.\n\n"
                "2. Các lợi ích vượt trội so với giải pháp camera analog truyền thống:\n"
                "   • Tiết kiệm dung lượng bộ nhớ tối đa: Do chỉ ghi lại các đoạn video ngắn khi có cảnh động, hệ thống loại bỏ hàng ngàn giờ ghi hình cảnh tĩnh vô nghĩa, giúp một thẻ nhớ nhỏ 32GB - 64GB có thể lưu trữ sự kiện trong nhiều tuần.\n"
                "   • Giám sát linh hoạt từ xa mọi lúc mọi nơi: Chủ nhà có thể theo dõi trực tiếp, xoay góc quan sát và đàm thoại hai chiều ngay trên smartphone qua 4G/Wi-Fi từ bất kỳ đâu trên thế giới, không bị bó buộc phải ngồi trước máy tính tại nhà.\n"
                "   • Cảnh báo tức thì theo thời gian thực (Real-time Alert): Khi có kẻ đột nhập hoặc sự cố, hệ thống lập tức 'bắn' thông báo đẩy đến điện thoại, giúp gia chủ ứng phó kịp thời thay vì chỉ biết xem lại hậu quả như hệ thống cũ.\n"
                "   • Tiết kiệm chi phí đầu tư và lắp đặt đơn giản: Không cần đầu tư cây máy tính để bàn (PC) đắt tiền, không cần đầu ghi DVR cồng kềnh, không cần đi dây cáp đồng trục chằng chịt trong nhà; chỉ cần cắm nguồn điện và kết nối Wi-Fi là sử dụng được ngay."
            )
        },
        {
            "num": "8.8",
            "title": "Bài tập 8.8 (*) (Trang 20) - Khảo sát và mô tả các ứng dụng IoT đột phá trong đời sống",
            "question": (
                "(*) Em có biết một ứng dụng IoT nào không? Nếu có hãy mô tả ứng dụng đó."
            ),
            "answer": (
                "LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & HƯỚNG DẪN MỞ RỘNG:\n\n"
                "Học sinh có thể mô tả một trong các ứng dụng IoT tiêu biểu sau:\n\n"
                "1. Hệ thống cảnh báo sớm động đất, sóng thần (ứng dụng tại Nhật Bản, Indonesia):\n"
                "   - Cấu trúc: Hệ thống gồm mạng lưới hàng nghìn cảm biến địa chấn đặt sâu dưới đáy biển và trong vỏ Trái Đất.\n"
                "   - Hoạt động: Khi phát hiện rung chấn bất thường, dữ liệu được tự động gửi siêu tốc qua cáp quang biển về trung tâm điện toán dự báo. Khi xác định có nguy cơ sóng thần, hệ thống máy chủ tự động kích hoạt còi báo động bờ biển và gửi tin nhắn khẩn cấp cảnh báo tới điện thoại của toàn bộ người dân trong vùng nguy hiểm trước từ vài chục giây đến vài phút để kịp sơ tán.\n\n"
                "2. Ứng dụng công nghệ trong truy vết y tế và cảnh báo dịch bệnh (Bluezone tại Việt Nam):\n"
                "   - Cấu trúc: Ứng dụng biến mỗi chiếc điện thoại thông minh thành một thiết bị IoT thu phát tín hiệu Bluetooth năng lượng thấp (BLE).\n"
                "   - Hoạt động: Khi hai người dùng cài app đứng gần nhau dưới 2 mét trong thời gian nhất định, điện thoại tự động ghi lại 'tiếp xúc ẩn danh'. Khi một người được xác định là F0, hệ thống tự động quét và gửi cảnh báo tới tất cả những người đã từng tiếp xúc gần (F1, F2), giúp cơ quan y tế khoanh vùng thần tốc.\n\n"
                "3. Hệ thống ô tô tự lái (Tesla, VinFast Autonomous):\n"
                "   - Cấu trúc: Xe được trang bị hệ thống cảm biến phong phú gồm Radar, Lidar, Camera 360 độ kết hợp bộ định vị GPS toàn cầu.\n"
                "   - Hoạt động: Máy tính trên xe liên tục thu thập dữ liệu về làn đường, biển báo, người đi bộ và chướng ngại vật; các thuật toán trí tuệ nhân tạo (AI) xử lý hàng trăm khung hình/giây để tự động đánh lái, tăng tốc hoặc phanh khẩn cấp mà không cần người lái chạm tay vào vô lăng.\n\n"
                "4. Nông nghiệp thông minh (Smart Farming):\n"
                "   - Cấu trúc: Các cảm biến đo độ ẩm đất, độ pH, nhiệt độ và cường độ ánh sáng được cắm trực tiếp trên đồng ruộng.\n"
                "   - Hoạt động: Khi độ ẩm đất giảm xuống dưới ngưỡng quy định, hệ thống IoT tự động kích hoạt van điện từ tưới nước nhỏ giọt kết hợp bón phân, và gửi báo cáo về năng suất lên smartphone của chủ trang trại."
            )
        },
        {
            "num": "8.9",
            "title": "Bài tập 8.9 (*) (Trang 20) - Khảo sát các dịch vụ điện toán đám mây thông dụng",
            "question": (
                "(*) Em hãy kể tên một số dịch vụ điện toán đám mây mà em biết."
            ),
            "answer": (
                "LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & HƯỚNG DẪN MỞ RỘNG:\n\n"
                "Các nhóm dịch vụ điện toán đám mây phổ biến nhất hiện nay bao gồm:\n\n"
                "1. Nhóm ứng dụng gọi xe công nghệ và logistics (Mobility as a Service):\n"
                "   - Đại diện: Grab, Uber, Be, Xanh SM, Emddi, Mailinh Online.\n"
                "   - Bản chất đám mây: Người dùng và tài xế đều kết nối tới hệ thống máy chủ đám mây; thuật toán đám mây tự động tính toán cung đường, ghép nối khách hàng gần nhất, định giá cước thời gian thực và xử lý thanh toán ví điện tử.\n\n"
                "2. Nhóm ứng dụng thương mại điện tử (E-Commerce):\n"
                "   - Đại diện: Shopee, Tiki, Lazada, Sendo, TikTok Shop.\n"
                "   - Bản chất đám mây: Toàn bộ danh mục hàng triệu sản phẩm, giỏ hàng, thông tin khuyến mãi và lịch trình vận chuyển đều được lưu trữ và vận hành trên nền tảng đám mây khổng lồ của doanh nghiệp.\n\n"
                "3. Nhóm lưu trữ và văn phòng số trực tuyến (Cloud Office & Storage):\n"
                "   - Đại diện: Google Drive, Microsoft OneDrive, Dropbox, iCloud; Google Docs/Sheets, Microsoft Office 365, Canva.\n"
                "   - Bản chất: Cho phép hàng chục người cùng mở một tệp để đồng chỉnh sửa thời gian thực, tự động sao lưu lịch sử chỉnh sửa và không sợ mất dữ liệu khi hỏng máy tính.\n\n"
                "4. Nhóm đào tạo và hội thảo trực tuyến (Virtual Meeting & E-Learning):\n"
                "   - Đại diện: Zoom Cloud Meetings, Google Meet, Microsoft Teams, Canvas LMS, Google Classroom.\n"
                "   - Bản chất: Truyền phát video độ nét cao, chia sẻ màn hình và quản lý điểm số học sinh trên nền tảng máy chủ đám mây toàn cầu."
            )
        },
        {
            "num": "8.10",
            "title": "Bài tập 8.10 (*) (Trang 20) - Ứng dụng mạng máy tính trong phòng chống dịch bệnh",
            "question": (
                "(*) Em hãy kể một số ứng dụng sử dụng mạng máy tính trong lĩnh vực phòng chống dịch bệnh."
            ),
            "answer": (
                "LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & HƯỚNG DẪN MỞ RỘNG:\n\n"
                "Trong công tác phòng chống dịch bệnh (đặc biệt trong giai đoạn đại dịch Covid-19 vừa qua), mạng máy tính đã đóng vai trò huyết mạch sống còn:\n\n"
                "1. Các cổng thông tin và website y tế chính thống:\n"
                "   - Đăng tải liên tục các bản tin chỉ đạo, hướng dẫn phòng dịch của Bộ Y tế, Tổ chức Y tế Thế giới (WHO).\n"
                "   - Cung cấp số liệu thống kê ca bệnh, số liệu tiêm chủng minh bạch và cung cấp cẩm nang điều trị tại nhà chuẩn y khoa cho nhân dân.\n\n"
                "2. Các ứng dụng khai báo y tế trực tuyến và quản lý tiêm chủng:\n"
                "   - Các ứng dụng quốc gia như PC-Covid, VNeID, NCOVI, Sổ sức khoẻ điện tử (SSKĐT).\n"
                "   - Cho phép người dân khai báo y tế khi di chuyển qua các địa phương, quét mã QR vào các địa điểm công cộng, lưu trữ 'Chứng nhận tiêm chủng điện tử' (hộ chiếu vắc-xin) thay thế cho giấy xác nhận truyền thống.\n\n"
                "3. Ứng dụng truy vết tiếp xúc gần qua Bluetooth (Bluezone):\n"
                "   - Hoạt động dựa trên kết nối không dây tầm ngắn Bluetooth để ghi nhận lịch sử tiếp xúc giữa các điện thoại, phục vụ công tác truy vết khoanh vùng dập dịch thần tốc khi xuất hiện ca nhiễm mới.\n\n"
                "4. Bản đồ dịch tễ thông minh (Covid Map) và Hội chẩn y tế từ xa (Telemedicine / Telehealth):\n"
                "   - Bản đồ số GIS hiển thị trực quan các điểm nóng dịch bệnh, khu vực phong tỏa và trạm cấp cứu theo thời gian thực.\n"
                "   - Nền tảng hội chẩn trực tuyến qua mạng giúp các chuyên gia đầu ngành tại bệnh viện tuyến trung ương (Bạch Mai, Chợ Rẫy) hướng dẫn điều trị trực tiếp các ca bệnh nặng cho các bệnh viện dã chiến ở vùng sâu vùng xa."
            )
        }
    ]

    for item in sbt_exercises:
        engine.add_subsection_header("•", item["title"])
        engine.add_paragraph_body(item["question"], bold_prefix="Đề bài: ")
        engine.add_callout_box("HƯỚNG DẪN GIẢI CHI TIẾT & BẢN CHẤT SƯ PHẠM (SBT TRANG 83 - 84)", item["answer"])

    output_path = r"D:\GitHub\VietTeach\lessons\lop-10\bai-08-mang-may-tinh-trong-cuoc-song-hien-dai.docx"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    engine.save(output_path)
    print(f"[OK] Da sinh thanh cong file Word: {output_path}")

if __name__ == "__main__":
    create_bai08_document()
