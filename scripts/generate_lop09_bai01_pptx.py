# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 1: Thế giới kĩ thuật số (Tin học 9 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_lop09_bai01_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 1",
        lesson_title="THẾ GIỚI KĨ THUẬT SỐ",
        topic_title="CHỦ ĐỀ 1: MÁY TÍNH VÀ CỘNG ĐỒNG",
        grade_name="TIN HỌC 9 (KNTT)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Nhận biết được sự có mặt của các thiết bị có gắn bộ xử lí thông tin ở khắp mọi nơi và nêu được ví dụ minh hoạ.",
            "Nêu được khả năng vượt trội của máy tính (tính toán, lưu trữ, kết nối) và chỉ ra một số ứng dụng thực tế trong KHKT và đời sống.",
            "Giải thích được tác động mạnh mẽ của công nghệ thông tin lên giáo dục và đời sống xã hội thông qua các ví dụ cụ thể."
        ],
        skills_list=[
            "Quan sát, nhận diện và phân tích được các thiết bị điện tử thông minh có gắn vi xử lí trong gia đình và xã hội.",
            "Khai thác hiệu quả các tiện ích số và tài nguyên học tập trực tuyến mở trên mạng Internet phục vụ tự học.",
            "Đánh giá và so sánh được lợi ích cùng những rủi ro khi tiếp cận và sử dụng công nghệ số."
        ],
        qualities_list=[
            "Hình thành thái độ sử dụng công nghệ số có trách nhiệm, chủ động, tránh tâm lý cực đoan e ngại hoặc lạm dụng.",
            "Rèn luyện phẩm chất chăm chỉ học hỏi, khám phá tri thức mới và có ý thức giữ gìn sức khoẻ thể chất, tinh thần."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text="Trong giờ học, bạn An băn khoăn: 'Bộ xử lí là bộ não của máy tính, vậy có phải chỉ máy tính mới có bộ xử lí không?'. Bạn Khoa đáp: 'Không phải đâu, nhiều thiết bị quanh ta như ti vi thông minh hay robot hút bụi cũng cần bộ xử lí để hoạt động!'.",
        question_text="Theo em, điều gì khiến các đồ dùng điện tử hiện đại có thể 'hiểu' lệnh điều khiển từ xa, tự động nhận diện và xử lí thông tin thông minh như vậy?",
        options_list=[
            "A. Các thiết bị đó được kết nối bằng dây điện đặc biệt dẫn thẳng đến vệ tinh không gian.",
            "B. Các thiết bị đó đã được tích hợp bộ xử lí thông tin (vi xử lí) nhỏ gọn để tự động hóa xử lí dữ liệu.",
            "C. Chúng chỉ là những mạch điện cơ học thông thường hoàn toàn không có khả năng tính toán.",
            "D. Chỉ những siêu máy tính đắt tiền mới có khả năng tiếp nhận và chuyển giao thông tin kĩ thuật số."
        ],
        page_num=3
    )

    # 4. Slide Thiết bị có gắn bộ xử lí thông tin
    engine.add_content_comparison_slide(
        title="1. THẾ GIỚI KĨ THUẬT SỐ: SỰ HIỆN DIỆN CỦA BỘ XỬ LÍ",
        left_title="BỘ XỬ LÍ THÔNG TIN (MICROPROCESSOR)",
        left_points=[
            "Khái niệm: Bộ xử lí thông tin (bộ vi xử lí) là thành phần then chốt thực hiện các phép toán và điều khiển hoạt động của thiết bị dựa trên tín hiệu nhị phân (dãy bit 0 và 1).",
            "Vai trò cốt lõi: Tiếp nhận thông tin đầu vào (từ nút bấm, điều khiển từ xa, cảm biến) ➔ Xử lí thông tin theo chương trình cài sẵn ➔ Xuất tín hiệu điều khiển đầu ra.",
            "Ví dụ ti vi kĩ thuật số: Nhận tín hiệu hồng ngoại/bluetooth từ remote ➔ Bộ xử lí giải mã ➔ Chuyển kênh, tăng giảm âm lượng hoặc mở ứng dụng theo yêu cầu người dùng.",
            "Xu hướng hiện đại: Nhờ công nghệ bán dẫn phát triển vượt bậc, bộ xử lí ngày càng nhỏ gọn, giá thành thấp và được tích hợp vào hầu hết các đồ gia dụng quen thuộc."
        ],
        right_title="HIỆN DIỆN KHẮP NƠI TRONG ĐỜI SỐNG",
        right_points=[
            "Đồ dùng gia đình: Ti vi thông minh, tủ lạnh inverter điều chỉnh nhiệt độ, máy giặt tự cân lượng nước, nồi cơm điện đa năng, điều hòa thông minh, robot lau nhà.",
            "Thương mại & Dịch vụ: Cây rút tiền tự động ATM, máy POS quẹt thẻ, hệ thống thanh toán tự động tại siêu thị, bảng chỉ dẫn điện tử tại bến xe, nhà ga.",
            "Công nghiệp & Nông nghiệp hiện đại: Dây chuyền robot hàn lắp ráp linh kiện cơ khí, máy bơm tưới tự động dựa trên cảm biến độ ẩm đất và nhiệt độ môi trường.",
            "Kết luận: Các thiết bị có gắn bộ xử lí hiện diện bao trùm khắp nơi, tạo nên một 'Thế giới kĩ thuật số' hiện đại và thông minh."
        ],
        page_num=4
    )

    # 5. Slide Ghép nối nhận diện thiết bị thực tế
    engine.add_content_comparison_slide(
        title="1. THẾ GIỚI KĨ THUẬT SỐ: NHẬN DIỆN THIẾT BỊ TRONG THỰC TẾ",
        left_title="BỐN THIẾT BỊ TIÊU BIỂU (HÌNH 1.2 SGK)",
        left_points=[
            "a) Bảng điện tử: Hiển thị liên tục thông tin chuyến bay, giờ tàu chạy, cổng ra máy bay; tự động cập nhật trạng thái hoãn chuyến, đổi cổng theo thời gian thực.",
            "b) Máy chụp cắt lớp (CT Scanner): Thiết bị y tế công nghệ cao, quay quét tia X quanh cơ thể và dùng bộ xử lí tái tạo hàng nghìn lát cắt hình ảnh 3D giải phẫu cơ thể.",
            "c) Robot lắp ráp tự động: Cánh tay robot cơ khí chính xác trong nhà máy ô tô, vi mạch điện tử, làm việc bền bỉ với độ chính xác đến từng micromet.",
            "d) Ô tô tự lái (Autonomous Vehicle): Trang bị hệ thống camera, radar, lidar và máy tính trung tâm để tự nhận diện làn đường, biển báo, chướng ngại vật và điều khiển xe an toàn."
        ],
        right_title="MÔI TRƯỜNG XUẤT HIỆN & Ý NGHĨA",
        right_points=[
            "Nhà ga, sân bay, quảng trường: Bảng điện tử giúp hành khách nắm bắt hành trình nhanh chóng, giảm ùn tắc và điều phối giao thông công cộng hiệu quả.",
            "Bệnh viện đa khoa & Viện nghiên cứu: Máy CT và MRI hỗ trợ y bác sĩ chẩn đoán chính xác tổn thương, khối u mà không cần phẫu thuật xâm lấn.",
            "Nhà máy, khu công nghiệp thông minh: Robot tự động nâng cao năng suất hàng trăm lần, thay thế con người trong các môi trường độc hại, nhiệt độ cao.",
            "Giao thông vận tải thông minh (ITS): Giảm thiểu tai nạn do sai sót con người, tối ưu hóa lưu lượng xe và tiết kiệm năng lượng nhiên liệu."
        ],
        page_num=5
    )

    # 6. Slide Khả năng vượt trội của máy tính
    engine.add_content_comparison_slide(
        title="2. KHẢ NĂNG CỦA MÁY TÍNH & ỨNG DỤNG THỰC TẾ",
        left_title="3 KHẢ NĂNG VƯỢT TRỘI CỦA MÁY TÍNH",
        left_points=[
            "1. Tốc độ tính toán siêu tốc: Máy tính hiện đại có thể thực hiện hàng tỉ phép tính mỗi giây (GHz, TeraFLOPS) với độ chính xác tuyệt đối, hoạt động bền bỉ liên tục 24/7.",
            "2. Dung lượng lưu trữ khổng lồ: Bộ nhớ từ vài Terabyte (TB) đến hàng nghìn Petabyte (PB), lưu trữ toàn bộ kho tri thức nhân loại (sách, ảnh, âm thanh, video 4K/8K) dưới dạng số.",
            "3. Kết nối mạng toàn cầu: Kết nối Internet tốc độ cao (cáp quang, 5G/6G, vệ tinh), truyền tải dữ liệu xuyên biên giới trong tích tắc, xóa nhòa khoảng cách không gian."
        ],
        right_title="CÁC DÒNG MÁY TÍNH ĐẶC BIỆT",
        right_points=[
            "Máy tính cá nhân (PC, Laptop, Smartphone): Đa năng, tiện dụng, xử lí công việc văn phòng, học tập, giải trí hàng ngày của mỗi cá nhân.",
            "Máy tính hiệu năng cao (HPC - High Performance Computing): Kết nối hàng trăm, hàng nghìn máy chủ để giải quyết bài toán khoa học song song cực lớn.",
            "Siêu máy tính (Supercomputer): Hệ thống máy tính mạnh nhất thế giới, chiếm diện tích hàng trăm mét vuông, tiêu thụ hàng megawatt điện, chuyên biệt cho các dự án nghiên cứu tối mật và phức tạp bậc nhất."
        ],
        page_num=6
    )

    # 7. Slide Ứng dụng trong KHKT và Đời sống
    engine.add_content_comparison_slide(
        title="2. ỨNG DỤNG CỦA MÁY TÍNH TRONG KHKT VÀ ĐỜI SỐNG",
        left_title="KHOA HỌC KĨ THUẬT & VŨ TRỤ",
        left_points=[
            "Dự báo thời tiết & Khí hậu: Siêu máy tính phân tích hàng triệu thông số khí áp, gió, nhiệt độ từ vệ tinh để dự báo bão, sóng thần, biến đổi khí hậu chính xác.",
            "Mô phỏng khí động lực học: Mô phỏng luồng không khí quanh thân máy bay, tên lửa, ô tô đua nhằm tối ưu thiết kế mà không tốn kém chi phí thử nghiệm thực tế.",
            "Khám phá không gian vũ trụ: Kính viễn vọng không gian Hubble và James Webb gửi hàng triệu gigabyte dữ liệu hình ảnh tinh vân, thiên hà xa xôi về để máy tính xử lí.",
            "Y sinh & Dược phẩm: Mô phỏng cấu trúc protein 3D (như AlphaFold), đẩy nhanh quá trình tổng hợp vắc-xin và thiết kế thuốc điều trị bệnh hiểm nghèo."
        ],
        right_title="ĐỜI SỐNG XÃ HỘI & KINH TẾ",
        right_points=[
            "Chăm sóc sức khỏe y tế: Hồ sơ bệnh án điện tử tập trung, robot phẫu thuật hỗ trợ bác sĩ với độ chính xác cao, hội chẩn bệnh từ xa qua telemedicine.",
            "Giao thông & Đô thị thông minh: Hệ thống đèn tín hiệu giao thông điều khiển linh hoạt theo mật độ xe, thu phí tự động không dừng (ETC), xe tự hành.",
            "Thương mại điện tử & Tài chính số: Mua sắm, chuyển khoản ngân hàng, thanh toán qua QR Code chỉ bằng vài thao tác trên điện thoại thông minh.",
            "Làm việc từ xa & Giải trí phong phú: Họp trực tuyến qua Zoom/Teams, học tập qua LMS, xem phim trực tuyến 4K, trò chơi tương tác đa người chơi."
        ],
        page_num=7
    )

    # 8. Slide Tác động của CNTT lên Giáo dục và Xã hội
    engine.add_content_comparison_slide(
        title="3. TÁC ĐỘNG CỦA CÔNG NGHỆ THÔNG TIN LÊN GIÁO DỤC VÀ XÃ HỘI",
        left_title="TÁC ĐỘNG TÍCH CỰC TO LỚN",
        left_points=[
            "Xã hội số: Rút ngắn thời gian và khoảng cách địa lý; thư điện tử, mạng xã hội giúp mọi người trò chuyện thấy mặt nhau (video call) dù ở cách xa nửa vòng Trái Đất.",
            "Tiếp cận tri thức bình đẳng: Xóa bỏ độc quyền thông tin; bất kỳ ai có kết nối Internet đều có thể tiếp cận nguồn học liệu phong phú, các bài giảng chuyên sâu miễn phí.",
            "Giáo dục thông minh: Học tập trực tuyến, bài giảng tương tác đa phương tiện, phòng thí nghiệm ảo (mô phỏng PhET), kiểm tra trắc nghiệm chấm điểm tự động tức thì.",
            "Tự do học tập suốt đời: Mọi người có thể tự trau dồi kĩ năng mới, học ngoại ngữ, nâng cao nghiệp vụ ở bất cứ đâu và vào bất kỳ lúc nào."
        ],
        right_title="MẶT TRÁI & TRÁCH NHIỆM SỬ DỤNG",
        right_points=[
            "Ảnh hưởng sức khỏe thể chất: Ngồi máy tính quá lâu dẫn đến các tật khúc xạ mắt, thoái hóa đốt sống cổ, béo phì do lười vận động.",
            "Ảnh hưởng sức khỏe tinh thần: Nguy cơ nghiện mạng xã hội, trò chơi điện tử trực tuyến, giảm sút giao tiếp trực tiếp ngoài đời thực.",
            "Rủi ro an toàn & Thông tin sai lệch: Tiếp xúc với tin giả (fake news), lừa đảo trên mạng xã hội, nguy cơ lộ lọt dữ liệu cá nhân.",
            "Nguyên tắc ứng xử chuẩn: Sử dụng CNTT đúng cách, có chừng mực; kiểm chứng nguồn tin; cân bằng giữa thế giới ảo và đời sống thực tế."
        ],
        page_num=8
    )

    # 9. Slide Luyện tập
    engine.add_content_comparison_slide(
        title="HOẠT ĐỘNG LUYỆN TẬP (SGK TRANG 8)",
        left_title="BÀI TẬP 1: THỬ TƯỞNG TƯỢNG",
        left_points=[
            "Đề bài: Hãy tưởng tượng các hoạt động xung quanh em sẽ thay đổi như thế nào khi một ngày tất cả các bộ xử lí biến mất, các thiết bị gắn bộ xử lí không hoạt động nữa?",
            "Gợi ý trả lời:",
            "- Giao thông: Đèn giao thông tắt, xe cộ hỗn loạn, tàu hỏa, máy bay phải dừng hoạt động vì mất hệ thống kiểm soát bay.",
            "- Ngân hàng & Thương mại: Cây ATM ngừng hoạt động, không thể quẹt thẻ hay thanh toán trực tuyến, siêu thị phải quay lại tính tiền bằng sổ tay và tiền mặt.",
            "- Gia đình: Mất kết nối Internet, điện thoại, ti vi tắt đen, máy giặt, điều hòa, tủ lạnh thông minh ngừng chạy.",
            "- Kết luận: Xã hội hiện đại phụ thuộc sâu sắc vào vi xử lí kĩ thuật số!"
        ],
        right_title="BÀI TẬP 2: KHAI THÁC TRI THỨC SỐ",
        right_points=[
            "Đề bài: Hãy kể một ví dụ về kiến thức, kĩ năng hoặc nội dung thú vị, có nhiều ý nghĩa mà em đã học được từ nguồn thông tin trên Internet.",
            "Gợi ý trả lời:",
            "- Về môn học: Em học cách cân bằng phương trình hóa học hoặc lập trình khối Scratch qua các video hướng dẫn trực quan trên YouTube.",
            "- Về kĩ năng sống: Học cách nấu ăn, cách sơ cứu người bị đuối nước hoặc kĩ năng phòng cháy chữa cháy trong gia đình.",
            "- Về ngoại ngữ: Tự học phát âm tiếng Anh chuẩn bản xứ qua các ứng dụng học từ vựng (Duolingo, Quizlet).",
            "- Ý nghĩa: Internet là kho tàng tri thức vô tận nếu biết chọn lọc nguồn uy tín!"
        ],
        page_num=9
    )

    # 10. Slide Vận dụng
    engine.add_content_comparison_slide(
        title="HOẠT ĐỘNG VẬN DỤNG: ĐỒNG HỒ THÔNG MINH (SMARTWATCH)",
        left_title="a) CHỨC NĂNG CỦA ĐỒNG HỒ THÔNG MINH",
        left_points=[
            "So với đồng hồ thông thường (chỉ xem giờ, phút, giây, lịch ngày):",
            "- Nghe gọi & Nhắn tin hai chiều: Hoạt động như một chiếc điện thoại thu nhỏ (kết nối Bluetooth với smartphone hoặc gắn eSIM độc lập).",
            "- Theo dõi sức khỏe liên tục: Đo nhịp tim, nồng độ oxy trong máu (SpO2), đếm số bước chân, theo dõi chu kì giấc ngủ và mức độ căng thẳng (stress).",
            "- Hỗ trợ tập luyện thể thao: Ghi lại lộ trình chạy bộ bằng chip định vị toàn cầu GPS, tính toán lượng calo tiêu thụ.",
            "- Cảnh báo khẩn cấp: Nhận diện khi người đeo bị ngã (Fall Detection) và tự động gọi điện cho số liên lạc khẩn cấp."
        ],
        right_title="b) TẠI SAO CẦN CÓ BỘ XỬ LÍ?",
        right_points=[
            "1. Phân tích tín hiệu cảm biến sinh học: Bộ xử lí phải liên tục nhận tín hiệu analog từ các cảm biến quang học phía sau mặt đồng hồ, giải mã và tính ra chỉ số nhịp tim, SpO2.",
            "2. Chạy hệ điều hành chuyên biệt: Cần bộ vi xử lí để vận hành hệ điều hành (như watchOS, WearOS) và các ứng dụng đồ họa trên màn hình cảm ứng OLED.",
            "3. Xử lí truyền thông không dây: Quản lí việc mã hóa và truyền tải dữ liệu qua Bluetooth, Wi-Fi, mạng di động LTE 4G.",
            "Kết luận: Đồng hồ thông minh thực chất là một máy tính nhỏ gọn đeo tay, bắt buộc phải có vi xử lí để thực thi các thuật toán phức tạp."
        ],
        page_num=10
    )

    # 11. Slide Củng cố Bài tập & Câu hỏi GDPT 2018 (SGK & SGV)
    engine.add_sbt_homework_slide(
        sbt_page_info="SGK Trang 5 – 8 & SGV Trang 18 – 22 Tin học 9 KNTT",
        exercise_items=[
            "HĐ 1 (Trang 5): Phân tích nguyên lí ti vi kĩ thuật số (đầu vào remote hồng ngoại, vi xử lí, đầu ra hiển thị).",
            "Ghép nối (Trang 6): Nhận diện 4 thiết bị kĩ thuật số tiêu biểu (Bảng điện tử, Máy CT Scanner, Robot lắp ráp, Ô tô tự lái).",
            "HĐ 2 (Trang 6): Trình bày 3 khả năng vượt trội của máy tính (tính toán siêu tốc, lưu trữ lớn, kết nối toàn cầu).",
            "HĐ 3 (Trang 7): Nêu các ví dụ minh họa tác động của CNTT lên giáo dục và đời sống xã hội.",
            "Củng cố Mục 3 (Trang 8): Phân tích ứng dụng CNTT thường dùng và các giải pháp sử dụng an toàn, lành mạnh.",
            "Luyện tập 1 (Trang 8): Tưởng tượng kịch bản xã hội khi tất cả các bộ xử lí thông tin đồng loạt biến mất.",
            "Luyện tập 2 (Trang 8): Kể lại một tri thức/kĩ năng giá trị mà em đã tự học thành công qua nguồn tài nguyên Internet.",
            "Vận dụng a (Trang 8): So sánh tính năng chuyên sâu của đồng hồ thông minh so với đồng hồ cơ truyền thống.",
            "Vận dụng b (Trang 8): Giải thích vì sao đồng hồ thông minh bắt buộc phải tích hợp bộ vi xử lí kĩ thuật số."
        ],
        answer_hint_info=[
            "Đáp án và hướng dẫn sư phạm chính thức: Sách Giáo Viên Tin học 9 (Trang 18 – 22).",
            "Truy cập nền tảng Web VietTeach để trải nghiệm Bản đồ Thiết bị Kĩ thuật số quanh ta và làm bài trắc nghiệm 3 dạng có chấm điểm tự động.",
            "Thực hành tại nhà: Liệt kê 3 thiết bị điện tử có gắn bộ xử lí trong gia đình em và chỉ ra cách chúng tiếp nhận, xử lí thông tin."
        ],
        page_num=11
    )

    # 12. Slide Tổng kết & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "Bộ xử lí thông tin là 'bộ não' kĩ thuật số, hiện diện khắp nơi từ đồ gia dụng đến các hệ thống công nghiệp và giao thông hiện đại.",
            "Máy tính có khả năng tính toán siêu tốc, lưu trữ khổng lồ và kết nối toàn cầu, đóng vai trò công cụ thiết yếu thúc đẩy khoa học kĩ thuật phát triển.",
            "CNTT tạo bước nhảy vọt trong giáo dục và xã hội, song cần sử dụng tỉnh táo, có trách nhiệm để phòng tránh các hệ lụy tiêu cực về sức khỏe và an ninh mạng.",
            "Thiết bị thông minh (Smart TV, Smartwatch, Autonomous Car) đều là những cỗ máy xử lí dữ liệu chuyên biệt phục vụ con người."
        ],
        self_study_tasks=[
            "Học thuộc các nội dung cốt lõi trong mục Hộp kiến thức (SGK Trang 6, 7, 8).",
            "Hoàn thành các bài tập Luyện tập và Vận dụng vào vở bài tập theo hướng dẫn.",
            "Chuẩn bị bài học tiếp theo: Bài 2: Thông tin trong giải quyết vấn đề (Chủ đề 2: Tổ chức lưu trữ, tìm kiếm và trao đổi thông tin)."
        ],
        page_num=12
    )

    output_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-09", "bai-01-the-gioi-ki-thuat-so.pptx")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    engine.save(output_path)
    print(f"Presentation saved successfully to: {output_path}")

if __name__ == "__main__":
    create_lop09_bai01_presentation()
