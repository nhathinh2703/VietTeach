# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 23: Một số lệnh làm việc với dữ liệu danh sách (Tin học 10 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_bai23_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 23",
        lesson_title="MỘT SỐ LỆNH LÀM VIỆC VỚI DỮ LIỆU DANH SÁCH",
        topic_title="CHỦ ĐỀ 5: GIẢI QUYẾT VẤN ĐỀ VỚI SỰ TRỢ GIÚP CỦA MÁY TÍNH (PYTHON)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Biết và sử dụng thành thạo toán tử in để kiểm tra sự tồn tại của một phần tử trong danh sách.",
            "Nắm vững cú pháp, ý nghĩa và cơ chế hoạt động của các phương thức danh sách: append(), insert(), remove(), clear().",
            "Phân biệt rõ ràng giữa việc xoá theo chỉ số (lệnh del A[i]) và xoá theo giá trị (phương thức A.remove(x)).",
            "Hiểu bản chất kiểu dữ liệu phần tử khi kiểm tra với toán tử in (phân biệt số 5 và xâu '5')."
        ],
        skills_list=[
            "Áp dụng phương thức chèn insert() và xoá remove() để xử lý dữ liệu động.",
            "Lập trình tạo dãy số đặc biệt: Dãy số Fibonacci mô hình hoá bài toán sinh sản đàn thỏ.",
            "Lập trình thuật toán tìm kiếm và chèn địa danh, thuật toán xoá phần tử trùng lặp và bài toán mã hoá cổ điển Caesar."
        ],
        qualities_list=[
            "Tư duy logic thuật toán chặt chẽ, lường trước các trường hợp ngoại lệ (ValueError khi remove phần tử không tồn tại).",
            "Cẩn thận, chủ động trong việc kiểm thử mã nguồn với nhiều bộ dữ liệu biên."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text=(
            "Trong phần mềm quản lý học sinh hoặc ứng dụng mua sắm trực tuyến:\n\n"
            "• Khi một học sinh mới chuyển đến lớp, ta cần CHÈN tên bạn đó vào đúng vị trí theo thứ tự bảng chữ cái (không nhất thiết ở cuối).\n"
            "• Khi một bạn chuyển trường hoặc khách hàng hủy một món đồ, ta muốn XOÁ món hàng đó theo TÊN mà không cần quan tâm nó đang ở chỉ số nào.\n"
            "• Khi cần tìm kiếm xem 'Hồ Gươm' đã có trong danh sách du lịch hay chưa để tránh lưu trùng.\n\n"
            "Nếu chỉ dùng phép cộng (+) hoặc lệnh del theo chỉ số thì việc lập trình sẽ rất phức tạp. Python cung cấp các công cụ chuyên dụng nào?"
        ),
        question_text="Trong Python, toán tử nào dùng để kiểm tra một phần tử có nằm trong danh sách hay không?",
        options_list=[
            "A. Toán tử is",
            "B. Toán tử in",
            "C. Toán tử has",
            "D. Toán tử find"
        ],
        page_num=3
    )

    # 4. Slide Khám phá 1: Toán tử in
    engine.add_code_terminal_slide(
        title="1. TOÁN TỬ IN TRONG DANH SÁCH",
        code_snippet=(
            "# Cho danh sách đa kiểu dữ liệu (SBT 23.1)\n"
            "A = [2, 4, '5', 'Hà Nội', 'Việt Nam', 9]\n"
            "\n"
            "# 1. Kiểm tra phần tử có mặt trong A\n"
            "print('4 in A:', 4 in A)                  # True (số 4 có trong A)\n"
            "print('\"Việt Nam\" in A:', 'Việt Nam' in A) # True\n"
            "\n"
            "# 2. Chú ý: Phân biệt KIỂU DỮ LIỆU và PHẦN TỬ ĐỘC LẬP\n"
            "print('5 in A:', 5 in A)                  # False (chỉ có xâu '5', không có số 5)\n"
            "print(\"'Hà' in A:\", 'Hà' in A)            # False ('Hà' chỉ là xâu con của 'Hà Nội')\n"
            "print(\"'9' in A:\", '9' in A)              # False (chỉ có số nguyên 9)"
        ),
        explanation_list=[
            "Cú pháp: <giá trị> in <danh sách> -> Trả về True nếu tìm thấy, ngược lại trả về False.",
            "Phân biệt kiểu: Số 5 khác xâu '5'; số 9 khác xâu '9'.",
            "Lưu ý: Toán tử in trên list chỉ so khớp toàn bộ từng phần tử, không tìm kiếm xâu con bên trong phần tử."
        ],
        output_text="4 in A: True\n\"Việt Nam\" in A: True\n5 in A: False\n'Hà' in A: False\n'9' in A: False",
        page_num=4
    )

    # 5. Slide Khám phá 2: Thêm & Chèn (append vs insert)
    engine.add_content_comparison_slide(
        title="2. CÁC PHƯƠNG THỨC THÊM & CHÈN PHẦN TỬ",
        left_title="📥 PHƯƠNG THỨC APPEND(x)",
        left_points=[
            "Cú pháp: A.append(x)",
            "Chức năng: Thêm trực tiếp phần tử x vào CUỐI danh sách A.",
            "Đặc điểm: Tốc độ cực nhanh, không làm thay đổi vị trí của các phần tử cũ.",
            "Ví dụ:\nA = [1, 2, 3]\nA.append(10)  # A trở thành [1, 2, 3, 10]"
        ],
        right_title="📌 PHƯƠNG THỨC INSERT(i, x)",
        right_points=[
            "Cú pháp: A.insert(i, x)",
            "Chức năng: Chèn phần tử x vào đúng vị trí chỉ số i.",
            "Cơ chế: Phần tử tại chỉ số i và toàn bộ phần tử phía sau tự động dời sang phải 1 vị trí (chỉ số tăng 1).",
            "Ví dụ (SBT 23.8):\nA = [1, 2, -5, 8]\nA.insert(3, 'Số âm')  # Chèn sau -5\n# A trở thành [1, 2, -5, 'Số âm', 8]"
        ],
        page_num=5
    )

    # 6. Slide Khám phá 3: Xoá phần tử (remove vs clear vs del)
    engine.add_content_comparison_slide(
        title="3. CÁC PHƯƠNG THỨC XOÁ: REMOVE(), CLEAR(), DEL",
        left_title="🗑️ REMOVE(x) VÀ CLEAR()",
        left_points=[
            "• A.remove(x): Tìm và xoá phần tử ĐẦU TIÊN có giá trị bằng x trong A.",
            "Lưu ý quan trọng: Nếu x không có trong A, Python sẽ báo lỗi ValueError! Vì vậy nên kết hợp: if x in A: A.remove(x).",
            "• A.clear(): Xoá sạch mọi phần tử trong danh sách, đưa A về danh sách rỗng [].",
            "Sau lệnh clear(), biến A vẫn tồn tại nhưng có len(A) = 0."
        ],
        right_title="⚖️ SO SÁNH REMOVE() VÀ LỆNH DEL",
        right_points=[
            "• del A[i]: Xoá phần tử theo CHỈ SỐ vị trí (biết vị trí, không cần biết giá trị).",
            "• A.remove(x): Xoá phần tử theo GIÁ TRỊ (biết giá trị cần xoá, không cần biết nó ở vị trí nào).",
            "• Xoá trùng lặp (SBT 23.10): Lặp kiểm tra và dùng remove() để xoá các phần tử xuất hiện nhiều lần."
        ],
        page_num=6
    )

    # 7. Slide Ứng dụng kinh điển: Dãy số Fibonacci
    engine.add_code_terminal_slide(
        title="4. BÀI TOÁN KINH ĐIỂN: DÃY FIBONACCI (SBT 23.4)",
        code_snippet=(
            "# Khởi tạo 2 số hạng đầu tiên của dãy Fibonacci\n"
            "Fibonacci = [0, 1]\n"
            "n = int(input('Nhập số tự nhiên n >= 2: '))\n"
            "\n"
            "# Vòng lặp tính từ số hạng thứ 3 (chỉ số 2) đến n\n"
            "i = 2\n"
            "while i <= n:\n"
            "    tiep_theo = Fibonacci[i - 1] + Fibonacci[i - 2]\n"
            "    Fibonacci.append(tiep_theo)  # Thêm số mới vào cuối\n"
            "    i = i + 1\n"
            "\n"
            "print(f'Dãy Fibonacci gồm {n + 1} số đầu tiên:')\n"
            "print(Fibonacci)"
        ),
        explanation_list=[
            "Ý nghĩa thực tế: Mô hình hoá sự phát triển sinh sản đàn thỏ của nhà toán học Leonardo Fibonacci.",
            "Quy luật: Mỗi số hạng (kể từ số thứ 3) bằng tổng của hai số hạng đứng ngay trước nó: F(n) = F(n-1) + F(n-2).",
            "Nhờ phương thức append(), ta dễ dàng mở rộng danh sách liên tục theo vòng lặp."
        ],
        output_text="Nhập số tự nhiên n >= 2: 7\nDãy Fibonacci gồm 8 số đầu tiên:\n[0, 1, 1, 2, 3, 5, 8, 13]",
        page_num=7
    )

    # 8. Slide Ứng dụng thực tế: Quản lý địa danh du lịch
    engine.add_code_terminal_slide(
        title="5. QUẢN LÝ TÌM KIẾM & CHÈN ĐỊA DANH (SBT 23.9)",
        code_snippet=(
            "dia_danh = ['Hồ Gươm', 'Hạ Long', 'Sapa', 'Hội An', 'Phú Quốc']\n"
            "ten = input('Nhập địa danh cần tìm: ')\n"
            "\n"
            "# Kiểm tra bằng toán tử in\n"
            "if ten in dia_danh:\n"
            "    # Xác định vị trí thứ tự bằng chỉ số\n"
            "    vi_tri = dia_danh.index(ten) + 1\n"
            "    print(f'Địa danh \"{ten}\" đã có trong danh sách ở vị trí thứ {vi_tri}.')\n"
            "else:\n"
            "    # Nếu chưa có thì chèn vào cuối danh sách bằng append\n"
            "    dia_danh.append(ten)\n"
            "    print(f'Địa danh \"{ten}\" chưa có. Đã thêm vào cuối danh sách!')\n"
            "print('Danh sách hiện tại:', dia_danh)"
        ),
        explanation_list=[
            "Toán tử in giúp kiểm tra sự tồn tại trong 1 dòng lệnh duy nhất cực kỳ trong sáng.",
            "Nếu tìm thấy: Xác định vị trí thứ tự trong danh sách phục vụ người dùng.",
            "Nếu chưa có: Tự động cập nhật danh sách bằng append(ten)."
        ],
        output_text="Nhập địa danh cần tìm: Mũi Né\nĐịa danh \"Mũi Né\" chưa có. Đã thêm vào cuối danh sách!\nDanh sách hiện tại: ['Hồ Gươm', 'Hạ Long', 'Sapa', 'Hội An', 'Phú Quốc', 'Mũi Né']",
        page_num=8
    )

    # 9. Slide Luyện tập: Câu hỏi trắc nghiệm 1
    engine.add_quiz_slide(
        quiz_type="LUYỆN TẬP NHANH - CÂU HỎI 1",
        question_text="Cho danh sách A = [1, 2, 3, 4]. Sau khi thực hiện lệnh A.insert(2, 99), danh sách A có giá trị là gì?",
        options_dict={
            "A": "[1, 99, 2, 3, 4]",
            "B": "[1, 2, 99, 3, 4]",
            "C": "[1, 2, 3, 99, 4]",
            "D": "[99, 1, 2, 3, 4]"
        },
        correct_key="B",
        explanation="Phương thức insert(2, 99) chèn phần tử 99 vào đúng chỉ số 2 (vị trí thứ 3 trong danh sách). Các phần tử 3, 4 dời sang phải. Kết quả là [1, 2, 99, 3, 4].",
        page_num=9
    )

    # 10. Slide Luyện tập: Câu hỏi trắc nghiệm 2
    engine.add_quiz_slide(
        quiz_type="LUYỆN TẬP NHANH - CÂU HỎI 2 (SBT 23.1)",
        question_text="Cho danh sách A = [2, 4, '5', 'Hà Nội', 'Việt Nam', 9]. Biểu thức nào sau đây cho kết quả True?",
        options_dict={
            "A": "5 in A",
            "B": "'Hà' in A",
            "C": "'9' in A",
            "D": "'Việt Nam' in A"
        },
        correct_key="D",
        explanation="'Việt Nam' là một phần tử có mặt trong danh sách A nên 'Việt Nam' in A trả về True. Các phương án khác sai vì '5' là xâu (không phải số 5), 9 là số (không phải xâu '9'), 'Hà' chỉ là từ con.",
        page_num=10
    )

    # 11. Slide Thực hành tại phòng máy
    engine.add_content_comparison_slide(
        title="6. NHIỆM VỤ THỰC HÀNH TẠI PHÒNG MÁY (HANDS-ON LAB)",
        left_title="🎯 NHIỆM VỤ 1: CHÈN XÂU 'SỐ ÂM' (12 PHÚT)",
        left_points=[
            "Cho dãy số A = [1, 2, -5, 5, 8, -8] (SBT 23.8).",
            "Duyệt qua danh sách, tìm phần tử nhỏ hơn 0 đầu tiên.",
            "Dùng lệnh A.insert(i + 1, 'Số âm') để chèn xâu 'Số âm' ngay sau phần tử âm đầu tiên đó rồi dùng break kết thúc lặp.",
            "Lưu tệp: chen_so_am.py và chạy thử nghiệm."
        ],
        right_title="🎯 NHIỆM VỤ 2: XOÁ ĐỊA DANH TRÙNG LẶP (13 PHÚT)",
        right_points=[
            "Cho danh sách chứa các địa danh bị lặp lại nhiều lần (SBT 23.10): A = ['Hồ Gươm', 'Hồ Gươm', 'Hạ Long', ...]",
            "Viết thuật toán lọc trùng: Giữ lại mỗi địa danh đúng 1 lần duy nhất trong danh sách.",
            "Sử dụng vòng lặp kết hợp phương thức remove() để xoá các bản sao.",
            "Lưu tệp: loc_trung_lap.py và in danh sách sau lọc."
        ],
        page_num=11
    )

    # 12. Slide Bài tập về nhà theo SBT
    engine.add_sbt_homework_slide(
        sbt_page_info="SBT Tin học 10 KNTT • Trang 48-51",
        exercise_items=[
            "23.1: Xác định giá trị logic của toán tử in với đa kiểu dữ liệu.",
            "23.2: Đếm và in số lượng các phần tử lớn hơn 0 trong danh sách số nguyên.",
            "23.3: Tạo danh sách B gồm các số chẵn tách ra từ danh sách A.",
            "23.4: Tạo danh sách n số hạng đầu tiên của Dãy số Fibonacci.",
            "23.5: Mã hoá thông điệp văn bản theo phương pháp tịnh tiến kí tự Caesar.",
            "23.6: Viết chương trình giải mã thông điệp mật mã Caesar.",
            "23.7: Xoá tất cả các phần tử nhỏ hơn 0 trong danh sách bằng remove().",
            "23.8: Dùng lệnh insert() chèn xâu 'Số âm' sau phần tử âm đầu tiên.",
            "23.9: Tìm kiếm địa danh du lịch, in vị trí hoặc thêm mới bằng append().",
            "23.10: Xoá bỏ các phần tử địa danh xuất hiện trùng lặp nhiều lần."
        ],
        answer_hint_info=[
            "Đáp án của tác giả viết sách: Xem tại Trang 120 - 123 của Sách bài tập Tin học 10.",
            "Tra cứu tương tác & Lời giải chi tiết: Mở Mục 8 trên trang web bài giảng VietTeach.",
            "Lưu ý: Hoàn thành bài 23.5 và 23.6 để hiểu ứng dụng danh sách trong bảo mật thông tin."
        ],
        page_num=12
    )

    # 13. Slide Tóm tắt & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "Toán tử in kiểm tra nhanh sự tồn tại của phần tử trong danh sách (True/False).",
            "append(x) thêm vào cuối, insert(i, x) chèn vào vị trí chỉ số i.",
            "remove(x) xoá theo giá trị đầu tiên tìm thấy; clear() xoá sạch toàn bộ danh sách.",
            "Phân biệt rõ: del A[i] (xoá theo chỉ số) và A.remove(x) (xoá theo giá trị)."
        ],
        self_study_tasks=[
            "Hoàn thành toàn bộ 10 bài tập trong Sách bài tập Tin học 10 (Bài 23.1 đến 23.10).",
            "Thử nghiệm mở rộng bài toán mã hoá và giải mã Caesar với khoá k bất kỳ.",
            "Làm bài kiểm tra trắc nghiệm 3 dạng chuẩn GDPT 2018 trên website VietTeach.",
            "Đọc trước Bài 24: 'Xâu kí tự' trong SGK Tin học 10."
        ],
        page_num=13
    )

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-23-mot-so-lenh-lam-viec-voi-du-lieu-danh-sach.pptx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong bai giang PowerPoint tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai23_presentation()
