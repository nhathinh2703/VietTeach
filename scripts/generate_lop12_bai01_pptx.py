# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint 16:9 chuẩn Bài 1: Làm quen với Trí tuệ nhân tạo (Tin học 12 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ nhận diện thương hiệu VietTeach (Emerald Green & Amber Gold).
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_lop12_bai01_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 1",
        lesson_title="LÀM QUEN VỚI TRÍ TUỆ NHÂN TẠO",
        topic_title="CHỦ ĐỀ 1: MÁY TÍNH VÀ XÃ HỘI TRI THỨC",
        grade_name="TIN HỌC 12 (KNTT)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Trình bày được sơ lược khái niệm Trí tuệ nhân tạo (AI): khả năng máy tính làm công việc trí tuệ con người.",
            "Chỉ ra và giải thích được 5 đặc trưng cơ bản: Học, Suy luận, Nhận thức, Hiểu ngôn ngữ, Giải quyết vấn đề.",
            "Phân biệt được Trí tuệ nhân tạo hẹp (Narrow AI) và Trí tuệ nhân tạo tổng quát (AGI); phân biệt AI với tự động hoá cơ học.",
            "Nêu được ví dụ minh hoạ và phân tích đặc trưng AI trong các ứng dụng điển hình (MYCIN, Asimo, Google Dịch, Face ID, Trợ lí ảo)."
        ],
        skills_list=[
            "Phân tích, nhận diện và đối chiếu được biểu hiện của 5 đặc trưng AI trong các phần mềm ứng dụng thực tế.",
            "Phân biệt rạch ròi giữa hệ thống AI có dữ liệu học tập và thiết bị tự động hoá cơ học đóng ngắt đơn thuần.",
            "Khai thác an toàn, thông minh các công cụ trợ lí ảo và dịch máy để nâng cao hiệu suất học tập."
        ],
        qualities_list=[
            "Phát triển tư duy công nghệ hiện đại, có ý thức chủ động cập nhật tri thức mới trong kỷ nguyên số.",
            "Sử dụng AI có trách nhiệm, liêm chính học thuật và bảo vệ an toàn thông tin cá nhân trên mạng."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text="Huyền thoại Alibaba mở cửa hang châu báu bằng câu thần chú 'Vừng ơi, mở ra!'. Ngày nay, công nghệ máy tính đã có thể nghe hiểu tiếng người và thực hiện nhiều điều kì diệu.",
        question_text="Trong các trường hợp sau đây, trường hợp nào là ứng dụng của Trí tuệ nhân tạo (AI)?",
        options_list=[
            "A. Cơ chế tự ngắt điện khi nước sôi của ấm đun nước gia đình.",
            "B. Máy tìm kiếm Google (Google Search) gợi ý từ khoá và xếp hạng kết quả.",
            "C. Cửa ra vào đóng mở tự động ở siêu thị khi có người bước tới gần.",
            "D. Guồng nước quay để dẫn nước từ dòng suối lên ruộng đồng."
        ],
        page_num=3
    )

    # 4. Slide Khái niệm AI & Dấu mốc lịch sử
    engine.add_content_comparison_slide(
        title="1. KHÁI NIỆM TRÍ TUỆ NHÂN TẠO (AI)",
        left_title="KHÁI NIỆM CỐT LÕI (BRITANNICA)",
        left_points=[
            "Khái niệm: AI là khả năng của máy tính có thể làm những công việc mang tính trí tuệ của con người.",
            "Các công việc trí tuệ: Đọc chữ, hiểu tiếng nói, dịch thuật, lái xe, học hỏi kinh nghiệm và ra quyết định.",
            "Bản chất: Không chỉ thực thi thụ động câu lệnh cố định, AI hướng tới việc mô phỏng quá trình nhận thức thông minh.",
            "Mục tiêu cốt lõi: Hỗ trợ và giải phóng con người khỏi những công việc phức tạp, gia tăng năng suất vượt bậc."
        ],
        right_title="CỘT MỐC LỊCH SỬ KHỞI NGUỒN",
        right_points=[
            "Năm 1950 - Alan Turing: Đề xuất 'Phép thử Turing' (Turing Test) để đánh giá cỗ máy có tư duy tương đương con người hay không.",
            "Năm 1956 - Hội thảo Dartmouth: Nhà khoa học John McCarthy cùng các cộng sự chính thức đặt tên thuật ngữ 'Trí tuệ nhân tạo' (AI).",
            "Sự bùng nổ hiện nay: AI tiến hoá vượt bậc nhờ năng lực tính toán cực lớn của chip GPU và kho dữ liệu khổng lồ (Big Data).",
            "Xu hướng tương lai: Tích hợp sâu vào mọi lĩnh vực từ y tế, giáo dục, giao thông cho đến sáng tạo nội dung số."
        ],
        page_num=4
    )

    # 5. Slide 5 Đặc trưng cốt lõi của AI
    engine.add_content_comparison_slide(
        title="5 ĐẶC TRƯNG TRÍ TUỆ CỐT LÕI CỦA AI",
        left_title="HỌC, SUY LUẬN & NHẬN THỨC",
        left_points=[
            "1. Khả năng Học (Learning): Thu thập dữ liệu từ quá khứ để tự điều chỉnh thuật toán, nâng cao độ chuẩn xác (hệ thống gợi ý TikTok/YouTube).",
            "2. Khả năng Suy luận (Reasoning): Vận dụng quy tắc logic và kho tri thức để đưa ra kết luận hoặc quyết định hợp lí (hệ chẩn đoán bệnh y tế).",
            "3. Khả năng Nhận thức (Perception): Thu nhận và giải mã thông tin môi trường qua cảm biến như camera, radar, micro (xe tự lái nhận diện biển báo)."
        ],
        right_title="HIỂU NGÔN NGỮ & GIẢI QUYẾT VẤN ĐỀ",
        right_points=[
            "4. Khả năng Hiểu ngôn ngữ (Language): Phân tích ngữ pháp, ngữ nghĩa, ngữ cảnh câu từ của con người (Google Translate, chatbot trả lời câu hỏi).",
            "5. Khả năng Giải quyết vấn đề (Problem solving): Tìm giải pháp tối ưu trong các tình huống phức tạp (AlphaGo tính toán đánh bại kiện tướng cờ vây).",
            "Kết luận SGK: Mọi ứng dụng AI đều cần sự kết hợp ở các mức độ khác nhau của một hoặc nhiều đặc trưng trí tuệ trên."
        ],
        page_num=5
    )

    # 6. Slide Phân loại AI: Narrow AI vs General AI (AGI)
    engine.add_content_comparison_slide(
        title="PHÂN LOẠI CẤP ĐỘ PHÁT TRIỂN CỦA TRÍ TUỆ NHÂN TẠO",
        left_title="TRÍ TUỆ NHÂN TẠO HẸP (NARROW AI / WEAK AI)",
        left_points=[
            "Định nghĩa: Được xây dựng và huấn luyện chuyên sâu để thực hiện một nhiệm vụ cụ thể duy nhất.",
            "Đặc điểm: Cực kì xuất sắc trong phạm vi hẹp nhưng không thể tự chuyển giao tri thức sang tác vụ khác.",
            "Ví dụ: Phần mềm đánh cờ siêu đẳng không thể tự đi làm thơ, lái xe hay chẩn đoán bệnh tật.",
            "Thực tế: Toàn bộ các hệ thống AI đang ứng dụng trên thế giới hiện nay đều thuộc phạm trù Narrow AI."
        ],
        right_title="TRÍ TUỆ NHÂN TẠO TỔNG QUÁT (GENERAL AI / AGI)",
        right_points=[
            "Định nghĩa: Cỗ máy có trí tuệ toàn diện như con người, có thể tự học, suy nghĩ, thích nghi với mọi bài toán mới.",
            "Khả năng: Đa năng, có thể vừa nghiên cứu khoa học, vừa sáng tác nghệ thuật và giao tiếp cảm xúc xã hội.",
            "Thực tế: Hiện vẫn là mục tiêu nghiên cứu dài hạn của nhân loại, chưa có cỗ máy nào đạt được đẳng cấp AGI.",
            "Triển vọng: Đòi hỏi sự bứt phá cách mạng về kiến trúc điện toán và khoa học thần kinh nhận thức."
        ],
        page_num=6
    )

    # 7. Slide Phân biệt AI với Tự động hoá cơ học
    engine.add_content_comparison_slide(
        title="PHÂN BIỆT BẢN CHẤT: AI VÀ TỰ ĐỘNG HOÁ CƠ HỌC",
        left_title="TỰ ĐỘNG HOÁ CỔ ĐIỂN (KHÔNG PHẢI AI)",
        left_points=[
            "Nguyên lí: Hoạt động dựa trên quy luật cơ học thuần tuý hoặc mạch điện tử có ngưỡng kích hoạt cố định.",
            "Ấm nước sôi: Rơ-le nhiệt (thanh lưỡng kim) cong lại khi nước sôi để ngắt điện cơ học - không có dữ liệu hay tư duy.",
            "Cửa siêu thị: Cảm biến quang/hồng ngoại mở cửa khi có vật chắn tia sáng - không phân biệt ai đi qua, không thể học hỏi.",
            "Guồng nước: Vận hành hoàn toàn nhờ động lực dòng chảy của nước làm quay bánh xe dẫn nước."
        ],
        right_title="HỆ THỐNG TRÍ TUỆ NHÂN TẠO (AI)",
        right_points=[
            "Dữ liệu & Học tập: Liên tục thu nạp dữ liệu mới để tự huấn luyện mô hình, cải thiện chất lượng theo thời gian.",
            "Thích nghi linh hoạt: Xử lí được tình huống mới lạ chưa từng gặp trong quá khứ nhờ nhận diện mẫu và xác suất.",
            "Google Search: Sử dụng Machine Learning và NLP để thấu hiểu ý định tìm kiếm thực sự của người dùng.",
            "Cửa thông minh: Chỉ khi tích hợp camera quét khuôn mặt Face ID nhận diện chủ nhân thì phần đó mới là AI."
        ],
        page_num=7
    )

    # 8. Slide Ứng dụng lịch sử: MYCIN & Robot Asimo
    engine.add_content_comparison_slide(
        title="2. ỨNG DỤNG LỊCH SỬ TIÊU BIỂU CỦA TRÍ TUỆ NHÂN TẠO",
        left_title="HỆ CHUYÊN GIA MYCIN (STANFORD - 1972)",
        left_points=[
            "Hoàn cảnh: Một trong những hệ chuyên gia y tế ứng dụng thành công đầu tiên trong lịch sử tin học.",
            "Cơ chế: Tích hợp hơn 600 luật suy diễn chuyên gia để chẩn đoán vi khuẩn gây nhiễm trùng máu nặng.",
            "Chức năng: Khuyến nghị phác đồ kháng sinh và liều lượng tối ưu căn cứ vào thể trạng bệnh nhân.",
            "Đặc trưng AI: Thể hiện xuất sắc năng lực Suy luận logic chuyên sâu và Giải quyết vấn đề y khoa."
        ],
        right_title="ROBOT THÔNG MINH ASIMO (HONDA - 1986)",
        right_points=[
            "Đột phá: Robot dạng người tiên phong có khả năng di chuyển linh hoạt bằng hai chân như con người.",
            "Tính năng: Tự giữ thăng bằng, leo cầu thang, nhận diện giọng nói, nhận biết cử chỉ và khuôn mặt.",
            "Hậu duệ hiện đại: Mở đường cho robot Atlas (Boston Dynamics nhào lộn) và Optimus (Tesla làm việc nhà xưởng).",
            "Đặc trưng AI: Thể hiện khả năng Nhận thức môi trường không gian và Giải quyết bài toán vận động."
        ],
        page_num=8
    )

    # 9. Slide Ứng dụng hiện đại: Google Dịch, Face ID, OCR, Trợ lí ảo
    engine.add_content_comparison_slide(
        title="ỨNG DỤNG AI ĐƯƠNG ĐẠI TRONG ĐỜI SỐNG HẰNG NGÀY",
        left_title="GOOGLE DỊCH, FACE ID VÀ NHẬN DẠNG CHỮ VIẾT (OCR)",
        left_points=[
            "Google Dịch: Hỗ trợ hơn 100 ngôn ngữ, dùng mạng nơ-ron sâu để hiểu toàn bộ ngữ cảnh câu văn thay vì dịch thô.",
            "Face ID: Camera 3D TrueDepth chiếu hàng chục ngàn tia hồng ngoại; AI tự học sự thay đổi (đeo kính, trang điểm, già đi).",
            "Nhận dạng chữ viết tay (OCR): Quét và chuyển đổi các nét chữ viết tay phức tạp thành văn bản số hoá chính xác."
        ],
        right_title="TRỢ LÍ ẢO THÔNG MINH (SIRI, ALEXA, GOOGLE)",
        right_points=[
            "Nhận dạng tiếng nói (Speech-to-Text): Nghe hiểu chính xác khẩu lệnh con người trong môi trường có tiếng ồn.",
            "Hiểu ngôn ngữ tự nhiên (NLP): Hiểu câu thoại tự nhiên ('Hôm nay trời có mưa không?') mà không cần câu lệnh cứng.",
            "Hành động phối hợp: Tự động điều khiển nhà thông minh, đặt báo thức, gọi điện thoại và dẫn đường theo yêu cầu."
        ],
        page_num=9
    )

    # 10. Slide Luyện tập: Phân tích 5 năng lực của Dịch máy & Trợ lí ảo
    engine.add_content_comparison_slide(
        title="3. HOẠT ĐỘNG LUYỆN TẬP: PHÂN TÍCH NĂNG LỰC TRÍ TUỆ",
        left_title="5 NĂNG LỰC Ở PHẦN MỀM DỊCH MÁY",
        left_points=[
            "Học: Tự động học từ hàng triệu cặp văn bản song ngữ trên mạng Internet.",
            "Suy luận: Xác định mối quan hệ ngữ pháp và ngữ cảnh để chọn từ tương đương chuẩn xác.",
            "Nhận thức: Quét hình ảnh văn bản qua camera, nhận diện chữ viết hoặc tệp âm thanh.",
            "Hiểu ngôn ngữ: Phân tích cú pháp, thành ngữ và sắc thái biểu cảm phong phú.",
            "Giải quyết vấn đề: Xử lí trơn tru các cấu trúc câu phức và từ vựng đa nghĩa khó."
        ],
        right_title="5 NĂNG LỰC Ở TRỢ LÍ ẢO THÔNG MINH",
        right_points=[
            "Học: Học hỏi thói quen sinh hoạt, sở thích và lịch sử tìm kiếm của chủ nhân.",
            "Suy luận: Đoán đúng ý định thực tế từ các câu khẩu lệnh ngắn gọn, không hoàn chỉnh.",
            "Nhận thức: Cảm nhận âm thanh, lọc nhiễu môi trường và định danh giọng nói người dùng.",
            "Hiểu ngôn ngữ: Trò chuyện tự nhiên bằng ngôn ngữ đời thường, đa ngôn ngữ linh hoạt.",
            "Giải quyết vấn đề: Tự động kết nối ứng dụng (bản đồ, thời tiết, điện gia dụng) để thực thi."
        ],
        page_num=10
    )

    # 11. Slide Hướng dẫn bài tập về nhà
    engine.add_sbt_homework_slide(
        sbt_page_info="SGK Tin học 12 (Trang 5 – 8) & Hướng dẫn Tác giả SGV (Trang 21 – 25)",
        exercise_items=[
            "Khởi động (SGK Trang 5): Phân tích tại sao ấm nước, cửa siêu thị không phải là AI mà Google Search là AI.",
            "Câu hỏi 1 & 2 (SGK Trang 7): Kể tên 5 đặc trưng cơ bản của AI và giải thích tại sao dịch máy là ứng dụng AI.",
            "Câu hỏi 1 & 2 (SGK Trang 8): Phân tích đặc trưng AI trong Face ID; Phân biệt Narrow AI và AGI.",
            "Luyện tập (SGK Trang 8): Hoàn thành bảng phân tích 5 năng lực trí tuệ của Dịch máy và Trợ lí ảo.",
            "Vận dụng (SGK Trang 8): Dùng từ khoá tìm hiểu các trợ lí ảo Siri, Alexa; giải thích vì sao chúng là ứng dụng AI.",
            "Mở rộng chuyên sâu (SGV Trang 24): Tìm hiểu 4 quan điểm tiếp cận AI của Russell & Norvig và Phép thử Turing 1950."
        ],
        answer_hint_info=[
            "Lời giải chi tiết toàn bộ câu hỏi SGK/SGV được biên soạn đầy đủ trong Kế hoạch bài dạy Word CV 5512.",
            "Truy cập nền tảng Web VietTeach để trải nghiệm Phòng thực hành ảo AI Digit Recognition và Phép thử Turing.",
            "Dự án thực tế: Khảo sát một trợ lí ảo trên điện thoại của em và viết báo cáo trải nghiệm ngắn."
        ],
        page_num=11
    )

    # 12. Slide Tổng kết
    engine.add_summary_slide(
        key_points=[
            "AI là khả năng máy tính làm các công việc mang tính trí tuệ con người (đọc chữ, hiểu tiếng nói, dịch thuật, ra quyết định...).",
            "5 đặc trưng cốt lõi của AI: Khả năng Học, Suy luận, Nhận thức, Hiểu ngôn ngữ và Giải quyết vấn đề.",
            "Toàn bộ AI ứng dụng hiện nay đều là Narrow AI (AI hẹp); AGI (AI tổng quát) vẫn là khát vọng nghiên cứu tương lai.",
            "Hệ thống AI khác biệt căn bản với tự động hoá cơ học nhờ khả năng học từ dữ liệu, nhận thức và thích nghi linh hoạt."
        ],
        self_study_tasks=[
            "Ghi nhớ vững vàng 5 đặc trưng cốt lõi của AI và phân biệt được với tự động hoá cơ học.",
            "Hoàn thành các câu hỏi trong mục Luyện tập và Vận dụng SGK trang 8 vào vở ghi.",
            "Chuẩn bị bài học tiếp theo: Bài 2: Trí tuệ nhân tạo trong khoa học và đời sống."
        ],
        page_num=12
    )

    # Lưu bài trình chiếu
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-12")
    os.makedirs(output_dir, exist_ok=True)
    pptx_file = os.path.join(output_dir, "bai-01-lam-quen-voi-tri-tue-nhan-tao.pptx")
    
    engine.save(pptx_file)
    print(f"[OK] Đã tạo thành công Bài giảng PPTX tại: {pptx_file}")

if __name__ == "__main__":
    create_lop12_bai01_presentation()
