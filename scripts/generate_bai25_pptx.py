# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 25: Một số lệnh làm việc với xâu kí tự (Tin học 10 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_bai25_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 25",
        lesson_title="MỘT SỐ LỆNH LÀM VIỆC VỚI XÂU KÍ TỰ",
        topic_title="CHỦ ĐỀ 5: GIẢI QUYẾT VẤN ĐỀ VỚI SỰ TRỢ GIÚP CỦA MÁY TÍNH (PYTHON)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Biết và sử dụng thành thạo phương thức find(sub, [start]) để tìm vị trí xuất hiện của xâu con (trả về -1 nếu không tìm thấy).",
            "Nắm vững phương thức split() để tách một xâu văn bản thành danh sách các từ đơn theo dấu cách hoặc kí tự phân tách.",
            "Nắm vững phương thức join() để ghép nối các phần tử của một danh sách thành một xâu kí tự hoàn chỉnh.",
            "Làm chủ kỹ thuật chuẩn hoá văn bản xoá khoảng trắng thừa và kỹ thuật tách Họ - Tên đệm - Tên."
        ],
        skills_list=[
            "Sử dụng kết hợp split() và join() để chuẩn hoá xâu kí tự chỉ bằng 1 dòng lệnh duy nhất.",
            "Lập trình bóc tách họ tên đầy đủ thành: Họ, Đệm, Tên phục vụ các phần mềm quản lý học sinh.",
            "Lập trình nhập một dãy số nguyên trên một hàng ngang bằng input().split() và tìm Max/Min kèm vị trí chỉ số.",
            "Cài đặt thuật toán đếm số lần xuất hiện của xâu con có tính đến trường hợp chồng lấn."
        ],
        qualities_list=[
            "Tư duy xử lý dữ liệu ngăn nắp, chuẩn mực và khoa học.",
            "Ý thức tự động hoá và tối ưu mã nguồn thông qua các phương thức xâu tích hợp sẵn của Python."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text=(
            "Khi người dùng đăng ký tài khoản hoặc nhập thông tin trên biểu mẫu điện tử:\n\n"
            "• Người dùng thường gõ sai: thừa dấu cách ở đầu, cuối hoặc nhiều dấu cách liên tiếp giữa các từ: '   Nguyễn   Văn   An   '.\n"
            "• Cơ sở dữ liệu trường học yêu cầu lưu riêng 3 cột: Họ (Nguyễn), Đệm (Văn) và Tên (An).\n"
            "• Khi tìm kiếm bài viết, người dùng gõ từ khoá và hệ thống phải xác định từ khoá nằm ở dòng nào, kí tự thứ mấy.\n\n"
            "Làm thế nào để Python xử lý chuẩn hoá văn bản và tách ghép chuỗi nhanh chóng, chính xác mà không phải duyệt từng kí tự thủ công?"
        ),
        question_text="Trong Python, phương thức nào dùng để tách một xâu kí tự thành danh sách các từ đơn?",
        options_list=[
            "A. Phương thức slice()",
            "B. Phương thức split()",
            "C. Phương thức join()",
            "D. Phương thức find()"
        ],
        page_num=3
    )

    # 4. Slide Khám phá 1: Phương thức find()
    engine.add_code_terminal_slide(
        title="1. PHƯƠNG THỨC TÌM KIẾM XÂU CON: FIND()",
        code_snippet=(
            "s = 'Trường Sơn Đông Trường Sơn Tây'\n"
            "\n"
            "# 1. Cú pháp cơ bản: s.find(sub)\n"
            "print(s.find('Sơn'))        # Kết quả: 7 (vị trí đầu tiên tìm thấy)\n"
            "\n"
            "# 2. Tìm kiếm với vị trí bắt đầu: s.find(sub, start)\n"
            "print(s.find('Sơn', 8))     # Kết quả: 22 (tìm từ vị trí 8 trở đi)\n"
            "\n"
            "# 3. Khi không tìm thấy trong xâu:\n"
            "print(s.find('Ba Vì'))      # Kết quả: -1 (KHÔNG báo lỗi, trả về -1)\n"
            "\n"
            "# 4. Tìm xâu rỗng:\n"
            "print(s.find(''))          # Kết quả: 0 (SBT 25.2)"
        ),
        explanation_list=[
            "Cú pháp: string.find(sub, [start, end]) -> Trả về chỉ số vị trí đầu tiên xuất hiện xâu con sub.",
            "Quy ước quan trọng: Nếu không tìm thấy, find() trả về giá trị -1 (không gây dừng chương trình).",
            "Tham số start cho phép bỏ qua đoạn đầu để tìm các lần xuất hiện tiếp theo của từ khoá."
        ],
        output_text="7\n22\n-1\n0",
        page_num=4
    )

    # 5. Slide Khám phá 2: Phương thức split() và join()
    engine.add_content_comparison_slide(
        title="2. BỘ ĐÔI PHƯƠNG THỨC: SPLIT() VÀ JOIN()",
        left_title="✂️ PHƯƠNG THỨC SPLIT() - TÁCH XÂU",
        left_points=[
            "Cú pháp: string.split([sep])",
            "Tách xâu thành một danh sách các từ đơn.",
            "Mặc định không truyền sep: Tự động tách theo khoảng trắng bất kỳ (dấu cách, tab, xuống dòng) và TỰ ĐỘNG BỎ QUA các dấu cách thừa liên tiếp!",
            "Ví dụ (SBT 25.4):\n' Hà Nội Việt Nam '.split()\n➔ ['Hà', 'Nội', 'Việt', 'Nam'] (len = 4)."
        ],
        right_title="🔗 PHƯƠNG THỨC JOIN() - GHÉP XÂU",
        right_points=[
            "Cú pháp: <kí tự nối>.join(<danh sách xâu>)",
            "Ghép các phần tử trong danh sách thành một xâu duy nhất, xen giữa bằng kí tự nối.",
            "Ví dụ:\nwords = ['Học', 'để', 'lập', 'nghiệp']\n' '.join(words) ➔ 'Học để lập nghiệp'\n'-'.join(words) ➔ 'Học-để-lập-nghiệp'"
        ],
        page_num=5
    )

    # 6. Slide Ứng dụng đỉnh cao: Chuẩn hoá xâu & Tách Họ Tên
    engine.add_code_terminal_slide(
        title="3. HAI BÀI TOÁN KINH ĐIỂN: CHUẨN HOÁ VÀ TÁCH HỌ TÊN",
        code_snippet=(
            "# BÀI TOÁN 1: Chuẩn hoá xâu xoá dấu cách thừa (SBT 25.7)\n"
            "s_ban_dau = '   baby    table   cloud   '\n"
            "s_chuan_hoa = ' '.join(s_ban_dau.split())  # Bí quyết 1 dòng duy nhất!\n"
            "print('Chuẩn hoá:', f'\"{s_chuan_hoa}\"')\n"
            "\n"
            "# BÀI TOÁN 2: Tách Họ - Đệm - Tên (SBT 25.8)\n"
            "hoten = 'Nguyễn Xuân Quang Lâm'\n"
            "words = hoten.split()\n"
            "ho = words[0]                    # Phần tử đầu tiên\n"
            "ten = words[-1]                  # Phần tử cuối cùng\n"
            "dem = ' '.join(words[1:-1])       # Các phần tử ở giữa\n"
            "print('Họ:', ho) / print('Đệm:', dem) / print('Tên:', ten)"
        ),
        explanation_list=[
            "Chuẩn hoá: s.split() tự động gom các từ và loại bỏ toàn bộ khoảng trắng thừa, sau đó ' '.join() ghép lại chỉ với 1 dấu cách duy nhất giữa các từ.",
            "Tách Họ Tên: words[0] là Họ, words[-1] là Tên, và lát cắt words[1:-1] ghép lại bằng join là Tên đệm (áp dụng hoàn hảo cho cả tên có 3, 4 hoặc nhiều từ)."
        ],
        output_text="Chuẩn hoá: \"baby table cloud\"\nHọ: Nguyễn\nĐệm: Xuân Quang\nTên: Lâm",
        page_num=6
    )

    # 7. Slide Kỹ thuật lập trình: Nhập dãy số trên một dòng
    engine.add_code_terminal_slide(
        title="4. KỸ THUẬT NHẬP DÃY SỐ TRÊN MỘT HÀNG NGANG (SBT 25.11)",
        code_snippet=(
            "# Người dùng nhập dãy số cách nhau bởi dấu cách trên cùng 1 dòng\n"
            "# Ví dụ nhập: 15 8 42 4 99 23\n"
            "raw_input = '15 8 42 4 99 23'\n"
            "\n"
            "# Cách chuyển xâu thành danh sách số nguyên:\n"
            "A = [int(k) for k in raw_input.split()]\n"
            "\n"
            "max_val = max(A)\n"
            "min_val = min(A)\n"
            "imax = A.index(max_val)\n"
            "imin = A.index(min_val)\n"
            "\n"
            "print('Danh sách số:', A)\n"
            "print(f'Số lớn nhất: {max_val} tại chỉ số {imax}')\n"
            "print(f'Số nhỏ nhất: {min_val} tại chỉ số {imin}')"
        ),
        explanation_list=[
            "Đây là kỹ thuật bắt buộc trong mọi kỳ thi Tin học trẻ, HSG và kiểm tra lập trình: nhập nhiều số trên 1 dòng phân tách bằng dấu cách.",
            "input().split() cắt xâu thành danh sách các xâu số con.",
            "List comprehension [int(k) for k in ...] ép kiểu từng phần tử thành số nguyên nguyên vẹn."
        ],
        output_text="Danh sách số: [15, 8, 42, 4, 99, 23]\nSố lớn nhất: 99 tại chỉ số 4\nSố nhỏ nhất: 4 tại chỉ số 3",
        page_num=7
    )

    # 8. Slide Thuật toán: Đếm xâu con có chồng lấn
    engine.add_code_terminal_slide(
        title="5. ĐẾM XÂU CON CÓ CHỒNG LẤN (SBT 25.12)",
        code_snippet=(
            "S = '1212133212143212'\n"
            "substr = '121'\n"
            "\n"
            "count = 0\n"
            "k = 0\n"
            "\n"
            "# Tìm kiếm liên tục và dời vị trí tìm kiếm lên 1 bước\n"
            "while S.find(substr, k) >= 0:\n"
            "    count += 1\n"
            "    # Dời k lên 1 đơn vị sau vị trí tìm thấy để xét trường hợp chồng lấn\n"
            "    k = S.find(substr, k) + 1\n"
            "\n"
            "print(f'Xâu mẹ S: \"{S}\"')\n"
            "print(f'Xâu con cần tìm: \"{substr}\"')\n"
            "print(f'Số lần xuất hiện (cho phép chồng lấn): {count}')"
        ),
        explanation_list=[
            "Chồng lấn là gì? Trong xâu '12121', xâu '121' xuất hiện 2 lần tại vị trí 0 ('121'21) và vị trí 2 (12'121'). Nếu dùng lệnh count() thông thường của Python sẽ chỉ đếm được 1 lần!",
            "Giải thuật: Mỗi khi find() tìm thấy tại vị trí pos, ta ghi nhận kết quả và gán k = pos + 1 để tiếp tục quét từ vị trí kế tiếp."
        ],
        output_text="Xâu mẹ S: \"1212133212143212\"\nXâu con cần tìm: \"121\"\nSố lần xuất hiện (cho phép chồng lấn): 4",
        page_num=8
    )

    # 9. Slide Luyện tập: Câu hỏi trắc nghiệm 1
    engine.add_quiz_slide(
        quiz_type="LUYỆN TẬP NHANH - CÂU HỎI 1 (SBT 25.4)",
        question_text="Cho lệnh sau: len('   Hà   Nội   Việt   Nam   '.split()). Kết quả trả về là bao nhiêu?",
        options_dict={
            "A": "0",
            "B": "4",
            "C": "5",
            "D": "Báo lỗi"
        },
        correct_key="B",
        explanation="Phương thức split() không tham số tự động xoá toàn bộ khoảng trắng ở đầu, cuối và giữa các từ, trả về danh sách gồm 4 phần tử: ['Hà', 'Nội', 'Việt', 'Nam']. Do đó len() bằng 4. Đáp án đúng là B.",
        page_num=9
    )

    # 10. Slide Luyện tập: Câu hỏi trắc nghiệm 2
    engine.add_quiz_slide(
        quiz_type="LUYỆN TẬP NHANH - CÂU HỎI 2 (SBT 25.6)",
        question_text="Cho xâu S = 'Trường Sơn'. Lệnh S.find('Sơn', 8) sẽ cho kết quả trả về là gì?",
        options_dict={
            "A": "5",
            "B": "7",
            "C": "-1",
            "D": "Báo lỗi IndexError"
        },
        correct_key="C",
        explanation="Kí tự 'S' trong 'Sơn' bắt đầu tại chỉ số 7. Khi gọi find('Sơn', 8), Python bắt đầu tìm từ chỉ số 8 đến hết xâu. Trong đoạn này không còn từ 'Sơn' nên hàm trả về -1 (không bao giờ báo lỗi IndexError).",
        page_num=10
    )

    # 11. Slide Thực hành tại phòng máy
    engine.add_content_comparison_slide(
        title="6. NHIỆM VỤ THỰC HÀNH TẠI PHÒNG MÁY (HANDS-ON LAB)",
        left_title="🎯 NHIỆM VỤ 1: CHUẨN HOÁ HỌ TÊN HỌC SINH (12 PHÚT)",
        left_points=[
            "Nhập họ tên bị gõ sai dấu cách thừa từ bàn phím (SBT 25.7, 25.8).",
            "Chuẩn hoá văn bản xoá sạch khoảng trắng thừa bằng ' '.join(hoten.split()).",
            "Tách và in rõ ràng từng thành phần: Họ, Tên đệm, Tên chính.",
            "Lưu tệp: tach_ho_ten.py và chạy thử nghiệm."
        ],
        right_title="🎯 NHIỆM VỤ 2: TÌM KIẾM TỪ KHOÁ CUỐI CÙNG (13 PHÚT)",
        right_points=[
            "Cho xâu văn bản S và từ khoá substr (SBT 25.10).",
            "Viết thuật toán tìm vị trí xuất hiện CUỐI CÙNG của substr trong S bằng vòng lặp kết hợp find() (hoặc phương thức rfind()).",
            "In vị trí tìm thấy hoặc in -1 nếu không có.",
            "Lưu tệp: tim_vi_tri_cuoi.py."
        ],
        page_num=11
    )

    # 12. Slide Bài tập về nhà theo SBT
    engine.add_sbt_homework_slide(
        sbt_page_info="SBT Tin học 10 KNTT • Trang 52-54",
        exercise_items=[
            "25.1 - 25.3: Phân tích kết quả của toán tử in với xâu rỗng, find('') và find() khi không thấy.",
            "25.4: Đo độ dài len() của danh sách sau lệnh split() loại bỏ khoảng trắng.",
            "25.5 - 25.6: Sử dụng tham số vị trí bắt đầu find(sub, start) trong 'Trường Sơn'.",
            "25.7: Thuật toán chuẩn hoá xoá dấu cách thừa bằng kết hợp split() và join().",
            "25.8: Nhập họ tên đầy đủ, tách thành Họ, Tên đệm và Tên chính xác.",
            "25.9: Lệnh tìm vị trí xuất hiện đầu tiên của xâu con.",
            "25.10: Tìm vị trí xuất hiện cuối cùng của xâu con trong văn bản.",
            "25.11: Nhập dãy số nguyên trên một dòng ngang, tìm Max/Min và chỉ số.",
            "25.12: Đếm số lần lặp của xâu con cho phép chồng lấn bằng vòng lặp find()."
        ],
        answer_hint_info=[
            "Đáp án của tác giả viết sách: Xem tại Trang 124 - 125 của Sách bài tập Tin học 10.",
            "Tra cứu tương tác & Lời giải chi tiết: Mở Mục 8 trên trang web bài giảng VietTeach.",
            "Kỹ năng cốt lõi: Làm chủ split(), join() và find() giúp giải quyết 80% bài toán xử lý chuỗi."
        ],
        page_num=12
    )

    # 13. Slide Tóm tắt & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "find(sub, [start]) tìm vị trí đầu tiên của xâu con, trả về -1 nếu không tìm thấy.",
            "split([sep]) tách xâu thành danh sách từ đơn, tự động loại bỏ khoảng trắng thừa liên tiếp.",
            "<sep>.join(list) nối danh sách thành xâu với kí tự phân tách <sep>.",
            "Công thức kinh điển chuẩn hoá xâu: ' '.join(s.split())."
        ],
        self_study_tasks=[
            "Hoàn thành toàn bộ 12 bài tập trong Sách bài tập Tin học 10 (Bài 25.1 đến 25.12).",
            "Luyện tập kỹ thuật nhập nhiều số trên 1 dòng phân tách dấu cách bằng input().split().",
            "Làm bài kiểm tra trắc nghiệm 3 dạng chuẩn GDPT 2018 trên website VietTeach.",
            "Đọc trước Bài 26: 'Hàm trong Python' (Khái niệm hàm, từ khoá def và return)."
        ],
        page_num=13
    )

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-25-mot-so-lenh-lam-viec-voi-xau-ki-tu.pptx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong bai giang PowerPoint tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai25_presentation()
