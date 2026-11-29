# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 2: Thông tin trong giải quyết vấn đề (Tin học 9 KNTT)
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm phát triển phẩm chất - năng lực
và toàn bộ bài tập SGK/SGV được biên soạn công phu kèm đáp án tác giả và phân tích sư phạm chuyên sâu.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_lop09_bai02_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 9 - Bài 2",
        subtitle="Thông tin trong giải quyết vấn đề"
    )

    # Đầu trang hành chính
    engine.add_administrative_header(
        school_name="SỞ GIÁO DỤC VÀ ĐÀO TẠO ...\nTRƯỜNG THCS ...",
        teacher_info="GIÁO VIÊN: ...\nTỔ CHUYÊN MÔN: TIN HỌC"
    )

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 2",
        lesson_name="Thông tin trong giải quyết vấn đề",
        topic="Chủ đề 2: Tổ chức lưu trữ, tìm kiếm và trao đổi thông tin",
        duration="02 tiết (90 phút)",
        grade_badge="TIN HỌC 9 (KNTT)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Giải thích được sự cần thiết phải quan tâm đến chất lượng thông tin khi tìm kiếm, tiếp nhận, trao đổi và sử dụng thông tin. Nêu được ví dụ minh hoạ thực tế.", "•")
    engine.add_paragraph_body("Giải thích và phân tích được 4 tiêu chí cốt lõi đánh giá chất lượng thông tin: tính mới (tính cập nhật), tính chính xác, tính đầy đủ, tính sử dụng được (tính liên quan). Nêu được ví dụ minh hoạ.", "•")
    engine.add_paragraph_body("Phân biệt được sự khác nhau giữa độ tin cậy của nguồn tin (đã học ở lớp 8) và chất lượng của thông tin trong giải quyết vấn đề cụ thể (lớp 9).", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLb - Ứng xử phù hợp trong môi trường số): Biết đánh giá, chọn lọc thông tin chất lượng cao, cảnh giác trước các thông tin sai sự thật, tin giật gân, quảng cáo thương mại không qua kiểm chứng.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLc - Giải quyết vấn đề với sự hỗ trợ của CNTT-TT): Biết xác định yêu cầu thông tin cần thiết, thu thập thông tin từ nhiều nguồn độc lập và đánh giá thông tin theo 4 tiêu chí để ra quyết định tối ưu.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Tự tìm kiếm và thẩm định thông tin tuyển sinh vào lớp 10 hoặc các thông tin học tập, hướng nghiệp cá nhân một cách có trách nhiệm.", "•")
    engine.add_paragraph_body("Năng lực giao tiếp và hợp tác: Tích cực thảo luận nhóm, phản biện và đối chiếu các nguồn thông tin để tìm ra tiếng nói chung.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Chăm chỉ: Có tinh thần chủ động tìm tòi, đối chiếu chéo nhiều nguồn thông tin, không vội vàng kết luận dựa trên một nguồn duy nhất.", "•")
    engine.add_paragraph_body("Trách nhiệm: Có ý thức thẩm định chất lượng thông tin trước khi chia sẻ lên mạng xã hội; thận trọng và trung thực trong việc sử dụng và trích dẫn thông tin số.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Giáo án điện tử PowerPoint 16:9 thiết kế đồng bộ theo nhận diện thương hiệu VietTeach (Emerald Green & Amber Gold).", bold_prefix="• 1. Giáo viên: ")
    engine.add_paragraph_body("Máy tính giáo viên kết nối Internet, máy chiếu (projector) hoặc màn hình tương tác thông minh.", bold_prefix="• ")
    engine.add_paragraph_body("Hình ảnh trực quan: Hình 2.1 (Thông tin giới thiệu một trường THPT), Hình 2.2 (Sơ đồ các tiêu chí đánh giá chất lượng thông tin), ví dụ về bài đăng quảng cáo của KOL.", bold_prefix="• ")
    engine.add_paragraph_body("Phiếu học tập số 1 (Đánh giá trường hợp chọn trường của bạn An), Phiếu học tập số 2 (Phân tích chất lượng thông tin trong chuyến tham quan nông trại).", bold_prefix="• ")
    engine.add_paragraph_body("Sách giáo khoa Tin học 9 (KNTT), Sách giáo viên Tin học 9 (KNTT), sổ tay ghi chép.", bold_prefix="• 2. Học sinh: ")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # 1. Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động: Tình huống chọn trường sau tốt nghiệp THCS (10 phút)")
    engine.add_paragraph_body("Tạo tâm thế tò mò, giúp học sinh nhận thức được việc ra quyết định trong đời sống phụ thuộc mật thiết vào thông tin và đặt ra yêu cầu phải quan tâm đến chất lượng thông tin.", "a) Mục tiêu:")
    engine.add_paragraph_body("Giáo viên chiếu đoạn hội thoại mở đầu giữa bạn Minh và bạn An (SGK Trang 9):\n- Minh: 'Chào An, bạn đã quyết định chọn trường nào sau khi tốt nghiệp THCS chưa?'\n- An: 'Chưa, tớ đang phân vân giữa hai lựa chọn: trường công lập hay trường dân lập...'\n- Minh: 'Ừ nhỉ, thế thì bạn cần tìm thêm thông tin. Thông tin trên Internet rất nhiều và dễ tìm kiếm nhưng thông tin hữu ích, có chất lượng cao giúp bạn chọn đúng trường mới thật có ý nghĩa.'\n- An: 'Vậy tớ sẽ tìm thông tin có chất lượng để chọn trường phù hợp với sở thích và khả năng của mình.'\nCâu hỏi kích hoạt tư duy:\n1. Tại sao trong thời đại bùng nổ thông tin hiện nay, việc tìm thấy nhiều thông tin lại chưa đủ để ra quyết định đúng?\n2. Theo em, thông tin như thế nào mới được coi là 'thông tin có chất lượng cao'?", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh nêu được băn khoăn thực tế về việc chọn trường; nhận thức được rằng Internet có rất nhiều thông tin nhưng chất lượng không đồng đều; thông tin chất lượng cao là thông tin chính xác, cập nhật và phù hợp với hoàn cảnh.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV gọi 2 - 3 nhóm học sinh chia sẻ ý kiến. GV nhận xét, dẫn dắt: Để giải quyết bất kì vấn đề nào trong cuộc sống, chúng ta đều cần đến thông tin. Nhưng nếu thông tin sai lệch hoặc lỗi thời thì hậu quả sẽ rất tai hại. Bài 2 hôm nay sẽ giúp chúng ta trang bị bộ tiêu chuẩn đánh giá chất lượng thông tin.", "d) Tổ chức thực hiện:")

    # 2. Hình thành kiến thức
    engine.add_subsection_header("Hoạt động 2:", "Hình thành kiến thức mới (45 phút)")

    # 2.1 Vai trò của chất lượng thông tin
    engine.add_paragraph_body("Nhiệm vụ 1: Tìm hiểu vai trò của chất lượng thông tin trong giải quyết vấn đề (20 phút)", bold_prefix="2.1. ")
    engine.add_paragraph_body("Học sinh làm việc theo nhóm 4 bạn thực hiện Hoạt động 1 (SGK Trang 9):\n- Quan sát Hình 2.1 giới thiệu về một trường THPT (có các nội dung: Tự do sáng tạo, Nhiều câu lạc bộ, Phát triển kĩ năng, Ngoại khóa phong phú, Gặp gỡ người nổi tiếng - Năm học 2001-2002).\n- Thảo luận câu hỏi: Em hãy cho biết việc Minh chia sẻ thông tin với An và An đã tin tưởng, sử dụng thông tin để chọn trường mà chưa tìm hiểu kĩ sẽ có thể xảy ra vấn đề gì?\n- Đọc nội dung mục 1 (SGK Trang 10) và thảo luận câu hỏi củng cố 1 về hiện tượng người dẫn dắt dư luận (KOL) quảng cáo sản phẩm.", "a) Hướng dẫn tìm hiểu:")

    engine.add_callout_box(
        "KẾT LUẬN CỐT LÕI MỤC 1 (SGK TRANG 10)",
        "• Thông tin là cơ sở để đưa ra các quyết định.\n"
        "• Cần phải quan tâm đến chất lượng thông tin khi tìm kiếm, tiếp nhận, trao đổi và sử dụng thông tin để có thể đưa ra các quyết định đúng đắn.\n"
        "• Không phải số lượng bản tin mà chính chất lượng của thông tin mới thực sự làm cho thông tin trở nên hữu ích.\n"
        "• Câu hỏi củng cố 1 (KOL quảng cáo): Người tiêu dùng thông thái cần chọn đáp án C (Cân nhắc, đánh giá chất lượng thông tin trước khi sử dụng sản phẩm), không nên tin tưởng mù quáng vào lời quảng cáo của KOL."
    )

    # 2.2 Bốn tiêu chí đánh giá chất lượng thông tin
    engine.add_paragraph_body("Nhiệm vụ 2: Khám phá 4 tiêu chí cốt lõi đánh giá chất lượng thông tin (25 phút)", bold_prefix="2.2. ")
    engine.add_paragraph_body("Học sinh thực hiện Hoạt động 2: Thông tin hữu ích (SGK Trang 10) và nghiên cứu sơ đồ Hình 2.2 (SGK Trang 11):\n1. Hãy tìm kiếm và lựa chọn thông tin mà theo em là hữu ích giúp em chọn trường THPT.\n2. Tại sao thông tin đó là hữu ích đối với việc giải quyết vấn đề chọn trường của em?\n3. Hoàn thành bảng phân tích 4 tiêu chí chất lượng thông tin và phân biệt với độ tin cậy của nguồn tin:", "a) Hướng dẫn tìm hiểu:")

    headers_criteria = ["Tiêu chí đánh giá (Hình 2.2)", "Ý nghĩa bản chất", "Hậu quả nếu vi phạm", "Ví dụ minh họa cụ thể"]
    rows_criteria = [
        ["1. Tính mới (Tính cập nhật)", "Thông tin phản ánh đúng hiện trạng mới nhất, chưa bị lỗi thời hay thay đổi.", "Lỡ cơ hội, chọn nhầm trường vì áp dụng quy chế thi cũ.", "Trang web trường có bài viết từ năm học 2001-2002 (lỗi thời hơn 20 năm)."],
        ["2. Tính chính xác", "Thông tin đúng sự thật, không bị sai lệch số liệu, có thể xác minh được.", "Đưa ra quyết định sai lầm nghiêm trọng.", "Điểm chuẩn bị ghi sai lệch 1 điểm so với quyết định chính thức của Sở GD&ĐT."],
        ["3. Tính đầy đủ", "Bao quát toàn diện các khía cạnh cần thiết của vấn đề đang xét.", "Nhìn nhận phiến diện, bất ngờ trước các khoản chi phí ẩn.", "Chỉ nêu thành tích học tập nhưng giấu mức học phí cao gấp 5 lần trường công."],
        ["4. Tính sử dụng được (Liên quan)", "Thông tin phù hợp trực tiếp với mục tiêu giải quyết vấn đề cụ thể.", "Lãng phí thời gian, thông tin trở nên vô ích.", "Muốn thi trường công lập địa phương nhưng lại thu thập thông tin du học nước ngoài."]
    ]
    engine.add_comparison_table(headers_criteria, rows_criteria)

    # Phân biệt Độ tin cậy vs Chất lượng thông tin
    headers_contrast = ["Khía cạnh so sánh", "Độ tin cậy của nguồn tin (Lớp 8)", "Chất lượng của thông tin (Lớp 9)"]
    rows_contrast = [
        ["Bản chất", "Gắn với tác giả, cơ quan ban hành, thẩm quyền và tính khách quan.", "Gắn với mức độ đáp ứng mục tiêu cụ thể nhằm giải quyết vấn đề đặt ra."],
        ["Câu hỏi cốt lõi", "Ai là người cung cấp? Nguồn tin có uy tín và chính thống không?", "Thông tin có Mới, Chính xác, Đầy đủ và Phù hợp hoàn cảnh này không?"],
        ["Mối quan hệ", "Nguồn tin cậy là điều kiện cần thiết ban đầu khi tiếp nhận.", "Nguồn tin cậy vẫn có thể chứa thông tin lỗi thời (chưa kịp cập nhật)."],
        ["Ví dụ SGK", "Website chính thức của nông trại là nguồn tin cậy.", "Số điện thoại trên web chưa cập nhật nên không liên lạc được."]
    ]
    engine.add_comparison_table(headers_contrast, rows_contrast)

    engine.add_callout_box(
        "KẾT LUẬN CỐT LÕI MỤC 2 (SGK TRANG 11)",
        "• Chất lượng thông tin là yếu tố quan trọng, quyết định hiệu quả của việc giải quyết vấn đề.\n"
        "• Chất lượng thông tin được đánh giá thông qua 4 tiêu chí cốt lõi: Tính mới (cập nhật), Tính chính xác, Tính đầy đủ, Tính sử dụng được (liên quan).\n"
        "• Câu hỏi củng cố 2: Bạn An không để ý thời hạn đăng kí xét tuyển vi phạm TÍNH ĐẦY ĐỦ, có thể dẫn đến hậu quả quá hạn nộp hồ sơ, mất quyền dự thi vào trường mong muốn."
    )

    # 3. Luyện tập
    engine.add_subsection_header("Hoạt động 3:", "Luyện tập: Phân tích tình huống tham quan nông trại (20 phút)")
    engine.add_paragraph_body("Vận dụng 4 tiêu chí đánh giá chất lượng thông tin để phân tích tình huống thực tế của bạn An và bạn Minh khi chuẩn bị cho chuyến tham quan nông trại (SGK Trang 11).", "a) Mục tiêu:")
    engine.add_paragraph_body("Học sinh đọc tình huống Luyện tập (SGK Trang 11):\n- An gọi đến số điện thoại trên web nông trại nhưng không liên lạc được.\n- Minh phán đoán đầu số đã thay đổi nhưng web chưa kịp cập nhật, Minh tìm kiếm trên website nhà mạng viễn thông và liên hệ thành công.\nYêu cầu: Hãy nhận xét về chất lượng thông tin (theo 4 tiêu chí ở Hình 2.2) mà mỗi bạn thu nhận được.", "b) Nội dung:")
    engine.add_paragraph_body("Bảng so sánh chất lượng thông tin của An và Minh; nhận xét rõ: Thông tin của An lấy từ nguồn tin cậy nhưng vi phạm tính mới/cập nhật và không có tính sử dụng được. Thông tin của Minh đảm bảo cả 4 tiêu chí (Mới, Chính xác, Đầy đủ, Sử dụng được).", "c) Sản phẩm:")
    engine.add_paragraph_body("HS làm việc cá nhân 3 phút rồi thảo luận cặp đôi 5 phút. GV gọi 2 cặp đại diện trình bày. GV cùng cả lớp nhận xét, chốt kiến thức: Không ỷ lại vào một nguồn duy nhất, cần chủ động tìm nguồn chéo để cập nhật khi thông tin có dấu hiệu lỗi thời.", "d) Tổ chức thực hiện:")

    # 4. Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Vận dụng: Đánh giá thông tin về chiếc máy tính điện tử đầu tiên (15 phút)")
    engine.add_paragraph_body("Rèn luyện kĩ năng tìm kiếm thông tin trên Internet, đối chiếu đa nguồn và đánh giá chất lượng thông tin trong một chủ đề lịch sử khoa học kĩ thuật.", "a) Mục tiêu:")
    engine.add_paragraph_body("Đề bài Vận dụng (SGK Trang 11): Tìm trên Internet thông tin về chiếc máy tính điện tử kĩ thuật số đầu tiên trên thế giới và đánh giá chất lượng thông tin tìm được.", "b) Nội dung:")
    engine.add_paragraph_body("Báo cáo của học sinh chỉ ra được các kết quả khác nhau trên mạng (ENIAC 1946, ABC 1942, Colossus 1943) và giải thích được nguyên nhân do sự khác biệt giữa thời điểm phát minh ý tưởng, chế tạo bí mật quân sự hay công bố đại chúng.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV hướng dẫn HS thực hành tra cứu nhanh trên lớp hoặc giao làm bài tập về nhà. GV nhắc nhở học sinh luôn kiểm tra ngày xuất bản và trích dẫn nguồn uy tín khi nghiên cứu khoa học.", "d) Tổ chức thực hiện:")

    # IV. PHỤ LỤC & RUBRIC ĐÁNH GIÁ
    engine.add_section_header("IV", "Bảng tiêu chí đánh giá Rubric (4 mức độ)")
    
    headers_rubric = ["Tiêu chí đánh giá", "Mức 1 (Chưa đạt)", "Mức 2 (Đạt)", "Mức 3 (Khá)", "Mức 4 (Tốt)"]
    rows_rubric = [
        [
            "1. Nhận biết vai trò chất lượng thông tin",
            "Chưa nêu được vai trò của thông tin trong việc đưa ra quyết định.",
            "Nêu được thông tin là cơ sở đưa ra quyết định nhưng chưa giải thích được vì sao cần chất lượng.",
            "Giải thích được sự cần thiết của chất lượng thông tin; nêu được ví dụ nhưng chưa thật sâu sắc.",
            "Giải thích xuất sắc vai trò của chất lượng thông tin; phân tích sắc bén ví dụ chọn trường và quảng cáo KOL."
        ],
        [
            "2. Nắm vững 4 tiêu chí chất lượng thông tin",
            "Không nhớ hoặc chỉ nêu được dưới 2 tiêu chí đánh giá.",
            "Nêu được tên 4 tiêu chí (Mới, Chính xác, Đầy đủ, Sử dụng được) nhưng chưa phân tích được nội hàm.",
            "Giải thích được bản chất của 4 tiêu chí; nêu được ví dụ minh họa cho từng tiêu chí.",
            "Phân tích chuyên sâu 4 tiêu chí; so sánh rành mạch giữa độ tin cậy của nguồn tin và chất lượng thông tin."
        ],
        [
            "3. Kĩ năng giải quyết bài tập tình huống",
            "Không phân tích được tình huống liên hệ nông trại của An và Minh.",
            "Nhận ra An không liên lạc được và Minh liên lạc được nhưng chưa gắn với 4 tiêu chí.",
            "Gắn được kết quả của An và Minh với tiêu chí tính mới và tính sử dụng được.",
            "Đánh giá toàn diện chất lượng thông tin của cả hai bạn theo đủ 4 tiêu chí; rút ra bài học ứng xử số sâu sắc."
        ],
        [
            "4. Thái độ và trách nhiệm công dân số",
            "Tin tưởng mù quáng vào các thông tin quảng cáo, tin giật gân trên mạng.",
            "Có ý thức kiểm tra lại thông tin nhưng chưa thành thói quen thường trực.",
            "Chủ động cảnh giác trước các thông tin chưa kiểm chứng; biết tìm kiếm thêm nguồn đối chiếu.",
            "Hình thành tư duy phản biện vững vàng; luôn kiểm tra ngày cập nhật, nguồn tin và có trách nhiệm khi chia sẻ."
        ]
    ]
    engine.add_comparison_table(headers_rubric, rows_rubric)

    # V. HƯỚNG DẪN GIẢI CHI TIẾT BÀI TẬP SGK VÀ SGV TIN HỌC 9
    engine.add_section_header("V", "Hướng dẫn giải chi tiết bài tập SGK & SGV Tin học 9")

    # Dạng 1: Trắc nghiệm 4 lựa chọn
    engine.add_callout_box(
        "DẠNG 1: TRẮC NGHIỆM NHIỀU PHƯƠNG ÁN LỰA CHỌN (4 CÂU TIÊU BIỂU CHUẨN GDPT 2018)",
        "Câu 1 (Mức độ Nhận biết): Yếu tố nào sau đây quyết định giá trị và tính hữu ích thực sự của thông tin đối với việc ra quyết định?\n"
        "A. Số lượng bản tin tìm được trên Internet càng nhiều càng tốt.\n"
        "B. Chất lượng của thông tin trong bối cảnh cụ thể của vấn đề.\n"
        "C. Độ dài của văn bản thông tin chứa càng nhiều trang càng tốt.\n"
        "D. Tốc độ lan truyền của bản tin trên mạng xã hội đạt nhiều lượt xem nhất.\n"
        "👉 Đáp án: B. Không phải số lượng bản tin mà chính chất lượng của thông tin mới thực sự làm cho thông tin trở nên hữu ích (SGK Trang 10).\n\n"
        "Câu 2 (Mức độ Nhận biết): Tiêu chí nào sau đây đánh giá việc thông tin có phản ánh đúng hiện trạng mới nhất và chưa bị lỗi thời?\n"
        "A. Tính chính xác.\n"
        "B. Tính mới (tính cập nhật).\n"
        "C. Tính đầy đủ.\n"
        "D. Tính sử dụng được.\n"
        "👉 Đáp án: B. Tính mới cho biết thông tin đã bị lỗi thời chưa, mốc thời gian cập nhật gần nhất là khi nào (SGK Trang 10).\n\n"
        "Câu 3 (Mức độ Thông hiểu): Trong thông báo tuyển sinh vào lớp 10, nếu nhà trường nêu rõ điểm chuẩn và chỉ tiêu nhưng không ghi rõ ngày kết thúc nhận hồ sơ xét tuyển thì thông tin đó vi phạm tiêu chí nào?\n"
        "A. Tính chính xác.\n"
        "B. Tính đầy đủ.\n"
        "C. Tính sử dụng được.\n"
        "D. Tính thẩm mỹ.\n"
        "👉 Đáp án: B. Vi phạm tính đầy đủ vì thiếu một khía cạnh thông tin sống còn là thời hạn nộp hồ sơ, khiến người đọc có thể bị lỡ cơ hội xét tuyển (SGV Trang 27).\n\n"
        "Câu 4 (Mức độ Vận dụng): Bạn Nam muốn tìm tài liệu ôn thi môn Tin học vào lớp 10 trường THPT chuyên nhưng bạn lại tải về toàn bộ đề thi Tin học dành cho học sinh tiểu học. Thông tin Nam thu thập được vi phạm tiêu chí nào?\n"
        "A. Tính sử dụng được (tính liên quan, tính phù hợp).\n"
        "B. Tính mới (tính cập nhật).\n"
        "C. Tính chính xác của tài liệu.\n"
        "D. Tính bảo mật thông tin.\n"
        "👉 Đáp án: A. Dù tài liệu có thể chính xác và mới nhưng không phù hợp với mục tiêu ôn thi chuyên lớp 10, nên không sử dụng được và trở nên vô ích (SGK Trang 11)."
    )

    # Dạng 2: Trắc nghiệm Đúng / Sai
    engine.add_callout_box(
        "DẠNG 2: TRẮC NGHIỆM ĐÚNG / SAI (1 CÂU TOÀN DIỆN 4 Ý THEO CẤU TRÚC ĐỀ THI MỚI)",
        "Câu lệnh: Trong giờ thảo luận môn Tin học 9 về chủ đề 'Chất lượng thông tin trong giải quyết vấn đề', mỗi nhận định sau đây là Đúng hay Sai?\n"
        "a) Một thông tin được đăng tải từ một nguồn tin rất đáng tin cậy thì chắc chắn thông tin đó sẽ luôn có chất lượng cao trong mọi trường hợp giải quyết vấn đề.\n"
        "👉 ĐÁP ÁN: SAI. Nguồn tin cậy (như website trường học, nông trại) vẫn có thể chứa thông tin đã bị lỗi thời do chưa kịp cập nhật thay đổi mới nhất (SGV Trang 26).\n\n"
        "b) Chất lượng thông tin thể hiện ở mức độ đáp ứng của thông tin đối với các yêu cầu cụ thể nhằm giải quyết vấn đề, làm cho thông tin trở nên hữu ích.\n"
        "👉 ĐÁP ÁN: ĐÚNG. Đây là định nghĩa chuẩn mực của chất lượng thông tin nêu trong SGK Tin học 9 Trang 10.\n\n"
        "c) Người có tư duy phản biện và trách nhiệm công dân số sẽ luôn tin tưởng tuyệt đối vào mọi lời khuyên sử dụng sản phẩm từ các KOL nổi tiếng trên mạng xã hội.\n"
        "👉 ĐÁP ÁN: SAI. Người thận trọng sẽ luôn cân nhắc, đánh giá chất lượng thông tin từ các nguồn độc lập và kiểm định khách quan trước khi dùng sản phẩm (SGK Trang 10).\n\n"
        "d) Khi An gọi điện thoại đến số trên web của nông trại nhưng không liên lạc được, thông tin An thu được bị vi phạm tiêu chí tính mới và không có tính sử dụng được.\n"
        "👉 ĐÁP ÁN: ĐÚNG. Đầu số đã thay đổi nhưng web nông trại chưa cập nhật khiến số điện thoại đó trở nên lỗi thời và không dùng để liên hệ được (SGK Trang 11)."
    )

    # Dạng 3: Toàn bộ bài tập SGK & SGV
    engine.add_callout_box(
        "DẠNG 3: BÀI TẬP TỰ LUẬN, LUYỆN TẬP & VẬN DỤNG SGK (KÈM ĐÁP ÁN TÁC GIẢ SGV)",
        "BÀI TẬP 1 - HOẠT ĐỘNG 1: CHỌN TRƯỜNG (SGK Trang 9):\n"
        "Đề bài: Minh gửi cho An địa chỉ trang web giới thiệu một trường THPT. Thấy nhiều chi tiết ấn tượng, An quyết định chọn làm nguyện vọng duy nhất mà không tìm hiểu thêm. Việc Minh chia sẻ và An vội vàng tin tưởng có thể xảy ra vấn đề gì?\n"
        "👉 GỢI Ý & ĐÁP ÁN CHI TIẾT CỦA TÁC GIẢ (SGV Trang 25):\n"
        "- Thông tin trên trang web có nhiều hoạt động hấp dẫn nhưng hình ảnh và bài viết là của năm học 2001 - 2002 (đã lỗi thời hơn 20 năm).\n"
        "- Nội dung thiếu thông tin cập nhật về mức học phí hiện tại, cơ sở vật chất, uy tín đội ngũ giáo viên và điểm chuẩn xét tuyển gần đây.\n"
        "- Do dựa trên thông tin chưa được kiểm chứng và thiếu tính cập nhật, quyết định của An có thể sai lầm (ví dụ học phí quá cao vượt khả năng gia đình, hoặc chất lượng trường hiện nay không còn như xưa).\n"
        "- Việc chỉ đăng kí một nguyện vọng duy nhất sẽ triệt tiêu cơ hội lựa chọn và có nguy cơ trượt cấp 3 nếu không trúng tuyển.\n\n"
        "BÀI TẬP 2 - CÂU HỎI CỦNG CỐ 1: KOL QUẢNG CÁO (SGK Trang 10):\n"
        "Đề bài: Khi em thấy một KOL quảng cáo sản phẩm trên mạng, em sẽ ứng xử thế nào?\n"
        "👉 GỢI Ý & ĐÁP ÁN CHI TIẾT CỦA TÁC GIẢ (SGV Trang 26):\n"
        "- Đáp án chuẩn: C. Cân nhắc, đánh giá chất lượng thông tin trước khi sử dụng sản phẩm.\n"
        "- Phân tích sư phạm: KOL nhận thù lao quảng cáo từ nhãn hàng nên thông tin thường mang tính một chiều, tô hồng sản phẩm. Người tiêu dùng thông thái cần kiểm chứng giấy phép kiểm định an toàn và phản hồi từ người dùng thực tế.\n\n"
        "BÀI TẬP 3 - CÂU HỎI CỦNG CỐ 2: SƠ SUẤT VỀ THỜI GIAN CỦA AN (SGK Trang 11):\n"
        "Đề bài: An không để ý đến thời gian đăng kí nguyện vọng dự thi và xét tuyển vào lớp 10. Theo em: a) Sơ suất này vi phạm tiêu chí nào? b) Điều đó có thể dẫn đến khó khăn gì?\n"
        "👉 GỢI Ý & ĐÁP ÁN CHI TIẾT CỦA TÁC GIẢ (SGV Trang 27):\n"
        "- a) Vi phạm TÍNH ĐẦY ĐỦ của thông tin đối với vấn đề đăng kí xét tuyển (thiếu mốc thời hạn nhận hồ sơ).\n"
        "- b) Khó khăn: Dẫn đến quá hạn nộp hồ sơ, hệ thống tuyển sinh khóa dữ liệu khiến An bị loại hồ sơ, mất quyền dự thi và mất cơ hội vào trường mong muốn.\n\n"
        "BÀI TẬP 4 - HOẠT ĐỘNG LUYỆN TẬP: LIÊN HỆ NÔNG TRẠI (SGK Trang 11):\n"
        "Đề bài: An gọi số điện thoại trên web nông trại không được. Minh tìm kiếm trên website nhà mạng viễn thông và liên hệ thành công. Nhận xét chất lượng thông tin mỗi bạn thu nhận được theo 4 tiêu chí ở Hình 2.2.\n"
        "👉 GỢI Ý & ĐÁP ÁN CHI TIẾT CỦA TÁC GIẢ (SGV Trang 27):\n"
        "- Thông tin của bạn An: Được lấy từ nguồn đáng tin cậy (website chính thức của nông trại) nhưng KHÔNG đảm bảo tính mới/cập nhật (đầu số đã thay đổi nhưng nông trại chưa cập nhật). Do đó, thông tin bị sai lệch thời điểm hiện tại và không có tính sử dụng được.\n"
        "- Thông tin của bạn Minh: Có tính mới và tính chính xác cao vì tra cứu trực tiếp từ cơ sở dữ liệu nhà cung cấp dịch vụ viễn thông. Thông tin đảm bảo tính đầy đủ và tính sử dụng được vì giải quyết thành công vấn đề liên hệ tham quan.\n\n"
        "BÀI TẬP 5 - HOẠT ĐỘNG VẬN DỤNG: MÁY TÍNH ĐIỆN TỬ ĐẦU TIÊN (SGK Trang 11):\n"
        "Đề bài: Tìm trên Internet thông tin về chiếc máy tính điện tử kĩ thuật số đầu tiên trên thế giới và đánh giá chất lượng thông tin tìm được.\n"
        "👉 GỢI Ý & ĐÁP ÁN CHI TIẾT CỦA TÁC GIẢ (SGV Trang 27 - 28):\n"
        "- Kết quả tra cứu Internet thường xuất hiện các câu trả lời khác nhau: ENIAC (1946 tại Mỹ), ABC - Atanasoff-Berry Computer (1942 tại Mỹ), Colossus (1943 tại Anh).\n"
        "- Đánh giá chất lượng thông tin:\n"
        "  + Khác biệt này xuất phát từ việc máy tính được phát triển qua nhiều giai đoạn: từ ý tưởng toán học, chế tạo thử nghiệm bí mật quân sự đến khi được công bố chính thức rộng rãi.\n"
        "  + ENIAC là máy tính số đa năng hoàn chỉnh đầu tiên được công bố rộng rãi.\n"
        "  + ABC là máy tính điện tử số đầu tiên nhưng giải bài toán chuyên biệt và không lập trình được.\n"
        "  + Colossus được giải mật muộn nên thông tin xuất hiện sau.\n"
        "=> Rèn luyện tư duy: Khi thông tin không thống nhất, cần tra cứu nguồn học thuật, bách khoa toàn thư uy tín để có cái nhìn toàn diện, chính xác."
    )

    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-09")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "bai-02-thong-tin-trong-giai-quyet-van-de.docx")
    engine.save(out_file)
    print(f"Successfully generated DOCX: {out_file}")

if __name__ == "__main__":
    create_lop09_bai02_document()
