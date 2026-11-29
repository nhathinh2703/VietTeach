# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 31: Thực hành viết chương trình đơn giản (Tin học 10 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_bai31_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 31",
        lesson_title="THỰC HÀNH VIẾT CHƯƠNG TRÌNH ĐƠN GIẢN",
        topic_title="CHỦ ĐỀ 5: GIẢI QUYẾT VẤN ĐỀ VỚI SỰ TRỢ GIÚP CỦA MÁY TÍNH (PYTHON)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Tổng hợp và vận dụng toàn diện các cấu trúc điều khiển: tuần tự, rẽ nhánh (if-elif-else) và lặp (for, while) vào bài toán thực tế.",
            "Nắm vững kỹ thuật kiểm soát dữ liệu đầu vào (Input Validation) sử dụng vòng lặp while kết hợp điều kiện phòng thủ (SBT 31.1).",
            "Làm chủ kỹ thuật định dạng giao diện dòng lệnh: tổ chức hàm con định dạng st(), space() và căn chỉnh ma trận văn bản (SBT 31.3).",
            "Cài đặt và kiểm thử các thuật toán cổ điển: Sắp xếp chèn (Insertion Sort), Ước chung lớn nhất (Euclid), Phân tích thừa số nguyên tố và Đoạn con có tổng lớn nhất (SBT 31.2, 31.8, 31.9, 31.10)."
        ],
        skills_list=[
            "Xử lý thành thạo cấu trúc dữ liệu chuỗi (str) và danh sách (list) với các phương thức split(), join(), append(), slicing [i:i+3].",
            "Sử dụng công cụ in trung gian printline để theo dõi diễn biến từng vòng lặp thuật toán và tìm lỗi logic tiềm ẩn.",
            "Phân tách bài toán lớn thành các hàm chức năng độc lập (Modular Programming) giúp mã nguồn sáng sủa, dễ bảo trì."
        ],
        qualities_list=[
            "Hình thành tác phong lập trình chuyên nghiệp: luôn kiểm soát lỗi nhập liệu và trau chuốt giao diện xuất kết quả.",
            "Tư duy logic thuật toán bền bỉ và tinh thần kiên trì gỡ lỗi."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text=(
            "Một nhóm học sinh viết chương trình tính chu vi và diện tích hình chữ nhật:\n\n"
            "• Nhập chiều dài a = float(input('Nhập chiều dài: '))\n"
            "• Nhập chiều rộng b = float(input('Nhập chiều rộng: '))\n"
            "• Khi thầy giáo nhập thử a = -5 và b = 10, chương trình vẫn thản nhiên tính ra diện tích là -50 và chu vi là 10!\n\n"
            "Chương trình không hề báo lỗi cú pháp (Syntax Error), nhưng kết quả hoàn toàn vô nghĩa trong thực tế vì kích thước hình học không thể là số âm hoặc bằng 0."
        ),
        question_text="Làm thế nào để chương trình 'từ chối' dữ liệu không hợp lệ và bắt buộc người dùng nhập lại cho đến khi nhập đúng số dương?",
        options_list=[
            "A. Chỉ cần dùng 1 câu lệnh if đơn thuần để in cảnh báo rồi kết thúc chương trình",
            "B. Sử dụng vòng lặp while kiểm tra điều kiện (a <= 0), lặp lại lệnh nhập nếu người dùng chưa nhập đúng",
            "C. Đổi kiểu dữ liệu sang int thay vì float",
            "D. Không thể xử lý được bằng Python cơ bản"
        ],
        page_num=3
    )

    # 4. Slide So sánh: Các trụ cột khi xây dựng một chương trình thực tế
    engine.add_content_comparison_slide(
        title="4 TRỤ CỘT XÂY DỰNG CHƯƠNG TRÌNH THỰC TẾ",
        left_title="1. Kiểm soát đầu vào & Trình bày giao diện",
        left_points=[
            "• Kiểm soát đầu vào (Input Validation): Vòng lặp while a <= 0 giúp lọc sạch dữ liệu rác, ngăn chặn crash chương trình.",
            "• Định dạng đầu ra (Output Formatting): Căn chỉnh lề, khoảng cách bằng hàm hỗ trợ st(), space() giúp báo cáo rõ ràng, dễ đọc.",
            "• Tách biệt module: Mỗi chức năng con giao diện và xử lý được gói thành một hàm def riêng biệt."
        ],
        right_title="2. Cài đặt thuật toán & Gỡ lỗi (Debugging)",
        right_points=[
            "• Khảo sát thuật toán: Lựa chọn cấu trúc dữ liệu phù hợp (list, str) và vòng lặp lồng nhau duyệt chỉ số.",
            "• Phân tích biên (Edge cases): Kiểm thử với mảng rỗng, mảng 1 phần tử, số âm, xâu không có khoảng trắng.",
            "• Truy vết Printline: In giá trị trung gian ở mỗi bước lặp để đảm bảo thuật toán biến đổi đúng kỳ vọng."
        ],
        page_num=4
    )

    # 5. Slide Code Terminal: Kỹ thuật kiểm soát nhập liệu & Bảng cửu chương
    engine.add_code_terminal_slide(
        title="KIỂM SOÁT NHẬP SỐ DƯƠNG & BẢNG CỬU CHƯƠNG (SBT 31.1, 31.3)",
        code_snippet=(
            "# 1. Nhập số thực dương với cơ chế kiểm soát lỗi (SBT 31.1)\n"
            "a = float(input('Nhập số thực dương a: '))\n"
            "while a <= 0:\n"
            "    print('Nhập sai, số a phải lớn hơn 0. Hãy nhập lại!')\n"
            "    a = float(input('Nhập số thực dương a: '))\n\n"
            "# 2. Hàm hỗ trợ căn lề in bảng cửu chương 2 hàng x 5 cột (SBT 31.3)\n"
            "def st(num):\n"
            "    return ' ' + str(num) if num < 10 else str(num)\n\n"
            "# In khối 1 (từ 1 đến 5) và khối 2 (từ 6 đến 10)\n"
            "for start_col in [1, 6]:\n"
            "    for i in range(1, 11):\n"
            "        for j in range(start_col, start_col + 5):\n"
            "            print(f'{st(j)} x {st(i)} = {st(j*i)}', end='  |  ')\n"
            "        print() # Hết 1 dòng\n"
            "    print('-' * 95)"
        ),
        explanation_list=[
            "Vòng lặp while a <= 0: Giữ chân người dùng trong vòng lặp nhập liệu cho tới khi thỏa mãn điều kiện dương.",
            "Hàm st(num): Tự động thêm tiền tố khoảng trắng nếu số có 1 chữ số, giúp các cột phép nhân thẳng hàng tuyệt đối.",
            "Hai vòng lặp lồng nhau: Duyệt 10 hàng phép tính, mỗi hàng quét qua 5 cột bảng cửu chương liền kề."
        ],
        output_text=(
            "Nhập số thực dương a: -4.5\n"
            "Nhập sai, số a phải lớn hơn 0. Hãy nhập lại!\n"
            "Nhập số thực dương a: 8.5 -> Đã nhận a = 8.5!\n"
            " 1 x  1 =  1  |   2 x  1 =  2  |   3 x  1 =  3  |   4 x  1 =  4  |   5 x  1 =  5  |"
        ),
        page_num=5
    )

    # 6. Slide Code Terminal: Thuật toán sắp xếp chèn & Gỡ lỗi Printline
    engine.add_code_terminal_slide(
        title="THUẬT TOÁN SẮP XẾP CHÈN & GỠ LỖI PRINTLINE (SBT 31.2)",
        code_snippet=(
            "dayA = [5, 1, 8, 4, 2] # Dãy ban đầu\n"
            "def sap_xep_chen(A):\n"
            "    n = len(A)\n"
            "    for k in range(1, n):\n"
            "        print(f'Vòng k={k}, chèn A[{k}]={A[k]} vào dãy con trước')\n"
            "        j = k - 1\n"
            "        # LƯU Ý: Điều kiện j >= 0 (nếu để j > 0 sẽ sót phần tử chỉ số 0)\n"
            "        while j >= 0 and A[j] > A[j + 1]:\n"
            "            A[j], A[j + 1] = A[j + 1], A[j] # Đổi chỗ phần tử\n"
            "            j = j - 1\n"
            "        print('   -> Trạng thái dãy sau vòng:', A)\n\n"
            "A = dayA.copy()\n"
            "sap_xep_chen(A)\n"
            "print('DÃY ĐÍCH ĐÃ SẮP XẾP TĂNG DẦN:', A)"
        ),
        explanation_list=[
            "Ý tưởng Sắp xếp chèn (Insertion Sort): Duyệt từ phần tử thứ 2, đẩy lùi dần về phía trước đến khi gặp phần tử nhỏ hơn.",
            "Phát hiện lỗi kinh điển: Nếu điều kiện là j > 0, vòng lặp dừng khi j=1 và không bao giờ so sánh với A[0], dẫn đến số 1 không chèn được về đầu!",
            "Kỹ thuật Printline: In trạng thái mảng sau mỗi vòng lặp giúp quan sát trực quan từng bước dịch chuyển của phần tử."
        ],
        output_text=(
            "Vòng k=1, chèn A[1]=1 vào dãy con trước -> Trạng thái: [1, 5, 8, 4, 2]\n"
            "Vòng k=2, chèn A[2]=8 vào dãy con trước -> Trạng thái: [1, 5, 8, 4, 2]\n"
            "Vòng k=3, chèn A[3]=4 vào dãy con trước -> Trạng thái: [1, 4, 5, 8, 2]\n"
            "Vòng k=4, chèn A[4]=2 vào dãy con trước -> Trạng thái: [1, 2, 4, 5, 8]\n"
            "DÃY ĐÍCH ĐÃ SẮP XẾP TĂNG DẦN: [1, 2, 4, 5, 8]"
        ),
        page_num=6
    )

    # 7. Slide Code Terminal: Xử lý xâu, mảng & Thuật toán tối ưu
    engine.add_code_terminal_slide(
        title="TÁCH HỌ TÊN, TÌM MẪU VÀ ĐOẠN CON LỚN NHẤT (SBT 31.4, 31.6, 31.10)",
        code_snippet=(
            "# 1. Tách Họ đệm và Tên học sinh (SBT 31.6)\n"
            "full_name = 'Nguyễn Thị Mai Hương'\n"
            "words = full_name.split() # ['Nguyễn', 'Thị', 'Mai', 'Hương']\n"
            "ten = words[-1]           # 'Hương'\n"
            "ho_dem = ' '.join(words[:-1]) # 'Nguyễn Thị Mai'\n\n"
            "# 2. Tìm mẫu con [1, 2, 3] trong mảng A (SBT 31.4)\n"
            "A = [0, 4, 0, 1, 2, 3, 8, 9, 0, 1, 2, 3, 17]\n"
            "pattern = [1, 2, 3]\n"
            "for i in range(len(A) - len(pattern) + 1):\n"
            "    if A[i : i + 3] == pattern:\n"
            "        print(f'Tìm thấy mẫu tại chỉ số i = {i}')\n"
            "        break"
        ),
        explanation_list=[
            "Tách họ tên bằng split() & join(): Tên luôn là phần tử cuối words[-1], toàn bộ phần còn lại words[:-1] ghép lại bằng dấu cách.",
            "Kỹ thuật cắt lát (Slicing) A[i : i+3]: So sánh trực tiếp một lát cắt danh sách với mẫu con mà không cần viết nhiều vòng lặp lồng.",
            "Bài toán đoạn con lớn nhất (SBT 31.10): Duyệt 2 biến chỉ số i (đầu) và j (cuối) để tính tổng S và tìm khoảng du lịch có điểm cao nhất."
        ],
        output_text=(
            "Họ đệm: 'Nguyễn Thị Mai' | Tên: 'Hương'\n"
            "Tìm thấy mẫu [1, 2, 3] tại chỉ số i = 3\n"
            "Đoạn con lớn nhất dãy du lịch: Smax = 12 tại đoạn từ chỉ số 4 đến 6: [3, -1, 10]"
        ),
        page_num=7
    )

    # 8. Slide Quiz tương tác
    engine.add_quiz_slide(
        quiz_type="TRẮC NGHIỆM ĐIỀU KHIỂN & THUẬT TOÁN",
        question_text=(
            "Trong bài toán sắp xếp chèn dãy số A tăng dần (SBT 31.2):\n"
            "Nếu lập trình viên viết điều kiện lặp là: while j > 0 and A[j] > A[j+1]:\n"
            "Hiện tượng gì sẽ xảy ra với dãy số A = [5, 1, 8, 4, 2]?"
        ),
        options_dict={
            "A": "Chương trình báo lỗi IndexOutOfBoundsError do vượt quá kích thước mảng.",
            "B": "Chương trình rơi vào vòng lặp vô tận (Infinite Loop) không dừng được.",
            "C": "Phần tử nhỏ nhất (số 1) không thể lùi về vị trí chỉ số 0, dẫn tới dãy kết quả không được sắp xếp hoàn toàn: [5, 1, 2, 4, 8].",
            "D": "Chương trình vẫn sắp xếp đúng hoàn toàn do Python tự động sửa lỗi."
        },
        correct_key="C",
        explanation=(
            "Giải thích: Vòng lặp j > 0 sẽ lập tức dừng lại khi j giảm xuống 0. Do đó lệnh tráo đổi A[j], A[j+1] "
            "không bao giờ được thực hiện cho cặp A[0] và A[1]. Để phần tử có thể dịch chuyển về tận đầu mảng (vị trí 0), "
            "điều kiện bắt buộc phải là j >= 0!"
        ),
        page_num=8
    )

    # 9. Slide Tổng kết
    engine.add_summary_slide(
        key_points=[
            "1. Quy trình phát triển 4 bước: Phân tích bài toán -> Thiết kế cấu trúc dữ liệu -> Cài đặt module -> Kiểm thử toàn diện.",
            "2. Luôn kiểm soát dữ liệu đầu vào bằng vòng lặp while để ngăn chặn dữ liệu vô lý hoặc nguy hiểm.",
            "3. Sử dụng khéo léo phương thức xâu (split, join) và danh sách (slicing, append) để mã nguồn tinh gọn.",
            "4. Kết hợp kỹ thuật in trung gian Printline để theo dõi vết chạy thuật toán và bảo đảm tính chính xác tuyệt đối."
        ],
        self_study_tasks=[
            "Hoàn thiện toàn bộ mã nguồn của 10 bài tập trong SBT Bài 31 vào tệp baithuchanh31.py.",
            "Thử nghiệm nâng cấp bài toán tìm kiếm mẫu (31.4) thành hàm tổng quát tim_mau(A, pattern) trả về tất cả các vị trí xuất hiện.",
            "Áp dụng thuật toán sắp xếp chèn (31.2) để sắp xếp danh sách học sinh theo thứ tự bảng chữ cái ABC."
        ],
        page_num=9
    )

    # 10. Slide Bài tập SBT
    engine.add_sbt_homework_slide(
        sbt_page_info="Sách bài tập Tin học 10 (KNTT) - Trang 63 đến 66 (Bài 31.1 đến 31.10)",
        exercise_items=[
            "31.1: Viết chương trình kiểm soát nhập số thực dương a với vòng lặp while a <= 0.",
            "31.2: Cài đặt và gỡ lỗi thuật toán sắp xếp chèn bằng kỹ thuật in trung gian printline (phát hiện lỗi j >= 0).",
            "31.3: In bảng cửu chương cân đối thành 10 khối (2 hàng, 5 cột) sử dụng 2 hàm hỗ trợ st() và space().",
            "31.4: Tìm và chỉ ra vị trí đầu tiên của mẫu 3 số hạng liên tiếp [1, 2, 3] trong mảng A.",
            "31.5: Sắp xếp xâu kí tự: dồn chữ số sang trái, chữ cái sang phải, giữ nguyên các kí tự khác.",
            "31.6: Nhập n học sinh, tách riêng Tên (cột 1) và Họ đệm (cột 2) bằng hàm split() và join().",
            "31.7: Viết hàm nhuan(year) và đếm số năm nhuận trong khoảng từ Y1 đến Y2 (áp dụng cho thế kỉ XXI).",
            "31.8: Cài đặt hàm UCLN(a, b) bằng thuật toán Euclid lặp và nhập liệu từ bàn phím.",
            "31.9: Nhập số tự nhiên n > 1, in ra tất cả các ước số nguyên tố khác nhau theo hàng ngang.",
            "31.10: Bài toán tìm tổng con liên tục lớn nhất (Maximum Subarray Sum) trong dãy đánh giá du lịch."
        ],
        answer_hint_info=(
            "Toàn bộ gợi ý thuật toán, phân tích lỗi logic và mã nguồn mẫu 10 bài tập được tích hợp "
            "trong tài liệu Kế hoạch bài dạy Word (.docx) và trang tương tác HTML (.html) của VietTeach."
        ),
        page_num=10
    )

    # Lưu bài giảng
    output_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "lessons", "lop-10"))
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "bai-31-thuc-hanh-viet-chuong-trinh-don-gian.pptx")
    engine.save(output_path)
    print(f"[OK] Da tao thanh cong bai giang PowerPoint tai: {output_path}")

if __name__ == "__main__":
    create_bai31_presentation()
