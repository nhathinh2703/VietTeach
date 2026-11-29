# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 17: Biến và lệnh gán (Tin học 10 KNTT)
"""

import os
from vietteach_slide_engine import VietTeachSlideEngine

def create_bai17_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 17",
        lesson_title="BIẾN VÀ LỆNH GÁN",
        topic_title="CHỦ ĐỀ 5: GIẢI QUYẾT VẤN ĐỀ VỚI SỰ TRỢ GIÚP CỦA MÁY TÍNH"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Biết được khái niệm biến, vai trò của biến trong chương trình máy tính.",
            "Nắm vững các quy tắc đặt tên biến hợp lệ trong Python và các từ khóa cần tránh.",
            "Hiểu cú pháp và cơ chế hoạt động của câu lệnh gán giá trị cho biến (<tên biến> = <biểu thức>).",
            "Nhận biết được kiểu dữ liệu tự động của biến (số nguyên, số thực, xâu kí tự, lôgic)."
        ],
        skills_list=[
            "Khai báo và khởi tạo biến đúng quy tắc trong môi trường Python IDLE.",
            "Sử dụng thành thạo câu lệnh gán đơn và câu lệnh gán đồng thời nhiều biến (x, y = a, b).",
            "Viết được chương trình có sử dụng biến để giải quyết bài toán tính toán thực tế."
        ],
        qualities_list=[
            "Rèn luyện thói quen đặt tên biến khoa học, có ý nghĩa và dễ đọc hiểu.",
            "Tác phong lập trình cẩn thận, chính xác và kiên trì khi xử lý biểu thức."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text=(
            "Trong một trò chơi điện tử, điểm số (Score) của người chơi liên tục tăng lên mỗi khi vượt qua chướng ngại vật.\n\n"
            "Tương tự, mức máu (HP), tọa độ nhân vật (X, Y) cũng thay đổi không ngừng theo từng thao tác điều khiển.\n\n"
            "Làm thế nào để máy tính có thể 'ghi nhớ' và 'cập nhật' những giá trị luôn thay đổi này trong bộ nhớ suốt quá trình trò chơi đang chạy?"
        ),
        question_text="Trong lập trình, công cụ nào giúp ta lưu trữ các giá trị có thể thay đổi?",
        options_list=[
            "A. Chỉ có thể in trực tiếp ra màn hình chứ không lưu được trong bộ nhớ.",
            "B. Sử dụng Biến (Variable) - một vùng nhớ được đặt tên để lưu trữ dữ liệu.",
            "C. Bắt buộc phải tắt máy tính rồi mở lại mỗi khi điểm số thay đổi.",
            "D. Dùng một tệp văn bản Word lưu thủ công ngoài màn hình Desktop."
        ],
        page_num=3
    )

    # 4. Slide Khám phá 1: Khái niệm biến và quy tắc đặt tên biến
    engine.add_content_comparison_slide(
        title="1. BIẾN VÀ QUY TẮC ĐẶT TÊN BIẾN TRONG PYTHON",
        left_title="📦 KHÁI NIỆM BIẾN (VARIABLE)",
        left_points=[
            "Biến là tên gọi của một vùng nhớ trong bộ máy tính, được sử dụng để lưu trữ giá trị (dữ liệu).",
            "Giá trị lưu trữ trong biến có thể thay đổi được trong quá trình thực thi chương trình.",
            "Trong Python, biến được tạo ra ngay tại thời điểm ta gán giá trị cho nó lần đầu tiên (không cần khai báo trước kiểu dữ liệu)."
        ],
        right_title="⚠️ 4 QUY TẮC ĐẶT TÊN BIẾN HỢP LỆ",
        right_points=[
            "1. Chỉ gồm: chữ cái (a-z, A-Z), chữ số (0-9) và dấu gạch dưới (_).",
            "2. KHÔNG được bắt đầu bằng chữ số (Ví dụ sai: 1x, 2ngay; Đúng: x1, ngay2).",
            "3. KHÔNG chứa dấu cách và ký tự đặc biệt (!, @, #, $, %, -, +...).",
            "4. KHÔNG trùng với các từ khóa của Python (như print, if, for, while, def...).",
            "Lưu ý: Python phân biệt hoa/thường (diem, Diem, DIEM là 3 biến khác nhau)."
        ],
        page_num=4
    )

    # 5. Slide Khám phá 2: Câu lệnh gán và cơ chế hoạt động
    engine.add_content_comparison_slide(
        title="2. CÂU LỆNH GÁN GIÁ TRỊ VÀ PHÉP GÁN ĐỒNG THỜI",
        left_title="📝 CÂU LỆNH GÁN ĐƠN",
        left_points=[
            "Cú pháp: <tên biến> = <biểu thức>",
            "Cơ chế: Máy tính tính toán giá trị của biểu thức ở VẾ PHẢI trước, sau đó gán kết quả thu được vào biến ở VẾ TRÁI.",
            "Ví dụ:\n  x = 10\n  y = x + 5  (y nhận giá trị 15)\n  x = x + 1  (tăng x lên 1 đơn vị, x thành 11)",
            "Dấu '=' ở đây là phép gán, KHÔNG PHẢI dấu bằng so sánh trong toán học."
        ],
        right_title="⚡ PHÉP GÁN ĐỒNG THỜI (MULTIPLE ASSIGNMENT)",
        right_points=[
            "Cú pháp: <biến 1>, <biến 2> = <biểu thức 1>, <biểu thức 2>",
            "Python hỗ trợ gán cùng lúc nhiều giá trị cho nhiều biến trên 1 dòng lệnh.",
            "Ví dụ:\n  x, y = 5, 8\n  chieudai, chieurong = 20, 15",
            "Đặc biệt: Hoán đổi giá trị 2 biến cực kỳ ngắn gọn mà không cần biến tạm:\n  x, y = y, x"
        ],
        page_num=5
    )

    # 6. Slide Khám phá 3: Kiểu dữ liệu của biến
    engine.add_content_comparison_slide(
        title="3. CÁC KIỂU DỮ LIỆU CƠ BẢN VÀ HÀM TYPE()",
        left_title="🔢 4 KIỂU DỮ LIỆU CĂN BẢN TRONG PYTHON",
        left_points=[
            "Số nguyên (int): Ví dụ 10, -5, 2026...",
            "Số thực (float): Số có phần thập phân, ví dụ 3.14, 2.5, -0.75... (Lưu ý: phép chia / luôn cho kết quả float).",
            "Xâu kí tự (str): Đặt trong cặp dấu nháy đơn hoặc kép, ví dụ 'VietTeach', \"Lop 10\".",
            "Lôgic (bool): Chỉ nhận 1 trong 2 giá trị True hoặc False."
        ],
        right_title="🔍 KIỂM TRA KIỂU DỮ LIỆU BẰNG TYPE()",
        right_points=[
            "Hàm type(<tên biến>) dùng để kiểm tra kiểu dữ liệu hiện tại của biến.",
            "Ví dụ trên Shell:\n  >>> x = 25\n  >>> type(x) ➔ <class 'int'>\n  >>> diem = 8.5\n  >>> type(diem) ➔ <class 'float'>\n  >>> ten = 'Lan'\n  >>> type(ten) ➔ <class 'str'>"
        ],
        page_num=6
    )

    # 7. Slide Code Demo: Thao tác biến trên Shell
    engine.add_code_terminal_slide(
        title="4. DEMO: KHAI BÁO VÀ THAO TÁC VỚI BIẾN TRÊN PYTHON SHELL",
        code_snippet=(
            ">>> a = 15\n"
            ">>> b = 4\n"
            ">>> tong = a + b\n"
            ">>> hieu = a - b\n"
            ">>> tich = a * b\n"
            ">>> thuong = a / b\n"
            ">>> print('Tong:', tong, 'Hieu:', hieu)\n"
            "Tong: 19 Hieu: 11\n"
            ">>> print('Tich:', tich, 'Thuong:', thuong)\n"
            "Tich: 60 Thuong: 3.75"
        ),
        explanation_list=[
            "Khởi tạo: Biến a nhận giá trị 15, biến b nhận giá trị 4.",
            "Tính toán: Các biến tong, hieu, tich, thuong nhận kết quả của các phép toán tương ứng.",
            "Phép chia /: Luôn trả về kiểu số thực float (15 / 4 = 3.75).",
            "In nhiều biến: Dùng dấu phẩy trong print() để in các xâu chú thích xen kẽ giá trị của các biến."
        ],
        output_text="Tong: 19 Hieu: 11\nTich: 60 Thuong: 3.75",
        page_num=7
    )

    # 8. Slide Code Demo 2: Kĩ thuật hoán đổi giá trị 2 biến
    engine.add_code_terminal_slide(
        title="5. KĨ THUẬT: ĐỔI GIÁ TRỊ 2 BIẾN (TRUYỀN THỐNG VS PYTHONIC)",
        code_snippet=(
            "# Cach 1: Dung bien tam (Truyen thong)\n"
            "x = 5\n"
            "y = 10\n"
            "tam = x\n"
            "x = y\n"
            "y = tam\n"
            "print('Cach 1: x =', x, 'y =', y)\n\n"
            "# Cach 2: Pythonic (Dung phep gan dong thoi)\n"
            "a = 5\n"
            "b = 10\n"
            "a, b = b, a\n"
            "print('Cach 2: a =', a, 'b =', b)"
        ),
        explanation_list=[
            "Bài toán: Cho x = 5, y = 10. Hãy đổi giá trị để x = 10, y = 5.",
            "Sai lầm phổ biến: Gõ x = y rồi y = x ➔ x thành 10, sau đó y nhận x (vừa thành 10) ➔ Cả 2 biến đều thành 10!",
            "Cách 1 (Ngôn ngữ khác): Bắt buộc dùng biến tạm (tam) để 'cất tạm' giá trị cũ của x.",
            "Cách 2 (Python độc đáo): Cú pháp gán đồng thời a, b = b, a thực hiện tráo đổi tức thời, ngắn gọn và không cần biến phụ!"
        ],
        output_text="Cach 1: x = 10 y = 5\nCach 2: a = 10 b = 5",
        page_num=8
    )

    # 9. Slide Câu hỏi tương tác 1
    engine.add_quiz_slide(
        quiz_type="CÂU HỎI TƯƠNG TÁC 1: NHẬN DIỆN TÊN BIẾN HỢP LỆ",
        question_text="Trong các tên biến sau, tên biến nào là HỢP LỆ trong ngôn ngữ Python?",
        options_dict={
            "A": "2_ngay_hoc (Bắt đầu bằng chữ số 2)",
            "B": "diem-so (Có chứa dấu gạch ngang)",
            "C": "tong_so_luong (Chứa chữ cái và dấu gạch dưới)",
            "D": "lop 10A (Có chứa dấu cách)"
        },
        correct_key="C",
        explanation="Tên biến tong_so_luong hoàn toàn hợp lệ vì chỉ gồm chữ cái và dấu gạch dưới, không chứa ký tự đặc biệt, dấu cách hay bắt đầu bằng số.",
        page_num=9
    )

    # 10. Slide Câu hỏi tương tác 2: Dự đoán output lệnh gán
    engine.add_quiz_slide(
        quiz_type="CÂU HỎI TƯƠNG TÁC 2: DỰ ĐOÁN GIÁ TRỊ BIẾN SAU PHÉP GÁN",
        question_text="Cho các lệnh sau: a = 5; b = 3; a = a + b; b = a - b. Sau khi thực hiện, giá trị của biến a và b lần lượt là bao nhiêu?",
        options_dict={
            "A": "a = 8 và b = 5",
            "B": "a = 8 và b = 3",
            "C": "a = 5 và b = 3",
            "D": "a = 8 và b = 2"
        },
        correct_key="A",
        explanation="Dòng 3: a = a + b = 5 + 3 = 8. Dòng 4: b = a - b = 8 - 3 = 5. Do đó kết quả là a = 8 và b = 5.",
        page_num=10
    )

    # 11. Slide Thực hành tại phòng máy
    engine.add_content_comparison_slide(
        title="6. NHIỆM VỤ THỰC HÀNH TẠI PHÒNG MÁY (HANDS-ON LAB)",
        left_title="🎯 NHIỆM VỤ 1: THAO TÁC TRÊN SHELL (10 PHÚT)",
        left_points=[
            "Khởi động IDLE, khai báo biến họ tên: hoten = 'Nguyen Van An'.",
            "Khai báo điểm 3 môn: toan = 8.5, van = 7.5, tin = 9.0.",
            "Tính điểm trung bình: dtb = (toan + van + tin) / 3.",
            "In ra màn hình thông báo: 'Điểm trung bình của bạn An là: ...'.",
            "Dùng hàm type(dtb) để kiểm tra kiểu dữ liệu."
        ],
        right_title="🎯 NHIỆM VỤ 2: VIẾT TỆP .PY TÍNH TIỀN ĐIỆN THOẠI (15 PHÚT)",
        right_points=[
            "Mở cửa sổ soạn thảo mới (Ctrl + N).",
            "Soạn chương trình tính tiền mua thiệp mừng năm mới:",
            "  dongia = 8500\n  soluong = 15\n  sotien = dongia * soluong",
            "In hóa đơn thanh toán đẹp mắt gồm: Đơn giá, Số lượng, Thành tiền.",
            "Lưu tệp: tinh_tien_thiep.py và nhấn F5 chạy thử."
        ],
        page_num=11
    )

    # 12. Slide Bài tập về nhà theo SBT
    engine.add_sbt_homework_slide(
        sbt_page_info="SBT Tin học 10 KNTT • Trang 36-37",
        exercise_items=[
            "17.1: Xác định các tên biến hợp lệ trong Python.",
            "17.2: Xác định kiểu dữ liệu và giá trị biến sau phép gán.",
            "17.3, 17.4, 17.5: Dự đoán giá trị a, b sau các phép gán số và xâu.",
            "17.6: Viết lệnh tính biểu thức toán học phức tạp có căn bậc hai (**0.5).",
            "17.7 & 17.8: Viết chương trình tính tiền mua thiệp năm mới.",
            "17.9: Phân tích nguyên tắc đặt tên biến có ý nghĩa (diện tích hình thang).",
            "17.10: Phát hiện các lỗi cú pháp trong đoạn mã nguồn.",
            "17.11: Đánh giá thuật toán đổi giá trị 2 biến của Bình và An.",
            "17.12: Viết chương trình đổi số giây thành ngày, giờ, phút, giây."
        ],
        answer_hint_info=[
            "Đáp án của tác giả viết sách: Xem tại Trang 102 - 103 của Sách bài tập.",
            "Bài giảng tương tác trực tuyến VietTeach: Mở mục 8 trên trang web bài học để tra cứu lời giải chi tiết ẩn/hiện từng câu.",
            "Khuyến khích học sinh tự giải vào vở bài tập trước khi đối chiếu đáp án."
        ],
        page_num=12
    )

    # 13. Slide Tóm tắt & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "Biến là vùng nhớ được đặt tên dùng để lưu trữ dữ liệu có thể thay đổi.",
            "Quy tắc tên biến: Chỉ gồm chữ cái, chữ số và '_'; không bắt đầu bằng số; không có dấu cách; không trùng từ khóa.",
            "Cú pháp gán: <tên biến> = <biểu thức> (tính vế phải trước rồi nạp vào vế trái).",
            "Python tự động nhận diện kiểu dữ liệu (int, float, str, bool) và hỗ trợ gán đồng thời: x, y = y, x."
        ],
        self_study_tasks=[
            "Hoàn thành toàn bộ 12 bài tập trong Sách bài tập (Bài 17.1 đến 17.12).",
            "Mở cổng học tập trực tuyến VietTeach làm các bài tập tương tác của Bài 17.",
            "Xem lại Sơ đồ tư duy Bài 17 trên trang mindmaps.html.",
            "Đọc trước Bài 18: 'Các lệnh vào ra đơn giản' trong SGK Tin học 10."
        ],
        page_num=13
    )

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-17-bien-va-lenh-gan.pptx")
    engine.save(out_path)
    return out_path

if __name__ == "__main__":
    create_bai17_presentation()
