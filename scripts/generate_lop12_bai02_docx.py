# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 2: Trí tuệ nhân tạo trong khoa học và đời sống (Tin học 12 KNTT)
Chuẩn Công văn 5512/BGDĐT, tích hợp ma trận Rubric 4 mức độ và giải chi tiết toàn bộ 9 câu hỏi SGK và SGV.
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_lop12_bai02_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 12 - Bài 2",
        subtitle="Trí tuệ nhân tạo trong khoa học và đời sống"
    )

    # Đầu trang hành chính
    engine.add_administrative_header(
        school_name="SỞ GIÁO DỤC VÀ ĐÀO TẠO ...\nTRƯỜNG THPT ...",
        teacher_info="GIÁO VIÊN: ...\nTỔ CHUYÊN MÔN: TIN HỌC"
    )

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 2",
        lesson_name="Trí tuệ nhân tạo trong khoa học và đời sống",
        topic="Chủ đề 1: Máy tính và xã hội tri thức",
        duration="02 tiết (90 phút)",
        grade_badge="TIN HỌC 12 (KNTT)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Chỉ ra và phân tích được một số lĩnh vực của khoa học công nghệ và đời sống đã và đang phát triển mạnh mẽ dựa trên những thành tựu to lớn của Trí tuệ nhân tạo: Hệ chuyên gia, Y học & chăm sóc sức khoẻ, Giao thông vận tải, Tài chính ngân hàng, Sản xuất công nghiệp - nông nghiệp, Giáo dục cá nhân hoá và Sáng tạo nghệ thuật.", "•")
    engine.add_paragraph_body("Nêu và phân tích được ví dụ điển hình để thấy một hệ thống AI có tri thức, có khả năng suy luận và khả năng học hỏi (minh hoạ qua hệ thống xử lí ngôn ngữ tự nhiên tiên tiến ChatGPT của OpenAI và các trợ lí AI tạo sinh).", "•")
    engine.add_paragraph_body("Nhận thức sâu sắc và nêu được các cảnh báo quan trọng về sự phát triển của AI trong tương lai: Áp lực việc làm và nguy cơ thất nghiệp diện rộng, ảnh hưởng nghiêm trọng đến quyền riêng tư, sự thiếu minh bạch (vấn đề 'hộp đen' - Black box), các rủi ro an ninh - an toàn khi mô hình bị đầu độc hoặc tấn công mạng, và nguy cơ lạm dụng vũ khí tự động hoá.", "•")
    engine.add_paragraph_body("Nắm bắt các khía cạnh đạo đức và pháp lí: Sự cần thiết phải ban hành khung khổ pháp lí quản trị AI, ngăn cấm trao quyền sinh tử cho vũ khí sát thương tự hành và đảm bảo AI phát triển an toàn, có trách nhiệm vì lợi ích chung của nhân loại.", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa - Sử dụng và quản lý các phương tiện CNTT-TT): Nhận diện và biết cách sử dụng có chọn lọc, an toàn các ứng dụng AI trong học tập (tìm kiếm thông tin, dịch tài liệu, trợ lí ảo cá nhân hoá, kiểm tra lỗi lập trình).", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLb - Ứng xử phù hợp trong môi trường số): Có thái độ phản biện, biết đánh giá và phân biệt giữa quảng cáo phóng đại và năng lực thực tế của AI; không lạm dụng AI để gian lận học thuật hay sao chép vi phạm bản quyền.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc - Tư duy giải quyết vấn đề với sự hỗ trợ của CNTT-TT): Hiểu cách thức AI phân tích lượng dữ liệu lớn và tối ưu hoá quyết định (như thuật toán tìm đường thông minh của Google Maps).", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Chủ động tra cứu, tự cập nhật kiến thức về các tiến bộ công nghệ mới của AI trong nước và trên thế giới.", "•")
    engine.add_paragraph_body("Năng lực giao tiếp và hợp tác: Làm việc nhóm hiệu quả trong tranh luận về hai quan điểm tương lai của AI, lắng nghe và tôn trọng sự đa dạng trong góc nhìn xã hội.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Chăm chỉ: Tích cực tìm tòi các tư liệu khoa học, đọc và đối chiếu nhiều nguồn tài liệu để kiểm chứng tính xác thực của các phát biểu về AI.", "•")
    engine.add_paragraph_body("Trách nhiệm: Nhận thức rõ ràng trách nhiệm đạo đức của công dân số; ủng hộ việc sử dụng AI minh bạch, nhân văn và bảo vệ dữ liệu cá nhân của bản thân và cộng đồng.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Giáo án điện tử, slide trình chiếu PowerPoint 16:9 chuẩn thương hiệu VietTeach.", bold_prefix="• 1. Giáo viên: ")
    engine.add_paragraph_body("Máy tính kết nối Internet tốc độ cao, máy chiếu hoặc màn hình tương tác thông minh.", bold_prefix="• ")
    engine.add_paragraph_body("Video clip tư liệu: IBM Watson hỗ trợ chẩn đoán ung thư tại các bệnh viện lớn; Hệ thống xe tự hành Tesla/Waymo định vị và tránh chướng ngại vật; Mô phỏng cánh tay robot thông minh trong nhà máy tự động hoá; Tranh cãi quốc tế về vũ khí tự sát thương (Lethal Autonomous Weapons Systems - LAWS).", bold_prefix="• ")
    engine.add_paragraph_body("Trang web tương tác trực tuyến VietTeach Bài 2 (tích hợp sandbox Chatbot AI sửa code và sandbox Mô phỏng định tuyến Google Maps thời gian thực).", bold_prefix="• ")
    engine.add_paragraph_body("Phiếu học tập số 1 (Bảng ma trận 6 lĩnh vực ứng dụng của AI), Phiếu học tập số 2 (Phân tích 4 rủi ro đạo đức và giải pháp quản trị AI).", bold_prefix="• ")
    engine.add_paragraph_body("Sách giáo khoa Tin học 12 (KNTT), Sách giáo viên Tin học 12.", bold_prefix="• 2. Học sinh: ")
    engine.add_paragraph_body("Vở ghi bài, bút; smartphone hoặc máy tính bảng kết nối Wi-Fi để tham gia tranh biện trực tuyến và trải nghiệm ứng dụng bản đồ số Google Maps.", bold_prefix="• ")

    # III. TIẾN TRÌNH DẠY HỌC CHI TIẾT
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động: Diễn đàn tranh biện - AI thay thế hay đồng hành cùng con người? (10 phút)")
    engine.add_paragraph_body("Tạo mâu thuẫn nhận thức và kích thích tư duy phản biện của học sinh trước hai luồng quan điểm đối lập về tương lai phát triển của Trí tuệ nhân tạo.", "a) Mục tiêu:")
    engine.add_paragraph_body("Giáo viên trình chiếu hai luồng quan điểm trong SGK trang 9:\n- Quan điểm 1: Trong tương lai, AI sẽ có thể thông minh hơn nhiều và thay thế hoàn toàn con người.\n- Quan điểm 2: AI có thể làm được nhiều việc nhưng không thể thay thế con người.\nYêu cầu học sinh giơ tay biểu quyết và cử đại diện nêu lập luận bảo vệ góc nhìn của nhóm mình.", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh sôi nổi thảo luận và đưa ra các lập luận xác đáng:\n- Nhóm ủng hộ QĐ 1: AI xử lí dữ liệu lớn cực nhanh, không mệt mỏi, độ chính xác cao, tự học liên tục nên sẽ làm chủ các ngành tự động hoá, phân tích tài chính và y tế.\n- Nhóm ủng hộ QĐ 2: AI thiếu cảm xúc, không có đạo đức, ý thức và sự sáng tạo bản nguyên; nhiều quyết định xã hội và nhân văn bắt buộc phải do con người phán xét.\n- GV kết luận: Tương lai nằm ở sự cân bằng hợp tác: AI phát triển như một công cụ hỗ trợ mở rộng năng lực con người.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV nhận xét, ghi nhận sự đa dạng trong tư duy của học sinh và chuyển ý: Để hiểu vì sao AI tạo nên những kỳ tích lẫn nỗi lo lắng sâu sắc như vậy, chúng ta cùng nghiên cứu Bài 2: Trí tuệ nhân tạo trong khoa học và đời sống.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức mới
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (45 phút)")

    # 2.1 AI và sự phát triển của một số lĩnh vực
    engine.add_paragraph_body("Nhiệm vụ 1: Trí tuệ nhân tạo và sự phát triển của một số lĩnh vực (20 phút)", bold_prefix="2.1. ")
    engine.add_paragraph_body("GV chia lớp thành 4 nhóm chuyên gia tìm hiểu các lĩnh vực ứng dụng của AI theo SGK trang 9 - 11, kết hợp kiến thức thực tế để hoàn thành bảng tổng hợp.", "a) Hướng dẫn tìm hiểu:")
    
    headers_domains = ["Lĩnh vực ứng dụng", "Vai trò và thành tựu đột phá của AI", "Ví dụ / Ứng dụng thực tế điển hình"]
    rows_domains = [
        ["Hệ chuyên gia (Expert Systems)", "Phát triển từ việc suy diễn dựa trên luật tĩnh của chuyên gia sang khả năng tự học từ dữ liệu lớn (Machine Learning) để hình thành luật mới.", "Hệ chẩn đoán y khoa MYCIN; các hệ thống trợ giúp pháp lí, phân loại hồ sơ tư pháp."],
        ["Y học & Chăm sóc sức khoẻ", "Cải thiện chất lượng hình ảnh chẩn đoán, phát hiện cấu trúc bất thường (khối u, tổn thương vi mô), gợi ý phác đồ điều trị kịp thời.", "IBM Watson for Oncology hỗ trợ điều trị ung thư; AI phân tích ảnh X-quang phổi và nhãn khoa."],
        ["Giao thông vận tải", "Phát triển phương tiện tự lái an toàn; hệ thống đèn tín hiệu giao thông thông minh; định tuyến tránh ùn tắc thời gian thực.", "Xe tự hành Tesla Autopilot, Waymo; hệ thống điều phối giao thông thông minh đô thị."],
        ["Tài chính & Ngân hàng", "Tự động hoá xử lí chứng từ, phát hiện và ngăn chặn gian lận giao dịch thẻ (Fraud Detection), phân tích thị trường hỗ trợ đầu tư.", "Hệ thống cảnh báo gian lận tự động của Visa/MasterCard; chatbot tư vấn tài chính cá nhân."],
        ["Sản xuất (Công nghiệp - Nông nghiệp)", "Công nghiệp: Robot tự động hoá dây chuyền lắp ráp và kiểm tra KCS.\nNông nghiệp: Trang trại thông minh, dự đoán mùa vụ, tối ưu tưới tiêu.", "Dây chuyền lắp ráp ô tô tự động hoá bằng robot; máy bay không người lái phun thuốc bảo vệ thực vật chính xác."],
        ["Giáo dục & Đào tạo", "Nền tảng học tập thích ứng (Adaptive Learning) cá nhân hoá theo trình độ từng học sinh; trợ lí ảo hỗ trợ giải đáp 24/7.", "Coursera, Duolingo, Khan Academy gợi ý bài học cá nhân hoá; trợ lí học tập sửa bài tự động."]
    ]
    engine.add_comparison_table(headers_domains, rows_domains)
    engine.add_paragraph_body("GV chốt kiến thức cốt lõi: 'Ngày nay, nhiều lĩnh vực của khoa học công nghệ và đời sống đã và đang phát triển mạnh mẽ dựa trên những thành tựu to lớn của AI. Có thể nói AI đã trở thành một phần không thể thiếu của cuộc sống hiện đại.'", bold_prefix="• Ghi nhớ 1: ")

    # 2.2 Trí tuệ nhân tạo và một vài cảnh báo
    engine.add_paragraph_body("Nhiệm vụ 2: Khả năng của AI thế hệ mới (ChatGPT) và các cảnh báo nguy cơ (25 phút)", bold_prefix="2.2. ")
    engine.add_paragraph_body("GV hướng dẫn học sinh phân tích trường hợp ChatGPT (OpenAI) để nhận diện 3 khả năng: có tri thức, có khả năng suy luận, có khả năng học; sau đó thảo luận 4 nguy cơ cảnh báo của AI.", "a) Hướng dẫn tìm hiểu:")
    
    headers_chatgpt = ["Khả năng của hệ thống AI", "Biểu hiện cụ thể ở ChatGPT", "Ý nghĩa công nghệ"]
    rows_chatgpt = [
        ["Có tri thức (Knowledge)", "Được huấn luyện trên hàng trăm tỉ token văn bản đa ngôn ngữ, bao quát kiến thức từ khoa học tự nhiên, xã hội, văn học đến lập trình máy tính.", "Kho tri thức khổng lồ giúp AI trở thành bách khoa toàn thư tương tác trực tiếp."],
        ["Có khả năng suy luận (Reasoning)", "Đọc hiểu câu hỏi phức tạp, linh hoạt đưa ra câu trả lời theo ngữ cảnh; phát hiện lỗi logic và lỗi cú pháp lập trình (Hình 2.2 SGK).", "Không chỉ lặp lại câu chữ có sẵn mà biết tổng hợp, diễn giải và giải quyết vấn đề."],
        ["Có khả năng học (Learning)", "Ghi nhớ ngữ cảnh hội thoại liên tục, tiếp nhận phản hồi hiệu chỉnh của người dùng để cải thiện câu trả lời tiếp theo.", "Mô hình học tăng cường từ phản hồi con người (RLHF), thích nghi linh hoạt."]
    ]
    engine.add_comparison_table(headers_chatgpt, rows_chatgpt)

    engine.add_paragraph_body("Bên cạnh các lợi ích to lớn, AI kéo theo những nguy cơ nghiêm trọng cần cảnh báo:", bold_prefix="• Bốn nguy cơ cảnh báo lớn: ")
    engine.add_paragraph_body("1. Áp lực thất nghiệp: AI tự động hoá nhiều công việc từ lao động chân tay đến lao động trí óc (soạn thảo, đồ hoạ, dịch thuật, lập trình cơ bản), gia tăng nguy cơ thất nghiệp và phân hoá giàu nghèo.", "  -")
    engine.add_paragraph_body("2. Xâm phạm quyền riêng tư: Hệ thống AI cần thu thập lượng dữ liệu cá nhân khổng lồ, dẫn tới nguy cơ lộ lọt bí mật đời tư, theo dõi người dùng trái phép.", "  -")
    engine.add_paragraph_body("3. Thiếu minh bạch ('Hộp đen' - Black box): Các mạng nơ-ron sâu phức tạp đưa ra kết luận mà chính các nhà khoa học cũng không giải thích tường tận được nguyên nhân, gây khó khăn cho việc truy cứu trách nhiệm pháp lí.", "  -")
    engine.add_paragraph_body("4. Rủi ro an ninh, an toàn: Nguy cơ bị tấn công đầu độc mô hình dữ liệu (Adversarial Attacks) dẫn đến quyết định sai lầm chết người (chẩn đoán y tế sai, xe tự lái gây tai nạn, vũ khí tự động sát thương dân thường).", "  -")
    engine.add_paragraph_body("Khía cạnh đạo đức và pháp lí: Bắt buộc phải có khung pháp lí nghiêm ngặt, tuyệt đối cấm giao toàn quyền quyết định cho AI điều khiển vũ khí sát thương.", bold_prefix="• Đạo đức AI: ")

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Hoạt động luyện tập (20 phút)")
    engine.add_paragraph_body("Củng cố kiến thức thông qua làm việc nhóm giải quyết 2 bài tập luyện tập trong SGK trang 13 và bộ câu hỏi trắc nghiệm khách quan 3 định dạng.", "a) Mục tiêu:")
    engine.add_paragraph_body("Tổ chức cho học sinh làm việc theo cặp:\n- Bài 1 (SGK trang 13): Nêu các ứng dụng AI sử dụng hình ảnh để tương tác với con người.\n- Bài 2 (SGK trang 13): Vì sao cần ngăn cấm việc giao toàn quyền quyết định cho AI điều khiển vũ khí sát thương?\n- Thực hiện bài tập trắc nghiệm 3 dạng trên trang web tương tác VietTeach.", "b) Nội dung:")
    engine.add_paragraph_body("Sản phẩm bài làm của học sinh:\n- Bài 1: Apple Face ID (nhận dạng khuôn mặt 3D mở khoá máy); Google Lens (tìm kiếm và dịch văn bản qua ảnh chụp); Xe tự lái Tesla/Waymo (nhận diện biển báo và vật cản qua camera); Hệ thống y tế đọc phim X-quang/MRI.\n- Bài 2: Máy móc vô cảm không có đạo đức và lòng trắc ẩn; AI có thể nhầm lẫn dân thường với mục tiêu; hệ thống dễ bị hack hoặc lỗi dữ liệu gây thảm hoạ; vi phạm quyền sống cơ bản của con người.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV nhận xét, chuẩn hoá câu trả lời và tuyên dương các học sinh có lập luận sâu sắc.", "d) Tổ chức thực hiện:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Hoạt động vận dụng (15 phút)")
    engine.add_paragraph_body("Vận dụng kiến thức bài học để giải thích cơ chế thông minh của ứng dụng bản đồ chỉ đường Google Maps trong đời sống hàng ngày.", "a) Mục tiêu:")
    engine.add_paragraph_body("Học sinh thảo luận nhóm 4 em: Phân tích cách thức hoạt động của Google Maps và chỉ ra ít nhất 4 biểu hiện tính năng 'thông minh' của ứng dụng này.", "b) Nội dung:")
    engine.add_paragraph_body("Báo cáo của học sinh chỉ ra 5 biểu hiện thông minh:\n1. Thu thập dữ liệu lớn thời gian thực từ GPS của hàng triệu smartphone đang lưu thông trên đường.\n2. Thuật toán tối ưu hoá kết hợp Machine Learning để dự báo trước khả năng ùn tắc và tính toán thời gian di chuyển (ETA) chính xác đến từng phút.\n3. Tự động đề xuất lộ trình thay thế nhanh hơn ngay khi phát hiện có tai nạn giao thông hoặc đoạn đường thi công phía trước.\n4. Tích hợp trợ lí giọng nói AI giúp người lái xe tương tác rảnh tay an toàn.\n5. Tích hợp dữ liệu địa điểm thông minh: gợi ý trạm xăng, quán ăn, đánh giá của cộng đồng.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV đánh giá sản phẩm và hướng dẫn học sinh tiếp tục trải nghiệm sandbox Google Maps trên nền tảng VietTeach.", "d) Tổ chức thực hiện:")

    # IV. BẢNG TIÊU CHÍ ĐÁNH GIÁ (RUBRIC)
    engine.add_section_header("IV", "Bảng tiêu chí đánh giá năng lực học sinh (Rubric)")
    
    headers_rubric = ["Tiêu chí đánh giá", "Mức 1: Chưa đạt (Dưới 5.0)", "Mức 2: Đạt (5.0 - 6.4)", "Mức 3: Khá (6.5 - 7.9)", "Mức 4: Tốt (8.0 - 10.0)"]
    rows_rubric = [
        ["1. Nhận diện các lĩnh vực ứng dụng của AI", "Chưa nêu được lĩnh vực nào hoặc nhầm lẫn với tự động hoá thông thường.", "Kể tên được 2 - 3 lĩnh vực ứng dụng của AI nhưng chưa nêu được ví dụ cụ thể.", "Chỉ ra được 4 - 5 lĩnh vực phát triển mạnh mẽ nhờ AI kèm ví dụ thực tế.", "Phân tích sâu sắc cả 6 lĩnh vực (Y tế, Giao thông, Tài chính, Sản xuất, Giáo dục, Nghệ thuật) kèm vai trò đột phá của AI."],
        ["2. Hiểu khả năng của hệ thống AI (ChatGPT)", "Không chỉ ra được đặc trưng tri thức, suy luận hay học hỏi của AI.", "Nêu được ChatGPT biết trả lời câu hỏi nhưng coi như máy tìm kiếm thông thường.", "Chỉ ra được ChatGPT có tri thức rộng, có khả năng suy luận ngữ cảnh và học hỏi.", "Phân tích thấu đáo cơ chế huấn luyện dữ liệu lớn, suy luận sửa code và năng lực thích ứng của mô hình ngôn ngữ lớn."],
        ["3. Đánh giá cảnh báo nguy cơ và đạo đức AI", "Chỉ nhìn thấy mặt tích cực của AI, không nhận thức được nguy cơ.", "Nêu được nguy cơ thất nghiệp nhưng chưa nêu được các khía cạnh an ninh, quyền riêng tư.", "Chỉ ra được 3 nguy cơ (thất nghiệp, quyền riêng tư, hộp đen) và hiểu vì sao cấm vũ khí tự hành.", "Đánh giá toàn diện 4 nguy cơ, vấn đề hộp đen, rủi ro an ninh mạng và đề xuất giải pháp chính sách quản trị AI an toàn, nhân văn."],
        ["4. Vận dụng phân tích Google Maps", "Không giải thích được tại sao Google Maps lại 'thông minh'.", "Chỉ biết Google Maps là bản đồ tìm đường qua vệ tinh GPS.", "Giải thích được cơ chế thu thập dữ liệu giao thông thời gian thực và tự đổi lộ trình khi kẹt xe.", "Phân tích trọn vẹn cả 5 biểu hiện thông minh: Dữ liệu lớn thời gian thực, thuật toán ML dự báo ùn tắc, đề xuất tuyến đường tránh, trợ lí giọng nói và hệ sinh thái địa điểm."]
    ]
    engine.add_comparison_table(headers_rubric, rows_rubric)

    # V. HƯỚNG DẪN GIẢI CHI TIẾT CÂU HỎI VÀ BÀI TẬP SGK / SGV
    engine.add_section_header("V", "Đáp án tác giả và hướng dẫn giải toàn bộ câu hỏi SGK & SGV")

    # Câu 1: Khởi động
    engine.add_subsection_header("1.", "Hướng dẫn giải Hoạt động Khởi động (SGK Trang 9)")
    engine.add_callout_box(
        "HOẠT ĐỘNG KHỞI ĐỘNG (SGK TRANG 9 - HƯỚNG DẪN TÁC GIẢ SGV TRANG 26 - 28)",
        "• Đề bài: Trong các cuộc tranh luận về AI thường có hai quan điểm sau:\n"
        "  - Quan điểm 1: Trong tương lai, AI sẽ có thể thông minh hơn nhiều và thay thế hoàn toàn con người.\n"
        "  - Quan điểm 2: AI có thể làm được nhiều việc nhưng không thể thay thế con người.\n"
        "  Em ủng hộ quan điểm nào trong hai quan điểm trên? Vì sao?\n"
        "• Lời giải chi tiết từ tác giả SGV:\n"
        "  - Cả hai quan điểm này đều có cơ sở khoa học và lập luận chính đáng:\n"
        "    + Ủng hộ Quan điểm 1: AI đang phát triển với tốc độ cấp số nhân, năng lực xử lí dữ liệu lớn vượt xa não bộ con người, tự động hoá hoàn toàn dây chuyền sản xuất, tự ra quyết định đầu tư tài chính và lái xe an toàn, ít sai sót.\n"
        "    + Ủng hộ Quan điểm 2: AI dẫu tinh vi vẫn là cỗ máy mô phỏng thuật toán; AI hoàn toàn thiếu cảm xúc, không có ý thức, lòng trắc ẩn và trực giác sáng tạo bản nguyên. Các quyết định phức tạp về mặt đạo đức, pháp lí và nhân văn bắt buộc phải có sự phán xét của con người.\n"
        "  - Kết luận sư phạm: Trong thực tế tương lai, điểm cân bằng tối ưu là AI phát triển mạnh mẽ đóng vai trò 'trí tuệ tăng cường' (Augmented Intelligence) đồng hành, hỗ trợ và nâng cao năng lực của con người, chứ không thể thay thế hoàn toàn vị thế chủ thể của con người trong xã hội."
    )

    # Câu 2: Hoạt động 1
    engine.add_subsection_header("2.", "Hướng dẫn giải Hoạt động 1: Lĩnh vực phát triển nhờ AI (SGK Trang 9)")
    engine.add_callout_box(
        "HOẠT ĐỘNG 1: LĨNH VỰC PHÁT TRIỂN MẠNH MẼ NHỜ AI (SGK TRANG 9 - SGV TRANG 27)",
        "• Đề bài: Hãy chỉ ra một vài lĩnh vực mà em tìm hiểu được qua phương tiện thông tin đại chúng và Internet đang có thay đổi lớn lao nhờ ứng dụng AI.\n"
        "• Lời giải tác giả chi tiết:\n"
        "  1. Hậu cần và vận chuyển (Logistics): Tối ưu hoá hải trình và tuyến đường giao hàng chặng cuối, dự báo nhu cầu kho bãi, robot tự hành bốc dỡ hàng trong kho thông minh (như kho tự động của Amazon).\n"
        "  2. Bảo mật và an ninh mạng: Giám sát lưu lượng mạng 24/7, phát hiện sớm các cuộc tấn công DDoS và mã độc tống tiền (Ransomware), ngăn chặn gian lận giao dịch tức thì.\n"
        "  3. Năng lượng và môi trường: Điều phối mạng lưới điện thông minh (Smart Grid), dự báo sản lượng điện gió, điện mặt trời và giám sát biến đổi khí hậu thông qua ảnh vệ tinh AIoT."
    )

    # Câu 3: Củng cố Mục 1
    engine.add_subsection_header("3.", "Hướng dẫn giải Câu hỏi Củng cố Mục 1 (SGK Trang 10)")
    engine.add_callout_box(
        "CÂU HỎI CỦNG CỐ MỤC 1 TRANG 10 (SGK & SGV TRANG 28)",
        "• Đề bài: Hãy chỉ ra một vài lĩnh vực có sự phát triển đột phá nhờ những thành tựu của AI.\n"
        "• Lời giải tác giả chi tiết:\n"
        "  Học sinh cần nêu được ít nhất 3 lĩnh vực tiêu biểu kèm tác động đột phá:\n"
        "  - Y học: Ứng dụng IBM Watson for Oncology và các mô hình thị giác máy tính giúp chẩn đoán sớm ung thư, đọc phim cộng hưởng từ (MRI) chính xác hơn mắt thường.\n"
        "  - Giao thông: Sự ra đời của xe tự hành cấp độ cao (Tesla, Waymo) và hệ thống camera giao thông thông minh tự động phạt nguội, điều tiết chu kì đèn tín hiệu.\n"
        "  - Tài chính ngân hàng: Hệ thống phát hiện gian lận tự động khoá thẻ khi có giao dịch bất thường trong vài phần nghìn giây; hệ thống chấm điểm tín dụng tự động hoá."
    )

    # Câu 4: Hoạt động 2
    engine.add_subsection_header("4.", "Hướng dẫn giải Hoạt động 2: Tương lai của AI (SGK Trang 11)")
    engine.add_callout_box(
        "HOẠT ĐỘNG 2: NHỮNG HÌNH DUNG VỀ TƯƠNG LAI CỦA AI (SGK TRANG 11 - SGV TRANG 28)",
        "• Đề bài: Trên cơ sở những thông tin về sự phát triển của AI ngày nay, hãy cho biết những suy nghĩ của em về tương lai của AI.\n"
        "• Lời giải tác giả chi tiết:\n"
        "  Định hướng học sinh trình bày xoay quanh 3 trục chính:\n"
        "  1. Phạm vi ứng dụng ngày càng sâu rộng: AI sẽ thâm nhập vào mọi ngóc ngách của đời sống, từ robot gia đình, trợ lí chăm sóc người già đến thám hiểm không gian vũ trụ.\n"
        "  2. Mức độ thông minh tiệm cận AGI: AI không chỉ dừng lại ở các tác vụ hẹp (Narrow AI) mà sẽ tiến dần đến Trí tuệ nhân tạo tổng quát (AGI), có khả năng chuyển giao tri thức liên ngành và sáng tạo nghệ thuật độc lập.\n"
        "  3. Thách thức xã hội to lớn: Cần sự phối hợp ba bên giữa Chính phủ (ban hành luật đạo đức AI), Doanh nghiệp (đầu tư an toàn và bảo mật) và Người dân (nâng cao năng lực số, chủ động thích ứng nghề nghiệp)."
    )

    # Câu 5: Củng cố Mục 2 - Câu 1
    engine.add_subsection_header("5.", "Hướng dẫn giải Câu hỏi Củng cố 1 Trang 13 (Mục 2 SGK)")
    engine.add_callout_box(
        "CÂU HỎI CỦNG CỐ 1 TRANG 13 (SGK & SGV TRANG 28 - 29)",
        "• Đề bài: Trên cơ sở các phân tích về khả năng xử lí ngôn ngữ của ChatGPT ở trên, hãy chỉ ra một vài ví dụ ứng dụng AI cũng có khả năng đọc hiểu, trả lời câu hỏi của người dùng.\n"
        "• Lời giải tác giả chi tiết:\n"
        "  - Trợ lí ảo giọng nói: Siri (Apple), Google Assistant, Amazon Alexa có khả năng nghe hiểu khẩu lệnh ngôn ngữ tự nhiên, tra cứu thông tin thời tiết, đặt báo thức và điều khiển thiết bị nhà thông minh.\n"
        "  - Chatbot chăm sóc khách hàng: Hệ thống chatbot trên website các ngân hàng (Vietcombank, MB Bank, Techcombank) và các sàn thương mại điện tử (Shopee, Lazada) tự động giải đáp thắc mắc về số dư, trạng thái đơn hàng 24/7.\n"
        "  - Công cụ dịch thuật thông minh: Google Translate, DeepL hiểu ngữ cảnh câu và thành ngữ để dịch tự nhiên giữa hàng trăm thứ tiếng.\n"
        "  - Nền tảng giáo dục thông minh: Coursera, Duolingo sử dụng AI để chấm bài tự luận tiếng Anh và giải thích chi tiết lỗi ngữ pháp."
    )

    # Câu 6: Củng cố Mục 2 - Câu 2
    engine.add_subsection_header("6.", "Hướng dẫn giải Câu hỏi Củng cố 2 Trang 13 (Mục 2 SGK)")
    engine.add_callout_box(
        "CÂU HỎI CỦNG CỐ 2 TRANG 13 (SGK & SGV TRANG 29)",
        "• Đề bài: Hãy nêu một số nguy cơ có thể xảy ra liên quan tới việc phát triển AI.\n"
        "• Lời giải tác giả chi tiết:\n"
        "  Ngoài 4 nguy cơ trong SGK (Thất nghiệp, Xâm phạm riêng tư, Hộp đen thiếu minh bạch, Rủi ro an ninh an toàn), học sinh có thể chỉ ra các nguy cơ xã hội mở rộng theo SGV:\n"
        "  1. Trầm trọng hoá tình trạng bất bình đẳng xã hội: Các quốc gia và tập đoàn công nghệ nắm giữ độc quyền siêu máy tính và dữ liệu AI sẽ chi phối phần còn lại của thế giới.\n"
        "  2. Tội phạm mạng và vũ khí tự động hoá: Kẻ xấu có thể sử dụng AI để tạo mã độc tự biến hình tinh vi hoặc deepfake lừa đảo chuyển tiền trực tuyến.\n"
        "  3. Xói mòn các giá trị đạo đức con người: Con người trở nên phụ thuộc thụ động vào máy móc, giảm sút năng lực tư duy độc lập và suy thoái các mối quan hệ tình cảm đời thực."
    )

    # Câu 7: Luyện tập 1
    engine.add_subsection_header("7.", "Hướng dẫn giải Bài tập Luyện tập 1 (SGK Trang 13)")
    engine.add_callout_box(
        "BÀI TẬP LUYỆN TẬP 1 (SGK TRANG 13 - HƯỚNG DẪN TÁC GIẢ SGV TRANG 29)",
        "• Đề bài: ChatGPT là hệ thống AI sử dụng ngôn ngữ để tương tác với con người. Hãy nêu một vài ứng dụng AI sử dụng hình ảnh để tương tác.\n"
        "• Lời giải tác giả chi tiết:\n"
        "  1. Xác thực sinh trắc học Face ID (Apple): Sử dụng camera TrueDepth chiếu 30.000 điểm hồng ngoại vô hình lên khuôn mặt, AI nhận dạng khuôn mặt 3D để mở khoá điện thoại ngay cả khi đeo khẩu trang hay trong bóng tối.\n"
        "  2. Google Lens: Người dùng chỉ camera vào bông hoa, con côn trùng, bức tranh hoặc đoạn văn bản tiếng nước ngoài; AI thị giác máy tính sẽ nhận dạng đối tượng và cung cấp thông tin tra cứu tức thì.\n"
        "  3. Hệ thống lái tự động trên ô tô (Tesla, Waymo): Sử dụng mạng lưới camera quang học 360 độ kết hợp mạng nơ-ron nhận diện thời gian thực người đi bộ, làn đường, biển báo tốc độ và đèn giao thông.\n"
        "  4. Ứng dụng tạo ảnh nghệ thuật tạo sinh (Midjourney, DALL-E, Adobe Firefly): Tương tác qua lại bằng hình ảnh, cho phép người dùng đưa vào ảnh phác thảo để AI sinh ra tác phẩm hoàn chỉnh theo đúng phong cách yêu cầu."
    )

    # Câu 8: Luyện tập 2
    engine.add_subsection_header("8.", "Hướng dẫn giải Bài tập Luyện tập 2 (SGK Trang 13)")
    engine.add_callout_box(
        "BÀI TẬP LUYỆN TẬP 2 (SGK TRANG 13 - HƯỚNG DẪN TÁC GIẢ SGV TRANG 29 - 30)",
        "• Đề bài: Vì sao cần ngăn cấm việc giao toàn quyền quyết định cho AI điều khiển vũ khí sát thương?\n"
        "• Lời giải tác giả chi tiết (4 Lí do cốt lõi theo SGV):\n"
        "  1. Nguy cơ đưa ra quyết định sai lầm thảm khốc: Trong bối cảnh chiến trường phức tạp và hỗn loạn, cảm biến và thuật toán AI có thể nhầm lẫn dân thường vô tội với lực lượng đối kháng, dẫn đến thương vong nghiêm trọng.\n"
        "  2. Nguy cơ bị tấn công mạng và chiếm quyền điều khiển: Hệ thống vũ khí AI có thể bị hacker thâm nhập, đầu độc tập dữ liệu huấn luyện hoặc chuyển hướng tấn công ngược lại chính các mục tiêu dân sự của quốc gia mình.\n"
        "  3. Nguy cơ chạy đua vũ trang và lạm dụng vũ lực: Vũ khí tự động giá rẻ không đòi hỏi binh lính trực tiếp tham chiến sẽ làm giảm ngưỡng quyết định phát động chiến tranh của các thế lực hiếu chiến.\n"
        "  4. Vi phạm nghiêm trọng đạo đức và quyền sống của con người: Sinh mệnh con người là tối thượng; việc để một cỗ máy thuật toán vô cảm quyết định sự sống chết của con người là sự suy đồi nhân tính và vi phạm nghiêm trọng luật nhân đạo quốc tế."
    )

    # Câu 9: Vận dụng
    engine.add_subsection_header("9.", "Hướng dẫn giải Bài tập Vận dụng: Google Maps (SGK Trang 13)")
    engine.add_callout_box(
        "BÀI TẬP VẬN DỤNG (SGK TRANG 13 - HƯỚNG DẪN TÁC GIẢ SGV TRANG 30 - 31)",
        "• Đề bài: Hãy tìm hiểu cách thức hoạt động của ứng dụng tìm đường trên Google Maps để nhận biết các biểu hiện 'thông minh' của ứng dụng này.\n"
        "• Lời giải tác giả chi tiết (Tóm tắt 5 biểu hiện thông minh chuẩn SGV):\n"
        "  1. Thu thập dữ liệu lớn liên tục (Big Data): Google Maps tổng hợp dữ liệu GPS và tốc độ di chuyển thực tế từ hàng trăm triệu thiết bị smartphone Android/iOS đang lưu thông trên đường cùng dữ liệu ảnh vệ tinh và báo cáo cộng đồng.\n"
        "  2. Xử lí dữ liệu và tối ưu lộ trình bằng Machine Learning: Không chỉ tìm đường ngắn nhất về khoảng cách địa lí (thuật toán Dijkstra thuần tuý), AI của Google Maps còn phân tích mô hình lưu lượng xe theo từng khung giờ trong tuần để tính toán thời gian di chuyển dự kiến (ETA) với độ chính xác cao.\n"
        "  3. Cập nhật giao thông thời gian thực và tự động đề xuất lộ trình thay thế: Khi phát hiện tuyến đường phía trước xảy ra tắc nghẽn, sự cố tai nạn hoặc công trường sửa chữa, AI sẽ lập tức đưa ra cảnh báo và tự động vẽ lại tuyến đường mới thông thoáng hơn để tiết kiệm thời gian.\n"
        "  4. Tích hợp dữ liệu khu vực và gợi ý theo ngữ cảnh: Tự động gợi ý các tiện ích dọc đường như trạm xăng gần nhất khi đang lái xe đường dài, hiển thị mức độ đông đúc của nhà hàng, siêu thị theo thời gian thực.\n"
        "  5. Giao diện tương tác giọng nói và Street View: Tích hợp Google Assistant để người lái xe ra lệnh giọng nói rảnh tay an toàn; chế độ Live View AR chỉ đường trực quan bằng mũi tên 3D trên màn hình camera."
    )

    # Lưu tài liệu
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-12")
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-02-tri-tue-nhan-tao-trong-khoa-hoc-va-doi-song.docx")
    engine.save(out_path)
    print(f"[OK] Đã tạo thành công Kế hoạch bài dạy Word tại: {out_path}")

if __name__ == "__main__":
    create_lop12_bai02_document()
