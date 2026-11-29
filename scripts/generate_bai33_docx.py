# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 33: Nghề thiết kế đồ hoạ máy tính
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm phát triển phẩm chất - năng lực
và 5 bài tập hướng nghiệp SBT được biên soạn công phu đối chiếu đáp án trang 146.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_bai33_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 10 - Bài 33",
        subtitle="Nghề thiết kế đồ hoạ máy tính"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 33",
        lesson_name="Nghề thiết kế đồ hoạ máy tính",
        topic="Chủ đề 6: Hướng nghiệp với Tin học",
        duration="01 tiết (45 phút)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Hiểu rõ khái niệm nghề thiết kế đồ hoạ máy tính: là một nghề, một nghệ thuật và là một ngành học thiết kế các thông điệp truyền thông bằng hình ảnh kỹ thuật số trên máy tính.", "•")
    engine.add_paragraph_body("Nêu được các công việc, vị trí và lĩnh vực ứng dụng của thiết kế đồ họa: quảng cáo sản phẩm, nhận diện thương hiệu, thiết kế bao bì, thiết kế website, giao diện phần mềm (UI/UX), in ấn chế bản sách báo, làm phim hoạt hình, kỹ xảo điện ảnh và phát triển game (SBT 33.1).", "•")
    engine.add_paragraph_body("Biết được các công cụ thiết kế đồ họa chuyên nghiệp và các phần mềm mã nguồn mở miễn phí chất lượng cao: Inkscape, GIMP, Blender, Krita, Canva, Gravit Designer (SBT 33.2).", "•")
    engine.add_paragraph_body("Phân tích được 3 tố chất quan trọng nhất của người làm nghề đồ họa máy tính: có năng khiếu vẽ/thẩm mỹ, có kỹ năng sử dụng thành thạo phần mềm đồ hoạ, và tư duy sáng tạo kiên nhẫn (SBT 33.3).", "•")
    engine.add_paragraph_body("Nắm được thông tin định hướng tuyển sinh: các cơ sở đào tạo đại học/cao đẳng tiêu biểu tại 3 miền Bắc - Trung - Nam và các khối thi tuyển sinh năng khiếu mỹ thuật (H00, H01, V00, V01...) (SBT 33.4, 33.5).", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa): Nhận biết và phân loại được các định dạng ảnh đồ họa vector và bitmap trên máy tính, vai trò của công nghệ số trong nghệ thuật thị giác.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLd): Sử dụng được các nguồn tài nguyên và phần mềm thiết kế đồ họa mã nguồn mở để phục vụ học tập và sáng tạo cá nhân.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự đánh giá được mức độ phù hợp của bản thân đối với ngành thiết kế sáng tạo, biết cách tra cứu thông tin tuyển sinh trên Internet.", "•")
    engine.add_paragraph_body("Năng lực giao tiếp và hợp tác: Làm việc nhóm phân tích các ấn phẩm truyền thông thực tế và trình bày quan điểm thẩm mỹ.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Tôn trọng bản quyền tác giả, ý thức sâu sắc về việc không sao chép trái phép các tác phẩm hình ảnh và thiết kế của người khác.", "•")
    engine.add_paragraph_body("Yêu thích cái đẹp, có tinh thần cầu thị và không ngừng rèn luyện kỹ năng quan sát cuộc sống.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Máy tính giáo viên kết nối TV/máy chiếu, bài giảng PowerPoint Bài 33, video clip giới thiệu một ngày làm việc của Graphic Designer, các mẫu sản phẩm thiết kế đồ họa thực tế (logo, bao bì, poster).", "• Đối với giáo viên:")
    engine.add_paragraph_body("Sách giáo khoa, sách bài tập Tin học 10 Kết nối tri thức; sổ tay hướng nghiệp cá nhân.", "• Đối với học sinh:")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động: Sức mạnh của thông điệp thị giác (7 phút)")
    engine.add_paragraph_body("Khơi gợi hứng thú của học sinh đối với các sản phẩm đồ họa xung quanh cuộc sống hàng ngày.", "a) Mục tiêu:")
    engine.add_paragraph_body("GV chiếu 3 hình ảnh: 1 logo thương hiệu nổi tiếng (Apple/Nike), 1 poster phim chiếu rạp ấn tượng, và 1 giao diện ứng dụng di động quen thuộc. GV đặt câu hỏi: 'Điều gì khiến các em nhớ mãi những hình ảnh này? Ai là người tạo ra chúng và công việc đó đòi hỏi những kỹ năng gì?'.", "b) Nội dung:")
    engine.add_paragraph_body("Ý kiến phản hồi của học sinh nhận diện được vai trò của người thiết kế đồ họa trong việc truyền tải cảm xúc và thông điệp thị giác.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV dẫn dắt vào bài mới: 'Bài 33: Nghề thiết kế đồ hoạ máy tính' thuộc Chủ đề 6: Hướng nghiệp với Tin học.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức
    engine.add_subsection_header("Hoạt động 2:", "Khám phá nghề nghiệp & Hệ sinh thái công cụ đồ họa (20 phút)")
    engine.add_paragraph_body(
        "Giáo viên tổ chức cho học sinh tìm hiểu các nội dung trọng tâm:\n"
        "1. Khái niệm và lĩnh vực công việc (SBT 33.1): Thiết kế logo nhận diện, bao bì, web, giao diện phần mềm (UI/UX), in ấn xuất bản, phim hoạt hình, game, nghệ thuật thị giác.\n"
        "2. Công cụ đồ họa miễn phí và trả phí (SBT 33.2): Giới thiệu các phần mềm nguồn mở xuất sắc: Inkscape (đồ họa vector), GIMP (chỉnh sửa ảnh), Blender (đồ họa 3D và hoạt hình), Krita (vẽ minh họa digital painting), Canva.\n"
        "3. Tố chất của người làm đồ họa máy tính (SBT 33.3): Năng khiếu vẽ/thẩm mỹ, kỹ năng sử dụng phần mềm, tư duy sáng tạo đổi mới.\n"
        "4. Mối quan hệ giữa năng khiếu và công cụ (SBT 33.5): Phần mềm chỉ đóng vai trò phương tiện kỹ thuật; tư duy thẩm mỹ và sự sáng tạo mới là yếu tố quyết định tạo nên tác phẩm xuất sắc.",
        "a) Nội dung trọng tâm:"
    )
    engine.add_paragraph_body("Vở ghi kiến thức của học sinh, bảng phân tích ma trận nghề nghiệp và công cụ đồ họa tương ứng.", "b) Sản phẩm:")
    engine.add_paragraph_body("GV trình chiếu slide, chia sẻ video phỏng vấn nhà thiết kế; học sinh làm việc nhóm hoàn thành phiếu học tập tìm hiểu công cụ.", "c) Tổ chức thực hiện:")

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập: Khảo sát thông tin tuyển sinh và định hướng (12 phút)")
    engine.add_paragraph_body("Giúp học sinh nắm rõ các trường đại học đào tạo và khối thi tuyển sinh của ngành thiết kế đồ họa (SBT 33.4, 33.5).", "a) Mục tiêu:")
    engine.add_paragraph_body("Học sinh thảo luận và điền vào bảng khảo sát các trường đại học tại 3 miền (Bắc: ĐH Mỹ thuật VN, ĐH Kiến trúc HN, ĐH FPT...; Trung: ĐH Kiến trúc Đà Nẵng, ĐH Nghệ thuật Huế...; Nam: ĐH Kiến trúc TP.HCM, ĐH Mỹ thuật TP.HCM...) và các khối thi năng khiếu (H00, H01, V00, V01...).", "b) Nội dung:")
    engine.add_paragraph_body("Bảng tổng hợp thông tin tuyển sinh ngành thiết kế đồ họa của các nhóm học sinh.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV nhận xét, chuẩn hóa thông tin và giải đáp thắc mắc về các phương thức xét tuyển portfolio hiện đại.", "d) Tổ chức thực hiện:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng: Xây dựng kế hoạch phát triển bản thân (6 phút)")
    engine.add_paragraph_body("Tự đánh giá tố chất của bản thân và lên kế hoạch trải nghiệm công cụ đồ họa.", "a) Mục tiêu:")
    engine.add_paragraph_body("Viết đoạn văn ngắn 5-7 câu tự nhận định bản thân có những tố chất nào phù hợp với ngành thiết kế đồ họa và kế hoạch tự học phần mềm Inkscape.", "b) Nội dung:")
    engine.add_paragraph_body("Bài viết thu hoạch của học sinh nộp lại cho giáo viên.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV giao nhiệm vụ về nhà (SBT 33.1 đến 33.5) và chuẩn bị Bài 34: 'Nghề phát triển phần mềm'.", "d) Tổ chức thực hiện:")

    # IV. RUBRIC ĐÁNH GIÁ THEO CV 5512
    engine.add_section_header("IV", "Bảng tiêu chí đánh giá năng lực định hướng nghề nghiệp (Rubric theo CV 5512)")
    
    rubric_headers = ["Tiêu chí đánh giá", "Mức 1 (Chưa đạt)", "Mức 2 (Đạt)", "Mức 3 (Khá)", "Mức 4 (Tốt)"]
    rubric_rows = [
        [
            "Hiểu biết về nghề thiết kế đồ họa",
            "Chưa phân biệt được thiết kế đồ họa với vẽ tranh thông thường.",
            "Nêu được khái niệm nhưng chưa chỉ ra được các lĩnh vực ứng dụng cụ thể.",
            "Phân tích rõ ràng các lĩnh vực nghề nghiệp và phân biệt được ảnh vector, bitmap.",
            "Hiểu sâu sắc về các chuyên ngành ngách (UI/UX, Game visual, Motion graphics) và xu hướng phát triển."
        ],
        [
            "Nhận diện hệ thống công cụ đồ họa",
            "Không kể được phần mềm đồ họa nào ngoài Paint.",
            "Kể tên được một số phần mềm thương mại phổ biến (Photoshop).",
            "Nắm vững các công cụ mã nguồn mở miễn phí (Inkscape, GIMP, Blender, Canva).",
            "Hiểu rõ ưu nhược điểm của từng phần mềm và lựa chọn công cụ phù hợp với từng tác vụ thiết kế."
        ],
        [
            "Tự đánh giá tố chất & Xu hướng năng lực",
            "Không quan tâm hoặc không biết bản thân có phù hợp hay không.",
            "Nhận biết được sở thích nhưng chưa tự đánh giá được năng khiếu thẩm mỹ.",
            "Tự đánh giá được 3 tố chất cốt lõi của bản thân đối với nghề.",
            "Có kế hoạch rèn luyện rõ ràng: xây dựng portfolio cá nhân, tham gia các khóa học cộng đồng."
        ],
        [
            "Nắm bắt thông tin tuyển sinh & Hướng nghiệp",
            "Không biết trường nào hay khối nào tuyển sinh ngành thiết kế.",
            "Chỉ biết 1-2 trường đại học lớn.",
            "Nêu được các cơ sở đào tạo tiêu biểu tại 3 miền và các khối thi năng khiếu (H, V).",
            "Nắm vững các phương thức xét tuyển đa dạng (kết hợp điểm văn hóa, thi vẽ và xét hồ sơ nghệ thuật)."
        ]
    ]
    engine.add_comparison_table(rubric_headers, rubric_rows)

    # V. HƯỚNG DẪN GIẢI CHI TIẾT 5 BÀI TẬP TRONG SÁCH BÀI TẬP (SBT 33.1 - 33.5)
    engine.add_section_header("V", "Hệ thống bài tập Sách bài tập (SBT Tin học 10 KNTT - Trang 68 & 146)")
    engine.add_paragraph_body("Dưới đây là toàn bộ 5 bài tập trong SBT Tin học 10 Kết nối tri thức, kèm phân tích hướng nghiệp và câu trả lời chuẩn đối chiếu chính xác với đáp án tác giả SGK (Trang 146):")

    sbt_exercises = [
        (
            "Bài tập 33.1 (Trang 68 SBT) - Các lĩnh vực công việc cần đến thiết kế đồ hoạ",
            "Yêu cầu: Em hãy kể những lĩnh vực công việc cần đến thiết kế đồ hoạ trong xã hội hiện đại.",
            "Hướng dẫn trả lời chuẩn tác giả (Trang 146 SBT):\n"
            "Trong kỷ nguyên số, thiết kế đồ hoạ hiện diện ở hầu hết mọi lĩnh vực đời sống và kinh tế:\n"
            "• Quảng cáo sản phẩm, nhận diện thương hiệu doanh nghiệp (logo, poster, profile, bao bì).\n"
            "• Thiết kế giao diện và trải nghiệm website, ứng dụng di động (UI/UX Design).\n"
            "• Xuất bản, in ấn và chế bản sách báo, tạp chí, truyện tranh.\n"
            "• Làm phim hoạt hình 2D/3D và kỹ xảo điện ảnh (VFX).\n"
            "• Thiết kế đồ họa cho ngành công nghiệp trò chơi điện tử (Game visual & Assets).\n"
            "• Làm ảnh nghệ thuật, truyền thông số trên các nền tảng mạng xã hội."
        ),
        (
            "Bài tập 33.2 (Trang 68 SBT) - Top 5 phần mềm thiết kế đồ hoạ miễn phí chất lượng cao",
            "Yêu cầu: Trong các phần mềm thiết kế đồ hoạ có nhiều phần mềm thương mại phải trả phí, nhưng cũng có nhiều phần mềm miễn phí chất lượng rất tốt. Hãy tìm hiểu và đưa ra tên 5 phần mềm đồ hoạ miễn phí được đánh giá tốt.",
            "Hướng dẫn trả lời chuẩn tác giả (Trang 146 SBT):\n"
            "5 phần mềm thiết kế đồ họa miễn phí xuất sắc được cộng đồng toàn cầu tin dùng:\n"
            "1. Inkscape: Phần mềm thiết kế đồ hoạ vector mã nguồn mở chuyên nghiệp, thay thế hoàn hảo cho Adobe Illustrator hay CorelDRAW.\n"
            "2. GIMP (GNU Image Manipulation Program): Công cụ xử lý và chỉnh sửa ảnh bitmap đa năng, tương đương Adobe Photoshop.\n"
            "3. Blender: Bộ công cụ đồ họa và hoạt hình 3D mã nguồn mở mạnh mẽ nhất thế giới hiện nay, dùng cho làm phim hoạt hình, kỹ xảo VFX và game.\n"
            "4. Krita: Phần mềm chuyên dụng cho hội họa kỹ thuật số (Digital Painting) và vẽ minh họa truyện tranh chất lượng cao.\n"
            "5. Canva / Gravit Designer / Paint.net: Nền tảng thiết kế đồ họa trực tuyến với kho mẫu khổng lồ, hỗ trợ tạo ấn phẩm truyền thông nhanh chóng và trực quan."
        ),
        (
            "Bài tập 33.3 (Trang 68 SBT) - 3 tố chất quan trọng nhất của người làm đồ hoạ máy tính",
            "Yêu cầu: Em hãy chỉ ra 3 tố chất quan trọng nhất đối với người làm đồ hoạ máy tính.",
            "Hướng dẫn trả lời chuẩn tác giả (Trang 146 SBT):\n"
            "Ba tố chất cốt lõi quyết định sự thành công của một chuyên gia đồ họa máy tính:\n"
            "1. Có năng khiếu vẽ và cảm thụ thẩm mỹ: Khả năng cảm nhận bố cục, đường nét, ánh sáng, màu sắc hài hòa và tư duy không gian thị giác tốt.\n"
            "2. Có kỹ năng sử dụng thành thạo phần mềm đồ họa: Làm chủ các công cụ công nghệ số, phím tắt, các kỹ thuật layer, vector, mask để biến ý tưởng trên giấy thành sản phẩm số hoàn chỉnh.\n"
            "3. Tính sáng tạo và kiên nhẫn: Luôn có tư duy đổi mới, tìm kiếm góc nhìn độc đáo, không ngừng học hỏi xu hướng thiết kế mới và kiên trì trau chuốt từng điểm ảnh."
        ),
        (
            "Bài tập 33.4 (Trang 68 SBT) - Các cơ sở đào tạo đại học chuyên ngành thiết kế đồ hoạ",
            "Yêu cầu: Em hãy tìm hiểu về các trường đại học, cao đẳng có dạy chuyên ngành thiết kế đồ hoạ ở khu vực miền Bắc, miền Trung hoặc miền Nam tương ứng với nơi em sinh sống.",
            "Hướng dẫn trả lời chuẩn tác giả (Trang 146 SBT):\n"
            "Danh sách các cơ sở đào tạo đại học uy tín phân bố theo 3 miền đất nước:\n"
            "• Miền Bắc: Đại học Mỹ thuật Việt Nam, Đại học Kiến trúc Hà Nội, Đại học Mỹ thuật Công nghiệp, Đại học FPT, Học viện Công nghệ Bưu chính Viễn thông, Đại học Sư phạm Nghệ thuật Trung ương, Đại học Công nghệ Thông tin và Truyền thông (ĐH Thái Nguyên), Viện ĐH Mở Hà Nội.\n"
            "• Miền Trung: Đại học Kiến trúc Đà Nẵng, Đại học Nghệ thuật (Đại học Huế), Đại học Duy Tân, Đại học Bách khoa (ĐH Đà Nẵng).\n"
            "• Miền Nam: Đại học Kiến trúc TP.HCM, Đại học Mỹ thuật TP.HCM, Đại học Sư phạm Kỹ thuật TP.HCM, Đại học Công nghệ TP.HCM (HUTECH), Đại học Hoa Sen, Đại học Tôn Đức Thắng, Đại học RMIT Việt Nam."
        ),
        (
            "Bài tập 33.5 (Trang 68 SBT) - Vai trò của phần mềm và các khối thi tuyển sinh năng khiếu",
            "Yêu cầu: Phân tích nhận định 'Phần mềm đồ họa chỉ đóng vai trò công cụ, năng khiếu thẩm mỹ đóng vai trò quyết định'. Liệt kê các khối thi đại học có yêu cầu môn thi năng khiếu vẽ mỹ thuật.",
            "Hướng dẫn trả lời chuẩn tác giả (Trang 146 SBT):\n"
            "1. Phân tích: Phần mềm máy tính dù hiện đại đến đâu cũng chỉ là phương tiện để thực hiện. Ý tưởng sáng tạo, tư duy bố cục, sự tinh tế trong cách phối màu và cảm xúc truyền tải mới chính là cái hồn tạo nên tác phẩm đồ họa xuất sắc. Do đó, người thiết kế giỏi phải là người có tư duy nghệ thuật vững vàng chứ không đơn thuần là thợ bấm chuột phần mềm.\n"
            "2. Các khối thi tuyển sinh có môn năng khiếu vẽ mỹ thuật:\n"
            "• Khối V: V00 (Toán, Vật lí, Vẽ mỹ thuật), V01 (Toán, Ngữ văn, Vẽ mỹ thuật), V02 (Vẽ mỹ thuật, Toán, Tiếng Anh), V03 (Vẽ mỹ thuật, Toán, Hóa học), V05 (Ngữ văn, Vật lí, Vẽ mỹ thuật), V06 (Toán, Địa lí, Vẽ mỹ thuật).\n"
            "• Khối H: H00 (Toán, Ngữ văn, Vẽ năng khiếu), H01 (Toán, Ngữ văn, Vẽ mỹ thuật), H02 (Toán, Vẽ hình họa mỹ thuật, Vẽ trang trí màu), H03 (Toán, Khoa học tự nhiên, Vẽ năng khiếu), H04 (Toán, Tiếng Anh, Vẽ năng khiếu), H05 (Ngữ văn, Khoa học xã hội, Vẽ năng khiếu), H06 (Ngữ văn, Tiếng Anh, Vẽ mỹ thuật), H07 (Toán, Hình họa, Trang trí), H08 (Ngữ văn, Lịch sử, Vẽ mỹ thuật)."
        )
    ]

    for title, q_content, ans_content in sbt_exercises:
        engine.add_subsection_header("•", title)
        engine.add_paragraph_body(q_content)
        engine.add_callout_box("HƯỚNG DẪN TRẢ LỜI & SỔ TAY HƯỚNG NGHIỆP", ans_content)

    # Lưu file Word
    output_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "lessons", "lop-10"))
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "bai-33-nghe-thiet-ke-do-hoa-may-tinh.docx")
    engine.save(output_path)
    print(f"[OK] Da tao thanh cong ke hoach bai day Word tai: {output_path}")

if __name__ == "__main__":
    create_bai33_document()
