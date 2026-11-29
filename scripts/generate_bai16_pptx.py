# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 16: Ngôn ngữ lập trình bậc cao và Python
"""

import os
from vietteach_slide_engine import VietTeachSlideEngine

def create_bai16_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 16",
        lesson_title="NGÔN NGỮ LẬP TRÌNH BẬC CAO VÀ PYTHON",
        topic_title="CHỦ ĐỀ 5: GIẢI QUYẾT VẤN ĐỀ VỚI SỰ TRỢ GIÚP CỦA MÁY TÍNH"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu (Yêu cầu cần đạt)
    engine.add_objectives_slide(
        knowledge_list=[
            "Biết được khái niệm ngôn ngữ lập trình bậc cao và phân biệt được với ngôn ngữ máy, hợp ngữ.",
            "Hiểu được vai trò của chương trình dịch, phân biệt cơ chế biên dịch và thông dịch.",
            "Nắm được các đặc điểm nổi bật của ngôn ngữ Python và các môi trường làm việc."
        ],
        skills_list=[
            "Khởi động được môi trường lập trình Python (IDLE).",
            "Sử dụng thành thạo chế độ tương tác (Interactive Shell >>>) để thực hiện các phép tính và lệnh đơn giản.",
            "Tạo, lưu và chạy được tệp chương trình Python (.py) ở chế độ soạn thảo."
        ],
        qualities_list=[
            "Hình thành tư duy giải quyết vấn đề khoa học, rèn luyện tính cẩn thận, chính xác khi gõ lệnh.",
            "Khơi gợi niềm đam mê sáng tạo công nghệ và tinh thần tự học lập trình."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text=(
            "Con người sử dụng ngôn ngữ tự nhiên (tiếng Việt, tiếng Anh...) để giao tiếp với nhau.\n\n"
            "Máy tính điện tử chỉ hiểu được các tín hiệu điện dạng nhị phân gồm các số 0 và 1 (Ngôn ngữ máy).\n\n"
            "Làm thế nào để con người có thể 'ra lệnh' cho máy tính thực hiện những công việc phức tạp một cách thuận tiện nhất mà không phải viết hàng triệu con số 0 và 1?"
        ),
        question_text="Theo em, giải pháp tối ưu ở đây là gì?",
        options_list=[
            "A. Bắt buộc con người phải học và viết toàn bộ lệnh bằng dãy bit 0 và 1.",
            "B. Chế tạo máy tính có khả năng nghe hiểu trực tiếp mọi tiếng nói tự nhiên mà không cần phần mềm.",
            "C. Tạo ra một ngôn ngữ lập trình gần gũi với con người, sau đó dùng một phần mềm đặc biệt để dịch sang mã máy.",
            "D. Chỉ sử dụng chuột bấm mà không cần bất kỳ câu lệnh nào."
        ],
        page_num=3
    )

    # 4. Slide Khám phá 1: Các thế hệ ngôn ngữ lập trình
    engine.add_content_comparison_slide(
        title="1. CÁC THẾ HỆ NGÔN NGỮ LẬP TRÌNH (TỪ MÃ MÁY ĐẾN BẬC CAO)",
        left_title="🖥️ NGÔN NGỮ MÁY & HỢP NGỮ",
        left_points=[
            "Ngôn ngữ máy (Machine Language): Là ngôn ngữ duy nhất máy tính có thể hiểu và thực thi trực tiếp, gồm các dãy số nhị phân (0 và 1).",
            "Nhược điểm ngôn ngữ máy: Vô cùng khó nhớ, khó viết, dễ nhầm lẫn và phụ thuộc hoàn toàn vào cấu trúc phần cứng của từng loại máy.",
            "Hợp ngữ (Assembly): Ra đời nhằm khắc phục một phần ngôn ngữ máy, sử dụng các từ viết tắt tiếng Anh (như ADD, SUB, MOV, JMP).",
            "Hợp ngữ cần chương trình Assembler để dịch sang mã máy, vẫn còn phụ thuộc nhiều vào phần cứng."
        ],
        right_title="🚀 NGÔN NGỮ BẬC CAO (HIGH-LEVEL LANGUAGE)",
        right_points=[
            "Khái niệm: Là ngôn ngữ có cú pháp gần gũi với ngôn ngữ tự nhiên (đặc biệt là tiếng Anh) và ngôn ngữ toán học.",
            "Độc lập phần cứng: Một chương trình viết bằng ngôn ngữ bậc cao có thể chạy được trên nhiều loại máy tính khác nhau.",
            "Dễ đọc, dễ hiểu, dễ sửa lỗi: Năng suất lập trình tăng gấp hàng chục lần so với hợp ngữ.",
            "Ví dụ tiêu biểu: Python, C/C++, Java, C#, Pascal, JavaScript...",
            "Yêu cầu: Cần có 'Chương trình dịch' để chuyển đổi sang mã máy."
        ],
        page_num=4
    )

    # 5. Slide Khám phá 2: So sánh Biên dịch và Thông dịch
    engine.add_content_comparison_slide(
        title="2. CHƯƠNG TRÌNH DỊCH: TRÌNH BIÊN DỊCH VS TRÌNH THÔNG DỊCH",
        left_title="⚙️ TRÌNH BIÊN DỊCH (COMPILER)",
        left_points=[
            "Cơ chế: Dịch toàn bộ mã nguồn chương trình thành tệp mã máy (thường là file thực thi .exe) trong một lần.",
            "Quá trình: Mã nguồn ➔ Biên dịch ➔ Tệp thực thi độc lập ➔ Chạy chương trình.",
            "Ưu điểm: Tốc độ thực thi của chương trình sau khi dịch cực kỳ nhanh và tối ưu bộ nhớ.",
            "Nhược điểm: Phải sửa hết mọi lỗi cú pháp thì mới tạo được file mã máy để chạy.",
            "Đại diện: C, C++, Rust, Go, Pascal..."
        ],
        right_title="🐍 TRÌNH THÔNG DỊCH (INTERPRETER)",
        right_points=[
            "Cơ chế: Đọc, dịch và thực thi trực tiếp từng dòng lệnh của chương trình một cách tuần tự.",
            "Quá trình: Đọc dòng 1 ➔ Dịch & Chạy ➔ Đọc dòng 2 ➔ Dịch & Chạy... đến khi gặp lỗi thì dừng lại.",
            "Ưu điểm: Cực kỳ thuận tiện cho việc học tập, thử nghiệm ý tưởng, gỡ lỗi (debug) nhanh chóng.",
            "Nhược điểm: Tốc độ thực thi chậm hơn chương trình biên dịch.",
            "Đại diện: Python, JavaScript, PHP, Ruby..."
        ],
        page_num=5
    )

    # 6. Slide Khám phá 3: Giới thiệu ngôn ngữ lập trình Python
    engine.add_content_comparison_slide(
        title="3. GIỚI THIỆU NGÔN NGỮ LẬP TRÌNH PYTHON",
        left_title="🌟 ĐẶC ĐIỂM NỔI BẬT CỦA PYTHON",
        left_points=[
            "Tác giả: Do Guido van Rossum (Hà Lan) sáng tạo và phát hành lần đầu năm 1991.",
            "Cú pháp sáng sủa, ngắn gọn: Lược bỏ các dấu chấm phẩy (;) rườm rà, dùng thụt lề (Indentation) để phân khối lệnh.",
            "Mã nguồn mở và miễn phí: Cộng đồng phát triển toàn cầu vô cùng mạnh mẽ.",
            "Đa nền tảng: Chạy mượt mà trên Windows, macOS, Linux, Android, iOS, Raspberry Pi.",
            "Thư viện khổng lồ: Hàng trăm nghìn thư viện có sẵn hỗ trợ mọi lĩnh vực."
        ],
        right_title="💼 CÁC LĨNH VỰC ỨNG DỤNG HÀNG ĐẦU",
        right_points=[
            "Trí tuệ nhân tạo & Máy học (AI/ML): TensorFlow, PyTorch, Scikit-learn (ChatGPT, nhận diện khuôn mặt...).",
            "Khoa học dữ liệu (Data Science): Phân tích số liệu, thống kê, trực quan hóa biểu đồ (Pandas, NumPy, Matplotlib).",
            "Phát triển ứng dụng Web: Django, Flask, FastAPI.",
            "Tự động hóa tác vụ (Automation & Scripting): Xử lý file Excel, cào dữ liệu web tự động.",
            "Giáo dục: Ngôn ngữ lý tưởng số 1 thế giới để nhập môn khoa học máy tính."
        ],
        page_num=6
    )

    # 7. Slide Code Demo: Hai chế độ làm việc trong Python IDLE
    engine.add_code_terminal_slide(
        title="4. MÔI TRƯỜNG LÀM VIỆC: CHẾ ĐỘ TƯƠNG TÁC (SHELL >>>)",
        code_snippet=(
            ">>> print('Xin chao VietTeach - Tin hoc 10!')\n"
            "Xin chao VietTeach - Tin hoc 10!\n"
            ">>> 2026 + 24\n"
            "2050\n"
            ">>> 100 / 4\n"
            "25.0\n"
            ">>> print('Dien tich hinh chu nhat la:', 15 * 8)\n"
            "Dien tich hinh chu nhat la: 120"
        ),
        explanation_list=[
            "Dấu nhắc lệnh (Prompt) '>>>': Báo hiệu Python đã sẵn sàng nhận lệnh từ người dùng.",
            "Chế độ tương tác (Interactive Mode): Khi nhấn Enter, Python thông dịch và hiển thị kết quả ngay tức khắc.",
            "Máy tính bỏ túi siêu cấp: Có thể gõ trực tiếp các biểu thức toán học (+, -, *, /) để tính toán mà không cần câu lệnh phức tạp.",
            "Hàm print(): Dùng để xuất dữ liệu (chữ, số, kết quả tính toán) ra màn hình.",
            "Hạn chế: Các lệnh gõ ở chế độ này sẽ mất đi khi đóng cửa sổ Shell."
        ],
        output_text="Xin chao VietTeach - Tin hoc 10!\n2050\n25.0\nDien tich hinh chu nhat la: 120",
        page_num=7
    )

    # 8. Slide Code Demo 2: Chế độ soạn thảo (.py Script Mode)
    engine.add_code_terminal_slide(
        title="5. CHẾ ĐỘ SOẠN THẢO (SCRIPT MODE - TỆP CHƯƠNG TRÌNH .PY)",
        code_snippet=(
            "# Chuong trinh tinh chi phi mua vo hoc sinh\n"
            "# File: tinh_tien.py\n\n"
            "so_luong = 15\n"
            "don_gia = 8500\n"
            "tong_tien = so_luong * don_gia\n\n"
            "print('--- HOA DON TIEN VO ---')\n"
            "print('So luong tap vo:', so_luong)\n"
            "print('Don gia moi quyen:', don_gia, 'dong')\n"
            "print('Tong thanh toan:', tong_tien, 'dong')"
        ),
        explanation_list=[
            "Cách mở: Trong IDLE chọn File ➔ New File (Ctrl + N).",
            "Đặc điểm: Cho phép viết chương trình hoàn chỉnh gồm nhiều dòng lệnh.",
            "Lưu tệp: Bắt buộc lưu tệp có phần mở rộng là .py (File ➔ Save, Ctrl + S).",
            "Chạy chương trình: Nhấn phím F5 (hoặc chọn Run ➔ Run Module).",
            "Ưu điểm vượt trội: Lưu trữ được mã nguồn lâu dài để tái sử dụng, chỉnh sửa và chia sẻ cho người khác."
        ],
        output_text="--- HOA DON TIEN VO ---\nSo luong tap vo: 15\nDon gia moi quyen: 8500 dong\nTong thanh toan: 127500 dong",
        page_num=8
    )

    # 9. Slide Câu hỏi tương tác 1: Dự đoán output
    engine.add_quiz_slide(
        quiz_type="CÂU HỎI TƯƠNG TÁC 1: DỰ ĐOÁN KẾT QUẢ OUTPUT",
        question_text="Trong cửa sổ Python Shell, nếu ta gõ lệnh sau rồi nhấn Enter: print(12 + 8, 'nam', 2026) thì màn hình sẽ xuất hiện kết quả gì?",
        options_dict={
            "A": "12 + 8 nam 2026",
            "B": "20 nam 2026",
            "C": "20nam2026 (viết liền không dấu cách)",
            "D": "Báo lỗi cú pháp SyntaxError"
        },
        correct_key="B",
        explanation="Biểu thức 12 + 8 được Python tính toán ra giá trị 20. Khi truyền nhiều giá trị cách nhau bởi dấu phẩy trong hàm print(), Python tự động chèn thêm một khoảng trắng giữa các giá trị đó.",
        page_num=9
    )

    # 10. Slide Câu hỏi tương tác 2: Trắc nghiệm kiến thức
    engine.add_quiz_slide(
        quiz_type="CÂU HỎI TƯƠNG TÁC 2: CƠ CHẾ DỊCH CỦA PYTHON",
        question_text="Phát biểu nào sau đây là ĐÚNG NHẤT khi nói về ngôn ngữ lập trình Python?",
        options_dict={
            "A": "Python là ngôn ngữ máy nên máy tính có thể chạy trực tiếp mà không cần cài đặt phần mềm nào.",
            "B": "Python là ngôn ngữ biên dịch giống như C/C++, bắt buộc dịch toàn bộ chương trình thành file .exe mới chạy.",
            "C": "Python là ngôn ngữ bậc cao sử dụng trình thông dịch, dịch và thực thi từng dòng lệnh tuần tự.",
            "D": "Mọi lệnh viết trong Python đều phải kết thúc bằng dấu chấm phẩy (;)."
        },
        correct_key="C",
        explanation="Python là ngôn ngữ lập trình bậc cao thông dịch (interpreted language). Nó sử dụng Python Interpreter để dịch và thực thi mã nguồn dòng theo dòng mà không cần tạo file nhị phân độc lập.",
        page_num=10
    )

    # 11. Slide Thực hành tại phòng máy
    engine.add_content_comparison_slide(
        title="6. NHIỆM VỤ THỰC HÀNH TẠI PHÒNG MÁY (HANDS-ON LAB)",
        left_title="🎯 NHIỆM VỤ 1: CHẾ ĐỘ TƯƠNG TÁC (10 PHÚT)",
        left_points=[
            "Khởi động phần mềm Python IDLE trên máy tính.",
            "Tại dấu nhắc >>>, thực hiện in dòng chữ: 'Xin chao VietTeach, em bat dau hoc lap trinh Python!'.",
            "Thực hiện các phép tính số học trực tiếp:\n  + 2026 * 5\n  + (15 + 35) / 2\n  + 2 ** 10 (Lũy thừa 2 mũ 10)",
            "Quan sát kết quả hiển thị ngay lập tức trên màn hình."
        ],
        right_title="🎯 NHIỆM VỤ 2: CHẾ ĐỘ SOẠN THẢO (15 PHÚT)",
        right_points=[
            "Trong IDLE, mở cửa sổ soạn thảo mới (Ctrl + N).",
            "Soạn thảo chương trình tính diện tích hình chữ nhật có chiều dài 20m và chiều rộng 12m.",
            "In ra màn hình thông báo rõ ràng gồm: Chiều dài, Chiều rộng và Diện tích tính được.",
            "Lưu tệp với tên: hinh_chu_nhat.py vào thư mục học tập của em.",
            "Nhấn phím F5 để chạy và kiểm tra kết quả."
        ],
        page_num=11
    )

    # 12. Slide Bài tập về nhà theo Sách bài tập (SBT)
    engine.add_sbt_homework_slide(
        sbt_page_info="SBT Tin học 10 KNTT • Trang 34-35",
        exercise_items=[
            "16.1: Khái niệm ngôn ngữ lập trình (Trắc nghiệm).",
            "16.2: Khái niệm chương trình dịch (Trắc nghiệm).",
            "16.3: Tìm hiểu thông tin lịch sử ngôn ngữ Python trên Internet.",
            "16.4 & 16.5: Dự đoán kết quả thực thi đoạn mã a + b và a - b.",
            "16.6: Xác định kết quả và kiểu dữ liệu của các biểu thức Python.",
            "16.7 & 16.8: Dự đoán kết quả in dữ liệu với hàm print().",
            "16.9: Viết lệnh in biểu thức tích và xâu thông báo.",
            "16.10: Viết chương trình in bảng nhân 7 với các số nhỏ hơn 10."
        ],
        answer_hint_info=[
            "Đáp án của tác giả viết sách: Xem tại Trang 101 của Sách bài tập.",
            "Bài giảng tương tác trực tuyến VietTeach: Mở mục 8 trên trang web bài học để tra cứu lời giải ẩn/hiện tức thì.",
            "Tự giác làm bài tập vào vở trước khi đối chiếu đáp án để nắm vững bản chất ngôn ngữ Python."
        ],
        page_num=12
    )

    # 13. Slide Tóm tắt & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "Ngôn ngữ bậc cao có cú pháp gần gũi với tiếng Anh, giúp con người dễ học, dễ lập trình và độc lập với phần cứng.",
            "Chương trình dịch gồm 2 loại: Trình biên dịch (dịch cả tệp) và Trình thông dịch (dịch từng dòng lệnh).",
            "Python là ngôn ngữ bậc cao thông dịch, cú pháp ngắn gọn, dễ hiểu, đa nền tảng và có thư viện vô cùng phong phú.",
            "Hai chế độ làm việc trong Python IDLE:\n  • Chế độ tương tác (Shell >>>): Thử nghiệm nhanh, xem kết quả tức thì.\n  • Chế độ soạn thảo (Script .py): Viết chương trình nhiều dòng, lưu trữ lâu dài."
        ],
        self_study_tasks=[
            "Hoàn thành toàn bộ 10 bài tập trong Sách bài tập (Bài 16.1 đến 16.10).",
            "Cài đặt Python 3.x trên máy tính cá nhân ở nhà (truy cập https://python.org).",
            "Mở cổng học tập trực tuyến VietTeach làm lại các câu hỏi tương tác của Bài 16.",
            "Xem lại Sơ đồ tư duy Bài 16 trên trang mindmaps.html.",
            "Đọc trước Bài 17: 'Biến và lệnh gán' trong SGK Tin học 10."
        ],
        page_num=13
    )

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-16-ngon-ngu-lap-trinh-bac-cao-va-python.pptx")
    engine.save(out_path)
    return out_path

if __name__ == "__main__":
    create_bai16_presentation()
