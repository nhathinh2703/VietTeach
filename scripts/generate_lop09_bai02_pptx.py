# -*- coding: utf-8 -*-
"""
Script tạo bài giảng trình chiếu PowerPoint 16:9 cho Bài 2: Thông tin trong giải quyết vấn đề (Tin học 9 KNTT)
Tuân thủ chuẩn nhận diện thương hiệu VietTeach: Emerald Green #0F5132, Amber Gold #D97706.
12 slide hoàn chỉnh theo tiến trình sư phạm GDPT 2018.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_lop09_bai02_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 2",
        lesson_title="THÔNG TIN TRONG GIẢI QUYẾT VẤN ĐỀ",
        topic_title="CHỦ ĐỀ 2: TỔ CHỨC LƯU TRỮ, TÌM KIẾM VÀ TRAO ĐỔI THÔNG TIN",
        grade_name="TIN HỌC 9 (KNTT)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Hiểu được thông tin là cơ sở để đưa ra các quyết định trong học tập, công việc và đời sống xã hội.",
            "Giải thích được sự cần thiết phải quan tâm đến chất lượng thông tin khi tìm kiếm, tiếp nhận, trao đổi và sử dụng thông tin. Nêu được ví dụ minh họa.",
            "Nắm vững và vận dụng 4 tiêu chí cốt lõi đánh giá chất lượng thông tin: Tính mới (cập nhật), Tính chính xác, Tính đầy đủ, Tính sử dụng được (liên quan)."
        ],
        skills_list=[
            "Biết phân tích, sàng lọc và đánh giá chất lượng thông tin thu thập được từ Internet phục vụ giải quyết vấn đề thực tế.",
            "Phân biệt được giữa độ tin cậy của nguồn tin (Lớp 8) và chất lượng thông tin trong một tình huống cụ thể (Lớp 9).",
            "Biết phát hiện các dấu hiệu thông tin bị lỗi thời, sai lệch hoặc thiếu sót để tìm kiếm nguồn bổ sung chéo."
        ],
        qualities_list=[
            "Nâng cao tinh thần trách nhiệm và sự thận trọng khi tiếp nhận và lan truyền thông tin trên không gian mạng.",
            "Hình thành tư duy phản biện sắc bén trước các thông tin quảng cáo, tin giật gân, tránh các quyết định sai lầm."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text="Bạn An đang băn khoăn: 'Sau tốt nghiệp THCS, tớ nên chọn trường công lập hay tư thục?'. Bạn Minh đáp: 'Trường công lập học phí thấp, trường tư thục kế hoạch linh hoạt, nhiều hoạt động. Cậu cần tìm thêm thông tin chất lượng trên Internet để quyết định đúng đắn!'.",
        question_text="Theo em, trong thời đại bùng nổ thông tin hiện nay, điều gì quyết định thành công của một quyết định?",
        options_list=[
            "A. Số lượng bản tin tìm được càng nhiều thì quyết định càng chắc chắn đúng.",
            "B. Chất lượng của thông tin (tính mới, chính xác, đầy đủ, phù hợp) mới là yếu tố quyết định.",
            "C. Chỉ cần tin tưởng tuyệt đối vào bất kì trang web nào đứng đầu kết quả tìm kiếm Google.",
            "D. Không cần tìm kiếm thông tin, chỉ cần hỏi ý kiến bạn bè cùng lớp là đủ."
        ],
        page_num=3
    )

    # 4. Slide Khám phá 1: Vai trò của chất lượng thông tin
    engine.add_content_comparison_slide(
        title="1. VAI TRÒ CỦA CHẤT LƯỢNG THÔNG TIN",
        left_title="THÔNG TIN LÀ CƠ SỞ RA QUYẾT ĐỊNH",
        left_points=[
            "Khái niệm: Mọi hành động, lựa chọn và giải pháp trong đời sống đều dựa trên thông tin thu nhận được.",
            "Bùng nổ thông tin số: Internet cung cấp lượng thông tin khổng lồ nhưng chất lượng không đồng đều (nhiều tin rác, tin giả, tin thương mại quảng cáo).",
            "Quy tắc vàng: Không phải số lượng bản tin mà chính CHẤT LƯỢNG của thông tin mới thực sự làm cho thông tin trở nên hữu ích.",
            "Tác động: Thông tin sai lệch hoặc kém chất lượng sẽ dẫn đến quyết định sai lầm, gây thiệt hại về thời gian, tiền bạc và cơ hội."
        ],
        right_title="BÀI HỌC TỪ TÌNH HUỐNG BẠN AN (HĐ 1 SGK TRANG 9)",
        right_points=[
            "Tình huống An chọn trường THPT:",
            "- Minh gửi địa chỉ web giới thiệu một trường THPT có hình ảnh đẹp, nhiều hoạt động hấp dẫn.",
            "- An vội vàng chọn làm nguyện vọng duy nhất mà không kiểm tra kĩ lưỡng.",
            "Hậu quả tiềm ẩn:",
            "- Thông tin trên web là từ năm học 2001-2002 (lỗi thời hơn 20 năm!).",
            "- Thiếu thông tin về học phí, cơ sở vật chất hiện tại và điểm chuẩn xét tuyển.",
            "- An có nguy cơ không đủ điều kiện tài chính hoặc trượt nguyện vọng duy nhất!"
        ],
        page_num=4
    )

    # 5. Slide Câu hỏi củng cố 1: Hiện tượng KOL quảng cáo
    engine.add_content_comparison_slide(
        title="TƯ DUY PHẢN BIỆN: HIỆN TƯỢNG KOL QUẢNG CÁO TRÊN MẠNG",
        left_title="KOL LÀ GÌ? (KEY OPINION LEADER)",
        left_points=[
            "Định nghĩa: KOL là người có tầm ảnh hưởng lớn trên mạng xã hội, có lượng người theo dõi đông đảo.",
            "Thực tế: Doanh nghiệp thường thuê KOL quảng cáo sản phẩm, dịch vụ để tăng doanh số bán hàng.",
            "Cạm bẫy tâm lý: Nhiều người tin tưởng mù quáng vào lời khen của KOL mà không kiểm chứng chất lượng thực tế của sản phẩm.",
            "Rủi ro: Mua phải hàng giả, hàng kém chất lượng, mỹ phẩm độc hại hoặc các dịch vụ đa cấp lừa đảo."
        ],
        right_title="CÂU HỎI CỦNG CỐ 1 (SGK TRANG 10) & ỨNG XỬ",
        right_points=[
            "Câu hỏi: Khi thấy một KOL quảng cáo sản phẩm trên mạng, em sẽ ứng xử như thế nào?",
            "A. Chia sẻ ngay với người thân vì KOL là nguồn đáng tin cậy. (SAI)",
            "B. Sử dụng ngay vì KOL là bảo đảm đã qua kiểm định. (SAI)",
            "C. Cân nhắc, đánh giá chất lượng thông tin trước khi sử dụng sản phẩm. (👉 ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ SGV)",
            "D. Không sử dụng và tẩy chay mọi sản phẩm quảng cáo. (Cực đoan)",
            "Lời khuyên: Luôn kiểm tra chứng nhận an toàn, đánh giá khách quan của người dùng trước khi quyết định!"
        ],
        page_num=5
    )

    # 6. Slide Khám phá 2: 4 Tiêu chí đánh giá chất lượng thông tin
    engine.add_content_comparison_slide(
        title="2. BỐN TIÊU CHÍ CỐT LÕI ĐÁNH GIÁ CHẤT LƯỢNG THÔNG TIN",
        left_title="TIÊU CHÍ 1 & 2: TÍNH MỚI VÀ CHÍNH XÁC",
        left_points=[
            "1. TÍNH MỚI (TÍNH CẬP NHẬT):",
            "- Ý nghĩa: Thông tin phản ánh đúng hiện trạng mới nhất, chưa bị lỗi thời hay thay đổi.",
            "- Dấu hiệu nhận biết: Thời gian xuất bản, mốc năm học, ngày cập nhật trang web.",
            "- Hệ quả vi phạm: Dùng quy chế cũ, nộp hồ sơ vào ngành đã dừng tuyển sinh.",
            "2. TÍNH CHÍNH XÁC:",
            "- Ý nghĩa: Nội dung cụ thể, số liệu đúng sự thật, có thể xác minh và kiểm chứng được.",
            "- Hệ quả vi phạm: Sai điểm chuẩn tuyển sinh, sai tên trường, sai địa chỉ nộp hồ sơ."
        ],
        right_title="TIÊU CHÍ 3 & 4: TÍNH ĐẦY ĐỦ VÀ SỬ DỤNG ĐƯỢC",
        right_points=[
            "3. TÍNH ĐẦY ĐỦ:",
            "- Ý nghĩa: Bao quát nhiều khía cạnh cần thiết của vấn đề (học phí, cơ sở vật chất, đội ngũ giáo viên, quy chế xét tuyển).",
            "- Hệ quả vi phạm: Chỉ thấy hào nhoáng bề ngoài mà không lường trước khó khăn tài chính.",
            "4. TÍNH SỬ DỤNG ĐƯỢC (TÍNH LIÊN QUAN, PHÙ HỢP):",
            "- Ý nghĩa: Thông tin liên quan trực tiếp và phù hợp với mục tiêu giải quyết vấn đề.",
            "- Hệ quả vi phạm: Đọc lan man các thông tin du học quốc tế trong khi mục tiêu là thi trường công lập địa phương."
        ],
        page_num=6
    )

    # 7. Slide So sánh chi tiết 4 tiêu chí
    engine.add_content_comparison_slide(
        title="BẢNG SO SÁNH 4 TIÊU CHÍ CHẤT LƯỢNG THÔNG TIN",
        left_title="TÍNH MỚI & TÍNH CHÍNH XÁC",
        left_points=[
            "• TÍNH MỚI (TÍNH CẬP NHẬT):",
            "  - Câu hỏi kiểm tra: Thông tin xuất bản khi nào? Đã lỗi thời chưa?",
            "  - Hậu quả nếu vi phạm: Lỡ cơ hội, chọn nhầm trường vì dùng quy chế thi cũ.",
            "  - Ví dụ minh họa: Trang web giới thiệu trường có thông tin từ năm 2001-2002.",
            "• TÍNH CHÍNH XÁC:",
            "  - Câu hỏi kiểm tra: Số liệu có đúng không? Có thể xác minh được không?",
            "  - Hậu quả nếu vi phạm: Đưa ra quyết định sai lầm nghiêm trọng.",
            "  - Ví dụ minh họa: Điểm chuẩn bị ghi sai lệch so với quyết định của Sở GD&ĐT."
        ],
        right_title="TÍNH ĐẦY ĐỦ & TÍNH SỬ DỤNG ĐƯỢC",
        right_points=[
            "• TÍNH ĐẦY ĐỦ:",
            "  - Câu hỏi kiểm tra: Đã bao quát đủ các khía cạnh cần thiết chưa?",
            "  - Hậu quả nếu vi phạm: Cái nhìn phiến diện, bất ngờ trước các khoản chi phí ẩn.",
            "  - Ví dụ minh họa: Chỉ nêu thành tích ngoại khóa nhưng giấu mức học phí đắt đỏ.",
            "• TÍNH SỬ DỤNG ĐƯỢC (TÍNH LIÊN QUAN, PHÙ HỢP):",
            "  - Câu hỏi kiểm tra: Thông tin có giải quyết được mục tiêu đang cần không?",
            "  - Hậu quả nếu vi phạm: Lãng phí thời gian, thông tin trở nên vô ích.",
            "  - Ví dụ minh họa: Muốn thi trường công lập nhưng chỉ đọc thông tin về du học."
        ],
        page_num=7
    )

    # 8. Slide Phân biệt Độ tin cậy vs Chất lượng thông tin
    engine.add_content_comparison_slide(
        title="PHÂN BIỆT: ĐỘ TIN CẬY NGUỒN TIN vs CHẤT LƯỢNG THÔNG TIN",
        left_title="ĐỘ TIN CẬY CỦA NGUỒN TIN (LỚP 8)",
        left_points=[
            "Bản chất: Gắn liền với tác giả, cơ quan ban hành, thẩm quyền và tính khách quan.",
            "Câu hỏi cốt lõi: Ai là người cung cấp? Nguồn tin có uy tín và chính thống không?",
            "Tính chất: Là điều kiện cần thiết ban đầu khi tiếp nhận thông tin.",
            "Hạn chế: Nguồn đáng tin cậy vẫn có thể chứa thông tin đã bị lỗi thời (chưa kịp cập nhật thay đổi).",
            "Ví dụ SGK: Website chính thức của nông trại là nguồn tin cậy nhưng số điện thoại trên web là số cũ chưa cập nhật."
        ],
        right_title="CHẤT LƯỢNG CỦA THÔNG TIN (LỚP 9)",
        right_points=[
            "Bản chất: Gắn liền với mức độ đáp ứng mục tiêu cụ thể nhằm giải quyết vấn đề đặt ra.",
            "Câu hỏi cốt lõi: Thông tin có Mới, Chính xác, Đầy đủ và Phù hợp hoàn cảnh này không?",
            "Tính chất: Là điều kiện đủ để giải quyết thành công vấn đề trong thực tế.",
            "Yêu cầu: Phải liên tục đánh giá lại thông tin trong từng ngữ cảnh và mốc thời gian cụ thể.",
            "Ví dụ SGK: Số điện thoại mới tìm trên website nhà mạng viễn thông có chất lượng cao hơn vì giúp liên hệ thành công."
        ],
        page_num=8
    )

    # 9. Slide Câu hỏi củng cố 2: Phân tích sơ suất của bạn An
    engine.add_content_comparison_slide(
        title="CÂU HỎI CỦNG CỐ 2: PHÂN TÍCH SƠ SUẤT VỀ THỜI HẠN (SGK TRANG 11)",
        left_title="TÌNH HUỐNG THỰC TẾ",
        left_points=[
            "Trong khi tìm thông tin về các trường THPT, bạn An đã tập trung tìm hiểu về cơ sở vật chất và câu lạc bộ nhưng KHÔNG ĐỂ Ý đến thời gian đăng kí nguyện vọng dự thi và xét tuyển vào lớp 10.",
            "Sơ suất này rất phổ biến ở các bạn học sinh lớp 9 khi chuẩn bị hồ sơ chuyển cấp.",
            "Nhiệm vụ: Phân tích xem sơ suất của An vi phạm tiêu chí nào và có thể gây ra khó khăn gì?"
        ],
        right_title="ĐÁP ÁN CHUẨN SGV TRANG 27",
        right_points=[
            "a) Vi phạm tiêu chí nào?",
            "👉 Vi phạm TÍNH ĐẦY ĐỦ của thông tin: Thông tin An thu thập thiếu một khía cạnh sống còn là thời hạn chót nộp hồ sơ (deadline).",
            "b) Gây ra khó khăn gì cho bạn An?",
            "👉 An có nguy cơ bị muộn thời hạn đăng kí, hệ thống khóa sổ dữ liệu xét tuyển dẫn đến bị loại hồ sơ, mất quyền dự thi và mất cơ hội trúng tuyển vào trường mong muốn.",
            "Bài học sư phạm: Khi lập kế hoạch, phải luôn nắm rõ cả NỘI DUNG và THỜI HẠN!"
        ],
        page_num=9
    )

    # 10. Slide Luyện tập: Tình huống tham quan nông trại
    engine.add_content_comparison_slide(
        title="HOẠT ĐỘNG LUYỆN TẬP: LIÊN HỆ NÔNG TRẠI (SGK TRANG 11)",
        left_title="BẠN AN: NGUỒN TIN CẬY NHƯNG THIẾU TÍNH MỚI",
        left_points=[
            "Cách làm của An: Lấy số điện thoại từ website chính thức của nông trại để gọi.",
            "Kết quả: Không thể liên lạc được (báo số không đúng).",
            "Nhận xét theo 4 tiêu chí:",
            "- Nguồn tin: Đáng tin cậy (website chính thức của nông trại).",
            "- Tính mới (cập nhật): KHÔNG ĐẠT (nông trại đã đổi số nhưng chưa cập nhật lên web).",
            "- Tính chính xác: KHÔNG ĐẠT tại thời điểm hiện tại.",
            "- Tính sử dụng được: KHÔNG ĐẠT (không liên hệ được, thông tin vô ích)."
        ],
        right_title="BẠN MINH: TƯ DUY LINH HOẠT TÌM NGUỒN CHÉO",
        right_points=[
            "Cách làm của Minh: Phán đoán đầu số điện thoại đã thay đổi theo quy hoạch viễn thông -> Minh tìm kiếm trên website của nhà cung cấp mạng viễn thông.",
            "Kết quả: Tìm được đầu số mới và LIÊN HỆ THÀNH CÔNG với nông trại.",
            "Nhận xét theo 4 tiêu chí:",
            "- Đảm bảo TÍNH MỚI và TÍNH CHÍNH XÁC cao nhất từ cơ sở dữ liệu viễn thông.",
            "- Đảm bảo TÍNH ĐẦY ĐỦ và TÍNH SỬ DỤNG ĐƯỢC vì giải quyết dứt điểm vấn đề liên hệ tham quan."
        ],
        page_num=10
    )

    # 11. Slide Vận dụng & Bài tập SGK/SGV
    engine.add_sbt_homework_slide(
        sbt_page_info="SGK Trang 9 – 11 & SGV Trang 24 – 28 Tin học 9 KNTT",
        exercise_items=[
            "HĐ 1 (Trang 9): Phân tích rủi ro khi bạn An vội vàng đăng kí nguyện vọng dựa trên thông tin trường THPT lỗi thời.",
            "Củng cố 1 (Trang 10): Ứng xử chuẩn mực khi thấy KOL quảng cáo sản phẩm trên không gian mạng.",
            "HĐ 2 (Trang 10): Nêu ví dụ thông tin hữu ích giúp chọn trường THPT và giải thích vì sao thông tin đó hữu ích.",
            "Củng cố 2 (Trang 11): Phân tích sơ suất thiếu mốc thời gian đăng kí nguyện vọng của An vi phạm tiêu chí nào.",
            "Luyện tập (Trang 11): So sánh chất lượng thông tin mà An và Minh thu nhận được khi liên hệ với nông trại.",
            "Vận dụng (Trang 11): Tìm thông tin về chiếc máy tính điện tử đầu tiên trên thế giới và đánh giá chất lượng thông tin."
        ],
        answer_hint_info=[
            "Vận dụng (Máy tính đầu tiên): Internet đưa ra nhiều kết quả (ENIAC 1946, ABC 1942, Colossus 1943) do khác nhau về thời điểm lên ý tưởng, chế tạo bí mật quân sự hay công bố đại chúng.",
            "Truy cập website VietTeach để làm bài trắc nghiệm 3 dạng có hệ thống chấm điểm tự động tức thì.",
            "Rèn luyện kĩ năng: Luôn kiểm tra ngày cập nhật và đối chiếu ít nhất 2 nguồn tin độc lập trước khi ra quyết định."
        ],
        page_num=11
    )

    # 12. Slide Tổng kết & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "Chất lượng thông tin quan trọng hơn số lượng thông tin; thông tin chất lượng cao là cơ sở đưa ra quyết định đúng đắn.",
            "4 tiêu chí vàng đánh giá chất lượng thông tin: Tính mới (cập nhật), Tính chính xác, Tính đầy đủ, Tính sử dụng được.",
            "Phân biệt rõ: Nguồn tin cậy (xuất xứ uy tín) khác với Chất lượng thông tin (độ hữu ích trong hoàn cảnh cụ thể).",
            "Cảnh giác trước quảng cáo KOL; luôn đối chiếu nguồn tin chéo và kiểm tra kĩ thời hạn chót khi làm hồ sơ."
        ],
        self_study_tasks=[
            "Ghi nhớ 4 tiêu chí đánh giá chất lượng thông tin vào sổ tay Tin học.",
            "Hoàn thành các bài tập Luyện tập và Vận dụng SGK Trang 11 vào vở bài tập.",
            "Chuẩn bị bài học tiếp theo: Bài 3: Thực hành đánh giá chất lượng thông tin (SGK Trang 12)."
        ],
        page_num=12
    )

    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-09")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "bai-02-thong-tin-trong-giai-quyet-van-de.pptx")
    engine.save(out_file)
    print(f"Successfully generated PPTX: {out_file}")

if __name__ == "__main__":
    create_lop09_bai02_presentation()
