# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 1: Làm quen với Trí tuệ nhân tạo (Tin học 12 KNTT)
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

def create_lop12_bai01_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 12 - Bài 1",
        subtitle="Làm quen với Trí tuệ nhân tạo"
    )

    # Đầu trang hành chính
    engine.add_administrative_header(
        school_name="SỞ GIÁO DỤC VÀ ĐÀO TẠO ...\nTRƯỜNG THPT ...",
        teacher_info="GIÁO VIÊN: ...\nTỔ CHUYÊN MÔN: TIN HỌC"
    )

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 1",
        lesson_name="Làm quen với Trí tuệ nhân tạo",
        topic="Chủ đề 1: Máy tính và xã hội tri thức",
        duration="02 tiết (90 phút)",
        grade_badge="TIN HỌC 12 (KNTT)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Trình bày được sơ lược khái niệm Trí tuệ nhân tạo (AI): khả năng của máy tính có thể làm những công việc mang tính trí tuệ của con người như đọc chữ, hiểu tiếng nói, dịch thuật, lái xe hay học hỏi và ra quyết định.", "•")
    engine.add_paragraph_body("Chỉ ra và giải thích được 5 đặc trưng cơ bản của AI: Khả năng học (Learning), Khả năng suy luận (Reasoning), Khả năng nhận thức (Perception), Khả năng hiểu ngôn ngữ (Language understanding) và Khả năng giải quyết vấn đề (Problem solving).", "•")
    engine.add_paragraph_body("Phân biệt được hai cấp độ: Trí tuệ nhân tạo hẹp (Narrow AI / Weak AI) và Trí tuệ nhân tạo tổng quát (General AI / Strong AI / AGI); nhận thức được các hệ thống AI hiện nay đều thuộc phạm trù AI hẹp.", "•")
    engine.add_paragraph_body("Phân biệt rõ ràng giữa hệ thống AI và các hệ thống tự động hoá cơ học thuần tuý (dựa trên rơ-le hoặc cảm biến ngắt mạch cố định).", "•")
    engine.add_paragraph_body("Nêu được ví dụ minh hoạ và phân tích các đặc trưng trí tuệ trong các ứng dụng điển hình của AI: Hệ chuyên gia (MYCIN), Robot thông minh (Asimo, Atlas), Google Dịch, Nhận dạng khuôn mặt (Face ID), Nhận dạng chữ viết tay (OCR), Trợ lí ảo (Siri, Alexa, Google Assistant).", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa - Sử dụng và quản lý các phương tiện CNTT-TT): Nhận diện và biết cách sử dụng an toàn, hiệu quả các công cụ và ứng dụng tích hợp AI trong đời sống, học tập và công việc hàng ngày.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc - Tư duy giải quyết vấn đề với sự hỗ trợ của CNTT-TT): Phân tích logic cách thức một hệ thống AI học từ dữ liệu, nhận thức môi trường và đưa ra dự đoán hoặc hành động giải quyết vấn đề.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLd - Ứng dụng CNTT-TT trong học và tự học): Khai thác các ứng dụng AI như dịch thuật, trợ lí ảo và công cụ nhận dạng để hỗ trợ nâng cao hiệu suất học tập.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự tìm kiếm tài liệu, theo dõi các xu hướng phát triển mới của AI và phản biện khách quan về vai trò của công nghệ.", "•")
    engine.add_paragraph_body("Năng lực giao tiếp và hợp tác: Làm việc nhóm tích cực để thảo luận, phân loại các ứng dụng AI và trình bày kết quả trước tập thể.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Chăm chỉ: Tích cực tìm tòi, khám phá các thuật ngữ công nghệ mới; kiên nhẫn thử nghiệm và tương tác với các ứng dụng trí tuệ nhân tạo.", "•")
    engine.add_paragraph_body("Trách nhiệm: Có ý thức sử dụng AI một cách trung thực, tuân thủ đạo đức học đường, tôn trọng quyền riêng tư dữ liệu và bảo vệ an toàn thông tin cá nhân.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Giáo án điện tử, slide trình chiếu PowerPoint 16:9 chuẩn thương hiệu VietTeach.", bold_prefix="• 1. Giáo viên: ")
    engine.add_paragraph_body("Máy tính có kết nối Internet tốc độ cao, máy chiếu hoặc màn hình cảm ứng tương tác.", bold_prefix="• ")
    engine.add_paragraph_body("Video clip tư liệu: Lịch sử phép thử Turing (1950), Hội thảo Dartmouth (1956), Robot Asimo di chuyển và chào hỏi, Robot Atlas của Boston Dynamics nhào lộn, Xe tự lái nhận diện vật cản.", bold_prefix="• ")
    engine.add_paragraph_body("Ứng dụng demo trực tiếp: Google Translate (tính năng dịch hình ảnh tức thì), Siri / Google Assistant (ra lệnh giọng nói), Quick, Draw! của Google hoặc trình giả lập nhận diện chữ số OCR.", bold_prefix="• ")
    engine.add_paragraph_body("Phiếu học tập số 1 (Phân loại 5 đặc trưng AI), Phiếu học tập số 2 (Ma trận so sánh AI vs Tự động hoá).", bold_prefix="• ")
    engine.add_paragraph_body("Sách giáo khoa Tin học 12 (KNTT), Sách giáo viên Tin học 12.", bold_prefix="• 2. Học sinh: ")
    engine.add_paragraph_body("Vở ghi bài, bút; điện thoại thông minh hoặc máy tính cá nhân để trải nghiệm trợ lí ảo hoặc công cụ dịch máy.", bold_prefix="• ")

    # III. TIẾN TRÌNH DẠY HỌC CHI TIẾT
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động: Huyền thoại Alibaba và Bí ẩn Trí tuệ máy (10 phút)")
    engine.add_paragraph_body("Khơi gợi trí tò mò của học sinh về khát vọng biến đồ vật vô tri thành cỗ máy biết suy nghĩ như con người; bước đầu phân biệt giữa tự động hoá cơ học đơn thuần và hành vi trí tuệ của AI.", "a) Mục tiêu:")
    engine.add_paragraph_body("Giáo viên kể câu chuyện Alibaba mở cửa đá bằng câu thần chú 'Vừng ơi, mở ra!', sau đó đặt câu hỏi tình huống SGK trang 5:\nTrong các trường hợp sau, trường hợp nào có ứng dụng AI?\n  A. Ấm đun nước tự ngắt điện khi nước sôi.\n  B. Máy tìm kiếm Google (Google Search).\n  C. Cửa đóng mở tự động ở các siêu thị, nhà hàng.\n  D. Guồng nước quay để dẫn nước lên đồng ruộng.", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh thảo luận cặp đôi và đưa ra phán đoán ban đầu. Đại diện các nhóm trả lời: Đáp án đúng là B (Google Search). Các trường hợp A, C, D là các thiết bị tự động hoá cơ học hoặc dùng cảm biến vật lí đơn giản, không có tư duy hay khả năng học hỏi trí tuệ.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV ghi nhận các ý kiến của học sinh (kể cả những ý kiến nhầm lẫn rằng cửa tự động là AI) và dẫn dắt vào bài mới: Tại sao cửa tự động siêu thị không phải là AI mà Google Search lại là AI? Chúng ta cùng khám phá qua Bài 1: Làm quen với Trí tuệ nhân tạo.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức mới
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (45 phút)")

    # 2.1 Khái niệm AI và 5 đặc trưng cốt lõi
    engine.add_paragraph_body("Nhiệm vụ 1: Khái niệm Trí tuệ nhân tạo và 5 đặc trưng cốt lõi (18 phút)", bold_prefix="2.1. ")
    engine.add_paragraph_body("GV tổ chức cho HS đọc SGK trang 5 - 6, giải thích khái niệm AI từ Bách khoa toàn thư Britannica và phân tích 5 đặc trưng trí tuệ.", "a) Hướng dẫn tìm hiểu:")
    engine.add_paragraph_body("Định nghĩa chuẩn: Trí tuệ nhân tạo (AI - Artificial Intelligence) là khả năng của máy tính có thể làm những công việc mang tính trí tuệ của con người như đọc chữ, hiểu tiếng nói, dịch thuật, lái xe hay khả năng học và ra quyết định.", bold_prefix="• Khái niệm: ")
    engine.add_paragraph_body("Cột mốc lịch sử: Năm 1950, nhà toán học người Anh Alan Turing đề xuất 'Phép thử Turing' (Turing Test) để kiểm tra máy tính có trí thông minh hay không. Năm 1956, tại Hội thảo Dartmouth (Mỹ), nhà khoa học John McCarthy chính thức đặt ra thuật ngữ 'Artificial Intelligence'.", bold_prefix="• Cột mốc lịch sử: ")

    headers_chars = ["Đặc trưng cơ bản của AI", "Bản chất khái niệm", "Ví dụ minh chứng thực tế"]
    rows_chars = [
        ["1. Khả năng học (Learning)", "Khả năng thu thập, tích luỹ thông tin từ dữ liệu quá khứ và kinh nghiệm để tự điều chỉnh thuật toán và cải thiện hiệu suất.", "Hệ thống khuyến nghị YouTube/TikTok học thói quen xem của người dùng để gợi ý video ngày càng chính xác."],
        ["2. Khả năng suy luận (Reasoning)", "Vận dụng các quy tắc logic, tri thức và mối liên hệ giữa các sự kiện để đưa ra kết luận hoặc quyết định hợp lí.", "Hệ chuyên gia y tế MYCIN suy luận dựa trên hơn 600 luật để chẩn đoán vi khuẩn gây nhiễm trùng máu."],
        ["3. Khả năng nhận thức (Perception)", "Thu nhận và cảm nhận thông tin từ môi trường xung quanh thông qua các cảm biến (camera, micro, radar, lidar) và chuyển đổi thành tín hiệu để phân tích.", "Xe ô tô tự lái (Tesla, Waymo) nhận thức làn đường, phát hiện người đi bộ, biển báo và xe cộ xung quanh bằng hệ thống thị giác máy tính."],
        ["4. Khả năng hiểu ngôn ngữ (Language)", "Khả năng phân tích cú pháp, ngữ nghĩa, ngữ cảnh của ngôn ngữ tự nhiên do con người sử dụng.", "Google Dịch hiểu ngữ cảnh câu văn để dịch chuẩn xác; Siri hiểu lệnh giọng nói 'Hãy đặt báo thức lúc 6 giờ sáng'."],
        ["5. Khả năng giải quyết vấn đề (Problem solving)", "Tìm kiếm các giải pháp tối ưu hoặc hành động thích hợp trong những tình huống phức tạp, không chắc chắn.", "AlphaGo giải bài toán cờ vây siêu phức tạp bằng cách tính toán hàng triệu nước cờ để đánh bại nhà vô địch thế giới."]
    ]
    engine.add_comparison_table(headers_chars, rows_chars)

    # 2.2 Phân loại AI và Phân biệt AI với Tự động hoá
    engine.add_paragraph_body("Nhiệm vụ 2: Phân loại AI và Phân biệt AI với Tự động hoá cơ học (12 phút)", bold_prefix="2.2. ")
    engine.add_paragraph_body("GV trình chiếu sơ đồ phân loại AI thành hai cấp độ và tổ chức thảo luận bảng phân biệt AI và Tự động hoá.", "a) Hướng dẫn tìm hiểu:")

    headers_classify = ["Tiêu chí phân loại", "Trí tuệ nhân tạo hẹp (Narrow AI / Weak AI)", "Trí tuệ nhân tạo tổng quát (General AI / AGI)"]
    rows_classify = [
        ["Mục tiêu thiết kế", "Được xây dựng và huấn luyện chuyên biệt để giải quyết một nhiệm vụ duy nhất hoặc một phạm vi rất hẹp.", "Có trí tuệ phổ quát, khả năng tự học, suy nghĩ, thích nghi và thực hiện đa năng như một con người."],
        ["Khả năng thích ứng", "Không thể tự chuyển giao tri thức sang lĩnh vực khác (ví dụ AI chơi cờ vua không thể làm thơ hay lái xe).", "Có khả năng giải quyết bất kì vấn đề nhận thức nào mà con người có thể làm được trong mọi lĩnh vực."],
        ["Tình trạng thực tế", "Đang phát triển bùng nổ; toàn bộ các hệ thống AI trên thế giới hiện nay đều thuộc phạm trù này.", "Hiện vẫn là mục tiêu nghiên cứu dài hạn của nhân loại, chưa có cỗ máy nào đạt tới đẳng cấp này."]
    ]
    engine.add_comparison_table(headers_classify, rows_classify)

    engine.add_paragraph_body("Phân biệt bản chất giữa AI và Tự động hoá thông thường:", bold_prefix="• Phân biệt cốt lõi: ")
    engine.add_paragraph_body("Hệ thống tự động hoá truyền thống chỉ thực thi lặp đi lặp lại một chuỗi lệnh cố định hoặc phản ứng cơ học với ngưỡng kích hoạt (ví dụ: rơ-le nhiệt ngắt khi nóng, cảm biến hồng ngoại mở cửa khi có vật chắn). Chúng hoàn toàn không có khả năng học hỏi từ dữ liệu, không có suy luận logic và không thể thích ứng với ngữ cảnh mới. Ngược lại, hệ thống AI bắt buộc phải hội tụ ở các mức độ khác nhau một hoặc nhiều đặc trưng trí tuệ (học, suy luận, nhận thức, hiểu ngôn ngữ, giải quyết vấn đề).", "  - ")

    # 2.3 Một số ứng dụng tiêu biểu của AI
    engine.add_paragraph_body("Nhiệm vụ 3: Khám phá các ứng dụng tiêu biểu của AI qua dòng lịch sử (15 phút)", bold_prefix="2.3. ")
    engine.add_paragraph_body("GV hướng dẫn HS tìm hiểu SGK trang 7 - 8, chia nhóm thuyết trình về các ứng dụng lịch sử và hiện đại:", "a) Hướng dẫn tìm hiểu:")

    headers_apps = ["Nhóm ứng dụng", "Đại diện tiêu biểu", "Mô tả công nghệ & Đặc trưng AI thể hiện"]
    rows_apps = [
        ["1. Hệ chuyên gia (Expert System)", "MYCIN (1972 - Stanford)", "Tích hợp hơn 600 luật suy diễn chuyên gia để chẩn đoán bệnh nhiễm trùng máu và khuyến cáo phác đồ kháng sinh. Thể hiện năng lực suy luận và giải quyết vấn đề."],
        ["2. Robot thông minh (Smart Robot)", "Asimo (Honda 1986), Atlas (Boston Dynamics), Optimus (Tesla)", "Robot dạng người có khả năng tự giữ thăng bằng, leo cầu thang, nhận diện khuôn mặt, vượt chướng ngại vật phức tạp. Thể hiện khả năng nhận thức môi trường và giải quyết vấn đề di chuyển."],
        ["3. Dịch tự động (Machine Translation)", "Google Translate (2006 đến nay)", "Hỗ trợ hơn 100 ngôn ngữ, sử dụng mạng nơ-ron học sâu để nắm bắt ngữ pháp, ngữ cảnh toàn câu. Thể hiện năng lực học từ dữ liệu lớn và hiểu ngôn ngữ tự nhiên."],
        ["4. Nhận dạng khuôn mặt (Face Recognition)", "Apple Face ID, Camera an ninh thông minh", "Trích xuất các điểm đặc trưng hình học 3D trên khuôn mặt để định danh người dùng ngay cả khi thay đổi kiểu tóc, đeo kính. Thể hiện năng lực nhận thức thị giác và phân loại."],
        ["5. Nhận dạng chữ viết tay (OCR)", "Hệ thống chấm thi, số hoá văn bản lưu trữ", "Phân tích nét chữ viết tay thành văn bản số hoá chính xác. Thể hiện năng lực nhận thức hình ảnh và phân loại mẫu ký tự."],
        ["6. Trợ lí ảo (Virtual Assistant)", "Siri, Alexa, Google Assistant, Bixby", "Lắng nghe giọng nói, nhận diện câu lệnh, tìm kiếm câu trả lời và điều khiển thiết bị thông minh trong nhà. Thể hiện năng lực nhận thức âm thanh, hiểu ngôn ngữ và hành động hợp lí."]
    ]
    engine.add_comparison_table(headers_apps, rows_apps)

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập: Mổ xẻ năng lực trí tuệ của Dịch máy và Trợ lí ảo (20 phút)")
    engine.add_paragraph_body("Khắc sâu kiến thức bằng cách phân tích cụ thể 5 đặc trưng AI được biểu hiện như thế nào trong hai ứng dụng phổ biến nhất hiện nay: phần mềm dịch máy và trợ lí ảo.", "a) Mục tiêu:")
    engine.add_paragraph_body("GV giao nhiệm vụ cho các nhóm hoàn thành bảng phân tích 5 năng lực trí tuệ của Dịch máy và Trợ lí ảo (bài tập Luyện tập SGK trang 8).", "b) Nội dung:")
    
    headers_prac = ["Năng lực trí tuệ", "Biểu hiện ở phần mềm Dịch máy", "Biểu hiện ở Trợ lí ảo (Siri, Alexa, Google)"]
    rows_prac = [
        ["Khả năng học (Learning)", "Học từ hàng tỉ cặp câu song ngữ (văn bản gốc - bản dịch) trên Internet để tối ưu hoá trọng số dịch ngày càng tự nhiên.", "Học từ các câu lệnh, thói quen sinh hoạt và lịch sử tìm kiếm của người dùng để phản hồi cá nhân hoá."],
        ["Khả năng suy luận (Reasoning)", "Xác định mối quan hệ giữa các từ/cụm từ trong ngữ cảnh toàn câu để chọn từ đồng nghĩa chính xác nhất.", "Suy luận ý định thực sự của người dùng khi ra lệnh bằng lời nói ngập ngừng hoặc câu rút gọn."],
        ["Khả năng nhận thức (Perception)", "Nhận thức cấu trúc kí tự văn bản, nhận dạng văn bản từ hình ảnh chụp camera hoặc tệp âm thanh.", "Cảm nhận và nhận diện giọng nói (Speech-to-Text), phân biệt giọng chủ nhân với tiếng ồn xung quanh."],
        ["Khả năng hiểu ngôn ngữ", "Phân tích ngữ pháp, sắc thái cảm xúc, thành ngữ để chuyển tải chính xác giữa hai ngôn ngữ khác nhau.", "Hiểu câu hỏi tự nhiên bằng ngôn ngữ đời thường (ví dụ: 'Hôm nay ra đường có cần mang ô không?')."],
        ["Khả năng giải quyết vấn đề", "Xử lí các câu trúc đa nghĩa, từ chuyên ngành hoặc tiếng lóng phức tạp mà từ điển thông thường bó tay.", "Tự động kết nối chuỗi hành động: mở bản đồ chỉ đường, gửi tin nhắn, bật đèn phòng khách theo khẩu lệnh."]
    ]
    engine.add_comparison_table(headers_prac, rows_prac)

    engine.add_paragraph_body("Bảng phân tích hoàn chỉnh được các nhóm trình bày, đại diện nhóm phản biện lẫn nhau; GV chuẩn hoá kiến thức.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV nhận xét, đánh giá tinh thần làm việc nhóm và lưu ý: Dù dịch máy và trợ lí ảo rất thông minh, chúng vẫn thuộc loại AI hẹp, đôi khi vẫn gặp lỗi hiểu sai ngữ cảnh văn hoá hoặc lỗi ngữ pháp tinh tế.", "d) Tổ chức thực hiện:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng: Khảo sát Trợ lí ảo và Đạo đức sử dụng AI (15 phút)")
    engine.add_paragraph_body("Giúp học sinh liên hệ kiến thức đã học vào thực tế đời sống; rèn luyện kĩ năng sử dụng các công cụ AI văn minh, trung thực và an toàn.", "a) Mục tiêu:")
    engine.add_paragraph_body("GV giao nhiệm vụ dự án nhỏ về nhà:\n1. Dùng điện thoại thông minh thử nghiệm một trợ lí ảo (Siri, Google Assistant) với 3 câu hỏi thuộc các thể loại: tra cứu thông tin khoa học, yêu cầu hài hước và ra lệnh thực hiện tác vụ trên máy. Ghi lại kết quả phản hồi của trợ lí ảo.\n2. Viết đoạn văn ngắn (10 - 15 dòng) trả lời câu hỏi: 'Học sinh THPT nên ứng dụng Trí tuệ nhân tạo vào việc học như thế nào để phát triển tư duy mà không bị phụ thuộc hoặc vi phạm đạo đức học đường?'", "b) Nội dung:")
    engine.add_paragraph_body("Bản báo cáo trải nghiệm và bài luận ngắn được nộp trên hệ thống học tập trực tuyến (LMS) của lớp trước tiết học tiếp theo.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV hướng dẫn tiêu chí đánh giá, nhắc nhở học sinh luôn giữ tinh thần tự học chủ động và bảo vệ dữ liệu cá nhân khi tương tác với các ứng dụng trí tuệ nhân tạo.", "d) Tổ chức thực hiện:")

    # IV. MA TRẬN RUBRIC ĐÁNH GIÁ 4 MỨC ĐỘ
    engine.add_section_header("IV", "Ma trận Rubric đánh giá năng lực học sinh (Chuẩn 4 mức độ)")

    headers_rubric = ["Tiêu chí đánh giá", "Mức 1: Chưa đạt", "Mức 2: Đạt", "Mức 3: Khá", "Mức 4: Tốt"]
    rows_rubric = [
        [
            "1. Khái niệm AI và phân biệt Tự động hoá",
            "Chưa nêu được định nghĩa AI hoặc nhầm lẫn AI với các cơ cấu cơ học đóng ngắt mạch.",
            "Nêu được định nghĩa AI cơ bản; phân biệt được ấm đun nước/cửa tự động không phải là AI.",
            "Giải thích được bản chất vì sao cửa siêu thị hay ấm nước không phải AI; chỉ ra Google Search là AI.",
            "Phân tích sâu sắc ranh giới giữa tự động hoá cổ điển và AI; lấy thêm các ví dụ thực tiễn phong phú."
        ],
        [
            "2. 5 Đặc trưng cơ bản của AI",
            "Chỉ liệt kê được dưới 3 đặc trưng, chưa giải thích được ý nghĩa các đặc trưng.",
            "Liệt kê đủ 5 đặc trưng: Học, Suy luận, Nhận thức, Hiểu ngôn ngữ, Giải quyết vấn đề.",
            "Giải thích rõ ràng nội dung từng đặc trưng và lấy được ví dụ thực tế cho mỗi đặc trưng.",
            "Phân tích được sự kết hợp đa tầng giữa các đặc trưng trong các cỗ máy hiện đại như xe tự lái Tesla."
        ],
        [
            "3. Phân biệt Narrow AI và AGI",
            "Không phân biệt được AI hẹp và AI tổng quát, ngộ nhận AI ngày nay đã có ý thức như người.",
            "Chỉ ra được toàn bộ AI hiện nay là Narrow AI; AGI là mục tiêu hướng tới trong tương lai.",
            "So sánh rõ ràng ưu điểm và giới hạn của Narrow AI; phân tích tính đa năng, linh hoạt của AGI.",
            "Đánh giá khách quan triển vọng và thách thức công nghệ, đạo đức khi nhân loại tiến tới kỷ nguyên AGI."
        ],
        [
            "4. Phân tích các ứng dụng điển hình",
            "Kể tên được một vài ứng dụng nhưng không chỉ ra được công nghệ hay đặc trưng AI bên trong.",
            "Kể tên được MYCIN, Asimo, Google Translate, Face ID, OCR, trợ lí ảo.",
            "Phân tích được các đặc trưng AI trong MYCIN (suy luận), Asimo (nhận thức), Face ID (nhận dạng mẫu).",
            "Mổ xẻ đa chiều cách thức Google Translate và trợ lí ảo học từ dữ liệu lớn để hoàn thiện dịch vụ."
        ],
        [
            "5. Đạo đức và ý thức sử dụng AI",
            "Phụ thuộc thụ động vào AI, sao chép nguyên văn bài làm từ chatbot mà không kiểm chứng.",
            "Nhận thức được AI là công cụ hỗ trợ, có ý thức tự kiểm tra lại thông tin do AI cung cấp.",
            "Sử dụng AI có chọn lọc, bảo vệ dữ liệu cá nhân, tuân thủ liêm chính học thuật trong nhà trường.",
            "Trở thành người hướng dẫn bạn bè khai thác AI văn minh, phản biện logic và chia sẻ giải pháp an toàn."
        ]
    ]
    engine.add_comparison_table(headers_rubric, rows_rubric)

    # V. HƯỚNG DẪN GIẢI CHI TIẾT CÂU HỎI SGK VÀ SGV
    engine.add_section_header("V", "Đáp án tác giả và hướng dẫn giải chi tiết toàn bộ câu hỏi SGK & SGV")

    # 1. Khởi động SGK
    engine.add_subsection_header("1.", "Hướng dẫn giải Hoạt động Khởi động (SGK Trang 5)")

    engine.add_callout_box(
        "HOẠT ĐỘNG KHỞI ĐỘNG (SGK TRANG 5 - HƯỚNG DẪN TÁC GIẢ SGV TRANG 21)",
        "• Đề bài: Trong các trường hợp sau, trường hợp nào có ứng dụng AI?\n"
        "   A. Cơ chế tự ngắt điện khi nước sôi của ấm đun nước.\n"
        "   B. Máy tìm kiếm Google (Google Search).\n"
        "   C. Cửa ra vào đóng mở tự động ở các siêu thị, nhà hàng.\n"
        "   D. Guồng nước quay để dẫn nước lên ruộng đồng.\n"
        "• Đáp án tác giả chuẩn: Chỉ có trường hợp B (Máy tìm kiếm Google) là ứng dụng của AI.\n"
        "• Phân tích sư phạm chuyên sâu của tác giả:\n"
        "   - Trường hợp A: Cơ chế tự ngắt của ấm đun nước thuần tuý dựa trên nguyên tắc dãn nở nhiệt của một rơ-le nhiệt (thanh lưỡng kim). Khi nước sôi, nhiệt độ làm cong rơ-le và ngắt cơ học mạch điện. Đây là tự động hoá cơ học, hoàn toàn không có trí tuệ hay dữ liệu.\n"
        "   - Trường hợp B: Google Search sử dụng Học máy (Machine Learning) để xếp hạng kết quả, Xử lí ngôn ngữ tự nhiên (NLP) để hiểu ý định tìm kiếm của người dùng và mạng nơ-ron nhân tạo để cá nhân hoá kết quả. Đây là ứng dụng AI đỉnh cao.\n"
        "   - Trường hợp C: Cửa tự động siêu thị chỉ sử dụng cảm biến quang, hồng ngoại hoặc radar để phát hiện có vật chuyển động chắn ngang thì kích hoạt mô tơ kéo cửa. Không có khả năng nhận biết ai đi qua hay học hỏi. (Lưu ý: Nếu cửa thông minh có tích hợp camera nhận diện khuôn mặt Face ID thì phần nhận diện đó mới là AI).\n"
        "   - Trường hợp D: Guồng nước vận hành hoàn toàn nhờ động lực học dòng chảy của nước làm quay cánh quạt cơ học, không có yếu tố máy tính hay trí tuệ."
    )

    # 2. Câu hỏi hộp xanh trang 7
    engine.add_subsection_header("2.", "Hướng dẫn giải Câu hỏi Hộp xanh Trang 7 (Mục 1 SGK)")

    engine.add_callout_box(
        "CÂU HỎI DỪNG 1 & 2 TRANG 7 (SGK & SGV TRANG 21 - 22)",
        "• Câu 1: Những đặc trưng của AI được thể hiện qua các khả năng nào?\n"
        "  - Đáp án chuẩn: Đặc trưng của AI được thể hiện qua 5 khả năng cốt lõi: (1) Khả năng học (Learning); (2) Khả năng suy luận (Reasoning); (3) Khả năng nhận thức (Perception); (4) Khả năng hiểu ngôn ngữ (Language understanding); (5) Khả năng giải quyết vấn đề (Problem solving).\n\n"
        "• Câu 2: Các phần mềm dịch tự động hay phần mềm kiểm tra lỗi chính tả có phải là ứng dụng AI hay không? Giải thích.\n"
        "  - Đáp án chuẩn: Có, các phần mềm dịch tự động và kiểm tra lỗi chính tả đều là các ứng dụng của AI.\n"
        "  - Giải thích chi tiết từ SGV: Bởi vì chúng có khả năng thực hiện các nhiệm vụ đòi hỏi trí thông minh của con người:\n"
        "    + Phần mềm dịch máy: Tự động dịch văn bản từ ngôn ngữ này sang ngôn ngữ khác. Đây là nhiệm vụ đòi hỏi sự hiểu biết sâu sắc về ngữ pháp, từ vựng, ngữ cảnh (hiểu ngôn ngữ), khả năng suy luận logic giữa hai hệ thống ngôn ngữ và khả năng học hỏi liên tục từ dữ liệu song ngữ.\n"
        "    + Phần mềm kiểm tra lỗi chính tả: Tự động phát hiện và đề xuất sửa lỗi từ ngữ trong câu. Đây là nhiệm vụ đòi hỏi hiểu biết ngữ pháp, nhận thức cấu trúc từ và khả năng phân tích ngữ cảnh của văn bản.\n"
        "  - Lưu ý thêm: Đây là các ví dụ minh hoạ cho Trí tuệ nhân tạo hẹp (Narrow AI), tuy rất thông minh ở phạm vi dịch thuật nhưng vẫn có thể mắc lỗi khi gặp văn bản có cấu trúc câu mơ hồ hoặc tiếng lóng mới."
    )

    # 3. Câu hỏi hộp xanh trang 8
    engine.add_subsection_header("3.", "Hướng dẫn giải Câu hỏi Hộp xanh Trang 8 (Mục 2 SGK)")

    engine.add_callout_box(
        "CÂU HỎI DỪNG 1 & 2 TRANG 8 (SGK)",
        "• Câu 1: Em hãy nêu một ứng dụng AI mà em biết và cho biết ứng dụng đó có những đặc trưng nào của AI?\n"
        "  - Gợi ý trả lời xuất sắc (Hệ thống mở khoá Face ID trên điện thoại thông minh):\n"
        "    + Ứng dụng: Nhận dạng khuôn mặt Face ID trên smartphone.\n"
        "    + Đặc trưng Nhận thức: Camera TrueDepth chiếu hàng chục ngàn điểm hồng ngoại để quét hình ảnh chiều sâu 3D khuôn mặt của chủ nhân.\n"
        "    + Đặc trưng Khả năng học: Mạng nơ-ron học sự biến đổi tự nhiên của khuôn mặt theo thời gian (khi người dùng trang điểm, đeo kính, mọc râu hoặc già đi) để vẫn nhận ra chủ nhân.\n"
        "    + Đặc trưng Suy luận & Giải quyết vấn đề: So sánh mẫu quét hiện tại với mẫu gốc đã lưu trữ trong vùng bảo mật và quyết định có mở khoá máy hay không trong tích tắc.\n\n"
        "• Câu 2: Phân biệt Trí tuệ nhân tạo hẹp (Narrow AI) và Trí tuệ nhân tạo tổng quát (AGI).\n"
        "  - Narrow AI (AI yếu/AI hẹp): Được lập trình chuyên sâu để thực hiện một tác vụ cụ thể duy nhất (như nhận dạng biển số xe, chơi cờ vua, lọc thư rác). Toàn bộ AI hiện nay đều là Narrow AI.\n"
        "  - General AI (AGI / AI tổng quát): Là cỗ máy giả định có năng lực trí tuệ toàn diện tương đương hoặc vượt trội con người, có thể tự học, tự thích nghi và giải quyết bất kì bài toán nào trong mọi lĩnh vực mà không cần lập trình lại."
    )

    # 4. Luyện tập trang 8
    engine.add_subsection_header("4.", "Hướng dẫn giải bài Luyện tập (SGK Trang 8 - SGV Trang 22 - 24)")

    engine.add_callout_box(
        "BÀI TẬP LUYỆN TẬP (SGK TRANG 8)",
        "• Đề bài: Dịch máy và trợ lí ảo là hai ứng dụng của AI phổ biến hiện nay, thể hiện nhiều năng lực trí tuệ của AI. Em hãy phân tích các năng lực đó.\n"
        "• Lời giải chi tiết chuẩn tác giả SGV:\n"
        "  1. Khả năng Học (Learning):\n"
        "     - Dịch máy: Dùng các thuật toán học máy (học sâu) để học từ hàng triệu cặp văn bản song ngữ, qua đó nâng cao độ chính xác bản dịch.\n"
        "     - Trợ lí ảo: Học từ các tương tác, thói quen và khẩu lệnh thường ngày của người dùng để đưa ra phản hồi chính xác và phù hợp hơn.\n"
        "  2. Khả năng Suy luận (Reasoning):\n"
        "     - Dịch máy: Dùng thuật toán suy luận để xác định mối quan hệ ngữ nghĩa giữa các từ/cụm từ trong hai ngôn ngữ, từ đó dịch được các câu phức tạp.\n"
        "     - Trợ lí ảo: Suy luận từ câu nói tự nhiên của người dùng để hiểu rõ yêu cầu cốt lõi và lựa chọn phản hồi phù hợp.\n"
        "  3. Khả năng Nhận thức (Perception):\n"
        "     - Dịch máy: Nhận thức văn bản gốc thông qua hình ảnh (dịch qua camera), giọng nói hoặc tệp tài liệu.\n"
        "     - Trợ lí ảo: Cảm nhận môi trường âm thanh, nhận diện tiếng nói và chuyển đổi thành văn bản để xử lí.\n"
        "  4. Khả năng Hiểu ngôn ngữ (Language understanding):\n"
        "     - Dịch máy: Phân tích cấu trúc ngữ pháp và sắc thái ngữ nghĩa của ngôn ngữ nguồn để chuyển thể sang ngôn ngữ đích.\n"
        "     - Trợ lí ảo: Hiểu câu thoại tự nhiên của con người, phân biệt đại từ xưng hô, thời gian và mục đích câu nói.\n"
        "  5. Khả năng Giải quyết vấn đề (Problem solving):\n"
        "     - Dịch máy: Giải quyết các tình huống dịch thuật không xác định, thành ngữ hoặc các cấu trúc câu văn phức tạp.\n"
        "     - Trợ lí ảo: Thực hiện trơn tru các tác vụ phối hợp như đặt lịch hẹn, gọi điện, gửi email hoặc điều khiển các thiết bị trong nhà thông minh."
    )

    # 5. Vận dụng trang 8
    engine.add_subsection_header("5.", "Hướng dẫn giải bài Vận dụng (SGK Trang 8 - SGV Trang 24)")

    engine.add_callout_box(
        "BÀI TẬP VẬN DỤNG (SGK TRANG 8)",
        "• Đề bài: Sử dụng từ khoá thích hợp để tìm kiếm trên Internet các trang web giới thiệu về các trợ lí ảo như Siri, Alexa,... Em hãy cho biết tại sao chúng được coi là các ứng dụng AI.\n"
        "• Lời giải chi tiết chuẩn mực:\n"
        "  - Giới thiệu các trợ lí ảo nổi tiếng: Siri (Apple), Google Assistant (Google), Alexa (Amazon), Bixby (Samsung), Cortana (Microsoft).\n"
        "  - Lí do chúng được coi là các ứng dụng AI tiêu biểu:\n"
        "    1. Chúng có khả năng Nhận thức: Lắng nghe và nhận diện giọng nói con người (Speech Recognition) với độ chính xác cao ngay cả trong môi trường có tiếng ồn.\n"
        "    2. Chúng có khả năng Hiểu ngôn ngữ tự nhiên (NLP): Phân tích ngữ nghĩa của các câu hỏi bằng tiếng Việt/tiếng Anh thông thường mà người dùng không cần phải đọc câu lệnh cứng nhắc.\n"
        "    3. Chúng có khả năng Học và Thích ứng: Ghi nhớ thói quen tìm kiếm, danh bạ thường liên lạc và sở thích âm nhạc của chủ nhân để đưa ra gợi ý thông minh hơn.\n"
        "    4. Chúng có khả năng Suy luận & Giải quyết vấn đề: Phối hợp nhiều dịch vụ (tra cứu thời tiết, đọc tin tức, đặt chuông báo thức, điều khiển điều hoà/bóng đèn) để thực hiện mệnh lệnh của người dùng trong vài giây."
    )

    # 6. Mở rộng SGV
    engine.add_subsection_header("6.", "Thông tin bổ sung chuyên sâu dành cho Giáo viên (SGV Trang 24 - 25)")

    engine.add_callout_box(
        "4 QUAN ĐIỂM TIẾP CẬN AI CỦA RUSSELL & NORVIG (SGV TRANG 24)",
        "Trong cuốn sách kinh điển 'Artificial Intelligence: A Modern Approach', hai nhà khoa học Stuart Russell và Peter Norvig phân chia các định nghĩa AI thành 4 nhóm:\n"
        "1. Hệ thống suy nghĩ như người (Thinking Humanly): Cố gắng mô phỏng các quá trình tư duy, tâm lí học nhận thức của bộ não con người.\n"
        "2. Hệ thống hành động như người (Acting Humanly): Trọng tâm là Phép thử Turing (1950) - nếu máy tính giao tiếp qua văn bản mà người đối thoại không phân biệt được đó là người hay máy thì máy tính được coi là có trí tuệ.\n"
        "3. Hệ thống suy nghĩ hợp lí (Thinking Rationally): Dựa trên quy luật của tư duy logic (tam đoạn luận, toán học suy diễn) để tìm ra kết luận đúng đắn nhất.\n"
        "4. Hệ thống hành động hợp lí (Acting Rationally - Rational Agent): Tiếp cận hiện đại và phổ biến nhất - xây dựng các tác nhân (Agent) nhận thức môi trường và hành động để tối đa hoá mục tiêu đề ra."
    )

    # Lưu tài liệu ra file docx
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-12")
    os.makedirs(output_dir, exist_ok=True)
    docx_file = os.path.join(output_dir, "bai-01-lam-quen-voi-tri-tue-nhan-tao.docx")
    
    engine.save(docx_file)
    print(f"[OK] Đã tạo thành công Kế hoạch bài dạy DOCX chuẩn CV 5512 tại: {docx_file}")

if __name__ == "__main__":
    create_lop12_bai01_document()
