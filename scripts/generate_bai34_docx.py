# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 34: Nghề phát triển phần mềm
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm phát triển phẩm chất - năng lực
và 4 bài tập hướng nghiệp SBT được biên soạn công phu đối chiếu đáp án trang 147-148.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_bai34_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 10 - Bài 34",
        subtitle="Nghề phát triển phần mềm"
    )

    # Đầu trang hành chính
    engine.add_administrative_header()

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 34",
        lesson_name="Nghề phát triển phần mềm",
        topic="Chủ đề 6: Hướng nghiệp với Tin học",
        duration="01 tiết (45 phút)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Hiểu rõ khái niệm và quy trình phát triển phần mềm (Software Development Life Cycle - SDLC): điều tra khảo sát, phân tích hệ thống, thiết kế hệ thống, lập trình, kiểm thử, chuyển giao và bảo trì.", "•")
    engine.add_paragraph_body("Nắm vững các vị trí công việc và tố chất đặc thù trong ngành: Lập trình viên (Developer/Coder - tỉ mỉ, thành thạo thuật toán), Chuyên viên phân tích hệ thống (System Analyst/BA - thấu hiểu nghiệp vụ, cầu nối công nghệ), Kỹ sư kiểm thử (Tester/QA - cẩn trọng, tư duy phản biện), và Quản trị dự án (Project Manager - PM - kỹ năng tổ chức và lãnh đạo).", "•")
    engine.add_paragraph_body("Xác định được các môn học cốt lõi thời phổ thông cần tích lũy: Tin học (nền tảng thuật toán và lập trình), Toán học (tư duy logic giải quyết vấn đề), và Tiếng Anh (đọc hiểu tài liệu chuyên ngành quốc tế) (SBT 34.1).", "•")
    engine.add_paragraph_body("Nắm bắt thông tin định hướng đại học và thị trường việc làm: các khối thi tuyển sinh phổ biến (A00, A01, D01, D07), danh sách các trường đại học đào tạo CNTT hàng đầu tại Việt Nam và Top 10 doanh nghiệp phần mềm lớn nhất (SBT 34.2, 34.3, 34.4).", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLa): Phân biệt được các khái niệm Lập trình viên (Coder/Programmer) và Kỹ sư phần mềm (Software Engineer), hiểu được sự phức tạp của các hệ thống phần mềm lớn.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLd): Khai thác được các nguồn học liệu trực tuyến, diễn đàn công nghệ quốc tế (GitHub, Stack Overflow, W3Schools) để tự học lập trình.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự đánh giá năng lực tư duy logic và sở thích cá nhân đối với nghề phát triển phần mềm, chủ động xây dựng lộ trình học tập hướng nghiệp.", "•")
    engine.add_paragraph_body("Năng lực giao tiếp và hợp tác: Làm việc nhóm phân tích một quy trình xây dựng phần mềm thực tế trong trường học.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Ý thức kỷ luật, tác phong làm việc khoa học, tỉ mỉ và tinh thần trách nhiệm cao đối với sản phẩm công nghệ.", "•")
    engine.add_paragraph_body("Đạo đức nghề nghiệp: tôn trọng bản quyền phần mềm, bảo vệ an toàn thông tin và quyền riêng tư dữ liệu của người dùng.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Máy tính giáo viên kết nối TV/máy chiếu, bài giảng PowerPoint Bài 34, video phóng sự về môi trường làm việc của kỹ sư phần mềm tại các tập đoàn công nghệ lớn (Viettel, FPT, VNG).", "• Đối với giáo viên:")
    engine.add_paragraph_body("Sách giáo khoa, sách bài tập Tin học 10 Kết nối tri thức; phiếu khảo sát hướng nghiệp cá nhân.", "• Đối với học sinh:")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # Hoạt động 1: Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động: Sức mạnh vô hình của các dòng code (7 phút)")
    engine.add_paragraph_body("Tạo động cơ học tập thông qua việc nhận diện vai trò then chốt của phần mềm trong mọi mặt của cuộc sống hiện đại.", "a) Mục tiêu:")
    engine.add_paragraph_body("GV đặt câu hỏi: 'Hãy kể tên 5 ứng dụng phần mềm mà gia đình em sử dụng hàng ngày? Nếu một ngày tất cả phần mềm trên thế giới ngừng hoạt động thì điều gì sẽ xảy ra? Ai là người tạo ra các phần mềm đó?'.", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh thảo luận sôi nổi, nhận thức được ngành phát triển phần mềm là trục xương sống của cuộc Cách mạng công nghiệp 4.0 và chuyển đổi số quốc gia.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV dẫn dắt vào bài mới: 'Bài 34: Nghề phát triển phần mềm' - Bài học khép lại toàn bộ chương trình môn Tin học 10.", "d) Tổ chức thực hiện:")

    # Hoạt động 2: Hình thành kiến thức
    engine.add_subsection_header("Hoạt động 2:", "Quy trình phát triển phần mềm & Các vị trí nghề nghiệp (20 phút)")
    engine.add_paragraph_body(
        "Giáo viên tổ chức cho học sinh tìm hiểu các nội dung trọng tâm:\n"
        "1. Khái niệm & Quy trình SDLC: Khảo sát -> Phân tích -> Thiết kế -> Lập trình -> Kiểm thử -> Chuyển giao & Bảo trì.\n"
        "2. Phân biệt Lập trình viên và Kỹ sư phần mềm: Lập trình viên gõ code theo thiết kế; Kỹ sư phần mềm được đào tạo bài bản ở trình độ cao về cấu trúc dữ liệu, thuật toán phức tạp, kiến trúc hệ thống và quản trị dự án.\n"
        "3. Tố chất của từng vị trí công việc:\n"
        "• Lập trình viên: Tỉ mỉ, cẩn thận, nắm vững thuật toán và thành thạo môi trường lập trình.\n"
        "• Người phân tích thiết kế: Khả năng học hỏi nghiệp vụ nhanh, tư duy công nghệ, đề xuất giải pháp tối ưu.\n"
        "• Quản trị dự án (PM): Kỹ năng tổ chức, điều phối nhân sự, ngân sách và thời gian.\n"
        "4. Kiềng ba chân tri thức thời phổ thông (SBT 34.1): Tin học (thuật toán), Toán học (tư duy logic) và Tiếng Anh (tra cứu quốc tế).",
        "a) Nội dung trọng tâm:"
    )
    engine.add_paragraph_body("Vở ghi bài của học sinh, sơ đồ 6 công đoạn phát triển phần mềm và bảng mô tả nhiệm vụ các vị trí.", "b) Sản phẩm:")
    engine.add_paragraph_body("GV trình chiếu slide, điều phối thảo luận; học sinh làm việc nhóm hoàn thành sơ đồ quy trình dự án.", "c) Tổ chức thực hiện:")

    # Hoạt động 3: Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập: Khảo sát thông tin tuyển sinh và thị trường việc làm (12 phút)")
    engine.add_paragraph_body("Nắm bắt cụ thể các khối thi tuyển sinh, các trường đại học đào tạo và các tập đoàn công nghệ lớn tại Việt Nam (SBT 34.2, 34.3, 34.4).", "a) Mục tiêu:")
    engine.add_paragraph_body("Học sinh thảo luận và điền vào bảng khảo sát:\n"
                              "• Các khối thi xét tuyển: A00, A01, D01, D07.\n"
                              "• Các trường đại học tiêu biểu: ĐH Bách khoa Hà Nội, ĐH Công nghệ (UET), ĐH CNTT (UIT), ĐH Bách khoa TP.HCM, Học viện BCVT, ĐH FPT, Học viện KTQS...\n"
                              "• Top doanh nghiệp phần mềm: Viettel Solutions, FPT Software, VNPT IT, VNG, MISA, VNPAY, TMA Solutions, KMS Technology...", "b) Nội dung:")
    engine.add_paragraph_body("Bảng tổng hợp thông tin hướng nghiệp của các nhóm học sinh.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV nhận xét, chuẩn hóa thông tin và chia sẻ xu hướng phát triển của ngành Trí tuệ nhân tạo (AI), Điện toán đám mây (Cloud) và Dữ liệu lớn (Big Data).", "d) Tổ chức thực hiện:")

    # Hoạt động 4: Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng: Xây dựng bản kế hoạch học tập cá nhân (6 phút)")
    engine.add_paragraph_body("Tự xây dựng mục tiêu học tập 3 môn Toán - Tin - Tiếng Anh trong các năm học THPT tiếp theo.", "a) Mục tiêu:")
    engine.add_paragraph_body("Học sinh viết bản cam kết học tập ngắn gọn: Xác định mục tiêu điểm số các môn Toán, Tin, Anh; kế hoạch tự học lập trình Python nâng cao hoặc tham gia các câu lạc bộ lập trình.", "b) Nội dung:")
    engine.add_paragraph_body("Bản kế hoạch hành động cá nhân của học sinh.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV tổng kết toàn bộ năm học Tin học 10, khích lệ tinh thần đam mê công nghệ của học sinh và giao nhiệm vụ hoàn thành SBT 34.1 đến 34.4.", "d) Tổ chức thực hiện:")

    # IV. RUBRIC ĐÁNH GIÁ THEO CV 5512
    engine.add_section_header("IV", "Bảng tiêu chí đánh giá năng lực định hướng nghề nghiệp (Rubric theo CV 5512)")
    
    rubric_headers = ["Tiêu chí đánh giá", "Mức 1 (Chưa đạt)", "Mức 2 (Đạt)", "Mức 3 (Khá)", "Mức 4 (Tốt)"]
    rubric_rows = [
        [
            "Hiểu biết về quy trình phát triển phần mềm",
            "Chỉ nghĩ phần mềm là ngồi gõ code một mình.",
            "Kể được 2-3 công đoạn nhưng chưa hiểu tính liên kết trong quy trình.",
            "Nêu đầy đủ 6 công đoạn vòng đời phần mềm (SDLC) và các vị trí tương ứng.",
            "Hiểu sâu sắc về mô hình phát triển phần mềm hiện đại (Agile, Scrum, DevOps)."
        ],
        [
            "Nhận diện các vai trò nghề nghiệp",
            "Không phân biệt được Lập trình viên và Tester.",
            "Biết một vài vị trí nhưng chưa nắm rõ tố chất cần thiết.",
            "Mô tả chính xác nhiệm vụ và tố chất của Dev, Tester, BA và Project Manager.",
            "Tự phân tích được tố chất của bản thân phù hợp nhất với vị trí công việc nào."
        ],
        [
            "Định hướng học tập phổ thông",
            "Học thụ động, không liên hệ các môn văn hóa với nghề nghiệp tương lai.",
            "Hiểu cần học Toán và Tin nhưng chưa chú trọng môn Tiếng Anh.",
            "Xác định rõ kiềng 3 chân: Tin học (thuật toán), Toán (logic) và Tiếng Anh (tra cứu).",
            "Chủ động xây dựng kế hoạch tự học, tham gia các dự án mã nguồn mở và rèn luyện tư duy."
        ],
        [
            "Thông tin thị trường & Tuyển sinh",
            "Không nắm được thông tin trường đại học hay khối thi nào.",
            "Chỉ biết một vài trường đại học công lập truyền thống.",
            "Nắm vững các khối thi (A00, A01, D01, D07), các trường đào tạo hàng đầu và các tập đoàn lớn.",
            "Có sự so sánh thấu đáo về chương trình đào tạo, cơ hội học bổng và lộ trình việc làm quốc tế."
        ]
    ]
    engine.add_comparison_table(rubric_headers, rubric_rows)

    # V. HƯỚNG DẪN GIẢI CHI TIẾT 4 BÀI TẬP TRONG SÁCH BÀI TẬP (SBT 34.1 - 34.4)
    engine.add_section_header("V", "Hệ thống bài tập Sách bài tập (SBT Tin học 10 KNTT - Trang 69 & 147-148)")
    engine.add_paragraph_body("Dưới đây là toàn bộ 4 bài tập trong SBT Tin học 10 Kết nối tri thức, kèm phân tích hướng nghiệp và câu trả lời chuẩn đối chiếu chính xác với đáp án tác giả SGK (Trang 147-148):")

    sbt_exercises = [
        (
            "Bài tập 34.1 (Trang 69 SBT) - Các kiến thức phổ thông có ích nhất đối với nghề phát triển phần mềm",
            "Yêu cầu: Theo em, những kiến thức nào ở bậc học phổ thông có ích nhất nếu sau này em muốn làm việc trong lĩnh vực phát triển phần mềm?",
            "Hướng dẫn trả lời chuẩn tác giả (Trang 147 SBT):\n"
            "Để theo học và thành công trong nghề phát triển phần mềm, trước hết học sinh cần nắm chắc kiến thức 3 môn cốt lõi:\n"
            "1. Môn Tin học: Cung cấp các kiến thức cơ sở về máy tính, công nghệ thông tin và truyền thông; đặc biệt là tư duy lập trình, hiểu biết về cấu trúc dữ liệu và giải thuật. Đây là nền tảng ban đầu trực tiếp nhất cho các bước học chuyên sâu ở bậc đại học.\n"
            "2. Môn Toán học: Giúp học sinh rèn luyện tư duy logic chặt chẽ, tư duy trừu tượng hóa và phương pháp tiếp cận giải quyết bài toán phức tạp. Hầu hết các thuật toán máy tính (từ đồ họa, trí tuệ nhân tạo đến mật mã học) đều xây dựng trên nền tảng toán học.\n"
            "3. Môn Tiếng Anh: Đặc biệt là khả năng đọc hiểu tài liệu chuyên ngành. Hầu hết các ngôn ngữ lập trình, tài liệu kỹ thuật, thư viện mã nguồn mở, diễn đàn gỡ lỗi và xu hướng công nghệ mới trên thế giới đều được viết bằng tiếng Anh.\n"
            "Lưu ý: Không vì thế mà coi nhẹ các môn học khác. Người làm phân tích hệ thống (Business Analyst) cần có vốn hiểu biết rộng về các lĩnh vực đời sống (kinh tế, y tế, giáo dục, xã hội...) để xây dựng phần mềm phục vụ thực tiễn."
        ),
        (
            "Bài tập 34.2 (Trang 69 SBT) - Các khối thi tuyển sinh vào ngành Công nghệ phần mềm",
            "Yêu cầu: Em hãy tìm hiểu thông tin về các khối thi để theo học ngành phát triển phần mềm (ở bậc đại học thường gọi là ngành Kỹ thuật phần mềm - Software Engineering hoặc Công nghệ thông tin).",
            "Hướng dẫn trả lời chuẩn tác giả (Trang 147 SBT):\n"
            "Chuyên ngành Kỹ thuật phần mềm đòi hỏi kiến thức Toán tốt và chú trọng ngoại ngữ. Hiện nay, các trường đại học tuyển sinh theo các tổ hợp môn chính sau:\n"
            "• Khối A00: Toán, Vật lí, Hóa học (Khối thi truyền thống vào các trường kỹ thuật).\n"
            "• Khối A01: Toán, Vật lí, Tiếng Anh (Tổ hợp rất phổ biến và phù hợp nhất với ngành CNTT hiện đại).\n"
            "• Khối D01: Toán, Ngữ văn, Tiếng Anh (Tổ hợp cân bằng, xét tuyển vào hầu hết các trường đại học lớn).\n"
            "• Khối D07: Toán, Hóa học, Tiếng Anh.\n"
            "Ngoài ra, nhiều trường còn áp dụng các phương thức xét tuyển kết hợp: chứng chỉ tiếng Anh quốc tế (IELTS, TOEFL), kỳ thi Đánh giá năng lực của ĐHQGHN, ĐHQG TP.HCM, và kỳ thi Đánh giá tư duy của ĐH Bách khoa Hà Nội."
        ),
        (
            "Bài tập 34.3 (Trang 69 SBT) - Top 10 công ty phần mềm lớn nhất tại Việt Nam",
            "Yêu cầu: Em hãy tìm hiểu danh sách 10 công ty phần mềm lớn nhất ở Việt Nam.",
            "Hướng dẫn trả lời chuẩn tác giả (Trang 147-148 SBT):\n"
            "Thị trường phần mềm Việt Nam phát triển rất sôi động với nhiều doanh nghiệp quy mô hàng ngàn kỹ sư:\n"
            "1. Tập đoàn Công nghiệp - Viễn thông Quân đội (Viettel / Viettel Solutions): Doanh nghiệp công nghệ hàng đầu Việt Nam cung cấp giải pháp chuyển đổi số quốc gia và quốc tế.\n"
            "2. FPT Software (Tập đoàn FPT): Công ty xuất khẩu phần mềm lớn nhất Việt Nam với hơn 30.000 nhân sự trên toàn cầu.\n"
            "3. Tổng công ty Công nghệ Thông tin VNPT (VNPT-IT): Đơn vị chủ lực phát triển hệ sinh thái chính phủ điện tử và y tế, giáo dục số.\n"
            "4. VNG Corporation: Kỳ lân công nghệ đầu tiên của Việt Nam, dẫn đầu về game, nền tảng Zalo và thanh toán số.\n"
            "5. Công ty Cổ phần MISA: Doanh nghiệp hàng đầu về phần mềm kế toán, quản trị doanh nghiệp và trường học.\n"
            "6. VNPAY (VNLIFE): Kỳ lân fintech cung cấp giải pháp cổng thanh toán điện tử và ngân hàng số cho hơn 40 ngân hàng.\n"
            "7. CMC Global / CMC Telecom: Tập đoàn công nghệ chuyên cung cấp dịch vụ phần mềm và hạ tầng số quốc tế.\n"
            "8. TMA Solutions: Công ty dịch vụ phần mềm lớn tại TP.HCM với hơn 4.000 kỹ sư phục vụ khách hàng trên toàn cầu.\n"
            "9. KMS Technology: Doanh nghiệp chuyên dịch vụ phát triển và kiểm thử phần mềm chất lượng cao cho thị trường Mỹ.\n"
            "10. NashTech Vietnam (Harvey Nash): Doanh nghiệp gia công phần mềm và tư vấn giải pháp công nghệ quốc tế uy tín."
        ),
        (
            "Bài tập 34.4 (Trang 69 SBT) - Các trường đại học tiêu biểu đào tạo nghề phát triển phần mềm",
            "Yêu cầu: Em hãy tìm hiểu về một số trường đại học tiêu biểu có đào tạo nghề phát triển phần mềm tại Việt Nam.",
            "Hướng dẫn trả lời chuẩn tác giả (Trang 147 SBT):\n"
            "Danh sách các trường đại học có truyền thống và chất lượng đào tạo hàng đầu ngành Kỹ thuật phần mềm & CNTT:\n"
            "• Đại học Quốc gia Hà Nội: Trường Đại học Công nghệ (UET) - cái nôi đào tạo nhân lực công nghệ chất lượng cao.\n"
            "• Đại học Quốc gia TP.HCM: Trường Đại học Công nghệ Thông tin (UIT) và Trường Đại học Bách khoa TP.HCM.\n"
            "• Đại học Bách khoa Hà Nội: Cơ sở đào tạo kỹ thuật công nghệ danh giá bậc nhất Việt Nam.\n"
            "• Đại học Đà Nẵng: Trường Đại học Bách khoa và Trường Đại học CNTT & Truyền thông Việt - Hàn (VKU).\n"
            "• Học viện Kỹ thuật Quân sự: Đào tạo kỹ sư an toàn thông tin và phần mềm phục vụ an ninh quốc phòng và xã hội.\n"
            "• Học viện Công nghệ Bưu chính Viễn thông (PTIT): Thế mạnh vượt trội về mạng, truyền thông và kỹ thuật phần mềm.\n"
            "• Trường Đại học FPT: Đào tạo gắn liền với thực tiễn doanh nghiệp, 100% học bằng tiếng Anh.\n"
            "• Các trường tiêu biểu khác: Đại học Cần Thơ, Đại học Công nghệ Thông tin và Truyền thông (ĐH Thái Nguyên), Đại học Công nghiệp Hà Nội, Đại học Sư phạm Kỹ thuật TP.HCM."
        )
    ]

    for title, q_content, ans_content in sbt_exercises:
        engine.add_subsection_header("•", title)
        engine.add_paragraph_body(q_content)
        engine.add_callout_box("HƯỚNG DẪN TRẢ LỜI & SỔ TAY HƯỚNG NGHIỆP", ans_content)

    # Lưu file Word
    output_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "lessons", "lop-10"))
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "bai-34-nghe-phat-trien-phan-mem.docx")
    engine.save(output_path)
    print(f"[OK] Da tao thanh cong ke hoach bai day Word tai: {output_path}")

if __name__ == "__main__":
    create_bai34_document()
