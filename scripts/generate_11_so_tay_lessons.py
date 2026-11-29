# -*- coding: utf-8 -*-
"""
VietTeach - Sổ Tay Tra Cứu Nhanh Lập Trình Python 10 (Phiên bản Tinh hoa 11 Chuyên đề)
- Gộp các bài cùng nội dung:
  + Chuyên đề 07: List toàn tập (SGK 22 + 23)
  + Chuyên đề 08: Xâu kí tự & Xử lý văn bản toàn tập (SGK 24 + 25)
  + Chuyên đề 09: Hàm, Tham số & Phạm vi biến (SGK 26 + 27 + 28)
  + Chuyên đề 10: Phân loại lỗi, Kiểm thử & Gỡ lỗi (SGK 29 + 30)
  + Chuyên đề 11: Mô hình hóa thuật toán & Tổng ôn thực chiến (SGK 31 + 32)
- Tăng cỡ chữ lên chuẩn dễ đọc (text-xs / text-sm, 12px - 14px, Consolas 12px), tăng khoảng cách dòng.
- Tự động lưu tiến độ 11 bài bằng localStorage.
"""

import os
import sys
import glob

sys.stdout.reconfigure(encoding='utf-8')

OUT_DIR = r"D:\GitHub\VietTeach\so-tay-python"
os.makedirs(OUT_DIR, exist_ok=True)

LESSON_PAGES = [
    # CHUYÊN ĐỀ 01
    {
        "id": "01",
        "sgk": "16",
        "title": "Ngôn ngữ lập trình bậc cao và Môi trường Python",
        "category": "Cú pháp & Vào ra",
        "cat_color": "blue",
        "tags": ["Thông dịch", "Biên dịch", "IDLE Shell", "Script .py", "Thụt lề"],
        "summary": "3 thế hệ ngôn ngữ lập trình, so sánh trình biên dịch vs thông dịch, 2 chế độ IDLE, 4 quy tắc cú pháp sống còn.",
        "file": "bai-01-ngon-ngu-lap-trinh-bac-cao-va-python.html",
        "sgk_link": "../lessons/lop-10/bai-16-ngon-ngu-lap-trinh-bac-cao-va-python.html",
        "cards": [
            {
                "num": "1",
                "title": "3 Thế hệ Ngôn ngữ & Chương trình dịch",
                "badge": "Lý thuyết nền tảng",
                "content": """
                <div class="overflow-x-auto mb-2.5">
                  <table class="w-full text-xs notebook-table border-collapse">
                    <thead>
                      <tr class="text-slate-800 text-left">
                        <th class="py-1.5 px-3">Thế hệ ngôn ngữ</th>
                        <th class="py-1.5 px-3">Cú pháp & Bản chất</th>
                        <th class="py-1.5 px-3">Khả năng thực thi</th>
                        <th class="py-1.5 px-3">Đại diện</th>
                      </tr>
                    </thead>
                    <tbody>
                      <tr>
                        <td class="py-1.5 px-3 font-bold">1. Ngôn ngữ máy</td>
                        <td class="py-1.5 px-3">Toàn dãy bit <code class="code-font text-rose-600 font-bold">0</code> và <code class="code-font text-rose-600 font-bold">1</code></td>
                        <td class="py-1.5 px-3 text-emerald-700 font-semibold">Máy tính hiểu & chạy trực tiếp</td>
                        <td class="py-1.5 px-3 text-slate-500">Mã máy CPU</td>
                      </tr>
                      <tr>
                        <td class="py-1.5 px-3 font-bold">2. Hợp ngữ (Assembly)</td>
                        <td class="py-1.5 px-3">Từ viết tắt (<code class="code-font text-blue-700 font-bold">ADD, SUB, MOV</code>)</td>
                        <td class="py-1.5 px-3 text-slate-600">Cần trình dịch Assembler</td>
                        <td class="py-1.5 px-3 text-slate-500">x86, ARM</td>
                      </tr>
                      <tr class="bg-emerald-50/60">
                        <td class="py-1.5 px-3 font-bold text-emerald-900">3. Ngôn ngữ bậc cao</td>
                        <td class="py-1.5 px-3">Gần <span class="highlighter-yellow font-bold">tiếng Anh & toán học</span></td>
                        <td class="py-1.5 px-3 font-bold text-blue-800">Độc lập phần cứng (Viết 1 lần, chạy mọi nơi)</td>
                        <td class="py-1.5 px-3 font-bold text-emerald-800">Python, C++, Java</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
                  <div class="p-2.5 rounded-xl bg-slate-50 border border-slate-300">
                    <span class="font-bold text-slate-900">⚙️ Trình biên dịch (Compiler):</span> Dịch <span class="underline font-bold">toàn bộ mã nguồn</span> thành file nhị phân (.exe) trước khi chạy. Lỗi 1 dòng là dừng cả bài. <em>(Ví dụ: C/C++, Pascal)</em>
                  </div>
                  <div class="p-2.5 rounded-xl bg-emerald-50 border border-emerald-300">
                    <span class="font-bold text-emerald-900">🐍 Trình thông dịch (Interpreter):</span> Dịch & thực thi <span class="underline font-bold">tuần tự từng dòng lệnh</span>. Lỗi ở đâu báo ngay ở đó ➔ Cực kỳ dễ học, tiện debug! <em>(Ví dụ: Python)</em>
                  </div>
                </div>
                """
            },
            {
                "num": "2",
                "title": "2 Chế độ làm việc trong Python IDLE",
                "badge": "Môi trường IDLE",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs">
                  <div class="p-3 rounded-2xl border border-slate-700 bg-slate-900 text-slate-100 space-y-1.5">
                    <div class="flex items-center justify-between font-bold text-amber-300">
                      <span class="text-sm font-bold">1. Chế độ tương tác (Shell)</span>
                      <span class="code-font text-xs text-emerald-400">Dấu nhắc >>></span>
                    </div>
                    <p class="text-slate-300 text-xs">Gõ lệnh trực tiếp sau dấu <code>>>></code> rồi nhấn <strong>Enter</strong> để xem kết quả tức thì. Dùng tính nhanh, kiểm tra cú pháp.</p>
                    <div class="bg-black/60 p-2 rounded-xl code-font text-xs text-emerald-400 space-y-0.5">
                      <div>>>> print("Xin chao Python!")</div>
                      <div class="text-white pl-2">Xin chao Python!</div>
                      <div>>>> 2026 + 24</div>
                      <div class="text-white pl-2">2050</div>
                    </div>
                  </div>
                  <div class="p-3 rounded-2xl border border-blue-400 bg-blue-50/80 space-y-1.5">
                    <div class="flex items-center justify-between font-bold text-blue-900">
                      <span class="text-sm font-bold">2. Chế độ tệp (Script Mode)</span>
                      <span class="code-font text-xs text-blue-700 font-bold">Phím F5</span>
                    </div>
                    <p class="text-slate-700 text-xs">Vào <code class="bg-white px-1.5 py-0.5 rounded border">File > New File</code> (Ctrl+N). Soạn nhiều dòng lệnh, lưu tệp có đuôi <code class="code-font font-bold text-rose-700">.py</code> rồi nhấn <strong>F5</strong> để chạy.</p>
                    <div class="bg-white p-2 rounded-xl code-font text-xs text-slate-800 border border-slate-300 space-y-0.5">
                      <div class="text-slate-400"># Tệp: chao.py</div>
                      <div>ten = "Nam"</div>
                      <div>print("Xin chao ban", ten)</div>
                    </div>
                  </div>
                </div>
                <div class="text-xs bg-amber-50 border border-amber-200 p-2 rounded-xl text-amber-900 mt-2 flex items-center gap-1.5">
                  <span>💡 <strong>Mẹo Shell:</strong> Nhấn <kbd class="bg-white px-1.5 py-0.5 border rounded font-bold">Alt + P</kbd> để lấy lại lệnh vừa gõ; <kbd class="bg-white px-1.5 py-0.5 border rounded font-bold">Alt + N</kbd> để chuyển sang lệnh kế tiếp.</span>
                </div>
                """
            },
            {
                "num": "3",
                "title": "4 Quy tắc cú pháp sống còn trong Python",
                "badge": "Bắt buộc tuân thủ",
                "content": """
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs">
                  <div class="p-2.5 rounded-xl bg-slate-50 border border-slate-200">
                    <span class="font-bold text-slate-900 text-sm font-bold">🔠 1. Phân biệt chữ hoa / thường:</span>
                    <p class="text-slate-600 text-xs mt-1">Python phân biệt hoa - thường: <code class="code-font text-emerald-700 font-bold">print()</code> đúng, <code class="code-font text-rose-600 font-bold">Print()</code> báo lỗi! Biến <code class="code-font font-bold">x</code> và <code class="code-font font-bold">X</code> là 2 biến hoàn toàn khác nhau.</p>
                  </div>
                  <div class="p-2.5 rounded-xl bg-emerald-50/60 border border-emerald-300">
                    <span class="font-bold text-emerald-950 text-sm font-bold">📐 2. Thụt lề (Indentation):</span>
                    <p class="text-slate-700 text-xs mt-1">Quy chuẩn <span class="font-bold text-emerald-800">4 dấu cách (Space)</span> để tạo khối lệnh bên trong if, for, while, def. Tuyệt đối không dùng ngoặc <code>{ }</code> để gom khối lệnh!</p>
                  </div>
                  <div class="p-2.5 rounded-xl bg-slate-50 border border-slate-200">
                    <span class="font-bold text-slate-900 text-sm font-bold">📝 3. Chú thích (Comment):</span>
                    <p class="text-slate-600 text-xs mt-1">Dùng dấu <code class="code-font text-blue-700 font-bold">#</code> cho chú thích 1 dòng; dùng cặp 3 nháy <code class="code-font text-blue-700 font-bold">'''</code> hoặc <code class="code-font text-blue-700 font-bold">\"\"\"</code> cho nhiều dòng. Trình thông dịch sẽ bỏ qua khi chạy.</p>
                  </div>
                  <div class="p-2.5 rounded-xl bg-slate-50 border border-slate-200">
                    <span class="font-bold text-slate-900 text-sm font-bold">⭕ 4. Lệnh gọi hàm luôn có cặp ngoặc ( ):</span>
                    <p class="text-slate-600 text-xs mt-1">Bắt buộc viết <code class="code-font text-emerald-700 font-bold">print(...)</code>, viết kiểu Python 2 cũ <code class="code-font text-rose-600">print "Hello"</code> sẽ báo lỗi cú pháp lập tức.</p>
                  </div>
                </div>
                """
            },
            {
                "num": "4",
                "title": "Bảng Lệnh Thử Nghiệm Nhanh & 4 Bẫy Lỗi Vỡ Lòng",
                "badge": "Tra cứu & Bẫy lỗi",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs">
                  <div class="p-2.5 bg-white rounded-xl border border-slate-300">
                    <span class="font-bold text-slate-900 text-sm font-bold">💻 Lệnh print() & Phép tính Shell:</span>
                    <div class="code-font text-xs space-y-1 mt-1.5">
                      <div>print("Xin chao!") <span class="text-slate-400">➔ Xin chao!</span></div>
                      <div>print("Tuoi:", 16) <span class="text-slate-400">➔ Tuoi: 16</span></div>
                      <div>7 / 2 <span class="text-slate-400">➔ 3.5 (phép chia thực luôn trả về float)</span></div>
                      <div>7 // 2 <span class="text-slate-400">➔ 3 (chia lấy nguyên) | 7 % 2 ➔ 1 (chia dư)</span></div>
                    </div>
                  </div>
                  <div class="p-2.5 bg-rose-50/80 rounded-xl border border-rose-300 text-rose-950">
                    <span class="font-bold text-rose-800 text-sm font-bold">⚠️ 4 Bẫy lỗi vỡ lòng:</span>
                    <ul class="list-disc list-inside text-xs space-y-1 mt-1.5">
                      <li><strong>NameError:</strong> Gõ hoa chữ P (<code class="code-font">Print</code>) ➔ Viết thường <code class="code-font">print</code>!</li>
                      <li><strong>SyntaxError:</strong> Quên đóng nháy (<code class="code-font">print("Hi)</code>) ➔ Đóng nháy đủ!</li>
                      <li><strong>IndentationError:</strong> Tự ý thụt lề dòng đầu tiên ➔ Viết sát lề trái!</li>
                      <li><strong>Missing ():</strong> Viết <code class="code-font">print "A"</code> ➔ Thêm ngoặc <code class="code-font">print("A")</code>!</li>
                    </ul>
                  </div>
                </div>
                """
            }
        ]
    },

    # CHUYÊN ĐỀ 02
    {
        "id": "02",
        "sgk": "17",
        "title": "Biến, Kiểu dữ liệu & Phép toán số học",
        "category": "Cú pháp & Vào ra",
        "cat_color": "blue",
        "tags": ["Biến", "Kiểu dữ liệu", "Phép toán // % **", "Gán đa biến"],
        "summary": "Quy tắc đặt tên biến, 4 kiểu dữ liệu cơ sở, hàm type(), trọn bộ toán tử số học và cơ chế gán đa biến hoán đổi giá trị.",
        "file": "bai-02-bien-va-lenh-gan.html",
        "sgk_link": "../lessons/lop-10/bai-17-bien-va-lenh-gan.html",
        "cards": [
            {
                "num": "1",
                "title": "Quy tắc đặt tên Biến & 4 Kiểu dữ liệu cơ sở",
                "badge": "Quy chuẩn biến",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs">
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-slate-900 text-sm font-bold">🏷️ 3 Quy tắc đặt tên biến chuẩn:</span>
                    <ul class="list-disc list-inside space-y-1 text-slate-700">
                      <li>Chỉ chứa chữ cái (<code class="code-font">a-z, A-Z</code>), chữ số (<code class="code-font">0-9</code>) và dấu gạch dưới (<code class="code-font">_</code>).</li>
                      <li><span class="highlighter-yellow font-bold">Không bắt đầu bằng chữ số</span>: <code class="code-font text-emerald-700 font-bold">x1, diem_toan</code> (ĐÚNG); <code class="code-font text-rose-600 font-bold">1x, 2a</code> (SAI).</li>
                      <li>Không trùng với <strong>Từ khóa (Keywords)</strong>: <code class="code-font text-rose-600">if, for, while, def, class, in...</code></li>
                    </ul>
                  </div>
                  <div class="p-3 bg-emerald-50/70 rounded-2xl border border-emerald-300 space-y-1.5">
                    <span class="font-bold text-emerald-950 text-sm font-bold">📦 4 Kiểu dữ liệu cơ sở (Kiểm tra bằng type()):</span>
                    <div class="code-font text-xs space-y-1">
                      <div><strong class="text-blue-700">int:</strong> Số nguyên (<code class="text-slate-800">x = 10, -5</code>) ➔ <code class="text-slate-500">type(x) ➔ &lt;class 'int'&gt;</code></div>
                      <div><strong class="text-emerald-700">float:</strong> Số thực (<code class="text-slate-800">pi = 3.14, 2.0</code>) ➔ <code class="text-slate-500">&lt;class 'float'&gt;</code></div>
                      <div><strong class="text-amber-700">str:</strong> Xâu kí tự (<code class="text-slate-800">s = "Python", '10'</code>) ➔ <code class="text-slate-500">&lt;class 'str'&gt;</code></div>
                      <div><strong class="text-purple-700">bool:</strong> Lôgic (<code class="text-slate-800">ok = True, False</code>) ➔ <code class="text-slate-500">&lt;class 'bool'&gt;</code></div>
                    </div>
                  </div>
                </div>
                """
            },
            {
                "num": "2",
                "title": "Bảng Toán tử Số học & Thứ tự ưu tiên",
                "badge": "Toán tử cốt lõi",
                "content": """
                <div class="overflow-x-auto mb-2">
                  <table class="w-full text-xs notebook-table border-collapse">
                    <thead>
                      <tr class="text-slate-800 text-left">
                        <th class="py-1.5 px-3">Phép toán</th>
                        <th class="py-1.5 px-3">Kí hiệu</th>
                        <th class="py-1.5 px-3">Ví dụ biểu thức</th>
                        <th class="py-1.5 px-3">Kết quả</th>
                        <th class="py-1.5 px-3">Ghi chú quan trọng</th>
                      </tr>
                    </thead>
                    <tbody>
                      <tr>
                        <td class="py-1.5 px-3 font-semibold">Cộng, Trừ, Nhân</td>
                        <td class="py-1.5 px-3 code-font text-blue-700 font-bold">+ , - , *</td>
                        <td class="py-1.5 px-3 code-font">5 + 2 * 3</td>
                        <td class="py-1.5 px-3 code-font font-bold text-emerald-700">11</td>
                        <td class="py-1.5 px-3 text-slate-500">Nhân chia trước, cộng trừ sau</td>
                      </tr>
                      <tr class="bg-blue-50/50">
                        <td class="py-1.5 px-3 font-semibold text-blue-900">Chia thực</td>
                        <td class="py-1.5 px-3 code-font text-blue-700 font-bold">/</td>
                        <td class="py-1.5 px-3 code-font">7 / 2</td>
                        <td class="py-1.5 px-3 code-font font-bold text-blue-700">3.5</td>
                        <td class="py-1.5 px-3 font-bold text-rose-700">Luôn trả về số thực float! (kể cả 4/2 ra 2.0)</td>
                      </tr>
                      <tr class="bg-emerald-50/50">
                        <td class="py-1.5 px-3 font-semibold text-emerald-900">Chia lấy nguyên</td>
                        <td class="py-1.5 px-3 code-font text-emerald-700 font-bold">//</td>
                        <td class="py-1.5 px-3 code-font">7 // 2</td>
                        <td class="py-1.5 px-3 code-font font-bold text-emerald-700">3</td>
                        <td class="py-1.5 px-3 text-slate-600">Lấy phần nguyên bỏ phần thập phân</td>
                      </tr>
                      <tr class="bg-amber-50/50">
                        <td class="py-1.5 px-3 font-semibold text-amber-900">Chia lấy dư</td>
                        <td class="py-1.5 px-3 code-font text-amber-700 font-bold">%</td>
                        <td class="py-1.5 px-3 code-font">7 % 2</td>
                        <td class="py-1.5 px-3 code-font font-bold text-amber-700">1</td>
                        <td class="py-1.5 px-3 text-slate-600">Dùng kiểm tra chẵn lẻ (<code class="code-font">n % 2 == 0</code>), chia hết</td>
                      </tr>
                      <tr>
                        <td class="py-1.5 px-3 font-semibold">Lũy thừa (Mũ)</td>
                        <td class="py-1.5 px-3 code-font text-purple-700 font-bold">**</td>
                        <td class="py-1.5 px-3 code-font">2 ** 3</td>
                        <td class="py-1.5 px-3 code-font font-bold text-purple-700">8</td>
                        <td class="py-1.5 px-3 text-slate-500">2 mũ 3 = 8 (Ưu tiên cao nhất)</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """
            },
            {
                "num": "3",
                "title": "Cơ chế Lệnh gán & Kỹ thuật hoán đổi giá trị",
                "badge": "Kỹ thuật code",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs">
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-slate-900 text-sm font-bold">🔄 Gán đồng thời & Hoán đổi (Swap):</span>
                    <p class="text-slate-600">Python cho phép hoán đổi 2 biến trong 1 dòng lệnh mà <strong>không cần biến trung gian</strong>:</p>
                    <div class="bg-slate-900 text-slate-100 p-2.5 rounded-xl code-font text-xs space-y-1">
                      <div class="text-emerald-400">a, b = 5, 10</div>
                      <div class="text-amber-300">a, b = b, a  # Hoan doi tuc thi!</div>
                      <div>print(a, b)   <span class="text-slate-400"># In ra: 10 5</span></div>
                    </div>
                  </div>
                  <div class="p-3 bg-amber-50/80 rounded-2xl border border-amber-300 space-y-1.5">
                    <span class="font-bold text-amber-900 text-sm font-bold">⚡ Toán tử gán rút gọn:</span>
                    <div class="code-font text-xs space-y-1 text-slate-800">
                      <div><code class="text-blue-700 font-bold">x += 1</code>  ➔ tương đương <code class="text-slate-500">x = x + 1</code> (tăng x lên 1)</div>
                      <div><code class="text-blue-700 font-bold">s += a</code>  ➔ tương đương <code class="text-slate-500">s = s + a</code> (cộng dồn vào s)</div>
                      <div><code class="text-blue-700 font-bold">x *= 2</code>  ➔ tương đương <code class="text-slate-500">x = x * 2</code> (nhân đôi x)</div>
                      <div><code class="text-blue-700 font-bold">x //= 10</code> ➔ tương đương <code class="text-slate-500">x = x // 10</code> (bỏ chữ số cuối)</div>
                    </div>
                  </div>
                </div>
                """
            }
        ]
    },

    # CHUYÊN ĐỀ 03
    {
        "id": "03",
        "sgk": "18",
        "title": "Các lệnh Vào - Ra đơn giản & Ép kiểu dữ liệu",
        "category": "Cú pháp & Vào ra",
        "cat_color": "blue",
        "tags": ["input()", "print()", "Ép kiểu int() float()", "sep end", "f-string"],
        "summary": "Bản chất hàm input() luôn trả về xâu, các hàm ép kiểu dữ liệu int/float/str, tùy biến lệnh print() với tham số sep, end và định dạng f-string.",
        "file": "bai-03-cac-lenh-vao-ra-don-gian.html",
        "sgk_link": "../lessons/lop-10/bai-18-cac-lenh-vao-ra-don-gian.html",
        "cards": [
            {
                "num": "1",
                "title": "Bản chất hàm input(), Sơ đồ luồng dữ liệu & Ép kiểu",
                "badge": "Nhập dữ liệu",
                "content": """
                <!-- SƠ ĐỒ TRỰC QUAN LUỒNG BIẾN ĐỔI KIỂU DỮ LIỆU -->
                <div class="p-3 bg-gradient-to-r from-indigo-50 via-blue-50 to-emerald-50 border-2 border-indigo-200 rounded-2xl mb-3 text-xs shadow-sm">
                  <div class="font-bold text-indigo-950 mb-2 flex items-center gap-1.5 text-sm">
                    <span>🧠 Sơ đồ tư duy: Hành trình của dữ liệu từ bàn phím vào bộ nhớ</span>
                  </div>
                  <div class="grid grid-cols-1 md:grid-cols-3 gap-2.5">
                    <div class="p-2.5 bg-white rounded-xl border border-indigo-200 flex items-center gap-2.5">
                      <span class="w-8 h-8 rounded-lg bg-indigo-600 text-white font-bold flex items-center justify-center text-sm flex-shrink-0">⌨️</span>
                      <div>
                        <div class="font-bold text-slate-800">1. Người dùng gõ</div>
                        <div class="code-font text-blue-700 font-bold bg-slate-100 px-1.5 py-0.5 rounded text-xs inline-block mt-0.5">5</div>
                      </div>
                    </div>
                    <div class="p-2.5 bg-white rounded-xl border border-amber-300 flex items-center gap-2.5">
                      <span class="w-8 h-8 rounded-lg bg-amber-500 text-white font-bold flex items-center justify-center text-sm flex-shrink-0">📥</span>
                      <div>
                        <div class="font-bold text-slate-800">2. input() đọc vào</div>
                        <div class="code-font text-amber-800 font-bold bg-amber-50 px-1.5 py-0.5 rounded text-xs border border-amber-200 inline-block mt-0.5">"5" (str - Xâu chữ)</div>
                      </div>
                    </div>
                    <div class="p-2.5 bg-white rounded-xl border border-emerald-300 flex items-center gap-2.5">
                      <span class="w-8 h-8 rounded-lg bg-emerald-600 text-white font-bold flex items-center justify-center text-sm flex-shrink-0">⚙️</span>
                      <div>
                        <div class="font-bold text-slate-800">3. int() ép kiểu</div>
                        <div class="code-font text-emerald-800 font-bold bg-emerald-50 px-1.5 py-0.5 rounded text-xs border border-emerald-200 inline-block mt-0.5">5 (int - Số nguyên)</div>
                      </div>
                    </div>
                  </div>
                </div>

                <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs mb-2.5">
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-slate-900 text-sm font-bold">❌ Bẫy lỗi không ép kiểu (Ghép xâu):</span>
                    <div class="code-font text-xs bg-slate-100 p-2.5 rounded-xl text-rose-800 space-y-0.5">
                      <div>a = input("Nhập số a: ")  <span class="text-slate-400"># Người dùng nhập 5</span></div>
                      <div>b = input("Nhập số b: ")  <span class="text-slate-400"># Người dùng nhập 3</span></div>
                      <div>print(a + b) <span class="font-bold text-rose-700"># Ra "53" (Ghép xâu chữ, SAI!)</span></div>
                    </div>
                  </div>
                  <div class="p-3 bg-emerald-50 rounded-2xl border border-emerald-300 space-y-1.5">
                    <span class="font-bold text-emerald-950 text-sm font-bold">✅ Nhập đúng chuẩn có ép kiểu số học:</span>
                    <div class="code-font text-xs bg-white p-2.5 rounded-xl text-emerald-800 border border-emerald-200 space-y-0.5">
                      <div>a = <span class="font-bold text-blue-700">int(</span>input("Nhập số a: ")<span class="font-bold text-blue-700">)</span></div>
                      <div>b = <span class="font-bold text-blue-700">int(</span>input("Nhập số b: ")<span class="font-bold text-blue-700">)</span></div>
                      <div>print(a + b) <span class="font-bold text-emerald-700"># Ra 8 (Cộng 2 số nguyên, ĐÚNG!)</span></div>
                    </div>
                  </div>
                </div>

                <!-- CẢNH BÁO BẪY LỖI VALUEERROR -->
                <div class="p-3 bg-rose-50 border border-rose-200 rounded-2xl text-xs text-rose-950 flex items-start gap-2">
                  <span class="text-base flex-shrink-0">⚠️</span>
                  <div>
                    <strong class="text-rose-800 text-sm">Cứu nguy bẫy lỗi ValueError:</strong>
                    Nếu người dùng nhập chữ cái (<code class="code-font">"abc"</code>) hoặc số thập phân (<code class="code-font">"3.14"</code>) vào <code class="code-font font-bold">int(input())</code>, chương trình sẽ crash ngay lập tức với lỗi <code class="code-font font-bold text-rose-700">ValueError: invalid literal for int()</code>!
                    <div class="mt-1 text-slate-700">➔ <strong>Khắc phục:</strong> Khi đề bài yêu cầu nhập số thực, số đo chiều dài, điểm số... BẮT BUỘC dùng <code class="code-font font-bold text-emerald-800">float(input("Nhập điểm: "))</code>.</div>
                  </div>
                </div>
                """
            },
            {
                "num": "2",
                "title": "Tùy biến Xuất dữ liệu print() với sep & end",
                "badge": "Xuất dữ liệu",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs mb-2.5">
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-slate-900 text-sm font-bold">1. Tham số sep (Ký tự ngăn cách):</span>
                    <p class="text-slate-600 text-xs">Mặc định <code class="code-font font-bold">sep=" "</code> (1 dấu cách). Thay đổi để tạo định dạng ngày tháng, danh sách:</p>
                    <div class="code-font text-xs bg-slate-900 text-emerald-400 p-2.5 rounded-xl space-y-1">
                      <div>print(29, 11, 2026, sep="/")</div>
                      <div class="text-white"># Kết quả: 29/11/2026</div>
                      <div>print("Hà Nội", "Đà Nẵng", "TP.HCM", sep=" ➔ ")</div>
                      <div class="text-white"># Kết quả: Hà Nội ➔ Đà Nẵng ➔ TP.HCM</div>
                      <div class="text-amber-300">print("A", "B", "C", sep="") # Viết liền: ABC</div>
                    </div>
                  </div>
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-slate-900 text-sm font-bold">2. Tham số end (Ký tự kết thúc dòng):</span>
                    <p class="text-slate-600 text-xs">Mặc định <code class="code-font font-bold">end="\\n"</code> (tự động xuống dòng). Đổi ký tự để in trên cùng 1 hàng:</p>
                    <div class="code-font text-xs bg-slate-900 text-emerald-400 p-2.5 rounded-xl space-y-1">
                      <div>print("Xin chào", end=" ")</div>
                      <div>print("bạn học sinh!")</div>
                      <div class="text-white"># Kết quả: Xin chào bạn học sinh!</div>
                      <div class="text-slate-400"># In dãy số cách nhau dấu phẩy:</div>
                      <div>for i in range(1, 4): print(i, end=", ")</div>
                      <div class="text-amber-300"># Kết quả: 1, 2, 3, </div>
                    </div>
                  </div>
                </div>
                """
            },
            {
                "num": "3",
                "title": "Định dạng ngõ ra chuyên nghiệp với f-string (Mở rộng THPT)",
                "badge": "Tuyệt chiêu f-string",
                "content": """
                <div class="overflow-x-auto mb-2">
                  <table class="w-full text-xs notebook-table border-collapse">
                    <thead>
                      <tr class="text-slate-800 text-left">
                        <th class="py-1.5 px-3">Cú pháp f-string</th>
                        <th class="py-1.5 px-3">Dữ liệu mẫu</th>
                        <th class="py-1.5 px-3">Kết quả hiển thị</th>
                        <th class="py-1.5 px-3">Ý nghĩa & Ứng dụng thực tế</th>
                      </tr>
                    </thead>
                    <tbody>
                      <tr>
                        <td class="py-1.5 px-3 code-font font-bold text-blue-700">f"{ten} đạt {diem} điểm"</td>
                        <td class="py-1.5 px-3 code-font">ten="An", diem=9</td>
                        <td class="py-1.5 px-3 code-font text-emerald-700 font-bold">An đạt 9 điểm</td>
                        <td class="py-1.5 px-3 text-slate-600">Nhúng trực tiếp biến hoặc biểu thức vào dấu <code>{ }</code></td>
                      </tr>
                      <tr class="bg-amber-50/50">
                        <td class="py-1.5 px-3 code-font font-bold text-amber-800">f"{pi:.2f}"</td>
                        <td class="py-1.5 px-3 code-font">pi = 3.14159265</td>
                        <td class="py-1.5 px-3 code-font font-bold text-amber-700">3.14</td>
                        <td class="py-1.5 px-3 font-semibold text-amber-900">Làm tròn số thực lấy đúng 2 chữ số thập phân</td>
                      </tr>
                      <tr>
                        <td class="py-1.5 px-3 code-font font-bold text-purple-700">f"{ti_le:.1%}"</td>
                        <td class="py-1.5 px-3 code-font">ti_le = 0.8564</td>
                        <td class="py-1.5 px-3 code-font font-bold text-purple-700">85.6%</td>
                        <td class="py-1.5 px-3 text-slate-600">Định dạng tỉ lệ phần trăm, tự nhân 100 và thêm dấu %</td>
                      </tr>
                      <tr class="bg-blue-50/40">
                        <td class="py-1.5 px-3 code-font font-bold text-blue-700">f"{tien:,}"</td>
                        <td class="py-1.5 px-3 code-font">tien = 1500000</td>
                        <td class="py-1.5 px-3 code-font font-bold text-blue-800">1,500,000</td>
                        <td class="py-1.5 px-3 text-slate-600">Phân tách hàng nghìn bằng dấu phẩy theo chuẩn quốc tế</td>
                      </tr>
                      <tr>
                        <td class="py-1.5 px-3 code-font font-bold text-emerald-700">f"{ten:&lt;10} | {diem:&gt;5.1f}"</td>
                        <td class="py-1.5 px-3 code-font">ten="Nam", diem=8.5</td>
                        <td class="py-1.5 px-3 code-font text-slate-800 font-bold">Nam        |   8.5</td>
                        <td class="py-1.5 px-3 text-slate-600">Căn lề cột: <code class="code-font">&lt;10</code> canh trái rộng 10, <code class="code-font">&gt;5</code> canh phải rộng 5</td>
                      </tr>
                      <tr class="bg-slate-50">
                        <td class="py-1.5 px-3 code-font font-bold text-slate-800">f"{x=}"</td>
                        <td class="py-1.5 px-3 code-font">x = 100</td>
                        <td class="py-1.5 px-3 code-font text-emerald-700 font-bold">x=100</td>
                        <td class="py-1.5 px-3 text-slate-600">In cả tên biến và giá trị (cực kỳ tiện lợi khi gỡ lỗi debug)</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """
            },
            {
                "num": "4",
                "title": "🎯 Thử tài đoán nhanh Output (Interactive Mini-Quiz)",
                "badge": "Tự luyện phản xạ",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
                  <!-- CÂU HỎI 1 -->
                  <div class="p-3.5 bg-white rounded-2xl border-2 border-slate-700 space-y-2">
                    <div class="flex items-center justify-between font-bold text-slate-900 text-sm">
                      <span>Câu hỏi 1: Đoán kết quả in ra?</span>
                      <span class="bg-blue-100 text-blue-800 px-2 py-0.5 rounded text-xs">sep & end</span>
                    </div>
                    <div class="code-font text-xs bg-slate-900 text-slate-100 p-2.5 rounded-xl space-y-0.5">
                      <div>print("A", "B", sep="*", end="#")</div>
                      <div>print("C", "D", sep="-")</div>
                    </div>
                    <details class="cursor-pointer group">
                      <summary class="font-bold text-blue-700 hover:text-blue-900 list-none flex items-center justify-between p-2 rounded-xl bg-blue-50 border border-blue-200 transition">
                        <span>👉 Bấm để xem Đáp án & Phân tích</span>
                        <i class="ph-bold ph-caret-down group-open:rotate-180 transition-transform"></i>
                      </summary>
                      <div class="mt-2 p-2.5 bg-emerald-50 border border-emerald-300 rounded-xl text-emerald-950 space-y-1">
                        <div class="font-bold text-emerald-800 text-sm">✅ Kết quả: <code class="code-font bg-white px-2 py-0.5 rounded border border-emerald-400">A*B#C-D</code></div>
                        <p class="text-slate-700"><strong>Phân tích:</strong> Lệnh đầu in ra <code class="code-font">A*B</code> (do <code class="code-font">sep="*"</code>), kết thúc bằng ký tự <code class="code-font">#</code> và không xuống dòng (do <code class="code-font">end="#"</code>). Lệnh thứ hai in tiếp ngay sau đó là <code class="code-font">C-D</code>.</p>
                      </div>
                    </details>
                  </div>

                  <!-- CÂU HỎI 2 -->
                  <div class="p-3.5 bg-white rounded-2xl border-2 border-slate-700 space-y-2">
                    <div class="flex items-center justify-between font-bold text-slate-900 text-sm">
                      <span>Câu hỏi 2: Phép nhân xâu vs nhân số?</span>
                      <span class="bg-amber-100 text-amber-800 px-2 py-0.5 rounded text-xs">Kiểu dữ liệu</span>
                    </div>
                    <div class="code-font text-xs bg-slate-900 text-slate-100 p-2.5 rounded-xl space-y-0.5">
                      <div>x = "20"  # Xâu kí tự</div>
                      <div>y = 5     # Số nguyên</div>
                      <div>print(x * 2, y * 2)</div>
                    </div>
                    <details class="cursor-pointer group">
                      <summary class="font-bold text-blue-700 hover:text-blue-900 list-none flex items-center justify-between p-2 rounded-xl bg-blue-50 border border-blue-200 transition">
                        <span>👉 Bấm để xem Đáp án & Phân tích</span>
                        <i class="ph-bold ph-caret-down group-open:rotate-180 transition-transform"></i>
                      </summary>
                      <div class="mt-2 p-2.5 bg-emerald-50 border border-emerald-300 rounded-xl text-emerald-950 space-y-1">
                        <div class="font-bold text-emerald-800 text-sm">✅ Kết quả: <code class="code-font bg-white px-2 py-0.5 rounded border border-emerald-400">2020 10</code></div>
                        <p class="text-slate-700"><strong>Phân tích:</strong> <code class="code-font">x</code> là kiểu xâu (str) nên toán tử <code class="code-font">* 2</code> sẽ nhân bản lặp lại xâu thành <code class="code-font">"2020"</code>; còn <code class="code-font">y</code> là số nguyên (int) nên <code class="code-font">* 2</code> thực hiện phép nhân toán học ra <code class="code-font">10</code>.</p>
                      </div>
                    </details>
                  </div>
                </div>
                """
            }
        ]
    },

    # CHUYÊN ĐỀ 04
    {
        "id": "04",
        "sgk": "19",
        "title": "Cấu trúc Rẽ nhánh if - elif - else",
        "category": "Cấu trúc điều khiển",
        "cat_color": "emerald",
        "tags": ["if", "elif", "else", "and or not", "Toán tử so sánh"],
        "summary": "Cú pháp rẽ nhánh dạng thiếu, dạng đủ và nhiều nhánh elif; bảng toán tử so sánh & toán tử logic and/or/not; bẫy lỗi dấu hai chấm và thụt lề.",
        "file": "bai-04-cau-lenh-re-nhanh-if.html",
        "sgk_link": "../lessons/lop-10/bai-19-cau-lenh-re-nhanh-if.html",
        "cards": [
            {
                "num": "1",
                "title": "3 Dạng Cú pháp Cấu trúc Rẽ nhánh",
                "badge": "Cú pháp rẽ nhánh",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-3 gap-2.5 text-xs">
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-slate-900 text-sm font-bold">1. Dạng thiếu (1 nhánh):</span>
                    <div class="code-font text-xs bg-slate-900 text-emerald-400 p-2.5 rounded-xl space-y-0.5">
                      <div class="text-amber-300">if dieu_kien:</div>
                      <div class="pl-4 text-white">khoi_lenh</div>
                    </div>
                    <p class="text-slate-600 text-xs">Nếu điều kiện Đúng ➔ thực hiện khối lệnh; nếu Sai ➔ bỏ qua.</p>
                  </div>
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-slate-900 text-sm font-bold">2. Dạng đủ (2 nhánh):</span>
                    <div class="code-font text-xs bg-slate-900 text-emerald-400 p-2.5 rounded-xl space-y-0.5">
                      <div class="text-amber-300">if dieu_kien:</div>
                      <div class="pl-4 text-white">lenh_khi_dung</div>
                      <div class="text-amber-300">else:</div>
                      <div class="pl-4 text-white">lenh_khi_sai</div>
                    </div>
                    <p class="text-slate-600 text-xs">Đúng chạy nhánh if, Sai chạy nhánh else. Không bao giờ chạy cả hai.</p>
                  </div>
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-slate-900 text-sm font-bold">3. Nhiều nhánh (elif):</span>
                    <div class="code-font text-xs bg-slate-900 text-emerald-400 p-2.5 rounded-xl space-y-0.5">
                      <div class="text-amber-300">if dk_1:</div>
                      <div class="pl-4 text-white">lenh_1</div>
                      <div class="text-amber-300">elif dk_2:</div>
                      <div class="pl-4 text-white">lenh_2</div>
                      <div class="text-amber-300">else:</div>
                      <div class="pl-4 text-white">lenh_con_lai</div>
                    </div>
                    <p class="text-slate-600 text-xs">Kiểm tra tuần tự từ trên xuống dưới, gặp điều kiện đúng đầu tiên là dừng.</p>
                  </div>
                </div>
                """
            },
            {
                "num": "2",
                "title": "Toán tử So sánh & Toán tử Lôgic (and / or / not)",
                "badge": "Biểu thức điều kiện",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs">
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-slate-900 text-sm font-bold">⚖️ 6 Toán tử so sánh cơ bản:</span>
                    <div class="code-font text-xs space-y-1 text-slate-800">
                      <div><code class="text-blue-700 font-bold">==</code> : So sánh bằng (<code class="text-rose-600 font-bold">Lưu ý: 2 dấu bằng!</code> 1 dấu = là phép gán)</div>
                      <div><code class="text-blue-700 font-bold">!=</code> : So sánh khác nhau</div>
                      <div><code class="text-blue-700 font-bold">&gt; , &lt;</code> : Lớn hơn, Nhỏ hơn</div>
                      <div><code class="text-blue-700 font-bold">&gt;= , &lt;=</code> : Lớn hơn hoặc bằng, Nhỏ hơn hoặc bằng</div>
                    </div>
                  </div>
                  <div class="p-3 bg-emerald-50/70 rounded-2xl border border-emerald-300 space-y-1.5">
                    <span class="font-bold text-emerald-950 text-sm font-bold">🔗 3 Toán tử lôgic kết hợp:</span>
                    <div class="code-font text-xs space-y-1.5 text-slate-800">
                      <div><strong class="text-blue-700 font-bold">and:</strong> ĐÚNG khi <span class="underline font-bold">cả hai</span> cùng đúng (<code class="text-slate-600">diem &gt;= 8 and hk == 'Tot'</code>)</div>
                      <div><strong class="text-amber-700 font-bold">or:</strong> ĐÚNG khi <span class="underline font-bold">ít nhất một</span> vế đúng (<code class="text-slate-600">tuoi &lt; 6 or tuoi &gt;= 60</code>)</div>
                      <div><strong class="text-purple-700 font-bold">not:</strong> Đảo ngược giá trị chân lí (<code class="text-slate-600">not (a == b)</code>)</div>
                    </div>
                  </div>
                </div>
                """
            }
        ]
    },

    # CHUYÊN ĐỀ 05
    {
        "id": "05",
        "sgk": "20",
        "title": "Vòng lặp xác định for & Hàm range()",
        "category": "Cấu trúc điều khiển",
        "cat_color": "emerald",
        "tags": ["for", "range()", "Vòng lặp xác định", "Cộng dồn", "Đếm"],
        "summary": "Cơ chế duyệt của vòng lặp for, 3 biến thể quan trọng của hàm range(start, stop, step), kỹ thuật đếm và tính tổng tích lũy.",
        "file": "bai-05-cau-lenh-lap-for.html",
        "sgk_link": "../lessons/lop-10/bai-20-cau-lenh-lap-for.html",
        "cards": [
            {
                "num": "1",
                "title": "3 Cú pháp của hàm range(start, stop, step)",
                "badge": "Hàm range()",
                "content": """
                <div class="overflow-x-auto mb-2">
                  <table class="w-full text-xs notebook-table border-collapse">
                    <thead>
                      <tr class="text-slate-800 text-left">
                        <th class="py-1.5 px-3">Cú pháp gọi hàm</th>
                        <th class="py-1.5 px-3">Ví dụ minh họa</th>
                        <th class="py-1.5 px-3">Dãy số sinh ra</th>
                        <th class="py-1.5 px-3">Quy tắc ghi nhớ</th>
                      </tr>
                    </thead>
                    <tbody>
                      <tr>
                        <td class="py-1.5 px-3 code-font font-bold text-blue-700">range(n)</td>
                        <td class="py-1.5 px-3 code-font">range(5)</td>
                        <td class="py-1.5 px-3 code-font text-emerald-700 font-bold">0, 1, 2, 3, 4</td>
                        <td class="py-1.5 px-3 text-slate-600">Bắt đầu từ <strong>0</strong>, dừng trước <strong>n</strong> (có đúng n số)</td>
                      </tr>
                      <tr class="bg-blue-50/50">
                        <td class="py-1.5 px-3 code-font font-bold text-blue-700">range(start, stop)</td>
                        <td class="py-1.5 px-3 code-font">range(1, 6)</td>
                        <td class="py-1.5 px-3 code-font text-blue-800 font-bold">1, 2, 3, 4, 5</td>
                        <td class="py-1.5 px-3 text-slate-600">Từ <strong>start</strong> đến <strong>stop - 1</strong> (không lấy stop)</td>
                      </tr>
                      <tr class="bg-amber-50/50">
                        <td class="py-1.5 px-3 code-font font-bold text-amber-800">range(start, stop, step)</td>
                        <td class="py-1.5 px-3 code-font">range(1, 10, 2)</td>
                        <td class="py-1.5 px-3 code-font text-amber-700 font-bold">1, 3, 5, 7, 9</td>
                        <td class="py-1.5 px-3 text-slate-600">Nhảy bước <strong>step</strong>; lùi bước khi step âm: <code class="code-font">range(5, 0, -1)</code> ➔ 5,4,3,2,1</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """
            },
            {
                "num": "2",
                "title": "2 Mô hình Vòng lặp cơ bản: Tính Tổng & Đếm phần tử",
                "badge": "Mẫu code kinh điển",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs">
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-slate-900 text-sm font-bold">1. Mô hình Tính tổng (S = 1 + 2 + ... + n):</span>
                    <div class="code-font text-xs bg-slate-900 text-slate-100 p-2.5 rounded-xl space-y-0.5">
                      <div class="text-amber-300">tong = 0  # Khoi tao bien tich luy</div>
                      <div class="text-emerald-400">for i in range(1, n + 1):</div>
                      <div class="pl-4 text-white">tong += i</div>
                      <div>print("Tong la:", tong)</div>
                    </div>
                  </div>
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-slate-900 text-sm font-bold">2. Mô hình Đếm số lượng thỏa mãn điều kiện:</span>
                    <div class="code-font text-xs bg-slate-900 text-slate-100 p-2.5 rounded-xl space-y-0.5">
                      <div class="text-amber-300">dem = 0   # Khoi tao bien dem</div>
                      <div class="text-emerald-400">for i in range(1, n + 1):</div>
                      <div class="pl-4 text-blue-300">if i % 2 == 0:  # Neu la so chan</div>
                      <div class="pl-8 text-white">dem += 1</div>
                      <div>print("So luong so chan:", dem)</div>
                    </div>
                  </div>
                </div>
                """
            }
        ]
    },

    # CHUYÊN ĐỀ 06
    {
        "id": "06",
        "sgk": "21",
        "title": "Vòng lặp không xác định while & Lệnh nhảy",
        "category": "Cấu trúc điều khiển",
        "cat_color": "emerald",
        "tags": ["while", "break", "continue", "Lặp vô hạn"],
        "summary": "Cú pháp vòng lặp while, điều kiện dừng, bẫy lỗi lặp vô hạn và cách dùng 2 lệnh điều khiển luồng break, continue.",
        "file": "bai-06-cau-lenh-lap-while.html",
        "sgk_link": "../lessons/lop-10/bai-21-cau-lenh-lap-while.html",
        "cards": [
            {
                "num": "1",
                "title": "Cú pháp while & 3 Bước để không bị Lặp vô hạn",
                "badge": "Cú pháp while",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs">
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-slate-900 text-sm font-bold">⚙️ Cú pháp lệnh while:</span>
                    <div class="code-font text-xs bg-slate-900 text-slate-100 p-2.5 rounded-xl space-y-0.5">
                      <div class="text-amber-300">while dieu_kien:</div>
                      <div class="pl-4 text-emerald-400">khoi_lenh_lap</div>
                    </div>
                    <p class="text-slate-600 text-xs">Chừng nào <code class="code-font font-bold">dieu_kien</code> còn Đúng (True) thì khối lệnh lặp còn tiếp tục chạy. Khi điều kiện Sai (False) ➔ thoát lặp.</p>
                  </div>
                  <div class="p-3 bg-rose-50/80 rounded-2xl border border-rose-300 space-y-1.5">
                    <span class="font-bold text-rose-900 text-sm font-bold">⚠️ 3 Bước chống bẫy Lặp vô hạn (Infinite Loop):</span>
                    <ol class="list-decimal list-inside space-y-1 text-slate-800">
                      <li><strong>Khởi tạo:</strong> Gán giá trị ban đầu cho biến lặp trước vòng while.</li>
                      <li><strong>Điều kiện:</strong> Thiết lập biểu thức so sánh chặn trên/dưới.</li>
                      <li><strong class="text-rose-700">Cập nhật biến lặp:</strong> BẮT BUỘC có lệnh làm thay đổi biến lặp (ví dụ: <code class="code-font">i += 1</code>) bên trong thân vòng lặp!</li>
                    </ol>
                  </div>
                </div>
                """
            },
            {
                "num": "2",
                "title": "So sánh lệnh break (Thoát ngay) và continue (Bỏ qua)",
                "badge": "Lệnh nhảy",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs">
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-rose-700 text-sm font-bold">🛑 Lệnh break (Dừng và Thoát hẳn):</span>
                    <p class="text-slate-600 text-xs">Lập tức kết thúc vòng lặp gần nhất chứa nó, nhảy ra lệnh kế tiếp ngoài vòng lặp.</p>
                    <div class="code-font text-xs bg-slate-900 text-slate-100 p-2 rounded-xl space-y-0.5">
                      <div>for i in range(1, 10):</div>
                      <div class="pl-4 text-amber-300">if i == 5:</div>
                      <div class="pl-8 text-rose-400 font-bold">break  # Dừng tại i=5</div>
                      <div class="pl-4">print(i, end=" ")</div>
                      <div class="text-slate-400"># In ra: 1 2 3 4</div>
                    </div>
                  </div>
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-amber-700 text-sm font-bold">⏩ Lệnh continue (Bỏ qua lần này):</span>
                    <p class="text-slate-600 text-xs">Bỏ qua các lệnh còn lại của <em>lần lặp hiện tại</em>, nhảy sang lần lặp kế tiếp.</p>
                    <div class="code-font text-xs bg-slate-900 text-slate-100 p-2 rounded-xl space-y-0.5">
                      <div>for i in range(1, 6):</div>
                      <div class="pl-4 text-amber-300">if i == 3:</div>
                      <div class="pl-8 text-amber-400 font-bold">continue  # Bỏ qua 3</div>
                      <div class="pl-4">print(i, end=" ")</div>
                      <div class="text-slate-400"># In ra: 1 2 4 5</div>
                    </div>
                  </div>
                </div>
                """
            }
        ]
    },

    # CHUYÊN ĐỀ 07 (GỘP BÀI 22 & 23 SGK)
    {
        "id": "07",
        "sgk": "22 & 23",
        "title": "Kiểu dữ liệu Danh sách (List) Toàn tập",
        "category": "Cấu trúc dữ liệu",
        "cat_color": "purple",
        "tags": ["List toàn tập", "Slicing [:]", "append insert", "remove pop", "sort count", "Toán tử in"],
        "summary": "TỔNG HỢP TOÀN DIỆN VỀ LIST: Khởi tạo, chỉ số âm, cắt lát [start:stop:step], trọn bộ phương thức thêm/xóa/sắp xếp, toán tử in và duyệt ma trận 2 chiều.",
        "file": "bai-07-kieu-du-lieu-danh-sach-toan-tap.html",
        "sgk_link": "../lessons/lop-10/bai-22-kieu-du-lieu-danh-sach.html",
        "cards": [
            {
                "num": "1",
                "title": "Khởi tạo List, Chỉ số âm & Cắt lát (Slicing)",
                "badge": "Chỉ số & Slicing",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs">
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-slate-900 text-sm font-bold">📍 Bản chất List & Đánh chỉ số (Index):</span>
                    <p class="text-slate-600">List được đặt trong cặp ngoặc vuông <code class="code-font font-bold text-blue-700">[ ]</code>, các phần tử cách nhau bởi dấu phẩy. Có thể thay đổi giá trị (Mutable).</p>
                    <div class="code-font text-xs bg-slate-900 text-slate-100 p-2.5 rounded-xl space-y-1">
                      <div class="text-emerald-400">a = [10, 20, 30, 40, 50]</div>
                      <div>a[0]  <span class="text-slate-400"># ➔ 10 (phần tử đầu tiên)</span></div>
                      <div>a[-1] <span class="text-slate-400"># ➔ 50 (phần tử cuối cùng)</span></div>
                      <div class="text-amber-300">a[1] = 99  # Gán lại phần tử thứ 1</div>
                    </div>
                  </div>
                  <div class="p-3 bg-emerald-50/70 rounded-2xl border border-emerald-300 space-y-1.5">
                    <span class="font-bold text-emerald-950 text-sm font-bold">🔪 Kỹ thuật Cắt lát List: a[start : stop : step]</span>
                    <div class="code-font text-xs space-y-1 text-slate-800">
                      <div><code class="text-blue-700 font-bold">a[1:4]</code> ➔ Lấy từ chỉ số 1 đến 3: <code class="text-slate-600">[20, 30, 40]</code></div>
                      <div><code class="text-blue-700 font-bold">a[:3]</code>  ➔ Lấy từ đầu đến chỉ số 2: <code class="text-slate-600">[10, 20, 30]</code></div>
                      <div><code class="text-blue-700 font-bold">a[2:]</code>  ➔ Lấy từ chỉ số 2 đến hết: <code class="text-slate-600">[30, 40, 50]</code></div>
                      <div><code class="text-amber-800 font-bold">a[::-1]</code> ➔ <span class="highlighter-yellow font-bold">Đảo ngược danh sách cực nhanh!</span></div>
                    </div>
                  </div>
                </div>
                """
            },
            {
                "num": "2",
                "title": "Trọn bộ 6 Lệnh Thêm & Xóa Phần tử trong List",
                "badge": "Thêm & Xóa phần tử",
                "content": """
                <div class="overflow-x-auto mb-2">
                  <table class="w-full text-xs notebook-table border-collapse">
                    <thead>
                      <tr class="text-slate-800 text-left">
                        <th class="py-1.5 px-3">Phương thức / Lệnh</th>
                        <th class="py-1.5 px-3">Cú pháp mẫu</th>
                        <th class="py-1.5 px-3">Hành vi & Tác động</th>
                        <th class="py-1.5 px-3">Bẫy lỗi thường gặp</th>
                      </tr>
                    </thead>
                    <tbody>
                      <tr class="bg-blue-50/40">
                        <td class="py-1.5 px-3 code-font font-bold text-blue-700">append(x)</td>
                        <td class="py-1.5 px-3 code-font">a.append(100)</td>
                        <td class="py-1.5 px-3 text-slate-700">Thêm <code class="code-font font-bold">x</code> vào <strong>cuối cùng</strong> danh sách</td>
                        <td class="py-1.5 px-3 text-slate-500">Chỉ thêm được 1 phần tử mỗi lần gọi</td>
                      </tr>
                      <tr>
                        <td class="py-1.5 px-3 code-font font-bold text-blue-700">insert(i, x)</td>
                        <td class="py-1.5 px-3 code-font">a.insert(0, 99)</td>
                        <td class="py-1.5 px-3 text-slate-700">Chèn <code class="code-font font-bold">x</code> vào vị trí chỉ số <code class="code-font font-bold">i</code></td>
                        <td class="py-1.5 px-3 text-slate-500">Các phần tử phía sau tự lùi về sau</td>
                      </tr>
                      <tr class="bg-rose-50/40">
                        <td class="py-1.5 px-3 code-font font-bold text-rose-700">remove(x)</td>
                        <td class="py-1.5 px-3 code-font">a.remove(20)</td>
                        <td class="py-1.5 px-3 text-slate-700">Xóa phần tử có <strong>giá trị x đầu tiên</strong> gặp được</td>
                        <td class="py-1.5 px-3 text-rose-700 font-semibold">Báo ValueError nếu x không có trong list!</td>
                      </tr>
                      <tr>
                        <td class="py-1.5 px-3 code-font font-bold text-purple-700">pop(i)</td>
                        <td class="py-1.5 px-3 code-font">x = a.pop(0)</td>
                        <td class="py-1.5 px-3 text-slate-700">Lấy ra và <strong>xóa phần tử tại vị trí i</strong> (mặc định xóa cuối)</td>
                        <td class="py-1.5 px-3 text-slate-500">Trả về giá trị phần tử vừa bị xóa</td>
                      </tr>
                      <tr>
                        <td class="py-1.5 px-3 code-font font-bold text-slate-700">del a[i]</td>
                        <td class="py-1.5 px-3 code-font">del a[2]</td>
                        <td class="py-1.5 px-3 text-slate-700">Xóa phần tử tại vị trí i (hoặc xóa đoạn <code class="code-font">del a[1:3]</code>)</td>
                        <td class="py-1.5 px-3 text-slate-500">Báo IndexError nếu chỉ số không hợp lệ</td>
                      </tr>
                      <tr>
                        <td class="py-1.5 px-3 code-font font-bold text-slate-700">clear()</td>
                        <td class="py-1.5 px-3 code-font">a.clear()</td>
                        <td class="py-1.5 px-3 text-slate-700">Xóa sạch toàn bộ phần tử ➔ Danh sách rỗng <code class="code-font">[]</code></td>
                        <td class="py-1.5 px-3 text-slate-500">Giữ nguyên biến, chỉ làm rỗng danh sách</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """
            },
            {
                "num": "3",
                "title": "Tìm kiếm, Thống kê, Sắp xếp & Toán tử in",
                "badge": "Hàm thống kê & Sắp xếp",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs">
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-slate-900 text-sm font-bold">🔍 Toán tử in & Đếm tần suất:</span>
                    <div class="code-font text-xs space-y-1">
                      <div><strong class="text-blue-700 font-bold">x in a:</strong> Kiểm tra x có trong list không ➔ <code class="text-emerald-700 font-bold">True / False</code></div>
                      <div><strong class="text-blue-700 font-bold">a.count(x):</strong> Đếm số lần xuất hiện của giá trị x trong list</div>
                      <div><strong class="text-blue-700 font-bold">a.index(x):</strong> Tìm vị trí đầu tiên của x (báo lỗi nếu không có)</div>
                    </div>
                  </div>
                  <div class="p-3 bg-emerald-50/70 rounded-2xl border border-emerald-300 space-y-1.5">
                    <span class="font-bold text-emerald-950 text-sm font-bold">📊 Hàm Thống kê & Sắp xếp:</span>
                    <div class="code-font text-xs space-y-1 text-slate-800">
                      <div><strong class="text-purple-700 font-bold">len(a):</strong> Trả về số lượng phần tử của danh sách</div>
                      <div><strong class="text-purple-700 font-bold">sum(a) , min(a) , max(a):</strong> Tổng, Nhỏ nhất, Lớn nhất</div>
                      <div><strong class="text-purple-700 font-bold">a.sort():</strong> Sắp xếp tăng dần (thay đổi trực tiếp list)</div>
                      <div><strong class="text-purple-700 font-bold">a.sort(reverse=True):</strong> Sắp xếp giảm dần</div>
                    </div>
                  </div>
                </div>
                """
            }
        ]
    },

    # CHUYÊN ĐỀ 08 (GỘP BÀI 24 & 25 SGK)
    {
        "id": "08",
        "sgk": "24 & 25",
        "title": "Xâu kí tự (String) & Xử lý văn bản Toàn tập",
        "category": "Cấu trúc dữ liệu",
        "cat_color": "purple",
        "tags": ["Xâu kí tự", "Tính bất biến", "split() join()", "find replace", "strip()"],
        "summary": "TỔNG HỢP TOÀN DIỆN VỀ XÂU: Tính bất biến (Immutable), truy cập chỉ số, bộ đôi vàng split() và join(), trọn bộ hàm tìm kiếm/thay thế và bài toán chuẩn hóa xâu văn bản.",
        "file": "bai-08-xau-ki-tu-va-xu-ly-van-ban.html",
        "sgk_link": "../lessons/lop-10/bai-24-xau-ki-tu.html",
        "cards": [
            {
                "num": "1",
                "title": "Bản chất Xâu & Tính Bất biến (Immutable)",
                "badge": "Tính chất xâu",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs">
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-slate-900 text-sm font-bold">🔤 Chỉ số & Cắt lát xâu tương tự List:</span>
                    <div class="code-font text-xs bg-slate-900 text-slate-100 p-2.5 rounded-xl space-y-1">
                      <div class="text-emerald-400">s = "VIETNAM"</div>
                      <div>s[0]   <span class="text-slate-400"># 'V' (kí tự đầu tiên)</span></div>
                      <div>s[-1]  <span class="text-slate-400"># 'M' (kí tự cuối cùng)</span></div>
                      <div>s[0:4] <span class="text-slate-400"># 'VIET'</span></div>
                      <div class="text-amber-300">s[::-1] <span class="text-slate-400"># 'MANTEIV' (Đảo ngược xâu)</span></div>
                    </div>
                  </div>
                  <div class="p-3 bg-rose-50/80 rounded-2xl border border-rose-300 space-y-1.5">
                    <span class="font-bold text-rose-900 text-sm font-bold">🚫 Tính Bất biến (Không thể gán sửa trực tiếp):</span>
                    <p class="text-slate-700">Trong Python, xâu là đối tượng <strong>bất biến</strong>. Bạn không thể đổi 1 ký tự bằng lệnh gán:</p>
                    <div class="code-font text-xs bg-white p-2 rounded-xl text-rose-800 border border-rose-200">
                      <div>s = "Python"</div>
                      <div>s[0] = 'p'  <span class="font-bold text-rose-700"># BÁO LỖI TypeError!</span></div>
                    </div>
                    <p class="text-emerald-800 text-xs font-semibold">➔ Muốn đổi phải tạo xâu mới: <code class="code-font">s = 'p' + s[1:]</code></p>
                  </div>
                </div>
                """
            },
            {
                "num": "2",
                "title": "Bộ đôi vàng: split() và join() (Tách & Ghép xâu)",
                "badge": "Cặp lệnh kinh điển",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs">
                  <div class="p-3 bg-blue-50/80 rounded-2xl border border-blue-300 space-y-1.5">
                    <div class="flex items-center justify-between font-bold text-blue-900">
                      <span class="text-sm font-bold">1. Lệnh split() : Xâu ➔ Danh sách List</span>
                      <span class="code-font text-xs bg-white px-2 py-0.5 rounded border">Tách từ</span>
                    </div>
                    <p class="text-slate-700">Tách một xâu thành danh sách các từ. Mặc định tách theo dấu cách trống:</p>
                    <div class="code-font text-xs bg-slate-900 text-emerald-400 p-2.5 rounded-xl space-y-1">
                      <div>s = "Nguyen Van An"</div>
                      <div class="text-white">words = s.split()</div>
                      <div class="text-amber-300"># words = ['Nguyen', 'Van', 'An']</div>
                      <div class="text-slate-400"># Đọc nhiều số trên 1 dòng:</div>
                      <div>a = list(map(int, input().split()))</div>
                    </div>
                  </div>
                  <div class="p-3 bg-emerald-50/80 rounded-2xl border border-emerald-300 space-y-1.5">
                    <div class="flex items-center justify-between font-bold text-emerald-950">
                      <span class="text-sm font-bold">2. Lệnh join() : Danh sách List ➔ Xâu</span>
                      <span class="code-font text-xs bg-white px-2 py-0.5 rounded border">Nối từ</span>
                    </div>
                    <p class="text-slate-700">Nối các phần tử của một danh sách thành một xâu hoàn chỉnh:</p>
                    <div class="code-font text-xs bg-slate-900 text-emerald-400 p-2.5 rounded-xl space-y-1">
                      <div>words = ['Nguyen', 'Van', 'An']</div>
                      <div class="text-white">ten = " ".join(words)</div>
                      <div class="text-amber-300"># ten = "Nguyen Van An"</div>
                      <div class="text-slate-400"># Nối bằng gạch ngang:</div>
                      <div class="text-white">"-".join(['2026', '11', '29'])</div>
                    </div>
                  </div>
                </div>
                """
            },
            {
                "num": "3",
                "title": "Bảng Các Phương thức Xử lý & Chuẩn hóa Xâu Thông dụng",
                "badge": "Tra cứu hàm xâu",
                "content": """
                <div class="overflow-x-auto mb-2">
                  <table class="w-full text-xs notebook-table border-collapse">
                    <thead>
                      <tr class="text-slate-800 text-left">
                        <th class="py-1.5 px-3">Phương thức</th>
                        <th class="py-1.5 px-3">Cú pháp & Ví dụ</th>
                        <th class="py-1.5 px-3">Kết quả</th>
                        <th class="py-1.5 px-3">Ý nghĩa & Ứng dụng thực tế</th>
                      </tr>
                    </thead>
                    <tbody>
                      <tr>
                        <td class="py-1.5 px-3 code-font font-bold text-blue-700">find(sub)</td>
                        <td class="py-1.5 px-3 code-font">"Python".find("th")</td>
                        <td class="py-1.5 px-3 code-font font-bold text-emerald-700">2</td>
                        <td class="py-1.5 px-3 text-slate-600">Trả về chỉ số đầu tiên; nếu <strong>không thấy trả về -1</strong></td>
                      </tr>
                      <tr class="bg-blue-50/40">
                        <td class="py-1.5 px-3 code-font font-bold text-blue-700">replace(old, new)</td>
                        <td class="py-1.5 px-3 code-font">"1/2/2026".replace("/", "-")</td>
                        <td class="py-1.5 px-3 code-font font-bold text-blue-800">"1-2-2026"</td>
                        <td class="py-1.5 px-3 text-slate-600">Thay thế tất cả xâu con cũ bằng xâu con mới</td>
                      </tr>
                      <tr>
                        <td class="py-1.5 px-3 code-font font-bold text-amber-800">strip()</td>
                        <td class="py-1.5 px-3 code-font">"  Ha Noi  ".strip()</td>
                        <td class="py-1.5 px-3 code-font font-bold text-amber-700">"Ha Noi"</td>
                        <td class="py-1.5 px-3 text-slate-600">Cắt bỏ toàn bộ khoảng trắng thừa ở <strong>đầu và cuối</strong> xâu</td>
                      </tr>
                      <tr class="bg-emerald-50/40">
                        <td class="py-1.5 px-3 code-font font-bold text-emerald-700">lower() / upper()</td>
                        <td class="py-1.5 px-3 code-font">"Tin Hoc".lower()</td>
                        <td class="py-1.5 px-3 code-font font-bold text-emerald-800">"tin hoc"</td>
                        <td class="py-1.5 px-3 text-slate-600">Chuyển toàn bộ thành chữ thường hoặc chữ HOA</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """
            }
        ]
    },

    # CHUYÊN ĐỀ 09 (GỘP BÀI 26, 27 & 28 SGK)
    {
        "id": "09",
        "sgk": "26, 27 & 28",
        "title": "Hàm, Tham số & Phạm vi của biến Toàn tập",
        "category": "Hàm & Module hóa",
        "cat_color": "amber",
        "tags": ["Hàm def", "return", "Tham số mặc định", "Biến cục bộ", "Biến toàn cục", "global"],
        "summary": "TỔNG HỢP TOÀN DIỆN VỀ HÀM: Định nghĩa hàm với def, lệnh return, phân biệt tham số hình thức vs đối số thực tế, tham số ngầm định, phạm vi biến cục bộ/toàn cục và từ khóa global.",
        "file": "bai-09-ham-tham-so-va-pham-vi-bien.html",
        "sgk_link": "../lessons/lop-10/bai-26-ham-trong-python.html",
        "cards": [
            {
                "num": "1",
                "title": "Định nghĩa Hàm với def, Lệnh return & Lời gọi hàm",
                "badge": "Cú pháp hàm",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs">
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-slate-900 text-sm font-bold">⚙️ Cú pháp định nghĩa hàm:</span>
                    <div class="code-font text-xs bg-slate-900 text-slate-100 p-2.5 rounded-xl space-y-1">
                      <div class="text-amber-300">def ten_ham(tham_so_1, tham_so_2):</div>
                      <div class="pl-4 text-slate-400"># Khối lệnh xử lý</div>
                      <div class="pl-4 text-emerald-400">ket_qua = tham_so_1 + tham_so_2</div>
                      <div class="pl-4 text-rose-400 font-bold">return ket_qua  # Trả về giá trị</div>
                    </div>
                  </div>
                  <div class="p-3 bg-emerald-50/70 rounded-2xl border border-emerald-300 space-y-1.5">
                    <span class="font-bold text-emerald-950 text-sm font-bold">🎯 Phân biệt Hàm có return vs Hàm không return:</span>
                    <ul class="list-disc list-inside space-y-1 text-slate-800">
                      <li><strong>Hàm có return:</strong> Trả về kết quả để có thể gán vào biến hoặc đưa vào biểu thức tính toán (<code class="code-font">x = tinh_tong(3, 5)</code>).</li>
                      <li><strong>Hàm không return:</strong> Chỉ thực hiện hành động (như in ra màn hình). Nếu gán thì biến sẽ nhận giá trị đặc biệt là <code class="code-font text-purple-700 font-bold">None</code>.</li>
                    </ul>
                  </div>
                </div>
                """
            },
            {
                "num": "2",
                "title": "Tham số Vị trí vs Tham số Mặc định (Default Arguments)",
                "badge": "Cơ chế tham số",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs">
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-slate-900 text-sm font-bold">1. Tham số ngầm định (Mặc định):</span>
                    <p class="text-slate-600">Gán sẵn giá trị mặc định cho tham số. Khi gọi hàm nếu không truyền thì tham số tự nhận giá trị đó:</p>
                    <div class="code-font text-xs bg-slate-900 text-slate-100 p-2 rounded-xl space-y-0.5">
                      <div class="text-amber-300">def chao(ten, loi_chao = "Xin chao"):</div>
                      <div class="pl-4">print(loi_chao, ten)</div>
                      <div class="text-emerald-400">chao("Nam")         # Ra: Xin chao Nam</div>
                      <div class="text-emerald-400">chao("Lan", "Hello")# Ra: Hello Lan</div>
                    </div>
                  </div>
                  <div class="p-3 bg-rose-50/80 rounded-2xl border border-rose-300 space-y-1.5">
                    <span class="font-bold text-rose-900 text-sm font-bold">⚠️ Quy tắc vàng đặt vị trí tham số:</span>
                    <p class="text-slate-800">Tham số mặc định <span class="underline font-bold text-rose-700">bắt buộc phải đứng sau</span> các tham số thông thường!</p>
                    <div class="code-font text-xs space-y-1 mt-1">
                      <div class="text-emerald-700 font-bold">def f(a, b = 10): # ĐÚNG!</div>
                      <div class="text-rose-600 font-bold">def f(a = 10, b): # BÁO LỖI SyntaxError!</div>
                    </div>
                  </div>
                </div>
                """
            },
            {
                "num": "3",
                "title": "Phân biệt Biến Cục bộ (Local) vs Toàn cục (Global) & Từ khóa global",
                "badge": "Phạm vi của biến",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs">
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-slate-900 text-sm font-bold">🏠 Biến cục bộ (Local Scope):</span>
                    <p class="text-slate-600">Được khai báo <strong>bên trong hàm</strong>. Chỉ tồn tại khi hàm đang chạy, hàm kết thúc biến bị giải phóng. Ngoài hàm không thể truy cập.</p>
                    <div class="code-font text-xs bg-slate-100 p-2 rounded-xl text-slate-800">
                      <div>def tinh():</div>
                      <div class="pl-4">tmp = 100  # Biến cục bộ</div>
                      <div>tinh()</div>
                      <div class="text-rose-600">print(tmp) # BÁO LỖI NameError!</div>
                    </div>
                  </div>
                  <div class="p-3 bg-amber-50/80 rounded-2xl border border-amber-300 space-y-1.5">
                    <span class="font-bold text-amber-950 text-sm font-bold">🌍 Biến toàn cục (Global) & Từ khóa global:</span>
                    <p class="text-slate-800">Khai báo ngoài hàm. Trong hàm đọc được nhưng muốn <strong>thay đổi giá trị</strong> thì bắt buộc dùng từ khóa <code class="code-font font-bold text-rose-700">global</code>:</p>
                    <div class="code-font text-xs bg-slate-900 text-slate-100 p-2 rounded-xl space-y-0.5">
                      <div>dem = 0  # Biến toàn cục</div>
                      <div>def tang():</div>
                      <div class="pl-4 text-amber-300 font-bold">global dem  # Khai báo trước khi sửa</div>
                      <div class="pl-4">dem += 1</div>
                      <div>tang(); print(dem) # In ra: 1</div>
                    </div>
                  </div>
                </div>
                """
            }
        ]
    },

    # CHUYÊN ĐỀ 10 (GỘP BÀI 29 & 30 SGK)
    {
        "id": "10",
        "sgk": "29 & 30",
        "title": "Phân loại lỗi, Kiểm thử & Gỡ lỗi (Debug)",
        "category": "Kiểm thử & Thuật toán",
        "cat_color": "rose",
        "tags": ["Phân loại lỗi", "SyntaxError", "RuntimeError", "LogicError", "Kiểm thử Test cases", "Print Debug"],
        "summary": "TỔNG HỢP KIỂM THỬ & GỠ LỖI: Phân biệt 3 loại lỗi (cú pháp, ngoại lệ thời gian chạy, ngữ nghĩa), bảng tra cứu 6 mã lỗi kinh điển và phương pháp thiết kế bộ test biên, gỡ lỗi print debug.",
        "file": "bai-10-phan-loai-loi-kiem-thu-va-go-loi.html",
        "sgk_link": "../lessons/lop-10/bai-29-nhan-biet-loi-chuong-trinh.html",
        "cards": [
            {
                "num": "1",
                "title": "Phân biệt 3 Loại Lỗi Lập Trình Cơ Bản",
                "badge": "Phân loại lỗi",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-3 gap-2.5 text-xs">
                  <div class="p-3 bg-rose-50/70 rounded-2xl border border-rose-300 space-y-1.5">
                    <span class="font-bold text-rose-900 text-sm font-bold">1. Lỗi cú pháp (Syntax Error):</span>
                    <p class="text-slate-700">Vi phạm quy tắc ngữ pháp của Python (quên dấu <code class="code-font">:</code>, thụt lề sai, thiếu ngoặc). Chương trình <span class="font-bold text-rose-700">bị dừng ngay từ trước khi chạy</span>.</p>
                  </div>
                  <div class="p-3 bg-amber-50/70 rounded-2xl border border-amber-300 space-y-1.5">
                    <span class="font-bold text-amber-900 text-sm font-bold">2. Lỗi ngoại lệ (Runtime Error):</span>
                    <p class="text-slate-700">Cú pháp đúng nhưng khi chạy phát sinh sự cố bất ngờ (chia cho 0, ép chuỗi chữ sang số, truy cập vượt quá mảng). Chương trình <span class="font-bold text-amber-800">đang chạy thì bị ngắt đột ngột</span>.</p>
                  </div>
                  <div class="p-3 bg-blue-50/70 rounded-2xl border border-blue-300 space-y-1.5">
                    <span class="font-bold text-blue-900 text-sm font-bold">3. Lỗi ngữ nghĩa (Logic Error):</span>
                    <p class="text-slate-700">Chương trình chạy trơn tru không báo lỗi nhưng <span class="font-bold text-blue-800">kết quả xuất ra hoàn toàn SAI</span> so với yêu cầu đề bài (nhầm công thức, sai điều kiện lặp). Đây là lỗi khó tìm nhất!</p>
                  </div>
                </div>
                """
            },
            {
                "num": "2",
                "title": "Bảng Tra Cứu 6 Mã Lỗi Runtime & Cách Sửa Nhanh",
                "badge": "Bảng bắt bệnh",
                "content": """
                <div class="overflow-x-auto mb-2">
                  <table class="w-full text-xs notebook-table border-collapse">
                    <thead>
                      <tr class="text-slate-800 text-left">
                        <th class="py-1.5 px-3">Tên lỗi hiển thị</th>
                        <th class="py-1.5 px-3">Đoạn mã gây lỗi mẫu</th>
                        <th class="py-1.5 px-3">Nguyên nhân cốt lõi</th>
                        <th class="py-1.5 px-3">Cách sửa triệt để</th>
                      </tr>
                    </thead>
                    <tbody>
                      <tr>
                        <td class="py-1.5 px-3 code-font font-bold text-rose-700">ZeroDivisionError</td>
                        <td class="py-1.5 px-3 code-font">x = 10 / 0</td>
                        <td class="py-1.5 px-3 text-slate-600">Chia một số cho số 0</td>
                        <td class="py-1.5 px-3 text-emerald-800 font-semibold">Thêm điều kiện kiểm tra mẫu số <code class="code-font">if b != 0:</code></td>
                      </tr>
                      <tr class="bg-rose-50/40">
                        <td class="py-1.5 px-3 code-font font-bold text-rose-700">IndexError</td>
                        <td class="py-1.5 px-3 code-font">a = [1, 2]; print(a[5])</td>
                        <td class="py-1.5 px-3 text-slate-600">Truy cập chỉ số vượt quá phạm vi list</td>
                        <td class="py-1.5 px-3 text-emerald-800 font-semibold">Chỉ số phải thỏa mãn: <code class="code-font">0 &le; i &lt; len(a)</code></td>
                      </tr>
                      <tr>
                        <td class="py-1.5 px-3 code-font font-bold text-rose-700">ValueError</td>
                        <td class="py-1.5 px-3 code-font">int("abc")</td>
                        <td class="py-1.5 px-3 text-slate-600">Giá trị truyền vào không thể ép kiểu số</td>
                        <td class="py-1.5 px-3 text-emerald-800 font-semibold">Kiểm tra xâu có toàn số bằng <code class="code-font">s.isdigit()</code></td>
                      </tr>
                      <tr class="bg-rose-50/40">
                        <td class="py-1.5 px-3 code-font font-bold text-rose-700">TypeError</td>
                        <td class="py-1.5 px-3 code-font">"Tuoi: " + 16</td>
                        <td class="py-1.5 px-3 text-slate-600">Cộng xâu với số (không cùng kiểu dữ liệu)</td>
                        <td class="py-1.5 px-3 text-emerald-800 font-semibold">Dùng f-string hoặc ép kiểu: <code class="code-font">str(16)</code></td>
                      </tr>
                      <tr>
                        <td class="py-1.5 px-3 code-font font-bold text-rose-700">NameError</td>
                        <td class="py-1.5 px-3 code-font">print(tong) # chua gan tong</td>
                        <td class="py-1.5 px-3 text-slate-600">Dùng biến chưa từng được khai báo gán giá trị</td>
                        <td class="py-1.5 px-3 text-emerald-800 font-semibold">Gán giá trị ban đầu trước khi sử dụng</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """
            },
            {
                "num": "3",
                "title": "Chiến lược Thiết kế Bộ Test & Kỹ thuật Print Debug",
                "badge": "Chiến thuật gỡ lỗi",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs">
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-slate-900 text-sm font-bold">🧪 4 Nhóm Test Cases bắt buộc phải kiểm thử:</span>
                    <ul class="list-disc list-inside space-y-1 text-slate-700">
                      <li><strong>Test thông thường (Normal):</strong> Các số dương, số trung bình trong ví dụ SGK.</li>
                      <li><strong>Test biên (Boundary):</strong> Giá trị nhỏ nhất, lớn nhất theo giới hạn đề bài (<code class="code-font">n = 0, n = 1, n = 10^6</code>).</li>
                      <li><strong>Test đặc biệt (Special):</strong> Mảng rỗng, chuỗi rỗng, số âm, tam giác đều, tam giác vuông.</li>
                    </ul>
                  </div>
                  <div class="p-3 bg-emerald-50/80 rounded-2xl border border-emerald-300 space-y-1.5">
                    <span class="font-bold text-emerald-950 text-sm font-bold">🖨️ Kỹ thuật in vết (Print Debugging):</span>
                    <p class="text-slate-700">Khi chương trình ra kết quả sai, chèn các lệnh print tạm thời tại các vị trí nghi vấn:</p>
                    <div class="code-font text-xs bg-slate-900 text-slate-100 p-2 rounded-xl space-y-0.5">
                      <div>print("DEBUG >> Bien i =", i, "Gia tri tong =", tong)</div>
                    </div>
                    <p class="text-slate-600 text-xs">Sau khi tìm ra lỗi và sửa xong, hãy xóa hoặc comment dấu <code class="code-font">#</code> các lệnh print debug này.</p>
                  </div>
                </div>
                """
            }
        ]
    },

    # CHUYÊN ĐỀ 11 (GỘP BÀI 31 & 32 SGK - THUẬT TOÁN TỔNG HỢP)
    {
        "id": "11",
        "sgk": "31 & 32",
        "title": "Mô hình hóa Thuật toán & Tổng ôn Thực chiến",
        "category": "Kiểm thử & Thuật toán",
        "cat_color": "rose",
        "tags": ["Khung bài làm", "Đọc ghi file", "Độ phức tạp O(N)", "Thuật toán kinh điển"],
        "summary": "TỔNG ÔN CUỐI KHÓA: Khung bài làm chuẩn thi học kì & HSG, đọc ghi tệp .INP/.OUT, bảng ước lượng độ phức tạp thời gian tránh lỗi TLE và 4 mô hình thuật toán nền tảng.",
        "file": "bai-11-mo-hinh-thuat-toan-va-tong-on-thuc-chien.html",
        "sgk_link": "../lessons/lop-10/bai-32-on-tap-lap-trinh-python.html",
        "cards": [
            {
                "num": "1",
                "title": "Khung Bài làm Chuẩn & Kỹ thuật Đọc Ghi Tệp (.INP / .OUT)",
                "badge": "Khung chuẩn thi máy",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs">
                  <div class="p-3 bg-slate-900 text-slate-100 rounded-2xl border border-slate-700 space-y-1.5">
                    <span class="font-bold text-amber-300 text-sm font-bold">⚡ Khung chương trình chuẩn thi máy:</span>
                    <div class="code-font text-xs space-y-1 text-slate-200">
                      <div class="text-emerald-400">import sys</div>
                      <div>def solve():</div>
                      <div class="pl-4 text-slate-400"># Đọc toàn bộ dữ liệu nhanh</div>
                      <div class="pl-4">data = sys.stdin.read().split()</div>
                      <div class="pl-4">if not data: return</div>
                      <div class="pl-4">n = int(data[0])</div>
                      <div class="pl-4 text-emerald-400">print("Ket qua:", n)</div>
                      <div class="text-amber-300">if __name__ == '__main__':</div>
                      <div class="pl-4">solve()</div>
                    </div>
                  </div>
                  <div class="p-3 bg-white rounded-2xl border border-slate-300 space-y-1.5">
                    <span class="font-bold text-slate-900 text-sm font-bold">📁 Kỹ thuật Đổi hướng Đọc/Ghi Tệp (Chấm Themis):</span>
                    <p class="text-slate-600">Dùng lệnh gán redirect để tự động đọc file và ghi file mà không cần sửa lệnh input() hay print():</p>
                    <div class="code-font text-xs bg-slate-100 p-2.5 rounded-xl space-y-1 text-slate-800">
                      <div>import sys</div>
                      <div>sys.stdin = open("BAI.INP", "r")</div>
                      <div>sys.stdout = open("BAI.OUT", "w")</div>
                      <div class="text-emerald-700"># Mọi lệnh input() sẽ tự đọc từ BAI.INP</div>
                      <div class="text-emerald-700"># Mọi lệnh print() sẽ tự ghi vào BAI.OUT</div>
                    </div>
                  </div>
                </div>
                """
            },
            {
                "num": "2",
                "title": "Bảng Ước lượng Độ phức tạp Thời gian (Chống quá giờ TLE)",
                "badge": "Kỹ thuật tối ưu",
                "content": """
                <div class="p-2.5 bg-amber-50 rounded-2xl border border-amber-300 text-xs text-amber-950 mb-2">
                  ⏱️ <strong>Quy tắc 1 giây:</strong> Máy tính thi chấm bài thực hiện được khoảng <strong>10<sup>7</sup> đến 5 &times; 10<sup>7</sup> phép tính / giây</strong>.
                </div>
                <div class="overflow-x-auto mb-2">
                  <table class="w-full text-xs notebook-table border-collapse">
                    <thead>
                      <tr class="text-slate-800 text-left">
                        <th class="py-1.5 px-3">Giới hạn dữ liệu N</th>
                        <th class="py-1.5 px-3">Độ phức tạp phù hợp</th>
                        <th class="py-1.5 px-3">Cấu trúc giải thuật tương ứng</th>
                        <th class="py-1.5 px-3">Cảnh báo</th>
                      </tr>
                    </thead>
                    <tbody>
                      <tr>
                        <td class="py-1.5 px-3 code-font font-bold text-blue-700">N &le; 20</td>
                        <td class="py-1.5 px-3 code-font">O(2^N) hoặc O(N!)</td>
                        <td class="py-1.5 px-3 text-slate-700">Quay lui (Backtracking), vét cạn tập con</td>
                        <td class="py-1.5 px-3 text-emerald-700">Chạy an toàn</td>
                      </tr>
                      <tr class="bg-blue-50/40">
                        <td class="py-1.5 px-3 code-font font-bold text-blue-700">N &le; 1,000</td>
                        <td class="py-1.5 px-3 code-font">O(N^2)</td>
                        <td class="py-1.5 px-3 text-slate-700">2 vòng lặp for lồng nhau</td>
                        <td class="py-1.5 px-3 text-slate-600">Với N = 10<sup>5</sup> là TLE ngay!</td>
                      </tr>
                      <tr class="bg-emerald-50/50">
                        <td class="py-1.5 px-3 code-font font-bold text-emerald-800">N &le; 100,000</td>
                        <td class="py-1.5 px-3 code-font font-bold text-emerald-700">O(N log N)</td>
                        <td class="py-1.5 px-3 text-slate-800 font-semibold">Sắp xếp (Sort), Chia để trị, Chặt nhị phân</td>
                        <td class="py-1.5 px-3 text-emerald-800 font-bold">Chuẩn đề thi HSG</td>
                      </tr>
                      <tr>
                        <td class="py-1.5 px-3 code-font font-bold text-purple-700">N &le; 1,000,000</td>
                        <td class="py-1.5 px-3 code-font">O(N)</td>
                        <td class="py-1.5 px-3 text-slate-700">1 vòng lặp for duy nhất, cộng dồn, mảng đếm</td>
                        <td class="py-1.5 px-3 text-slate-600">Tối ưu bộ nhớ</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """
            }
        ]
    }
]

# ==============================================================================
# TEMPLATE RENDER FUNCTIONS
# ==============================================================================
def render_lesson_html(lesson, prev_l, next_l):
    cards_html = ""
    for c in lesson["cards"]:
        cards_html += f"""
        <!-- CARD {c['num']}: {c['title']} -->
        <section class="sketch-card p-4 md:p-5">
          <div class="washi-tape"></div>
          <div class="flex items-center justify-between border-b-2 border-slate-700 pb-2.5 mb-3">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-full bg-slate-900 text-white font-bold flex items-center justify-center text-xs title-font flex-shrink-0">
                {c['num']}
              </span>
              <h2 class="text-sm md:text-base font-bold text-slate-900 title-font tracking-tight">
                {c['title']}
              </h2>
            </div>
            <span class="text-xs font-bold uppercase tracking-wider text-slate-600 bg-slate-100 border border-slate-300 px-2.5 py-0.5 rounded-full">
              {c['badge']}
            </span>
          </div>
          <div class="card-body">
            {c['content']}
          </div>
        </section>
        """

    prev_link = f'<a href="{prev_l["file"]}" class="px-3 py-1.5 bg-slate-100 hover:bg-slate-200 text-slate-800 text-xs font-bold rounded-xl transition flex items-center gap-1 border border-slate-300"><i class="ph-bold ph-arrow-left"></i> Chuyên đề {prev_l["id"]}</a>' if prev_l else ''
    next_link = f'<a href="{next_l["file"]}" class="px-3 py-1.5 bg-blue-600 hover:bg-blue-700 text-white text-xs font-bold rounded-xl transition flex items-center gap-1 shadow-sm"><i class="ph-bold ph-arrow-right"></i> Chuyên đề {next_l["id"]}</a>' if next_l else ''

    html_content = f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Sổ tay Chuyên đề {lesson['id']}: {lesson['title']} | VietTeach Tin học 10</title>
  
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="https://unpkg.com/@phosphor-icons/web"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@600;700&family=Fira+Code:wght@400;500;600;700&family=Quicksand:wght@500;600;700&display=swap" rel="stylesheet">

  <style>
    body {{
      background-color: #FAF6EE;
      background-image: radial-gradient(#D3C7B5 1.25px, transparent 1.25px);
      background-size: 16px 16px;
      font-family: 'Quicksand', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      color: #1E293B;
      font-size: 14.5px;
      line-height: 1.65;
      -webkit-print-color-adjust: exact !important;
      print-color-adjust: exact !important;
    }}
    .title-font {{ font-family: 'Comfortaa', cursive, sans-serif; }}
    .code-font {{ font-family: 'Consolas', 'Fira Code', monospace; font-size: 13px !important; line-height: 1.55 !important; }}

    /* QUY CHUẨN TOÀN BỘ CỠ CHỮ MIN 12PX */
    .text-xs {{ font-size: 12.5px !important; line-height: 1.5 !important; }}
    .notebook-table td, .notebook-table th {{ font-size: 13px !important; }}

    .sketch-card {{
      background: #FFFFFF;
      border: 2px solid #2D3748;
      border-radius: 16px 14px 17px 15px / 15px 17px 14px 16px;
      box-shadow: 3px 3px 0px #2D3748;
      position: relative;
    }}
    .sketch-card:hover {{ box-shadow: 4px 4px 0px #2D3748; }}

    /* Washi tape effect on cards */
    .washi-tape {{
      position: absolute;
      top: -9px;
      left: 50%;
      transform: translateX(-50%);
      width: 70px;
      height: 16px;
      background: rgba(253, 230, 138, 0.75);
      border-left: 2px dashed rgba(217, 119, 6, 0.4);
      border-right: 2px dashed rgba(217, 119, 6, 0.4);
      box-shadow: 0 1px 2px rgba(0,0,0,0.06);
      pointer-events: none;
    }}

    .highlighter-yellow {{
      background: linear-gradient(104deg, rgba(254, 240, 138, 0) 0.9%, rgba(254, 240, 138, 0.9) 2.4%, rgba(254, 240, 138, 0.7) 98%);
      border-radius: 4px; padding: 0 4px;
    }}
    .notebook-table th {{
      background-color: #EDF2F7;
      border-bottom: 2px solid #2D3748;
      font-weight: 700;
    }}
    .notebook-table td {{ border-bottom: 1px dashed #CBD5E1; }}
    .notebook-table tr:last-child td {{ border-bottom: none; }}

    @media print {{
      body {{ background-color: #FFFFFF !important; background-image: none !important; padding: 0 !important; font-size: 12px !important; }}
      .no-print {{ display: none !important; }}
      .washi-tape {{ display: none !important; }}
      .print-container {{ max-width: 100% !important; margin: 0 !important; padding: 0 !important; box-shadow: none !important; }}
      .sketch-card {{ box-shadow: none !important; border-width: 1.5px !important; page-break-inside: avoid; }}
      @page {{ size: A4 portrait; margin: 8mm 10mm 8mm 10mm; }}
    }}
  </style>
</head>
<body class="p-3 md:p-6 min-h-screen flex flex-col items-center">

  <!-- TOOLBAR ĐIỀU HƯỚNG & IN -->
  <div class="no-print w-full max-w-4xl mb-4 flex items-center justify-between bg-white/95 backdrop-blur border-2 border-slate-700 px-4 py-2.5 rounded-2xl shadow-[3px_3px_0px_#334155]">
    <div class="flex items-center gap-2">
      <a href="index.html" class="flex items-center gap-1.5 text-xs font-bold text-slate-800 hover:text-blue-700 transition">
        <i class="ph-bold ph-squares-four text-base"></i> Mục lục Sổ tay
      </a>
      <span class="text-slate-300">|</span>
      <a href="{lesson['sgk_link']}" class="text-xs font-semibold text-slate-500 hover:text-slate-800 transition hidden sm:inline">
        Tương ứng SGK Bài {lesson['sgk']}
      </a>
    </div>
    <div class="flex items-center gap-2">
      {prev_link}
      <button id="btn-toggle-learned" onclick="toggleLearned()" class="px-3.5 py-1.5 bg-amber-400 hover:bg-amber-500 text-slate-900 text-xs font-bold rounded-xl shadow-[2px_2px_0px_#b45309] transition flex items-center gap-1.5 cursor-pointer">
        <i class="ph-bold ph-star text-sm" id="icon-learned"></i> <span id="text-learned">Đánh dấu đã ôn</span>
      </button>
      <button onclick="window.print()" class="px-3.5 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold rounded-xl shadow-[2px_2px_0px_#065f46] transition flex items-center gap-1.5 cursor-pointer">
        <i class="ph-bold ph-printer text-sm"></i> In A4 / PDF
      </button>
      {next_link}
    </div>
  </div>

  <!-- TRANG A4 SỔ TAY -->
  <main class="print-container w-full max-w-4xl bg-[#FAF6EE] p-5 md:p-7 rounded-3xl border-2 border-slate-800 shadow-[6px_6px_0px_#1e293b] space-y-4 relative">
    
    <!-- HEADER -->
    <header class="flex items-center justify-between border-b-2 border-slate-800 pb-3.5 gap-3">
      <div class="flex items-center gap-3.5">
        <div class="w-13 h-13 rounded-2xl bg-blue-600 text-white border-2 border-slate-800 shadow-[2px_2px_0px_#1e293b] flex items-center justify-center font-black text-xl title-font flex-shrink-0">
          {lesson['id']}
        </div>
        <div>
          <div class="flex items-center gap-2 flex-wrap mb-0.5">
            <span class="text-xs font-bold uppercase tracking-wider text-blue-800 bg-blue-100 px-2.5 py-0.5 rounded-full border border-blue-300">
              {lesson['category']}
            </span>
            <span class="text-xs font-semibold text-slate-500">Tương ứng SGK Bài {lesson['sgk']} KNTT</span>
            <span id="learned-badge-header" class="hidden text-xs font-bold uppercase tracking-wider text-emerald-800 bg-emerald-100 px-2.5 py-0.5 rounded-full border border-emerald-300 flex items-center gap-1">
              <i class="ph-fill ph-check-circle text-emerald-600"></i> Đã hoàn thành
            </span>
          </div>
          <h1 class="text-lg md:text-xl font-black text-slate-900 title-font tracking-tight">
            Chuyên đề {lesson['id']}: {lesson['title']}
          </h1>
        </div>
      </div>

      <div class="text-right flex-shrink-0 flex flex-col items-end">
        <div class="flex items-center gap-1.5">
          <span class="text-xs font-black text-slate-900 title-font">VietTeach</span>
          <span class="text-xl">🐍</span>
        </div>
        <span class="text-xs font-bold text-slate-500 font-bold tracking-tight">SỔ TAY TRA CỨU NHANH</span>
      </div>
    </header>

    <!-- CONTENT CARDS -->
    <div class="space-y-3.5">
      {cards_html}
    </div>

    <!-- FOOTER -->
    <footer class="pt-3 border-t-2 border-slate-800 flex flex-col sm:flex-row items-center justify-between text-xs text-slate-600 font-semibold gap-1">
      <div class="flex items-center gap-2">
        <span class="w-2.5 h-2.5 rounded-full bg-emerald-600 inline-block"></span>
        <span>Học liệu Trực tuyến VietTeach • Chuẩn Tin học GDPT 2018</span>
      </div>
      <div class="flex items-center gap-3">
        <span>Sổ tay Python Tinh hoa</span>
        <span class="bg-slate-800 text-white px-2.5 py-0.5 rounded-md text-xs font-mono">Chuyên đề {lesson['id']} / 11</span>
      </div>
    </footer>

  </main>

  <!-- TOAST NOTIFICATION -->
  <div id="toast-notification" class="fixed bottom-5 right-5 bg-slate-900 text-white text-xs font-bold px-4 py-2.5 rounded-2xl shadow-xl border border-slate-700 z-50 transition-all duration-300 opacity-0 pointer-events-none transform translate-y-4 flex items-center gap-2">
    <i class="ph-fill ph-bell-simple-ringing text-amber-400 text-base"></i>
    <span id="toast-text">Thông báo</span>
  </div>

  <script>
    const LESSON_ID = "{lesson['id']}";

    function initLearned() {{
      try {{
        const learned = JSON.parse(localStorage.getItem('viet_teach_so_tay_learned') || '[]');
        updateLearnedUI(learned.includes(LESSON_ID));
      }} catch(e) {{}}
    }}

    function toggleLearned() {{
      try {{
        let learned = JSON.parse(localStorage.getItem('viet_teach_so_tay_learned') || '[]');
        const idx = learned.indexOf(LESSON_ID);
        let isLearned = false;
        if (idx > -1) {{
          learned.splice(idx, 1);
          isLearned = false;
          showToast('Đã bỏ đánh dấu hoàn thành chuyên đề này.');
        }} else {{
          learned.push(LESSON_ID);
          isLearned = true;
          showToast('Tuyệt vời! Đã ghi nhận bạn hoàn thành chuyên đề này 🎉');
        }}
        localStorage.setItem('viet_teach_so_tay_learned', JSON.stringify(learned));
        updateLearnedUI(isLearned);
      }} catch(e) {{}}
    }}

    function updateLearnedUI(isLearned) {{
      const btn = document.getElementById('btn-toggle-learned');
      const icon = document.getElementById('icon-learned');
      const text = document.getElementById('text-learned');
      const badge = document.getElementById('learned-badge-header');
      if (!btn) return;

      if (isLearned) {{
        btn.className = "px-3 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold rounded-xl shadow-[2px_2px_0px_#065f46] transition flex items-center gap-1.5 cursor-pointer";
        icon.className = "ph-fill ph-check-circle text-sm text-white";
        text.textContent = "Đã hoàn thành";
        if (badge) badge.classList.remove('hidden');
      }} else {{
        btn.className = "px-3 py-1.5 bg-amber-400 hover:bg-amber-500 text-slate-900 text-xs font-bold rounded-xl shadow-[2px_2px_0px_#b45309] transition flex items-center gap-1.5 cursor-pointer";
        icon.className = "ph-bold ph-star text-sm text-slate-900";
        text.textContent = "Đánh dấu đã ôn";
        if (badge) badge.classList.add('hidden');
      }}
    }}

    function showToast(msg) {{
      const toast = document.getElementById('toast-notification');
      const toastText = document.getElementById('toast-text');
      if (!toast || !toastText) return;
      toastText.textContent = msg;
      toast.classList.remove('opacity-0', 'translate-y-4', 'pointer-events-none');
      toast.classList.add('opacity-100', 'translate-y-0');
      setTimeout(() => {{
        toast.classList.remove('opacity-100', 'translate-y-0');
        toast.classList.add('opacity-0', 'translate-y-4', 'pointer-events-none');
      }}, 2400);
    }}

    // Tự động thêm nút Copy cho các khối code
    document.addEventListener('DOMContentLoaded', () => {{
      initLearned();

      document.querySelectorAll('.code-font').forEach(el => {{
        if (el.tagName === 'DIV' && el.innerText.trim().length > 5 && !el.querySelector('button')) {{
          el.classList.add('relative', 'group');
          const btn = document.createElement('button');
          btn.type = 'button';
          btn.className = 'no-print absolute top-1.5 right-1.5 opacity-0 group-hover:opacity-100 transition-opacity bg-slate-800/90 hover:bg-slate-900 text-slate-200 hover:text-white px-2 py-0.5 rounded text-xs font-sans flex items-center gap-1 border border-slate-600 shadow-sm cursor-pointer';
          btn.innerHTML = '<i class="ph-bold ph-copy"></i> Copy';
          btn.onclick = (e) => {{
            e.stopPropagation();
            const textToCopy = el.innerText.replace(/Copy$/, '').trim();
            navigator.clipboard.writeText(textToCopy).then(() => {{
              btn.innerHTML = '<i class="ph-bold ph-check text-emerald-400"></i> Đã chép!';
              showToast('Đã sao chép đoạn mã!');
              setTimeout(() => {{
                btn.innerHTML = '<i class="ph-bold ph-copy"></i> Copy';
              }}, 1800);
            }});
          }};
          el.appendChild(btn);
        }}
      }});
    }});
  </script>

</body>
</html>
"""
    return html_content

# ==============================================================================
# MASTER HUB PORTAL: so-tay-python/index.html (11 Chuyên đề)
# ==============================================================================
def render_hub_index():
    cards_html = ""
    for l in LESSON_PAGES:
        tags_html = "".join([f'<span class="bg-slate-100 text-slate-700 px-2 py-0.5 rounded text-xs font-mono">{t}</span>' for t in l['tags']])
        
        cards_html += f"""
        <!-- CARD CHUYÊN ĐỀ {l['id']} -->
        <div class="lesson-card bg-white border-2 border-slate-800 rounded-2xl p-4 md:p-5 shadow-[4px_4px_0px_#1e293b] hover:shadow-[6px_6px_0px_#1e293b] hover:-translate-y-0.5 transition-all flex flex-col justify-between" data-category="{l['category']}" data-id="{l['id']}">
          <div>
            <div class="flex items-center justify-between gap-2 mb-2.5">
              <span class="w-9 h-9 rounded-xl bg-blue-600 text-white border-2 border-slate-800 flex items-center justify-center font-black text-sm title-font">
                {l['id']}
              </span>
              <div class="flex items-center gap-1.5">
                <span class="learned-status-badge hidden text-xs font-bold text-emerald-800 bg-emerald-100 border border-emerald-300 px-2 py-0.5 rounded-full flex items-center gap-1">
                  <i class="ph-fill ph-check-circle text-emerald-600"></i> Đã ôn
                </span>
                <span class="text-xs font-bold text-slate-500 bg-slate-100 border border-slate-300 px-2 py-0.5 rounded-full">
                  SGK Bài {l['sgk']}
                </span>
              </div>
            </div>
            <h3 class="text-[15px] font-bold text-slate-900 leading-snug title-font mb-1.5">
              Chuyên đề {l['id']}: {l['title']}
            </h3>
            <p class="text-xs text-slate-600 line-clamp-2 mb-3">
              {l['summary']}
            </p>
            <div class="flex flex-wrap gap-1.5 mb-3">
              {tags_html}
            </div>
          </div>
          <div class="pt-3 border-t border-dashed border-slate-300 flex items-center gap-2">
            <a href="{l['file']}" class="flex-1 bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold py-2.5 px-3 rounded-xl text-center shadow-[2px_2px_0px_#065f46] transition flex items-center justify-center gap-1.5">
              <i class="ph-bold ph-notebook text-base"></i> Mở Sổ tay tra cứu
            </a>
          </div>
        </div>
        """

    hub_html = f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Sổ Tay Tra Cứu Nhanh Lập Trình Python 10 (11 Chuyên Đề Tinh Hoa) | VietTeach</title>
  
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="https://unpkg.com/@phosphor-icons/web"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@600;700&family=Fira+Code:wght@400;500;600;700&family=Quicksand:wght@500;600;700&display=swap" rel="stylesheet">

  <style>
    body {{
      background-color: #FAF6EE;
      background-image: radial-gradient(#D3C7B5 1.25px, transparent 1.25px);
      background-size: 16px 16px;
      font-family: 'Quicksand', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      color: #1E293B;
      font-size: 14.5px;
    }}
    .title-font {{ font-family: 'Comfortaa', cursive, sans-serif; }}
    .code-font {{ font-family: 'Consolas', 'Fira Code', monospace; font-size: 13px !important; }}
    .text-xs {{ font-size: 12.5px !important; }}

    .cat-btn.active {{
      background-color: #1D4ED8 !important;
      color: #FFFFFF !important;
      border-color: #1D4ED8 !important;
      box-shadow: 2px 2px 0px #1E293B !important;
    }}
  </style>
</head>
<body class="p-3 md:p-6 min-h-screen flex flex-col items-center">

  <!-- TOP HUB BANNER -->
  <header class="w-full max-w-5xl mb-6 bg-white border-2 border-slate-800 rounded-3xl p-5 md:p-7 shadow-[6px_6px_0px_#1e293b] space-y-4">
    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b-2 border-slate-800 pb-5">
      <div class="flex items-center gap-3.5">
        <div class="w-14 h-14 rounded-2xl bg-amber-400 border-2 border-slate-800 shadow-[3px_3px_0px_#1e293b] flex items-center justify-center text-3xl flex-shrink-0">
          📒
        </div>
        <div>
          <div class="flex items-center gap-2">
            <span class="text-xs font-bold uppercase tracking-wider text-emerald-800 bg-emerald-100 px-2.5 py-0.5 rounded-full border border-emerald-300">
              Chủ đề 5 • Tin học 10 (GDPT 2018)
            </span>
            <span class="text-xs font-bold text-slate-500">11 Chuyên đề Tinh hoa</span>
          </div>
          <h1 class="text-xl md:text-2xl font-black text-slate-900 title-font tracking-tight mt-1">
            Sổ Tay Cẩm Nang Tra Cứu Nhanh Python 10
          </h1>
          <p class="text-xs text-slate-600 mt-1 max-w-2xl">
            Đã gộp gọn theo chuyên đề thực chiến (tương ứng Bài 16 – 32 SGK KNTT), phong cách sổ tay chấm dot-grid, tăng kích thước chữ dễ đọc, hỗ trợ copy mã 1 chạm và in ấn A4.
          </p>
        </div>
      </div>

      <div class="flex flex-wrap md:flex-col gap-2 items-start md:items-end flex-shrink-0">
        <a href="../lessons/lop-10/cam-nang-tra-cuu-nhanh-python-chu-de-5-bai-16-32.docx" download class="px-3.5 py-2 bg-blue-600 hover:bg-blue-700 text-white text-xs font-bold rounded-xl border-2 border-slate-800 shadow-[2px_2px_0px_#1e293b] transition flex items-center gap-1.5 whitespace-nowrap">
          <i class="ph-bold ph-file-doc text-base"></i> Tải bản Word đầy đủ (.docx)
        </a>
        <a href="../index.html" class="px-3.5 py-2 bg-slate-100 hover:bg-slate-200 text-slate-800 text-xs font-bold rounded-xl border-2 border-slate-800 shadow-[2px_2px_0px_#1e293b] transition flex items-center gap-1.5">
          <i class="ph-bold ph-house text-base"></i> Về VietTeach Portal
        </a>
      </div>
    </div>

    <!-- FILTER BAR & SEARCH -->
    <div class="flex flex-col md:flex-row items-center justify-between gap-3">
      <!-- Search Input -->
      <div class="relative w-full md:w-80">
        <i class="ph-bold ph-magnifying-glass absolute left-3 top-2.5 text-slate-400"></i>
        <input type="text" id="search-input" onkeyup="filterCards()" placeholder="Tìm kiếm hàm, lệnh, cú pháp (split, range, list...)" class="w-full pl-9 pr-3 py-1.5 bg-slate-50 border-2 border-slate-700 rounded-xl text-xs font-semibold focus:outline-none focus:border-blue-600">
      </div>

      <!-- Category Filter Pills -->
      <div class="flex items-center gap-1.5 overflow-x-auto w-full md:w-auto pb-1 md:pb-0">
        <button onclick="filterCategory('all', this)" class="cat-btn active px-3 py-1 rounded-xl border-2 border-slate-800 text-xs font-bold bg-white text-slate-800 transition whitespace-nowrap">
          Tất cả (11 chuyên đề)
        </button>
        <button onclick="filterCategory('Cú pháp & Vào ra', this)" class="cat-btn px-3 py-1 rounded-xl border-2 border-slate-800 text-xs font-bold bg-white text-slate-800 transition whitespace-nowrap">
          Vào - Ra (01-03)
        </button>
        <button onclick="filterCategory('Cấu trúc điều khiển', this)" class="cat-btn px-3 py-1 rounded-xl border-2 border-slate-800 text-xs font-bold bg-white text-slate-800 transition whitespace-nowrap">
          Rẽ nhánh & Lặp (04-06)
        </button>
        <button onclick="filterCategory('Cấu trúc dữ liệu', this)" class="cat-btn px-3 py-1 rounded-xl border-2 border-slate-800 text-xs font-bold bg-white text-slate-800 transition whitespace-nowrap">
          List & Xâu (07-08)
        </button>
        <button onclick="filterCategory('Hàm & Module hóa', this)" class="cat-btn px-3 py-1 rounded-xl border-2 border-slate-800 text-xs font-bold bg-white text-slate-800 transition whitespace-nowrap">
          Hàm (09)
        </button>
        <button onclick="filterCategory('Kiểm thử & Thuật toán', this)" class="cat-btn px-3 py-1 rounded-xl border-2 border-slate-800 text-xs font-bold bg-white text-slate-800 transition whitespace-nowrap">
          Gỡ lỗi & Thuật toán (10-11)
        </button>
      </div>
    </div>

    <!-- PROGRESS TRACKER -->
    <div class="pt-3 border-t-2 border-slate-800 flex flex-col sm:flex-row items-center justify-between gap-3">
      <div class="flex items-center gap-2 w-full sm:w-auto">
        <div class="flex items-center gap-1.5 text-xs font-bold text-slate-800">
          <i class="ph-fill ph-chart-line-up text-blue-600 text-base"></i>
          <span>Tiến độ ôn tập cá nhân:</span>
        </div>
        <span id="hub-progress-text" class="text-xs font-extrabold text-emerald-700 bg-emerald-100 px-2.5 py-0.5 rounded-full border border-emerald-300 font-mono">0 / 11 chuyên đề (0%)</span>
      </div>
      <div class="w-full sm:w-72 bg-slate-200 h-3 rounded-full border-2 border-slate-700 overflow-hidden relative shadow-inner">
        <div id="hub-progress-bar" class="h-full bg-gradient-to-r from-emerald-500 to-teal-500 w-0 transition-all duration-500"></div>
      </div>
    </div>
  </header>

  <!-- GRID 11 CHUYÊN ĐỀ CẨM NANG -->
  <main class="w-full max-w-5xl grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 mb-8" id="cards-grid">
    {cards_html}
  </main>

  <!-- JAVASCRIPT LỌC BÀI & TIẾN ĐỘ -->
  <script>
    let currentCategory = 'all';

    function filterCategory(cat, btn) {{
      currentCategory = cat;
      document.querySelectorAll('.cat-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      filterCards();
    }}

    function filterCards() {{
      const query = document.getElementById('search-input').value.toLowerCase().trim();
      const cards = document.querySelectorAll('.lesson-card');
      
      cards.forEach(card => {{
        const category = card.getAttribute('data-category');
        const text = card.innerText.toLowerCase();
        
        const matchesCategory = (currentCategory === 'all' || category === currentCategory);
        const matchesQuery = query === '' || text.includes(query);
        
        if (matchesCategory && matchesQuery) {{
          card.style.display = 'flex';
        }} else {{
          card.style.display = 'none';
        }}
      }});
    }}

    function updateHubProgress() {{
      try {{
        const learned = JSON.parse(localStorage.getItem('viet_teach_so_tay_learned') || '[]');
        const total = 11;
        const count = learned.filter(id => parseInt(id) >= 1 && parseInt(id) <= 11).length;
        const percent = Math.min(100, Math.round((count / total) * 100));

        const textEl = document.getElementById('hub-progress-text');
        const barEl = document.getElementById('hub-progress-bar');
        if (textEl) textEl.textContent = `${{count}} / ${{total}} chuyên đề (${{percent}}%)`;
        if (barEl) barEl.style.width = `${{percent}}%`;

        document.querySelectorAll('.lesson-card').forEach(card => {{
          const id = card.getAttribute('data-id');
          const badge = card.querySelector('.learned-status-badge');
          if (learned.includes(id)) {{
            card.classList.add('border-emerald-600', 'bg-emerald-50/40');
            if (badge) badge.classList.remove('hidden');
          }} else {{
            card.classList.remove('border-emerald-600', 'bg-emerald-50/40');
            if (badge) badge.classList.add('hidden');
          }}
        }});
      }} catch(e) {{}}
    }}

    document.addEventListener('DOMContentLoaded', updateHubProgress);
  </script>

</body>
</html>
"""
    return hub_html

# ==============================================================================
# MAIN EXECUTION
# ==============================================================================
if __name__ == "__main__":
    total = len(LESSON_PAGES)
    print(f"Cleaning old html files and generating {total} refined lesson cheat sheets in {OUT_DIR}...")
    
    # 0. Dọn dẹp các tệp bai-*.html cũ
    for old_file in glob.glob(os.path.join(OUT_DIR, "bai-*.html")):
        try:
            os.remove(old_file)
        except Exception:
            pass

    # 1. Xuất 11 file chuyên đề
    for i, lesson in enumerate(LESSON_PAGES):
        prev_lesson = LESSON_PAGES[i - 1] if i > 0 else None
        next_lesson = LESSON_PAGES[i + 1] if i < total - 1 else None
        
        html_str = render_lesson_html(lesson, prev_lesson, next_lesson)
        filepath = os.path.join(OUT_DIR, lesson["file"])
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(html_str)
        print(f"✓ Generated: {lesson['file']}")

    # 2. Xuất Master Hub index.html
    hub_html_str = render_hub_index()
    hub_path = os.path.join(OUT_DIR, "index.html")
    with open(hub_path, "w", encoding="utf-8") as f:
        f.write(hub_html_str)
    print("✓ Generated Master Hub Portal: so-tay-python/index.html")

    print(f"\nSUCCESSFULLY GENERATED {total} REFINED LESSONS AND MASTER HUB PORTAL!")
