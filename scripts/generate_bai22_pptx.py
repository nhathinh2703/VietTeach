# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 22: Kiểu dữ liệu danh sách (Tin học 10 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_bai22_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 22",
        lesson_title="KIỂU DỮ LIỆU DANH SÁCH (LIST)",
        topic_title="CHỦ ĐỀ 5: GIẢI QUYẾT VẤN ĐỀ VỚI SỰ TRỢ GIÚP CỦA MÁY TÍNH (PYTHON)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Hiểu được khái niệm kiểu dữ liệu danh sách (list) trong Python, cấu trúc lưu trữ dãy phần tử có thứ tự.",
            "Nắm vững quy tắc đánh chỉ số (index) từ 0 đến len - 1 (và chỉ số âm từ cuối danh sách).",
            "Sử dụng thành thạo các thao tác cơ bản: truy cập phần tử, gán lại giá trị, hàm len(), lệnh del, toán tử +, *.",
            "Nắm vững 2 cách duyệt danh sách bằng vòng lặp for: duyệt theo giá trị (for x in A) và duyệt theo chỉ số (for i in range(len(A)))."
        ],
        skills_list=[
            "Tạo lập và thao tác được với danh sách chứa nhiều kiểu dữ liệu hỗn hợp (số nguyên, số thực, xâu, logic).",
            "Cài đặt các thuật toán cơ bản: tính tổng, đếm phần tử thoả điều kiện, tìm giá trị lớn nhất (max), nhỏ nhất (min).",
            "Lập trình xử lý bài toán thực tế quản lý dữ liệu song song (danh sách chủ hộ và danh sách thu nhập)."
        ],
        qualities_list=[
            "Ý thức tổ chức, quản lý và cấu trúc hoá dữ liệu một cách khoa học.",
            "Cẩn thận, chính xác khi làm việc với chỉ số mảng để tránh lỗi IndexError."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text=(
            "Trong thực tế, chúng ta thường xuyên phải làm việc với các tập hợp dữ liệu gồm rất nhiều phần tử:\n\n"
            "• Danh sách điểm thi của 45 học sinh trong lớp.\n"
            "• Danh sách họ tên và mức thu nhập của 100 hộ gia đình trong một tổ dân phố.\n"
            "• Bảng xếp hạng các cầu thủ ghi bàn trong một giải bóng đá.\n\n"
            "Nếu phải tạo 45 biến riêng biệt (diem1, diem2, ..., diem45) thì chương trình sẽ vô cùng cồng kềnh, khó quản lý và không thể lặp xử lý tự động!\n"
            "Làm thế nào để gom toàn bộ các giá trị này vào MỘT BIẾN DUY NHẤT?"
        ),
        question_text="Trong Python, cấu trúc dữ liệu nào cho phép lưu trữ một dãy các giá trị có thứ tự trong một biến duy nhất?",
        options_list=[
            "A. Kiểu số nguyên int",
            "B. Kiểu danh sách list",
            "C. Kiểu logic bool",
            "D. Kiểu số thực float"
        ],
        page_num=3
    )

    # 4. Slide Khái niệm Danh sách & Khởi tạo
    engine.add_content_comparison_slide(
        title="1. KHÁI NIỆM & CÁCH KHỞI TẠO DANH SÁCH (LIST)",
        left_title="📦 ĐẶC ĐIỂM CỦA KIỂU LIST",
        left_points=[
            "Danh sách (list) là một tập hợp các phần tử có thứ tự.",
            "Được đặt trong cặp ngoặc vuông [ ] và phân cách nhau bởi dấu phẩy (,).",
            "Các phần tử có thể cùng kiểu hoặc KHÁC KIỂU dữ liệu (số nguyên, số thực, xâu kí tự, boolean).",
            "Là kiểu dữ liệu có thể thay đổi (mutable): cho phép chỉnh sửa, thêm bớt phần tử linh hoạt."
        ],
        right_title="💡 CÚ PHÁP KHỞI TẠO",
        right_points=[
            "• Danh sách rỗng:\nds_rong = []\nds_rong2 = list()",
            "• Danh sách số:\nds_so = [1, 2, 3, 10]",
            "• Danh sách đa kiểu dữ liệu (SBT 22.1):\nA = [1, 2, 3, 10, 'Việt', True]",
            "• Khởi tạo mảng lặp lại:\nzeros = [0] * 10  # Tạo 10 số 0"
        ],
        page_num=4
    )

    # 5. Slide Chỉ số & Truy cập phần tử
    engine.add_code_terminal_slide(
        title="2. CHỈ SỐ (INDEX) VÀ TRUY CẬP PHẦN TỬ",
        code_snippet=(
            "# Khởi tạo danh sách gồm 6 phần tử đa kiểu dữ liệu\n"
            "A = [1, 2, 3, 10, 'Việt', True]\n"
            "\n"
            "# 1. Lấy độ dài danh sách bằng hàm len()\n"
            "n = len(A)  # Kết quả n = 6\n"
            "\n"
            "# 2. Truy cập phần tử qua chỉ số dương (0 đến n - 1)\n"
            "print('A[0] =', A[0])       # Phần tử đầu tiên: 1\n"
            "print('A[2] =', A[2])       # Phần tử thứ 3: 3\n"
            "print('A[4] =', A[4])       # Phần tử thứ 5: 'Việt'\n"
            "\n"
            "# 3. Truy cập qua chỉ số âm (tính từ cuối về đầu)\n"
            "print('Phần tử cuối A[-1] =', A[-1])  # True\n"
            "print('Áp chót A[-2] =', A[-2])       # 'Việt'"
        ),
        explanation_list=[
            "Chỉ số dương: Bắt đầu từ 0 (phần tử đầu tiên) đến len(A) - 1 (phần tử cuối cùng).",
            "Chỉ số âm: A[-1] là phần tử cuối cùng, A[-2] là áp chót, A[-len(A)] là phần tử đầu tiên.",
            "Lỗi phổ biến: Truy cập chỉ số vượt quá phạm vi sẽ báo lỗi IndexError: list index out of range."
        ],
        output_text="A[0] = 1\nA[2] = 3\nA[4] = Việt\nPhần tử cuối A[-1] = True\nÁp chót A[-2] = Việt",
        page_num=5
    )

    # 6. Slide Các thao tác: Gán lại, Xoá, Nối
    engine.add_content_comparison_slide(
        title="3. CÁC THAO TÁC CƠ BẢN TRÊN DANH SÁCH",
        left_title="✏️ GÁN LẠI VÀ XOÁ PHẦN TỬ",
        left_points=[
            "Thay đổi giá trị phần tử qua chỉ số:\nA[1] = A[1] * 2  # Nhân đôi giá trị phần tử tại vị trí 1.",
            "Xoá phần tử đầu tiên bằng lệnh del (SBT 22.4):\ndel A[0]  # Phần tử tại vị trí 0 bị xoá, danh sách co lại.",
            "Xoá phần tử cuối cùng bằng lệnh del (SBT 22.4):\ndel A[-1] hoặc del A[len(A) - 1].",
            "Xoá cả danh sách: del A (xoá biến A khỏi bộ nhớ)."
        ],
        right_title="➕ PHÉP NỐI VÀ THÊM PHẦN TỬ",
        right_points=[
            "Toán tử + dùng để ghép/nối hai danh sách:\nA = [0, 2] + A  # Thêm 0, 2 vào ĐẦU danh sách A (SBT 22.2b).",
            "Thêm phần tử vào CUỐI danh sách bằng phép cộng:\nA = A + [15]  # Thêm số 15 vào cuối A (SBT 22.2d).",
            "Phương thức append() thêm trực tiếp vào cuối:\nA.append(15)  # Thêm nhanh và tối ưu bộ nhớ.",
            "Toán tử * dùng để nhân bản danh sách:\nzeros = [0] * 5  # Tạo danh sách [0, 0, 0, 0, 0]."
        ],
        page_num=6
    )

    # 7. Slide Duyệt danh sách bằng for
    engine.add_code_terminal_slide(
        title="4. DUYỆT DANH SÁCH BẰNG VÒNG LẶP FOR",
        code_snippet=(
            "ds_diem = [8.5, 9.0, 7.5, 10.0, 6.5]\n"
            "\n"
            "# Cách 1: Duyệt trực tiếp qua từng PHẦN TỬ (Giá trị)\n"
            "tong_diem = 0\n"
            "for diem in ds_diem:\n"
            "    tong_diem += diem\n"
            "print('Tổng điểm (Cách 1):', tong_diem)\n"
            "\n"
            "# Cách 2: Duyệt qua từng CHỈ SỐ bằng range(len())\n"
            "print('Danh sách điểm có vị trí:')\n"
            "for i in range(len(ds_diem)):\n"
            "    print(f'Học sinh {i + 1} (chỉ số {i}): {ds_diem[i]} điểm')"
        ),
        explanation_list=[
            "Cách 1 (for x in A): Dùng khi chỉ cần đọc giá trị các phần tử để tính toán (tính tổng, đếm).",
            "Cách 2 (for i in range(len(A))): Dùng khi cần biết vị trí của phần tử hoặc cần SỬA ĐỔI giá trị tại vị trí đó (A[i] = ...).",
            "Hàm len(A) trả về số lượng phần tử hiện có, kết hợp với range(len(A)) duyệt từ 0 đến len(A) - 1."
        ],
        output_text="Tổng điểm (Cách 1): 41.5\nDanh sách điểm có vị trí:\nHọc sinh 1 (chỉ số 0): 8.5 điểm\nHọc sinh 2 (chỉ số 1): 9.0 điểm\nHọc sinh 3 (chỉ số 2): 7.5 điểm\nHọc sinh 4 (chỉ số 3): 10.0 điểm\nHọc sinh 5 (chỉ số 4): 6.5 điểm",
        page_num=7
    )

    # 8. Slide Thuật toán tìm Max/Min trên danh sách
    engine.add_code_terminal_slide(
        title="5. THUẬT TOÁN TÌM MAX / MIN TRONG DANH SÁCH",
        code_snippet=(
            "ds_thunhap = [18.5, 25.0, 12.0, 45.0, 8.5]\n"
            "ds_chuho = ['Nguyễn An', 'Trần Bình', 'Lê Cúc', 'Phạm Dũng', 'Vũ Em']\n"
            "\n"
            "# Khởi tạo max ban đầu là phần tử đầu tiên (chỉ số 0)\n"
            "max_val = ds_thunhap[0]\n"
            "max_index = 0\n"
            "\n"
            "# Duyệt từ phần tử thứ hai (chỉ số 1) đến cuối danh sách\n"
            "for i in range(1, len(ds_thunhap)):\n"
            "    if ds_thunhap[i] > max_val:\n"
            "        max_val = ds_thunhap[i]\n"
            "        max_index = i\n"
            "\n"
            "print(f'Thu nhập cao nhất: {max_val} triệu đồng')\n"
            "print(f'Chủ hộ đạt mức cao nhất: {ds_chuho[max_index]}')"
        ),
        explanation_list=[
            "Ý tưởng: Giả định phần tử đầu tiên A[0] là lớn nhất (max).",
            "Duyệt qua các phần tử còn lại, nếu gặp phần tử nào lớn hơn max hiện tại thì cập nhật lại max.",
            "Lưu lại chỉ số max_index giúp ta dễ dàng truy xuất thông tin tương ứng ở danh sách song song khác (họ tên chủ hộ)."
        ],
        output_text="Thu nhập cao nhất: 45.0 triệu đồng\nChủ hộ đạt mức cao nhất: Phạm Dũng",
        page_num=8
    )

    # 9. Slide Luyện tập: Câu hỏi trắc nghiệm 1
    engine.add_quiz_slide(
        quiz_type="LUYỆN TẬP NHANH - CÂU HỎI 1",
        question_text="Cho danh sách A = [10, 20, 30, 40, 50]. Sau khi thực hiện hai lệnh: del A[1] và A = A + [60], danh sách A có giá trị là gì?",
        options_dict={
            "A": "[20, 30, 40, 50, 60]",
            "B": "[10, 30, 40, 50, 60]",
            "C": "[10, 20, 30, 40, 60]",
            "D": "[10, 30, 40, 60, 50]"
        },
        correct_key="B",
        explanation="Ban đầu A = [10, 20, 30, 40, 50]. Lệnh del A[1] xoá phần tử tại vị trí 1 là 20, danh sách thành [10, 30, 40, 50]. Lệnh A = A + [60] nối thêm 60 vào cuối, kết quả là [10, 30, 40, 50, 60].",
        page_num=9
    )

    # 10. Slide Luyện tập: Câu hỏi trắc nghiệm 2
    engine.add_quiz_slide(
        quiz_type="LUYỆN TẬP NHANH - CÂU HỎI 2 (SBT 22.1)",
        question_text="Cho danh sách A = [1, 2, 3, 10, 'Việt', True]. Lệnh print(A[2], A[4], A[5], len(A)) sẽ cho kết quả in ra màn hình là gì?",
        options_dict={
            "A": "2 10 Việt 6",
            "B": "3 'Việt' True 5",
            "C": "3 Việt True 6",
            "D": "3 Việt True 5"
        },
        correct_key="C",
        explanation="Chỉ số bắt đầu từ 0: A[0]=1, A[1]=2, A[2]=3, A[3]=10, A[4]='Việt', A[5]=True. Danh sách gồm 6 phần tử nên len(A)=6. Kết quả in ra là: 3 Việt True 6.",
        page_num=10
    )

    # 11. Slide Thực hành tại phòng máy
    engine.add_content_comparison_slide(
        title="6. NHIỆM VỤ THỰC HÀNH TẠI PHÒNG MÁY (HANDS-ON LAB)",
        left_title="🎯 NHIỆM VỤ 1: ĐẢO NGƯỢC DANH SÁCH (12 PHÚT)",
        left_points=[
            "Cho danh sách A gồm các xâu họ tên: A = ['Long', 'Thế', 'Phạm'] (SBT 22.6).",
            "Tạo danh sách B chứa các phần tử của A theo thứ tự ngược lại mà không dùng hàm đảo ngược có sẵn.",
            "Thuật toán: Lặp while len(A) > 0, liên tục lấy phần tử cuối A[len(A)-1] nối vào B, sau đó xoá phần tử cuối khỏi A.",
            "Lưu tệp: dao_nguoc_list.py và chạy thử với nhiều bộ dữ liệu."
        ],
        right_title="🎯 NHIỆM VỤ 2: THỐNG KÊ THU NHẬP HỘ NGHÈO (13 PHÚT)",
        right_points=[
            "Nhập số lượng hộ gia đình n, sau đó nhập danh sách họ tên và danh sách thu nhập (SBT 22.8, 22.9).",
            "Tính thu nhập bình quân của toàn bộ các hộ được khảo sát.",
            "Đếm số hộ nghèo (thu nhập dưới 20 triệu đồng) và tính thu nhập bình quân của các hộ nghèo này.",
            "Lưu tệp: khao_sat_thu_nhap.py và kiểm tra trường hợp không có hộ nghèo nào."
        ],
        page_num=11
    )

    # 12. Slide Bài tập về nhà theo SBT
    engine.add_sbt_homework_slide(
        sbt_page_info="SBT Tin học 10 KNTT • Trang 46-48",
        exercise_items=[
            "22.1: Xác định kết quả in phần tử và độ dài len(A) của danh sách đa kiểu dữ liệu.",
            "22.2: Phân tích kết quả của các lệnh del A[0], A = [0, 2] + A, A[1] = A[1] * 2, A = A + [15].",
            "22.3: Duyệt danh sách số thực: tính tổng số dương, tăng giá trị phần tử, đếm số âm.",
            "22.4: Viết câu lệnh xoá phần tử đầu tiên (del A[0]) và phần tử cuối cùng (del A[-1]).",
            "22.5: Nhập số tự nhiên n, tạo danh sách các ước số thực sự của n.",
            "22.6: Đảo ngược danh sách A bằng vòng lặp while kết hợp append và del.",
            "22.7: Tách các chữ số của số tự nhiên n thành một danh sách các chữ số theo đúng thứ tự.",
            "22.8: Nhập dữ liệu khảo sát họ tên chủ hộ và thu nhập vào 2 danh sách song song.",
            "22.9: Thống kê thu nhập bình quân toàn bộ và phân tích riêng nhóm hộ nghèo (< 20 triệu).",
            "22.10: Tìm tên chủ hộ và mức thu nhập của hộ cao nhất (max) và hộ thấp nhất (min)."
        ],
        answer_hint_info=[
            "Đáp án của tác giả viết sách: Xem tại Trang 117 - 120 của Sách bài tập Tin học 10.",
            "Tra cứu tương tác & Code mẫu chuẩn: Mở Mục 8 trên trang web bài giảng VietTeach.",
            "Yêu cầu nộp bài: Hoàn thành giải thích vào vở và lưu mã nguồn Python đầy đủ."
        ],
        page_num=12
    )

    # 13. Slide Tóm tắt & Dặn dò
    engine.add_summary_slide(
        key_points=[
            "Danh sách (list) là tập hợp các phần tử có thứ tự, đánh chỉ số từ 0 đến len - 1 (hoặc -1 từ cuối).",
            "Danh sách có thể chứa các kiểu dữ liệu khác nhau và có thể thay đổi giá trị (mutable).",
            "Thao tác cơ bản: len(A), del A[i], A = A + B, A.append(x).",
            "Duyệt danh sách bằng for x in A (duyệt giá trị) hoặc for i in range(len(A)) (duyệt chỉ số)."
        ],
        self_study_tasks=[
            "Hoàn thành toàn bộ 10 bài tập trong Sách bài tập Tin học 10 (Bài 22.1 đến 22.10).",
            "Thực hành thuật toán tìm Max/Min và sắp xếp đơn giản trên IDLE.",
            "Làm bài kiểm tra trắc nghiệm 3 dạng chuẩn GDPT 2018 trên website VietTeach.",
            "Đọc trước Bài 23: 'Một số lệnh làm việc với dữ liệu danh sách' (append, insert, remove, clear)."
        ],
        page_num=13
    )

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-22-kieu-du-lieu-danh-sach.pptx")
    engine.save(out_path)
    print(f"[OK] Da tao thanh cong bai giang PowerPoint tai: {out_path}")
    return out_path

if __name__ == "__main__":
    create_bai22_presentation()
