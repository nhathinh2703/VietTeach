# -*- coding: utf-8 -*-
"""
Full Automated Generator for 16-Lesson VietTeach Sổ Tay Python Suite
Generates:
1. so-tay-python/index.html (Master Hub Portal)
2. so-tay-python/bai-01-... to bai-16-... (16 Lesson Cheat Sheets)
"""

import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

OUT_DIR = r"D:\GitHub\VietTeach\so-tay-python"
os.makedirs(OUT_DIR, exist_ok=True)

# Cấu hình dữ liệu chi tiết cho 16 bài học
LESSON_PAGES = [
    # BÀI 01
    {
        "id": "01",
        "sgk": 16,
        "title": "Ngôn ngữ lập trình bậc cao và Python",
        "category": "Nền tảng & Môi trường",
        "cat_color": "blue",
        "tags": ["Thông dịch", "Biên dịch", "IDLE Shell", "Script .py", "Indentation"],
        "summary": "3 thế hệ ngôn ngữ lập trình, so sánh trình biên dịch vs thông dịch, 2 chế độ IDLE, 4 quy tắc cú pháp sống còn.",
        "file": "bai-01-ngon-ngu-lap-trinh-bac-cao-va-python.html",
        "cards": [
            {
                "num": "1",
                "title": "3 Thế hệ Ngôn ngữ & Chương trình dịch",
                "badge": "Lý thuyết cốt lõi",
                "content": """
                <div class="overflow-x-auto mb-2">
                  <table class="w-full text-[11px] notebook-table border-collapse">
                    <thead>
                      <tr class="text-slate-800 text-left">
                        <th class="py-1 px-2.5">Thế hệ ngôn ngữ</th>
                        <th class="py-1 px-2.5">Cú pháp & Bản chất</th>
                        <th class="py-1 px-2.5">Khả năng thực thi</th>
                        <th class="py-1 px-2.5">Đại diện</th>
                      </tr>
                    </thead>
                    <tbody>
                      <tr>
                        <td class="py-1 px-2.5 font-bold">1. Ngôn ngữ máy</td>
                        <td class="py-1 px-2.5">Toàn dãy bit <code class="code-font text-rose-600 font-bold">0</code> và <code class="code-font text-rose-600 font-bold">1</code></td>
                        <td class="py-1 px-2.5 text-emerald-700 font-semibold">Máy tính hiểu & chạy trực tiếp</td>
                        <td class="py-1 px-2.5 text-slate-500">Mã máy CPU</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2.5 font-bold">2. Hợp ngữ (Assembly)</td>
                        <td class="py-1 px-2.5">Từ viết tắt (<code class="code-font text-blue-700">ADD, SUB, MOV</code>)</td>
                        <td class="py-1 px-2.5 text-slate-600">Cần trình dịch Assembler</td>
                        <td class="py-1 px-2.5 text-slate-500">x86, ARM</td>
                      </tr>
                      <tr class="bg-emerald-50/50">
                        <td class="py-1 px-2.5 font-bold text-emerald-900">3. Ngôn ngữ bậc cao</td>
                        <td class="py-1 px-2.5">Gần <span class="highlighter-yellow font-bold">tiếng Anh & toán học</span></td>
                        <td class="py-1 px-2.5 font-bold text-blue-800">Độc lập phần cứng (Viết 1 lần, chạy mọi nơi)</td>
                        <td class="py-1 px-2.5 font-bold text-emerald-800">Python, C++, Java</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2 rounded-lg bg-slate-100 border border-slate-300">
                    <span class="font-bold text-slate-900">⚙️ Trình biên dịch (Compiler):</span> Dịch <span class="underline font-bold">toàn bộ mã nguồn</span> thành file .exe trước khi chạy. Lỗi 1 dòng là dừng cả bài. <em>(C/C++, Pascal)</em>
                  </div>
                  <div class="p-2 rounded-lg bg-emerald-50 border border-emerald-300">
                    <span class="font-bold text-emerald-900">🐍 Trình thông dịch (Interpreter):</span> Dịch & thực thi <span class="underline font-bold">tuần tự từng dòng lệnh</span>. Lỗi ở đâu báo ngay ở đó ➔ Dễ học, tiện debug! <em>(Python)</em>
                  </div>
                </div>
                """
            },
            {
                "num": "2",
                "title": "2 Chế độ làm việc trong Python IDLE",
                "badge": "Môi trường IDLE",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2.5 rounded-xl border border-slate-700 bg-slate-900 text-slate-100 space-y-1">
                    <div class="flex items-center justify-between font-bold text-amber-300">
                      <span>1. Chế độ tương tác (Shell)</span>
                      <span class="code-font text-[10px] text-emerald-400">Dấu nhắc >>></span>
                    </div>
                    <p class="text-slate-300 text-[10.5px]">Gõ lệnh trực tiếp sau dấu <code>>>></code> rồi nhấn <strong>Enter</strong> để xem kết quả tức thì. Dùng tính nhanh, kiểm tra cú pháp.</p>
                    <div class="bg-black/60 p-1.5 rounded code-font text-[10.5px] text-emerald-400">
                      <div>>>> print("Xin chao!")</div>
                      <div class="text-white pl-2">Xin chao!</div>
                      <div>>>> 2026 + 24</div>
                      <div class="text-white pl-2">2050</div>
                    </div>
                  </div>
                  <div class="p-2.5 rounded-xl border border-blue-400 bg-blue-50/80 space-y-1">
                    <div class="flex items-center justify-between font-bold text-blue-900">
                      <span>2. Chế độ tệp (Script Mode)</span>
                      <span class="code-font text-[10px] text-blue-700">Phím F5</span>
                    </div>
                    <p class="text-slate-700 text-[10.5px]">Vào <code class="bg-white px-1 rounded border">File > New File</code> (Ctrl+N). Soạn nhiều dòng lệnh, lưu tệp có đuôi <code class="code-font font-bold text-rose-700">.py</code> rồi nhấn <strong>F5</strong> để chạy.</p>
                    <div class="bg-white p-1.5 rounded code-font text-[10.5px] text-slate-800 border border-slate-300">
                      <div class="text-slate-400"># Tệp: chao.py</div>
                      <div>ten = "Nam"</div>
                      <div>print("Hello", ten)</div>
                    </div>
                  </div>
                </div>
                <div class="text-[10px] bg-amber-50 border border-amber-200 p-1.5 rounded text-amber-900 mt-2">
                  💡 <strong>Mẹo Shell:</strong> Nhấn <kbd class="bg-white px-1 border rounded font-bold">Alt + P</kbd> để lấy lại lệnh vừa gõ; <kbd class="bg-white px-1 border rounded font-bold">Alt + N</kbd> để chuyển sang lệnh kế tiếp.
                </div>
                """
            },
            {
                "num": "3",
                "title": "4 Quy tắc cú pháp sống còn",
                "badge": "Bắt buộc tuân thủ",
                "content": """
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2 rounded-lg bg-slate-50 border border-slate-200">
                    <span class="font-bold text-slate-900">🔠 1. Phân biệt chữ hoa / thường:</span>
                    <p class="text-slate-600 text-[10.5px]">Python phân biệt hoa - thường: <code class="code-font text-emerald-700 font-bold">print()</code> đúng, <code class="code-font text-rose-600 font-bold">Print()</code> báo lỗi! <code class="code-font">x</code> và <code class="code-font">X</code> là 2 biến khác nhau.</p>
                  </div>
                  <div class="p-2 rounded-lg bg-emerald-50/50 border border-emerald-200">
                    <span class="font-bold text-emerald-950">📐 2. Thụt lề (Indentation):</span>
                    <p class="text-slate-600 text-[10.5px]">Quy chuẩn <span class="font-bold text-emerald-800">4 dấu cách (Space)</span> để tạo khối lệnh bên trong if, for, def. Không dùng ngoặc <code>{ }</code>!</p>
                  </div>
                  <div class="p-2 rounded-lg bg-slate-50 border border-slate-200">
                    <span class="font-bold text-slate-900">📝 3. Chú thích (Comment):</span>
                    <p class="text-slate-600 text-[10.5px]">Dùng <code class="code-font text-blue-700 font-bold">#</code> cho 1 dòng; dùng cặp <code class="code-font text-blue-700 font-bold">'''</code> hoặc <code class="code-font text-blue-700 font-bold">\"\"\"</code> cho nhiều dòng. Trình thông dịch sẽ bỏ qua.</p>
                  </div>
                  <div class="p-2 rounded-lg bg-slate-50 border border-slate-200">
                    <span class="font-bold text-slate-900">⭕ 4. Lệnh gọi hàm luôn có ngoặc ( ):</span>
                    <p class="text-slate-600 text-[10.5px]">Bắt buộc viết <code class="code-font text-emerald-700 font-bold">print(...)</code>, viết <code class="code-font text-rose-600">print "Hello"</code> sẽ báo lỗi cú pháp lập tức.</p>
                  </div>
                </div>
                """
            },
            {
                "num": "4",
                "title": "Bảng Lệnh Thử Nghiệm Nhanh & 4 Bẫy Lỗi Vỡ Lòng",
                "badge": "Tra cứu & Bẫy lỗi",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2 bg-white rounded-lg border border-slate-200">
                    <span class="font-bold text-slate-900">💻 Lệnh print() & Phép tính Shell:</span>
                    <div class="code-font text-[10.5px] space-y-0.5 mt-1">
                      <div>print("Xin chao!") <span class="text-slate-400">➔ Xin chao!</span></div>
                      <div>print("Tuoi:", 16) <span class="text-slate-400">➔ Tuoi: 16</span></div>
                      <div>7 / 2 <span class="text-slate-400">➔ 3.5 (chia thực luôn ra float)</span></div>
                      <div>7 // 2 <span class="text-slate-400">➔ 3 (chia lấy nguyên) | 7 % 2 ➔ 1 (chia dư)</span></div>
                    </div>
                  </div>
                  <div class="p-2 bg-rose-50/70 rounded-lg border border-rose-200 text-rose-950">
                    <span class="font-bold text-rose-700">⚠️ 4 Bẫy lỗi vỡ lòng:</span>
                    <ul class="list-disc list-inside text-[10.5px] space-y-0.5 mt-1">
                      <li><strong>NameError:</strong> Gõ hoa chữ P (<code class="code-font">Print</code>) ➔ Viết thường <code class="code-font">print</code>!</li>
                      <li><strong>SyntaxError:</strong> Quên đóng nháy (<code class="code-font">print("Hi)</code>) ➔ Đóng nháy đủ!</li>
                      <li><strong>IndentationError:</strong> Tự ý thụt lề dòng đầu ➔ Viết sát lề trái!</li>
                      <li><strong>Missing ():</strong> Viết <code class="code-font">print "A"</code> ➔ Thêm ngoặc <code class="code-font">print("A")</code>!</li>
                    </ul>
                  </div>
                </div>
                """
            }
        ]
    },

    # BÀI 02
    {
        "id": "02",
        "sgk": 17,
        "title": "Biến và lệnh gán",
        "category": "Nền tảng & Môi trường",
        "cat_color": "blue",
        "tags": ["Tên biến", "Lệnh gán", "Hoán đổi", "int/float/bool/str", "Toán tử"],
        "summary": "4 quy tắc đặt tên biến, lệnh gán đa biến a, b = b, a, 4 kiểu dữ liệu cơ bản, bảng toán tử số học và toán tử gán rút gọn.",
        "file": "bai-02-bien-va-lenh-gan.html",
        "cards": [
            {
                "num": "1",
                "title": "Khái niệm biến & 4 Quy tắc đặt tên biến",
                "badge": "Quy tắc định danh",
                "content": """
                <div class="p-2.5 bg-white rounded-xl border border-slate-200 text-[11px] space-y-1.5">
                  <p><strong>Biến (Variable):</strong> Tên gọi đại diện cho một vùng nhớ lưu trữ dữ liệu, giá trị của biến có thể thay đổi trong quá trình chạy chương trình.</p>
                  <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-[10.5px] pt-1">
                    <div class="p-2 bg-emerald-50 rounded border border-emerald-200">
                      <span class="font-bold text-emerald-900">✔️ Tên biến hợp lệ:</span>
                      <ul class="list-disc list-inside mt-0.5 space-y-0.5 text-slate-700">
                        <li>Chỉ gồm chữ cái, chữ số và dấu gạch dưới (<code class="code-font">_</code>).</li>
                        <li><strong>Bắt buộc bắt đầu</strong> bằng chữ cái hoặc dấu gạch dưới.</li>
                        <li>Ví dụ đúng: <code class="code-font font-bold text-emerald-800">x, tong, diem_toan, _dem, a1</code>.</li>
                      </ul>
                    </div>
                    <div class="p-2 bg-rose-50 rounded border border-rose-200">
                      <span class="font-bold text-rose-900">✖ Tên biến KHÔNG hợp lệ:</span>
                      <ul class="list-disc list-inside mt-0.5 space-y-0.5 text-slate-700">
                        <li>Bắt đầu bằng chữ số (vd: <code class="code-font text-rose-700 font-bold">1a, 2tong</code> ➔ Báo lỗi SyntaxError).</li>
                        <li>Chứa khoảng trắng hoặc kí tự đặc biệt (<code class="code-font">@, #, $, -</code>).</li>
                        <li>Trùng với <strong>từ khóa (keywords)</strong>: <code class="code-font text-rose-700">if, for, while, def, class...</code></li>
                      </ul>
                    </div>
                  </div>
                </div>
                """
            },
            {
                "num": "2",
                "title": "Lệnh gán, Gán đồng thời & Hoán đổi biến siêu tốc",
                "badge": "Thao tác gán",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2.5 bg-slate-50 rounded-xl border border-slate-200 space-y-1">
                    <span class="font-bold text-slate-900">📌 Cú pháp lệnh gán:</span>
                    <div class="code-font text-[11px] bg-white p-1.5 rounded border border-slate-300">
                      &lt;tên_biến&gt; = &lt;biểu_thức&gt;
                    </div>
                    <p class="text-[10.5px] text-slate-600">Máy tính tính toán giá trị biểu thức bên phải trước rồi gán vào biến bên trái. Ví dụ: <code class="code-font">r = 5.0</code>; <code class="code-font">s = 3.14 * r * r</code>.</p>
                  </div>
                  <div class="p-2.5 bg-emerald-50 rounded-xl border border-emerald-300 space-y-1">
                    <span class="font-bold text-emerald-950">⚡ Gán đồng thời & Hoán đổi cực nhanh:</span>
                    <div class="code-font text-[11px] bg-white p-1.5 rounded border border-emerald-300 text-emerald-800 font-bold">
                      a, b = 5, 10<br>
                      a, b = b, a  # Hoán đổi giá trị a và b!
                    </div>
                    <p class="text-[10.5px] text-slate-700">Python không cần biến trung gian <code>tam = a; a = b; b = tam</code> như Pascal hay C++!</p>
                  </div>
                </div>
                """
            },
            {
                "num": "3",
                "title": "4 Kiểu dữ liệu cơ sở & Hàm type()",
                "badge": "Kiểu dữ liệu",
                "content": """
                <div class="overflow-x-auto">
                  <table class="w-full text-[11px] notebook-table border-collapse">
                    <thead>
                      <tr class="text-left text-slate-800">
                        <th class="py-1 px-2">Tên kiểu</th>
                        <th class="py-1 px-2">Ý nghĩa</th>
                        <th class="py-1 px-2">Ví dụ giá trị</th>
                        <th class="py-1 px-2">Kết quả hàm type()</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-700">
                      <tr>
                        <td class="py-1 px-2 font-bold code-font text-blue-700">int</td>
                        <td class="py-1 px-2">Số nguyên</td>
                        <td class="py-1 px-2 code-font">10, -25, 0</td>
                        <td class="py-1 px-2 code-font text-slate-500">type(10) ➔ &lt;class 'int'&gt;</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 font-bold code-font text-blue-700">float</td>
                        <td class="py-1 px-2">Số thực (dấu chấm thập phân)</td>
                        <td class="py-1 px-2 code-font">3.14, -0.5, 2.0</td>
                        <td class="py-1 px-2 code-font text-slate-500">type(3.14) ➔ &lt;class 'float'&gt;</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 font-bold code-font text-blue-700">bool</td>
                        <td class="py-1 px-2">Logic (đúng hoặc sai)</td>
                        <td class="py-1 px-2 code-font">True, False</td>
                        <td class="py-1 px-2 code-font text-slate-500">type(True) ➔ &lt;class 'bool'&gt;</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 font-bold code-font text-blue-700">str</td>
                        <td class="py-1 px-2">Xâu kí tự (đặt trong nháy)</td>
                        <td class="py-1 px-2 code-font">'Python', "Tin 10"</td>
                        <td class="py-1 px-2 code-font text-slate-500">type('Hi') ➔ &lt;class 'str'&gt;</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """
            },
            {
                "num": "4",
                "title": "Bảng Toán Tử Số Học & Toán Tử Gán Rút Gọn",
                "badge": "Toán tử",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2 bg-white rounded-lg border border-slate-200">
                    <span class="font-bold text-slate-900">🔢 7 Phép toán số học:</span>
                    <table class="w-full text-[10.5px] notebook-table mt-1">
                      <tr><td class="font-bold code-font">+ , - , *</td><td>Cộng, trừ, nhân thông thường</td><td class="code-font text-slate-500">6 * 7 ➔ 42</td></tr>
                      <tr><td class="font-bold code-font">/</td><td class="text-rose-700 font-bold">Chia số thực (luôn ra float)</td><td class="code-font text-rose-700">7 / 2 ➔ 3.5</td></tr>
                      <tr><td class="font-bold code-font">//</td><td>Chia lấy phần nguyên</td><td class="code-font text-emerald-700">7 // 2 ➔ 3</td></tr>
                      <tr><td class="font-bold code-font">%</td><td>Chia lấy phần dư</td><td class="code-font text-emerald-700">7 % 2 ➔ 1</td></tr>
                      <tr><td class="font-bold code-font">**</td><td>Lũy thừa (x mũ y)</td><td class="code-font">2 ** 3 ➔ 8</td></tr>
                    </table>
                  </div>
                  <div class="p-2 bg-amber-50/50 rounded-lg border border-amber-200">
                    <span class="font-bold text-amber-950">⚡ Toán tử gán rút gọn:</span>
                    <table class="w-full text-[10.5px] notebook-table mt-1">
                      <tr><td class="font-bold code-font">a += 1</td><td>Tương đương: <code>a = a + 1</code> (Tăng 1)</td></tr>
                      <tr><td class="font-bold code-font">s -= 5</td><td>Tương đương: <code>s = s - 5</code> (Giảm 5)</td></tr>
                      <tr><td class="font-bold code-font">p *= 2</td><td>Tương đương: <code>p = p * 2</code> (Nhân đôi)</td></tr>
                      <tr><td class="font-bold code-font">x //= 10</td><td>Tương đương: <code>x = x // 10</code> (Bỏ số tận cùng)</td></tr>
                    </table>
                    <div class="text-[10px] text-amber-900 mt-1 font-semibold">⚠️ Cảnh báo: Phép <code>4 / 2</code> ra kết quả <code>2.0</code> (float) chứ không phải số nguyên 2!</div>
                  </div>
                </div>
                """
            }
        ]
    },

    # BÀI 03
    {
        "id": "03",
        "sgk": 18,
        "title": "Các lệnh vào - ra đơn giản",
        "category": "Nền tảng & Môi trường",
        "cat_color": "blue",
        "tags": ["print(sep, end)", "f-string", "input()", "int/float", "map().split()"],
        "summary": "Lệnh xuất print() với sep/end, định dạng f-string hiện đại, lệnh nhập input() và ép kiểu bắt buộc, kỹ thuật đọc nhiều số trên 1 dòng map().",
        "file": "bai-03-cac-lenh-vao-ra-don-gian.html",
        "cards": [
            {
                "num": "1",
                "title": "Lệnh xuất print() & Tùy biến sep, end",
                "badge": "Xuất dữ liệu",
                "content": """
                <div class="p-2.5 bg-white rounded-xl border border-slate-200 text-[11px] space-y-1.5">
                  <div class="code-font bg-slate-900 text-emerald-400 p-2 rounded-lg text-[11px]">
                    print(*objects, sep=' ', end='\\n')
                  </div>
                  <ul class="list-disc list-inside text-slate-700 text-[10.5px] space-y-0.5">
                    <li>Mặc định các giá trị cách nhau <strong>1 dấu cách</strong> (<code class="code-font">sep=' '</code>).</li>
                    <li>Mặc định kết thúc bằng <strong>xuống dòng</strong> (<code class="code-font">end='\\n'</code>).</li>
                  </ul>
                  <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 pt-1 text-[10.5px]">
                    <div class="p-1.5 bg-slate-50 rounded border border-slate-200 code-font">
                      print(1, 2, 3, sep='-')<br>
                      <span class="text-slate-500"># In ra: 1-2-3 (ngăn bằng gạch nối)</span>
                    </div>
                    <div class="p-1.5 bg-slate-50 rounded border border-slate-200 code-font">
                      print("A", end=' ')<br>
                      print("B")  <span class="text-slate-500"># In ra: A B trên cùng 1 dòng!</span>
                    </div>
                  </div>
                </div>
                """
            },
            {
                "num": "2",
                "title": "Bảng định dạng chuỗi với f-string",
                "badge": "Định dạng số đẹp",
                "content": """
                <div class="overflow-x-auto">
                  <table class="w-full text-[11px] notebook-table border-collapse">
                    <thead>
                      <tr class="text-left text-slate-800">
                        <th class="py-1 px-2">Cú pháp f-string</th>
                        <th class="py-1 px-2">Dữ liệu mẫu</th>
                        <th class="py-1 px-2">Kết quả in ra</th>
                        <th class="py-1 px-2">Ý nghĩa</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-700">
                      <tr>
                        <td class="py-1 px-2 code-font font-bold text-blue-700">f"{ten} dat {diem} diem"</td>
                        <td class="py-1 px-2 code-font">ten='An', diem=9</td>
                        <td class="py-1 px-2 code-font">An dat 9 diem</td>
                        <td class="py-1 px-2">Chèn biến trực tiếp</td>
                      </tr>
                      <tr class="bg-emerald-50/50">
                        <td class="py-1 px-2 code-font font-bold text-emerald-800">f"{dtb:.2f}"</td>
                        <td class="py-1 px-2 code-font">dtb = 8.6666</td>
                        <td class="py-1 px-2 code-font font-bold text-emerald-800">8.67</td>
                        <td class="py-1 px-2 font-bold text-emerald-900">Làm tròn đúng 2 chữ số thập phân</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold">f"{n:05d}"</td>
                        <td class="py-1 px-2 code-font">n = 42</td>
                        <td class="py-1 px-2 code-font">00042</td>
                        <td class="py-1 px-2">Đệm số 0 phía trước cho đủ 5 chữ số</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold">f"{tien:,}"</td>
                        <td class="py-1 px-2 code-font">tien = 1500000</td>
                        <td class="py-1 px-2 code-font">1,500,000</td>
                        <td class="py-1 px-2">Tách dấu phẩy hàng nghìn tiền tệ</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """
            },
            {
                "num": "3",
                "title": "Lệnh nhập input() & Quy tắc Ép kiểu bắt buộc",
                "badge": "Nhập dữ liệu",
                "content": """
                <div class="p-2.5 bg-rose-50/80 rounded-xl border border-rose-300 text-[11px] space-y-1">
                  <div class="font-bold text-rose-900 flex items-center gap-1">
                    <span>⚠️</span> QUY TẮC BẤT DI BẤT DỊCH: Dữ liệu từ input() LUÔN LUÔN LÀ XÂU (str)!
                  </div>
                  <p class="text-slate-700 text-[10.5px]">
                    Kể cả khi người dùng gõ số <code>123</code>, máy vẫn hiểu là xâu <code>"123"</code>. Muốn tính toán số học, <strong>bắt buộc phải ép kiểu</strong>:
                  </p>
                  <div class="grid grid-cols-1 sm:grid-cols-3 gap-2 code-font text-[10.5px] pt-1">
                    <div class="p-1.5 bg-white rounded border border-rose-200">
                      n = int(input("Nhap so: "))<br>
                      <span class="text-slate-400"># Ép sang số nguyên (int)</span>
                    </div>
                    <div class="p-1.5 bg-white rounded border border-rose-200">
                      r = float(input("Ban kinh: "))<br>
                      <span class="text-slate-400"># Ép sang số thực (float)</span>
                    </div>
                    <div class="p-1.5 bg-white rounded border border-rose-200">
                      ten = input("Ho va ten: ")<br>
                      <span class="text-slate-400"># Giữ nguyên kiểu xâu (str)</span>
                    </div>
                  </div>
                </div>
                """
            },
            {
                "num": "4",
                "title": "Bảng Tra Cứu Nhập Dữ Liệu Thi Đấu & Bài Tập",
                "badge": "Thực chiến nhập xuất",
                "content": """
                <div class="overflow-x-auto">
                  <table class="w-full text-[11px] notebook-table border-collapse">
                    <thead>
                      <tr class="text-left text-slate-800">
                        <th class="py-1 px-2">Đề bài yêu cầu</th>
                        <th class="py-1 px-2">Dòng lệnh đọc tương ứng</th>
                        <th class="py-1 px-2">Giải thích</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-700">
                      <tr>
                        <td class="py-1 px-2 font-bold">1 số nguyên trên 1 dòng</td>
                        <td class="py-1 px-2 code-font text-emerald-800 font-bold">n = int(input())</td>
                        <td class="py-1 px-2">Đọc 1 số nguyên</td>
                      </tr>
                      <tr class="bg-blue-50/50">
                        <td class="py-1 px-2 font-bold text-blue-900">2 số trên CÙNG 1 DÒNG</td>
                        <td class="py-1 px-2 code-font text-blue-800 font-bold">a, b = map(int, input().split())</td>
                        <td class="py-1 px-2">Tách theo dấu cách rồi ép kiểu int</td>
                      </tr>
                      <tr class="bg-emerald-50/50">
                        <td class="py-1 px-2 font-bold text-emerald-900">Dãy số trên 1 dòng thành List</td>
                        <td class="py-1 px-2 code-font text-emerald-800 font-bold">arr = list(map(int, input().split()))</td>
                        <td class="py-1 px-2">Tạo mảng các số nguyên</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 font-bold">Chuỗi loại bỏ cách thừa</td>
                        <td class="py-1 px-2 code-font">s = input().strip()</td>
                        <td class="py-1 px-2">Cắt sạch khoảng trắng 2 đầu</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """
            }
        ]
    },

    # BÀI 04
    {
        "id": "04",
        "sgk": 19,
        "title": "Câu lệnh rẽ nhánh if",
        "category": "Cấu trúc điều khiển",
        "cat_color": "emerald",
        "tags": ["Toán tử so sánh", "and/or/not", "if-else", "if-elif-else", "Indentation"],
        "summary": "Biểu thức điều kiện & toán tử so sánh, logic and/or/not, 3 dạng câu lệnh if - elif - else, quy tắc thụt lề 4 spaces, bẫy nhầm = với ==.",
        "file": "bai-04-cau-lenh-re-nhanh-if.html",
        "cards": [
            {
                "num": "1",
                "title": "Toán tử so sánh & Phép toán Logic",
                "badge": "Điều kiện",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2 bg-white rounded-lg border border-slate-200">
                    <span class="font-bold text-slate-900">🔍 6 Toán tử so sánh (ra bool):</span>
                    <table class="w-full text-[10.5px] notebook-table mt-1">
                      <tr><td class="code-font font-bold text-rose-700">==</td><td>So sánh BẰNG (chú ý 2 dấu bằng)</td><td class="code-font">5 == 5 ➔ True</td></tr>
                      <tr><td class="code-font font-bold">!=</td><td>So sánh KHÁC NHAU</td><td class="code-font">5 != 3 ➔ True</td></tr>
                      <tr><td class="code-font font-bold">&gt; , &lt;</td><td>Lớn hơn, Nhỏ hơn</td><td class="code-font">7 &gt; 2 ➔ True</td></tr>
                      <tr><td class="code-font font-bold">&gt;= , &lt;=</td><td>Lớn hơn hoặc bằng, Nhỏ hơn hoặc bằng</td><td class="code-font">8 &gt;= 8 ➔ True</td></tr>
                    </table>
                  </div>
                  <div class="p-2 bg-blue-50/60 rounded-lg border border-blue-200">
                    <span class="font-bold text-blue-900">🧠 3 Phép toán logic:</span>
                    <table class="w-full text-[10.5px] notebook-table mt-1">
                      <tr><td class="code-font font-bold text-blue-800">and</td><td>Đúng khi <span class="font-bold underline">CẢ HAI</span> đều đúng</td><td class="code-font">(x > 0) and (x < 10)</td></tr>
                      <tr><td class="code-font font-bold text-blue-800">or</td><td>Đúng khi <span class="font-bold underline">ÍT NHẤT 1</span> điều kiện đúng</td><td class="code-font">(a == 0) or (b == 0)</td></tr>
                      <tr><td class="code-font font-bold text-blue-800">not</td><td>Phủ định (not True ➔ False)</td><td class="code-font">not (x &gt; 5)</td></tr>
                    </table>
                  </div>
                </div>
                """
            },
            {
                "num": "2",
                "title": "3 Dạng câu lệnh rẽ nhánh trong Python",
                "badge": "Cú pháp rẽ nhánh",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-3 gap-2 text-[11px]">
                  <div class="p-2 bg-slate-50 rounded-lg border border-slate-200 space-y-1">
                    <span class="font-bold text-slate-900">1. Dạng thiếu:</span>
                    <div class="code-font text-[10.5px] bg-white p-1 rounded border border-slate-300">
                      if &lt;điều_kiện&gt;:<br>
                      &nbsp;&nbsp;&nbsp;&nbsp;&lt;khối lệnh&gt;
                    </div>
                    <p class="text-[10px] text-slate-500">Chỉ thực hiện khi điều kiện True.</p>
                  </div>
                  <div class="p-2 bg-slate-50 rounded-lg border border-slate-200 space-y-1">
                    <span class="font-bold text-slate-900">2. Dạng đủ (if - else):</span>
                    <div class="code-font text-[10.5px] bg-white p-1 rounded border border-slate-300">
                      if &lt;điều_kiện&gt;:<br>
                      &nbsp;&nbsp;&nbsp;&nbsp;&lt;khối 1&gt;<br>
                      else:<br>
                      &nbsp;&nbsp;&nbsp;&nbsp;&lt;khối 2&gt;
                    </div>
                    <p class="text-[10px] text-slate-500">True làm khối 1, False làm khối 2.</p>
                  </div>
                  <div class="p-2 bg-emerald-50 rounded-lg border border-emerald-300 space-y-1">
                    <span class="font-bold text-emerald-950">3. Đa nhánh (if-elif-else):</span>
                    <div class="code-font text-[10.5px] bg-white p-1 rounded border border-emerald-300">
                      if &lt;đk 1&gt;:<br>
                      &nbsp;&nbsp;&nbsp;&nbsp;&lt;khối 1&gt;<br>
                      elif &lt;đk 2&gt;:<br>
                      &nbsp;&nbsp;&nbsp;&nbsp;&lt;khối 2&gt;<br>
                      else:<br>
                      &nbsp;&nbsp;&nbsp;&nbsp;&lt;khối mặc định&gt;
                    </div>
                  </div>
                </div>
                """
            },
            {
                "num": "3",
                "title": "Mẫu Code Xếp Loại Học Sinh & 3 Bẫy Lỗi Thường Gặp",
                "badge": "Code mẫu & Cảnh báo",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2 bg-slate-900 text-slate-100 rounded-lg space-y-1 code-font text-[10.5px]">
                    <div class="text-amber-400 font-bold"># Xếp loại học sinh theo ĐTB</div>
                    <div>dtb = float(input("Nhap diem: "))</div>
                    <div>if dtb >= 8.0:</div>
                    <div class="text-emerald-400 pl-4">print("Xep loai: Gioi")</div>
                    <div>elif dtb >= 6.5:</div>
                    <div class="text-emerald-400 pl-4">print("Xep loai: Kha")</div>
                    <div>elif dtb >= 5.0:</div>
                    <div class="text-emerald-400 pl-4">print("Xep loai: Trung binh")</div>
                    <div>else:</div>
                    <div class="text-emerald-400 pl-4">print("Xep loai: Chua dat")</div>
                  </div>
                  <div class="p-2 bg-rose-50 rounded-lg border border-rose-300 text-rose-950 space-y-1">
                    <span class="font-bold text-rose-700">⚠️ 3 Bẫy lỗi "chết người":</span>
                    <ul class="list-disc list-inside text-[10.5px] space-y-1">
                      <li><strong>Quên dấu hai chấm (:)</strong> ở cuối mỗi dòng mệnh đề <code>if</code>, <code>elif</code>, <code>else</code> ➔ Lỗi SyntaxError!</li>
                      <li><strong>Nhầm = với ==:</strong> Viết <code>if x = 5:</code> sẽ báo lỗi cú pháp ngay (phải là <code>if x == 5:</code>).</li>
                      <li><strong>Thụt lề không đều:</strong> Dòng 2 space, dòng 4 space trong cùng khối ➔ Báo lỗi IndentationError!</li>
                    </ul>
                  </div>
                </div>
                """
            }
        ]
    },

    # BÀI 05
    {
        "id": "05",
        "sgk": 20,
        "title": "Câu lệnh lặp for",
        "category": "Cấu trúc điều khiển",
        "cat_color": "emerald",
        "tags": ["range(n)", "range(start, stop)", "range(step)", "Tổng dồn", "Vừa gà vừa chó"],
        "summary": "Vòng lặp xác định for, 4 cấu hình hàm range() (1 tham số, 2 tham số, bước nhảy, đếm lùi), kỹ thuật biến tích lũy tổng/tích, bài toán dân gian.",
        "file": "bai-05-cau-lenh-lap-for.html",
        "cards": [
            {
                "num": "1",
                "title": "Bản chất vòng lặp for & Cú pháp chuẩn",
                "badge": "Vòng lặp xác định",
                "content": """
                <div class="p-2.5 bg-white rounded-xl border border-slate-200 text-[11px] space-y-1.5">
                  <div class="code-font bg-slate-900 text-emerald-400 p-2 rounded-lg text-[11px]">
                    for &lt;biến_chạy&gt; in &lt;vùng_lặp&gt;:<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&lt;khối lệnh lặp&gt;
                  </div>
                  <p class="text-slate-700 text-[10.5px]">Dùng khi <strong>biết trước số lần lặp</strong> hoặc muốn duyệt tuần tự qua từng phần tử của vùng dữ liệu (range, list, xâu).</p>
                </div>
                """
            },
            {
                "num": "2",
                "title": "Bảng 4 Cấu hình Hàm range() Cực Quan Trọng",
                "badge": "Tra cứu range()",
                "content": """
                <div class="overflow-x-auto">
                  <table class="w-full text-[11px] notebook-table border-collapse">
                    <thead>
                      <tr class="text-left text-slate-800">
                        <th class="py-1 px-2">Cú pháp range()</th>
                        <th class="py-1 px-2">Dãy số sinh ra</th>
                        <th class="py-1 px-2">Số lần lặp</th>
                        <th class="py-1 px-2">Ví dụ cụ thể</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-700">
                      <tr>
                        <td class="py-1 px-2 code-font font-bold text-blue-700">range(n)</td>
                        <td class="py-1 px-2">0, 1, 2, ..., n - 1 (bắt đầu từ 0)</td>
                        <td class="py-1 px-2 font-bold">n lần</td>
                        <td class="py-1 px-2 code-font">range(5) ➔ 0, 1, 2, 3, 4</td>
                      </tr>
                      <tr class="bg-emerald-50/50">
                        <td class="py-1 px-2 code-font font-bold text-emerald-800">range(start, stop)</td>
                        <td class="py-1 px-2">start, start+1, ..., <span class="font-bold underline text-rose-700">stop - 1</span></td>
                        <td class="py-1 px-2 font-bold">stop - start</td>
                        <td class="py-1 px-2 code-font">range(2, 6) ➔ 2, 3, 4, 5</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold">range(start, stop, step)</td>
                        <td class="py-1 px-2">start, start+step, ... (dừng trước stop)</td>
                        <td class="py-1 px-2">Tùy bước step</td>
                        <td class="py-1 px-2 code-font">range(1, 10, 2) ➔ 1, 3, 5, 7, 9</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold text-rose-700">range(start, stop, -step)</td>
                        <td class="py-1 px-2">Đếm lùi (start > stop, bước âm)</td>
                        <td class="py-1 px-2">Đếm lùi</td>
                        <td class="py-1 px-2 code-font text-rose-700">range(5, 0, -1) ➔ 5, 4, 3, 2, 1</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """
            },
            {
                "num": "3",
                "title": "Kỹ thuật Biến Tích Lũy & Giải Bài Toán Cổ Dân Gian",
                "badge": "Thuật toán mẫu",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2 bg-slate-50 rounded-lg border border-slate-200 space-y-1">
                    <span class="font-bold text-slate-900">➕ Tính tổng dồn S = 1 + 2 + ... + n:</span>
                    <div class="code-font text-[10.5px] bg-white p-1.5 rounded border border-slate-300">
                      n = int(input("Nhap n: "))<br>
                      tong = 0<br>
                      for i in range(1, n + 1):  <span class="text-slate-400"># Chú ý n + 1</span><br>
                      &nbsp;&nbsp;&nbsp;&nbsp;tong += i<br>
                      print("Tong S =", tong)
                    </div>
                  </div>
                  <div class="p-2 bg-emerald-50 rounded-lg border border-emerald-300 space-y-1">
                    <span class="font-bold text-emerald-950">🐔 Vừa gà vừa chó (36 con, 100 chân):</span>
                    <div class="code-font text-[10.5px] bg-white p-1.5 rounded border border-emerald-300">
                      for ga in range(1, 36):<br>
                      &nbsp;&nbsp;&nbsp;&nbsp;cho = 36 - ga<br>
                      &nbsp;&nbsp;&nbsp;&nbsp;if ga * 2 + cho * 4 == 100:<br>
                      &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print(f"Ga: {ga}, Cho: {cho}")
                    </div>
                  </div>
                </div>
                """
            }
        ]
    },

    # BÀI 06
    {
        "id": "06",
        "sgk": 21,
        "title": "Câu lệnh lặp while",
        "category": "Cấu trúc điều khiển",
        "cat_color": "emerald",
        "tags": ["Vòng lặp vô định", "break", "continue", "UCLN Euclid", "Lặp vô tận"],
        "summary": "Vòng lặp vô định while, điều kiện lặp, lệnh ngắt break và chuyển tiếp continue, thuật toán Euclid tìm UCLN, bẫy lặp vô tận và ngắt Ctrl+C.",
        "file": "bai-06-cau-lenh-lap-while.html",
        "cards": [
            {
                "num": "1",
                "title": "Cú pháp while & Cơ chế hoạt động",
                "badge": "Lặp vô định",
                "content": """
                <div class="p-2.5 bg-white rounded-xl border border-slate-200 text-[11px] space-y-1.5">
                  <div class="code-font bg-slate-900 text-emerald-400 p-2 rounded-lg text-[11px]">
                    while &lt;điều_kiện&gt;:<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&lt;khối lệnh lặp&gt;
                  </div>
                  <p class="text-slate-700 text-[10.5px]">Dùng khi <strong>chưa xác định trước số lần lặp</strong>. Kiểm tra điều kiện trước mỗi vòng lặp: nếu <code>True</code> thì chạy khối lệnh; khi thành <code>False</code> thì dừng lặp.</p>
                </div>
                """
            },
            {
                "num": "2",
                "title": "Bộ đôi điều khiển: break vs continue",
                "badge": "Ngắt & Bỏ qua",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2.5 bg-rose-50 rounded-xl border border-rose-300 space-y-1">
                    <span class="font-bold text-rose-900">🛑 Lệnh break:</span>
                    <p class="text-slate-700 text-[10.5px]"><strong>Bẻ gãy và thoát lập tức</strong> khỏi vòng lặp gần nhất, bỏ qua mọi lần lặp còn lại.</p>
                    <div class="code-font text-[10.5px] bg-white p-1 rounded border border-rose-200">
                      while True:<br>
                      &nbsp;&nbsp;&nbsp;&nbsp;x = int(input())<br>
                      &nbsp;&nbsp;&nbsp;&nbsp;if x == 0: break  # Thoát khi gặp 0
                    </div>
                  </div>
                  <div class="p-2.5 bg-blue-50 rounded-xl border border-blue-300 space-y-1">
                    <span class="font-bold text-blue-900">⏭️ Lệnh continue:</span>
                    <p class="text-slate-700 text-[10.5px]"><strong>Bỏ qua phần còn lại</strong> của lần lặp hiện tại, chuyển ngay sang lần lặp kế tiếp.</p>
                    <div class="code-font text-[10.5px] bg-white p-1 rounded border border-blue-200">
                      for i in range(10):<br>
                      &nbsp;&nbsp;&nbsp;&nbsp;if i % 2 == 0: continue  # Bỏ qua chẵn<br>
                      &nbsp;&nbsp;&nbsp;&nbsp;print(i)  # Chỉ in số lẻ
                    </div>
                  </div>
                </div>
                """
            },
            {
                "num": "3",
                "title": "Thuật toán Euclid Tìm UCLN & Cạm Bẫy Vòng Lặp Vô Tận",
                "badge": "Thuật toán & Cảnh báo",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2 bg-emerald-50 rounded-lg border border-emerald-300 space-y-1">
                    <span class="font-bold text-emerald-950">🏆 Thuật toán Euclid tìm UCLN cực ngắn:</span>
                    <div class="code-font text-[10.5px] bg-white p-1.5 rounded border border-emerald-300">
                      a, b = map(int, input().split())<br>
                      while b != 0:<br>
                      &nbsp;&nbsp;&nbsp;&nbsp;a, b = b, a % b<br>
                      print("UCLN la:", a)
                    </div>
                  </div>
                  <div class="p-2 bg-amber-50 rounded-lg border border-amber-300 space-y-1">
                    <span class="font-bold text-amber-950">⚠️ Bẫy lặp vô tận (Infinite Loop):</span>
                    <p class="text-slate-700 text-[10.5px]">Xảy ra khi điều kiện lặp luôn luôn True (quên câu lệnh tăng/giảm biến lặp)!<br>
                    👉 <strong>Cách ngắt khẩn cấp:</strong> Bấm tổ hợp phím <kbd class="bg-white px-1 border rounded font-bold">Ctrl + C</kbd> trên bàn phím để dừng chương trình đang treo.</p>
                  </div>
                </div>
                """
            }
        ]
    },

    # BÀI 07
    {
        "id": "07",
        "sgk": 22,
        "title": "Kiểu dữ liệu danh sách (List)",
        "category": "Cấu trúc dữ liệu",
        "cat_color": "amber",
        "tags": ["List Indexing", "Chỉ số âm", "Mutable", "len()", "Slicing", "Duyệt for"],
        "summary": "Khái niệm List, chỉ số âm/dương, tính khả biến (Mutable), toán tử in và hàm len(), kỹ thuật cắt lát Slicing a[start:stop], 2 cách duyệt for.",
        "file": "bai-07-kieu-du-lieu-danh-sach.html",
        "cards": [
            {
                "num": "1",
                "title": "Khái niệm List, Đánh chỉ số & Tính Khả Biến (Mutable)",
                "badge": "Bản chất Danh sách",
                "content": """
                <div class="p-2.5 bg-white rounded-xl border border-slate-200 text-[11px] space-y-1.5">
                  <p><strong>Danh sách (List):</strong> Tập hợp các phần tử có thứ tự, đặt trong cặp ngoặc vuông <code class="code-font">[ ]</code>, phân tách bởi dấu phẩy. Có thể chứa nhiều kiểu dữ liệu khác nhau.</p>
                  <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[10.5px] pt-1">
                    <div class="p-2 bg-slate-50 rounded border border-slate-200">
                      <span class="font-bold text-slate-900">🔢 2 Chiều đánh chỉ số (Indexing):</span>
                      <ul class="list-disc list-inside space-y-0.5 mt-0.5 text-slate-700">
                        <li><strong>Chiều thuận (trái ➔ phải):</strong> từ <code class="code-font font-bold">0</code> đến <code class="code-font font-bold">len - 1</code>.</li>
                        <li><strong>Chiều nghịch (phải ➔ trái):</strong> từ <code class="code-font font-bold text-rose-700">-1</code> (phần tử cuối) đến <code class="code-font">-len</code>.</li>
                      </ul>
                    </div>
                    <div class="p-2 bg-emerald-50 rounded border border-emerald-300">
                      <span class="font-bold text-emerald-950">✏️ Tính khả biến (Mutable):</span>
                      <p class="text-slate-700 mt-0.5">Danh sách cho phép sửa đổi nội dung trực tiếp qua chỉ số: <code class="code-font font-bold text-emerald-800">a[0] = 99</code> cập nhật phần tử đầu tiên!</p>
                    </div>
                  </div>
                </div>
                """
            },
            {
                "num": "2",
                "title": "Kỹ thuật Cắt lát danh sách (Slicing) & Đảo ngược",
                "badge": "Slicing",
                "content": """
                <div class="overflow-x-auto">
                  <table class="w-full text-[11px] notebook-table border-collapse">
                    <thead>
                      <tr class="text-left text-slate-800">
                        <th class="py-1 px-2">Cú pháp cắt lát</th>
                        <th class="py-1 px-2">Ý nghĩa</th>
                        <th class="py-1 px-2">Ví dụ với a = [10, 20, 30, 40, 50]</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-700">
                      <tr>
                        <td class="py-1 px-2 code-font font-bold text-blue-700">a[start:stop]</td>
                        <td class="py-1 px-2">Lấy từ chỉ số start đến stop - 1</td>
                        <td class="py-1 px-2 code-font">a[1:4] ➔ [20, 30, 40]</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold">a[:k]  |  a[-k:]</td>
                        <td class="py-1 px-2">Lấy k phần tử đầu | Lấy k phần tử cuối</td>
                        <td class="py-1 px-2 code-font">a[:2] ➔ [10, 20] | a[-2:] ➔ [40, 50]</td>
                      </tr>
                      <tr class="bg-emerald-50/50">
                        <td class="py-1 px-2 code-font font-bold text-emerald-800">a[::-1]</td>
                        <td class="py-1 px-2 font-bold text-emerald-900">Tạo danh sách mới đảo ngược thứ tự</td>
                        <td class="py-1 px-2 code-font font-bold text-emerald-800">a[::-1] ➔ [50, 40, 30, 20, 10]</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """
            },
            {
                "num": "3",
                "title": "2 Cách duyệt List & Bẫy lỗi IndexError",
                "badge": "Duyệt vòng lặp",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2 bg-slate-50 rounded-lg border border-slate-200 space-y-1">
                    <span class="font-bold text-slate-900">Cách 1: Duyệt theo phần tử (khi chỉ đọc):</span>
                    <div class="code-font text-[10.5px] bg-white p-1 rounded border border-slate-300">
                      for x in a:<br>
                      &nbsp;&nbsp;&nbsp;&nbsp;print(x, end=' ')
                    </div>
                  </div>
                  <div class="p-2 bg-slate-50 rounded-lg border border-slate-200 space-y-1">
                    <span class="font-bold text-slate-900">Cách 2: Duyệt theo chỉ số (khi cần sửa):</span>
                    <div class="code-font text-[10.5px] bg-white p-1 rounded border border-slate-300">
                      for i in range(len(a)):<br>
                      &nbsp;&nbsp;&nbsp;&nbsp;a[i] = a[i] * 2  # Nhân đôi
                    </div>
                  </div>
                </div>
                <div class="text-[10.5px] bg-rose-50 border border-rose-300 p-2 rounded-lg text-rose-950 mt-2">
                  ⚠️ <strong>Bẫy IndexError: list index out of range:</strong> Xảy ra khi truy cập chỉ số <code>i >= len(a)</code>. Hãy nhớ danh sách có $N$ phần tử thì chỉ số chỉ chạy từ $0$ đến $N - 1$!
                </div>
                """
            }
        ]
    },

    # BÀI 08
    {
        "id": "08",
        "sgk": 23,
        "title": "Các lệnh làm việc với dữ liệu danh sách",
        "category": "Cấu trúc dữ liệu",
        "cat_color": "amber",
        "tags": ["append()", "insert()", "pop()", "remove()", "del", "sort()", "sum/min/max"],
        "summary": "Bảng 11 phương thức List: append, insert, pop, remove, del, clear, count, reverse, sort, sum, min/max, phân biệt xóa theo vị trí vs theo giá trị.",
        "file": "bai-08-mot-so-lenh-lam-viec-voi-du-lieu-danh-sach.html",
        "cards": [
            {
                "num": "1",
                "title": "Bảng Tra Cứu 11 Phương Thức & Lệnh Thao Tác List",
                "badge": "Phương thức List",
                "content": """
                <div class="overflow-x-auto">
                  <table class="w-full text-[11px] notebook-table border-collapse">
                    <thead>
                      <tr class="text-left text-slate-800">
                        <th class="py-1 px-2">Phương thức</th>
                        <th class="py-1 px-2">Cú pháp mẫu</th>
                        <th class="py-1 px-2">Chức năng</th>
                        <th class="py-1 px-2">Ví dụ kết quả</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-700">
                      <tr class="bg-emerald-50/40">
                        <td class="py-1 px-2 code-font font-bold text-emerald-800">append()</td>
                        <td class="py-1 px-2 code-font">a.append(x)</td>
                        <td class="py-1 px-2 font-semibold">Thêm x vào CUỐI danh sách</td>
                        <td class="py-1 px-2 code-font">[1, 2].append(3) ➔ [1, 2, 3]</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold">insert()</td>
                        <td class="py-1 px-2 code-font">a.insert(i, x)</td>
                        <td class="py-1 px-2">Chèn x vào vị trí chỉ số i</td>
                        <td class="py-1 px-2 code-font">[1, 3].insert(1, 2) ➔ [1, 2, 3]</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold text-rose-700">pop()</td>
                        <td class="py-1 px-2 code-font">a.pop([i])</td>
                        <td class="py-1 px-2">Lấy ra và xóa tại i (mặc định xóa cuối)</td>
                        <td class="py-1 px-2 code-font">[1, 2].pop() ➔ lấy 2, còn [1]</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold text-rose-700">remove()</td>
                        <td class="py-1 px-2 code-font">a.remove(x)</td>
                        <td class="py-1 px-2">Xóa phần tử ĐẦU TIÊN có giá trị x</td>
                        <td class="py-1 px-2 code-font">[1, 2, 1].remove(1) ➔ [2, 1]</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold text-rose-700">del</td>
                        <td class="py-1 px-2 code-font">del a[i]</td>
                        <td class="py-1 px-2">Lệnh xóa phần tử tại vị trí chỉ số i</td>
                        <td class="py-1 px-2 code-font">del a[0] ➔ Xóa phần tử đầu</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold">clear()</td>
                        <td class="py-1 px-2 code-font">a.clear()</td>
                        <td class="py-1 px-2">Xóa sạch toàn bộ phần tử trong List</td>
                        <td class="py-1 px-2 code-font">[1, 2, 3].clear() ➔ [ ]</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold">count()</td>
                        <td class="py-1 px-2 code-font">a.count(x)</td>
                        <td class="py-1 px-2">Đếm số lần xuất hiện của giá trị x</td>
                        <td class="py-1 px-2 code-font">[1, 2, 1, 1].count(1) ➔ 3</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold">reverse()</td>
                        <td class="py-1 px-2 code-font">a.reverse()</td>
                        <td class="py-1 px-2">Đảo ngược thứ tự trực tiếp tại chỗ</td>
                        <td class="py-1 px-2 code-font">[1, 2, 3].reverse() ➔ [3, 2, 1]</td>
                      </tr>
                      <tr class="bg-blue-50/40">
                        <td class="py-1 px-2 code-font font-bold text-blue-800">sort()</td>
                        <td class="py-1 px-2 code-font">a.sort()</td>
                        <td class="py-1 px-2">Sắp xếp tăng dần trực tiếp trong List</td>
                        <td class="py-1 px-2 code-font">[3, 1, 2].sort() ➔ [1, 2, 3]</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold">sum()</td>
                        <td class="py-1 px-2 code-font">sum(a)</td>
                        <td class="py-1 px-2">Tính tổng các phần tử số</td>
                        <td class="py-1 px-2 code-font">sum([1, 2, 3]) ➔ 6</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold">min(), max()</td>
                        <td class="py-1 px-2 code-font">min(a), max(a)</td>
                        <td class="py-1 px-2">Tìm giá trị nhỏ nhất / lớn nhất</td>
                        <td class="py-1 px-2 code-font">min([5, 2]) ➔ 2; max ➔ 5</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """
            },
            {
                "num": "2",
                "title": "Phân biệt then chốt & Bẫy lỗi ValueError khi xóa",
                "badge": "Mẹo & Cảnh báo",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2 bg-slate-50 rounded-lg border border-slate-200">
                    <span class="font-bold text-slate-900">⚖️ Phân biệt Xóa vị trí vs Xóa giá trị:</span>
                    <ul class="list-disc list-inside space-y-0.5 mt-1 text-slate-700 text-[10.5px]">
                      <li>Xóa theo <strong>VỊ TRÍ (Index)</strong>: dùng <code class="code-font font-bold">del a[i]</code> hoặc <code class="code-font font-bold">a.pop(i)</code>.</li>
                      <li>Xóa theo <strong>GIÁ TRỊ (Value)</strong>: dùng <code class="code-font font-bold">a.remove(x)</code>.</li>
                    </ul>
                  </div>
                  <div class="p-2 bg-rose-50 rounded-lg border border-rose-300 text-rose-950">
                    <span class="font-bold text-rose-800">⚠️ Bẫy ValueError với remove():</span>
                    <p class="text-[10.5px] mt-0.5">Nếu phần tử <code>x</code> không có trong danh sách, <code class="code-font">a.remove(x)</code> sẽ gây lỗi sập chương trình!<br>
                    👉 <strong>Giải pháp an toàn:</strong> luôn kiểm tra <code class="code-font font-bold text-emerald-800">if x in a: a.remove(x)</code>.</p>
                  </div>
                </div>
                """
            }
        ]
    },

    # BÀI 09
    {
        "id": "09",
        "sgk": 24,
        "title": "Xâu kí tự (String)",
        "category": "Cấu trúc dữ liệu",
        "cat_color": "amber",
        "tags": ["Immutable", "Nối xâu +", "Nhân bản *", "Cắt lát", "ord() / chr()"],
        "summary": "Khái niệm xâu kí tự, ĐẶC TÍNH BẤT BIẾN (IMMUTABLE), toán tử ghép nối và nhân bản xâu, cắt lát xâu, đảo xâu s[::-1], hàm mã hóa ord() & chr().",
        "file": "bai-09-xau-ki-tu.html",
        "cards": [
            {
                "num": "1",
                "title": "Khái niệm Xâu & ĐẶC TÍNH BẤT BIẾN (IMMUTABLE)",
                "badge": "Bản chất Xâu",
                "content": """
                <div class="p-2.5 bg-rose-50/80 rounded-xl border-2 border-rose-400 text-[11px] space-y-1">
                  <div class="font-bold text-rose-900 flex items-center gap-1">
                    <span>🛑</span> ĐẶC TÍNH SỐNG CÒN: XÂU KÍ TỰ TRONG PYTHON LÀ ĐỐI TƯỢNG BẤT BIẾN!
                  </div>
                  <p class="text-slate-700 text-[10.5px]">
                    <strong>TUYỆT ĐỐI KHÔNG THỂ THAY ĐỔI</strong> trực tiếp từng kí tự trong xâu! Câu lệnh <code class="code-font font-bold text-rose-700">s[0] = 'A'</code> sẽ gây lỗi <span class="font-bold text-rose-700">TypeError: 'str' object does not support item assignment</span>!
                  </p>
                  <p class="text-slate-700 text-[10.5px]">
                    👉 Muốn sửa đổi xâu, bắt buộc phải <strong>tạo ra một xâu mới</strong> (bằng cắt lát ghép nối hoặc hàm replace).
                  </p>
                </div>
                """
            },
            {
                "num": "2",
                "title": "Các phép toán trên xâu & Cắt lát (Slicing)",
                "badge": "Toán tử xâu",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2 bg-white rounded-lg border border-slate-200">
                    <span class="font-bold text-slate-900">🔗 3 Toán tử trên xâu:</span>
                    <table class="w-full text-[10.5px] notebook-table mt-1">
                      <tr><td class="font-bold code-font">+</td><td>Nối 2 xâu thành 1</td><td class="code-font">'Tin' + 'hoc' ➔ 'Tinhoc'</td></tr>
                      <tr><td class="font-bold code-font">*</td><td>Nhân bản xâu n lần</td><td class="code-font">'Hi!' * 3 ➔ 'Hi!Hi!Hi!'</td></tr>
                      <tr><td class="font-bold code-font">in</td><td>Kiểm tra xâu con</td><td class="code-font">'an' in 'Ha Noi' ➔ True</td></tr>
                    </table>
                  </div>
                  <div class="p-2 bg-emerald-50/60 rounded-lg border border-emerald-300">
                    <span class="font-bold text-emerald-950">✂️ Cắt lát xâu & Đảo ngược:</span>
                    <div class="code-font text-[10.5px] bg-white p-1.5 rounded border border-emerald-200 space-y-0.5">
                      <div>s = "Python"</div>
                      <div>s[0:2] <span class="text-slate-400">➔ 'Py' (từ chỉ số 0 đến 1)</span></div>
                      <div>s[-3:] <span class="text-slate-400">➔ 'hon' (3 kí tự cuối)</span></div>
                      <div class="text-emerald-800 font-bold">s[::-1] <span class="text-slate-400">➔ 'nohtyP' (Đảo ngược xâu siêu nhanh!)</span></div>
                    </div>
                  </div>
                </div>
                """
            },
            {
                "num": "3",
                "title": "Bộ đôi mã hóa kí tự: ord() và chr()",
                "badge": "Mã hóa ASCII",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2 bg-slate-50 rounded-lg border border-slate-200 space-y-1">
                    <span class="font-bold text-slate-900">Hàm ord(c) ➔ Lấy mã số:</span>
                    <p class="text-slate-600 text-[10.5px]">Trả về mã Unicode/ASCII của kí tự c.</p>
                    <div class="code-font text-[10.5px] bg-white p-1 rounded border">
                      ord('A') ➔ 65<br>
                      ord('a') ➔ 97<br>
                      ord('0') ➔ 48
                    </div>
                  </div>
                  <div class="p-2 bg-slate-50 rounded-lg border border-slate-200 space-y-1">
                    <span class="font-bold text-slate-900">Hàm chr(code) ➔ Lấy kí tự:</span>
                    <p class="text-slate-600 text-[10.5px]">Trả về kí tự tương ứng với mã số code.</p>
                    <div class="code-font text-[10.5px] bg-white p-1 rounded border">
                      chr(65) ➔ 'A'<br>
                      chr(97) ➔ 'a'<br>
                      chr(ord('A') + 1) ➔ 'B'
                    </div>
                  </div>
                </div>
                """
            }
        ]
    },

    # BÀI 10
    {
        "id": "10",
        "sgk": 25,
        "title": "Các lệnh làm việc với xâu kí tự",
        "category": "Cấu trúc dữ liệu",
        "cat_color": "amber",
        "tags": ["split()", "join()", "find()", "replace()", "isdigit()", "strip()", "Tách họ tên"],
        "summary": "Bảng phương thức xâu: split tách từ, join ghép chuỗi, find tìm kiếm, replace thay thế, isdigit kiểm tra số, lower/upper, strip xóa khoảng trắng.",
        "file": "bai-10-mot-so-lenh-lam-viec-voi-xau-ki-tu.html",
        "cards": [
            {
                "num": "1",
                "title": "Bảng Tra Cứu Các Phương Thức Xử Lý Xâu Kinh Điển",
                "badge": "Phương thức Xâu",
                "content": """
                <div class="overflow-x-auto">
                  <table class="w-full text-[11px] notebook-table border-collapse">
                    <thead>
                      <tr class="text-left text-slate-800">
                        <th class="py-1 px-2">Phương thức</th>
                        <th class="py-1 px-2">Cú pháp mẫu</th>
                        <th class="py-1 px-2">Công dụng chức năng</th>
                        <th class="py-1 px-2">Ví dụ kết quả</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-700">
                      <tr class="bg-emerald-50/40">
                        <td class="py-1 px-2 code-font font-bold text-emerald-800">split()</td>
                        <td class="py-1 px-2 code-font">s.split(sep)</td>
                        <td class="py-1 px-2 font-semibold">Tách xâu thành List các từ (tự lọc dấu cách thừa)</td>
                        <td class="py-1 px-2 code-font">'a b c'.split() ➔ ['a', 'b', 'c']</td>
                      </tr>
                      <tr class="bg-blue-50/40">
                        <td class="py-1 px-2 code-font font-bold text-blue-800">join()</td>
                        <td class="py-1 px-2 code-font">sep.join(ds)</td>
                        <td class="py-1 px-2">Ghép nối danh sách các từ thành một xâu</td>
                        <td class="py-1 px-2 code-font">'-'.join(['A', 'B']) ➔ 'A-B'</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold">find()</td>
                        <td class="py-1 px-2 code-font">s.find(sub)</td>
                        <td class="py-1 px-2">Tìm vị trí đầu tiên của sub (trả về -1 nếu không có)</td>
                        <td class="py-1 px-2 code-font">'Python'.find('th') ➔ 2</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold">count()</td>
                        <td class="py-1 px-2 code-font">s.count(sub)</td>
                        <td class="py-1 px-2">Đếm số lần xuất hiện của xâu con sub</td>
                        <td class="py-1 px-2 code-font">'banana'.count('an') ➔ 2</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold">replace()</td>
                        <td class="py-1 px-2 code-font">s.replace(old, new)</td>
                        <td class="py-1 px-2">Thay thế mọi xâu old bằng new</td>
                        <td class="py-1 px-2 code-font">'2025'.replace('5', '6') ➔ '2026'</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold">strip()</td>
                        <td class="py-1 px-2 code-font">s.strip()</td>
                        <td class="py-1 px-2">Cắt bỏ khoảng trắng thừa ở hai đầu xâu</td>
                        <td class="py-1 px-2 code-font">'  Hello  '.strip() ➔ 'Hello'</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """
            },
            {
                "num": "2",
                "title": "Bảng Kiểm Tra Kí Tự & Ứng Dụng Tách Họ Tên",
                "badge": "Thực chiến xử lý xâu",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2 bg-white rounded-lg border border-slate-200">
                    <span class="font-bold text-slate-900">🔍 Kiểm tra tính chất xâu (Trả về bool):</span>
                    <table class="w-full text-[10.5px] notebook-table mt-1">
                      <tr><td class="font-bold code-font">s.isdigit()</td><td>Chỉ gồm các chữ số (0-9)</td><td class="code-font">'123'.isdigit() ➔ True</td></tr>
                      <tr><td class="font-bold code-font">s.isalpha()</td><td>Chỉ gồm các chữ cái</td><td class="code-font">'Py'.isalpha() ➔ True</td></tr>
                      <tr><td class="font-bold code-font">s.lower()</td><td>Chuyển thành chữ thường</td><td class="code-font">'ABC'.lower() ➔ 'abc'</td></tr>
                      <tr><td class="font-bold code-font">s.upper()</td><td>Chuyển thành chữ in hoa</td><td class="code-font">'abc'.upper() ➔ 'ABC'</td></tr>
                    </table>
                  </div>
                  <div class="p-2 bg-emerald-50 rounded-lg border border-emerald-300 space-y-1">
                    <span class="font-bold text-emerald-950">👤 Thuật toán Tách Họ & Tên cực chuẩn:</span>
                    <div class="code-font text-[10.5px] bg-white p-1.5 rounded border border-emerald-300">
                      ho_ten = "Nguyen Van An"<br>
                      tu = ho_ten.split()<br>
                      ho = tu[0]       <span class="text-slate-400"># 'Nguyen'</span><br>
                      ten = tu[-1]     <span class="text-slate-400"># 'An'</span><br>
                      dem = " ".join(tu[1:-1])  <span class="text-slate-400"># 'Van'</span>
                    </div>
                  </div>
                </div>
                """
            }
        ]
    },

    # BÀI 11
    {
        "id": "11",
        "sgk": 26,
        "title": "Hàm trong Python",
        "category": "Hàm & Module hóa",
        "cat_color": "purple",
        "tags": ["def", "return", "Hàm void", "None", "Tái sử dụng", "Module"],
        "summary": "Khái niệm hàm & module hóa, cú pháp def, câu lệnh return kết thúc ngay, hàm void trả về None, phân biệt xuất kết quả print() vs trả về return.",
        "file": "bai-11-ham-trong-python.html",
        "cards": [
            {
                "num": "1",
                "title": "Cú pháp định nghĩa hàm def & Bản chất return",
                "badge": "Định nghĩa hàm",
                "content": """
                <div class="p-2.5 bg-white rounded-xl border border-slate-200 text-[11px] space-y-1.5">
                  <div class="code-font bg-slate-900 text-emerald-400 p-2 rounded-lg text-[11px]">
                    def &lt;tên_hàm&gt;(&lt;danh_sách_tham_số&gt;):<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&lt;khối lệnh của hàm&gt;<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;return &lt;giá_trị_trả_về&gt;
                  </div>
                  <ul class="list-disc list-inside text-slate-700 text-[10.5px] space-y-0.5">
                    <li>Dùng từ khóa <code class="code-font font-bold text-blue-700">def</code> để bắt đầu khai báo hàm.</li>
                    <li>Lệnh <code class="code-font font-bold text-rose-700">return</code>: Trả kết quả về nơi gọi và <strong>KẾT THÚC HÀM NGAY LẬP TỨC</strong>.</li>
                    <li>Nếu hàm không có return (hoặc chỉ ghi return), hàm sẽ ngầm trả về giá trị đặc biệt <code class="code-font font-bold text-slate-600">None</code>.</li>
                  </ul>
                </div>
                """
            },
            {
                "num": "2",
                "title": "So sánh then chốt: print() trong hàm vs return",
                "badge": "Phân biệt cốt lõi",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2.5 bg-slate-50 rounded-xl border border-slate-300 space-y-1">
                    <span class="font-bold text-slate-900">📺 Hàm in trực tiếp (print):</span>
                    <p class="text-slate-600 text-[10.5px]">Chỉ hiển thị kết quả lên màn hình, không thể dùng kết quả đó để tính toán tiếp.</p>
                    <div class="code-font text-[10.5px] bg-white p-1 rounded border">
                      def tinh_tong(a, b):<br>
                      &nbsp;&nbsp;&nbsp;&nbsp;print(a + b)  # Chỉ in, trả về None!
                    </div>
                  </div>
                  <div class="p-2.5 bg-emerald-50 rounded-xl border border-emerald-300 space-y-1">
                    <span class="font-bold text-emerald-950">💎 Hàm trả về giá trị (return - CHUẨN):</span>
                    <p class="text-slate-700 text-[10.5px]">Đưa kết quả ra ngoài, có thể gán vào biến hoặc lồng vào biểu thức tính toán khác!</p>
                    <div class="code-font text-[10.5px] bg-white p-1 rounded border text-emerald-800 font-bold">
                      def tinh_tong(a, b):<br>
                      &nbsp;&nbsp;&nbsp;&nbsp;return a + b<br>
                      x = tinh_tong(3, 5) * 2  # x = 16!
                    </div>
                  </div>
                </div>
                """
            }
        ]
    },

    # BÀI 12
    {
        "id": "12",
        "sgk": 27,
        "title": "Tham số của hàm",
        "category": "Hàm & Module hóa",
        "cat_color": "purple",
        "tags": ["Parameter", "Argument", "Default value", "Keyword args", "Hàm nguyên tố"],
        "summary": "Phân biệt Tham số (Parameter) vs Đối số (Argument), tham số mặc định (default values) đặt ở cuối, gọi hàm theo tên đối số (keyword args).",
        "file": "bai-12-tham-so-cua-ham.html",
        "cards": [
            {
                "num": "1",
                "title": "Phân biệt Tham số (Parameter) vs Đối số (Argument)",
                "badge": "Khái niệm",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2 bg-slate-50 rounded-lg border border-slate-200">
                    <span class="font-bold text-slate-900">📌 Tham số (Parameter):</span>
                    <p class="text-slate-600 text-[10.5px] mt-0.5">Là các tên biến được khai báo ở phần định nghĩa hàm.</p>
                    <div class="code-font text-[10.5px] bg-white p-1 rounded border mt-1">
                      def tinh_dien_tich(<span class="text-blue-700 font-bold">dai, rong</span>): ...
                    </div>
                  </div>
                  <div class="p-2 bg-slate-50 rounded-lg border border-slate-200">
                    <span class="font-bold text-slate-900">🎯 Đối số (Argument):</span>
                    <p class="text-slate-600 text-[10.5px] mt-0.5">Là các giá trị thực tế truyền vào khi gọi hàm thực thi.</p>
                    <div class="code-font text-[10.5px] bg-white p-1 rounded border mt-1">
                      s = tinh_dien_tich(<span class="text-emerald-700 font-bold">10, 5</span>)
                    </div>
                  </div>
                </div>
                """
            },
            {
                "num": "2",
                "title": "Tham số Mặc Định & Quy Tắc Sống Còn",
                "badge": "Tham số mặc định",
                "content": """
                <div class="p-2.5 bg-white rounded-xl border border-slate-200 text-[11px] space-y-1.5">
                  <p><strong>Tham số có giá trị mặc định:</strong> Giúp hàm có thể được gọi với ít đối số hơn.</p>
                  <div class="code-font text-[10.5px] bg-slate-900 text-emerald-400 p-2 rounded-lg">
                    def chao(ten, loi_chao="Xin chao"):<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;print(f"{loi_chao}, {ten}!")<br><br>
                    chao("Nam")            <span class="text-slate-400"># In: Xin chao, Nam!</span><br>
                    chao("Nam", "Hello")   <span class="text-slate-400"># In: Hello, Nam!</span>
                  </div>
                  <div class="text-[10.5px] bg-rose-50 border border-rose-300 p-2 rounded text-rose-950 font-semibold">
                    ⚠️ QUY TẮC BẮT BUỘC: Tham số có giá trị mặc định PHẢI ĐẶT SAU CÙNG!<br>
                    Viết <code>def f(x=1, y):</code> sẽ lập tức báo lỗi <code>SyntaxError: non-default argument follows default argument</code>!
                  </div>
                </div>
                """
            }
        ]
    },

    # BÀI 13
    {
        "id": "13",
        "sgk": 28,
        "title": "Phạm vi của biến",
        "category": "Hàm & Module hóa",
        "cat_color": "purple",
        "tags": ["Local variable", "Global variable", "global keyword", "Che khuất biến"],
        "summary": "Biến cục bộ (local) vs biến toàn cục (global), che khuất biến, từ khóa global khi muốn gán lại biến toàn cục bên trong hàm, lỗi UnboundLocalError.",
        "file": "bai-13-pham-vi-cua-bien.html",
        "cards": [
            {
                "num": "1",
                "title": "Biến Cục Bộ (Local) vs Biến Toàn Cục (Global)",
                "badge": "Phạm vi biến",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2.5 bg-slate-50 rounded-xl border border-slate-200 space-y-1">
                    <span class="font-bold text-slate-900">🏠 Biến cục bộ (Local):</span>
                    <ul class="list-disc list-inside text-slate-600 text-[10.5px] space-y-0.5">
                      <li>Khai báo <strong>bên trong hàm</strong>.</li>
                      <li>Chỉ sống và dùng được bên trong hàm đó.</li>
                      <li>Hàm kết thúc ➔ Biến tự hủy khỏi bộ nhớ.</li>
                    </ul>
                  </div>
                  <div class="p-2.5 bg-blue-50 rounded-xl border border-blue-200 space-y-1">
                    <span class="font-bold text-blue-900">🌍 Biến toàn cục (Global):</span>
                    <ul class="list-disc list-inside text-slate-700 text-[10.5px] space-y-0.5">
                      <li>Khai báo <strong>bên ngoài mọi hàm</strong>.</li>
                      <li>Có thể đọc được ở bất kỳ đâu trong chương trình.</li>
                      <li>Tồn tại suốt vòng đời của chương trình.</li>
                    </ul>
                  </div>
                </div>
                """
            },
            {
                "num": "2",
                "title": "Khi nào bắt buộc dùng từ khóa global?",
                "badge": "Từ khóa global",
                "content": """
                <div class="p-2.5 bg-amber-50 rounded-xl border border-amber-300 text-[11px] space-y-1.5">
                  <p class="font-bold text-amber-950">⚡ Muốn THAY ĐỔI / GÁN LẠI biến toàn cục từ trong hàm ➔ Phải dùng <code class="code-font text-rose-700">global</code>!</p>
                  <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 code-font text-[10.5px]">
                    <div class="p-2 bg-white rounded border border-rose-300">
                      <span class="text-rose-700 font-bold">✖ Sai (báo lỗi UnboundLocal):</span><br>
                      dem = 0<br>
                      def tang():<br>
                      &nbsp;&nbsp;&nbsp;&nbsp;dem += 1  <span class="text-rose-600"># LỖI!</span><br>
                      tang()
                    </div>
                    <div class="p-2 bg-white rounded border border-emerald-300">
                      <span class="text-emerald-700 font-bold">✔️ Đúng chuẩn có global:</span><br>
                      dem = 0<br>
                      def tang():<br>
                      &nbsp;&nbsp;&nbsp;&nbsp;<span class="text-emerald-800 font-bold">global dem</span><br>
                      &nbsp;&nbsp;&nbsp;&nbsp;dem += 1<br>
                      tang()  <span class="text-slate-400"># dem thành 1</span>
                    </div>
                  </div>
                </div>
                """
            }
        ]
    },

    # BÀI 14
    {
        "id": "14",
        "sgk": 29,
        "title": "Nhận biết lỗi chương trình",
        "category": "Kiểm thử & Thuật toán",
        "cat_color": "rose",
        "tags": ["SyntaxError", "RuntimeError", "LogicError", "Chẩn đoán lỗi", "Traceback"],
        "summary": "Phân loại 3 nhóm lỗi: Cú pháp (SyntaxError), Ngoại lệ thời gian chạy (RuntimeError), Lỗi logic. Bảng chẩn đoán 6 ngoại lệ kinh điển và cách sửa.",
        "file": "bai-14-nhan-biet-loi-chuong-trinh.html",
        "cards": [
            {
                "num": "1",
                "title": "Phân loại 3 nhóm lỗi trong lập trình",
                "badge": "Phân loại lỗi",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-3 gap-2 text-[11px]">
                  <div class="p-2.5 bg-slate-50 rounded-xl border border-slate-300 space-y-1">
                    <span class="font-bold text-slate-900">1. Lỗi cú pháp (SyntaxError):</span>
                    <p class="text-slate-600 text-[10.5px]">Sai ngữ pháp Python (quên hai chấm, thụt lề sai, quên ngoặc). Trình thông dịch phát hiện và báo ngay trước khi chạy.</p>
                  </div>
                  <div class="p-2.5 bg-rose-50 rounded-xl border border-rose-300 space-y-1">
                    <span class="font-bold text-rose-900">2. Lỗi ngoại lệ (RuntimeError):</span>
                    <p class="text-slate-700 text-[10.5px]">Xảy ra khi đang chạy chương trình: chia cho 0, sai kiểu dữ liệu, vượt chỉ số mảng. Khiến chương trình sập nửa chừng.</p>
                  </div>
                  <div class="p-2.5 bg-amber-50 rounded-xl border border-amber-300 space-y-1">
                    <span class="font-bold text-amber-900">3. Lỗi ngữ nghĩa / Logic:</span>
                    <p class="text-slate-700 text-[10.5px]">Nguy hiểm nhất! Chương trình chạy bình thường không báo lỗi nhưng <strong>cho ra kết quả sai</strong> do thuật toán sai.</p>
                  </div>
                </div>
                """
            },
            {
                "num": "2",
                "title": "Bảng Chẩn Đoán 6 Ngoại Lệ Hay Gặp Nhất",
                "badge": "Bảng chẩn đoán",
                "content": """
                <div class="overflow-x-auto">
                  <table class="w-full text-[11px] notebook-table border-collapse">
                    <thead>
                      <tr class="text-left text-slate-800">
                        <th class="py-1 px-2">Tên ngoại lệ</th>
                        <th class="py-1 px-2">Nguyên nhân gây ra</th>
                        <th class="py-1 px-2">Cách khắc phục</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-700">
                      <tr>
                        <td class="py-1 px-2 code-font font-bold text-rose-700">ZeroDivisionError</td>
                        <td class="py-1 px-2">Thực hiện chia (/ , // , %) cho số 0</td>
                        <td class="py-1 px-2 font-semibold">Thêm <code>if mau != 0:</code> trước khi chia</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold text-rose-700">TypeError</td>
                        <td class="py-1 px-2">Thao tác giữa 2 kiểu không tương thích (vd: <code>'abc' + 5</code>)</td>
                        <td class="py-1 px-2 font-semibold">Ép kiểu đồng nhất bằng int() hoặc str()</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold text-rose-700">ValueError</td>
                        <td class="py-1 px-2">Ép kiểu dữ liệu không hợp lệ (vd: <code>int('abc')</code>)</td>
                        <td class="py-1 px-2 font-semibold">Kiểm tra xâu bằng .isdigit() trước khi ép</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold text-rose-700">IndexError</td>
                        <td class="py-1 px-2">Truy cập chỉ số mảng vượt quá độ dài</td>
                        <td class="py-1 px-2 font-semibold">Đảm bảo chỉ số 0 &le; i &lt; len(a)</td>
                      </tr>
                      <tr>
                        <td class="py-1 px-2 code-font font-bold text-rose-700">NameError</td>
                        <td class="py-1 px-2">Dùng biến/hàm chưa định nghĩa hoặc gõ sai tên</td>
                        <td class="py-1 px-2 font-semibold">Kiểm tra chính tả, khai báo biến trước khi dùng</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """
            }
        ]
    },

    # BÀI 15
    {
        "id": "15",
        "sgk": 30,
        "title": "Kiểm thử và gỡ lỗi chương trình",
        "category": "Kiểm thử & Thuật toán",
        "cat_color": "rose",
        "tags": ["Testing", "Debugging", "Test cases vùng biên", "Printline", "Dijkstra"],
        "summary": "Khái niệm Kiểm thử (Testing) vs Gỡ lỗi (Debugging), nguyên tắc Dijkstra, kỹ thuật thiết kế Test Cases vùng biên/bẫy, phương pháp gỡ lỗi printline.",
        "file": "bai-15-kiem-thu-va-go-loi-chuong-trinh.html",
        "cards": [
            {
                "num": "1",
                "title": "Kiểm thử (Testing) vs Gỡ lỗi (Debugging)",
                "badge": "Khái niệm",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2.5 bg-blue-50 rounded-xl border border-blue-200 space-y-1">
                    <span class="font-bold text-blue-900">🧪 Kiểm thử (Testing):</span>
                    <p class="text-slate-700 text-[10.5px]">Quá trình chạy thử chương trình với nhiều bộ dữ liệu đầu vào khác nhau nhằm <strong>PHÁT HIỆN LỖI</strong>.</p>
                  </div>
                  <div class="p-2.5 bg-emerald-50 rounded-xl border border-emerald-200 space-y-1">
                    <span class="font-bold text-emerald-900">🔧 Gỡ lỗi (Debugging):</span>
                    <p class="text-slate-700 text-[10.5px]">Quá trình <strong>TÌM NGUYÊN NHÂN VÀ VỊ TRÍ</strong> gây lỗi, sau đó tiến hành sửa chữa mã nguồn.</p>
                  </div>
                </div>
                <div class="text-[10.5px] bg-amber-50 border border-amber-200 p-2 rounded-lg text-amber-900 mt-2">
                  📜 <strong>Nguyên lý Dijkstra:</strong> <em>"Kiểm thử chỉ có thể chứng minh sự hiện diện của lỗi, chứ không thể chứng minh sự vắng mặt hoàn toàn của lỗi trong chương trình."</em>
                </div>
                """
            },
            {
                "num": "2",
                "title": "Thiết kế bộ Test Cases 3 nhóm & Gỡ lỗi bằng print()",
                "badge": "Kỹ thuật thực chiến",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
                  <div class="p-2 bg-white rounded-lg border border-slate-200 space-y-1">
                    <span class="font-bold text-slate-900">🎯 Thiết kế Test Cases đủ 3 nhóm:</span>
                    <ul class="list-disc list-inside text-slate-700 text-[10.5px] space-y-0.5">
                      <li><strong>Nhóm 1 (Thông thường):</strong> Dữ liệu chuẩn đề bài cho (số dương nhỏ).</li>
                      <li><strong>Nhóm 2 (Cực trị / Vùng biên):</strong> $n=0, n=1$, số âm, danh sách rỗng <code>[]</code>.</li>
                      <li><strong>Nhóm 3 (Bẫy đặc biệt):</strong> Số chia hết, số không chia hết, xâu chứa toàn dấu cách.</li>
                    </ul>
                  </div>
                  <div class="p-2 bg-emerald-50 rounded-lg border border-emerald-300 space-y-1">
                    <span class="font-bold text-emerald-950">🖨️ Phương pháp in vết (Printline Debugging):</span>
                    <p class="text-slate-700 text-[10.5px]">Chèn các câu lệnh <code class="code-font font-bold">print(f"DEBUG: i={i}, s={s}")</code> vào trong thân vòng lặp để theo dõi biến đổi giá trị của biến qua từng bước.</p>
                  </div>
                </div>
                """
            }
        ]
    },

    # BÀI 16
    {
        "id": "16",
        "sgk": "31 & 32",
        "title": "Thực hành & 6 Mô hình Thuật toán Kinh điển",
        "category": "Kiểm thử & Thuật toán",
        "cat_color": "rose",
        "tags": ["Quy trình 4 bước", "Tích lũy", "Tìm Max/Min", "Cờ hiệu", "Số nguyên tố O(√n)", "Tách chữ số"],
        "summary": "Quy trình 4 bước giải bài toán tin học; 6 mô hình thuật toán trọng tâm thi học kì & HSG: Tích lũy dồn, Max/Min, Cờ hiệu tìm kiếm, Lọc danh sách, Số nguyên tố O(√n), Tách chữ số.",
        "file": "bai-16-thuc-hanh-va-mo-hinh-thuat-toan.html",
        "cards": [
            {
                "num": "1",
                "title": "Quy trình 4 bước giải bài toán tin học",
                "badge": "Phương pháp luận",
                "content": """
                <div class="grid grid-cols-2 md:grid-cols-4 gap-2 text-[11px] text-center">
                  <div class="p-2 bg-blue-50 rounded-lg border border-blue-200">
                    <div class="font-bold text-blue-900">1. Xác định bài toán</div>
                    <div class="text-[10px] text-slate-600">Đọc kĩ Input và Output cần xuất</div>
                  </div>
                  <div class="p-2 bg-emerald-50 rounded-lg border border-emerald-200">
                    <div class="font-bold text-emerald-900">2. Thiết kế thuật toán</div>
                    <div class="text-[10px] text-slate-600">Chọn List, xâu; vạch logic xử lý</div>
                  </div>
                  <div class="p-2 bg-purple-50 rounded-lg border border-purple-200">
                    <div class="font-bold text-purple-900">3. Cài đặt mã nguồn</div>
                    <div class="text-[10px] text-slate-600">Viết code Python chuẩn, chia hàm</div>
                  </div>
                  <div class="p-2 bg-amber-50 rounded-lg border border-amber-200">
                    <div class="font-bold text-amber-900">4. Kiểm thử & Tối ưu</div>
                    <div class="text-[10px] text-slate-600">Chạy test biên, bắt lỗi ngoại lệ</div>
                  </div>
                </div>
                """
            },
            {
                "num": "2",
                "title": "6 Mô hình Thuật toán Kinh điển Thi Học Kì & HSG",
                "badge": "Thuật toán trọng tâm",
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[10.5px]">
                  <!-- MH 1 -->
                  <div class="p-2 bg-white rounded-lg border border-slate-200 code-font">
                    <span class="font-bold text-blue-800">1. Tích lũy dồn (Tổng & Đếm số chẵn):</span><br>
                    dem = 0; tong = 0<br>
                    for x in a:<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;if x % 2 == 0: dem += 1; tong += x
                  </div>
                  <!-- MH 2 -->
                  <div class="p-2 bg-white rounded-lg border border-slate-200 code-font">
                    <span class="font-bold text-blue-800">2. Tìm Max / Min thủ công:</span><br>
                    max_val = a[0]<br>
                    for x in a:<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;if x > max_val: max_val = x
                  </div>
                  <!-- MH 3 -->
                  <div class="p-2 bg-white rounded-lg border border-slate-200 code-font">
                    <span class="font-bold text-blue-800">3. Cờ hiệu lính canh (Linear Search Flag):</span><br>
                    tim_thay = False<br>
                    for x in a:<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;if dieu_kien(x): tim_thay = True; break
                  </div>
                  <!-- MH 4 -->
                  <div class="p-2 bg-white rounded-lg border border-slate-200 code-font">
                    <span class="font-bold text-blue-800">4. Lọc danh sách con (Filtering):</span><br>
                    b = [x for x in a if x > 0]  # Lọc số dương
                  </div>
                  <!-- MH 5 -->
                  <div class="p-2 bg-emerald-50 rounded-lg border border-emerald-300 code-font">
                    <span class="font-bold text-emerald-900">5. Kiểm tra số nguyên tố tối ưu O(√n):</span><br>
                    def la_nt(n):<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;if n < 2: return False<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;for i in range(2, int(n**0.5) + 1):<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if n % i == 0: return False<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;return True
                  </div>
                  <!-- MH 6 -->
                  <div class="p-2 bg-amber-50 rounded-lg border border-amber-300 code-font">
                    <span class="font-bold text-amber-950">6. Bóc tách & Tính tổng chữ số của n:</span><br>
                    tong_cs = 0<br>
                    while n > 0:<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;tong_cs += n % 10<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;n //= 10
                  </div>
                </div>
                """
            },
            {
                "num": "3",
                "title": "Bảng Tổng Kết Các Hàm Tích Hợp Sẵn Cốt Lõi",
                "badge": "Hàm built-in",
                "content": """
                <div class="overflow-x-auto">
                  <table class="w-full text-[11px] notebook-table border-collapse">
                    <thead>
                      <tr class="text-left text-slate-800">
                        <th class="py-1 px-2">Hàm</th>
                        <th class="py-1 px-2">Cú pháp mẫu</th>
                        <th class="py-1 px-2">Ý nghĩa trả về</th>
                        <th class="py-1 px-2">Ví dụ</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-700">
                      <tr><td class="font-bold code-font">len()</td><td class="code-font">len(x)</td><td>Độ dài xâu hoặc số phần tử list</td><td class="code-font">len([1, 2]) ➔ 2</td></tr>
                      <tr><td class="font-bold code-font">abs()</td><td class="code-font">abs(x)</td><td>Giá trị tuyệt đối</td><td class="code-font">abs(-5) ➔ 5</td></tr>
                      <tr><td class="font-bold code-font">round()</td><td class="code-font">round(x, n)</td><td>Làm tròn n chữ số thập phân</td><td class="code-font">round(3.1415, 2) ➔ 3.14</td></tr>
                      <tr><td class="font-bold code-font">sum()</td><td class="code-font">sum(a)</td><td>Tổng các số trong danh sách</td><td class="code-font">sum([1, 2, 3]) ➔ 6</td></tr>
                      <tr><td class="font-bold code-font">min(), max()</td><td class="code-font">min(a), max(a)</td><td>Phần tử nhỏ nhất, lớn nhất</td><td class="code-font">max([3, 9, 2]) ➔ 9</td></tr>
                      <tr><td class="font-bold code-font">sorted()</td><td class="code-font">sorted(a)</td><td>Trả về danh sách mới đã sắp xếp tăng dần</td><td class="code-font">sorted([3, 1]) ➔ [1, 3]</td></tr>
                    </tbody>
                  </table>
                </div>
                """
            }
        ]
    }
]

print(f"Loaded {len(LESSON_PAGES)} full lessons data.")

# ==============================================================================
# HTML TEMPLATE RENDERER CHO TỪNG BÀI
# ==============================================================================
def render_lesson_html(lesson, prev_lesson, next_lesson):
    cards_html = ""
    for card in lesson["cards"]:
        badge_html = f'<span class="text-[10px] font-bold text-blue-700 bg-blue-100 px-2 py-0.5 rounded-full border border-blue-200">{card.get("badge", "")}</span>' if card.get("badge") else ""
        cards_html += f"""
        <section class="sketch-card p-3.5 space-y-2 relative">
          <div class="washi-tape"></div>
          <div class="flex items-center justify-between">
            <div class="flex items-center gap-1.5 text-xs font-bold text-slate-900">
              <span class="w-5 h-5 rounded-md bg-blue-600 text-white flex items-center justify-center text-[10px] font-black">{card['num']}</span>
              <span class="title-font text-sm uppercase">{card['title']}</span>
            </div>
            {badge_html}
          </div>
          {card['content']}
        </section>
        """

    prev_link = f'<a href="{prev_lesson["file"]}" class="flex items-center gap-1 px-3 py-1.5 rounded-xl bg-slate-100 hover:bg-emerald-600 hover:text-white text-xs font-bold transition"><i class="ph-bold ph-arrow-left"></i> <span>Bài {prev_lesson["id"]}</span></a>' if prev_lesson else '<span class="text-xs text-slate-300 font-bold px-3 py-1.5">Đầu danh sách</span>'
    
    next_link = f'<a href="{next_lesson["file"]}" class="flex items-center gap-1 px-3 py-1.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold transition shadow-sm"><span>Bài {next_lesson["id"]}</span> <i class="ph-bold ph-arrow-right"></i></a>' if next_lesson else '<span class="text-xs text-slate-300 font-bold px-3 py-1.5">Hết danh sách</span>'

    sgk_link = f"../lessons/lop-10/bai-{lesson['sgk']:02d}-*.html" if isinstance(lesson['sgk'], int) else "../lessons/lop-10/bai-31-thuc-hanh-viet-chuong-trinh-don-gian.html"
    
    html_content = f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Sổ tay Bài {lesson['id']}: {lesson['title']} | VietTeach Tin học 10</title>
  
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
      -webkit-print-color-adjust: exact !important;
      print-color-adjust: exact !important;
    }}
    .title-font {{ font-family: 'Comfortaa', cursive, sans-serif; }}
    .code-font {{ font-family: 'Consolas', 'Fira Code', monospace; }}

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
      background: rgba(253, 230, 138, 0.7);
      border-left: 2px dashed rgba(217, 119, 6, 0.4);
      border-right: 2px dashed rgba(217, 119, 6, 0.4);
      box-shadow: 0 1px 2px rgba(0,0,0,0.06);
      pointer-events: none;
    }}

    .highlighter-yellow {{
      background: linear-gradient(104deg, rgba(254, 240, 138, 0) 0.9%, rgba(254, 240, 138, 0.85) 2.4%, rgba(254, 240, 138, 0.6) 98%);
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
      body {{ background-color: #FFFFFF !important; background-image: none !important; padding: 0 !important; }}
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
  <div class="no-print w-full max-w-4xl mb-4 flex items-center justify-between bg-white/90 backdrop-blur border-2 border-slate-700 px-4 py-2.5 rounded-2xl shadow-[3px_3px_0px_#334155]">
    <div class="flex items-center gap-2">
      <a href="index.html" class="flex items-center gap-1.5 text-xs font-bold text-slate-700 hover:text-emerald-700 transition">
        <i class="ph-bold ph-squares-four"></i> Mục lục Sổ tay
      </a>
      <span class="text-slate-300">|</span>
      <a href="{sgk_link}" class="text-xs font-semibold text-slate-500 hover:text-slate-800 transition hidden sm:inline">
        Tương ứng SGK Bài {lesson['sgk']}
      </a>
    </div>
    <div class="flex items-center gap-2">
      {prev_link}
      <button id="btn-toggle-learned" onclick="toggleLearned()" class="px-3 py-1.5 bg-amber-400 hover:bg-amber-500 text-slate-900 text-xs font-bold rounded-xl shadow-[2px_2px_0px_#b45309] transition flex items-center gap-1.5 cursor-pointer">
        <i class="ph-bold ph-star text-sm" id="icon-learned"></i> <span id="text-learned">Đánh dấu đã ôn</span>
      </button>
      <button onclick="window.print()" class="px-3 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold rounded-xl shadow-[2px_2px_0px_#065f46] transition flex items-center gap-1.5 cursor-pointer">
        <i class="ph-bold ph-printer"></i> In A4 / PDF
      </button>
      {next_link}
    </div>
  </div>

  <!-- TRANG A4 SỔ TAY -->
  <main class="print-container w-full max-w-4xl bg-[#FAF6EE] p-5 md:p-7 rounded-3xl border-2 border-slate-800 shadow-[6px_6px_0px_#1e293b] space-y-3.5 relative">
    
    <!-- HEADER -->
    <header class="flex items-center justify-between border-b-2 border-slate-800 pb-3 gap-3">
      <div class="flex items-center gap-3">
        <div class="w-12 h-12 rounded-full bg-blue-600 text-white border-2 border-slate-800 shadow-[2px_2px_0px_#1e293b] flex items-center justify-center font-black text-xl title-font flex-shrink-0">
          {lesson['id']}
        </div>
        <div>
          <div class="flex items-center gap-2 flex-wrap">
            <span class="text-[11px] font-bold uppercase tracking-wider text-blue-700 bg-blue-100 px-2 py-0.5 rounded-full border border-blue-300">
              {lesson['category']}
            </span>
            <span class="text-[11px] font-semibold text-slate-500">SGK Bài {lesson['sgk']} KNTT</span>
            <span id="learned-badge-header" class="hidden text-[10px] font-bold uppercase tracking-wider text-emerald-800 bg-emerald-100 px-2 py-0.5 rounded-full border border-emerald-300 flex items-center gap-1">
              <i class="ph-fill ph-check-circle text-emerald-600"></i> Đã hoàn thành
            </span>
          </div>
          <h1 class="text-lg md:text-xl font-black text-slate-900 title-font tracking-tight mt-0.5">
            {lesson['title']}
          </h1>
        </div>
      </div>

      <div class="text-right flex-shrink-0 flex flex-col items-end">
        <div class="flex items-center gap-1.5">
          <span class="text-xs font-black text-slate-900 title-font">VietTeach</span>
          <span class="text-lg">🐍</span>
        </div>
        <span class="text-[10px] text-slate-500 font-bold tracking-tight">SỔ TAY TRA CỨU NHANH</span>
      </div>
    </header>

    <!-- CONTENT CARDS -->
    <div class="space-y-3">
      {cards_html}
    </div>

    <!-- FOOTER -->
    <footer class="pt-2 border-t-2 border-slate-800 flex flex-col sm:flex-row items-center justify-between text-[11px] text-slate-600 font-semibold gap-1">
      <div class="flex items-center gap-2">
        <span class="w-2 h-2 rounded-full bg-emerald-600 inline-block"></span>
        <span>Học liệu Trực tuyến VietTeach • Tin học GDPT 2018</span>
      </div>
      <div class="flex items-center gap-3">
        <span>Sổ tay tra cứu nhanh</span>
        <span class="bg-slate-800 text-white px-2 py-0.5 rounded text-[10px] font-mono">Bài {lesson['id']} / 16</span>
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
          showToast('Đã bỏ đánh dấu hoàn thành bài này.');
        }} else {{
          learned.push(LESSON_ID);
          isLearned = true;
          showToast('Tuyệt vời! Đã ghi nhận bạn hoàn thành bài này 🎉');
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
          btn.className = 'no-print absolute top-1 right-1 opacity-0 group-hover:opacity-100 transition-opacity bg-slate-800/80 hover:bg-slate-900 text-slate-200 hover:text-white px-2 py-0.5 rounded text-[10px] font-sans flex items-center gap-1 border border-slate-600 shadow-sm cursor-pointer';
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
# MASTER HUB PORTAL: so-tay-python/index.html
# ==============================================================================
def render_hub_index():
    cards_html = ""
    for l in LESSON_PAGES:
        tags_html = "".join([f'<span class="bg-slate-100 text-slate-600 px-1.5 py-0.5 rounded text-[10px] font-mono">{t}</span>' for t in l['tags']])
        
        cards_html += f"""
        <!-- CARD BÀI {l['id']} -->
        <div class="lesson-card bg-white border-2 border-slate-800 rounded-2xl p-4 shadow-[4px_4px_0px_#1e293b] hover:shadow-[6px_6px_0px_#1e293b] hover:-translate-y-0.5 transition-all flex flex-col justify-between" data-category="{l['category']}" data-id="{l['id']}">
          <div>
            <div class="flex items-center justify-between gap-2 mb-2">
              <span class="w-8 h-8 rounded-full bg-blue-600 text-white border-2 border-slate-800 flex items-center justify-center font-black text-sm title-font">
                {l['id']}
              </span>
              <div class="flex items-center gap-1.5">
                <span class="learned-status-badge hidden text-[10px] font-bold text-emerald-800 bg-emerald-100 border border-emerald-300 px-2 py-0.5 rounded-full flex items-center gap-1">
                  <i class="ph-fill ph-check-circle text-emerald-600"></i> Đã ôn
                </span>
                <span class="text-[10px] font-bold text-slate-500 bg-slate-100 border border-slate-300 px-2 py-0.5 rounded-full">
                  SGK Bài {l['sgk']}
                </span>
              </div>
            </div>
            <h3 class="text-sm font-bold text-slate-900 leading-snug line-clamp-2 title-font mb-1">
              Bài {l['id']}: {l['title']}
            </h3>
            <p class="text-[11px] text-slate-600 line-clamp-2 mb-2.5">
              {l['summary']}
            </p>
            <div class="flex flex-wrap gap-1 mb-3">
              {tags_html}
            </div>
          </div>
          <div class="pt-3 border-t border-dashed border-slate-300 flex items-center gap-2">
            <a href="{l['file']}" class="flex-1 bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold py-2 px-3 rounded-xl text-center shadow-[2px_2px_0px_#065f46] transition flex items-center justify-center gap-1.5">
              <i class="ph-bold ph-notebook"></i> Mở Sổ tay
            </a>
          </div>
        </div>
        """

    hub_html = f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Sổ Tay Tra Cứu Nhanh Lập Trình Python 10 | VietTeach</title>
  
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
    }}
    .title-font {{ font-family: 'Comfortaa', cursive, sans-serif; }}
    .code-font {{ font-family: 'Consolas', 'Fira Code', monospace; }}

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
      <div class="flex items-center gap-3">
        <div class="w-14 h-14 rounded-2xl bg-amber-400 border-2 border-slate-800 shadow-[3px_3px_0px_#1e293b] flex items-center justify-center text-3xl flex-shrink-0">
          📒
        </div>
        <div>
          <div class="flex items-center gap-2">
            <span class="text-[11px] font-bold uppercase tracking-wider text-emerald-800 bg-emerald-100 px-2.5 py-0.5 rounded-full border border-emerald-300">
              Chủ đề 5 • Tin học 10 (GDPT 2018)
            </span>
            <span class="text-xs font-bold text-slate-500">SGK Kết nối tri thức</span>
          </div>
          <h1 class="text-xl md:text-2xl font-black text-slate-900 title-font tracking-tight mt-1">
            Sổ Tay Cẩm Nang Tra Cứu Nhanh Python 10
          </h1>
          <p class="text-xs text-slate-600 mt-1">
            Trọn bộ 16 bài cẩm nang thực chiến (tương ứng Bài 16 – 32 SGK) thiết kế theo phong cách sổ tay giấy chấm (Dot-grid), tối ưu in ấn A4, tóm tắt cú pháp, mẹo nhớ & bẫy lỗi thường gặp.
          </p>
        </div>
      </div>

      <div class="flex flex-wrap md:flex-col gap-2 items-start md:items-end flex-shrink-0">
        <a href="../lessons/lop-10/cam-nang-tra-cuu-nhanh-python-chu-de-5-bai-16-32.docx" download class="px-3.5 py-2 bg-blue-600 hover:bg-blue-700 text-white text-xs font-bold rounded-xl border-2 border-slate-800 shadow-[2px_2px_0px_#1e293b] transition flex items-center gap-1.5 whitespace-nowrap">
          <i class="ph-bold ph-file-doc text-base"></i> Tải bản Word đầy đủ (.docx)
        </a>
        <a href="../index.html" class="px-3.5 py-2 bg-slate-100 hover:bg-slate-200 text-slate-800 text-xs font-bold rounded-xl border-2 border-slate-800 shadow-[2px_2px_0px_#1e293b] transition flex items-center gap-1.5">
          <i class="ph-bold ph-house"></i> Về VietTeach Portal
        </a>
      </div>
    </div>

    <!-- FILTER BAR & SEARCH -->
    <div class="flex flex-col md:flex-row items-center justify-between gap-3">
      <!-- Search Input -->
      <div class="relative w-full md:w-72">
        <i class="ph-bold ph-magnifying-glass absolute left-3 top-2.5 text-slate-400"></i>
        <input type="text" id="search-input" onkeyup="filterCards()" placeholder="Tìm kiếm hàm, lệnh, cú pháp..." class="w-full pl-9 pr-3 py-1.5 bg-slate-50 border-2 border-slate-700 rounded-xl text-xs font-semibold focus:outline-none focus:border-blue-600">
      </div>

      <!-- Category Filter Pills -->
      <div class="flex items-center gap-1.5 overflow-x-auto w-full md:w-auto pb-1 md:pb-0">
        <button onclick="filterCategory('all', this)" class="cat-btn active px-3 py-1 rounded-xl border-2 border-slate-800 text-xs font-bold bg-white text-slate-800 transition whitespace-nowrap">
          Tất cả (16 bài)
        </button>
        <button onclick="filterCategory('Nền tảng & Môi trường', this)" class="cat-btn px-3 py-1 rounded-xl border-2 border-slate-800 text-xs font-bold bg-white text-slate-800 transition whitespace-nowrap">
          Nền tảng (01-03)
        </button>
        <button onclick="filterCategory('Cấu trúc điều khiển', this)" class="cat-btn px-3 py-1 rounded-xl border-2 border-slate-800 text-xs font-bold bg-white text-slate-800 transition whitespace-nowrap">
          Rẽ nhánh & Lặp (04-06)
        </button>
        <button onclick="filterCategory('Cấu trúc dữ liệu', this)" class="cat-btn px-3 py-1 rounded-xl border-2 border-slate-800 text-xs font-bold bg-white text-slate-800 transition whitespace-nowrap">
          List & Xâu (07-10)
        </button>
        <button onclick="filterCategory('Hàm & Module hóa', this)" class="cat-btn px-3 py-1 rounded-xl border-2 border-slate-800 text-xs font-bold bg-white text-slate-800 transition whitespace-nowrap">
          Hàm (11-13)
        </button>
        <button onclick="filterCategory('Kiểm thử & Thuật toán', this)" class="cat-btn px-3 py-1 rounded-xl border-2 border-slate-800 text-xs font-bold bg-white text-slate-800 transition whitespace-nowrap">
          Kiểm thử & Thuật toán (14-16)
        </button>
      </div>
    </div>

    <!-- PROGRESS TRACKER -->
    <div class="pt-3 border-t-2 border-slate-800 flex flex-col sm:flex-row items-center justify-between gap-3">
      <div class="flex items-center gap-2 w-full sm:w-auto">
        <div class="flex items-center gap-1.5 text-xs font-bold text-slate-800">
          <i class="ph-fill ph-chart-line-up text-blue-600 text-base"></i>
          <span>Tiến độ ôn tập của bạn:</span>
        </div>
        <span id="hub-progress-text" class="text-xs font-extrabold text-emerald-700 bg-emerald-100 px-2 py-0.5 rounded-full border border-emerald-300 font-mono">0 / 16 bài (0%)</span>
      </div>
      <div class="w-full sm:w-72 bg-slate-200 h-3 rounded-full border-2 border-slate-700 overflow-hidden relative shadow-inner">
        <div id="hub-progress-bar" class="h-full bg-gradient-to-r from-emerald-500 to-teal-500 w-0 transition-all duration-500"></div>
      </div>
    </div>
  </header>

  <!-- GRID 16 BÀI CẨM NANG -->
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
        const total = 16;
        const count = learned.length;
        const percent = Math.min(100, Math.round((count / total) * 100));

        const textEl = document.getElementById('hub-progress-text');
        const barEl = document.getElementById('hub-progress-bar');
        if (textEl) textEl.textContent = `${{count}} / ${{total}} bài (${{percent}}%)`;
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
    print(f"Starting compilation of {total} lesson cheat sheets in {OUT_DIR}...")
    
    # 1. Xuất 16 file bài học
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

    print("\nALL 16 LESSONS AND MASTER HUB PORTAL COMPLETED SUCCESSFULLY!")
