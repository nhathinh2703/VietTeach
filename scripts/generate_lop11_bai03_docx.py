# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 3: Phần mềm nguồn mở và phần mềm chạy trên Internet (Tin học 11 KNTT)
Chuẩn Công văn 5512/BGDĐT, tích hợp ma trận Rubric 4 mức độ và giải chi tiết toàn bộ bài tập SGK và SBT 3.1 - 3.8.
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_lop11_bai03_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 11 - Bài 3",
        subtitle="Phần mềm nguồn mở và phần mềm chạy trên Internet"
    )

    # Đầu trang hành chính
    engine.add_administrative_header(
        school_name="SỞ GIÁO DỤC VÀ ĐÀO TẠO ...\nTRƯỜNG THPT ...",
        teacher_info="GIÁO VIÊN: ...\nTỔ CHUYÊN MÔN: TIN HỌC"
    )

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 3",
        lesson_name="Phần mềm nguồn mở và phần mềm chạy trên Internet",
        topic="Chủ đề 1: Máy tính và xã hội tri thức",
        duration="02 tiết (90 phút)",
        grade_badge="TIN HỌC 11 (KNTT)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Biết được sự khác nhau giữa phần mềm nguồn đóng thương mại và phần mềm nguồn mở; hiểu các khái niệm: phần mềm thương mại (commercial software), phần mềm tự do (free software), phần mềm nguồn mở (open source software - OSS), phần mềm tự do nguồn mở (FOSS).", "•")
    engine.add_paragraph_body("Hiểu được vai trò của giấy phép phần mềm nguồn mở (như GNU GPL, Apache, MIT): giải quyết hài hòa mâu thuẫn giữa quyền tác giả và quyền chia sẻ, sử dụng tự do; nắm được các điều kiện bắt buộc khi sử dụng và phân phối sản phẩm sửa đổi từ phần mềm nguồn mở.", "•")
    engine.add_paragraph_body("Hiểu được vai trò và mối quan hệ bổ trợ giữa phần mềm thương mại và phần mềm nguồn mở đối với sự phát triển của công nghệ thông tin; nhận biết vì sao nguồn mở không thể thay thế hoàn toàn phần mềm thương mại.", "•")
    engine.add_paragraph_body("Biết được thế nào là phần mềm chạy trên Internet (Web-based / Cloud application), nêu được ví dụ điển hình và phân tích được các ưu điểm vượt trội so với phần mềm chạy cục bộ trên máy tính.", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa - Sử dụng và quản lý các phương tiện CNTT-TT): Biết lựa chọn và sử dụng hợp pháp các phần mềm nguồn mở (như GIMP, Inkscape, LibreOffice, Linux) hoặc phần mềm chạy trên Internet (Google Docs, Sheets, Canva) phục vụ học tập và đời sống.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLd - Ứng dụng CNTT-TT trong học và tự học): Khai thác sức mạnh của các ứng dụng làm việc cộng tác trực tuyến trên nền tảng đám mây để học nhóm, quản lí dữ liệu chia sẻ hiệu quả.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLf - Đạo đức, pháp luật và văn hoá trong môi trường số): Có ý thức tuân thủ pháp luật về sở hữu trí tuệ, tôn trọng bản quyền tác giả và tuân thủ đúng các điều khoản quy định trong giấy phép mã nguồn mở khi lập trình hoặc sử dụng phần mềm.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự tìm hiểu, đánh giá các phần mềm thay thế miễn phí nguồn mở cho các phần mềm thương mại đắt tiền.", "•")
    engine.add_paragraph_body("Năng lực giao tiếp và hợp tác: Làm việc nhóm đồng thời trên môi trường trực tuyến thời gian thực, trao đổi và phản biện các vấn đề bản quyền công nghệ.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Chăm chỉ: Tích cực tìm hiểu các công cụ số và phần mềm nguồn mở tiện ích phục vụ công việc học tập.", "•")
    engine.add_paragraph_body("Trách nhiệm & Trung thực: Tôn trọng công sức của các nhà phát triển, không sử dụng phần mềm bẻ khóa (crack), tuân thủ các quy định giấy phép khi phân phối mã nguồn kế thừa.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Giáo án điện tử, bài giảng trình chiếu PowerPoint 16:9 chuẩn thương hiệu VietTeach.", bold_prefix="• 1. Giáo viên: ")
    engine.add_paragraph_body("Phòng máy vi tính có kết nối mạng Internet, trình duyệt web hiện đại để trải nghiệm các phần mềm chạy trên Internet (Google Workspace, Office 365 Web, Canva).", bold_prefix="• ")
    engine.add_paragraph_body("Sơ đồ và bảng so sánh trực quan: Sơ đồ phân loại phần mềm (Hình 3.1 SGK), Bảng so sánh phần mềm thương mại và nguồn mở (Bảng 3.2 SGK), Bản tóm tắt giấy phép GNU GPL 3.0, Apache và MIT.", bold_prefix="• ")
    engine.add_paragraph_body("Phiếu học tập số 1 (Phân loại phần mềm & Giấy phép nguồn mở), Phiếu học tập số 2 (Phần mềm trên Internet & Ứng dụng cộng tác).", bold_prefix="• ")
    engine.add_paragraph_body("Sách giáo khoa Tin học 11 (KNTT), Sách bài tập Tin học 11.", bold_prefix="• 2. Học sinh: ")
    engine.add_paragraph_body("Vở ghi bài, tài khoản thư điện tử (email học sinh) để trải nghiệm làm việc nhóm cộng tác trực tuyến trên Google Drive/Docs.", bold_prefix="• ")

    # III. TIẾN TRÌNH DẠY HỌC CHI TIẾT
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động: Lợi ích của việc chia sẻ mã nguồn trong lịch sử phát triển tin học (10 phút)")
    engine.add_paragraph_body("Tạo tình huống có vấn đề để học sinh nhận thức được giá trị của việc công khai mã nguồn và mâu thuẫn tự nhiên giữa quyền tác giả và quyền sử dụng cộng đồng.", "a) Mục tiêu:")
    engine.add_paragraph_body("GV trình chiếu câu hỏi khởi động (SGK trang 15):\n'Trong những ngày đầu của lịch sử máy tính, phần mềm thường được chia sẻ công khai không chỉ dưới dạng tệp mã máy mà cả tệp mã nguồn. Việc chia sẻ mã nguồn mang lại những lợi ích gì cho cộng đồng các nhà phát triển?'\nGV cho xem ví dụ mã nguồn của một chương trình Python đơn giản và tệp thực thi (.exe) đã biên dịch.", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh thảo luận cặp đôi, phát biểu các lợi ích:\n- Người nhận có thể đọc hiểu cách hoạt động của phần mềm để học hỏi giải thuật.\n- Có thể tự tìm kiếm lỗi và sửa lỗi (debug) nhanh chóng.\n- Có thể bổ sung tính năng mới phù hợp với nhu cầu riêng của mình.\n- Tiết kiệm thời gian, không cần viết lại từ đầu những thuật toán đã có người làm tốt.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV nhận xét và dẫn dắt: Chia sẻ mã nguồn đã thúc đẩy tin học phát triển như vũ bão. Tuy nhiên, nếu ai cũng tự do lấy mã nguồn của người khác đi bán kiếm tiền mà không đóng góp lại thì tác giả gốc sẽ ra sao? Điều này dẫn tới sự ra đời của các loại phần mềm và các Giấy phép nguồn mở mà chúng ta sẽ tìm hiểu trong Bài 3.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức cốt lõi (45 phút)")

    # 2.1 Mục 1: Phân loại phần mềm theo cách chuyển giao sử dụng
    engine.add_paragraph_body("1. Phân loại phần mềm theo cách chuyển giao sử dụng (15 phút)", bold_prefix="2.1. ")
    engine.add_paragraph_body("GV hướng dẫn học sinh đọc SGK trang 15 - 16 và hoàn thành bảng phân loại 3 loại phần mềm cơ bản:", "a) Hướng dẫn tìm hiểu:")

    headers_type = ["Tiêu chí phân loại", "Phần mềm thương mại (Commercial)", "Phần mềm tự do (Free)", "Phần mềm nguồn mở (Open Source)"]
    rows_type = [
        ["Mục đích chuyển giao", "Để bán thu lợi nhuận hoặc khai thác kinh doanh.", "Cho phép người dùng tự do sử dụng không phải trả phí.", "Cho phép tự do sử dụng, cải tiến và phân phối lại cả mã nguồn."],
        ["Dạng phân phối chính", "Chủ yếu phân phối dưới dạng mã máy (đóng nguồn) để chống sao chép và chống sửa đổi.", "Có thể phân phối dưới dạng mã máy (ví dụ: Adobe Acrobat Reader) hoặc có mã nguồn.", "BẮT BUỘC cung cấp mã nguồn (Source code) cùng với mã máy."],
        ["Quyền sửa đổi, cải tiến", "Người dùng không được phép xem mã nguồn và không thể sửa đổi.", "Người dùng thường chỉ được dùng miễn phí, không được can thiệp sửa đổi mã máy.", "Người dùng có toàn quyền đọc, sửa đổi, nâng cấp và bổ sung tính năng mới."],
        ["Ví dụ điển hình", "Microsoft Office, Adobe Photoshop, Windows, AutoCAD.", "Acrobat Reader, Unikey (bản mã máy), VLC Player.", "Hệ điều hành Linux (Ubuntu), Android, LibreOffice, GIMP, Python, MySQL."]
    ]
    engine.add_comparison_table(headers_type, rows_type)
    engine.add_paragraph_body("Khái niệm FOSS (Free and Open Source Software): Thuật ngữ tổng quát chỉ phần mềm vừa tự do vừa mở mã nguồn, bảo đảm người dùng không bị ràng buộc bản quyền khép kín.", "• Ghi chú cốt lõi:")

    # 2.2 Mục 2: Giấy phép phần mềm nguồn mở
    engine.add_paragraph_body("2. Giấy phép phần mềm nguồn mở (10 phút)", bold_prefix="2.2. ")
    engine.add_paragraph_body("GV đặt câu hỏi: Phần mềm nguồn mở có phải là phần mềm 'vô chủ' muốn làm gì cũng được không? Tại sao lại cần Giấy phép (License)?", "a) Hướng dẫn phân tích:")

    headers_lic = ["Đặc điểm giấy phép", "Giấy phép GNU GPL (General Public License)", "Giấy phép Apache / MIT"]
    rows_lic = [
        ["Tổ chức ban hành", "Tổ chức Phần mềm Tự do (FSF - Free Software Foundation), bản 3.0 (2007).", "Tổ chức Apache Software Foundation / Viện Công nghệ MIT."],
        ["Quyền sao chép, phân phối", "Được tự do sao chép, phân phối lại (có thể thu phí chuyển giao nhưng phải kèm thông cáo bản quyền).", "Được tự do sao chép, phân phối lại cả mã nguồn và nhị phân."],
        ["Quy định với bản sửa đổi (Kế thừa)", "BẮT BUỘC phải công bố mã nguồn phần sửa đổi và BẮT BUỘC áp dụng giấy phép GNU GPL cho bản phát sinh (Copyleft).", "Linh hoạt hơn: Cho phép người sửa đổi có quyền ĐÓNG MÃ phần mới viết của mình để thương mại hóa."],
        ["Cam kết bảo hành", "Tác giả gốc tuyên bố miễn trừ hoàn toàn trách nhiệm bảo hành đối với các lỗi phát sinh.", "Miễn trừ trách nhiệm bảo hành tương tự."],
        ["Ý nghĩa pháp lí", "Bảo vệ cộng đồng không bị tư nhân hóa tài nguyên chung; duy trì tính mở bền vững cho mọi thế hệ.", "Thu hút các tập đoàn công nghệ lớn đóng góp vì họ có thể tích hợp vào sản phẩm thương mại."]
    ]
    engine.add_comparison_table(headers_lic, rows_lic)

    # 2.3 Mục 3: Vai trò của phần mềm thương mại và phần mềm nguồn mở
    engine.add_paragraph_body("3. Vai trò của phần mềm thương mại và phần mềm nguồn mở (10 phút)", bold_prefix="2.3. ")
    engine.add_paragraph_body("GV tổ chức thảo luận nhóm: Liệu phần mềm nguồn mở có thể thay thế hoàn toàn phần mềm thương mại trong tương lai không? Phân tích 4 tiêu chí so sánh (Bảng 3.2 SGK):", "a) Hướng dẫn thảo luận:")

    headers_role = ["Tiêu chí so sánh", "Phần mềm thương mại (Nguồn đóng)", "Phần mềm nguồn mở"]
    rows_role = [
        ["1. Chi phí đầu tư", "Giá thành cao, phải mua bản quyền cho từng thiết bị hoặc trả phí thuê bao định kì hàng năm.", "Chi phí bản quyền thường là 0 đồng; tiết kiệm tối đa ngân sách mua sắm phần mềm."],
        ["2. Hỗ trợ kĩ thuật & Bảo hành", "Được hỗ trợ kĩ thuật chính hãng chuyên nghiệp, có bảo hành và cam kết chất lượng dịch vụ (SLA).", "Chủ yếu dựa vào cộng đồng diễn đàn tự nguyện; không có đơn vị chịu trách nhiệm pháp lí trực tiếp bảo hành."],
        ["3. Tính minh bạch & An toàn", "Mã nguồn đóng kín bí mật, người dùng không thể tự kiểm tra có mã độc, cửa sau (backdoor) hay theo dõi ngầm hay không.", "Mã nguồn công khai, hàng triệu lập trình viên toàn cầu cùng rà soát, phát hiện và vá lỗi cực nhanh, độ an toàn cao."],
        ["4. Sự phụ thuộc nhà cung cấp", "Bị phụ thuộc hoàn toàn vào một nhà sản xuất duy nhất; nếu hãng dừng hỗ trợ thì khách hàng rơi vào bế tắc.", "Không phụ thuộc vào bất kì công ty nào; nếu dự án dừng, cộng đồng hoàn toàn có thể tiếp tục tự duy trì và phát triển."],
        ["5. Đối tượng khách hàng", "Rất thích hợp cho các doanh nghiệp, cơ quan tài chính cần bảo hành, tính đồng bộ và dịch vụ hỗ trợ 24/7.", "Rất thích hợp cho giáo dục, nghiên cứu khoa học, khởi nghiệp và các hệ thống máy chủ mạng độc lập."]
    ]
    engine.add_comparison_table(headers_role, rows_role)
    engine.add_paragraph_body("Kết luận sư phạm: Phần mềm thương mại và phần mềm nguồn mở không loại trừ nhau mà bổ trợ cho nhau, cùng thúc đẩy nền công nghiệp phần mềm thế giới phát triển mạnh mẽ.", "• Kết luận quan trọng:")

    # 2.4 Mục 4: Phần mềm chạy trên Internet (SaaS / Web App)
    engine.add_paragraph_body("4. Phần mềm chạy trên Internet (10 phút)", bold_prefix="2.4. ")
    engine.add_paragraph_body("GV cho HS trải nghiệm so sánh giữa Microsoft Word cài trên máy và Google Docs chạy trên trình duyệt web:", "a) Khái niệm & Đặc điểm:")

    headers_net = ["Đặc điểm so sánh", "Phần mềm chạy cục bộ trên máy tính (Desktop App)", "Phần mềm chạy trên Internet (Web-based / Cloud App)"]
    rows_net = [
        ["Môi trường cài đặt", "Cài đặt trực tiếp trên ổ đĩa cứng của từng máy tính cá nhân.", "Cài đặt và vận hành tập trung trên máy chủ (Web Server / Cloud) kết nối Internet."],
        ["Cách thức truy cập", "Mở trực tiếp trên hệ điều hành của máy tính đó.", "Truy cập thông qua trình duyệt web trên bất kì thiết bị nào có Internet (PC, Laptop, Smartphone, Tablet)."],
        ["Dung lượng ổ đĩa", "Tốn hàng gigabyte dung lượng ổ cứng để cài đặt phần mềm và lưu dữ liệu cục bộ.", "Gần như không tốn dung lượng ổ đĩa máy tính; dữ liệu được lưu trên đám mây."],
        ["Nâng cấp & Cập nhật", "Người dùng phải tự tải và cài các bản cập nhật, vá lỗi thủ công.", "Hệ thống tự động cập nhật phiên bản mới nhất trên máy chủ; người dùng luôn được dùng tính năng mới."],
        ["Khả năng cộng tác", "Rất khó làm việc nhóm đồng thời; phải gửi tệp đính kèm qua lại gây trùng lặp và xung đột phiên bản.", "Hỗ trợ làm việc nhóm đồng thời thời gian thực (Real-time collaboration): nhiều người cùng chỉnh sửa một văn bản."],
        ["Ví dụ điển hình", "Microsoft Office 2019, Adobe Photoshop CS6, AutoCAD.", "Google Docs/Sheets/Slides, Canva, Office 365 Online, Zoom, Figma."]
    ]
    engine.add_comparison_table(headers_net, rows_net)

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập củng cố kiến thức (15 phút)")
    engine.add_paragraph_body("Khắc sâu kiến thức về thị trường phần mềm thương mại, giấy phép nguồn mở và phân biệt phần mềm chạy trên Internet.", "a) Mục tiêu:")
    engine.add_paragraph_body("GV hướng dẫn học sinh làm việc cá nhân và trả lời các câu hỏi Luyện tập 1 & 2 (SGK trang 20):\n- Luyện tập 1: Vì sao nói phần mềm thương mại có thị trường riêng mà phần mềm nguồn mở không thể thay thế?\n- Luyện tập 2: Phần mềm rút tiền tự động tại cây ATM có phải là phần mềm chạy trên Internet không? Tại sao?", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh ghi câu trả lời ra vở và xung phong phát biểu trình bày lập luận logic.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV nhận xét, chuẩn hoá câu trả lời và nhấn mạnh: Phần mềm ATM chạy trên mạng WAN riêng của ngân hàng vì lí do an ninh tối mật, không phải mạng Internet công cộng.", "d) Tổ chức thực hiện:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng thực tế & Mở rộng kiến thức (10 phút)")
    engine.add_paragraph_body("Học sinh biết áp dụng kiến thức để tìm kiếm các giải pháp phần mềm nguồn mở thay thế trong thực tế học tập.", "a) Mục tiêu:")
    engine.add_paragraph_body("GV giao nhiệm vụ Vận dụng 1 & 2 (SGK trang 20):\n- Vận dụng 1: Tìm hiểu phần mềm đồ hoạ mã nguồn mở (Inkscape, GIMP) để chỉnh sửa ảnh vector và bitmap thay cho Adobe Illustrator / Photoshop.\n- Vận dụng 2: Ngôn ngữ lập trình Python có phải là phần mềm nguồn mở không? Hãy tìm hiểu giấy phép của Python.", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh lập bảng tổng hợp các phần mềm nguồn mở tương đương cho máy tính cá nhân và bài thuyết trình ngắn về Python Software Foundation License.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV hướng dẫn học sinh thực hiện tại nhà và nộp báo cáo qua Google Classroom / Padlet.", "d) Tổ chức thực hiện:")

    # IV. RUBRIC ĐÁNH GIÁ 4 MỨC ĐỘ
    engine.add_section_header("IV", "Ma trận Rubric đánh giá năng lực học sinh (4 mức độ)")

    headers_rubric = ["Tiêu chí đánh giá", "Mức 1: Cần cố gắng", "Mức 2: Đạt", "Mức 3: Khá", "Mức 4: Tốt / Xuất sắc"]
    rows_rubric = [
        ["1. Phân loại các loại phần mềm", "Chưa phân biệt được phần mềm thương mại, tự do và nguồn mở.", "Nêu được định nghĩa cơ bản nhưng còn nhầm lẫn giữa phần mềm tự do và nguồn mở.", "Phân biệt rõ ràng 3 loại phần mềm và lấy được ví dụ minh họa đúng.", "Phân tích sâu sắc ưu nhược điểm, bản chất kỹ thuật (mã máy vs mã nguồn) và FOSS."],
        ["2. Hiểu biết giấy phép nguồn mở", "Không biết tác dụng của giấy phép mã nguồn mở.", "Nêu được tên giấy phép GNU GPL nhưng chưa rõ các quy định cụ thể.", "Hiểu đúng các điều kiện của GNU GPL: quyền sửa đổi, phân phối và tính kế thừa mã nguồn.", "So sánh sâu sắc sự khác biệt giữa GNU GPL (Copyleft) và Apache/MIT; giải thích được tính bền vững."],
        ["3. So sánh nguồn mở & thương mại", "Chỉ nêu được sự khác biệt về mặt chi phí tiền bạc.", "Nêu được 2 - 3 tiêu chí trong bảng so sánh SGK.", "Phân tích đầy đủ 4 tiêu chí: Chi phí, Hỗ trợ kỹ thuật, Minh bạch, Phụ thuộc nhà cung cấp.", "Đánh giá toàn diện mối quan hệ biện chứng bổ trợ; chỉ ra được thị trường riêng của mỗi loại."],
        ["4. Ứng dụng phần mềm trên Internet", "Chưa phân biệt được phần mềm chạy trên Web và phần mềm cục bộ.", "Nêu được khái niệm và chỉ ra 1 - 2 ví dụ (Google Docs, Canva).", "Phân tích được 3 ưu điểm cốt lõi: dùng mọi nơi, không tốn ổ đĩa, cộng tác nhóm.", "Vận dụng thành thạo làm việc nhóm đồng thời trực tuyến, phân biệt được mạng Internet và mạng WAN riêng (ATM)."]
    ]
    engine.add_comparison_table(headers_rubric, rows_rubric)

    # V. HƯỚNG DẪN GIẢI CHI TIẾT TOÀN BỘ BÀI TẬP SGK VÀ SBT
    engine.add_section_header("V", "Đáp án tác giả và hướng dẫn giải toàn bộ bài tập SGK & SBT 3.1 - 3.8")

    # 1. Toàn bộ câu hỏi và bài tập SGK
    engine.add_subsection_header("1.", "Đáp án tác giả các hoạt động và câu hỏi củng cố trong Sách Giáo Khoa (SGK)")

    engine.add_callout_box(
        "HOẠT ĐỘNG KHỞI ĐỘNG & HOẠT ĐỘNG 1, 2 (SGK TRANG 15 - 17)",
        "• Câu hỏi khởi động (SGK Trang 15): Lợi ích của việc chia sẻ mã nguồn:\n"
        "  - Người nhận có thể đọc, học hỏi thuật toán và cách thiết kế chương trình từ chuyên gia.\n"
        "  - Dễ dàng phát hiện và sửa chữa các lỗi bảo mật hoặc sai sót logic.\n"
        "  - Có thể tái sử dụng các đoạn mã có sẵn để xây dựng phần mềm mới nhanh hơn, không phải 'phát minh lại chiếc bánh xe'.\n\n"
        "• Hoạt động 1 (SGK Trang 15): Tìm hiểu phân loại phần mềm:\n"
        "  - Phần mềm thương mại: Để bán thu tiền bản quyền, bảo vệ mã nguồn đóng kín để chống sao chép.\n"
        "  - Phần mềm tự do: Người dùng được tự do chạy chương trình phục vụ mọi mục đích mà không phải trả phí (thường ở dạng mã máy).\n"
        "  - Phần mềm nguồn mở: Nhà phát triển công bố công khai mã nguồn cùng với giấy phép cho phép cộng đồng sửa đổi và phân phối lại.\n\n"
        "• Hoạt động 2 (SGK Trang 16): Ý nghĩa của giấy phép mã nguồn mở:\n"
        "  - Bản quyền tác giả (Copyright) khẳng định quyền tác quyền của người viết ra phần mềm.\n"
        "  - Giấy phép (License) là văn bản pháp lí cho phép người dùng được làm những gì và phải tuân thủ điều kiện gì.\n"
        "  - Mâu thuẫn được giải quyết: Tác giả cho phép dùng và sửa tự do, nhưng NGƯỜI SỬA BẮT BUỘC phải mở mã nguồn phần sửa đổi (theo GNU GPL) để đóng góp ngược lại cho cộng đồng."
    )

    engine.add_callout_box(
        "CÂU HỎI CỦNG CỐ MỤC 1, 2, 3 (SGK TRANG 16, 17, 19)",
        "• Câu hỏi củng cố Mục 1 (SGK Trang 16):\n"
        "  - Đề bài: Phần mềm nguồn mở có phải là phần mềm miễn phí không?\n"
        "  - Đáp án chuẩn: KHÔNG nhất thiết. Phần mềm nguồn mở mang tính 'tự do' (Freedom) chứ không đồng nghĩa với 'miễn phí hoàn toàn' (Free of charge). Người phân phối mã nguồn mở vẫn có quyền thu phí dịch vụ đóng gói, chuyển giao, bảo trì và hỗ trợ kĩ thuật.\n\n"
        "• Câu hỏi củng cố Mục 2 (SGK Trang 17):\n"
        "  - Đề bài: Điểm cốt lõi nhất của giấy phép GNU GPL phiên bản 3.0 là gì?\n"
        "  - Đáp án chuẩn: Tính kế thừa bắt buộc (Copyleft). Bất kì ai sửa đổi hoặc phát triển phần mềm dựa trên mã nguồn GNU GPL đều BẮT BUỘC phải công bố mã nguồn phần sửa đổi và phải áp dụng chính giấy phép GNU GPL cho sản phẩm phát sinh đó.\n\n"
        "• Câu hỏi củng cố Mục 3 (SGK Trang 19):\n"
        "  - Đề bài: Nêu 2 ưu điểm lớn nhất của phần mềm thương mại so với phần mềm nguồn mở?\n"
        "  - Đáp án chuẩn: (1) Có dịch vụ bảo hành và hỗ trợ kĩ thuật chuyên nghiệp 24/7 từ chính hãng; (2) Có nguồn tài chính dồi dào từ doanh thu bán lẻ để đầu tư nghiên cứu các tính năng cao cấp phục vụ đại chúng."
    )

    engine.add_callout_box(
        "HOẠT ĐỘNG LUYỆN TẬP 1 & 2 (SGK TRANG 20)",
        "• Luyện tập 1 (SGK Trang 20): Vì sao phần mềm nguồn mở không thể thay thế hoàn toàn phần mềm thương mại?\n"
        "  - 1. Nhu cầu bảo hành pháp lí và cam kết chất lượng dịch vụ (SLA): Các tổ chức tài chính, ngân hàng, hàng không, y tế bắt buộc phải có hợp đồng pháp lí ràng buộc và chịu trách nhiệm bồi thường nếu xảy ra sự cố phần mềm. Nguồn mở hoạt động trên tinh thần tự nguyện, tác giả tuyên bố miễn trừ trách nhiệm bảo hành.\n"
        "  - 2. Nhu cầu 'phần mềm đặt hàng' chuyên biệt: Rất nhiều phần mềm được lập trình 'may đo' riêng biệt cho từng doanh nghiệp (hệ thống ERP, tính thuế, quản lí sản xuất), không thể có sẵn trên kho nguồn mở.\n"
        "  - 3. Trải nghiệm người dùng phổ thông: Phần mềm thương mại được đầu tư hàng tỉ USD để tối ưu giao diện trực quan, dễ dùng cho mọi người, trong khi nhiều dự án nguồn mở đòi hỏi kiến thức kĩ thuật cao.\n\n"
        "• Luyện tập 2 (SGK Trang 20): Phần mềm rút tiền ATM có phải phần mềm chạy trên Internet không?\n"
        "  - Đáp án chuẩn của tác giả SGV: KHÔNG PHẢI. Máy ATM chạy ứng dụng chuyên dụng kết nối với máy chủ ngân hàng thông qua mạng diện rộng riêng biệt (mạng WAN / Leased line nội bộ bảo mật cao), hoàn toàn KHÔNG CHẠY TRÊN MẠNG INTERNET CÔNG CỘNG vì yêu cầu bảo mật tài chính tối mật."
    )

    engine.add_callout_box(
        "HOẠT ĐỘNG VẬN DỤNG 1 & 2 (SGK TRANG 20)",
        "• Vận dụng 1: Khảo sát các phần mềm đồ hoạ mã nguồn mở thay thế Adobe:\n"
        "  - Đồ hoạ vector: Inkscape (thay thế cho Adobe Illustrator và CorelDraw), hỗ trợ chuẩn định dạng SVG mã nguồn mở.\n"
        "  - Đồ hoạ điểm ảnh (Bitmap): GIMP (GNU Image Manipulation Program) thay thế cho Adobe Photoshop, hỗ trợ làm việc với các lớp (layer), bộ lọc và phục chế ảnh xuất sắc.\n"
        "  - Đồ hoạ 3D và kĩ xảo: Blender (phần mềm 3D mã nguồn mở mạnh mẽ nhất thế giới hiện nay, cạnh tranh sòng phẳng với 3ds Max và Maya).\n\n"
        "• Vận dụng 2: Ngôn ngữ lập trình Python và tính nguồn mở:\n"
        "  - Ngôn ngữ Python là phần mềm nguồn mở 100%, được quản lí và phát triển bởi tổ chức phi lợi nhuận PSF (Python Software Foundation).\n"
        "  - Giấy phép: Python Software Foundation License (tương thích với GPL nhưng linh hoạt hơn, cho phép nhúng mã nguồn Python vào các sản phẩm thương mại đóng mã mà không bắt buộc mở mã)."
    )

    # 2. SBT 3.1 đến 3.8
    engine.add_subsection_header("2.", "Đáp án tác giả và hướng dẫn giải toàn bộ bài tập Sách Bài Tập (SBT 3.1 - 3.8)")

    engine.add_callout_box(
        "BÀI 3.1 & 3.2 (SBT TRANG 10 - ĐÁP ÁN TRANG 46)",
        "• Bài 3.1: Phát biểu nào sau đây là SAI về phần mềm nguồn mở?\n"
        "  A. Được tự do sử dụng mà không phải trả phí.\n"
        "  B. Được sử dụng miễn phí nhưng phải xin phép tác giả trước khi dùng.\n"
        "  C. Được cung cấp kèm mã nguồn.\n"
        "  D. Được phép sửa đổi và nâng cấp phần mềm.\n"
        "  -> Đáp án đúng: B (Phần mềm nguồn mở đã được cấp phép công khai cho tất cả mọi người, người dùng không cần phải gửi thư xin phép tác giả riêng lẻ).\n\n"
        "• Bài 3.2: Khái niệm 'Giấy phép phần mềm' (License) và lí do cần tuân thủ:\n"
        "  - Khái niệm: Giấy phép phần mềm là một văn bản quy định pháp lí nêu rõ các quyền lợi, nghĩa vụ và giới hạn mà tác giả cho phép người dùng thực hiện đối với phần mềm và mã nguồn.\n"
        "  - Lí do cần tuân thủ: (1) Tuân thủ luật pháp về Sở hữu trí tuệ; (2) Tôn trọng quyền tác giả và công sức của cộng đồng lập trình viên; (3) Tránh rủi ro pháp lí, bị kiện bồi thường thiệt hại; (4) Đảm bảo tính kế thừa và sự phát triển lành mạnh của cộng đồng mã nguồn mở."
    )

    engine.add_callout_box(
        "BÀI 3.3 & 3.4 (SBT TRANG 10 - ĐÁP ÁN TRANG 46 - 47)",
        "• Bài 3.3: Điều kiện ràng buộc quan trọng nhất của giấy phép GNU GPL là gì?\n"
        "  A. Không được phép phân phối lại.\n"
        "  B. Không được thu phí chuyển giao phần mềm.\n"
        "  C. Được tự do sửa đổi và có quyền đóng mã sản phẩm sửa đổi đó.\n"
        "  D. Sản phẩm sửa đổi phát sinh bắt buộc phải công bố mã nguồn và sử dụng cùng giấy phép GNU GPL.\n"
        "  -> Đáp án đúng: D (Đây là nguyên tắc kế thừa Copyleft bảo vệ mã nguồn mở).\n\n"
        "• Bài 3.4: Lập bảng so sánh 4 tiêu chí giữa phần mềm thương mại và phần mềm nguồn mở:\n"
        "  1. Chi phí: Thương mại đắt đỏ (mua license/thuê bao); Nguồn mở miễn phí bản quyền (0 đồng).\n"
        "  2. Hỗ trợ kĩ thuật: Thương mại có hỗ trợ chuyên nghiệp chính hãng; Nguồn mở chủ yếu qua diễn đàn cộng đồng.\n"
        "  3. Tính minh bạch: Thương mại đóng mã bí mật; Nguồn mở công khai, dễ kiểm soát mã độc.\n"
        "  4. Sự phụ thuộc: Thương mại phụ thuộc hoàn toàn vào một hãng sản xuất; Nguồn mở độc lập, không bị ràng buộc."
    )

    engine.add_callout_box(
        "BÀI 3.5 & 3.6 (SBT TRANG 10 - ĐÁP ÁN TRANG 47)",
        "• Bài 3.5: Dạng phổ biến nhất của phần mềm chạy trên Internet hiện nay là gì?\n"
        "  -> Đáp án chuẩn: Phần mềm chạy trên nền web (Web-based application / SaaS - Software as a Service). Người dùng chỉ cần một trình duyệt web (Chrome, Edge, Firefox, Safari) để sử dụng mà không cần cài đặt ứng dụng vào máy tính.\n\n"
        "• Bài 3.6: Kể tên ít nhất 5 phần mềm chạy trên Internet phổ biến mà em hay sử dụng trong học tập và đời sống:\n"
        "  1. Google Docs: Ứng dụng soạn thảo văn bản trực tuyến, lưu tự động trên Drive.\n"
        "  2. Google Sheets: Bảng tính trực tuyến hỗ trợ nhiều người cùng nhập liệu.\n"
        "  3. Canva: Nền tảng thiết kế đồ hoạ, poster, bài trình chiếu trực tuyến trên web.\n"
        "  4. Zoom / Microsoft Teams: Phần mềm hội họp và học trực tuyến từ xa qua mạng Internet.\n"
        "  5. Quizizz / Kahoot: Nền tảng trò chơi học tập và kiểm tra trắc nghiệm tương tác trực tuyến."
    )

    engine.add_callout_box(
        "BÀI 3.7 & 3.8 (SBT TRANG 10 - ĐÁP ÁN TRANG 47 - 48)",
        "• Bài 3.7: Phát biểu nào sau đây KHÔNG PHẢI là ưu điểm của phần mềm chạy trên Internet?\n"
        "  A. Sử dụng được ở mọi lúc, mọi nơi trên nhiều thiết bị khác nhau.\n"
        "  B. Không phụ thuộc vào điều kiện kĩ thuật mạng và tốc độ kết nối Internet.\n"
        "  C. Tiết kiệm dung lượng bộ nhớ và ổ đĩa của máy tính cá nhân.\n"
        "  D. Cho phép nhiều người cùng tham gia cộng tác đồng thời trên một tài liệu.\n"
        "  -> Đáp án đúng: B (Phát biểu này sai vì phần mềm chạy trên Internet BẮT BUỘC phải có kết nối mạng ổn định; nếu mất mạng thì người dùng không thể truy cập hoặc lưu trữ được dữ liệu).\n\n"
        "• Bài 3.8: Một trường học đang sử dụng phần mềm biên tập video thương mại có phí VideoPad. Em hãy đề xuất 3 phần mềm chỉnh sửa video nguồn mở miễn phí thay thế:\n"
        "  1. OpenShot Video Editor: Giao diện trực quan, rất dễ sử dụng cho học sinh, hỗ trợ cắt ghép video, chèn âm thanh, hiệu ứng chuyển cảnh và xuất video 4K hoàn toàn miễn phí.\n"
        "  2. Shotcut: Phần mềm dựng phim nguồn mở đa nền tảng (Windows, macOS, Linux), hỗ trợ nhiều định dạng video, bộ lọc màu nâng cao và khử rung hình ảnh.\n"
        "  3. Kdenlive: Trình dựng phim chuyên nghiệp của cộng đồng KDE Linux, có hệ thống timeline đa rãnh mạnh mẽ, tiêu đề 2D và hiệu ứng âm thanh phong phú (hoặc Blender Video Sequencer)."
    )

    # Lưu tài liệu ra file docx
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-11")
    os.makedirs(output_dir, exist_ok=True)
    docx_file = os.path.join(output_dir, "bai-03-phan-mem-nguon-mo-va-phan-mem-chay-tren-internet.docx")
    
    engine.save(docx_file)
    print(f"[OK] Đã tạo thành công Kế hoạch bài dạy DOCX chuẩn CV 5512 tại: {docx_file}")

if __name__ == "__main__":
    create_lop11_bai03_document()
