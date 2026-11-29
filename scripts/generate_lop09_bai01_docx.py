# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 1: Thế giới kĩ thuật số (Tin học 9 KNTT)
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm phát triển phẩm chất - năng lực
và toàn bộ bài tập SGK/SGV được biên soạn công phu kèm đáp án tác giả và phân tích sư phạm chuyên sâu.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_lop09_bai01_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 9 - Bài 1",
        subtitle="Thế giới kĩ thuật số"
    )

    # Đầu trang hành chính
    engine.add_administrative_header(
        school_name="SỞ GIÁO DỤC VÀ ĐÀO TẠO ...\nTRƯỜNG THCS ...",
        teacher_info="GIÁO VIÊN: ...\nTỔ CHUYÊN MÔN: TIN HỌC"
    )

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 1",
        lesson_name="Thế giới kĩ thuật số",
        topic="Chủ đề 1: Máy tính và cộng đồng",
        duration="02 tiết (90 phút)",
        grade_badge="TIN HỌC 9 (KNTT)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Nhận biết được sự có mặt của các thiết bị có gắn bộ xử lí thông tin ở khắp mọi nơi (trong gia đình, trường học, bệnh viện, nhà máy, công sở, giao thông, ngân hàng, hàng không...) và nêu được các ví dụ minh hoạ cụ thể.", "•")
    engine.add_paragraph_body("Nêu được các khả năng vượt trội của máy tính (tính toán siêu nhanh hàng tỉ phép tính/giây với độ chính xác cao; lưu trữ dung lượng khổng lồ; kết nối mạng toàn cầu tốc độ cao) và chỉ ra được một số ứng dụng thực tế của nó trong khoa học kĩ thuật và đời sống.", "•")
    engine.add_paragraph_body("Giải thích được tác động mạnh mẽ của công nghệ thông tin lên giáo dục và đời sống xã hội thông qua các ví dụ cụ thể; nhận diện được cả mặt tích cực và mặt tiêu cực tiềm ẩn.", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa - Sử dụng và quản lý các phương tiện CNTT-TT): Nhận biết, phân tích và khai thác được các thiết bị kĩ thuật số có gắn bộ xử lí phục vụ đời sống và học tập hàng ngày.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLd - Tự học và học tập suốt đời với sự hỗ trợ của CNTT-TT): Biết khai thác các nguồn học liệu số, khóa học trực tuyến và phần mềm mô phỏng trên Internet để nâng cao kiến thức, kĩ năng cá nhân.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLe - Hợp tác và giao tiếp trong môi trường số): Sử dụng các phương tiện trao đổi thông tin trực tuyến (email, tin nhắn, mạng xã hội, video call) một cách an toàn, văn minh và hiệu quả.", "•")
    engine.add_paragraph_body("Năng lực giao tiếp và hợp tác: Làm việc nhóm tích cực để thảo luận, phân loại các thiết bị kĩ thuật số và đánh giá tác động của công nghệ số lên cộng đồng.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Chăm chỉ: Tích cực tìm tòi, khám phá tri thức mới từ môi trường số; chủ động rèn luyện kĩ năng sử dụng các thiết bị thông minh phục vụ học tập.", "•")
    engine.add_paragraph_body("Trách nhiệm: Hình thành thái độ đúng đắn đối với công nghệ thông tin; tránh hai thái độ cực đoan: e ngại công nghệ hoặc lạm dụng công nghệ; có ý thức bảo vệ sức khoẻ thể chất và tinh thần khi học tập, giải trí với thiết bị số.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Giáo án điện tử, bài giảng trình chiếu PowerPoint 16:9 thiết kế đồng bộ theo nhận diện thương hiệu VietTeach.", bold_prefix="• 1. Giáo viên: ")
    engine.add_paragraph_body("Máy tính có kết nối Internet, máy chiếu (projector) hoặc màn hình tương tác thông minh.", bold_prefix="• ")
    engine.add_paragraph_body("Hình ảnh trực quan và video clip minh họa: Hình 1.1 (Ti vi kĩ thuật số), Hình 1.2 (Bảng điện tử, Máy CT Scanner, Robot công nghiệp, Xe ô tô tự lái), Hình 1.3 (Kính viễn vọng Hubble), Siêu máy tính Frontier/Fugaku.", bold_prefix="• ")
    engine.add_paragraph_body("Phiếu học tập số 1 (Phân loại thiết bị gắn vi xử lí), Phiếu học tập số 2 (Đánh giá tác động của CNTT và đề xuất giải pháp sử dụng có trách nhiệm).", bold_prefix="• ")
    engine.add_paragraph_body("Sách giáo khoa Tin học 9 (KNTT), Sách giáo viên Tin học 9 (KNTT).", bold_prefix="• 2. Học sinh: ")
    engine.add_paragraph_body("Vở ghi bài, bút viết; chuẩn bị trước câu hỏi khởi động và quan sát các thiết bị điện tử có trong gia đình mình.", bold_prefix="• ")

    # III. TIẾN TRÌNH DẠY HỌC CHI TIẾT
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động: Bí mật đằng sau những đồ dùng thông minh quanh ta (10 phút)")
    engine.add_paragraph_body("Khơi gợi trí tò mò của học sinh về bản chất hoạt động của các thiết bị điện tử thông minh, kết nối kiến thức đã học ở lớp trước về máy tính và bộ xử lí với thực tế đời sống.", "a) Mục tiêu:")
    engine.add_paragraph_body("Giáo viên chiếu đoạn hội thoại mở đầu giữa bạn An và bạn Khoa (SGK Trang 5):\n- An: 'Bộ xử lí là thành phần quan trọng của máy tính, thường được gọi là 'bộ não' của máy tính. Nhưng liệu có phải chỉ máy tính mới có bộ xử lí không?'\n- Khoa: 'Bộ xử lí không chỉ xuất hiện trong máy tính để bàn hay máy tính xách tay mà nhiều thiết bị điện tử khác cũng cần bộ xử lí để hoạt động như ti vi kĩ thuật số hay robot lau nhà,...'\n- An: 'Thế thì còn nhiều thiết bị nữa có gắn bộ xử lí ở xung quanh chúng ta.'\nCâu hỏi thảo luận nhanh:\n1. Em hãy kể thêm 2 thiết bị quen thuộc trong gia đình em có thể tự động nhận lệnh và xử lí thông minh?\n2. Điều gì đã giúp các thiết bị này 'hiểu' được mệnh lệnh của con người?", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh kể được các thiết bị như máy giặt tự động, nồi cơm điện thông minh, điều hòa inverter, robot hút bụi; nhận ra rằng các thiết bị này đều được gắn bộ xử lí thông tin (vi xử lí) để điều khiển.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV gọi 2 - 3 nhóm HS chia sẻ ý kiến. GV nhận xét, dẫn dắt: Ngày nay, vi xử lí không còn là đặc quyền của chiếc máy vi tính mà đã len lỏi vào từng vật dụng nhỏ nhất, tạo nên một 'Thế giới kĩ thuật số' bao trùm toàn bộ xã hội. Bài 1 hôm nay sẽ cùng chúng ta khám phá thế giới kì diệu đó.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (45 phút)")
    
    # 2.1 Thế giới kĩ thuật số
    engine.add_paragraph_body("Nhiệm vụ 1: Khám phá Thế giới kĩ thuật số và Sự hiện diện của bộ xử lí (15 phút)", bold_prefix="2.1. ")
    engine.add_paragraph_body("Học sinh thực hiện Hoạt động 1 (SGK Trang 5): Phân tích nguyên lí ti vi kĩ thuật số:\n1. Thông tin đầu vào nào được ti vi tiếp nhận từ bộ điều khiển từ xa? (Tín hiệu hồng ngoại/sóng vô tuyến biểu diễn lệnh bấm nút).\n2. Ti vi thể hiện sự thay đổi ở đầu ra như thế nào? (Chuyển kênh, tăng giảm âm lượng, hiển thị giao diện menu, phát âm thanh và hình ảnh).\n3. Ti vi có thực hiện thao tác xử lí thông tin không? (Có, bộ xử lí giải mã tín hiệu bit đầu vào, tra cứu lệnh và điều khiển màn hình/loa xuất tín hiệu tương ứng).\n\nSau đó, học sinh quan sát Hình 1.2 (SGK Trang 6) và hoàn thành bảng đối chiếu 4 thiết bị kĩ thuật số tiêu biểu:", "a) Hướng dẫn tìm hiểu:")
    
    headers_devices = ["Tên thiết bị (Hình 1.2)", "Thông tin đầu vào & Chức năng xử lí", "Nơi xuất hiện thường gặp", "Ý nghĩa xã hội"]
    rows_devices = [
        ["a) Bảng điện tử", "Nhận dữ liệu từ máy chủ trung tâm qua mạng; giải mã và hiển thị giờ bay, ga đến, cổng ra máy bay, trạng thái chuyến đi.", "Nhà ga xe lửa, bến xe khách, sân bay quốc tế, ngân hàng.", "Cung cấp thông tin tức thời cho hàng nghìn hành khách, giải tỏa áp lực nhân sự điều hành."],
        ["b) Máy chụp cắt lớp (CT Scanner)", "Nhận chùm tia X quay quanh cơ thể bệnh nhân; bộ xử lí tính toán hàng triệu phép đo để tái tạo hình ảnh 3D giải phẫu cơ thể.", "Bệnh viện đa khoa, viện chẩn đoán hình ảnh y khoa chuyên sâu.", "Giúp bác sĩ phát hiện chính xác khối u, tổn thương nội tạng mà không cần can thiệp phẫu thuật mở."],
        ["c) Robot lắp ráp tự động", "Nhận tín hiệu từ cảm biến quang học, góc quay; vi xử lí điều khiển động cơ tay máy cơ khí hàn, xiết bu lông chính xác.", "Nhà máy sản xuất ô tô, linh kiện điện tử, dây chuyền đóng gói công nghiệp.", "Nâng cao năng suất hàng trăm lần, làm việc liên tục trong môi trường độc hại, nhiệt độ cao."],
        ["d) Xe ô tô tự lái", "Nhận dữ liệu từ Camera AI, cảm biến Lidar, Radar, bản đồ GPS; máy tính trung tâm nhận diện làn đường, xe cộ, người đi bộ.", "Hệ thống giao thông thông minh (ITS), đô thị hiện đại.", "Giảm thiểu tai nạn do lỗi con người (ngủ gật, vi phạm), tối ưu hóa luồng giao thông và tiết kiệm năng lượng."]
    ]
    engine.add_comparison_table(headers_devices, rows_devices)

    engine.add_callout_box(
        "KẾT LUẬN CỐT LÕI MỤC 1 (SGK TRANG 6)",
        "• Thiết bị được gắn bộ xử lí hiện diện xung quanh ta. Chúng giúp con người tự động hoá một phần hoạt động xử lí thông tin và xuất hiện trong hầu hết các lĩnh vực kinh tế, xã hội và đời sống.\n"
        "• Bản chất: Bộ xử lí thông tin (Microprocessor) làm việc với dữ liệu dưới dạng dãy bit (0 và 1). Việc bán dẫn hóa giúp vi xử lí ngày càng nhỏ gọn, giá thành rẻ, dễ dàng tích hợp vào mọi thiết bị gia dụng."
    )

    # 2.2 Ứng dụng thực tế của máy tính
    engine.add_paragraph_body("Nhiệm vụ 2: Khám phá Khả năng vượt trội và Ứng dụng thực tế của máy tính (15 phút)", bold_prefix="2.2. ")
    engine.add_paragraph_body("Học sinh thực hiện Hoạt động 2 (SGK Trang 6): Thảo luận về sức mạnh của máy tính hiện đại và phân tích bảng đối chiếu giữa các khả năng kỹ thuật với ứng dụng thực tiễn trong KHKT và đời sống:", "a) Hướng dẫn tìm hiểu:")

    headers_capabilities = ["Khả năng của máy tính", "Đặc tính kĩ thuật nổi bật", "Ứng dụng trong Khoa học Kĩ thuật", "Ứng dụng trong Đời sống thường nhật"]
    rows_capabilities = [
        ["1. Tốc độ tính toán siêu tốc", "Hàng tỉ đến hàng triệu tỉ phép tính mỗi giây (GigaFLOPS, PetaFLOPS), hoạt động liên tục 24/7 không biết mệt mỏi.", "Siêu máy tính mô phỏng dòng chảy khí động lực của máy bay, mô phỏng phản ứng hạt nhân, dự báo đường đi của bão.", "Máy quét mã vạch và thanh toán tự động tại quầy thu ngân trong siêu thị chỉ mất chưa đầy 1 giây."],
        ["2. Lưu trữ dung lượng khổng lồ", "Từ vài Terabyte (TB) trên máy tính cá nhân đến hàng nghìn Petabyte (PB) tại các trung tâm dữ liệu đám mây.", "Lưu trữ toàn bộ dữ liệu bản đồ gen người (ADN), dữ liệu chụp thiên văn hàng triệu năm ánh sáng từ kính Hubble (Hình 1.3).", "Lưu trữ hàng triệu bài hát, bộ phim 4K, toàn bộ album ảnh gia đình và hồ sơ bệnh án điện tử của người dân."],
        ["3. Kết nối mạng toàn cầu tốc độ cao", "Kết nối Internet xuyên lục địa qua cáp quang biển, sóng 5G/6G, vệ tinh quỹ đạo thấp (Starlink) với độ trễ cực thấp.", "Kết nối điều khiển các trạm thăm dò không gian tự hành trên Sao Hỏa; phối hợp tính toán song song giữa các viện nghiên cứu toàn cầu.", "Làm việc từ xa (Work from Home), học tập trực tuyến, mua sắm trên các sàn thương mại điện tử, hội thoại video call với người thân ở nước ngoài."]
    ]
    engine.add_comparison_table(headers_capabilities, rows_capabilities)

    engine.add_callout_box(
        "KẾT LUẬN CỐT LÕI MỤC 2 (SGK TRANG 7)",
        "• Máy tính có khả năng tính toán nhanh, bền bỉ, chính xác; lưu trữ dữ liệu với dung lượng lớn; kết nối toàn cầu với tốc độ cao.\n"
        "• Máy tính được ứng dụng hiệu quả trong nhiều lĩnh vực của khoa học kĩ thuật (HPC, Siêu máy tính, Kính thiên văn, Mô phỏng thời tiết) và đời sống xã hội (Y tế, Giao thông, Giáo dục, Thương mại điện tử, Giải trí)."
    )

    # 2.3 Tác động của CNTT lên Giáo dục và Xã hội
    engine.add_paragraph_body("Nhiệm vụ 3: Phân tích Tác động của CNTT lên Giáo dục và Xã hội (15 phút)", bold_prefix="2.3. ")
    engine.add_paragraph_body("Học sinh thực hiện Hoạt động 3 (SGK Trang 7): Thảo luận theo nhóm 4 bạn để chỉ ra các ví dụ cụ thể về tác động 2 mặt của CNTT lên đời sống xã hội và lĩnh vực giáo dục:", "a) Hướng dẫn tìm hiểu:")

    headers_impact = ["Khía cạnh tác động", "Mặt tích cực (Lợi ích vượt bậc)", "Mặt tiêu cực (Rủi ro & Nguy cơ)", "Hành động đúng đắn của Học sinh"]
    rows_impact = [
        ["Xã hội & Đời sống", "Rút ngắn khoảng cách không gian/thời gian; giao tiếp tức thì qua email, mạng xã hội; dịch vụ công trực tuyến nhanh gọn.", "Nguy cơ lộ lọt dữ liệu cá nhân; đối mặt với tin giả (fake news), lừa đảo mạng; giảm giao tiếp tương tác trực tiếp.", "Bảo mật tài khoản; kiểm chứng nguồn thông tin trước khi chia sẻ; cân bằng giữa đời sống thực và mạng ảo."],
        ["Giáo dục & Học tập", "Tiếp cận kho học liệu mở khổng lồ, bài giảng tương tác đa phương tiện; tự học ngoại ngữ và lập trình miễn phí mọi lúc mọi nơi.", "Ngồi máy tính quá nhiều gây cận thị, gù lưng; xao nhãng việc học do nghiện game online, mạng xã hội.", "Lên thời gian biểu sử dụng máy tính hợp lý; nghỉ giải lao 5 phút sau mỗi 45 phút; tập trung vào mục tiêu học tập."],
        ["Kinh tế & Nghề nghiệp", "Thúc đẩy kinh tế số, thương mại điện tử xuyên biên giới; tạo ra nhiều ngành nghề mới hấp dẫn (lập trình viên, phân tích dữ liệu AI).", "Một số công việc lao động giản đơn bị robot và hệ thống tự động thay thế; áp lực chuyển đổi kĩ năng số.", "Chủ động học hỏi tin học, trau dồi tư duy sáng tạo và kĩ năng giải quyết vấn đề phức tạp."]
    ]
    engine.add_comparison_table(headers_impact, rows_impact)

    engine.add_callout_box(
        "KẾT LUẬN CỐT LÕI MỤC 3 (SGK TRANG 8)",
        "• Công nghệ thông tin có tác động mạnh mẽ, đem lại những thay đổi tích cực trong xã hội, trong đó có giáo dục.\n"
        "• Cần sử dụng công nghệ thông tin đúng cách để tránh những tác động tiêu cực đến cuộc sống (sức khỏe thể chất, tinh thần và an toàn thông tin)."
    )

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập củng cố (15 phút)")
    engine.add_paragraph_body("Vận dụng tổng hợp các kiến thức đã học để giải quyết 2 bài tập luyện tập trong SGK Trang 8:", "a) Hướng dẫn thực hiện:")

    engine.add_callout_box(
        "BÀI TẬP 1: THỬ TƯỞNG TƯỢNG XÃ HỘI KHI BỘ XỬ LÍ BIẾN MẤT (SGK TRANG 8)",
        "• Đề bài: Hãy tưởng tượng, các hoạt động xung quanh em sẽ thay đổi như thế nào khi một ngày các bộ xử lí biến mất, các thiết bị được gắn bộ xử lí không hoạt động nữa?\n"
        "• Hướng dẫn giải theo SGV Tin học 9 (Trang 21):\n"
        "  - Hệ thống giao thông: Đèn tín hiệu giao thông ngừng hoạt động gây ùn tắc tê liệt tại mọi ngã tư; máy bay và tàu cao tốc phải dừng hoạt động vì mất hệ thống kiểm soát tự động và radar; ô tô hiện đại không thể khởi động do ECU (bộ điều khiển động cơ) bị vô hiệu hóa.\n"
        "  - Hệ thống tài chính - thương mại: Các cây ATM và máy POS ngừng chạy; không thể thanh toán online hay chuyển khoản; hệ thống ngân hàng bị đóng băng; các siêu thị phải ghi chép sổ tay thủ công.\n"
        "  - Hoạt động y tế: Các máy chụp CT, MRI, máy thở tự động và máy theo dõi nhịp tim ngừng hoạt động, đe dọa trực tiếp tính mạng bệnh nhân nặng.\n"
        "  - Đời sống gia đình: Toàn bộ điện thoại, máy tính, mạng Internet, truyền hình số ngừng hoạt động; tủ lạnh inverter, điều hòa thông minh, máy giặt tự động ngưng trệ.\n"
        "  ➔ Kết luận sâu sắc: Bộ xử lí kĩ thuật số chính là huyết mạch vận hành toàn bộ xã hội hiện đại. Con người đã phụ thuộc mật thiết vào công nghệ số."
    )

    engine.add_callout_box(
        "BÀI TẬP 2: KỂ MỘT VÍ DỤ VỀ TRI THỨC HỌC ĐƯỢC TỪ INTERNET (SGK TRANG 8)",
        "• Đề bài: Em hãy kể một ví dụ về kiến thức, kĩ năng hoặc nội dung thú vị, có nhiều ý nghĩa mà em học được từ nguồn thông tin trên Internet.\n"
        "• Hướng dẫn giải theo SGV Tin học 9 (Trang 21):\n"
        "  - Học sinh có thể tự do nêu ví dụ trải nghiệm thực tế của bản thân, ví dụ:\n"
        "    + Ví dụ 1 (Khoa học - Học tập): Em đã tự học cách lập trình các khối lệnh Scratch và Python để tạo trò chơi mô phỏng chuyển động của Trái Đất quanh Mặt Trời thông qua trang web code.org và kênh YouTube giáo dục.\n"
        "    + Ví dụ 2 (Kĩ năng sống): Em học được kĩ năng sơ cứu đuối nước và quy tắc an toàn thoát hiểm khi hỏa hoạn thông qua video minh họa trực quan của Hội Chữ thập đỏ trên mạng Internet.\n"
        "    + Ví dụ 3 (Ngoại ngữ): Em rèn luyện kĩ năng nghe và phát âm tiếng Anh chuẩn thông qua các ứng dụng học tập miễn phí và các kênh podcast dành cho học sinh."
    )

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng và mở rộng (10 phút)")
    engine.add_paragraph_body("Hướng dẫn học sinh giải quyết trọn vẹn bài toán vận dụng về Đồng hồ thông minh (Smartwatch) theo SGK Trang 8 và SGV Trang 22:", "a) Nhiệm vụ:")

    headers_smartwatch = ["Nội dung câu hỏi Vận dụng", "Phân tích bản chất kĩ thuật", "Lời giải chi tiết chuẩn tác giả (SGV Trang 22)"]
    rows_smartwatch = [
        [
            "a) Đồng hồ thông minh có những chức năng nào khác với đồng hồ thông thường?",
            "Đồng hồ thường là cơ học hoặc thạch anh đơn giản chỉ hiển thị giờ, phút, giây.",
            "Ngoài chức năng xem giờ, đồng hồ thông minh có nhiều tính năng vượt trội: nghe gọi/nhắn tin hai chiều; kết nối không dây Bluetooth, 4G, Wifi; theo dõi sức khỏe liên tục (đo nhịp tim, đo SpO2, đo huyết áp, đếm bước chân, theo dõi giấc ngủ); hỗ trợ luyện tập thể thao; định vị toàn cầu GPS; cảnh báo nguy hiểm khi người dùng bị ngã."
        ],
        [
            "b) Tại sao đồng hồ thông minh cần có bộ xử lí?",
            "Để thực thi các thuật toán tính toán phức tạp và điều khiển các linh kiện điện tử.",
            "Đồng hồ thông minh cần bộ xử lí vì: 1) Nó phải liên tục tiếp nhận và giải mã tín hiệu điện/quang học từ các cảm biến sinh học để tính toán thành các chỉ số sức khỏe; 2) Phải vận hành một hệ điều hành thu nhỏ (như Wear OS, watchOS) để quản lý bộ nhớ và ứng dụng màn hình cảm ứng; 3) Phải mã hóa và giải mã dữ liệu truyền thông không dây với điện thoại. Vì vậy, đồng hồ thông minh thực chất là một chiếc máy vi tính đeo tay thu nhỏ."
        ]
    ]
    engine.add_comparison_table(headers_smartwatch, rows_smartwatch)

    # IV. MA TRẬN VÀ TIÊU CHÍ ĐÁNH GIÁ RUBRIC
    engine.add_section_header("IV", "Ma trận tiêu chí đánh giá (Rubric) theo định hướng phát triển năng lực")
    
    headers_rubric = ["Mức độ nhận thức", "Chỉ báo hành vi cụ thể (YCCĐ)", "Phương thức kiểm tra", "Công cụ / Tiêu chí đánh giá"]
    rows_rubric = [
        ["1. Nhận biết", "Kể tên được các thiết bị điện tử gia dụng và công nghiệp có gắn bộ vi xử lí; nêu được 3 khả năng cốt lõi của máy tính.", "Câu hỏi trắc nghiệm 4 lựa chọn (Dạng 1) trên lớp.", "Trả lời chính xác tên thiết bị và các khả năng tính toán, lưu trữ, kết nối."],
        ["2. Thông hiểu", "Giải thích được cơ chế tiếp nhận và xử lí dữ liệu của ti vi kĩ thuật số; phân biệt được máy tính cá nhân, HPC và siêu máy tính; chỉ ra tác động 2 mặt của CNTT.", "Câu hỏi Đúng/Sai (Dạng 2); bài tập phân tích tình huống thực tế.", "Giải thích logic, chỉ ra được nguyên nhân và hệ quả của việc ứng dụng công nghệ."],
        ["3. Vận dụng", "Phân tích được sự cần thiết của vi xử lí trong đồng hồ thông minh; đề xuất các giải pháp sử dụng công nghệ số an toàn, bảo vệ sức khỏe.", "Bài tập Vận dụng SGK Trang 8; Phiếu học tập số 2.", "Nêu đủ 3 lý do smartwatch cần vi xử lí; đưa ra giải pháp cân bằng thời gian sử dụng thiết bị số."],
        ["4. Vận dụng cao", "Xây dựng kịch bản ứng phó sự cố số; phân tích chuyên sâu tác động của trí tuệ nhân tạo (AI) và tự động hóa đối với việc lựa chọn nghề nghiệp tương lai.", "Thuyết trình nhóm nhỏ; dự án học tập mở rộng.", "Lập luận sắc bén, có dẫn chứng số liệu thực tiễn và thể hiện trách nhiệm công dân số."]
    ]
    engine.add_comparison_table(headers_rubric, rows_rubric)

    # V. HỆ THỐNG CÂU HỎI CỦNG CỐ TRẮC NGHIỆM CHUẨN GDPT 2018
    engine.add_section_header("V", "Hệ thống câu hỏi trắc nghiệm củng cố chuẩn cấu trúc GDPT 2018 (Có đáp án chi tiết)")

    engine.add_callout_box(
        "DẠNG 1: TRẮC NGHIỆM NHIỀU PHƯƠNG ÁN LỰA CHỌN (4 CÂU TIÊU BIỂU)",
        "Câu 1 (Mức độ Nhận biết): Thiết bị nào sau đây KHÔNG PHẢI là thiết bị có gắn bộ xử lí thông tin kĩ thuật số?\n"
        "A. Đồng hồ thông minh (Smartwatch).\n"
        "B. Nồi cơm điện cơ học sử dụng rơ-le nhiệt truyền thống.\n"
        "C. Xe ô tô tự lái của hãng Tesla.\n"
        "D. Máy chụp cắt lớp vi tính (CT Scanner) trong bệnh viện.\n"
        "👉 Đáp án: B. Nồi cơm điện cơ học chỉ dùng rơ-le lưỡng kim nhiệt độ thuần túy cơ khí, không có chip vi xử lí tính toán dữ liệu nhị phân.\n\n"
        "Câu 2 (Mức độ Nhận biết): Khả năng nào sau đây là ưu thế vượt trội của máy tính điện tử so với con người?\n"
        "A. Khả năng đồng cảm và chia sẻ cảm xúc tâm lý với người khác.\n"
        "B. Tốc độ tính toán hàng tỉ phép tính mỗi giây với độ chính xác cao và bền bỉ.\n"
        "C. Khả năng tự sáng tạo ra kiến thức mới mà không cần dữ liệu nạp vào.\n"
        "D. Khả năng tự cảm nhận vẻ đẹp của một tác phẩm nghệ thuật hội họa.\n"
        "👉 Đáp án: B. Máy tính có ưu thế tuyệt đối về tốc độ xử lí tính toán hàng tỉ phép tính/giây và sự bền bỉ (SGK Trang 6).\n\n"
        "Câu 3 (Mức độ Thông hiểu): Siêu máy tính (Supercomputer) thường được ưu tiên sử dụng trong lĩnh vực nào sau đây?\n"
        "A. Soạn thảo văn bản và in tài liệu cho các lớp học trường tiểu học.\n"
        "B. Mô phỏng khí động lực học của tên lửa vũ trụ và dự báo biến đổi khí hậu toàn cầu.\n"
        "C. Nghe nhạc cá nhân và lướt mạng xã hội trên tàu xe.\n"
        "D. Điều khiển đồng hồ hẹn giờ bơm nước sinh hoạt gia đình.\n"
        "👉 Đáp án: B. Siêu máy tính chuyên biệt giải quyết các bài toán khoa học cực lớn với mô hình toán học phức tạp (SGK Trang 7).\n\n"
        "Câu 4 (Mức độ Thông hiểu): Tác động tiêu cực nào sau đây có thể xảy ra nếu học sinh lạm dụng thiết bị kĩ thuật số quá nhiều thời gian trong ngày?\n"
        "A. Tăng cường khả năng giao tiếp và vận động thể thao ngoài trời.\n"
        "B. Mắc các bệnh khúc xạ về mắt, thoái hóa đốt sống cổ và giảm sút giao tiếp xã hội thực tế.\n"
        "C. Giúp não bộ tự động ghi nhớ mọi cuốn sách mà không cần đọc bài.\n"
        "D. Làm cho máy tính bị tiêu hao điện năng dẫn đến cạn kiệt nguồn điện quốc gia ngay lập tức.\n"
        "👉 Đáp án: B. Lạm dụng thiết bị số ảnh hưởng nghiêm trọng đến sức khỏe thể chất (mắt, cột sống) và sức khỏe tâm thần (SGK Trang 8)."
    )

    engine.add_callout_box(
        "DẠNG 2: TRẮC NGHIỆM ĐÚNG / SAI (1 CÂU TOÀN DIỆN 4 Ý)",
        "Câu lệnh: Trong giờ thảo luận môn Tin học 9 về chủ đề 'Thế giới kĩ thuật số và vai trò của bộ xử lí', mỗi nhận định sau đây là Đúng hay Sai?\n"
        "a) Bộ xử lí thông tin chỉ xuất hiện trong máy tính để bàn và máy tính xách tay, không tồn tại trong các thiết bị gia dụng.\n"
        "👉 ĐÁP ÁN: SAI. Bộ xử lí vi mạch hiện nay được gắn khắp nơi trong ti vi thông minh, máy giặt, điều hòa, tủ lạnh...\n\n"
        "b) Nhờ khả năng lưu trữ dung lượng lớn, máy tính có thể lưu giữ trọn vẹn toàn bộ bản đồ gen người và hàng triệu bức ảnh thiên văn vũ trụ.\n"
        "👉 ĐÁP ÁN: ĐÚNG. Dung lượng lưu trữ Terabyte đến Petabyte cho phép số hóa và lưu trữ khối dữ liệu khổng lồ của nhân loại.\n\n"
        "c) Việc học tập trên Internet chỉ đem lại lợi ích cho các chuyên gia công nghệ, học sinh THCS không thể tự học kĩ năng gì hữu ích trên mạng.\n"
        "👉 ĐÁP ÁN: SAI. Học sinh THCS hoàn toàn có thể tự học ngoại ngữ, lập trình, kĩ năng sống, giải bài tập từ các kho tài nguyên giáo dục mở.\n\n"
        "d) Đồng hồ thông minh cần có bộ xử lí vì nó phải liên tục giải mã tín hiệu từ cảm biến sinh học (nhịp tim, nồng độ oxy) và chạy hệ điều hành.\n"
        "👉 ĐÁP ÁN: ĐÚNG. Đó chính là chức năng bản chất của một máy vi tính đeo tay thu nhỏ."
    )

    engine.add_callout_box(
        "DẠNG 3: BÀI TẬP TỰ LUẬN, LUYỆN TẬP & VẬN DỤNG SGK (KÈM ĐÁP ÁN TÁC GIẢ SGV)",
        "BÀI TẬP 1 - LUYỆN TẬP 1 (SGK Trang 8):\n"
        "Đề bài: Hãy tưởng tượng nếu một ngày tất cả các thiết bị có gắn bộ xử lí thông tin ngừng hoạt động, thế giới sẽ ra sao?\n"
        "👉 GỢI Ý & ĐÁP ÁN CHI TIẾT CỦA TÁC GIẢ (SGV Trang 22):\n"
        "- Giao thông: Hệ thống đèn tín hiệu giao thông tê liệt; radar sân bay, máy bay, tàu điện ngầm và ô tô hiện đại ngừng hoạt động, dẫn đến ùn tắc và nguy cơ tai nạn nghiêm trọng.\n"
        "- Tài chính - Ngân hàng: Hệ thống ATM, thanh toán điện tử, ngân hàng số đóng băng; không thể rút tiền hay giao dịch trực tuyến.\n"
        "- Y tế: Máy theo dõi sự sống, máy chụp CT, MRI, máy thở tự động trong bệnh viện dừng chạy, đe dọa trực tiếp tính mạng bệnh nhân nặng.\n"
        "- Đời sống gia đình: Mất điện lưới (do trạm điều khiển thông minh ngừng cấp), mất liên lạc điện thoại/Internet, thiết bị gia dụng ngưng hoạt động.\n"
        "=> Kết luận sư phạm: Bộ xử lí thông tin đã trở thành 'trái tim' và 'hệ thần kinh' của nền văn minh hiện đại.\n\n"
        "BÀI TẬP 2 - LUYỆN TẬP 2 (SGK Trang 8):\n"
        "Đề bài: Hãy kể lại một kiến thức hoặc kĩ năng mà em đã tự học được nhờ sự trợ giúp của máy tính và Internet. Em đã khai thác nguồn học liệu nào?\n"
        "👉 GỢI Ý & ĐÁP ÁN CHI TIẾT CỦA TÁC GIẢ (SGV Trang 22):\n"
        "- Học sinh có thể nêu các ví dụ thực tế: Học lập trình trực quan Scratch / Python trên Code.org, học ngữ pháp tiếng Anh trên Duolingo, học gấp giấy Origami hoặc vẽ tranh số qua kênh YouTube khoa học.\n"
        "- Phân tích giá trị: Internet đã phá bỏ rào cản địa lí và thời gian, biến mỗi cá nhân thành người học tự chủ suốt đời nếu biết chọn lọc nguồn tin chuẩn xác.\n\n"
        "BÀI TẬP 3 - VẬN DỤNG (SGK Trang 8):\n"
        "Đề bài: Đồng hồ thông minh (Smartwatch) khác gì so với đồng hồ đeo tay truyền thống? Tại sao Smartwatch lại cần có bộ xử lí bên trong?\n"
        "👉 GỢI Ý & ĐÁP ÁN CHI TIẾT CỦA TÁC GIẢ (SGV Trang 22):\n"
        "1. Khác biệt cốt lõi:\n"
        "   + Đồng hồ truyền thống: Chỉ dùng cơ cấu bánh răng cơ học hoặc thạch anh để xem giờ, phút, giây.\n"
        "   + Smartwatch: Là một thiết bị tính toán đa năng đeo tay; hiển thị màn hình OLED/LCD; đo nhịp tim, đếm bước chân, đo nồng độ SpO2; kết nối Bluetooth/Wifi với điện thoại để nhận cuộc gọi, tin nhắn, định vị GPS.\n"
        "2. Vì sao Smartwatch cần có bộ xử lí:\n"
        "   + Xử lí tín hiệu số: Chuyển đổi dữ liệu tương tự (analog) từ cảm biến quang học sinh học thành các chỉ số nhịp tim nhị phân.\n"
        "   + Điều hành: Vận hành hệ điều hành nhúng (Wear OS, WatchOS...), xử lí đồ họa giao diện cảm ứng và thực thi thuật toán mã hóa dữ liệu truyền thông không dây."
    )

    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-09")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "bai-01-the-gioi-ki-thuat-so.docx")
    engine.save(out_file)
    print(f"Successfully generated: {out_file}")

if __name__ == "__main__":
    create_lop09_bai01_document()
