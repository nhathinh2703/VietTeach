# -*- coding: utf-8 -*-
"""
Script sinh tài liệu Kế hoạch bài dạy Word (.docx) chi tiết cho Bài 3: Thực hành: Đánh giá chất lượng thông tin trong giải quyết vấn đề (Tin học 9 KNTT)
Chuẩn Công văn 5512/BGDĐT, kết hợp phương pháp sư phạm phát triển phẩm chất - năng lực
và toàn bộ bài tập SGK/SGV được biên soạn công phu kèm đáp án tác giả và phân tích sư phạm chuyên sâu.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_docx_engine import VietTeachDocxEngine

def create_lop09_bai03_document():
    engine = VietTeachDocxEngine(
        title="Kế Hoạch Bài Dạy Tin Học 9 - Bài 3",
        subtitle="Thực hành: Đánh giá chất lượng thông tin trong giải quyết vấn đề"
    )

    # Đầu trang hành chính
    engine.add_administrative_header(
        school_name="SỞ GIÁO DỤC VÀ ĐÀO TẠO ...\nTRƯỜNG THCS ...",
        teacher_info="GIÁO VIÊN: ...\nTỔ CHUYÊN MÔN: TIN HỌC"
    )

    # Tiêu đề kế hoạch bài dạy
    engine.add_plan_title(
        lesson_id="Bài 3",
        lesson_name="Thực hành: Đánh giá chất lượng thông tin trong giải quyết vấn đề",
        topic="Chủ đề 2: Tổ chức lưu trữ, tìm kiếm và trao đổi thông tin",
        duration="02 tiết (90 phút)",
        grade_badge="TIN HỌC 9 (KNTT)"
    )

    # I. MỤC TIÊU BÀI HỌC
    engine.add_section_header("I", "Mục tiêu bài dạy (Yêu cầu cần đạt)")
    
    engine.add_subsection_header("1.", "Về kiến thức")
    engine.add_paragraph_body("Tìm kiếm được thông tin trên Internet một cách có định hướng nhằm giải quyết vấn đề thực tiễn cụ thể (lựa chọn trường THPT và định hướng nghề nghiệp sau khi tốt nghiệp THCS).", "•")
    engine.add_paragraph_body("Vận dụng thành thạo 4 tiêu chí cốt lõi (tính mới, tính chính xác, tính đầy đủ, tính sử dụng được) để thẩm định và đánh giá chất lượng thông tin tìm được từ nhiều nguồn khác nhau.", "•")
    engine.add_paragraph_body("Biết kết hợp sử dụng máy tìm kiếm (Google) với các từ khoá nâng cao, công cụ hội thoại thông minh (AI Chatbot) và thẩm định nguồn tin thẩm quyền (website tên miền .edu.vn, cổng thông tin Sở GD&ĐT).", "•")
    engine.add_paragraph_body("Đưa ra được quyết định hợp lí, khả thi: lập danh sách các trường THPT theo thứ tự ưu tiên (Nguyện vọng 1, 2, 3) dựa trên thông tin đã được đánh giá chất lượng.", "•")

    engine.add_subsection_header("2.", "Về năng lực")
    engine.add_paragraph_body("Năng lực Tin học (NLc - Giải quyết vấn đề với sự hỗ trợ của CNTT-TT): Xác định được các yêu cầu thông tin then chốt, biết thu thập dữ liệu đa nguồn và xử lý dữ liệu để đưa ra giải pháp chọn trường phù hợp với năng lực bản thân.", "•")
    engine.add_paragraph_body("Năng lực Tin học (NLb - Ứng xử phù hợp trong môi trường số): Nhận biết và sàng lọc được các thông tin sai lệch, tin quảng cáo thương mại giật gân, các bài viết seeding trên mạng xã hội không có căn cứ pháp lý.", "•")
    engine.add_paragraph_body("Năng lực tự chủ và tự học: Chủ động xác định mục tiêu học tập sau cấp THCS; tự tra cứu thông tin tuyển sinh, điểm chuẩn, tổ hợp môn học GDPT 2018 của các trường THPT.", "•")
    engine.add_paragraph_body("Năng lực giao tiếp và hợp tác: Làm việc nhóm hiệu quả, biết lắng nghe phản biện, thảo luận đa chiều để thẩm định tính chính xác của các nguồn tin trước khi đưa ra quyết định chung.", "•")

    engine.add_subsection_header("3.", "Về phẩm chất")
    engine.add_paragraph_body("Chăm chỉ: Kiên trì tìm kiếm, đối chiếu chéo nhiều nguồn thông tin độc lập, không đưa ra kết luận vội vàng dựa trên một mẩu tin chưa được kiểm chứng.", "•")
    engine.add_paragraph_body("Trách nhiệm: Có tinh thần trách nhiệm với tương lai học tập của chính mình và bạn bè; có ý thức chia sẻ nguồn tin chính thống, đáng tin cậy đã qua xác thực.", "•")

    # II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
    engine.add_section_header("II", "Thiết bị dạy học và học liệu")
    engine.add_paragraph_body("Phòng máy tính kết nối mạng Internet tốc độ cao, máy chiếu (projector) hoặc màn hình tương tác thông minh.", bold_prefix="• 1. Giáo viên: ")
    engine.add_paragraph_body("Bộ giáo án điện tử PowerPoint 16:9 thiết kế đồng bộ theo nhận diện thương hiệu VietTeach (Emerald Green & Amber Gold).", bold_prefix="• ")
    engine.add_paragraph_body("Danh mục liên kết và tài liệu mẫu: Cổng thông tin điện tử của Sở Giáo dục & Đào tạo địa phương (tên miền .edu.vn), website các trường THPT trên địa bàn, Thông tư 36/2017/TT-BGDĐT về thực hiện 3 công khai.", bold_prefix="• ")
    engine.add_paragraph_body("Phiếu thực hành số 1 (Kế hoạch tìm kiếm và từ khoá), Phiếu thực hành số 2 (Bảng chấm điểm 4 tiêu chí chất lượng thông tin và Lập danh sách nguyện vọng).", bold_prefix="• ")
    engine.add_paragraph_body("Máy tính học sinh (1-2 HS/máy) có cài đặt trình duyệt web và phần mềm trình chiếu (PowerPoint / Google Slides / Canva).", bold_prefix="• 2. Học sinh: ")
    engine.add_paragraph_body("Sách giáo khoa Tin học 9 (KNTT), vở ghi chép cá nhân, danh sách các tiêu chí chọn trường mong muốn của bản thân và gia đình.", bold_prefix="• ")

    # III. TIẾN TRÌNH DẠY HỌC
    engine.add_section_header("III", "Tiến trình dạy học chi tiết")

    # 1. Khởi động
    engine.add_subsection_header("Hoạt động 1:", "Khởi động: Xác định vấn đề chọn trường và định hướng sau THCS (10 phút)")
    engine.add_paragraph_body("Tạo tâm thế chủ động, giúp học sinh nhận thức được việc ra quyết định chọn trường sau THCS là một vấn đề thực tế quan trọng đòi hỏi phải có thông tin chất lượng cao để giải quyết.", "a) Mục tiêu:")
    engine.add_paragraph_body("Giáo viên nêu tình huống mở đầu (SGK Trang 12):\n'Để chuẩn bị cho việc tiếp tục học tập sau khi kết thúc cấp THCS, em cần tìm hiểu thông tin để giải quyết vấn đề lựa chọn môi trường học tập và xu hướng nghề nghiệp trong tương lai, phù hợp với năng lực và nguyện vọng của em.'\nGiáo viên đặt 2 câu hỏi định hướng kích hoạt tư duy:\n1. Theo em, làm thế nào để tìm kiếm được thông tin giúp giải quyết vấn đề chọn trường THPT?\n2. Khi tìm thấy rất nhiều thông tin trên mạng, làm thế nào để đánh giá được chất lượng của những thông tin đó nhằm đưa ra quyết định đúng đắn nhất?", "b) Nội dung:")
    engine.add_paragraph_body("Học sinh nêu được các kênh tìm kiếm phổ biến (Google, website trường, hỏi anh chị, Facebook); chỉ ra được rủi ro nếu tin theo thông tin sai lệch hoặc lỗi thời; xác định được nhiệm vụ thực hành là phải thu thập và thẩm định chất lượng thông tin.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV trình chiếu sơ đồ Hình 3.1 trong SGV (Hướng phát triển sau khi tốt nghiệp THCS: THPT trong nước [Công lập, Tư thục], Du học, Học nghề). Dẫn dắt vào bài học thực hành: Để có được sự lựa chọn sáng suốt nhất, hôm nay chúng ta sẽ cùng thực hành quy trình 2 nhiệm vụ: Tìm kiếm thông tin theo mục đích, yêu cầu và Ra quyết định dựa trên chất lượng thông tin.", "d) Tổ chức thực hiện:")

    # 2. Thực hành Nhiệm vụ 1
    engine.add_subsection_header("Hoạt động 2:", "Thực hành Nhiệm vụ 1: Tìm kiếm theo mục đích, yêu cầu (35 phút)")
    engine.add_paragraph_body("Học sinh xác định rõ mục đích và 5 yêu cầu tìm kiếm cụ thể; thực hành tìm kiếm trên Internet bằng máy tìm kiếm và công cụ AI; biết chọn lọc nguồn tin từ website chính thức.", "a) Mục tiêu:")
    engine.add_paragraph_body("1. Bước a: Xác định mục đích, yêu cầu tìm kiếm thông tin:\n- Mục đích: Tìm thông tin về các trường THPT tại địa phương để quyết định lựa chọn nguyện vọng đăng kí tuyển sinh vào lớp 10.\n- Xác định 5 yêu cầu thông tin then chốt:\n  + Điểm chuẩn và chỉ tiêu tuyển sinh của trường trong 3 năm gần nhất.\n  + Tỉ lệ học sinh của trường tốt nghiệp THPT và trúng tuyển vào các trường đại học uy tín.\n  + Những nhóm môn học mà trường có thế mạnh (theo chương trình GDPT 2018).\n  + Các hoạt động ngoại khoá, câu lạc bộ, phong trào thanh niên của trường.\n  + Khoảng cách và điều kiện giao thông từ nhà đến trường.\n\n2. Bước b: Thực hiện tìm kiếm thông tin:\n- Tìm kiếm bằng từ khoá cụ thể trên Google (ví dụ: 'Điểm chuẩn tuyển sinh lớp 10 tỉnh Phú Thọ 3 năm gần nhất', 'Olympic Tin học 2023 tỉnh Phú Thọ' - Hình 3.1).\n- Sử dụng công cụ hội thoại thông minh (AI Chatbot) để khoanh vùng phạm vi (Hình 3.2: 'Hãy cho biết tên các trường THPT gần Vĩnh Tường, Phú Thọ').\n- Thẩm định tính tin cậy của nguồn: Cổng thông tin Sở GD&ĐT có tên miền .edu.vn (Hình 3.3: phutho.edu.vn), website chính thức của trường THPT.\n- Lưu trữ tóm tắt các thông tin tìm được vào tệp văn bản hoặc bảng tính.", "b) Nội dung:")
    
    headers_req = ["Yêu cầu thông tin then chốt", "Nguồn tra cứu đáng tin cậy", "Phương pháp tìm kiếm tối ưu", "Lưu ý kiểm chứng"]
    rows_req = [
        ["1. Điểm chuẩn & Chỉ tiêu 3 năm", "Website Sở GD&ĐT (.edu.vn), Văn bản hướng dẫn tuyển sinh", "Từ khoá: 'Điểm chuẩn vào lớp 10 [Tên Tỉnh] 2021 2022 2023'", "Xem bảng điểm chuẩn chính thức có dấu đỏ, tránh bảng tự chế."],
        ["2. Tỉ lệ đỗ tốt nghiệp & ĐH uy tín", "Báo cáo 3 công khai (TT 36/2017), Website chính thức của trường", "Từ khoá: 'Báo cáo công khai chất lượng giáo dục THPT [Tên Trường]'", "Kiểm tra tỉ lệ đỗ nguyện vọng 1 các trường ĐH top đầu."],
        ["3. Nhóm môn học thế mạnh", "Đề án tuyển sinh trường, Fanpage Đoàn trường, Kế hoạch giáo dục", "Từ khoá: 'Tổ hợp môn lựa chọn lớp 10 THPT [Tên Trường]'", "Xác định trường chuyên sâu KHTN (Lý, Hoá, Sinh) hay KHXH."],
        ["4. Hoạt động ngoại khoá & CLB", "Website trường, Trang tin Đoàn trường, Kênh truyền thông HS", "Từ khoá: 'Hoạt động ngoại khoá CLB THPT [Tên Trường]'", "Đánh giá sự đa dạng của CLB: CLB Tin học, STEM, Tiếng Anh, Thể thao."],
        ["5. Khoảng cách & Tuyến xe buýt", "Bản đồ số (Google Maps), lộ trình xe buýt địa phương", "Tra cứu lộ trình: 'Từ [Địa chỉ nhà] đến [Tên Trường]'", "Tính toán thời gian di chuyển giờ cao điểm, tính an toàn."]
    ]
    engine.add_comparison_table(headers_req, rows_req)

    engine.add_callout_box(
        "KỸ NĂNG VÀ NGUYÊN TẮC VÀNG KHI THỰC HIỆN NHIỆM VỤ 1",
        "• Nguyên tắc tên miền thẩm quyền: Luôn ưu tiên tra cứu các website có đuôi .gov.vn (cơ quan chính phủ) hoặc .edu.vn (ngành giáo dục). Đây là các nguồn tin có giá trị pháp lý cao nhất.\n"
        "• Kỹ thuật dùng AI Chatbot thông minh: Sử dụng Prompt rõ ràng, có ngữ cảnh và yêu cầu kiểm chứng (Ví dụ: 'Liệt kê danh sách các trường THPT công lập tại huyện X, tỉnh Y và dẫn nguồn kiểm chứng'). Lưu ý: Luôn kiểm tra lại thông tin AI cung cấp với website chính thức vì AI có thể đưa ra dữ liệu chưa cập nhật.\n"
        "• Thu thập đa nguồn: Không dừng lại ở một nguồn duy nhất. Cần đối chiếu chéo số liệu giữa văn bản của Sở GD&ĐT với thông báo của trường."
    )
    engine.add_paragraph_body("Học sinh hoàn thành bảng tổng hợp thông tin thô của ít nhất 3 trường THPT trên địa bàn vào Phiếu thực hành số 1.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV quan sát, hướng dẫn từng nhóm học sinh cách gõ từ khoá tìm kiếm chính xác, cảnh báo học sinh tránh truy cập vào các trang web giả mạo hoặc bài viết quảng cáo câu view.", "d) Tổ chức thực hiện:")

    # 3. Thực hành Nhiệm vụ 2
    engine.add_subsection_header("Hoạt động 3:", "Thực hành Nhiệm vụ 2: Quyết định dựa trên chất lượng thông tin (25 phút)")
    engine.add_paragraph_body("Học sinh đánh giá được chất lượng thông tin đã thu thập theo 4 tiêu chí; lập được danh sách 3 trường theo thứ tự ưu tiên (Nguyện vọng 1, 2, 3) có tính khả thi cao nhất.", "a) Mục tiêu:")
    engine.add_paragraph_body("1. Bước a: Đánh giá chất lượng thông tin theo 4 tiêu chí (SGK Trang 14):\n- Tính mới: Kiểm tra ngày đăng bài, năm học áp dụng, loại bỏ quy chế thi cũ hoặc điểm chuẩn của những năm quá xa.\n- Tính chính xác: Đối chiếu thông tin giữa nhiều nguồn; thận trọng với các bài đăng đánh giá chủ quan hoặc tin đồn tiêu cực trên mạng xã hội.\n- Tính đầy đủ: Đảm bảo có đủ thông tin về điểm chuẩn, học phí, vị trí địa lý, tổ hợp môn; nếu thiếu một thông tin cốt lõi (như học phí của trường tư thục) thì bức tranh toàn cảnh sẽ bị sai lệch.\n- Tính sử dụng được: Thông tin phải phù hợp với điều kiện thực tế của bản thân (ví dụ: đang tìm trường công lập thì thông tin trường quốc tế nghìn đô là không sử dụng được).\n\n2. Bước b: Lựa chọn và sắp xếp thứ tự ưu tiên nguyện vọng:\n- Cân nhắc giữa điểm chuẩn 3 năm gần nhất với năng lực học tập thực tế (điểm thi thử).\n- Tính toán khoảng cách di chuyển để đảm bảo sức khỏe học tập lâu dài trong 3 năm.\n- Phù hợp với định hướng nghề nghiệp và tổ hợp môn thế mạnh.\n- Sắp xếp 3 nguyện vọng: Nguyện vọng 1 (Trường mơ ước, vừa sức), Nguyện vọng 2 (Trường an toàn), Nguyện vọng 3 (Trường dự phòng chắc chắn).", "b) Nội dung:")

    headers_eval = ["Tiêu chí đánh giá", "Câu hỏi tự kiểm tra (Checklist)", "Thang điểm (1 - 5)", "Minh chứng thực tế"]
    rows_eval = [
        ["1. Tính mới (Cập nhật)", "Thông tin có phản ánh năm học hiện tại / điểm chuẩn 3 năm gần nhất không?", "5 / 5", "Văn bản hướng dẫn tuyển sinh năm học 2023 - 2024 của Sở GD&ĐT."],
        ["2. Tính chính xác", "Thông tin có đối chiếu được từ website chính thức (.edu.vn) không?", "5 / 5", "Số liệu khớp 100% giữa cổng thông tin Sở GD&ĐT và quyết định tuyển sinh."],
        ["3. Tính đầy đủ", "Đã nắm trọn vẹn điểm chuẩn, chỉ tiêu, học phí, tổ hợp môn, cự li chưa?", "4 / 5", "Có đủ điểm và tổ hợp môn; đã khảo sát thực địa khoảng cách 4.5 km."],
        ["4. Tính sử dụng được", "Thông tin có giúp trả lời trực tiếp câu hỏi 'Có nên nộp hồ sơ không'?", "5 / 5", "Điểm thi thử của HS đạt 38 điểm, điểm chuẩn trường dao động 35 - 36 điểm."]
    ]
    engine.add_comparison_table(headers_eval, rows_eval)

    engine.add_paragraph_body("Phiếu thực hành số 2 hoàn thiện gồm bảng chấm điểm 4 tiêu chí cho 3 trường và danh sách xếp hạng 3 nguyện vọng ưu tiên kèm lập luận bảo vệ phương án.", "c) Sản phẩm:")
    engine.add_paragraph_body("GV gọi đại diện 2 nhóm lên trình bày phương án chọn trường và lập luận bảo vệ. GV nhận xét, chỉ ra những điểm còn thiếu sót (như bỏ qua yếu tố học phí, hoặc chọn trường quá xa nhà gây khó khăn di chuyển).", "d) Tổ chức thực hiện:")

    # 4. Luyện tập & Vận dụng
    engine.add_subsection_header("Hoạt động 4:", "Luyện tập & Vận dụng (20 phút)")
    engine.add_paragraph_body("Rèn luyện kĩ năng tìm kiếm thông tin về chương trình môn học THPT GDPT 2018; ứng dụng xây dựng bài thuyết trình báo cáo hoàn chỉnh.", "a) Mục tiêu:")
    engine.add_paragraph_body("1. Luyện tập (SGK Trang 14):\n- Tìm kiếm thông tin trên Internet về các môn học được dạy ở cấp THPT theo Chương trình GDPT 2018.\n- Phân biệt: 8 môn học/hoạt động giáo dục bắt buộc (Ngữ văn, Toán, Ngoại ngữ 1, Lịch sử, GDTC, QPAN, HĐTN-HN, GDĐP) và các môn học lựa chọn thuộc 3 nhóm (KHXH, KHTN, Công nghệ và Nghệ thuật).\n- Đưa ra dự kiến chọn các môn học lựa chọn phù hợp với sở thích và ngành nghề mong muốn trong tương lai.\n\n2. Vận dụng (SGK Trang 14):\n- Thiết kế bài trình chiếu PowerPoint (4 - 6 slide) với chủ đề 'Chọn môi trường học tập sau khi kết thúc cấp THCS'.\n- Yêu cầu bài trình chiếu: Nêu rõ mục tiêu cá nhân, bảng so sánh 3 trường theo 4 tiêu chí chất lượng thông tin, trích dẫn rõ nguồn gốc thông tin và kết luận danh sách 3 nguyện vọng ưu tiên.", "b) Nội dung:")
    engine.add_paragraph_body("1. Dự kiến tổ hợp môn lựa chọn của học sinh ghi trong vở bài tập.\n2. Tệp bài trình chiếu PowerPoint (.pptx) nộp trên hệ thống quản lý học tập của lớp.", "c) Sản phẩm:")
    engine.add_paragraph_body("Học sinh thực hành trực tiếp trên máy tính. GV chọn 1 sản phẩm xuất sắc chiếu lên màn hình lớp để cả lớp cùng góp ý, rút kinh nghiệm.", "d) Tổ chức thực hiện:")

    # IV. MA TRẬN RUBRIC
    engine.add_section_header("IV", "Ma trận Rubric đánh giá năng lực thực hành (4 mức độ)")
    
    headers_rubric = ["Tiêu chí đánh giá", "Mức 1: Chưa đạt", "Mức 2: Đạt", "Mức 3: Khá", "Mức 4: Tốt (Xuất sắc)"]
    rows_rubric = [
        ["1. Kĩ năng tìm kiếm thông tin", "Từ khoá mơ hồ, chỉ tìm từ 1 nguồn mạng xã hội không kiểm chứng.", "Sử dụng được từ khoá cơ bản trên Google, tìm được 1 - 2 trường.", "Kết hợp tìm kiếm Google và AI Chatbot, tìm được 3 trường từ nguồn .edu.vn.", "Sử dụng thành thạo từ khoá nâng cao, khai thác triệt để cổng Sở GD&ĐT, lưu trữ minh chứng khoa học."],
        ["2. Đánh giá chất lượng thông tin", "Không đánh giá hoặc nhầm lẫn giữa tính mới và tính chính xác.", "Chỉ ra được 1 - 2 tiêu chí ở mức độ cảm tính, thiếu số liệu minh chứng.", "Đánh giá đầy đủ 4 tiêu chí (Mới, Chính xác, Đầy đủ, Sử dụng được) có dẫn chứng.", "Phân tích sắc bén 4 tiêu chí, đối chiếu chéo nhiều nguồn, phát hiện bẫy thông tin quảng cáo."],
        ["3. Ra quyết định & Xếp nguyện vọng", "Chọn trường theo cảm xúc, không phù hợp năng lực bản thân.", "Lập được danh sách 3 trường nhưng thứ tự chưa thực sự logic.", "Xếp thứ tự 3 nguyện vọng hợp lí, có tính khả thi dựa trên điểm chuẩn 3 năm.", "Chiến lược 3 nguyện vọng hoàn hảo (Mơ ước - An toàn - Dự phòng), lập luận chặt chẽ."],
        ["4. Báo cáo & Thuyết trình", "Không có sản phẩm trình chiếu hoặc slide sơ sài, sao chép nguyên văn.", "Slide đủ nội dung cơ bản nhưng bố cục rối, chưa trích dẫn nguồn tin.", "Slide đẹp mắt, có bảng so sánh tiêu chí, trích dẫn nguồn tin rõ ràng.", "Slide chuyên nghiệp chuẩn VietTeach, lập luận thuyết phục, phản biện tự tin."]
    ]
    engine.add_comparison_table(headers_rubric, rows_rubric)

    # V. HƯỚNG DẪN GIẢI CHI TIẾT TOÀN BỘ BÀI TẬP SGK / SGV
    engine.add_section_header("V", "Hướng dẫn giải chi tiết toàn bộ câu hỏi & bài tập SGK/SGV")

    # Dạng 1: Trắc nghiệm khách quan
    engine.add_callout_box(
        "DẠNG 1: HỆ THỐNG CÂU HỎI TRẮC NGHIỆM KHÁCH QUAN 4 LỰA CHỌN (KÈM PHÂN TÍCH ĐÁP ÁN)",
        "Câu 1 (Mức độ Nhận biết): Địa chỉ trang web nào sau đây có độ tin cậy và thẩm quyền cao nhất khi tra cứu thông tin tuyển sinh vào lớp 10 của một địa phương?\n"
        "A. facebook.com/reviewtruongthpt\n"
        "B. phutho.edu.vn (Cổng thông tin Sở GD&ĐT tỉnh Phú Thọ)\n"
        "C. tiktok.com/@chontruongcap3\n"
        "D. diendantuyensinh247.com\n"
        "👉 Đáp án: B. Tên miền .edu.vn là tên miền được cấp riêng cho các tổ chức giáo dục chính thống tại Việt Nam, đảm bảo tính thẩm quyền và tính chính xác cao nhất (SGK Trang 13).\n\n"
        "Câu 2 (Mức độ Thông hiểu): Bạn Bình tìm kiếm thông tin về điểm chuẩn của trường THPT X nhưng bài viết bạn đọc lại lấy dữ liệu từ kỳ thi tuyển sinh năm 2012. Thông tin này vi phạm tiêu chí chất lượng nào?\n"
        "A. Tính chính xác.\n"
        "B. Tính mới (tính cập nhật).\n"
        "C. Tính bảo mật.\n"
        "D. Tính thẩm quyền.\n"
        "👉 Đáp án: B. Dữ liệu từ năm 2012 đã lỗi thời hơn 10 năm, không phản ánh hiện trạng cấu trúc đề thi và mức điểm chuẩn của các năm gần đây, vi phạm nghiêm trọng tính mới (SGK Trang 14).\n\n"
        "Câu 3 (Mức độ Vận dụng): Khi sử dụng công cụ hội thoại thông minh (AI Chatbot) để tìm kiếm các trường THPT gần khu vực sinh sống, học sinh cần làm gì để đảm bảo quyết định của mình là đúng đắn?\n"
        "A. Tin tưởng 100% vào danh sách AI trả về và nộp hồ sơ ngay.\n"
        "B. Chỉ sử dụng AI vào ban đêm để có kết quả chính xác hơn.\n"
        "C. Dùng kết quả của AI để định hướng phạm vi, sau đó kiểm tra và đối chiếu lại với website chính thức của Sở GD&ĐT và nhà trường.\n"
        "D. Chia sẻ ngay thông tin AI trả về lên mạng xã hội để nhờ cư dân mạng kiểm tra hộ.\n"
        "👉 Đáp án: C. AI Chatbot là công cụ hỗ trợ khoanh vùng thông tin rất tốt, nhưng có thể bị ảo giác (hallucination) hoặc dữ liệu chưa cập nhật, do đó người dùng thông minh phải luôn kiểm chứng lại với nguồn tin chính thống (SGK Trang 13, SGV Trang 30).\n\n"
        "Câu 4 (Mức độ Vận dụng cao): Bạn Mai có điểm thi thử tương đương 36 điểm. Mai nên sắp xếp 3 nguyện vọng vào các trường có điểm chuẩn trung bình 3 năm gần đây như thế nào để đảm bảo tính khả thi cao nhất?\n"
        "A. NV1: Trường 42 điểm; NV2: Trường 41 điểm; NV3: Trường 40 điểm.\n"
        "B. NV1: Trường 37 điểm; NV2: Trường 35.5 điểm; NV3: Trường 32 điểm.\n"
        "C. NV1: Trường 30 điểm; NV2: Trường 35 điểm; NV3: Trường 40 điểm.\n"
        "D. Cả 3 nguyện vọng đều đăng kí vào một trường 38 điểm.\n"
        "👉 Đáp án: B. Chiến lược chọn nguyện vọng thông minh luôn đi theo bậc thang: NV1 là trường mong ước có điểm chuẩn nhỉnh hơn hoặc sát điểm thi thử (37 điểm); NV2 là trường an toàn vừa sức (35.5 điểm); NV3 là trường dự phòng chắc chắn đỗ (32 điểm)."
    )

    # Dạng 2: Trắc nghiệm Đúng / Sai
    engine.add_callout_box(
        "DẠNG 2: CÂU HỎI TRẮC NGHIỆM ĐÚNG / SAI (CẤU TRÚC 4 Ý THEO ĐỊNH DẠNG MỚI BGDĐT)",
        "Lệnh hỏi: Trong tiết thực hành 'Đánh giá chất lượng thông tin trong giải quyết vấn đề', nhóm của bạn Lan thực hiện tìm kiếm và xử lý thông tin để chọn trường THPT. Mỗi nhận định sau đây là Đúng hay Sai?\n\n"
        "a) Để đánh giá tính mới của thông tin tuyển sinh, học sinh chỉ cần nhìn vào hình ảnh trường học trên trang web xem có nhiều cây xanh hay không.\n"
        "👉 ĐÁP ÁN: SAI. Để đánh giá tính mới, học sinh phải kiểm tra ngày đăng bài viết, năm học áp dụng số liệu, văn bản hướng dẫn tuyển sinh mới nhất (SGK Trang 14).\n\n"
        "b) Công cụ hội thoại thông minh (AI Chatbot) có thể giúp người dùng tương tác bằng ngôn ngữ tự nhiên để nhanh chóng khoanh vùng danh sách các trường THPT gần nơi cư trú.\n"
        "👉 ĐÁP ÁN: ĐÚNG. Đây là ưu điểm nổi bật của AI được nêu rõ trong Hình 3.2 SGK Trang 13.\n\n"
        "c) Việc thiếu thông tin về mức học phí hàng tháng của một trường THPT tư thục sẽ khiến thông tin bị vi phạm tính đầy đủ, có thể dẫn đến việc học sinh không thể theo học sau khi trúng tuyển vì quá tải tài chính gia đình.\n"
        "👉 ĐÁP ÁN: ĐÚNG. Tính đầy đủ đòi hỏi bức tranh toàn cảnh về điểm chuẩn, cơ sở vật chất và chi phí tài chính (SGK Trang 14).\n\n"
        "d) Khi chọn 3 nguyện vọng vào lớp 10, học sinh nên chọn cả 3 trường có điểm chuẩn cao nhất tỉnh để thử thách bản thân mà không cần quan tâm đến tính khả thi của phương án.\n"
        "👉 ĐÁP ÁN: SAI. Quyết định dựa trên thông tin chất lượng phải đảm bảo tính khả thi cao nhất, tránh rủi ro trượt tất cả các nguyện vọng (SGK Trang 14)."
    )

    # Dạng 3: Bài tập SGK & SGV
    engine.add_callout_box(
        "DẠNG 3: BÀI TẬP THỰC HÀNH, LUYỆN TẬP & VẬN DỤNG SGK (KÈM ĐÁP ÁN TÁC GIẢ SGV)",
        "BÀI TẬP 1 - TÌNH HUỐNG MỞ ĐẦU (SGK Trang 12):\n"
        "Đề bài: Để chuẩn bị học tập sau THCS, em cần tìm hiểu thông tin để lựa chọn môi trường học tập và xu hướng nghề nghiệp. Theo em, làm thế nào để tìm kiếm và đánh giá chất lượng thông tin tìm được?\n"
        "👉 GỢI Ý & ĐÁP ÁN CHI TIẾT CỦA TÁC GIẢ (SGV Trang 29):\n"
        "- Cách tìm kiếm: Xác định mục đích rõ ràng; liệt kê các yêu cầu then chốt (điểm chuẩn, tỉ lệ đỗ ĐH, môn thế mạnh, học phí, khoảng cách); phối hợp máy tìm kiếm Google với từ khoá cụ thể, AI Chatbot để khoanh vùng và ưu tiên cổng thông tin Sở GD&ĐT (.edu.vn).\n"
        "- Cách đánh giá chất lượng: Áp dụng nghiêm ngặt bộ 4 tiêu chí cốt lõi:\n"
        "  + Tính mới: Thông tin thuộc năm học gần nhất, không dùng quy chế cũ.\n"
        "  + Tính chính xác: Có dấu mộc hoặc xuất phát từ tên miền chính thống, đối chiếu chéo nhiều nguồn.\n"
        "  + Tính đầy đủ: Đầy đủ các khía cạnh cần thiết, không giấu các khoản phụ phí.\n"
        "  + Tính sử dụng được: Phù hợp trực tiếp với hoàn cảnh và năng lực của bản thân.\n\n"
        "BÀI TẬP 2 - NHIỆM VỤ 1: TÌM KIẾM THEO MỤC ĐÍCH, YÊU CẦU (SGK Trang 12 - 13):\n"
        "Đề bài: Hãy thực hiện tìm kiếm thông tin về các trường THPT tại địa phương em theo 5 yêu cầu hướng dẫn.\n"
        "👉 GỢI Ý & ĐÁP ÁN CHI TIẾT CỦA TÁC GIẢ (SGV Trang 29 - 30):\n"
        "- Bảng tổng hợp mẫu kết quả tìm kiếm (Ví dụ tại khu vực Vĩnh Tường - Phú Thọ theo SGK):\n"
        "  1. THPT Lê Xoay: Trường công lập trọng điểm, điểm chuẩn 3 năm 38 - 40 điểm; thế mạnh môn Toán, Tin học; tỉ lệ đỗ ĐH top đầu trên 95%; cự li 3 km.\n"
        "  2. THPT Nguyễn Viết Xuân: Trường công lập, điểm chuẩn 33 - 35 điểm; phong trào thể thao và ngoại khoá xuất sắc; tỉ lệ đỗ tốt nghiệp 99.5%; cự li 5.5 km.\n"
        "  3. THPT Đội Cấn: Trường công lập, điểm chuẩn 29 - 31 điểm; cơ sở vật chất khang trang; nhiều CLB kĩ năng sống; cự li 4 km.\n"
        "- Nhận xét về độ tin cậy của nguồn tra cứu: Số liệu điểm chuẩn được lấy từ Quyết định phê duyệt của Sở GD&ĐT (phutho.edu.vn) nên có độ tin cậy tuyệt đối.\n\n"
        "BÀI TẬP 3 - NHIỆM VỤ 2: QUYẾT ĐỊNH DỰA TRÊN CHẤT LƯỢNG THÔNG TIN (SGK Trang 14):\n"
        "Đề bài: Đánh giá chất lượng thông tin tìm được và đưa ra danh sách 3 trường theo thứ tự ưu tiên.\n"
        "👉 GỢI Ý & ĐÁP ÁN CHI TIẾT CỦA TÁC GIẢ (SGV Trang 30):\n"
        "- Bảng đánh giá 4 tiêu chí: Đạt chuẩn cả 4 tiêu chí (Tính mới 2023 - 2024; Tính chính xác từ cổng Sở; Tính đầy đủ cả điểm và khoảng cách; Tính sử dụng được cho học sinh khu vực Vĩnh Tường).\n"
        "- Danh sách 3 nguyện vọng đề xuất (dành cho HS có học lực Khá - Giỏi, điểm khảo sát 37 điểm):\n"
        "  + Nguyện vọng 1: THPT Lê Xoay (Trường mục tiêu phấn đấu, môi trường học thuật chất lượng cao).\n"
        "  + Nguyện vọng 2: THPT Nguyễn Viết Xuân (Trường vừa sức, tỉ lệ an toàn cao, khoảng cách hợp lý).\n"
        "  + Nguyện vọng 3: THPT Đội Cấn (Trường dự phòng chắc chắn đỗ, đảm bảo luôn có chỗ học công lập).\n\n"
        "BÀI TẬP 4 - HOẠT ĐỘNG LUYỆN TẬP: TÌM HIỂU MÔN HỌC THPT GDPT 2018 (SGK Trang 14):\n"
        "Đề bài: Tìm kiếm thông tin trên Internet về các môn học ở cấp THPT và đưa ra dự kiến chọn môn mà em thích.\n"
        "👉 GỢI Ý & ĐÁP ÁN CHI TIẾT CỦA TÁC GIẢ (SGV Trang 30):\n"
        "- Cấu trúc chương trình GDPT 2018 cấp THPT:\n"
        "  + Môn học bắt buộc (8 môn/HĐ): Ngữ văn, Toán, Ngoại ngữ 1, Lịch sử, Giáo dục thể chất, Giáo dục quốc phòng và an ninh, Hoạt động trải nghiệm hướng nghiệp, Nội dung giáo dục địa phương.\n"
        "  + Môn học lựa chọn (chọn 4 môn từ 3 nhóm môn):\n"
        "    * Nhóm môn KHXH: Địa lí, Giáo dục kinh tế và pháp luật.\n"
        "    * Nhóm môn KHTN: Vật lí, Hoá học, Sinh học.\n"
        "    * Nhóm môn Công nghệ và Nghệ thuật: Công nghệ, Tin học, Âm nhạc, Mĩ thuật.\n"
        "- Dự kiến chọn môn của học sinh định hướng ngành Công nghệ thông tin / Kỹ thuật:\n"
        "  => Chọn 4 môn: Vật lí, Tin học, Hoá học, Công nghệ (hoặc Địa lí). Lý do: Cung cấp nền tảng tư duy thuật toán, khoa học tự nhiên để xét tuyển các khối A00 (Toán-Lý-Hoá) hoặc A01 (Toán-Lý-Anh).\n\n"
        "BÀI TẬP 5 - HOẠT ĐỘNG VẬN DỤNG: TẠO BÀI TRÌNH CHIẾU CHỌN TRƯỜNG (SGK Trang 14):\n"
        "Đề bài: Tạo bài trình chiếu về chủ đề 'Chọn môi trường học tập sau khi kết thúc cấp THCS' kèm nguồn tin thu thập.\n"
        "👉 GỢI Ý CẤU TRÚC BÀI TRÌNH CHIẾU CHUẨN CỦA TÁC GIẢ (SGV Trang 30):\n"
        "- Slide 1: Trang tiêu đề (Chủ đề, Người thực hiện, Lớp, Giáo viên hướng dẫn).\n"
        "- Slide 2: Mục tiêu cá nhân & Nguyện vọng phát triển nghề nghiệp trong tương lai.\n"
        "- Slide 3: Kế hoạch tìm kiếm thông tin & Các nguồn thẩm quyền đã khai thác (.edu.vn, Cổng Sở GD&ĐT).\n"
        "- Slide 4: Bảng ma trận so sánh 3 trường theo 4 tiêu chí chất lượng thông tin (Mới, Chính xác, Đầy đủ, Sử dụng được).\n"
        "- Slide 5: Danh sách xếp hạng 3 nguyện vọng ưu tiên (Nguyện vọng 1, 2, 3) và kế hoạch ôn tập.\n"
        "- Slide 6: Lời cảm ơn và danh mục tài liệu tham khảo.\n\n"
        "BÀI TẬP 6 - KIẾN THỨC MỞ RỘNG TỪ SGV (SGV Trang 30):\n"
        "Nội dung: Quy chế 3 công khai theo Thông tư số 36/2017/TT-BGDĐT của Bộ GD&ĐT.\n"
        "👉 PHÂN TÍCH SƯ PHẠM CHUYÊN SÂU:\n"
        "- Thông tư 36 quy định mọi cơ sở giáo dục phổ thông bắt buộc phải công khai trên trang web trước mỗi kỳ tuyển sinh 3 nội dung:\n"
        "  1. Cam kết chất lượng giáo dục và chất lượng giáo dục thực tế (tỉ lệ học sinh khá giỏi, tỉ lệ tốt nghiệp, đỗ đại học).\n"
        "  2. Điều kiện đảm bảo chất lượng cơ sở giáo dục (đội ngũ giáo viên, chuẩn phòng học, máy tính thí nghiệm).\n"
        "  3. Thu chi tài chính (các khoản học phí, lệ phí theo đúng quy định nhà nước).\n"
        "- Đây chính là nguồn tài liệu 'vàng' có tính chính xác và tính đầy đủ cao nhất giúp học sinh và phụ huynh kiểm chứng thông tin tuyển sinh."
    )

    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-09")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "bai-03-thuc-hanh-danh-gia-chat-luong-thong-tin.docx")
    engine.save(out_file)
    print(f"Successfully generated DOCX: {out_file}")

if __name__ == "__main__":
    create_lop09_bai03_document()
