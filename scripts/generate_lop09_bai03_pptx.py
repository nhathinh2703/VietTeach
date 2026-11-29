# -*- coding: utf-8 -*-
"""
Script tạo bài giảng trình chiếu PowerPoint 16:9 cho Bài 3: Thực hành: Đánh giá chất lượng thông tin trong giải quyết vấn đề (Tin học 9 KNTT)
Tuân thủ chuẩn nhận diện thương hiệu VietTeach: Emerald Green #0F5132, Amber Gold #D97706.
12 slide hoàn chỉnh theo tiến trình sư phạm GDPT 2018.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_lop09_bai03_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 3",
        lesson_title="THỰC HÀNH: ĐÁNH GIÁ CHẤT LƯỢNG THÔNG TIN",
        topic_title="CHỦ ĐỀ 2: TỔ CHỨC LƯU TRỮ, TÌM KIẾM VÀ TRAO ĐỔI THÔNG TIN",
        grade_name="TIN HỌC 9 (KNTT)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Tìm kiếm được thông tin trên Internet theo mục đích và 5 yêu cầu then chốt phục vụ giải quyết vấn đề chọn trường sau tốt nghiệp THCS.",
            "Vận dụng thành thạo 4 tiêu chí cốt lõi (Tính mới, Tính chính xác, Tính đầy đủ, Tính sử dụng được) để thẩm định chất lượng thông tin.",
            "Biết kết hợp sử dụng máy tìm kiếm (Google), công cụ hội thoại thông minh (AI Chatbot) và thẩm định nguồn tin thẩm quyền (.edu.vn).",
            "Đưa ra quyết định hợp lí: Lập danh sách 3 nguyện vọng ưu tiên (NV1, NV2, NV3) có tính khả thi cao nhất."
        ],
        skills_list=[
            "Rèn luyện kĩ năng đặt từ khoá tìm kiếm chính xác và Prompting AI hiệu quả để khoanh vùng thông tin.",
            "Kĩ năng đối chiếu chéo nhiều nguồn tin độc lập, phát hiện thông tin giả mạo, lỗi thời hoặc quảng cáo câu view.",
            "Kĩ năng xây dựng bài trình chiếu báo cáo chọn trường với cấu trúc logic, bảng biểu so sánh trực quan."
        ],
        qualities_list=[
            "Phát triển tính tự chủ, tinh thần trách nhiệm với tương lai học tập và nghề nghiệp của bản thân.",
            "Hình thành thói quen kiểm chứng thông tin cẩn trọng, trung thực và tuân thủ pháp luật số."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text="Tình huống thực tế: Kết thúc cấp THCS, học sinh đứng trước ngã rẽ quan trọng: chọn trường THPT công lập, tư thục, học nghề hay du học? Thông tin trên Internet tràn ngập, từ các bài viết PR của trường, review trên mạng xã hội đến thông báo chính thức của Sở GD&ĐT.",
        question_text="Làm thế nào để tìm kiếm và đánh giá được chất lượng thông tin giúp em chọn trường THPT đúng đắn nhất?",
        options_list=[
            "A. Chỉ cần tin vào các video review triệu view trên TikTok vì có hình ảnh sinh động.",
            "B. Lựa chọn trường học theo số đông bạn bè trong lớp mà không cần tra cứu thêm.",
            "C. Xác định rõ mục đích, tìm kiếm từ các nguồn thẩm quyền (.edu.vn), dùng 4 tiêu chí để đánh giá và ra quyết định.",
            "D. Nhờ người khác chọn hộ vì thông tin trên Internet quá phức tạp, không thể kiểm chứng."
        ],
        page_num=3
    )

    # 4. Slide Nhiệm vụ 1: Xác định mục đích & 5 yêu cầu tìm kiếm
    engine.add_content_comparison_slide(
        title="NHIỆM VỤ 1: XÁC ĐỊNH MỤC ĐÍCH & 5 YÊU CẦU THÔNG TIN",
        left_title="MỤC ĐÍCH TÌM KIẾM THÔNG TIN",
        left_points=[
            "Mục đích cốt lõi: Tìm kiếm thông tin về các trường THPT tại địa phương để quyết định nguyện vọng đăng kí tuyển sinh lớp 10 phù hợp năng lực và điều kiện gia đình.",
            "Phân luồng sau THCS (Hình 3.1 SGV):",
            "- THPT trong nước: Công lập (truyền thống) hoặc Tư thục.",
            "- Học nghề (Trung cấp nghề kết hợp học văn hoá).",
            "- Du học nước ngoài.",
            "Quy tắc: Mục đích rõ ràng sẽ giúp định hướng chính xác từ khoá tìm kiếm, tránh mất thời gian lan man."
        ],
        right_title="5 YÊU CẦU THÔNG TIN THEN CHỐT (SGK TRANG 12)",
        right_points=[
            "1. Điểm chuẩn & Chỉ tiêu: Thống kê chính xác trong 3 năm gần nhất.",
            "2. Chất lượng giáo dục: Tỉ lệ đỗ tốt nghiệp THPT và trúng tuyển các trường đại học uy tín.",
            "3. Tổ hợp môn thế mạnh: Nhóm môn trường có truyền thống đào tạo (KHTN, KHXH, Ngoại ngữ).",
            "4. Hoạt động ngoại khoá: Các câu lạc bộ học thuật, STEM, thể thao, văn nghệ của nhà trường.",
            "5. Khoảng cách & Giao thông: Cự li từ nhà đến trường, tuyến xe buýt và độ an toàn di chuyển."
        ],
        page_num=4
    )

    # 5. Slide Kĩ thuật tìm kiếm: Google vs AI Chatbot
    engine.add_content_comparison_slide(
        title="KĨ THUẬT TÌM KIẾM ĐA NGUỒN: GOOGLE & AI CHATBOT",
        left_title="MÁY TÌM KIẾM GOOGLE (TỪ KHOÁ CHUẨN)",
        left_points=[
            "Nguyên tắc: Dùng từ khoá cụ thể, chứa tên trường, địa danh và năm học.",
            "Ví dụ SGK Hình 3.1: Từ khoá 'Olympic Tin học 2023 tỉnh Phú Thọ' để tìm thành tích mũi nhọn của trường.",
            "Từ khoá nâng cao:",
            "- 'Điểm chuẩn lớp 10 [Tỉnh] 2021 2022 2023'",
            "- 'Kế hoạch tuyển sinh THPT [Tên Trường] 2024'",
            "Mẹo: Thêm 'filetype:pdf' để tải trực tiếp quyết định chính thức của Sở GD&ĐT."
        ],
        right_title="AI CHATBOT PROMPTING (HÌNH 3.2 SGK)",
        right_points=[
            "Vai trò: Khoanh vùng phạm vi tìm kiếm nhanh chóng bằng ngôn ngữ tự nhiên.",
            "Ví dụ SGK Hình 3.2: 'Hãy cho biết tên các trường THPT gần Vĩnh Tường, Phú Thọ'.",
            "Kết quả AI tổng hợp bảng:",
            "- THPT Lê Xoay (Trường công lập truyền thống).",
            "- THPT Nguyễn Viết Xuân, Đội Cấn, Nguyễn Thị Giang...",
            "LƯU Ý CỐT LÕI: AI có thể bị ảo giác hoặc dữ liệu cũ. Luôn phải đối chiếu lại kết quả của AI với website chính thống!"
        ],
        page_num=5
    )

    # 6. Slide Thẩm định độ tin cậy: Tên miền .edu.vn & Báo cáo 3 công khai
    engine.add_content_comparison_slide(
        title="THẨM ĐỊNH NGUỒN TIN CHÍNH THỐNG: TÊN MIỀN .EDU.VN",
        left_title="NGUỒN THẨM QUYỀN CAO NHẤT (SGK TRANG 13)",
        left_points=[
            "Quy tắc tên miền giáo dục:",
            "- Website Sở GD&ĐT luôn có đuôi .edu.vn (Hình 3.3: phutho.edu.vn, hanoi.edu.vn...).",
            "- Đây là cổng phát ngôn chính thức có tính pháp lý tuyệt đối về chỉ tiêu và điểm chuẩn.",
            "Website chính thức của trường:",
            "- Cung cấp kế hoạch giáo dục, tổ hợp môn tự chọn, danh sách ban giám hiệu và học phí.",
            "Cảnh báo: Tránh các diễn đàn tự phát hoặc fanpage không kiểm chứng mạo danh trường học."
        ],
        right_title="BÁO CÁO 3 CÔNG KHAI (THÔNG TƯ 36/2017/TT-BGDĐT)",
        right_points=[
            "Quy chế bắt buộc đối với mọi trường học:",
            "1. Cam kết chất lượng GD & Chất lượng thực tế:",
            "   Tỉ lệ đỗ tốt nghiệp, giải học sinh giỏi, trúng tuyển ĐH.",
            "2. Điều kiện cơ sở vật chất & Đội ngũ:",
            "   Số lượng giáo viên chuẩn/trên chuẩn, phòng thí nghiệm.",
            "3. Thu chi tài chính:",
            "   Mức học phí công khai, các khoản thu theo quy định.",
            "Giá trị: Nguồn dữ liệu trung thực, đầy đủ và đáng tin cậy nhất để phụ huynh và học sinh đối chiếu."
        ],
        page_num=6
    )

    # 7. Slide Nhiệm vụ 2: Đánh giá chất lượng theo 4 tiêu chí
    engine.add_content_comparison_slide(
        title="NHIỆM VỤ 2: ĐÁNH GIÁ THÔNG TIN THEO 4 TIÊU CHÍ (SGK TR. 14)",
        left_title="TIÊU CHÍ 1 & 2: TÍNH MỚI VÀ CHÍNH XÁC",
        left_points=[
            "1. TÍNH MỚI (TÍNH CẬP NHẬT):",
            "- Kiểm tra ngày xuất bản bài viết hoặc năm học được đề cập.",
            "- Thông tin tuyển sinh phải thuộc năm học hiện tại hoặc chuỗi 3 năm gần nhất.",
            "- Loại bỏ ngay thông tin cũ hơn 3 năm vì điểm chuẩn có thể biến động mạnh.",
            "2. TÍNH CHÍNH XÁC:",
            "- Số liệu phải khớp với thông báo đóng dấu đỏ của Sở GD&ĐT.",
            "- Đối chiếu chéo từ ít nhất 2 nguồn tin độc lập.",
            "- Kiểm chứng các đánh giá tiêu cực hoặc khen ngợi quá đà trên mạng xã hội."
        ],
        right_title="TIÊU CHÍ 3 & 4: TÍNH ĐẦY ĐỦ VÀ SỬ DỤNG ĐƯỢC",
        right_points=[
            "3. TÍNH ĐẦY ĐỦ:",
            "- Cần bức tranh toàn cảnh: Điểm chuẩn, chỉ tiêu, tổ hợp môn, học phí và khoảng cách.",
            "- Thiếu học phí (đối với trường tư) có thể dẫn đến gánh nặng tài chính không kham nổi.",
            "4. TÍNH SỬ DỤNG ĐƯỢC (TÍNH LIÊN QUAN):",
            "- Thông tin phải trực tiếp phục vụ mục tiêu nộp hồ sơ của học sinh.",
            "- Tránh sa đà vào các bài viết câu like giật gân không liên quan đến chất lượng đào tạo.",
            "- Điểm chuẩn trường phải tương thích với học lực thực tế."
        ],
        page_num=7
    )

    # 8. Slide Quyết định tối ưu: Xếp thứ tự 3 nguyện vọng ưu tiên
    engine.add_content_comparison_slide(
        title="CHIẾN LƯỢC SẮP XẾP THỨ TỰ 3 NGUYỆN VỌNG ƯU TIÊN",
        left_title="CHIẾN LƯỢC BẬC THANG AN TOÀN",
        left_points=[
            "NGUYỆN VỌNG 1 (TRƯỜNG MƠ ƯỚC / MỤC TIÊU):",
            "- Điểm chuẩn 3 năm: Bằng hoặc nhỉnh hơn điểm thi thử 0.5 - 1.0 điểm.",
            "- Môi trường học thuật cạnh tranh cao, đúng thế mạnh sở thích.",
            "NGUYỆN VỌNG 2 (TRƯỜNG AN TOÀN / VỪA SỨC):",
            "- Điểm chuẩn 3 năm: Thấp hơn điểm thi thử 1.5 - 2.5 điểm.",
            "- Tỉ lệ đỗ rất cao, đảm bảo chắc chắn có cơ hội trúng tuyển.",
            "NGUYỆN VỌNG 3 (TRƯỜNG DỰ PHÒNG CHẮC CHẮN):",
            "- Điểm chuẩn thấp hơn điểm thi thử từ 3.0 - 5.0 điểm.",
            "- Đảm bảo tuyệt đối không bị trượt cấp 3 công lập."
        ],
        right_title="VÍ DỤ THỰC TẾ (HỌC SINH ĐIỂM THI THỬ: 37 ĐIỂM)",
        right_points=[
            "NV 1: THPT Lê Xoay (Điểm chuẩn TB: 38 điểm)",
            "- Trường điểm huyện Vĩnh Tường, thế mạnh Tin học & Ngoại ngữ.",
            "- Khoảng cách: 3 km (thuận tiện đi xe đạp/xe bus).",
            "NV 2: THPT Nguyễn Viết Xuân (Điểm chuẩn TB: 34 điểm)",
            "- Trường công lập uy tín, cơ sở vật chất khang trang.",
            "- Khoảng cách: 5.5 km. Phương án an toàn cao.",
            "NV 3: THPT Đội Cấn (Điểm chuẩn TB: 30 điểm)",
            "- Dự phòng chắc chắn đỗ, giảm thiểu rủi ro biến động đề thi.",
            "Kết luận: Quyết định logic dựa trên dữ liệu đã qua thẩm định!"
        ],
        page_num=8
    )

    # 9. Slide Luyện tập: Chương trình GDPT 2018 cấp THPT
    engine.add_content_comparison_slide(
        title="HOẠT ĐỘNG LUYỆN TẬP: TÌM HIỂU MÔN HỌC THPT GDPT 2018",
        left_title="CẤU TRÚC CHƯƠNG TRÌNH THPT (SGK TRANG 14)",
        left_points=[
            "8 MÔN HỌC & HOẠT ĐỘNG BẮT BUỘC:",
            "1. Ngữ văn; 2. Toán; 3. Ngoại ngữ 1;",
            "4. Lịch sử; 5. Giáo dục thể chất;",
            "6. Giáo dục quốc phòng và an ninh;",
            "7. Hoạt động trải nghiệm, hướng nghiệp;",
            "8. Nội dung giáo dục địa phương.",
            "MÔN LỰA CHỌN (CHỌN 4 MÔN TỪ 3 NHÓM):",
            "- Nhóm KHTN: Vật lí, Hoá học, Sinh học.",
            "- Nhóm KHXH: Địa lí, Giáo dục kinh tế & pháp luật.",
            "- Nhóm Công nghệ & Nghệ thuật: Tin học, Công nghệ, Âm nhạc, Mĩ thuật."
        ],
        right_title="DỰ KIẾN CHỌN MÔN THEO ĐỊNH HƯỚNG NGHỀ",
        right_points=[
            "Định hướng Khối Công nghệ - Kỹ thuật - IT:",
            "- 4 môn lựa chọn: Vật lí, Tin học, Hoá học, Công nghệ.",
            "- Phù hợp xét tuyển đại học tổ hợp A00, A01.",
            "Định hướng Khối Y - Dược - Sinh học:",
            "- 4 môn lựa chọn: Hoá học, Sinh học, Vật lí, Tin học.",
            "- Phù hợp xét tuyển tổ hợp B00.",
            "Định hướng Khối Xã hội - Truyền thông - Luật:",
            "- 4 môn lựa chọn: Địa lí, KT&PL, Tin học, Âm nhạc.",
            "- Rèn luyện tư duy phản biện và kĩ năng số."
        ],
        page_num=9
    )

    # 10. Slide Vận dụng: Xây dựng bài thuyết trình chọn trường
    engine.add_content_comparison_slide(
        title="HOẠT ĐỘNG VẬN DỤNG: TẠO BÀI TRÌNH CHIẾU CHỌN TRƯỜNG",
        left_title="YÊU CẦU BÀI TRÌNH CHIẾU (SGK TRANG 14)",
        left_points=[
            "Chủ đề: 'Chọn môi trường học tập sau khi kết thúc cấp THCS'.",
            "Cấu trúc logic gồm 5 - 6 slide chuẩn:",
            "- Slide 1: Giới thiệu bản thân & Định hướng nghề nghiệp tương lai.",
            "- Slide 2: Kế hoạch thu thập thông tin và các nguồn thẩm quyền đã khai thác (.edu.vn, cổng Sở).",
            "- Slide 3: Ma trận so sánh 3 trường theo 4 tiêu chí chất lượng thông tin (Mới, Chính xác, Đầy đủ, Phù hợp).",
            "- Slide 4: Bảng điểm chuẩn 3 năm và xếp thứ tự 3 nguyện vọng ưu tiên.",
            "- Slide 5: Kế hoạch ôn thi và thông điệp cá nhân."
        ],
        right_title="TIÊU CHÍ ĐÁNH GIÁ BÀI TRÌNH CHIẾU",
        right_points=[
            "1. Tính chính xác & Pháp lý: Dẫn chứng đường link hoặc văn bản tuyển sinh chính thống của Sở GD&ĐT.",
            "2. Tính logic & Khả thi: Xếp thứ tự nguyện vọng theo bậc thang điểm an toàn, phù hợp năng lực bản thân.",
            "3. Thẩm mỹ & Trực quan: Sử dụng bảng biểu, biểu đồ điểm chuẩn 3 năm thay vì đoạn văn dài dòng.",
            "4. Thuyết trình tự tin: Trình bày mạch lạc, trả lời phản biện của thầy cô và bạn bè về lý do chọn trường."
        ],
        page_num=10
    )

    # 11. Slide SBT / SGK: Toàn bộ bài tập thực hành
    engine.add_sbt_homework_slide(
        sbt_page_info="SGK Trang 12 – 14 & SGV Trang 29 – 30 Tin học 9 KNTT",
        exercise_items=[
            "HĐ Khởi động (Tr. 12): Nêu phương pháp tìm kiếm và đánh giá thông tin chọn trường THPT.",
            "Nhiệm vụ 1a (Tr. 12): Xác định mục đích và 5 yêu cầu thông tin then chốt khi tìm hiểu trường THPT.",
            "Nhiệm vụ 1b (Tr. 13): Sử dụng Google và AI Chatbot để tìm kiếm thông tin theo Hình 3.1, 3.2, 3.3.",
            "Nhiệm vụ 2a (Tr. 14): Đánh giá chất lượng thông tin thu thập được dựa trên 4 tiêu chí cốt lõi.",
            "Nhiệm vụ 2b (Tr. 14): Lập danh sách 3 trường theo thứ tự ưu tiên (NV1, NV2, NV3) kèm lập luận bảo vệ.",
            "Luyện tập (Tr. 14): Tra cứu các môn học GDPT 2018 cấp THPT và lập dự kiến tổ hợp môn lựa chọn.",
            "Vận dụng (Tr. 14): Thiết kế bài trình chiếu PowerPoint báo cáo chọn trường THPT có dẫn chứng nguồn tin."
        ],
        answer_hint_info=[
            "Mọi bài tập đều có đáp án mẫu chi tiết và hướng dẫn của tác giả trên nền tảng VietTeach.",
            "Truy cập website để trải nghiệm 2 bộ mô phỏng trực quan: High School Admission Evaluator & AI Prompting Sandbox.",
            "Làm bài kiểm tra trắc nghiệm 3 định dạng trực tuyến để nhận chứng chỉ thực hành VietTeach."
        ],
        page_num=11
    )

    # 12. Slide Tổng kết & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "Thông tin là cơ sở ra quyết định chọn trường: Cần xác định mục đích rõ ràng và 5 yêu cầu then chốt.",
            "Khai thác đa nguồn thông minh: Kết hợp Google từ khoá chuẩn, AI Chatbot và ưu tiên tên miền thẩm quyền .edu.vn.",
            "Đánh giá nghiêm ngặt theo 4 tiêu chí: Tính mới, Tính chính xác, Tính đầy đủ, Tính sử dụng được.",
            "Chiến lược 3 nguyện vọng bậc thang: Mơ ước (NV1) - An toàn (NV2) - Dự phòng (NV3) đảm bảo tính khả thi cao nhất."
        ],
        self_study_tasks=[
            "Hoàn thiện bài trình chiếu PowerPoint Vận dụng và nộp tệp lên hệ thống học tập.",
            "Cùng bố mẹ thảo luận lại bảng điểm chuẩn 3 trường và chốt tổ hợp môn lựa chọn THPT.",
            "Chuẩn bị bài học tiếp theo: Chủ đề 3 - Bài 4: Một số vấn đề pháp lí về sử dụng dịch vụ Internet (SGK Trang 15)."
        ],
        page_num=12
    )

    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-09")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "bai-03-thuc-hanh-danh-gia-chat-luong-thong-tin.pptx")
    engine.save(out_file)
    print(f"Successfully generated PPTX: {out_file}")

if __name__ == "__main__":
    create_lop09_bai03_presentation()
