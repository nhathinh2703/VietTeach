# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint 16:9 chuẩn Bài 3: Một số thiết bị mạng thông dụng (Tin học 12 KNTT)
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

def create_lop12_bai03_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 3",
        lesson_title="MỘT SỐ THIẾT BỊ MẠNG THÔNG DỤNG",
        topic_title="CHỦ ĐỀ 2: MẠNG MÁY TÍNH VÀ INTERNET",
        grade_name="TIN HỌC 12 (KNTT)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Nêu được chức năng chính của 5 thiết bị mạng: Hub, Switch, WAP, Router, Modem.",
            "Phân biệt được sự khác nhau bản chất giữa Hub và Switch (cơ chế truyền, xung đột collision).",
            "Hiểu rõ vai trò của WAP trong việc mở rộng mạng LAN có dây sang sóng không dây Wi-Fi.",
            "Nắm vững chức năng định tuyến dựa trên IP của Router và điều chế/giải điều chế tín hiệu của Modem."
        ],
        skills_list=[
            "Thực hiện thành thạo thao tác cắm cáp mạng UTP đầu RJ45 vào máy tính và thiết bị mạng.",
            "Biết cách tìm kiếm, nhập mật khẩu và kết nối Wi-Fi trên Windows, Android và iOS.",
            "Vẽ và phân tích được sơ đồ mạng đơn giản cho gia đình nhiều tầng hoặc phòng máy trường học."
        ],
        qualities_list=[
            "Hình thành tác phong làm việc khoa học, cẩn trọng khi thao tác với các thiết bị phần cứng mạng.",
            "Có ý thức bảo vệ tài sản CNTT trường học và trách nhiệm bảo mật thông tin truy cập mạng."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text="Dữ liệu số (văn bản, hình ảnh, video) khi đi trên mạng được mang bởi các tín hiệu vật lý: dao động điện trong cáp đồng, sóng vô tuyến điện trong không gian, hoặc xung ánh sáng trong sợi quang.",
        question_text="Tại sao ngoài máy tính và dây cáp, chúng ta bắt buộc phải có các thiết bị kết nối như Hub, Switch, Router, Modem?",
        options_list=[
            "Thiết bị đầu cuối (máy tính, điện thoại) chỉ lưu trữ và xử lý dữ liệu, không tự định tuyến trên diện rộng.",
            "Tín hiệu vật lý bị suy hao theo khoảng cách và cần các thiết bị trung chuyển, khuếch đại và chuyển tiếp.",
            "Mỗi môi trường truyền dẫn sử dụng dạng tín hiệu khác nhau (điện áp, ánh sáng, sóng vô tuyến) cần chuyển đổi.",
            "Cần các thiết bị thông minh để ngăn ngừa xung đột dữ liệu và chọn đường đi tối ưu đến đúng đích."
        ],
        page_num=3
    )

    # 4. Slide So sánh Hub vs Switch
    engine.add_content_comparison_slide(
        title="SO SÁNH BỘ CHIA (HUB) VÀ BỘ CHUYỂN MẠCH (SWITCH)",
        left_title="BỘ CHIA TÍN HIỆU (HUB)",
        left_points=[
            "Cơ chế: Phát tán (broadcast) tín hiệu nhận được ra TẤT CẢ các cổng còn lại.",
            "Xung đột: Tất cả các cổng dùng chung một miền xung đột (collision domain).",
            "Hạn chế: Càng nhiều máy gửi đồng thời thì nguy cơ xung đột càng cao, làm nghẽn mạng.",
            "Ứng dụng: Chỉ phù hợp với mạng rất nhỏ (2 - 3 máy) nhằm tiết kiệm chi phí tối đa."
        ],
        right_title="BỘ CHUYỂN MẠCH (SWITCH)",
        right_points=[
            "Cơ chế: Đọc địa chỉ MAC đích và chỉ chuyển tiếp dữ liệu đến ĐÚNG CỔNG NHẬN.",
            "Kênh truyền: Thiết lập kênh truyền tạm thời điểm-điểm giữa hai cổng rồi huỷ sau khi xong.",
            "Ưu điểm: Mỗi cổng là một miền xung đột riêng biệt, nhiều cặp máy truyền đồng thời không nghẽn.",
            "Ứng dụng: Chuẩn mực cho mọi mạng LAN hiện đại (văn phòng, phòng máy, kết nối nhiều tầng)."
        ],
        page_num=4
    )

    # 5. Slide So sánh WAP và Cáp mạng có dây
    engine.add_content_comparison_slide(
        title="ĐIỂM TRUY CẬP KHÔNG DÂY (WAP) VÀ MẠNG CÓ DÂY",
        left_title="WIRELESS ACCESS POINT (WAP / AP)",
        left_points=[
            "Bản chất: Thu phát sóng vô tuyến Wi-Fi (chuẩn IEEE 802.11) kết nối vào mạng LAN có dây.",
            "Ưu điểm: Tiện lợi tối đa cho thiết bị di động (laptop, điện thoại), không tốn dây cáp vật lý.",
            "Phạm vi: Mở rộng vùng phủ sóng địa lý của mạng LAN đến các khu vực không thể kéo cáp.",
            "Giới hạn: Dễ suy hao qua tường bê tông; chịu tải đồng thời thấp hơn (thường 20 - 30 máy/WAP)."
        ],
        right_title="MẠNG CÓ DÂY QUA SWITCH (CÁP UTP)",
        right_points=[
            "Bản chất: Kết nối vật lý trực tiếp qua cáp mạng UTP 4 đôi xoắn và đầu giắc chuẩn RJ45.",
            "Ưu điểm: Tốc độ cao và ổn định tuyệt đối (1 Gbps+), không bị can nhiễu sóng vô tuyến.",
            "Chịu tải: Hoàn hảo cho phòng thực hành 40 - 50 máy tính tải dữ liệu lớn hoặc thi online.",
            "Kinh tế: Cổng RJ45 luôn có sẵn trên mainboard máy tính để bàn (PC), không tốn tiền mua card Wi-Fi."
        ],
        page_num=5
    )

    # 6. Slide So sánh Router và Modem
    engine.add_content_comparison_slide(
        title="BỘ ĐỊNH TUYẾN (ROUTER) VÀ BỘ ĐIỀU CHẾ (MODEM)",
        left_title="BỘ ĐỊNH TUYẾN (ROUTER)",
        left_points=[
            "Vị trí: Nằm ở vùng biên liên kết giữa mạng LAN cục bộ và mạng WAN diện rộng / Internet.",
            "Nhiệm vụ: Đọc địa chỉ IP đích và tra bảng định tuyến để 'chọn đường' (routing) tối ưu qua Internet.",
            "Giao tiếp: Có các cổng LAN (kết nối nội bộ) và cổng WAN (kết nối ra nhà mạng viễn thông).",
            "Gia đình: Thường tích hợp sẵn bộ phát Wi-Fi (gọi là Router Wi-Fi)."
        ],
        right_title="BỘ ĐIỀU CHẾ & GIẢI ĐIỀU CHẾ (MODEM)",
        right_points=[
            "Tên gọi: Ghép từ MOdulation (điều chế) và DEModulation (giải điều chế tín hiệu).",
            "Nhiệm vụ: Chuyển đổi tín hiệu số (digital 0/1) của máy tính <-> tín hiệu tương tự (analog)/quang.",
            "Phân loại: Modem Dial-up (dây thoại), ADSL, Modem quang (sợi quang), Modem GSM (SIM 4G/5G).",
            "Hiện nay: Thường được tích hợp sẵn bên trong Router (Modem Router Wi-Fi All-in-One)."
        ],
        page_num=6
    )

    # 7. Slide Tóm tắt kiến thức cốt lõi
    engine.add_summary_slide(
        key_points=[
            "Hub: Phát tán dữ liệu mọi cổng -> Dễ xung đột (collision) -> Chỉ dùng cho mạng cực nhỏ.",
            "Switch: Chuyển tiếp theo địa chỉ MAC đến đúng cổng -> Không xung đột -> Nền tảng của LAN.",
            "WAP: Trạm thu phát sóng Wi-Fi kết nối thiết bị di động không dây vào mạng LAN có dây.",
            "Router: Định tuyến gói tin dựa vào địa chỉ IP giữa các mạng LAN khác nhau qua Internet.",
            "Modem: Điều chế/giải điều chế tín hiệu số máy tính sang tín hiệu viễn thông quang/tương tự."
        ],
        self_study_tasks=[
            "Quan sát thiết bị mạng Internet tại gia đình (xem cổng LAN, WAN, đèn tín hiệu quang PON).",
            "Vẽ phác thảo sơ đồ kết nối mạng LAN phòng máy tính trường học của em.",
            "Tìm hiểu cách thức phát Wi-Fi trên xe khách đường dài sử dụng Modem GSM 4G/5G."
        ],
        page_num=7
    )

    # 8. Slide Trắc nghiệm tương tác 1
    engine.add_quiz_slide(
        quiz_type="TRẮC NGHIỆM NHIỀU LỰA CHỌN (ĐỊNH DẠNG 1)",
        question_text="Điểm khác biệt cơ bản nhất về phương thức hoạt động giữa Hub và Switch là gì?",
        options_dict={
            "A": "Hub dùng cho mạng không dây, Switch dùng cho mạng có dây.",
            "B": "Hub phát tán dữ liệu đến tất cả các cổng, còn Switch chỉ gửi đến đúng cổng của thiết bị nhận.",
            "C": "Hub kiểm tra địa chỉ IP của gói tin, còn Switch kiểm tra tín hiệu điện áp.",
            "D": "Hub có tốc độ truyền nhanh hơn Switch nhiều lần vì không phải kiểm tra thông tin."
        },
        correct_key="B",
        explanation="Hub hoạt động theo cơ chế broadcast (gửi đến tất cả các cổng), còn Switch thông minh hơn vì đọc địa chỉ MAC và chỉ chuyển mạch đến cổng đích, triệt tiêu xung đột tín hiệu.",
        page_num=8
    )

    # 9. Slide Trắc nghiệm tương tác 2
    engine.add_quiz_slide(
        quiz_type="TRẮC NGHIỆM ĐÚNG/SAI (ĐỊNH DẠNG 2)",
        question_text="Xét tính Đúng/Sai của các phát biểu sau về thiết bị kết nối mạng:",
        options_dict={
            "a)": "Có thể dùng một Switch để kết nối trực tiếp hai máy tính ở hai thành phố khác nhau qua Internet.",
            "b)": "Wireless Access Point (WAP) đóng vai trò như một bộ chuyển mạch không dây mở rộng mạng LAN.",
            "c)": "Modem có chức năng chuyển đổi qua lại giữa tín hiệu số của máy tính và tín hiệu viễn thông.",
            "d)": "Router sử dụng địa chỉ MAC để tìm đường đi ngắn nhất cho gói tin trên mạng toàn cầu."
        },
        correct_key="b, c ĐÚNG | a, d SAI",
        explanation="a) SAI vì Switch chỉ dùng trong nội bộ LAN; kết nối qua Internet cần Router. d) SAI vì Router định tuyến dựa trên địa chỉ IP, không phải địa chỉ MAC.",
        page_num=9
    )

    # 10. Slide Trắc nghiệm tương tác 3
    engine.add_quiz_slide(
        quiz_type="TRẮC NGHIỆM VẬN DỤNG THỰC TẾ (ĐỊNH DẠNG 1)",
        question_text="Tại sao các phòng máy tính thực hành trường học (40 - 50 máy) luôn ưu tiên dùng cáp mạng LAN thay vì Wi-Fi?",
        options_dict={
            "A": "Vì sóng Wi-Fi không thể truyền được qua các màn hình máy tính để bàn.",
            "B": "Vì chi phí tiền điện của bộ phát Wi-Fi đắt hơn rất nhiều so với dây cáp mạng.",
            "C": "Vì mạng cáp có độ ổn định và băng thông cao, không bị nghẽn mạng khi nhiều máy cùng kết nối tải dữ liệu nặng.",
            "D": "Vì Bộ Giáo dục và Đào tạo nghiêm cấm phát sóng Wi-Fi trong khuôn viên các phòng học."
        },
        correct_key="C",
        explanation="Mạng cáp LAN UTP đảm bảo băng thông Gigabit ổn định, không nghẽn do giới hạn truy cập đồng thời của WAP, và tận dụng cổng RJ45 có sẵn trên PC.",
        page_num=10
    )

    # 11. Slide Hướng dẫn bài tập về nhà & Tác giả SGV
    engine.add_sbt_homework_slide(
        sbt_page_info="SGK Tin học 12 (Trang 18 & 20) & Hướng dẫn tác giả SGV (Trang 32 - 36)",
        exercise_items=[
            "Câu 1 Luyện tập (Tr.20): Đề xuất mô hình thiết bị mạng tối ưu cho gia đình nhiều tầng (Router Wi-Fi + Mesh/WAP phụ).",
            "Câu 2 Luyện tập (Tr.20): 3 giải pháp kết nối laptop vào Internet qua mạng di động (Personal Hotspot, Modem GSM USB, USB Tethering).",
            "Câu 1 Vận dụng (Tr.20): Vẽ sơ đồ kiến trúc mạng trường học (Đường quang -> Modem -> Router -> Core Switch -> Switch phòng máy -> PC & WAP).",
            "Câu 2 Vận dụng (Tr.20): Cơ chế thu phát Wi-Fi Internet trên xe khách đường dài bằng Modem Router GSM 4G/5G chuyên dụng."
        ],
        answer_hint_info="Xem toàn bộ lời giải chi tiết và thử nghiệm mô phỏng xung đột mạng thời gian thực trên Cổng học liệu số VietTeach (https://vietteach.edu.vn).",
        page_num=11
    )

    # Lưu file
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-12")
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-03-mot-so-thiet-bi-mang-thong-dung.pptx")
    engine.save(out_path)
    print(f"[OK] Đã tạo thành công file Bài giảng PowerPoint: {out_path}")

if __name__ == "__main__":
    create_lop12_bai03_presentation()
