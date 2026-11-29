# -*- coding: utf-8 -*-
"""
Full Generator for VietTeach Sổ Tay Python 10 (Bài 01 đến Bài 16)
Thư mục: d:\GitHub\VietTeach\so-tay-python\
"""

import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

OUTPUT_DIR = r"D:\GitHub\VietTeach\so-tay-python"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 16 BÀI HỌC VỚI NỘI DUNG CHI TIẾT
LESSONS = [
    {
        "id": "01",
        "sgk": 16,
        "title": "Ngôn ngữ lập trình bậc cao và Python",
        "category": "Nền tảng & Môi trường",
        "cat_color": "blue",
        "cards": [
            {
                "num": "1",
                "title": "3 Thế hệ Ngôn ngữ & Bản chất Thông dịch",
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
                        <td class="py-1 px-2.5">Rất gần <span class="highlighter-yellow font-bold">tiếng Anh & toán học</span></td>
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
                "content": """
                <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px] mb-2">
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
    {
        "id": "02",
        "sgk": 17,
        "title": "Biến và lệnh gán",
        "category": "Nền tảng & Môi trường",
        "cat_color": "blue",
        "cards": [
            {
                "num": "1",
                "title": "Khái niệm biến & 4 Quy tắc đặt tên biến",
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
    {
        "id": "03",
        "sgk": 18,
        "title": "Các lệnh vào - ra đơn giản",
        "category": "Nền tảng & Môi trường",
        "cat_color": "blue",
        "cards": [
            {
                "num": "1",
                "title": "Lệnh xuất dữ liệu print() & Tham số sep, end",
                "content": """
                <div class="p-2.5 bg-white rounded-xl border border-slate-200 text-[11px] space-y-1.5">
                  <div class="code-font bg-slate-900 text-emerald-400 p-2 rounded-lg text-[11px]">
                    print(*objects, sep=' ', end='\\n')
                  </div>
                  <ul class="list-disc list-inside text-slate-700 text-[10.5px] space-y-0.5">
                    <li>Mặc định các đối tượng in cách nhau bởi <strong>1 dấu cách</strong> (<code class="code-font">sep=' '</code>).</li>
                    <li>Mặc định sau khi in xong sẽ <strong>xuống dòng</strong> (<code class="code-font">end='\\n'</code>).</li>
                  </ul>
                  <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 pt-1 text-[10.5px]">
                    <div class="p-1.5 bg-slate-50 rounded border border-slate-200 code-font">
                      print(1, 2, 3, sep='-')<br>
                      <span class="text-slate-500"># In ra: 1-2-3 (thay dấu cách bằng gạch nối)</span>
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
                "title": "Bảng định dạng chuỗi hiện đại với f-string",
                "content": """
                <div class="overflow-x-auto">
                  <table class="w-full text-[11px] notebook-table border-collapse">
                    <thead>
                      <tr class="text-left text-slate-800">
                        <th class="py-1 px-2">Cú pháp f-string</th>
                        <th class="py-1 px-2">Dữ liệu mẫu</th>
                        <th class="py-1 px-2">Kết quả in ra</th>
                        <th class="py-1 px-2">Ý nghĩa chức năng</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-700">
                      <tr>
                        <td class="py-1 px-2 code-font font-bold text-blue-700">f"{ten} dat {diem} diem"</td>
                        <td class="py-1 px-2 code-font">ten='An', diem=9</td>
                        <td class="py-1 px-2 code-font">An dat 9 diem</td>
                        <td class="py-1 px-2">Chèn giá trị biến trực tiếp vào chuỗi</td>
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
    }
]

print("Ready to compile generator template...")
