# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint 16:9 chuẩn Bài 2: Trí tuệ nhân tạo trong khoa học và đời sống (Tin học 12 KNTT)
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

def create_lop12_bai02_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 2",
        lesson_title="TRÍ TUỆ NHÂN TẠO TRONG KHOA HỌC VÀ ĐỜI SỐNG",
        topic_title="CHỦ ĐỀ 1: MÁY TÍNH VÀ XÃ HỘI TRI THỨC",
        grade_name="TIN HỌC 12 (KNTT)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Chỉ ra được các lĩnh vực KHCN và đời sống phát triển mạnh mẽ nhờ AI: Y tế, Giao thông, Sản xuất, Tài chính, Giáo dục.",
            "Nêu và phân tích được ví dụ để thấy hệ thống AI có tri thức, có khả năng suy luận và học hỏi (minh hoạ qua ChatGPT).",
            "Nắm bắt sâu sắc 4 nguy cơ cảnh báo: Thất nghiệp, Xâm phạm riêng tư, 'Hộp đen' thiếu minh bạch, Rủi ro an ninh.",
            "Hiểu rõ yêu cầu đạo đức và pháp lí: Tuyệt đối ngăn cấm việc giao toàn quyền quyết định cho AI điều khiển vũ khí sát thương."
        ],
        skills_list=[
            "Đánh giá và phân biệt được giữa tuyên bố quảng cáo phóng đại và năng lực thực tế của các ứng dụng AI.",
            "Phân tích cơ chế hoạt động 'thông minh' của các hệ thống ứng dụng dữ liệu lớn (như bản đồ số Google Maps).",
            "Khai thác an toàn các công cụ AI tạo sinh hỗ trợ học tập, nghiên cứu và giải quyết bài toán thực tế."
        ],
        qualities_list=[
            "Hình thành tư duy phản biện công nghệ, chủ động cập nhật các tiến bộ khoa học mới trong kỷ nguyên số.",
            "Có ý thức trách nhiệm đạo đức cao, tôn trọng quyền riêng tư dữ liệu và ủng hộ phát triển AI nhân văn vì con người."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text="Trong các cuộc hội thảo và diễn đàn quốc tế về công nghệ tương lai, các chuyên gia thường chia làm hai luồng quan điểm đối lập sâu sắc:",
        question_text="Em ủng hộ quan điểm nào trong hai quan điểm dưới đây? Vì sao?",
        options_list=[
            "Quan điểm 1: Trong tương lai, AI sẽ thông minh hơn nhiều và thay thế hoàn toàn con người trong mọi công việc.",
            "Quan điểm 2: AI có thể làm được rất nhiều việc phức tạp nhưng không bao giờ có thể thay thế hoàn toàn con người.",
            "Góc nhìn tác giả SGV: Điểm cân bằng tối ưu là AI đóng vai trò 'trí tuệ tăng cường' đồng hành và hỗ trợ con người.",
            "Thảo luận: Máy móc có thể làm thơ, chẩn đoán bệnh tật nhưng có thể có cảm xúc, lòng trắc ẩn và ý thức như con người?"
        ],
        page_num=3
    )

    # 4. Slide AI trong Hệ chuyên gia & Y học
    engine.add_content_comparison_slide(
        title="1. AI TRONG HỆ CHUYÊN GIA & Y HỌC ĐỜI SỐNG",
        left_title="HỆ CHUYÊN GIA THẾ HỆ MỚI",
        left_points=[
            "Tiến hoá từ luật tĩnh: Trước đây chỉ suy diễn trên các tập luật cố định do chuyên gia con người nạp vào.",
            "Tự học từ dữ liệu lớn (Machine Learning): Tự động khai phá các mối liên hệ ngầm trong dữ liệu để tạo ra luật mới.",
            "Phạm vi ứng dụng: Hệ thống tư vấn pháp lí, phân tích hồ sơ tín dụng, thẩm định rủi ro kinh doanh.",
            "Ý nghĩa: Giải quyết các bài toán chuyên môn sâu ở cấp độ tương đương hoặc vượt trội chuyên gia đầu ngành."
        ],
        right_title="Y HỌC & CHĂM SÓC SỨC KHOẺ",
        right_points=[
            "Cải thiện chẩn đoán hình ảnh: AI phân tích ảnh X-quang, MRI, cắt lớp CT phát hiện sớm khối u vi mô.",
            "IBM Watson for Oncology: Tích hợp hàng triệu hồ sơ bệnh án để gợi ý phác đồ điều trị ung thư tối ưu.",
            "Phát triển dược phẩm: Rút ngắn thời gian mô phỏng cấu trúc protein và tìm kiếm phân tử thuốc mới từ nhiều năm xuống vài tuần.",
            "Phẫu thuật tự động hoá: Robot phẫu thuật hỗ trợ bác sĩ với độ chuẩn xác tính bằng milimet."
        ],
        page_num=4
    )

    # 5. Slide AI trong Giao thông, Sản xuất & Nông nghiệp
    engine.add_content_comparison_slide(
        title="AI TRONG GIAO THÔNG VẬN TẢI & SẢN XUẤT",
        left_title="GIAO THÔNG VẬN TẢI THÔNG MINH",
        left_points=[
            "Phương tiện tự hành: Xe tự lái (Tesla, Waymo) xử lí tín hiệu camera, LiDAR thời gian thực để di chuyển an toàn.",
            "Điều phối thông minh: Hệ thống đèn tín hiệu giao thông tự động điều chỉnh chu kì theo mật độ lưu lượng xe.",
            "Định tuyến thời gian thực: Google Maps phân tích dữ liệu lớn GPS để chỉ đường tránh ùn tắc và tai nạn.",
            "Hàng không & Hàng hải: Máy bay không người lái (UAV) giao hàng, tàu hàng tự động tối ưu hải trình tiết kiệm nhiên liệu."
        ],
        right_title="SẢN XUẤT CÔNG NGHIỆP & NÔNG NGHIỆP",
        right_points=[
            "Công nghiệp tự động: Dây chuyền robot tích hợp thị giác máy tính lắp ráp vi mạch và kiểm tra lỗi KCS chuẩn xác.",
            "Nông nghiệp thông minh: Cảm biến AIoT theo dõi độ ẩm đất, dinh dưỡng cây trồng và dự báo mùa vụ thu hoạch tối ưu.",
            "Bảo vệ thực vật: Drone trang bị camera AI nhận diện sâu bệnh và chỉ phun thuốc chính xác vào vùng bị hại.",
            "Chuỗi cung ứng bền vững: Tối ưu hoá tồn kho, giảm hao phí năng lượng và phát thải carbon trong sản xuất."
        ],
        page_num=5
    )

    # 6. Slide AI trong Tài chính, Giáo dục & Nghệ thuật
    engine.add_content_comparison_slide(
        title="AI TRONG TÀI CHÍNH, GIÁO DỤC & SÁNG TẠO SỐ",
        left_title="TÀI CHÍNH, NGÂN HÀNG & AN NINH",
        left_points=[
            "Phát hiện gian lận (Fraud Detection): Phân tích hàng triệu giao dịch thẻ tín dụng tức thì để khoá giao dịch bất thường.",
            "Tự động hoá xử lí chứng từ: Đọc và đối chiếu hoá đơn, chứng từ kế toán tự động với độ chính xác cao.",
            "Trợ lí tài chính cá nhân: Chatbot tư vấn quản lí chi tiêu, danh mục đầu tư phù hợp với từng khách hàng.",
            "Bảo mật mạng: Giám sát lưu lượng dữ liệu 24/7, phát hiện sớm các cuộc tấn công mã độc tống tiền (Ransomware)."
        ],
        right_title="GIÁO DỤC CÁ NHÂN HOÁ & NGHỆ THUẬT",
        right_points=[
            "Học tập thích ứng (Adaptive Learning): Nền tảng phân tích tốc độ tiếp thu của học sinh để điều chỉnh độ khó bài tập.",
            "Trợ lí học tập ảo: Giải đáp thắc mắc bài tập 24/7, chấm điểm và chỉ ra lỗi sai chi tiết trong bài luận.",
            "AI tạo sinh (Generative AI): Tạo tranh ảnh số (Midjourney, DALL-E), soạn nhạc, làm thơ và viết kịch bản.",
            "Ghi nhớ SGK: AI đã thâm nhập sâu rộng và trở thành một phần không thể thiếu của cuộc sống hiện đại."
        ],
        page_num=6
    )

    # 7. Slide Khả năng của AI thế hệ mới (ChatGPT)
    engine.add_content_comparison_slide(
        title="2. KHẢ NĂNG CỦA AI THẾ HỆ MỚI: MÔ HÌNH CHATGPT",
        left_title="TRI THỨC RỘNG & SUY LUẬN LOGIC",
        left_points=[
            "Có tri thức (Knowledge): Huấn luyện trên hàng trăm tỉ từ ngữ thuộc mọi lĩnh vực tri thức của nhân loại.",
            "Có khả năng suy luận (Reasoning): Hiểu sâu sắc câu hỏi ngữ cảnh, phân tích tổng hợp thông tin đa nguồn.",
            "Sửa lỗi lập trình (Hình 2.2 SGK): Phát hiện chuẩn xác lỗi gán 'if n = 0' thành 'if n == 0' và ép kiểu int(input()).",
            "Linh hoạt theo ngữ cảnh: Không trả lời theo mẫu cứng nhắc mà linh hoạt điều chỉnh lời thoại theo yêu cầu người dùng."
        ],
        right_title="KHẢ NĂNG HỌC & ĐỘT PHÁ TẠO SINH",
        right_points=[
            "Có khả năng học (Learning): Học tăng cường từ phản hồi của con người (RLHF), thích nghi với chuỗi hội thoại dài.",
            "Đa ngôn ngữ: Hiểu và sinh văn bản trôi chảy bằng tiếng Việt, tiếng Anh và hàng chục thứ tiếng khác nhau.",
            "Đột phá năm 2022: Minh chứng cho bước chuyển từ AI phân tích thụ động sang AI tạo sinh (Generative AI).",
            "Thực tế: Vẫn thuộc phạm trù Narrow AI, cần được sử dụng như một trợ thủ đắc lực hỗ trợ con người làm việc sáng tạo."
        ],
        page_num=7
    )

    # 8. Slide 4 Nguy cơ cảnh báo lớn của AI
    engine.add_content_comparison_slide(
        title="BỐN NGUY CƠ LỚN CỦA TRÍ TUỆ NHÂN TẠO CẦN CẢNH BÁO",
        left_title="ÁP LỰC VIỆC LÀM & QUYỀN RIÊNG TƯ",
        left_points=[
            "1. Áp lực thất nghiệp: AI tự động hoá nhiều nghề nghiệp từ lao động thủ công đến trí óc (dịch thuật, thiết kế đồ hoạ, lập trình viên cơ bản).",
            "Gia tăng bất bình đẳng: Phân hoá giàu nghèo sâu sắc giữa nhóm làm chủ công nghệ AI và người lao động bị mất việc.",
            "2. Xâm phạm quyền riêng tư: AI đòi hỏi thu thập lượng dữ liệu cá nhân khổng lồ, dẫn tới nguy cơ lộ lọt bí mật đời tư.",
            "Lạm dụng dữ liệu: Thu thập trái phép định vị, thói quen sinh hoạt và hình ảnh khuôn mặt để thao túng người dùng."
        ],
        right_title="'HỘP ĐEN' MINH BẠCH & AN NINH AN TOÀN",
        right_points=[
            "3. Thiếu tính minh bạch ('Hộp đen' - Black box): Mạng nơ-ron sâu rất phức tạp, con người không thể giải thích cặn kẽ tại sao AI đưa ra quyết định đó.",
            "Khó quy trách nhiệm: Khi AI đưa ra kết luận sai lệch, rất khó xác định trách nhiệm pháp lí thuộc về ai.",
            "4. Rủi ro an ninh, an toàn: Nguy cơ bị hacker tấn công đầu độc tập dữ liệu (Adversarial Attacks) dẫn đến quyết định sai lầm thảm khốc.",
            "Hậu quả thực tế: Chẩn đoán sai bệnh trong y tế, xe tự hành nhận diện nhầm biển báo gây tai nạn liên hoàn."
        ],
        page_num=8
    )

    # 9. Slide Đạo đức AI & Khung pháp lí
    engine.add_content_comparison_slide(
        title="ĐẠO ĐỨC TRÍ TUỆ NHÂN TẠO & KHUNG PHÁP LÍ",
        left_title="VẤN ĐỀ VŨ KHÍ TỰ SÁT THƯƠNG (LAWS)",
        left_points=[
            "Cảnh báo nghiêm trọng: Tuyệt đối ngăn cấm giao toàn quyền quyết định cho AI điều khiển vũ khí sát thương tự hành.",
            "Nguy cơ bắn nhầm: Chiến trường hỗn loạn khiến AI dễ nhầm lẫn dân thường với mục tiêu quân sự đối kháng.",
            "Chiếm quyền điều khiển: Vũ khí AI có thể bị tấn công mạng, quay sang tấn công các mục tiêu dân sự ngoài ý muốn.",
            "Vi phạm quyền sống: Để cỗ máy vô cảm quyết định sự sinh tử của con người là sự suy đồi nhân tính và vi phạm luật nhân đạo quốc tế."
        ],
        right_title="GIẢI PHÁP QUẢN TRỊ AI AN TOÀN & CÓ TRÁCH NHIỆM",
        right_points=[
            "Chính phủ: Ban hành luật pháp quản trị dữ liệu, quy định kiểm định an toàn nghiêm ngặt trước khi triển khai AI.",
            "Doanh nghiệp công nghệ: Minh bạch hoá thuật toán, xây dựng AI có trách nhiệm và tôn trọng quyền riêng tư.",
            "Nhà trường & Xã hội: Trang bị năng lực số cho công dân, giáo dục đạo đức học thuật không lạm dụng AI.",
            "Mục tiêu cốt lõi: Đảm bảo AI phục vụ sự tiến bộ, nâng cao chất lượng cuộc sống và lợi ích chung của toàn nhân loại."
        ],
        page_num=9
    )

    # 10. Slide Hoạt động Luyện tập
    engine.add_content_comparison_slide(
        title="3. HOẠT ĐỘNG LUYỆN TẬP (SGK TRANG 13)",
        left_title="BÀI 1: ỨNG DỤNG AI SỬ DỤNG HÌNH ẢNH TƯƠNG TÁC",
        left_points=[
            "1. Face ID (Apple): Camera TrueDepth chiếu 30.000 điểm hồng ngoại quét 3D khuôn mặt để mở khoá điện thoại.",
            "2. Google Lens: Quét camera nhận diện đồ vật, hoa lá, quét mã QR và dịch văn bản trực tiếp trên ảnh chụp.",
            "3. Thị giác xe tự lái (Tesla Autopilot): Mạng nơ-ron nhận diện thời gian thực làn đường, người đi bộ, đèn đỏ.",
            "4. Y tế: Phân tích ảnh chụp X-quang, MRI để phát hiện dấu hiệu bệnh lí sớm hơn mắt người."
        ],
        right_title="BÀI 2: VÌ SAO CẤM AI ĐIỀU KHIỂN VŨ KHÍ SÁT THƯƠNG?",
        right_points=[
            "Lí do 1 (Sai lầm): Dễ nhận diện nhầm thường dân với mục tiêu trong môi trường khói lửa phức tạp.",
            "Lí do 2 (Tấn công mạng): Nguy cơ bị hacker đầu độc dữ liệu hoặc chiếm quyền kiểm soát vũ khí huỷ diệt.",
            "Lí do 3 (Chạy đua vũ trang): Vũ khí tự động giá rẻ kích động các cuộc xung đột chiến tranh leo thang.",
            "Lí do 4 (Đạo đức): Sinh mệnh con người là tối thượng, máy móc không được phép phán quyết mạng sống con người."
        ],
        page_num=10
    )

    # 11. Slide Hướng dẫn bài tập về nhà
    engine.add_sbt_homework_slide(
        sbt_page_info="SGK Tin học 12 (Trang 9 – 13) & Hướng dẫn Tác giả SGV (Trang 26 – 32)",
        exercise_items=[
            "Khởi động (SGK Trang 9): Tranh biện 2 quan điểm: AI thay thế hoàn toàn vs AI hỗ trợ con người.",
            "Hoạt động 1 (SGK Trang 9): Kể tên 3 lĩnh vực thay đổi lớn nhờ AI (Logistics, An ninh mạng, Năng lượng).",
            "Củng cố Mục 1 (SGK Trang 10): Phân tích thành tựu đột phá của AI trong Y học, Giao thông và Ngân hàng.",
            "Hoạt động 2 (SGK Trang 11): Trình bày suy nghĩ về tương lai của AI hướng tới AGI và đạo đức công nghệ.",
            "Củng cố 1 & 2 Mục 2 (SGK Trang 13): Nêu ví dụ AI hiểu tiếng người (Siri, Chatbot); Phân tích 4 nguy cơ cảnh báo.",
            "Luyện tập 1 & 2 (SGK Trang 13): Kể tên ứng dụng AI dùng hình ảnh; Giải thích vì sao cấm vũ khí sát thương tự hành.",
            "Vận dụng (SGK Trang 13): Phân tích 5 biểu hiện 'thông minh' của ứng dụng tìm đường Google Maps."
        ],
        answer_hint_info=[
            "Xem toàn bộ 9 đáp án tác giả chi tiết trong tài liệu Kế hoạch bài dạy Word CV 5512.",
            "Truy cập nền tảng Web VietTeach để trải nghiệm Sandbox Chatbot AI sửa lỗi code và Bản đồ Google Maps ảo.",
            "Nhiệm vụ thực hành: Cùng gia đình dùng Google Maps tìm đường đi học và quan sát chỉ dẫn tránh kẹt xe thời gian thực."
        ],
        page_num=11
    )

    # 12. Slide Tổng kết
    engine.add_summary_slide(
        key_points=[
            "AI đã và đang tạo ra những bước nhảy vọt cách mạng trong Y học, Giao thông, Sản xuất, Tài chính, Giáo dục và Nghệ thuật.",
            "ChatGPT là minh chứng cho hệ thống AI có tri thức sâu rộng, có khả năng suy luận logic và khả năng học hỏi thích ứng.",
            "Sự phát triển của AI kéo theo 4 nguy cơ lớn: Áp lực thất nghiệp, Xâm phạm riêng tư, Vấn đề 'hộp đen' và Rủi ro an ninh mạng.",
            "Phát triển AI phải đi đôi với đạo đức và khung pháp lí: Cấm vũ khí sát thương tự hành, phát triển AI an toàn vì con người."
        ],
        self_study_tasks=[
            "Ghi nhớ các thành tựu của AI và phân tích được 4 nguy cơ cảnh báo lớn đối với xã hội.",
            "Hoàn thành các câu hỏi trong phần Luyện tập và Vận dụng SGK trang 13 vào vở ghi bài.",
            "Chuẩn bị bài học tiếp theo: Bài 3: Thực hành sử dụng một số công cụ Trí tuệ nhân tạo."
        ],
        page_num=12
    )

    # Lưu bài trình chiếu
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-12")
    os.makedirs(output_dir, exist_ok=True)
    pptx_file = os.path.join(output_dir, "bai-02-tri-tue-nhan-tao-trong-khoa-hoc-va-doi-song.pptx")
    
    engine.save(pptx_file)
    print(f"[OK] Đã tạo thành công Bài giảng PPTX tại: {pptx_file}")

if __name__ == "__main__":
    create_lop12_bai02_presentation()
