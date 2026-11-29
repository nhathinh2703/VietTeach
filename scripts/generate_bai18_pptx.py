# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 18: Các lệnh vào ra đơn giản (Tin học 10 KNTT)
"""

import os
from vietteach_slide_engine import VietTeachSlideEngine

def create_bai18_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 18",
        lesson_title="CÁC LỆNH VÀO RA ĐƠN GIẢN",
        topic_title="CHỦ ĐỀ 5: GIẢI QUYẾT VẤN ĐỀ VỚI SỰ TRỢ GIÚP CỦA MÁY TÍNH"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Hiểu được chức năng và cú pháp lệnh xuất dữ liệu print() với các tham số mở rộng sep và end.",
            "Nắm vững cú pháp và cơ chế hoạt động của lệnh nhập dữ liệu input().",
            "Hiểu vì sao dữ liệu từ input() luôn là kiểu xâu (str) và vai trò của các hàm ép kiểu int(), float(), str().",
            "Thành thạo các phép toán số học: +, -, *, /, //, %, **."
        ],
        skills_list=[
            "Sử dụng kết hợp int(input()) và float(input()) để nhập số từ bàn phím.",
            "Viết được chương trình tương tác người - máy hoàn chỉnh (nhập dữ liệu, tính toán, in kết quả).",
            "Định dạng chuỗi thông báo xuất ra màn hình rõ ràng, đẹp mắt."
        ],
        qualities_list=[
            "Hình thành thói quen kiểm tra tính hợp lệ của dữ liệu đầu vào.",
            "Cẩn thận, kiên trì và tự giác trong các giờ thực hành lập trình."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text=(
            "Trong các bài trước, ta gán trực tiếp giá trị vào mã nguồn: dongia = 8500, soluong = 15.\n\n"
            "Nếu người mua muốn mua 20 cuốn hay đơn giá thay đổi thì lập trình viên lại phải mở code ra sửa lại rất bất tiện!\n\n"
            "Làm thế nào để chương trình có thể 'dừng lại và hỏi' người dùng nhập vào số lượng từ bàn phím mỗi khi chạy?"
        ),
        question_text="Lệnh nào trong Python dùng để nhận dữ liệu nhập từ bàn phím?",
        options_list=[
            "A. Lệnh print()",
            "B. Lệnh input()",
            "C. Lệnh scan()",
            "D. Lệnh get()"
        ],
        page_num=3
    )

    # 4. Slide Khám phá 1: Lệnh xuất print() và tham số sep, end
    engine.add_content_comparison_slide(
        title="1. LỆNH XUẤT DỮ LIỆU PRINT() VÀ THAM SỐ SEP, END",
        left_title="📤 CÚ PHÁP CƠ BẢN",
        left_points=[
            "Cú pháp: print(giá_trị_1, giá_trị_2, ..., sep=' ', end='\\n')",
            "Có thể in cùng lúc nhiều giá trị (chữ, số, biểu thức) cách nhau bởi dấu phẩy.",
            "Mặc định, các giá trị được phân tách bởi 1 dấu cách và kết thúc bằng ký tự xuống dòng (\\n)."
        ],
        right_title="⚙️ THAM SỐ TÙY CHỌN SEP VÀ END",
        right_points=[
            "Tham số sep (separator): Ký tự ngăn cách giữa các giá trị.\n  VD: print(1, 2, 3, sep=' - ') ➔ 1 - 2 - 3\n  VD: print('A', 'B', sep='') ➔ AB",
            "Tham số end: Ký tự kết thúc lệnh print (không xuống dòng nếu đổi end=' ').\n  VD: print('Hello', end=' '); print('Python!') ➔ Hello Python!"
        ],
        page_num=4
    )

    # 5. Slide Khám phá 2: Lệnh nhập dữ liệu input() và cạm bẫy kiểu str
    engine.add_content_comparison_slide(
        title="2. LỆNH NHẬP DỮ LIỆU INPUT() VÀ ÉP KIỂU",
        left_title="📥 LỆNH NHẬP INPUT()",
        left_points=[
            "Cú pháp: biến = input('Dòng thông báo: ')",
            "Chương trình sẽ dừng lại, đợi người dùng gõ từ bàn phím và nhấn Enter.",
            "⚠️ LƯU Ý SỐNG CÒN:\nDữ liệu nhận được từ input() LUÔN CÓ KIỂU XÂU KÍ TỰ (str)!",
            "Ví dụ: Nếu nhập 5 thì x nhận xâu '5', do đó 2 * x sẽ là '55' chứ KHÔNG PHẢI 10!"
        ],
        right_title="🔄 CÁC HÀM CHUYỂN ĐỔI KIỂU (ÉP KIỂU)",
        right_points=[
            "int(): Chuyển đổi xâu sang số nguyên.\n  Cú pháp nhập số nguyên: n = int(input('Nhập n: '))",
            "float(): Chuyển đổi xâu sang số thực.\n  Cú pháp nhập số thực: a = float(input('Nhập a: '))",
            "str(): Chuyển số sang xâu kí tự.",
            "Lưu ý: int('5.5') hoặc int('2+3') sẽ báo lỗi ValueError!"
        ],
        page_num=5
    )

    # 6. Slide Khám phá 3: Bảng toán tử số học
    engine.add_content_comparison_slide(
        title="3. BẢNG CÁC PHÉP TOÁN SỐ HỌC TRONG PYTHON",
        left_title="➕ PHÉP TOÁN CƠ BẢN",
        left_points=[
            "Cộng (+): 15 + 4 = 19",
            "Trừ (-): 15 - 4 = 11",
            "Nhân (*): 15 * 4 = 60",
            "Chia thực (/): 15 / 4 = 3.75 (kết quả luôn là float!)",
            "Lũy thừa (**): 2 ** 3 = 8; 25 ** 0.5 = 5.0 (Căn bậc hai)"
        ],
        right_title="➗ CHIA LẤY NGUYÊN (//) VÀ CHIA DƯ (%)",
        right_points=[
            "Chia lấy phần nguyên (//):\n  15 // 4 = 3 (lấy thương nguyên)\n  7 // 2 = 3",
            "Chia lấy phần dư (%):\n  15 % 4 = 3 (lấy số dư)\n  7 % 2 = 1 (dùng để kiểm tra chẵn/lẻ)",
            "Ứng dụng đổi thời gian: giây // 60 lấy phút, giây % 60 lấy số giây dư!"
        ],
        page_num=6
    )

    # 7. Slide Code Demo: Nhập xuất dữ liệu
    engine.add_code_terminal_slide(
        title="4. DEMO: CHƯƠNG TRÌNH TÍNH TIỀN HÀNG CÓ NHẬP TỪ BÀN PHÍM",
        code_snippet=(
            "# File: tinh_tien_mua_hang.py\n"
            "dongia = int(input('Nhap don gia san pham (dong): '))\n"
            "soluong = int(input('Nhap so luong can mua: '))\n"
            "tongtien = dongia * soluong\n\n"
            "print('---------------------------------')\n"
            "print('Don gia:', dongia, 'VND')\n"
            "print('So luong:', soluong, 'cai')\n"
            "print('Tong thanh toan:', tongtien, 'VND')\n"
            "print('---------------------------------')"
        ),
        explanation_list=[
            "Dòng 2: Dùng int(input(...)) để ép kiểu dữ liệu nhập vào thành số nguyên.",
            "Dòng 3: Nhập số lượng và ép kiểu sang số nguyên.",
            "Dòng 4: Tính tích dongia * soluong rồi lưu vào biến tongtien.",
            "Dòng 6-9: Xuất hóa đơn đẹp mắt ra màn hình.",
            "Thử nghiệm khi chạy: Gõ dongia = 12000, soluong = 5 ➔ Tong thanh toan = 60000 VND."
        ],
        output_text="Nhap don gia: 12000\nNhap so luong: 5\n---------------------------------\nTong thanh toan: 60000 VND\n---------------------------------",
        page_num=7
    )

    # 8. Slide Code Demo 2: Tính chu vi diện tích tam giác theo Heron
    engine.add_code_terminal_slide(
        title="5. DEMO: TÍNH DIỆN TÍCH TAM GIÁC THEO CÔNG THỨC HERON",
        code_snippet=(
            "# File: dien_tich_tam_giac.py\n"
            "a = float(input('Nhap canh a: '))\n"
            "b = float(input('Nhap canh b: '))\n"
            "c = float(input('Nhap canh c: '))\n\n"
            "p = (a + b + c) / 2   # Nua chu vi\n"
            "s = (p * (p - a) * (p - b) * (p - c)) ** 0.5\n\n"
            "print('Chu vi tam giac =', p * 2)\n"
            "print('Dien tich tam giac =', s)"
        ),
        explanation_list=[
            "Độ dài cạnh tam giác có thể là số lẻ nên dùng float(input()).",
            "Nửa chu vi p: Tính bằng (a + b + c) / 2.",
            "Công thức Heron: S = căn bậc hai của p*(p-a)*(p-b)*(p-c).",
            "Căn bậc hai: Dùng toán tử lũy thừa ** 0.5.",
            "Ví dụ nhập 3, 4, 5 ➔ Chu vi = 12.0, Diện tích = 6.0."
        ],
        output_text="Nhap canh a: 3\nNhap canh b: 4\nNhap canh c: 5\nChu vi tam giac = 12.0\nDien tich tam giac = 6.0",
        page_num=8
    )

    # 9. Slide Câu hỏi tương tác 1: Nhập dữ liệu
    engine.add_quiz_slide(
        quiz_type="CÂU HỎI TƯƠNG TÁC 1: BẢN CHẤT LỆNH INPUT()",
        question_text="Khi thực hiện lệnh: x = input('Nhập số x: '), người dùng gõ vào số 10. Biến x nhận giá trị và kiểu dữ liệu gì?",
        options_dict={
            "A": "Số nguyên 10, kiểu int",
            "B": "Số thực 10.0, kiểu float",
            "C": "Xâu kí tự '10', kiểu str",
            "D": "Báo lỗi cú pháp"
        },
        correct_key="C",
        explanation="Lệnh input() luôn luôn trả về một xâu kí tự (str), kể cả khi người dùng nhập toàn chữ số. Để có số nguyên, bắt buộc phải dùng int(input()).",
        page_num=9
    )

    # 10. Slide Câu hỏi tương tác 2: Toán tử số học
    engine.add_quiz_slide(
        quiz_type="CÂU HỎI TƯƠNG TÁC 2: PHÉP CHIA NGUYÊN VÀ CHIA DƯ",
        question_text="Trong Python, kết quả của hai biểu thức 19 // 4 và 19 % 4 lần lượt là bao nhiêu?",
        options_dict={
            "A": "4 và 3",
            "B": "4.75 và 3",
            "C": "4 và 0.75",
            "D": "3 và 4"
        },
        correct_key="A",
        explanation="19 // 4 chia lấy phần nguyên được thương là 4; 19 % 4 chia lấy phần dư được số dư là 3 (vì 19 = 4 * 4 + 3).",
        page_num=10
    )

    # 11. Slide Thực hành tại phòng máy
    engine.add_content_comparison_slide(
        title="6. NHIỆM VỤ THỰC HÀNH TẠI PHÒNG MÁY (HANDS-ON LAB)",
        left_title="🎯 NHIỆM VỤ 1: CHƯƠNG TRÌNH HỎI ĐÁP (10 PHÚT)",
        left_points=[
            "Viết chương trình nhập vào họ tên và năm sinh của học sinh.",
            "Tính tuổi hiện tại: tuoi = 2026 - namsinh.",
            "In ra màn hình câu chào: 'Xin chào bạn [Tên], năm nay bạn [tuoi] tuổi!'.",
            "Lưu tệp với tên: chao_hoi.py và nhấn F5 chạy thử."
        ],
        right_title="🎯 NHIỆM VỤ 2: TÍNH DIỆN TÍCH HÌNH THANG (15 PHÚT)",
        right_points=[
            "Soạn thảo chương trình nhập đáy trên (a), đáy dưới (b) và chiều cao (h) từ bàn phím bằng float(input()).",
            "Tính diện tích hình thang: s = (a + b) * h / 2.",
            "In kết quả rõ ràng kèm đơn vị mét vuông.",
            "Lưu tệp: hinh_thang.py và chạy thử với a = 8.5, b = 12.0, h = 6.0."
        ],
        page_num=11
    )

    # 12. Slide Bài tập về nhà theo SBT
    engine.add_sbt_homework_slide(
        sbt_page_info="SBT Tin học 10 KNTT • Trang 38-39",
        exercise_items=[
            "18.1: In tháp dấu sao (*) bằng các lệnh print() liên tiếp.",
            "18.2: Ghép xâu và nhân xâu kí tự ('m' + 3*'k').",
            "18.3: Nhận biết các lệnh ép kiểu int() và float() báo lỗi cú pháp.",
            "18.4: Xác định giá trị trả lại của các hàm ép kiểu.",
            "18.5: Giải thích hiện tượng x = input(); print(2*x) in ra '55'.",
            "18.6: Chương trình tính tiền mua thiệp nhập giá và số lượng.",
            "18.7 & 18.8: Chương trình quy đổi xuôi - ngược giữa ngày, giờ, phút, giây.",
            "18.9: Tính diện tích hình thang nhập từ bàn phím.",
            "18.10: Chương trình tính tiền điện tiêu thụ bậc thang (> 100 kW).",
            "18.11: Nhập 3 cạnh tam giác, tính chu vi và diện tích theo Heron."
        ],
        answer_hint_info=[
            "Đáp án của tác giả viết sách: Xem tại Trang 103 - 105 của Sách bài tập.",
            "Bài giảng tương tác trực tuyến VietTeach: Mở mục 8 trên trang web bài học để tra cứu lời giải chi tiết ẩn/hiện từng bài.",
            "Làm bài cẩn thận vào vở bài tập trước khi đối chiếu kết quả."
        ],
        page_num=12
    )

    # 13. Slide Tóm tắt & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "Lệnh print() xuất dữ liệu ra màn hình; có thể tùy biến bằng sep (ngăn cách) và end (kết thúc dòng).",
            "Lệnh input() nhập dữ liệu từ bàn phím và LUÔN TRẢ VỀ KIỂU XÂU (str).",
            "Bắt buộc dùng int(input()) hoặc float(input()) khi muốn nhập số để tính toán.",
            "Các toán tử số học: +, -, *, /, // (chia nguyên), % (chia dư), ** (lũy thừa)."
        ],
        self_study_tasks=[
            "Hoàn thành toàn bộ 11 bài tập trong Sách bài tập (Bài 18.1 đến 18.11).",
            "Truy cập website VietTeach để làm bài tập trắc nghiệm và thử chạy code trên trình giả lập.",
            "Xem lại Sơ đồ tư duy Bài 18 trên trang mindmaps.html.",
            "Đọc trước Bài 19: 'Câu lệnh rẽ nhánh if' trong SGK Tin học 10."
        ],
        page_num=13
    )

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-18-cac-lenh-vao-ra-don-gian.pptx")
    engine.save(out_path)
    return out_path

if __name__ == "__main__":
    create_bai18_presentation()
