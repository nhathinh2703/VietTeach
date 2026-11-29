# -*- coding: utf-8 -*-
"""
Script sinh bài giảng PowerPoint chuẩn Bài 32: Ôn tập lập trình Python (Tin học 10 KNTT)
Sử dụng VietTeachSlideEngine đồng bộ 16:9 Widescreen và nhận diện thương hiệu VietTeach.
"""

import os
import sys

# Ensure scripts dir in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vietteach_slide_engine import VietTeachSlideEngine

def create_bai32_presentation():
    engine = VietTeachSlideEngine(
        lesson_id="Bài 32",
        lesson_title="ÔN TẬP LẬP TRÌNH PYTHON",
        topic_title="CHỦ ĐỀ 5: GIẢI QUYẾT VẤN ĐỀ VỚI SỰ TRỢ GIÚP CỦA MÁY TÍNH (PYTHON)"
    )

    # 1. Slide Bìa
    engine.add_title_slide(duration="Thời lượng: 2 tiết (90 phút)")

    # 2. Slide Mục tiêu
    engine.add_objectives_slide(
        knowledge_list=[
            "Hệ thống hóa toàn bộ các khối kiến thức cốt lõi của Chủ đề 5: Biến, kiểu dữ liệu, cấu trúc rẽ nhánh (if), vòng lặp (for/while), danh sách (list), xâu (str), hàm (def), phạm vi biến và kỹ thuật gỡ lỗi.",
            "Vận dụng thành thạo các phương thức xử lý cấu trúc dữ liệu chuỗi và mảng: split(), join(), slicing, find(), index().",
            "Nâng cấp thuật toán sắp xếp danh sách học sinh theo chuẩn từ điển tiếng Việt (ưu tiên Tên -> Họ -> Đệm, so sánh bảng chữ cái có dấu - SBT 32.7, 32.8).",
            "Mô phỏng bài toán liên môn Vật lý: Quỹ đạo ném xiên với các hàm toán học trong module math (sin, cos, radians, sqrt - SBT 32.10)."
        ],
        skills_list=[
            "Lập trình giải quyết các bài toán dữ liệu thực tế: chuỗi thời gian (sản lượng điện đột biến), quy đổi ngày tháng hệ thống (Excel date system).",
            "Tối ưu hóa độ phức tạp thuật toán: kiểm tra nguyên tố với cận trên căn bậc hai sqrt(n) (SBT 32.9).",
            "Tổ chức mã nguồn đa module rõ ràng, tự tin thiết kế thuật toán và kiểm thử gỡ lỗi toàn diện."
        ],
        qualities_list=[
            "Tư duy logic tổng hợp, khả năng liên kết tri thức liên môn (Toán - Tin - Lý).",
            "Tác phong lập trình chỉn chu, kiên trì tối ưu hóa hiệu năng chương trình."
        ],
        page_num=2
    )

    # 3. Slide Khởi động
    engine.add_warmup_slide(
        situation_text=(
            "Chúng ta đã đi qua hành trình 17 bài học của Chủ đề 5 (từ Bài 16 đến Bài 32):\n\n"
            "• Khởi đầu từ những dòng lệnh print('Hello World') và phép toán cơ bản.\n"
            "• Tiến đến cấu trúc rẽ nhánh phòng ngừa rủi ro, vòng lặp tự động hóa hàng ngàn phép tính.\n"
            "• Làm chủ cấu trúc dữ liệu xâu ký tự, danh sách mảng và đóng gói hàm độc lập.\n"
            "• Nắm vững kỹ thuật phát hiện lỗi ngoại lệ, đặt Breakpoint và in trung gian Printline.\n\n"
            "Hôm nay, chúng ta đứng trước thử thách lớn: Tích hợp tất cả các công cụ này để xây dựng các thuật toán nâng cao và mô phỏng thực tế!"
        ),
        question_text="Sự khác biệt lớn nhất giữa một 'người mới học viết lệnh rời rạc' và một 'lập trình viên thực thụ' là gì?",
        options_list=[
            "A. Người lập trình viên thuộc lòng cú pháp nhiều ngôn ngữ hơn",
            "B. Lập trình viên biết cách phân rã bài toán lớn thành các module hàm, chọn cấu trúc dữ liệu tối ưu và kiểm thử toàn diện",
            "C. Người mới viết code chạy nhanh hơn",
            "D. Không có sự khác biệt nào"
        ],
        page_num=3
    )

    # 4. Slide So sánh: Bản đồ tư duy toàn bộ Chủ đề 5 Python
    engine.add_content_comparison_slide(
        title="BẢN ĐỒ TỔNG KẾT TOÀN DIỆN CHỦ ĐỀ 5 PYTHON",
        left_title="1. Nền tảng điều khiển & Cấu trúc dữ liệu",
        left_points=[
            "• Cú pháp cơ bản: Biến, biểu thức, kiểu dữ liệu (int, float, bool, str), vào ra input/print (Bài 16-18).",
            "• Cấu trúc điều khiển: Rẽ nhánh if-elif-else, vòng lặp for (số lần biết trước) và while (điều kiện dừng) (Bài 19-21).",
            "• Cấu trúc dữ liệu chuỗi & mảng: Kiểu list [ ], kiểu str ' ', duyệt chỉ số, cắt lát slicing [start:stop:step] (Bài 22-25)."
        ],
        right_title="2. Kiến trúc Module & Đảm bảo chất lượng",
        right_points=[
            "• Lập trình hàm (def): Tham số hình thức, tham số mặc định, giá trị trả về return, phạm vi biến cục bộ/toàn cục global (Bài 26-28).",
            "• Bắt lỗi & Gỡ lỗi (Debugging): Phân biệt lỗi cú pháp, ngoại lệ runtime và lỗi logic; làm chủ kỹ thuật Printline và Breakpoint (Bài 29-30).",
            "• Thực hành & Tối ưu: Kiểm soát dữ liệu nhập phòng thủ, tối ưu thuật toán căn bậc hai sqrt(n) (Bài 31-32)."
        ],
        page_num=4
    )

    # 5. Slide Code Terminal: Xử lý chuỗi, họ tên và tháng đột biến
    engine.add_code_terminal_slide(
        title="TÁCH HỌ TÊN & TÌM THÁNG ĐỘT BIẾN (SBT 32.1, 32.2)",
        code_snippet=(
            "# 1. Tách Họ, Tên, Đệm hoàn chỉnh (SBT 32.1)\n"
            "hoten = 'Nguyễn Thị Mai Hương'\n"
            "slist = hoten.split()\n"
            "ho = slist[0]            # 'Nguyễn'\n"
            "ten = slist[-1]          # 'Hương'\n"
            "dem = ' '.join(slist[1:-1]) if len(slist) > 2 else '' # 'Thị Mai'\n\n"
            "# 2. Tìm tháng đột biến sản lượng điện (SBT 32.2)\n"
            "# Tháng k đột biến nếu A[k-1] < A[k] và A[k] > A[k+1]\n"
            "A = [120, 150, 110, 200, 180, 250, 210, 190]\n"
            "for k in range(1, len(A) - 1):\n"
            "    if A[k-1] < A[k] and A[k] > A[k+1]:\n"
            "        print(f'Tháng {k+1} đột biến: {A[k]} kWh (cao hơn tháng {k} và {k+2})')"
        ),
        explanation_list=[
            "Tách chuỗi họ tên: slist[0] luôn là họ, slist[-1] là tên, lát cắt slist[1:-1] gom toàn bộ các từ đệm ở giữa.",
            "Bài toán tìm cực đại địa phương: Duyệt chỉ số k từ 1 đến n-2, so sánh phần tử hiện tại với 2 lân cận trái A[k-1] và phải A[k+1].",
            "Ý nghĩa thực tiễn: Ứng dụng theo dõi dữ liệu kinh tế, giám sát tiêu thụ điện năng và cảnh báo bất thường."
        ],
        output_text=(
            "Họ: Nguyễn | Tên: Hương | Đệm: Thị Mai\n"
            "Tháng 2 đột biến: 150 kWh (cao hơn tháng 1 và 3)\n"
            "Tháng 4 đột biến: 200 kWh (cao hơn tháng 3 và 5)\n"
            "Tháng 6 đột biến: 250 kWh (cao hơn tháng 5 và 7)"
        ),
        page_num=5
    )

    # 6. Slide Code Terminal: Đếm mẫu chuỗi & Dãy con bằng nhau dài nhất
    engine.add_code_terminal_slide(
        title="ĐẾM MẪU CHUỖI & DÃY CON BẰNG NHAU (SBT 32.3, 32.4)",
        code_snippet=(
            "# 1. Đếm mẫu str trong S không chồng lấn bằng S.find() (SBT 32.3)\n"
            "S = '12121341212100'\n"
            "pattern = '121'\n"
            "count, k = 0, 0\n"
            "while k <= len(S) - len(pattern):\n"
            "    idx = S.find(pattern, k)\n"
            "    if idx >= 0:\n"
            "        count += 1\n"
            "        k = idx + len(pattern) # Nhảy cóc qua mẫu vừa tìm để không chồng lấn\n"
            "    else: break\n\n"
            "# 2. Tìm dãy con liên tục bằng nhau dài nhất (SBT 32.4)\n"
            "A = [1, 1, 2, 3, 0, 0, 0, 7, 10, 10, 5, 1, 1, 6]\n"
            "# Dãy con bằng nhau dài nhất là 0, 0, 0 bắt đầu từ chỉ số 4, độ dài 3"
        ),
        explanation_list=[
            "Phân biệt kiểu đếm chuỗi con: Đếm chồng lấn cho ra 4 lần ('12121' có 2 mẫu), còn không chồng lấn cho ra 2 lần.",
            "Phương thức S.find(sub, start): Tìm vị trí xuất hiện tiếp theo của mẫu bắt đầu từ vị trí start, trả về -1 nếu không thấy.",
            "Duyệt dãy con bằng nhau (32.4): Dùng 2 con trỏ i và j để đếm số phần tử liên tiếp A[j] == A[i], cập nhật độ dài lenMax."
        ],
        output_text=(
            "Số lần xuất hiện không chồng lấn của '121': 2 lần\n"
            "Dãy con bằng nhau lớn nhất: bắt đầu từ chỉ số 4, độ dài 3 (giá trị: [0, 0, 0])"
        ),
        page_num=6
    )

    # 7. Slide Code Terminal: Thuật toán tối ưu & Mô phỏng Vật lý liên môn
    engine.add_code_terminal_slide(
        title="TỐI ƯU SỐ NGUYÊN TỐ & MÔ PHỎNG NÉM XIÊN (SBT 32.9, 32.10)",
        code_snippet=(
            "import math\n\n"
            "# 1. Tối ưu hóa phân tích nguyên tố với cận sqrt(m) (SBT 32.9)\n"
            "def la_nguyen_to(n):\n"
            "    if n < 2: return False\n"
            "    for k in range(2, int(math.isqrt(n)) + 1):\n"
            "        if n % k == 0: return False\n"
            "    return True\n\n"
            "# 2. Mô phỏng chuyển động ném xiên Vật lý 10 (SBT 32.10)\n"
            "def mo_phong_nem_xien(v0, alpha_deg, h0, g=9.8):\n"
            "    rad = math.radians(alpha_deg)\n"
            "    vy = v0 * math.sin(rad)\n"
            "    vx = v0 * math.cos(rad)\n"
            "    T = (vy + math.sqrt(vy**2 + 2 * g * h0)) / g # Thời gian bay\n"
            "    H = h0 + (vy**2) / (2 * g)                  # Độ cao cực đại\n"
            "    L = vx * T                                  # Tầm xa\n"
            "    return round(T, 2), round(H, 2), round(L, 2)"
        ),
        explanation_list=[
            "Tối ưu căn bậc hai: Số nguyên n nếu có ước thì chắc chắn có ít nhất 1 ước <= sqrt(n). Giảm số phép thử từ n xuống căn n (ví dụ n=1.000.000 chỉ cần thử đến 1.000!).",
            "Module math: Tích hợp hàm toán học chuyên sâu math.radians(), math.sin(), math.sqrt().",
            "Liên môn Tin - Lý: Chuyển đổi phương trình vi phân quỹ đạo thành chương trình tính toán số chính xác trong thực tế."
        ],
        output_text=(
            "Kiểm tra n = 999983: Là số nguyên tố! (chỉ cần duyệt đến 999 vòng lặp)\n"
            "Ném hòn đá với v0 = 20 m/s, góc 45 độ, độ cao h0 = 10 m:\n"
            "-> Thời gian bay T = 3.45 s | Độ cao cực đại H = 20.2 m | Tầm xa L = 48.85 m"
        ),
        page_num=7
    )

    # 8. Slide Quiz tương tác
    engine.add_quiz_slide(
        quiz_type="TRẮC NGHIỆM TỔNG HỢP & HIỆU NĂNG THUẬT TOÁN",
        question_text=(
            "Để kiểm tra một số tự nhiên n (n > 1) có phải là số nguyên tố hay không (SBT 32.9):\n"
            "Cách tiếp cận nào sau đây có hiệu năng (độ phức tạp thuật toán) tối ưu nhất?"
        ),
        options_dict={
            "A": "Cho vòng lặp duyệt kiểm tra tất cả các số k từ 2 đến n - 1.",
            "B": "Cho vòng lặp duyệt kiểm tra tất cả các số k từ 2 đến n // 2.",
            "C": "Cho vòng lặp duyệt kiểm tra các số k từ 2 đến phần nguyên căn bậc hai của n (int(sqrt(n))).",
            "D": "Chỉ kiểm tra xem n có chia hết cho 2 hay không."
        },
        correct_key="C",
        explanation=(
            "Giải thích: Định lý số học chỉ ra rằng nếu một số hợp số n có phân tích thành a * b, "
            "thì chắc chắn một trong hai thừa số phải nhỏ hơn hoặc bằng căn bậc hai của n. "
            "Do đó chỉ cần thử các ước k <= sqrt(n). Ví dụ với n = 1.000.000, phương án A cần 1 triệu phép thử, "
            "trong khi phương án C chỉ cần đúng 1.000 phép thử (nhanh gấp 1.000 lần)!"
        ),
        page_num=8
    )

    # 9. Slide Tổng kết
    engine.add_summary_slide(
        key_points=[
            "1. Hoàn thành trọn vẹn 17 bài học của Chủ đề 5 - Lập trình Python (GDPT 2018).",
            "2. Xây dựng tư duy thuật toán vững chắc: Xử lý chuỗi, mảng đa chiều, sắp xếp từ điển tiếng Việt có dấu.",
            "3. Nắm vững kỹ thuật tối ưu hóa thời gian chạy và ứng dụng giải quyết các bài toán liên môn Toán - Lý.",
            "4. Tự tin bước vào các bài toán thực hành dự án lớn và kỳ thi đánh giá năng lực Tin học 10."
        ],
        self_study_tasks=[
            "Hoàn thiện toàn bộ mã nguồn của 10 bài tập trong SBT Bài 32 vào tệp ontap_python32.py.",
            "Cài đặt thuật toán sắp xếp danh sách học sinh theo từ điển tiếng Việt (SBT 32.8) và chạy thử với danh sách cả lớp.",
            "Ôn tập lại sơ đồ tư duy toàn bộ Chủ đề 5 để chuẩn bị cho bài kiểm tra định kỳ học kỳ 2."
        ],
        page_num=9
    )

    # 10. Slide Bài tập SBT
    engine.add_sbt_homework_slide(
        sbt_page_info="Sách bài tập Tin học 10 (KNTT) - Trang 66 đến 67 (Bài 32.1 đến 32.10)",
        exercise_items=[
            "32.1: Tách riêng phần Tên, Họ, Đệm từ một xâu họ tên đầy đủ nhập từ bàn phím.",
            "32.2: Tìm và liệt kê các tháng đột biến sản lượng điện (A[k-1] < A[k] và A[k] > A[k+1]).",
            "32.3: Đếm số lần lặp của mẫu chuỗi con trong chuỗi gốc theo 2 chế độ: có chồng lấn và không chồng lấn.",
            "32.4: Tìm dãy con liên tục có độ dài lớn nhất bao gồm các số bằng nhau trong mảng A.",
            "32.5: Quy đổi số ngày n tính từ ngày 1-1-1990 thành ngày, tháng, năm cụ thể (chuẩn phần mềm bảng tính).",
            "32.6: Ngược lại với 32.5: Nhập chuỗi ngày-tháng-năm, tính tổng số ngày đã trôi qua kể từ 1-1-1990.",
            "32.7: Sắp xếp danh sách học sinh theo thứ tự bảng mã Unicode.",
            "32.8: Mở rộng 32.7: Sắp xếp học sinh theo chuẩn từ điển tiếng Việt (ưu tiên Tên -> Họ -> Đệm).",
            "32.9: Tối ưu hóa phân tích thừa số nguyên tố với cận căn bậc hai sqrt(n).",
            "32.10: Mô phỏng bài toán liên môn Vật lý 10: Chuyển động ném xiên của hòn đá/tên lửa (T, H, L)."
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
    output_path = os.path.join(output_dir, "bai-32-on-tap-lap-trinh-python.pptx")
    engine.save(output_path)
    print(f"[OK] Da tao thanh cong bai giang PowerPoint tai: {output_path}")

if __name__ == "__main__":
    create_bai32_presentation()
