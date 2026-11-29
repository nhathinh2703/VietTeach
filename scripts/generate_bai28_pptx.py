# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 28: Phạm vi của biến (Tin học 10 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_bai28_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 28",
        lesson_title="PHẠM VI CỦA BIẾN",
        topic_title="CHỦ ĐỀ 5: GIẢI QUYẾT VẤN ĐỀ VỚI SỰ TRỢ GIÚP CỦA MÁY TÍNH (PYTHON)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Hiểu rõ khái niệm và phạm vi tác dụng (scope) của biến trong Python: Biến cục bộ (local) và Biến toàn cục (global).",
            "Nắm vững quy tắc vòng đời của biến: biến cục bộ sinh ra khi hàm thực thi và bị giải phóng khi hàm kết thúc (SBT 28.2).",
            "Hiểu bản chất của tham số hình thức chính là biến cục bộ của hàm (SBT 28.5).",
            "Nắm vững cơ chế đọc biến toàn cục và việc bắt buộc dùng từ khoá global khi muốn thay đổi giá trị biến toàn cục từ trong hàm (SBT 28.6, 28.10)."
        ],
        skills_list=[
            "Phân tích chính xác luồng dữ liệu và giá trị của biến khi có sự trùng tên giữa biến cục bộ và biến toàn cục (SBT 28.1, 28.8).",
            "Nhận diện và phòng tránh lỗi kinh điển UnboundLocalError khi gán biến toàn cục mà quên từ khoá global.",
            "Tự thiết kế chương trình mô đun hoá: viết hàm lọc danh sách Select(A, x) (SBT 28.11).",
            "Ứng dụng biến toàn cục và từ khoá global để đếm thao tác, thống kê tài nguyên trong chương trình lớn (SBT 28.12)."
        ],
        qualities_list=[
            "Tư duy quản lý bộ nhớ và phạm vi biến chặt chẽ, khoa học.",
            "Tránh lạm dụng biến toàn cục bừa bãi, bảo vệ tính đóng gói và an toàn của hàm."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text=(
            "Quan sát đoạn chương trình ngắn sau (SBT 28.1):\n\n"
            "def f(x, y):\n"
            "    n = x + y\n"
            "    m = x - y\n"
            "    return 2 * n * (m + 1)\n\n"
            "n = 5\n"
            "m = 3\n"
            "f(2, 1)\n"
            "print(n, m)\n\n"
            "Lệnh f(2, 1) tính toán và gán n = 3, m = 1 ở bên trong hàm.\n"
            "Hỏi: Khi ra ngoài hàm gọi print(n, m), màn hình sẽ in ra (5, 3) hay (3, 1)?"
        ),
        question_text="Các biến n và m bên trong hàm f có làm thay đổi giá trị của biến n và m bên ngoài hàm hay không?",
        options_list=[
            "A. Có làm thay đổi, in ra: 3 1",
            "B. Không làm thay đổi, in ra: 5 3",
            "C. Báo lỗi vì trùng tên biến",
            "D. In ra: 0 0"
        ],
        page_num=3
    )

    # 4. Slide Khám phá 1: Biến cục bộ vs Biến toàn cục
    engine.add_content_comparison_slide(
        title="1. BIẾN CỤC BỘ (LOCAL) VÀ BIẾN TOÀN CỤC (GLOBAL)",
        left_title="🏠 BIẾN CỤC BỘ (LOCAL VARIABLE)",
        left_points=[
            "Được khai báo và sử dụng BÊN TRONG một hàm (SBT 28.3 gọi là biến địa phương).",
            "Các tham số của hàm cũng chính là biến cục bộ (SBT 28.5).",
            "Vòng đời ngắn: chỉ tồn tại khi hàm đang chạy, hàm kết thúc thì biến bị xoá khỏi bộ nhớ.",
            "Bên ngoài hàm KHÔNG THỂ truy cập được biến cục bộ (gây lỗi NameError - SBT 28.2)."
        ],
        right_title="🌐 BIẾN TOÀN CỤC (GLOBAL VARIABLE)",
        right_points=[
            "Được khai báo BÊN NGOÀI tất cả các hàm (SBT 28.3 gọi là biến tổng thể).",
            "Vòng đời dài: tồn tại suốt thời gian chương trình đang thực thi.",
            "Tất cả các hàm trong chương trình đều NHÌN THẤY và ĐỌC ĐƯỢC giá trị của biến toàn cục (SBT 28.7).",
            "Muốn thay đổi giá trị biến toàn cục từ trong hàm phải dùng từ khoá global (SBT 28.10)."
        ],
        page_num=4
    )

    # 5. Slide Khám phá 2: Quy tắc trùng tên & Che khuất biến
    engine.add_code_terminal_slide(
        title="2. HIỆN TƯỢNG TRÙNG TÊN & CHE KHUẤT BIẾN (SHADOWING)",
        code_snippet=(
            "# Biến toàn cục m:\n"
            "m = 'baby'\n"
            "\n"
            "def f(s):\n"
            "    # Biến m cục bộ trùng tên với m toàn cục (SBT 28.8)\n"
            "    m = 'train'  # 'train' che khuất 'baby' bên trong hàm\n"
            "    return m + s\n"
            "\n"
            "s = f(' go')\n"
            "print('Giá trị chuỗi s trả về:', s)\n"
            "print('Biến m toàn cục bên ngoài:', m)"
        ),
        explanation_list=[
            "SBT 28.4: Python cho phép khai báo biến trong hàm trùng tên với biến đã có ở ngoài hàm.",
            "Khi trùng tên, biến cục bộ sẽ 'che khuất' (shadow) biến toàn cục bên trong phạm vi thân hàm.",
            "Mọi thao tác gán giá trị cho biến cục bộ bên trong hàm hoàn toàn KHÔNG ẢNH HƯỞNG đến biến toàn cục bên ngoài.",
            "SBT 28.8: s = f(' go') in ra 'train go', trong khi m bên ngoài vẫn giữ nguyên là 'baby'."
        ],
        output_text="Giá trị chuỗi s trả về: train go\nBiến m toàn cục bên ngoài: baby",
        page_num=5
    )

    # 6. Slide Khám phá 3: Từ khoá global và Lỗi UnboundLocalError
    engine.add_code_terminal_slide(
        title="3. TỪ KHOÁ GLOBAL & LỖI KINH ĐIỂN UNBOUNDLOCALERROR",
        code_snippet=(
            "n = 15\n"
            "\n"
            "# 1. ĐOẠN CODE GÂY LỖI (SBT 28.6 & 28.10):\n"
            "# def f():\n"
            "#     n = n + 1  # LỖI! UnboundLocalError: local variable 'n' referenced before assignment\n"
            "#     return n\n"
            "\n"
            "# 2. CÁCH SỬA CHUẨN: Khai báo từ khoá global (SBT 28.10)\n"
            "def f():\n"
            "    global n     # Báo cho Python: dùng biến toàn cục n\n"
            "    n = n + 1    # Thay đổi trực tiếp biến n toàn cục\n"
            "    return n\n"
            "\n"
            "print('Trước khi gọi f(): n =', n)\n"
            "a = f()\n"
            "print('Sau khi gọi f(): n =', n, ', a =', a)"
        ),
        explanation_list=[
            "Nguyên tắc của Python: Nếu trong hàm có lệnh gán n = ..., Python sẽ ngầm định n là biến cục bộ. Do đó lệnh n = n + 1 sẽ đọc biến cục bộ n trước khi nó được khởi tạo -> gây lỗi UnboundLocalError!",
            "Giải pháp: Viết câu lệnh global n ở dòng đầu tiên của hàm để thông báo dùng biến toàn cục.",
            "Sau khi có global n, lệnh n = n + 1 sẽ cập nhật trực tiếp biến n ngoài chương trình."
        ],
        output_text="Trước khi gọi f(): n = 15\nSau khi gọi f(): n = 16 , a = 16",
        page_num=6
    )

    # 7. Slide Thuật toán 1: Hàm lọc danh sách Select(A, x)
    engine.add_code_terminal_slide(
        title="4. HÀM XỬ LÝ DANH SÁCH: SELECT(A, X) (SBT 28.11)",
        code_snippet=(
            "# Hàm lọc các phần tử có giá trị >= x từ danh sách A (SBT 28.11)\n"
            "def Select(A, x):\n"
            "    # Biến B là biến cục bộ, chỉ tồn tại trong hàm\n"
            "    B = []\n"
            "    for k in range(len(A)):\n"
            "        if A[k] >= x:\n"
            "            B.append(A[k])\n"
            "    return B\n"
            "\n"
            "diem_so = [6.5, 8.0, 4.5, 9.5, 7.0, 5.0, 8.5]\n"
            "nguong = 8.0\n"
            "hoc_sinh_gioi = Select(diem_so, nguong)\n"
            "\n"
            "print('Danh sách điểm gốc:', diem_so)\n"
            "print(f'Các điểm đạt ngưỡng >= {nguong}:', hoc_sinh_gioi)"
        ),
        explanation_list=[
            "SBT 28.11: Hàm Select(A, x) nhận đầu vào là danh sách A và số thực x. Biến B được khởi tạo cục bộ để lưu kết quả lọc.",
            "Duyệt từng phần tử A[k], nếu A[k] >= x thì dùng phương thức append() thêm vào danh sách B.",
            "Dùng return B để đưa danh sách kết quả ra ngoài nơi gọi hàm."
        ],
        output_text="Danh sách điểm gốc: [6.5, 8.0, 4.5, 9.5, 7.0, 5.0, 8.5]\nCác điểm đạt ngưỡng >= 8.0: [8.0, 9.5, 8.5]",
        page_num=7
    )

    # 8. Slide Thuật toán 2: Ứng dụng biến toàn cục đếm lệnh
    engine.add_code_terminal_slide(
        title="5. ỨNG DỤNG GLOBAL TRONG CHƯƠNG TRÌNH LỚN (SBT 28.12)",
        code_snippet=(
            "# Biến toàn cục t đếm tổng số lệnh cơ bản (gán, so sánh)\n"
            "t = 0\n"
            "\n"
            "def get_duong(A):\n"
            "    global t\n"
            "    B = []; t += 1  # 1 phép gán B = []\n"
            "    for x in A:\n"
            "        t += 1      # 1 phép so sánh x > 0\n"
            "        if x > 0:\n"
            "            B.append(x); t += 1\n"
            "    return B\n"
            "\n"
            "day_so = [-5, 8, -2, 15, 0, 7]\n"
            "duong = get_duong(day_so)\n"
            "print('Dãy số dương:', duong)\n"
            "print('Tổng số thao tác cơ bản đã đếm được:', t)"
        ),
        explanation_list=[
            "SBT 28.12: Khi cần thống kê một chỉ số xuyên suốt nhiều chương trình con (như số thao tác cơ bản, số lần gọi hàm, log sự kiện), biến toàn cục là công cụ rất hiệu quả.",
            "Mỗi hàm sử dụng global t để cộng dồn vào cùng một biến tổng thể chung.",
            "Lưu ý phong cách lập trình: chỉ dùng global khi thực sự cần thiết để tránh làm mã nguồn khó bảo trì."
        ],
        output_text="Dãy số dương: [8, 15, 7]\nTổng số thao tác cơ bản đã đếm được: 10",
        page_num=8
    )

    # 9. Slide Luyện tập: Câu hỏi trắc nghiệm 1
    engine.add_quiz_slide(
        quiz_type="LUYỆN TẬP NHANH - CÂU HỎI 1 (SBT 28.1)",
        question_text="Cho hàm f(x, y): n = x+y; m = x-y; return 2*n*(m+1). Bên ngoài có n = 5; m = 3; f(2, 1); print(n, m). Màn hình in ra:",
        options_dict={
            "A": "3 1",
            "B": "5 3",
            "C": "12 4",
            "D": "Báo lỗi NameError"
        },
        correct_key="B",
        explanation="Các biến n và m bên trong thân hàm f là các biến cục bộ, chỉ có tác dụng nội bộ trong hàm. Do đó việc gán n và m trong hàm hoàn toàn không làm thay đổi giá trị của hai biến toàn cục n = 5 và m = 3 bên ngoài. Lệnh print(n, m) in ra 5 3. Đáp án đúng là B.",
        page_num=9
    )

    # 10. Slide Luyện tập: Câu hỏi trắc nghiệm 2
    engine.add_quiz_slide(
        quiz_type="LUYỆN TẬP NHANH - CÂU HỎI 2 (SBT 28.9)",
        question_text="Mệnh đề nào dưới đây phát biểu SAI về phạm vi tác dụng của biến trong Python?",
        options_dict={
            "A": "Biến được khai báo bên trong hàm chỉ có tác dụng trong hàm đó.",
            "B": "Biến được khai báo bên ngoài hàm sẽ không có tác dụng bên trong hàm như một biến.",
            "C": "Biến khai báo bên ngoài nếu muốn thay đổi bên trong hàm thì cần khai báo với từ khoá global.",
            "D": "Biến trong Python khi đã khai báo sẽ mặc định có tác dụng trong tất cả các hàm và bên ngoài."
        },
        correct_key="D",
        explanation="Phát biểu D sai vì biến cục bộ được tạo ra trong một hàm thì các hàm khác và chương trình chính bên ngoài hoàn toàn KHÔNG nhìn thấy hay truy cập được. Đáp án đúng là D.",
        page_num=10
    )

    # 11. Slide Thực hành tại phòng máy
    engine.add_content_comparison_slide(
        title="6. NHIỆM VỤ THỰC HÀNH TẠI PHÒNG MÁY (HANDS-ON LAB)",
        left_title="🎯 NHIỆM VỤ 1: THỬ NGHIỆM BIẾN CỤC BỘ & TỪ KHOÁ GLOBAL (12 PHÚT)",
        left_points=[
            "Chạy thử đoạn mã SBT 28.2 và 28.6 để quan sát lỗi NameError và UnboundLocalError.",
            "Sửa lỗi bằng 2 phương án: truyền tham số và dùng từ khoá global (SBT 28.10).",
            "Chạy thử hàm f(s) với biến m = 'train' (SBT 28.8).",
            "Lưu tệp: pham_vi_bien.py."
        ],
        right_title="🎯 NHIỆM VỤ 2: HÀM LỌC MẢNG & ĐẾM PHÉP TOÁN (13 PHÚT)",
        right_points=[
            "Cài đặt hàm Select(A, x) lọc các phần tử >= x (SBT 28.11).",
            "Xây dựng chương trình con tách dãy số nguyên thành 2 dãy: số dương (B) và số âm (C) (SBT 28.12).",
            "Khai báo biến toàn cục count_op = 0 để đếm tổng số phép toán gán và so sánh.",
            "Lưu tệp: tach_mang_va_dem.py."
        ],
        page_num=11
    )

    # 12. Slide Bài tập về nhà theo SBT
    engine.add_sbt_homework_slide(
        sbt_page_info="SBT Tin học 10 KNTT • Trang 57-59",
        exercise_items=[
            "28.1: Phân tích kết quả in ra khi trùng tên biến cục bộ và toàn cục.",
            "28.2: Giải thích lỗi NameError khi truy cập biến cục bộ bên ngoài hàm.",
            "28.3: Khái niệm biến địa phương (local) và biến tổng thể (global).",
            "28.4 - 28.5: Khai báo biến trùng tên và bản chất tham số của hàm.",
            "28.6: Phân tích lỗi UnboundLocalError khi gán biến toàn cục.",
            "28.7: Cơ chế đọc giá trị biến toàn cục bên trong hàm.",
            "28.8: Phân tích kết quả chương trình in ra 'train go'.",
            "28.9: Xác định mệnh đề sai về phạm vi tác dụng của biến.",
            "28.10: Hai phương án sửa lỗi chương trình với từ khoá global.",
            "28.11: Cài đặt hàm Select(A, x) lọc danh sách.",
            "28.12: Xây dựng chương trình mô đun hoá tách mảng và đếm phép toán."
        ],
        answer_hint_info=[
            "Đáp án của tác giả viết sách: Xem tại Trang 127 - 129 của Sách bài tập Tin học 10.",
            "Tra cứu tương tác & Lời giải chi tiết: Mở Mục 8 trên trang web bài giảng VietTeach.",
            "Kỹ năng cốt lõi: Làm chủ từ khoá global và nguyên tắc bảo vệ dữ liệu cục bộ của hàm."
        ],
        page_num=12
    )

    # 13. Slide Tóm tắt & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "Biến cục bộ chỉ tồn tại trong hàm; biến toàn cục tồn tại suốt chương trình.",
            "Tham số của hàm là biến cục bộ.",
            "Hàm có thể đọc biến toàn cục, nhưng muốn thay đổi phải dùng từ khoá global.",
            "Tránh đặt tên biến trùng lặp gây khó hiểu cho người đọc mã nguồn."
        ],
        self_study_tasks=[
            "Hoàn thành toàn bộ 12 bài tập trong Sách bài tập Tin học 10 (Bài 28.1 đến 28.12).",
            "Viết chương trình ứng dụng hàm Select(A, x) để lọc danh sách điểm học sinh.",
            "Làm bài kiểm tra trắc nghiệm 3 dạng chuẩn GDPT 2018 trên website VietTeach.",
            "Đọc trước Bài 29: 'Nhận biết lỗi chương trình' (Lỗi cú pháp SyntaxError, Lỗi ngoại lệ Exception và Lỗi logic)."
        ],
        page_num=13
    )

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-28-pham-vi-cua-bien.pptx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong bai giang PowerPoint tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai28_presentation()
