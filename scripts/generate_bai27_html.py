# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 27: Tham số của hàm
Bao gồm đầy đủ 8 mục sư phạm, trình giả lập terminal, bài tập ghép cặp, điền khuyết,
trắc nghiệm 3 dạng chuẩn BGD, và Mục 8 chứa toàn bộ 12 bài tập SBT kèm lời giải thuật toán.
"""

import os

def generate_html():
    html_content = '''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Môn Tin học 10 - Bài 27: Tham số của hàm | VietTeach</title>
  <!-- Tailwind CSS CDN -->
  <script src="https://cdn.tailwindcss.com"></script>
  <!-- Phosphor Icons CDN -->
  <script src="https://unpkg.com/@phosphor-icons/web"></script>
  <!-- Google Fonts Inter & Fira Code -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;500;600&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <style>
    body { font-family: 'Inter', sans-serif; }
    code, pre, .terminal-font { font-family: 'Fira Code', monospace; }
    .study-card { transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1); }
    .study-card:hover { transform: translateY(-2px); }
    .section-completed { border-color: #10b981 !important; }
  </style>
</head>
<body class="bg-slate-50 text-slate-800 antialiased min-h-screen flex flex-col">

  <!-- TOP APP BAR -->
  <header class="sticky top-0 z-50 bg-white/95 backdrop-blur border-b border-slate-200">
    <div class="max-w-5xl mx-auto px-4 h-16 flex items-center justify-between">
      <div class="flex items-center gap-3">
        <a href="../../index.html" class="w-9 h-9 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-600 flex items-center justify-center transition">
          <i class="ph-bold ph-arrow-left text-lg"></i>
        </a>
        <div>
          <span class="text-[11px] font-bold uppercase tracking-wider text-emerald-700 bg-emerald-50 px-2 py-0.5 rounded-full">
            Tin học 10 • Chủ đề 5
          </span>
          <h1 class="text-sm md:text-base font-bold text-slate-900 leading-tight">
            Bài 27: Tham số của hàm
          </h1>
        </div>
      </div>
      <div class="flex items-center gap-3 text-xs">
        <div class="hidden sm:flex flex-col items-end">
          <span class="text-[11px] text-slate-500 font-medium">Tiến độ bài học</span>
          <span id="progress-text" class="font-bold text-emerald-700">0/8 mục (0%)</span>
        </div>
        <div class="w-20 md:w-28 h-2 bg-slate-100 rounded-full overflow-hidden border border-slate-200">
          <div id="progress-bar" class="h-full bg-emerald-600 transition-all duration-300 w-0"></div>
        </div>
      </div>
    </div>
  </header>

  <!-- QUICK NAVIGATION BAR -->
  <nav class="bg-slate-100/90 border-b border-slate-200 text-xs overflow-x-auto py-2 px-4 sticky top-16 z-40 backdrop-blur">
    <div class="max-w-5xl mx-auto flex gap-2 whitespace-nowrap">
      <a href="#sec-objectives" class="px-2.5 py-1 rounded-lg bg-white shadow-sm border border-slate-200 hover:bg-emerald-50 hover:text-emerald-700 font-medium transition">1. Mục tiêu</a>
      <a href="#sec-warmup" class="px-2.5 py-1 rounded-lg bg-white shadow-sm border border-slate-200 hover:bg-emerald-50 hover:text-emerald-700 font-medium transition">2. Khởi động</a>
      <a href="#sec-knowledge" class="px-2.5 py-1 rounded-lg bg-white shadow-sm border border-slate-200 hover:bg-emerald-50 hover:text-emerald-700 font-medium transition">3. Khám phá</a>
      <a href="#sec-simulator" class="px-2.5 py-1 rounded-lg bg-white shadow-sm border border-slate-200 hover:bg-emerald-50 hover:text-emerald-700 font-medium transition">4. Trình giả lập Shell</a>
      <a href="#sec-interactive" class="px-2.5 py-1 rounded-lg bg-white shadow-sm border border-slate-200 hover:bg-emerald-50 hover:text-emerald-700 font-medium transition">5. Ghép cặp & Điền khuyết</a>
      <a href="#sec-quiz" class="px-2.5 py-1 rounded-lg bg-white shadow-sm border border-slate-200 hover:bg-emerald-50 hover:text-emerald-700 font-medium transition">6. Trắc nghiệm GDPT 2018</a>
      <a href="#sec-practice" class="px-2.5 py-1 rounded-lg bg-white shadow-sm border border-slate-200 hover:bg-emerald-50 hover:text-emerald-700 font-medium transition">7. Thực hành phòng máy</a>
      <a href="#sec-sbt" class="px-2.5 py-1 rounded-lg bg-emerald-600 text-white font-bold shadow-sm hover:bg-emerald-700 transition">8. Bài tập về nhà (SBT)</a>
    </div>
  </nav>

  <!-- MAIN CONTAINER -->
  <main class="max-w-5xl mx-auto px-4 py-8 flex-1 space-y-8">

    <!-- 1. MỤC TIÊU BÀI HỌC -->
    <section id="sec-objectives" class="study-card bg-white border border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm transition-all duration-300">
      <div class="flex items-center justify-between mb-4 border-b pb-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-xl">
            🎯
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">1. Mục tiêu bài học (Yêu cầu cần đạt)</h2>
            <p class="text-xs text-slate-500">Chuẩn chương trình Giáo dục phổ thông 2018</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="grid md:grid-cols-3 gap-4 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
          <div class="flex items-center gap-2 font-bold text-emerald-800">
            <i class="ph-fill ph-book-open text-base text-emerald-600"></i> Về kiến thức
          </div>
          <ul class="list-disc list-inside space-y-1.5 text-slate-600">
            <li>Phân biệt chính xác giữa Tham số (Parameters) và Đối số (Arguments).</li>
            <li>Nắm vững cơ chế truyền đối số theo vị trí (Positional Arguments).</li>
            <li>Hiểu rõ hàm không giới hạn số lượng tham số trong Python (SBT 27.1).</li>
            <li>Nắm vững cách xây dựng các hàm toán học: tính BMI, đổi nhiệt độ C sang K, hàm dấu sign(x), hàm số nguyên tố prime(n), thuật toán Euclid UCLN(m, n).</li>
          </ul>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
          <div class="flex items-center gap-2 font-bold text-emerald-800">
            <i class="ph-fill ph-wrench text-base text-emerald-600"></i> Về năng lực
          </div>
          <ul class="list-disc list-inside space-y-1.5 text-slate-600">
            <li>Truyền đúng số lượng, kiểu dữ liệu và thứ tự của đối số khi gọi hàm.</li>
            <li>Cài đặt thuật toán Euclid tìm ước chung lớn nhất và đếm cặp số nguyên tố cùng nhau.</li>
            <li>Tối ưu hoá hàm kiểm tra số nguyên tố và tìm số nguyên tố nhỏ nhất &gt;= n.</li>
            <li>Tự gỡ lỗi khi gặp các lỗi về đối số như <code>TypeError: missing positional argument</code>.</li>
          </ul>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
          <div class="flex items-center gap-2 font-bold text-emerald-800">
            <i class="ph-fill ph-heart text-base text-emerald-600"></i> Về phẩm chất
          </div>
          <ul class="list-disc list-inside space-y-1.5 text-slate-600">
            <li>Ý thức thiết kế hàm tổng quát, linh hoạt nhận dữ liệu đầu vào.</li>
            <li>Tư duy cẩn trọng, tỉ mỉ khi đối sánh thứ tự truyền dữ liệu vào hàm.</li>
            <li>Tinh thần kiên trì thử nghiệm các thuật toán số học cổ điển và hiện đại.</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- 2. KHỞI ĐỘNG -->
    <section id="sec-warmup" class="study-card bg-white border border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm">
      <div class="flex items-center gap-3 mb-4 border-b pb-3">
        <div class="w-10 h-10 rounded-xl bg-amber-100 text-amber-700 flex items-center justify-center font-bold text-xl">
          🚀
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">2. Hoạt động Khởi động</h2>
          <p class="text-xs text-slate-500">Tình huống thực tế: Thứ tự truyền đối số</p>
        </div>
      </div>

      <div class="bg-amber-50/70 border border-amber-200 rounded-xl p-5 mb-5 space-y-3">
        <h3 class="text-sm font-bold text-amber-900 flex items-center gap-2">
          <i class="ph-bold ph-lightbulb"></i> Bài toán logic (SBT 27.3): Đoán kết quả in ra
        </h3>
        <p class="text-xs md:text-sm text-slate-700 leading-relaxed">
          Quan sát đoạn chương trình Python sau:
        </p>
        <pre class="bg-slate-900 text-emerald-400 p-3 rounded-xl font-mono text-xs">def func(m, n):
    return 3 * m + n

m = 10
n = 1
print(func(n, m))</pre>
        <p class="text-xs md:text-sm text-slate-700 leading-relaxed">
          Khi gọi <code>func(n, m)</code>, kết quả in ra màn hình là <strong>31</strong> hay <strong>13</strong>? Giá trị của biến <code>n</code> (là 1) bên ngoài sẽ được truyền vào tham số nào của hàm?
        </p>
      </div>

      <div class="p-4 bg-slate-50 rounded-xl border border-slate-200">
        <p class="text-xs md:text-sm font-semibold text-slate-800 mb-3">
          Câu hỏi tương tác: Trong lời gọi func(n, m), giá trị của biến n (bằng 1) sẽ được gán vào tham số nào?
        </p>
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs md:text-sm" id="warmup-options">
          <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg bg-white border border-slate-200 hover:border-slate-300 transition">
            A. Gán vào tham số n (vì cùng tên chữ cái n)
          </button>
          <button onclick="checkWarmupAnswer(this, true)" class="p-3 text-left rounded-lg bg-white border border-slate-200 hover:border-slate-300 transition font-medium">
            B. Gán vào tham số m (vì n nằm ở vị trí đối số thứ nhất)
          </button>
          <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg bg-white border border-slate-200 hover:border-slate-300 transition">
            C. Gán đồng thời vào cả hai tham số
          </button>
          <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg bg-white border border-slate-200 hover:border-slate-300 transition">
            D. Chương trình báo lỗi vì trùng tên biến
          </button>
        </div>
        <div id="warmup-feedback" class="hidden mt-3 p-3 rounded-lg text-xs leading-relaxed"></div>
      </div>
    </section>

    <!-- 3. KHÁM PHÁ KIẾN THỨC -->
    <section id="sec-knowledge" class="study-card bg-white border border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm">
      <div class="flex items-center gap-3 mb-6 border-b pb-3">
        <div class="w-10 h-10 rounded-xl bg-blue-100 text-blue-700 flex items-center justify-center font-bold text-xl">
          💡
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">3. Khám phá kiến thức cốt lõi</h2>
          <p class="text-xs text-slate-500">Tham số, đối số và các thuật toán số học kinh điển</p>
        </div>
      </div>

      <div class="space-y-6 text-xs md:text-sm">
        <!-- 3.1. Tham số vs Đối số -->
        <div class="border border-slate-200 rounded-xl p-5 bg-slate-50/50">
          <h3 class="text-base font-bold text-slate-900 mb-2 flex items-center gap-2">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white flex items-center justify-center text-xs">1</span>
            Phân biệt Tham số (Parameter) và Đối số (Argument)
          </h3>
          <div class="grid md:grid-cols-2 gap-4 my-3">
            <div class="p-4 rounded-xl bg-white border border-slate-200 space-y-2">
              <h4 class="font-bold text-emerald-800 flex items-center gap-1.5 text-xs">
                <i class="ph-bold ph-tray"></i> Tham số (Parameter)
              </h4>
              <p class="text-slate-600 text-xs leading-relaxed">
                Là các biến được liệt kê trong cặp ngoặc đơn khi <strong>khai báo định nghĩa hàm</strong>. Đóng vai trò như vật chứa để nhận dữ liệu từ bên ngoài gửi vào.<br>
                <em>Hàm có thể có 0 tham số hoặc bao nhiêu tham số tuỳ ý không hạn chế (SBT 27.1).</em>
              </p>
              <div class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-[11px]">
                def f(x, y):  # x, y là tham số
              </div>
            </div>
            <div class="p-4 rounded-xl bg-white border border-slate-200 space-y-2">
              <h4 class="font-bold text-blue-800 flex items-center gap-1.5 text-xs">
                <i class="ph-bold ph-paper-plane"></i> Đối số (Argument)
              </h4>
              <p class="text-slate-600 text-xs leading-relaxed">
                Là giá trị thực tế (hằng số, giá trị của biến, biểu thức) được đưa vào hàm <strong>khi gọi hàm</strong> (SBT 27.2).<br>
                <em>Số lượng đối số khi gọi hàm phải BẰNG số lượng tham số trong khai báo.</em>
              </p>
              <div class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-[11px]">
                kq = f(5, a + 1)  # 5, a+1 là đối số
              </div>
            </div>
          </div>
        </div>

        <!-- 3.2. Truyền đối số theo vị trí -->
        <div class="border border-slate-200 rounded-xl p-5 bg-slate-50/50">
          <h3 class="text-base font-bold text-slate-900 mb-2 flex items-center gap-2">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white flex items-center justify-center text-xs">2</span>
            Cơ chế truyền đối số theo vị trí (Positional Arguments)
          </h3>
          <p class="text-slate-600 mb-3 leading-relaxed">
            Mặc định trong Python, đối số được truyền vào tham số hoàn toàn theo <strong>thứ tự vị trí từ trái sang phải</strong>.
          </p>
          <div class="bg-slate-900 text-slate-200 p-4 rounded-xl font-mono text-xs leading-relaxed space-y-1">
            <p class="text-emerald-400"><span class="text-amber-400">def</span> func(m, n):</p>
            <p class="text-emerald-400">&nbsp;&nbsp;&nbsp;&nbsp;<span class="text-amber-400">return</span> 3 * m + n</p>
            <p class="text-slate-400 mt-2"># Gọi func(1, 10): 1 truyền vào m, 10 truyền vào n -> 3*1 + 10 = 13</p>
            <p class="text-slate-400"># Gọi func(10, 1): 10 truyền vào m, 1 truyền vào n -> 3*10 + 1 = 31</p>
          </div>
        </div>

        <!-- 3.3. Các hàm ứng dụng và thuật toán kinh điển -->
        <div class="border border-slate-200 rounded-xl p-5 bg-slate-50/50">
          <h3 class="text-base font-bold text-slate-900 mb-2 flex items-center gap-2">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white flex items-center justify-center text-xs">3</span>
            Hệ thống các hàm thuật toán cốt lõi trong SBT Tin học 10
          </h3>
          <div class="grid md:grid-cols-3 gap-3">
            <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-1.5">
              <span class="font-bold text-emerald-800 text-xs">Hàm tính BMI (SBT 27.5):</span>
              <pre class="bg-slate-900 text-emerald-400 p-2 rounded text-[11px] font-mono">def bmi(m, h):
    return m / (h * h)</pre>
              <p class="text-[11px] text-slate-500">m: cân nặng (kg), h: chiều cao (m).</p>
            </div>
            <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-1.5">
              <span class="font-bold text-blue-800 text-xs">Hàm prime(n) (SBT 27.8):</span>
              <pre class="bg-slate-900 text-emerald-400 p-2 rounded text-[11px] font-mono">def prime(n):
    if n < 2: return False
    for k in range(2, int(n**0.5)+1):
        if n % k == 0: return False
    return True</pre>
              <p class="text-[11px] text-slate-500">Kiểm tra số nguyên tố tối ưu O(√n).</p>
            </div>
            <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-1.5">
              <span class="font-bold text-purple-800 text-xs">Thuật toán Euclid (SBT 27.9):</span>
              <pre class="bg-slate-900 text-emerald-400 p-2 rounded text-[11px] font-mono">def UCLN(m, n):
    while n != 0:
        m, n = n, m % n
    return m</pre>
              <p class="text-[11px] text-slate-500">Tìm ước chung lớn nhất nhanh chóng.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 4. TRÌNH GIẢ LẬP PYTHON SHELL -->
    <section id="sec-simulator" class="study-card bg-white border border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm">
      <div class="flex items-center gap-3 mb-4 border-b pb-3">
        <div class="w-10 h-10 rounded-xl bg-slate-900 text-emerald-400 flex items-center justify-center font-bold text-xl">
          <i class="ph-bold ph-terminal-window"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">4. Trình mô phỏng Python Shell (Interactive Terminal)</h2>
          <p class="text-xs text-slate-500">Thử nghiệm truyền đối số, tính toán BMI và thuật toán số học</p>
        </div>
      </div>

      <!-- SAMPLES BUTTONS -->
      <div class="flex flex-wrap gap-2 mb-4 text-xs">
        <button onclick="loadSampleCode(1)" class="px-3 py-1.5 bg-slate-100 hover:bg-emerald-100 hover:text-emerald-800 rounded-lg border border-slate-200 font-medium transition">
          Mẫu 1: Truyền đối số vị trí (SBT 27.3)
        </button>
        <button onclick="loadSampleCode(2)" class="px-3 py-1.5 bg-slate-100 hover:bg-emerald-100 hover:text-emerald-800 rounded-lg border border-slate-200 font-medium transition">
          Mẫu 2: Tính BMI & Đổi nhiệt độ (SBT 27.5, 27.6)
        </button>
        <button onclick="loadSampleCode(3)" class="px-3 py-1.5 bg-slate-100 hover:bg-emerald-100 hover:text-emerald-800 rounded-lg border border-slate-200 font-medium transition">
          Mẫu 3: Kiểm tra nguyên tố & Số tiếp theo (SBT 27.8, 27.11)
        </button>
        <button onclick="loadSampleCode(4)" class="px-3 py-1.5 bg-slate-100 hover:bg-emerald-100 hover:text-emerald-800 rounded-lg border border-slate-200 font-medium transition">
          Mẫu 4: Euclid UCLN & Coprime (SBT 27.9, 27.10)
        </button>
      </div>

      <!-- TERMINAL BOX -->
      <div class="bg-slate-900 rounded-xl overflow-hidden shadow-inner border border-slate-800">
        <div class="bg-slate-800/80 px-4 py-2 flex items-center justify-between text-xs text-slate-400 border-b border-slate-700/50">
          <div class="flex items-center gap-2">
            <span class="w-3 h-3 rounded-full bg-rose-500 inline-block"></span>
            <span class="w-3 h-3 rounded-full bg-amber-500 inline-block"></span>
            <span class="w-3 h-3 rounded-full bg-emerald-500 inline-block"></span>
            <span class="ml-2 font-mono text-slate-300">python3_parameters_demo.py</span>
          </div>
          <button onclick="runCode()" class="bg-emerald-600 hover:bg-emerald-500 text-white font-bold px-3 py-1 rounded-md text-xs transition flex items-center gap-1 shadow-sm">
            <i class="ph-bold ph-play"></i> Chạy mã lệnh
          </button>
        </div>
        <div class="p-4 grid md:grid-cols-2 gap-4 text-xs font-mono">
          <div>
            <label class="block text-slate-400 text-[11px] mb-1.5 font-bold uppercase tracking-wider">Mã nguồn Python:</label>
            <textarea id="code-input" class="w-full h-56 bg-slate-950 text-slate-100 p-3 rounded-lg border border-slate-800 focus:outline-none focus:border-emerald-500 resize-none font-mono text-xs leading-relaxed" spellcheck="false"></textarea>
          </div>
          <div>
            <label class="block text-slate-400 text-[11px] mb-1.5 font-bold uppercase tracking-wider">Màn hình Console:</label>
            <div id="code-output" class="w-full h-56 bg-slate-950 text-emerald-400 p-3 rounded-lg border border-slate-800 overflow-y-auto whitespace-pre-wrap font-mono text-xs leading-relaxed">Nhấn 'Chạy mã lệnh' để xem kết quả...</div>
          </div>
        </div>
      </div>
    </section>

    <!-- 5. BÀI TẬP GHÉP CẶP & ĐIỀN KHUYẾT TƯƠNG TÁC -->
    <section id="sec-interactive" class="study-card bg-white border border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm space-y-8">
      <div class="flex items-center gap-3 border-b pb-3">
        <div class="w-10 h-10 rounded-xl bg-purple-100 text-purple-700 flex items-center justify-center font-bold text-xl">
          🧩
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">5. Luyện tập tương tác nhanh</h2>
          <p class="text-xs text-slate-500">Khắc sâu kiến thức về tham số, đối số và thuật toán</p>
        </div>
      </div>

      <!-- GHÉP CẶP -->
      <div>
        <h3 class="text-sm font-bold text-slate-900 mb-3 flex items-center gap-2">
          <i class="ph-bold ph-arrows-left-right text-emerald-600"></i> Bài tập 1: Ghép nối thuật ngữ và ý nghĩa
        </h3>
        <p class="text-xs text-slate-600 mb-3">Nhấp chọn một mục ở cột trái rồi nhấp chọn định nghĩa đúng ở cột phải:</p>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs" id="matching-container">
          <div class="space-y-2" id="left-col">
            <button onclick="selectLeft(this, 'param')" class="match-left w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 font-mono transition">
              1. Tham số (Parameter)
            </button>
            <button onclick="selectLeft(this, 'arg')" class="match-left w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 font-mono transition">
              2. Đối số (Argument)
            </button>
            <button onclick="selectLeft(this, 'coprime')" class="match-left w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 font-mono transition">
              3. Nguyên tố cùng nhau
            </button>
            <button onclick="selectLeft(this, 'typeerr')" class="match-left w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 font-mono transition">
              4. TypeError khi gọi hàm
            </button>
          </div>
          <div class="space-y-2" id="right-col">
            <button onclick="selectRight(this, 'arg')" class="match-right w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 transition">
              A. Dữ liệu thực tế đưa vào hàm khi gọi hàm (SBT 27.2).
            </button>
            <button onclick="selectRight(this, 'param')" class="match-right w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 transition">
              B. Biến được liệt kê trong khai báo định nghĩa hàm.
            </button>
            <button onclick="selectRight(this, 'typeerr')" class="match-right w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 transition">
              C. Xảy ra khi số lượng đối số truyền vào không khớp số tham số.
            </button>
            <button onclick="selectRight(this, 'coprime')" class="match-right w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 transition">
              D. Hai số tự nhiên có ước chung lớn nhất UCLN bằng 1 (SBT 27.10).
            </button>
          </div>
        </div>
        <div id="matching-feedback" class="mt-3 p-3 rounded-lg text-xs hidden"></div>
      </div>

      <!-- ĐIỀN KHUYẾT -->
      <div class="border-t border-slate-100 pt-6">
        <h3 class="text-sm font-bold text-slate-900 mb-2 flex items-center gap-2">
          <i class="ph-bold ph-pencil-simple text-blue-600"></i> Bài tập 2: Điền từ khoá thích hợp vào chỗ trống
        </h3>
        <p class="text-xs text-slate-600 mb-3">Điền các từ thích hợp (<code>không hạn chế</code>, <code>vị trí</code>, <code>đối số</code>) vào các câu dưới đây:</p>
        <div class="space-y-3 text-xs md:text-sm">
          <div class="p-3 bg-slate-50 rounded-lg border border-slate-200">
            1. Hàm tự định nghĩa trong Python có thể có 
            <input type="text" id="blank-1" class="w-36 px-2 py-0.5 border border-slate-300 rounded font-mono text-center focus:border-emerald-500 focus:outline-none" placeholder="..."> tham số.
          </div>
          <div class="p-3 bg-slate-50 rounded-lg border border-slate-200">
            2. Khi gọi hàm, dữ liệu được truyền vào hàm được gọi là 
            <input type="text" id="blank-2" class="w-24 px-2 py-0.5 border border-slate-300 rounded font-mono text-center focus:border-emerald-500 focus:outline-none" placeholder="...">.
          </div>
          <div class="p-3 bg-slate-50 rounded-lg border border-slate-200">
            3. Thứ tự truyền dữ liệu từ ngoài vào tham số trong Python được thực hiện theo 
            <input type="text" id="blank-3" class="w-24 px-2 py-0.5 border border-slate-300 rounded font-mono text-center focus:border-emerald-500 focus:outline-none" placeholder="..."> từ trái sang phải.
          </div>
        </div>
        <button onclick="checkFillBlanks()" class="mt-3 px-4 py-2 bg-emerald-600 hover:bg-emerald-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5 shadow-sm">
          <i class="ph-bold ph-check"></i> Kiểm tra đáp án điền khuyết
        </button>
        <div id="fill-feedback" class="mt-3 p-3 rounded-lg text-xs hidden"></div>
      </div>
    </section>

    <!-- 6. TRẮC NGHIỆM 3 DẠNG THỨC GDPT 2018 -->
    <section id="sec-quiz" class="study-card bg-white border border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b pb-3">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-xl">
          📝
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">6. Kiểm tra trắc nghiệm 3 dạng thức GDPT 2018</h2>
          <p class="text-xs text-slate-500">Đầy đủ Dạng 1 (Nhiều lựa chọn), Dạng 2 (Đúng/Sai) và Dạng 3 (Trả lời ngắn)</p>
        </div>
      </div>

      <!-- DẠNG 1: NHIỀU LỰA CHỌN -->
      <div class="space-y-4">
        <div class="flex items-center gap-2 text-xs font-bold text-emerald-800 uppercase tracking-wider">
          <span class="w-2 h-2 rounded-full bg-emerald-500"></span> Phần 1: Câu hỏi nhiều lựa chọn (SBT 27.1 & 27.3)
        </div>

        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 text-xs md:text-sm space-y-2.5">
          <p class="font-semibold text-slate-900">Câu 1 (SBT 27.1): Hàm tự định nghĩa trong Python có thể có bao nhiêu tham số?</p>
          <div class="space-y-1.5">
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q1" value="A" class="text-emerald-600"> A. 0
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q1" value="B" class="text-emerald-600"> B. 1
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q1" value="C" class="text-emerald-600"> C. 2
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q1" value="D" class="text-emerald-600"> D. Không hạn chế
            </label>
          </div>
        </div>

        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 text-xs md:text-sm space-y-2.5">
          <p class="font-semibold text-slate-900">Câu 2 (SBT 27.3): Cho hàm def func(m, n): return 3*m + n. Thực hiện các lệnh: m = 10; n = 1; print(func(n, m)). Kết quả in ra là:</p>
          <div class="space-y-1.5">
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q2" value="A" class="text-emerald-600"> A. 13
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q2" value="B" class="text-emerald-600"> B. 31
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q2" value="C" class="text-emerald-600"> C. 30
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q2" value="D" class="text-emerald-600"> D. Báo lỗi cú pháp
            </label>
          </div>
        </div>
      </div>

      <!-- DẠNG 2: ĐÚNG / SAI -->
      <div class="space-y-4 pt-4 border-t border-slate-100">
        <div class="flex items-center gap-2 text-xs font-bold text-blue-800 uppercase tracking-wider">
          <span class="w-2 h-2 rounded-full bg-blue-500"></span> Phần 2: Câu hỏi Đúng/Sai (Mỗi ý chọn Đúng hoặc Sai)
        </div>

        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 text-xs md:text-sm space-y-3">
          <p class="font-semibold text-slate-900">Câu 3: Xét các phát biểu sau về tham số và đối số trong Python:</p>
          <div class="space-y-2">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>a) Khi gọi hàm, số lượng đối số bắt buộc phải bằng chính xác số lượng tham số khai báo.</span>
              <div class="flex gap-3">
                <label><input type="radio" name="q3_a" value="T"> Đúng</label>
                <label><input type="radio" name="q3_a" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>b) Tên của biến dùng làm đối số bắt buộc phải trùng với tên tham số của hàm.</span>
              <div class="flex gap-3">
                <label><input type="radio" name="q3_b" value="T"> Đúng</label>
                <label><input type="radio" name="q3_b" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>c) Dữ liệu truyền vào hàm khi gọi hàm được gọi là đối số (Argument).</span>
              <div class="flex gap-3">
                <label><input type="radio" name="q3_c" value="T"> Đúng</label>
                <label><input type="radio" name="q3_c" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>d) Hàm kiểm tra số nguyên tố prime(n) có thể nhận đối số là số thực float hoặc chuỗi str mà không bị lỗi kiểu.</span>
              <div class="flex gap-3">
                <label><input type="radio" name="q3_d" value="T"> Đúng</label>
                <label><input type="radio" name="q3_d" value="F"> Sai</label>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- DẠNG 3: TRẢ LỜI NGẮN -->
      <div class="space-y-4 pt-4 border-t border-slate-100">
        <div class="flex items-center gap-2 text-xs font-bold text-purple-800 uppercase tracking-wider">
          <span class="w-2 h-2 rounded-full bg-purple-500"></span> Phần 3: Câu hỏi Trả lời ngắn (SBT 27.4)
        </div>

        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 text-xs md:text-sm space-y-2">
          <p class="font-semibold text-slate-900">Câu 4 (SBT 27.4): Cho đoạn chương trình sau:</p>
          <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg text-xs font-mono">def f(x, y):
    z = x + y
    return x * y * z

print(f(1, 4))</pre>
          <p class="text-slate-700">Giá trị số nguyên hiển thị trên màn hình là bao nhiêu?</p>
          <div class="flex items-center gap-2 mt-2">
            <span class="text-xs text-slate-500">Đáp số:</span>
            <input type="text" id="q4_input" class="w-24 px-3 py-1 border border-slate-300 rounded font-mono font-bold text-slate-900 text-center focus:border-emerald-500 focus:outline-none" placeholder="...">
          </div>
        </div>
      </div>

      <!-- SUBMIT QUIZ BUTTON -->
      <div class="pt-4 flex items-center justify-between">
        <button onclick="submitFullQuiz()" class="px-5 py-2.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs md:text-sm font-bold shadow transition flex items-center gap-2">
          <i class="ph-bold ph-paper-plane-tilt"></i> Nộp bài trắc nghiệm
        </button>
        <div id="quiz-total-score" class="text-sm font-bold text-slate-900 hidden"></div>
      </div>
      <div id="quiz-explanation" class="hidden p-4 rounded-xl text-xs space-y-2 border"></div>
    </section>

    <!-- 7. NHIỆM VỤ THỰC HÀNH TẠI PHÒNG MÁY -->
    <section id="sec-practice" class="study-card bg-white border border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm">
      <div class="flex items-center gap-3 mb-4 border-b pb-3">
        <div class="w-10 h-10 rounded-xl bg-amber-100 text-amber-700 flex items-center justify-center font-bold text-xl">
          💻
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">7. Thực hành tại phòng máy (Hands-on Lab)</h2>
          <p class="text-xs text-slate-500">Cài đặt ứng dụng tính BMI và thuật toán số học</p>
        </div>
      </div>

      <div class="grid md:grid-cols-2 gap-4 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-emerald-800 flex items-center gap-2">
            <i class="ph-bold ph-heartbeat"></i> Nhiệm vụ 1: Đánh giá thể trạng BMI học sinh
          </div>
          <p class="text-slate-600 leading-relaxed">
            1. Cài đặt hàm <code>bmi(m, h)</code> nhận cân nặng (kg) và chiều cao (m).<br>
            2. Nhập họ tên, khối lượng và chiều cao từ bàn phím.<br>
            3. Phân loại và in thông báo: 'Bạn gầy' (&lt;18), 'Bạn bình thường' (18-25), 'Bạn bị béo phì' (&gt;25).<br>
            4. Lưu tệp: <code>bai27_bmi.py</code> và chạy kiểm thử.
          </p>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-blue-800 flex items-center gap-2">
            <i class="ph-bold ph-cpu"></i> Nhiệm vụ 2: Thuật toán Euclid & Số nguyên tố
          </div>
          <p class="text-slate-600 leading-relaxed">
            1. Cài đặt hàm <code>prime(n)</code> kiểm tra số nguyên tố và hàm tìm số nguyên tố nhỏ nhất &gt;= n.<br>
            2. Cài đặt hàm <code>UCLN(m, n)</code> theo thuật toán Euclid.<br>
            3. Đếm số lượng các số nguyên tố cùng nhau với số tự nhiên n từ 1 đến n.<br>
            4. Lưu tệp: <code>bai27_sohoc.py</code>.
          </p>
        </div>
      </div>
    </section>

    <!-- 8. BÀI TẬP VỀ NHÀ (SBT) -->
    <section id="sec-sbt" class="study-card bg-white border border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b pb-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-600 text-white flex items-center justify-center font-bold text-xl">
            📚
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">8. Bài tập về nhà (SBT Tin học 10 KNTT)</h2>
            <p class="text-xs text-slate-500">Toàn bộ 12 bài tập Bài 27 (Trang 55-57) • Có gợi ý & lời giải chi tiết của tác giả SGK</p>
          </div>
        </div>
        <span class="text-xs font-bold px-2.5 py-1 bg-emerald-50 text-emerald-700 rounded-full border border-emerald-200">
          Trang 126 - 127 SBT
        </span>
      </div>

      <div class="space-y-4 text-xs md:text-sm">

        <!-- SBT 27.1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 27.1 (Trang 55 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Số lượng tham số</span>
          </div>
          <p class="text-slate-800">Hàm tự định nghĩa trong Python có thể có bao nhiêu tham số?</p>
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-slate-600">
            <div>A. 0.</div>
            <div>B. 1.</div>
            <div>C. 2.</div>
            <div>D. Không hạn chế.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_1')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_1" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 126):</strong> <strong>D. Không hạn chế.</strong></p>
            <p><strong>Giải thích:</strong> Python không giới hạn số lượng tham số trong khai báo hàm def.</p>
          </div>
        </div>

        <!-- SBT 27.2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 27.2 (Trang 55 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Khái niệm đối số</span>
          </div>
          <p class="text-slate-800">Khi gọi hàm, dữ liệu được truyền vào hàm được gọi là gì?</p>
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-slate-600">
            <div>A. Tham số.</div>
            <div>B. Hiệu số.</div>
            <div>C. Đối số.</div>
            <div>D. Hàm số.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_2')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_2" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 126):</strong> <strong>C. Đối số.</strong></p>
            <p><strong>Giải thích:</strong> Dữ liệu truyền vào hàm khi gọi thực thi được gọi là Đối số (arguments).</p>
          </div>
        </div>

        <!-- SBT 27.3 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 27.3 (Trang 55 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Truyền theo vị trí</span>
          </div>
          <p class="text-slate-800">Hàm func(m, n) được định nghĩa như sau:</p>
          <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">def func(m, n):
    return 3 * m + n</pre>
          <p class="text-slate-800">Giả sử thực hiện các lệnh: <code>m = 10; n = 1; print(func(n, m))</code>. Kết quả in ra số nào?</p>
          <button onclick="toggleSbtAnswer('sbt_ans_3')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_3" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 126):</strong> <strong>13.</strong></p>
            <p><strong>Giải thích:</strong> Hàm trả lại giá trị 3 * 1 + 10 = 13 (vì đối số n=1 truyền vào tham số m, đối số m=10 truyền vào tham số n).</p>
          </div>
        </div>

        <!-- SBT 27.4 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 27.4 (Trang 56 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Tính toán giá trị trả về</span>
          </div>
          <p class="text-slate-800">Đoạn chương trình sau sẽ in ra số nào?</p>
          <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">def f(x, y):
    z = x + y
    return x * y * z

f(1, 4)</pre>
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-slate-600">
            <div>A. 10.</div>
            <div>B. 18.</div>
            <div>C. 20.</div>
            <div>D. 30.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_4')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_4" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 126):</strong> <strong>C. 20.</strong></p>
            <p><strong>Giải thích:</strong> z = 1 + 4 = 5. Kết quả = 1 * 4 * 5 = 20.</p>
          </div>
        </div>

        <!-- SBT 27.5 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 27.5 (Trang 56 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Hàm tính BMI</span>
          </div>
          <p class="text-slate-800">Chỉ số sức khoẻ BMI = m / (h^2), trong đó m là khối lượng (kg), h là chiều cao (m). Viết hàm số tính chỉ số BMI theo các tham số m, h.</p>
          <button onclick="toggleSbtAnswer('sbt_ans_5')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_5" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-2">
            <p><strong>Đáp án tác giả SGK (Trang 126):</strong></p>
            <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">def bmi(m, h):
    return m / (h * h)</pre>
          </div>
        </div>

        <!-- SBT 27.6 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 27.6 (Trang 56 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Thủ tục convertCK()</span>
          </div>
          <p class="text-slate-800">Cho công thức Tk = Tc + 273.15. Viết thủ tục convertCK() yêu cầu nhập Tc từ màn hình và in ra Tk tính theo K.</p>
          <button onclick="toggleSbtAnswer('sbt_ans_6')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_6" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-2">
            <p><strong>Đáp án tác giả SGK (Trang 126):</strong></p>
            <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">def convertCK():
    Tc = int(input("Nhập giá trị nhiệt độ tính theo Celsius: "))
    Tk = Tc + 273.15
    print("Nhiệt độ trên tính theo Kelvin là:", round(Tk))</pre>
          </div>
        </div>

        <!-- SBT 27.7 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 27.7 (Trang 56 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Hàm dấu sign(x)</span>
          </div>
          <p class="text-slate-800">Viết hàm số (hàm dấu) sign(x) trả lại 1 nếu x > 0, trả lại 0 nếu x == 0 và trả lại -1 nếu x < 0.</p>
          <button onclick="toggleSbtAnswer('sbt_ans_7')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_7" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-2">
            <p><strong>Đáp án tác giả SGK (Trang 126):</strong></p>
            <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">def sign(x):
    if x > 0:
        return 1
    elif x == 0:
        return 0
    else:
        return -1</pre>
          </div>
        </div>

        <!-- SBT 27.8 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 27.8 (Trang 56 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Hàm kiểm tra số nguyên tố</span>
          </div>
          <p class="text-slate-800">Viết hàm prime(n) trả về True nếu n là số nguyên tố, ngược lại trả về False (số âm, 0 và 1 không là số nguyên tố).</p>
          <button onclick="toggleSbtAnswer('sbt_ans_8')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_8" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-2">
            <p><strong>Đáp án tác giả SGK (Trang 126):</strong> Lời giải có trong SGK.</p>
            <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">def prime(n):
    if n < 2:
        return False
    for k in range(2, int(n**0.5) + 1):
        if n % k == 0:
            return False
    return True</pre>
          </div>
        </div>

        <!-- SBT 27.9 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 27.9 (Trang 56 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Hàm UCLN(m, n)</span>
          </div>
          <p class="text-slate-800">Viết hàm UCLN(m, n) để tính ước chung lớn nhất của hai số nguyên không âm m và n.</p>
          <button onclick="toggleSbtAnswer('sbt_ans_9')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_9" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-2">
            <p><strong>Đáp án tác giả SGK (Trang 126):</strong></p>
            <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">def UCLN(m, n):
    while m != n:
        if m > n:
            m = m - n
        else:
            n = n - m
    return m</pre>
          </div>
        </div>

        <!-- SBT 27.10 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 27.10 (Trang 56 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Đếm số nguyên tố cùng nhau</span>
          </div>
          <p class="text-slate-800">Viết chương trình nhập số tự nhiên n và đếm số các số nguyên tố cùng nhau với n trong khoảng từ 1 đến n (UCLN(i, n) == 1).</p>
          <button onclick="toggleSbtAnswer('sbt_ans_10')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_10" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-2">
            <p><strong>Đáp án tác giả SGK (Trang 127):</strong></p>
            <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">n = int(input("Nhập số tự nhiên n: "))
c = 0
for i in range(1, n + 1):
    if UCLN(i, n) == 1:
        c = c + 1
print(c)</pre>
          </div>
        </div>

        <!-- SBT 27.11 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 27.11 (Trang 56 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Số nguyên tố nhỏ nhất >= n</span>
          </div>
          <p class="text-slate-800">Viết chương trình nhập số tự nhiên n và in ra số nguyên tố nhỏ nhất không nhỏ hơn n (ví dụ nhập 10 -> in 11).</p>
          <button onclick="toggleSbtAnswer('sbt_ans_11')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_11" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-2">
            <p><strong>Đáp án tác giả SGK (Trang 127):</strong></p>
            <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">n = int(input("Nhập số tự nhiên n: "))
while not prime(n):
    n = n + 1
print(n)</pre>
          </div>
        </div>

        <!-- SBT 27.12 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 27.12 (Trang 57 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Đánh giá thể trạng BMI</span>
          </div>
          <p class="text-slate-800">Viết chương trình nhập họ tên, cân nặng (kg) và chiều cao (m). Sử dụng hàm bmi() để thông báo 'Bạn gầy' (BMI &lt; 18), 'Bạn bình thường' (18 &lt;= BMI &lt;= 25), hoặc 'Bạn bị béo phì' (BMI &gt; 25).</p>
          <button onclick="toggleSbtAnswer('sbt_ans_12')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_12" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-2">
            <p><strong>Đáp án tác giả SGK (Trang 127):</strong></p>
            <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">def bmi(m, h):
    return m / (h * h)

ten = input("Nhập họ tên: ")
mass = float(input("Nhập cân nặng: "))
h = float(input("Nhập chiều cao: "))
if bmi(mass, h) < 18:
    print(ten, "Bạn gầy")
elif bmi(mass, h) < 25:
    print(ten, "Bạn bình thường")
else:
    print(ten, "Bạn bị béo phì")</pre>
          </div>
        </div>

      </div>
    </section>

  </main>

  <!-- FOOTER -->
  <footer class="bg-white border-t border-slate-200 py-6 text-center text-xs text-slate-500">
    <div class="max-w-5xl mx-auto px-4 space-y-2">
      <p class="font-medium text-slate-700">Hệ sinh thái Giáo dục Số VietTeach • Tin học 10 GDPT 2018</p>
      <p>Sách giáo khoa & Sách bài tập: Kết nối tri thức với cuộc sống • Bộ Giáo dục & Đào tạo</p>
    </div>
  </footer>

  <!-- SCRIPT LOGIC -->
  <script>
    // 1. Quản lý tiến trình học tập
    const sections = ['sec-objectives', 'sec-warmup', 'sec-knowledge', 'sec-simulator', 'sec-interactive', 'sec-quiz', 'sec-practice', 'sec-sbt'];
    const completedSet = new Set();

    function markSectionCompleted(secId) {
      if (!completedSet.has(secId)) {
        completedSet.add(secId);
        const card = document.getElementById(secId);
        if (card) {
          card.classList.add('section-completed');
          const badge = card.querySelector('.status-badge');
          if (badge) badge.classList.remove('hidden');
        }
        updateProgressBar();
      }
    }

    function updateProgressBar() {
      const pct = Math.round((completedSet.size / sections.length) * 100);
      const bar = document.getElementById('progress-bar');
      const text = document.getElementById('progress-text');
      if (bar) bar.style.width = pct + '%';
      if (text) text.innerText = `${completedSet.size}/${sections.length} mục (${pct}%)`;
    }

    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting && entry.intersectionRatio >= 0.3) {
          markSectionCompleted(entry.target.id);
        }
      });
    }, { threshold: 0.3 });

    sections.forEach(id => {
      const el = document.getElementById(id);
      if (el) observer.observe(el);
    });

    // 2. Khởi động tương tác
    function checkWarmupAnswer(btn, isCorrect) {
      const fb = document.getElementById('warmup-feedback');
      const options = document.querySelectorAll('#warmup-options button');
      options.forEach(b => b.classList.remove('border-emerald-500', 'bg-emerald-50', 'border-rose-500', 'bg-rose-50'));
      fb.classList.remove('hidden', 'bg-emerald-100', 'text-emerald-800', 'bg-rose-100', 'text-rose-800');

      if (isCorrect) {
        btn.classList.add('border-emerald-500', 'bg-emerald-50');
        fb.classList.add('bg-emerald-100', 'text-emerald-800');
        fb.innerHTML = '<strong>Chính xác!</strong> Python truyền đối số theo vị trí từ trái sang phải: đối số n (giá trị 1) truyền vào tham số m, đối số m (giá trị 10) truyền vào tham số n. Kết quả 3*1 + 10 = 13.';
        markSectionCompleted('sec-warmup');
      } else {
        btn.classList.add('border-rose-500', 'bg-rose-50');
        fb.classList.add('bg-rose-100', 'text-rose-800');
        fb.innerHTML = '<strong>Chưa chính xác!</strong> Hãy nhớ quy tắc: Python truyền đối số theo THỨ TỰ VỊ TRÍ, không quan tâm tên biến bên ngoài có giống tên tham số hay không.';
      }
    }

    // 3. Trình mô phỏng Python Shell
    const sampleSnippets = {
      1: `# Mẫu 1: Truyền đối số theo vị trí (SBT 27.3)\\ndef func(m, n):\\n    return 3 * m + n\\n\\nm = 10\\nn = 1\\nprint('func(n, m) =', func(n, m))\\nprint('func(m, n) =', func(m, n))`,
      2: `# Mẫu 2: Tính BMI & Đổi nhiệt độ (SBT 27.5, 27.6)\\ndef bmi(m, h):\\n    return m / (h * h)\\n\\ndef convertCK(Tc):\\n    return round(Tc + 273.15)\\n\\nprint('BMI (65kg, 1.7m):', round(bmi(65, 1.70), 2))\\nprint('25°C sang Kelvin:', convertCK(25), 'K')`,
      3: `# Mẫu 3: Kiểm tra số nguyên tố & Tìm số tiếp theo (SBT 27.8, 27.11)\\ndef prime(n):\\n    if n < 2: return False\\n    for k in range(2, int(n**0.5) + 1):\\n        if n % k == 0: return False\\n    return True\\n\\ndef next_prime(n):\\n    while not prime(n):\\n        n += 1\\n    return n\\n\\nprint('prime(17):', prime(17))\\nprint('Số nguyên tố không nhỏ hơn 10:', next_prime(10))`,
      4: `# Mẫu 4: Thuật toán Euclid & Đếm coprime (SBT 27.9, 27.10)\\ndef UCLN(m, n):\\n    while n != 0:\\n        m, n = n, m % n\\n    return m\\n\\ndef dem_coprime(n):\\n    c = 0\\n    for i in range(1, n + 1):\\n        if UCLN(i, n) == 1: c += 1\\n    return c\\n\\nprint('UCLN(48, 18) =', UCLN(48, 18))\\nprint('Số nguyên tố cùng nhau với 10:', dem_coprime(10))`
    };

    function loadSampleCode(id) {
      document.getElementById('code-input').value = sampleSnippets[id];
      document.getElementById('code-output').innerText = "Nhấn 'Chạy mã lệnh' để xem kết quả...";
    }

    function runCode() {
      const code = document.getElementById('code-input').value;
      const out = document.getElementById('code-output');
      out.innerText = "Đang thông dịch mã nguồn Python...\\n";

      setTimeout(() => {
        if (code.includes('func(n, m)')) {
          out.innerText = "func(n, m) = 13\\nfunc(m, n) = 31";
        } else if (code.includes('convertCK')) {
          out.innerText = "BMI (65kg, 1.7m): 22.49\\n25°C sang Kelvin: 298 K";
        } else if (code.includes('next_prime')) {
          out.innerText = "prime(17): True\\nSố nguyên tố không nhỏ hơn 10: 11";
        } else if (code.includes('dem_coprime')) {
          out.innerText = "UCLN(48, 18) = 6\\nSố nguyên tố cùng nhau với 10: 4";
        } else {
          out.innerText = "[Mô phỏng thực thi thành công!]\\n>>> Chương trình kết thúc với mã trả về 0 (Process finished with exit code 0).";
        }
        markSectionCompleted('sec-simulator');
      }, 300);
    }

    // 4. Ghép cặp tương tác
    let selectedLeft = null;
    let selectedRight = null;
    let matchedPairs = 0;

    function selectLeft(btn, val) {
      document.querySelectorAll('#left-col button').forEach(b => b.classList.remove('ring-2', 'ring-emerald-500', 'bg-emerald-50'));
      btn.classList.add('ring-2', 'ring-emerald-500', 'bg-emerald-50');
      selectedLeft = { btn, val };
      checkMatch();
    }

    function selectRight(btn, val) {
      document.querySelectorAll('#right-col button').forEach(b => b.classList.remove('ring-2', 'ring-emerald-500', 'bg-emerald-50'));
      btn.classList.add('ring-2', 'ring-emerald-500', 'bg-emerald-50');
      selectedRight = { btn, val };
      checkMatch();
    }

    function checkMatch() {
      if (selectedLeft && selectedRight) {
        const fb = document.getElementById('matching-feedback');
        fb.classList.remove('hidden', 'bg-rose-100', 'text-rose-800', 'bg-emerald-100', 'text-emerald-800');

        if (selectedLeft.val === selectedRight.val) {
          selectedLeft.btn.classList.add('bg-emerald-100', 'text-emerald-800', 'border-emerald-500', 'pointer-events-none');
          selectedRight.btn.classList.add('bg-emerald-100', 'text-emerald-800', 'border-emerald-500', 'pointer-events-none');
          fb.classList.add('bg-emerald-100', 'text-emerald-800');
          fb.innerHTML = '<strong>Chính xác!</strong> Bạn đã ghép đúng 1 cặp.';
          matchedPairs++;
          if (matchedPairs === 4) {
            fb.innerHTML = '🎉 <strong>Xuất sắc!</strong> Bạn đã ghép đúng toàn bộ 4 khái niệm!';
            markSectionCompleted('sec-interactive');
          }
        } else {
          fb.classList.add('bg-rose-100', 'text-rose-800');
          fb.innerHTML = '<strong>Chưa chính xác!</strong> Hãy đọc kỹ định nghĩa và ghép nối lại.';
        }
        selectedLeft.btn.classList.remove('ring-2', 'ring-emerald-500');
        selectedRight.btn.classList.remove('ring-2', 'ring-emerald-500');
        selectedLeft = null;
        selectedRight = null;
      }
    }

    // 5. Kiểm tra điền khuyết
    function checkFillBlanks() {
      const b1 = document.getElementById('blank-1').value.trim().toLowerCase();
      const b2 = document.getElementById('blank-2').value.trim().toLowerCase();
      const b3 = document.getElementById('blank-3').value.trim().toLowerCase();
      const fb = document.getElementById('fill-feedback');
      fb.classList.remove('hidden', 'bg-emerald-100', 'text-emerald-800', 'bg-rose-100', 'text-rose-800');

      let correct = 0;
      if (b1.includes('không hạn chế')) correct++;
      if (b2.includes('đối số')) correct++;
      if (b3.includes('vị trí')) correct++;

      if (correct === 3) {
        fb.classList.add('bg-emerald-100', 'text-emerald-800');
        fb.innerHTML = '🎉 <strong>Tuyệt vời!</strong> Bạn đã điền chính xác 3/3 cụm từ cốt lõi.';
        markSectionCompleted('sec-interactive');
      } else {
        fb.classList.add('bg-rose-100', 'text-rose-800');
        fb.innerHTML = `Bạn đã trả lời đúng ${correct}/3 câu. Gợi ý: câu 1 là số lượng tham số (không hạn chế), câu 2 là tên gọi dữ liệu truyền vào (đối số), câu 3 là thứ tự (vị trí).`;
      }
    }

    // 6. Chấm điểm trắc nghiệm 3 dạng thức
    function submitFullQuiz() {
      let score = 0;
      let total = 4;
      let explanation = [];

      // Q1 MCQ (D)
      const q1 = document.querySelector('input[name="q1"]:checked');
      if (q1 && q1.value === 'D') {
        score++;
        explanation.push('✓ Câu 1 đúng: Hàm trong Python không hạn chế số lượng tham số (SBT 27.1).');
      } else {
        explanation.push('✗ Câu 1 sai: Đáp án đúng là D (không hạn chế tham số).');
      }

      // Q2 MCQ (A)
      const q2 = document.querySelector('input[name="q2"]:checked');
      if (q2 && q2.value === 'A') {
        score++;
        explanation.push('✓ Câu 2 đúng: func(n, m) truyền n=1 vào m, m=10 vào n -> 3*1 + 10 = 13 (SBT 27.3).');
      } else {
        explanation.push('✗ Câu 2 sai: Đáp án đúng là A (13).');
      }

      // Q3 TF (T, F, T, F)
      const q3a = document.querySelector('input[name="q3_a"]:checked');
      const q3b = document.querySelector('input[name="q3_b"]:checked');
      const q3c = document.querySelector('input[name="q3_c"]:checked');
      const q3d = document.querySelector('input[name="q3_d"]:checked');
      let tfScore = 0;
      if (q3a && q3a.value === 'T') tfScore++;
      if (q3b && q3b.value === 'F') tfScore++;
      if (q3c && q3c.value === 'T') tfScore++;
      if (q3d && q3d.value === 'F') tfScore++;

      if (tfScore === 4) {
        score++;
        explanation.push('✓ Câu 3 đúng cả 4 ý Đúng/Sai (a-Đ, b-S, c-Đ, d-S).');
      } else {
        explanation.push(`✗ Câu 3 đúng ${tfScore}/4 ý: a-Đúng (phải khớp số lượng), b-Sai (không bắt buộc trùng tên), c-Đúng (đối số là dữ liệu truyền vào), d-Sai (truyền sai kiểu dữ liệu sẽ gây TypeError trong thân hàm).`);
      }

      // Q4 Short Answer (20)
      const q4 = document.getElementById('q4_input').value.trim();
      if (q4 === '20') {
        score++;
        explanation.push('✓ Câu 4 đúng: f(1, 4) -> z = 5 -> return 1*4*5 = 20 (SBT 27.4).');
      } else {
        explanation.push('✗ Câu 4 sai: Với x=1, y=4 -> z=5 -> x*y*z = 1*4*5 = 20.');
      }

      const scoreEl = document.getElementById('quiz-total-score');
      scoreEl.classList.remove('hidden');
      scoreEl.innerHTML = `Kết quả: <span class="text-emerald-600">${score}/${total} điểm</span> (${Math.round(score/total*100)}%)`;

      const expEl = document.getElementById('quiz-explanation');
      expEl.classList.remove('hidden');
      expEl.className = 'p-4 rounded-xl text-xs space-y-1.5 border ' + (score === total ? 'bg-emerald-50 border-emerald-200 text-emerald-900' : 'bg-slate-50 border-slate-200 text-slate-800');
      expEl.innerHTML = '<strong>Giải thích chi tiết:</strong><br>' + explanation.join('<br>');

      markSectionCompleted('sec-quiz');
    }

    // 7. Toggle hiển thị đáp án SBT (Mục 8)
    function toggleSbtAnswer(id) {
      const el = document.getElementById(id);
      if (el) {
        el.classList.toggle('hidden');
      }
      markSectionCompleted('sec-sbt');
    }

    // Tự động nạp mẫu 1 vào simulator ban đầu
    loadSampleCode(1);
  </script>
</body>
</html>
'''

    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-27-tham-so-cua-ham.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Da tao thanh cong file HTML tai: {out_path}")
    return out_path

if __name__ == "__main__":
    generate_html()
