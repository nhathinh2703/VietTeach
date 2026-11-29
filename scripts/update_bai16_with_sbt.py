# -*- coding: utf-8 -*-
import re

html_path = r"D:\GitHub\VietTeach\lessons\lop-10\bai-16-ngon-ngu-lap-trinh-bac-cao-va-python.html"
with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Update Navigation menu
old_nav = '<a href="#sec-danhgia" class="px-3 py-1.5 rounded-lg bg-amber-400 text-slate-950 font-bold hover:bg-amber-300 transition">7. Đánh giá trắc nghiệm</a>'
new_nav = '''<a href="#sec-danhgia" class="px-3 py-1.5 rounded-lg text-emerald-100 hover:bg-white/10 hover:text-white transition">7. Đánh giá trắc nghiệm</a>
        <a href="#sec-sbt" class="px-3 py-1.5 rounded-lg bg-amber-400 text-slate-950 font-bold hover:bg-amber-300 transition">8. Bài tập về nhà (SBT)</a>'''

content = content.replace(old_nav, new_nav)

# 2. Section 8 HTML block
sec8_html = '''
    <!-- 8. BÀI TẬP VỀ NHÀ (SÁCH BÀI TẬP - SBT) -->
    <section id="sec-sbt" class="study-card bg-white border-2 border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm transition-all duration-300">
      <div class="flex items-center justify-between mb-5 border-b pb-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-orange-100 text-orange-700 flex items-center justify-center font-bold text-xl">
            <i class="ph-bold ph-notebook"></i>
          </div>
          <div>
            <div class="flex items-center gap-2">
              <h2 class="text-lg md:text-xl font-bold text-slate-900">8. Bài tập về nhà (Sách bài tập - SBT)</h2>
              <span class="bg-orange-100 text-orange-800 text-[10px] font-bold px-2 py-0.5 rounded-full border border-orange-200">SBT KNTT 10 • Trang 34-35</span>
            </div>
            <p class="text-xs text-slate-500">Đầy đủ 10 bài tập trong SBT. Bấm vào nút "Xem gợi ý & Đáp án tác giả" để đối chiếu lời giải</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs font-bold text-emerald-700 bg-emerald-100 px-3 py-1 rounded-full flex items-center gap-1">
          <i class="ph-bold ph-check"></i> Đã xem
        </span>
      </div>

      <div class="space-y-6">

        <!-- Bài 16.1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 16.1 (Trắc nghiệm): Ngôn ngữ lập trình là gì?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 34</span>
          </div>
          <div class="grid sm:grid-cols-2 gap-2 text-xs">
            <div class="p-2 bg-white rounded-lg border border-slate-200">A. Là ngôn ngữ máy tính.</div>
            <div class="p-2 bg-white rounded-lg border border-slate-200">B. Là ngôn ngữ biểu diễn thuật toán dưới dạng dễ hiểu.</div>
            <div class="p-2 bg-white rounded-lg border border-slate-200">C. Là ngôn ngữ dùng để viết các chương trình máy tính.</div>
            <div class="p-2 bg-white rounded-lg border border-slate-200">D. Là ngôn ngữ dùng để thực hiện các giao tiếp giữa người và máy tính.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_1')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_1" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 101):</strong> <span class="font-bold text-emerald-800">16.1. C</span>
            <p class="mt-1 text-slate-600">Giải thích: Ngôn ngữ lập trình là hệ thống kí hiệu và cú pháp chuẩn được thiết kế dùng để viết các chương trình máy tính.</p>
          </div>
        </div>

        <!-- Bài 16.2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 16.2 (Trắc nghiệm): Phát biểu nào sau đây đúng?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 34</span>
          </div>
          <div class="grid sm:grid-cols-2 gap-2 text-xs">
            <div class="p-2 bg-white rounded-lg border border-slate-200">A. Chương trình dịch là phần mềm để dịch các chương trình máy tính sang ngôn ngữ máy.</div>
            <div class="p-2 bg-white rounded-lg border border-slate-200">B. Chương trình dịch là phần mềm để phát hiện lỗi của các chương trình máy tính.</div>
            <div class="p-2 bg-white rounded-lg border border-slate-200">C. Chương trình dịch là phần mềm để phát hiện lỗi và thực hiện các chương trình máy tính do người sử dụng viết ra.</div>
            <div class="p-2 bg-white rounded-lg border border-slate-200">D. Chương trình dịch là phần mềm để dịch các chương trình máy tính viết bằng ngôn ngữ bậc cao sang ngôn ngữ máy.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_2')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_2" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 101):</strong> <span class="font-bold text-emerald-800">16.2. D</span>
            <p class="mt-1 text-slate-600">Giải thích: Chương trình dịch đóng vai trò cầu nối, nhận đầu vào là mã nguồn viết bằng ngôn ngữ bậc cao và chuyển đổi sang ngôn ngữ máy để vi xử lý thực thi.</p>
          </div>
        </div>

        <!-- Bài 16.3 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 16.3: Em hãy truy cập Internet để tìm hiểu một số thông tin về Python và trả lời các câu hỏi sau:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 35</span>
          </div>
          <div class="space-y-1.5 text-xs text-slate-700 pl-2">
            <p>a) Người tạo ra phiên bản đầu tiên của ngôn ngữ lập trình Python là người nước nào?</p>
            <p>b) Em biết những hệ điều hành nào cho phép sử dụng Python?</p>
            <p>c) Năm đầu tiên Python được xếp là một trong mười ngôn ngữ lập trình phổ biến nhất là năm nào?</p>
            <p>d) Em có biết Python được chọn là <em>Ngôn ngữ lập trình của năm</em> vào năm nào không? Hãy liệt kê một vài năm mà em biết.</p>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_3')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_3" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1.5">
            <strong>Đáp án tác giả viết sách (Trang 101):</strong>
            <p>Em có thể tìm kiếm với từ khoá "ngôn ngữ lập trình Python", vào trang Wikipedia là có đầy đủ thông tin liên quan tới các câu hỏi:</p>
            <p><strong>a)</strong> Tác giả của ngôn ngữ lập trình Python là <em>Guido van Rossum</em> – lập trình viên người <strong>Hà Lan</strong>.</p>
            <p><strong>b)</strong> Unix, Windows, OS/2, Linux, macOS, Android, iOS...</p>
            <p><strong>c)</strong> Năm <strong>2003</strong>.</p>
            <p><strong>d)</strong> Các năm <strong>2007, 2010, 2018, 2020</strong> (Tính tới 2021, Python là ngôn ngữ lập trình duy nhất có 4 lần được công nhận là Ngôn ngữ lập trình của năm trên chỉ số TIOBE).</p>
          </div>
        </div>

        <!-- Bài 16.4 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 16.4: Cú pháp các câu lệnh Python rất gần với ngôn ngữ tự nhiên. Dựa vào đặc điểm này em có thể dự đoán chương trình sau thực hiện việc gì không?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 35</span>
          </div>
          <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg w-fit">
            a = 5<br>
            b = 2<br>
            c = a + b<br>
            print(c)
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_4')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_4" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 101):</strong>
            <p class="mt-1">Chương trình thực hiện việc cho <code>a = 5</code>, <code>b = 2</code>, tính tổng 2 số đó và in kết quả ra màn hình (kết quả bằng <strong>7</strong>).</p>
          </div>
        </div>

        <!-- Bài 16.5 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 16.5: Nếu trong chương trình nêu ở Câu 16.4 em thay lệnh thứ ba là <code>c = a - b</code> thì kết quả thực hiện chương trình sẽ như thế nào?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 35</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_5')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_5" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 101):</strong>
            <p class="mt-1">Chương trình tính hiệu của 2 số a và b và in kết quả ra màn hình (kết quả bằng <strong>3</strong>).</p>
          </div>
        </div>

        <!-- Bài 16.6 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 16.6: Kết quả của mỗi lệnh sau là gì? Kết quả đó có kiểu dữ liệu nào?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 35</span>
          </div>
          <div class="grid sm:grid-cols-2 gap-2 text-xs font-mono">
            <div class="p-2 bg-white rounded border border-slate-200">a) &gt;&gt;&gt; 5/2</div>
            <div class="p-2 bg-white rounded border border-slate-200">b) &gt;&gt;&gt; 12 + 1.5</div>
            <div class="p-2 bg-white rounded border border-slate-200">c) &gt;&gt;&gt; "Bạn là học sinh lớp 10"</div>
            <div class="p-2 bg-white rounded border border-slate-200">d) &gt;&gt;&gt; 10 + 7//2</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_6')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_6" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <strong>Đáp án tác giả viết sách (Trang 101):</strong>
            <p>Màn hình sẽ in ra các thông tin sau:</p>
            <p><strong>a)</strong> <code>2.5</code> (kiểu số thực - float).</p>
            <p><strong>b)</strong> <code>13.5</code> (kiểu số thực - float).</p>
            <p><strong>c)</strong> <code>Bạn là học sinh lớp 10</code> (kiểu xâu kí tự - str).</p>
            <p><strong>d)</strong> <code>13</code> (kiểu số nguyên - int, vì phép chia lấy phần nguyên <code>7//2 = 3</code>, rồi <code>10 + 3 = 13</code>).</p>
          </div>
        </div>

        <!-- Bài 16.7 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 16.7: Em hãy cho biết kết quả thực hiện các câu lệnh sau:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 35</span>
          </div>
          <div class="space-y-1 text-xs font-mono pl-2">
            <div>a) &gt;&gt;&gt; print(2.5*4)</div>
            <div>b) &gt;&gt;&gt; print("2.5*4 =", 2.5*4)</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_7')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_7" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <strong>Đáp án tác giả viết sách (Trang 101):</strong>
            <p><strong>a)</strong> In ra màn hình số: <code>10.0</code> (hoặc 10).</p>
            <p><strong>b)</strong> In ra màn hình thông báo: <code>2.5*4 = 10.0</code> (hoặc 2.5*4 = 10).</p>
          </div>
        </div>

        <!-- Bài 16.8 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 16.8: Em hãy cho biết kết quả thực hiện câu lệnh sau:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 35</span>
          </div>
          <div class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            &gt;&gt;&gt; print(3.4 + 4, "3.4 + 4", 15, "Mùa Xuân")
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_8')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_8" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 101):</strong>
            <div class="p-2 bg-slate-900 text-white font-mono rounded mt-1">7.4 3.4 + 4 15 Mùa Xuân</div>
            <p class="mt-1 text-slate-600">Giải thích: Biểu thức 3.4 + 4 được tính ra 7.4; chuỗi "3.4 + 4" được giữ nguyên; số 15 và chuỗi "Mùa Xuân" được in ra lần lượt cách nhau bởi dấu cách.</p>
          </div>
        </div>

        <!-- Bài 16.9 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 16.9: Em hãy viết các lệnh in ra màn hình thông tin như sau:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 35</span>
          </div>
          <div class="space-y-1 text-xs text-slate-700 pl-2">
            <p>a) <code>1 x 3 x 5 x 7 = 105.</code></p>
            <p>b) <code>Bạn Hoa năm nay 16 tuổi.</code></p>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_9')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_9" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs font-mono space-y-1">
            <strong class="font-sans">Đáp án tác giả viết sách (Trang 101):</strong>
            <div>a) print("1 x 3 x 5 x 7 =", 1*3*5*7)  # hoặc print("1 x 3 x 5 x 7 = 105.")</div>
            <div>b) print("Bạn Hoa năm nay 16 tuổi.")</div>
          </div>
        </div>

        <!-- Bài 16.10 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 16.10: Viết chương trình in ra bảng nhân 7 với các số tự nhiên nhỏ hơn 10.</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 35</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_10')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_10" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <strong>Đáp án tác giả viết sách (Trang 101):</strong>
            <p>Chương trình có thể viết như sau:</p>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono rounded mt-1 overflow-x-auto">print("Bảng nhân 7 với các số nhỏ hơn 10")
print("7x1=", 7*1)
print("7x2=", 7*2)
print("7x3=", 7*3)
print("7x4=", 7*4)
print("7x5=", 7*5)
print("7x6=", 7*6)
print("7x7=", 7*7)
print("7x8=", 7*8)
print("7x9=", 7*9)</pre>
          </div>
        </div>

      </div>

      <div class="text-right border-t pt-4 mt-6">
        <button onclick="toggleSectionDone('sec-sbt')" class="btn-mark px-4 py-2 rounded-xl text-xs font-bold border border-slate-300 bg-slate-100 hover:bg-emerald-600 hover:text-white transition flex items-center gap-1.5 ml-auto">
          <i class="ph-bold ph-check-circle text-base"></i> <span>Đánh dấu đã xem</span>
        </button>
      </div>
    </section>
'''

# Insert Section 8 before </main>
content = content.replace("  </main>", sec8_html + "\n  </main>")

# 3. Update JavaScript to support toggleSbtAnswer and totalSections = 8
old_js_start = "    const completedSections = new Set();\n    const totalSections = 7;"
new_js_start = """    const completedSections = new Set();
    const totalSections = 8;

    function toggleSbtAnswer(ansId) {
      const el = document.getElementById(ansId);
      if (el) el.classList.toggle('hidden');
    }"""

content = content.replace(old_js_start, new_js_start)

with open(html_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated HTML with Section 8 successfully!")
