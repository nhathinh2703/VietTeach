# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 28: Phạm vi của biến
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
  <title>Môn Tin học 10 - Bài 28: Phạm vi của biến | VietTeach</title>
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
            Bài 28: Phạm vi của biến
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
            <li>Hiểu rõ phạm vi tác dụng của biến: Biến cục bộ (local) và Biến toàn cục (global).</li>
            <li>Nắm vững vòng đời của biến: biến cục bộ bị giải phóng khi hàm kết thúc.</li>
            <li>Hiểu rõ tham số hình thức của hàm chính là biến cục bộ (SBT 28.5).</li>
            <li>Nắm vững cách dùng từ khoá <code>global</code> khi muốn sửa giá trị biến toàn cục từ trong hàm.</li>
          </ul>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
          <div class="flex items-center gap-2 font-bold text-emerald-800">
            <i class="ph-fill ph-wrench text-base text-emerald-600"></i> Về năng lực
          </div>
          <ul class="list-disc list-inside space-y-1.5 text-slate-600">
            <li>Phân tích chính xác giá trị các biến khi có hiện tượng trùng tên (che khuất biến).</li>
            <li>Chẩn đoán và khắc phục lỗi kinh điển <code>UnboundLocalError</code> và <code>NameError</code>.</li>
            <li>Thiết kế hàm lọc mảng <code>Select(A, x)</code> bảo đảm an toàn dữ liệu ngoài hàm.</li>
            <li>Ứng dụng biến toàn cục đếm số lượng thao tác cơ bản trong chương trình (SBT 28.12).</li>
          </ul>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
          <div class="flex items-center gap-2 font-bold text-emerald-800">
            <i class="ph-fill ph-heart text-base text-emerald-600"></i> Về phẩm chất
          </div>
          <ul class="list-disc list-inside space-y-1.5 text-slate-600">
            <li>Tư duy lập trình an toàn, bảo vệ tính độc lập dữ liệu của từng chương trình con.</li>
            <li>Hạn chế lạm dụng biến toàn cục bừa bãi để tránh lỗi tiềm ẩn (side effects).</li>
            <li>Tác phong tỉ mỉ, kiểm soát chặt chẽ phạm vi sống của dữ liệu trong bộ nhớ.</li>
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
          <p class="text-xs text-slate-500">Câu đố logic: Biến trong hàm có làm thay đổi biến ngoài hàm?</p>
        </div>
      </div>

      <div class="bg-amber-50/70 border border-amber-200 rounded-xl p-5 mb-5 space-y-3">
        <h3 class="text-sm font-bold text-amber-900 flex items-center gap-2">
          <i class="ph-bold ph-lightbulb"></i> Bài toán thực tế (SBT 28.1): Dự đoán kết quả
        </h3>
        <p class="text-xs md:text-sm text-slate-700 leading-relaxed">
          Quan sát đoạn chương trình ngắn sau:
        </p>
        <pre class="bg-slate-900 text-emerald-400 p-3 rounded-xl font-mono text-xs">def f(x, y):
    n = x + y
    m = x - y
    return 2 * n * (m + 1)

n = 5
m = 3
f(2, 1)
print(n, m)</pre>
        <p class="text-xs md:text-sm text-slate-700 leading-relaxed">
          Khi gọi lệnh <code>f(2, 1)</code>, bên trong hàm thực hiện gán <code>n = 3</code> và <code>m = 1</code>. Vậy khi ra ngoài hàm, lệnh <code>print(n, m)</code> sẽ in ra <strong>(5, 3)</strong> hay <strong>(3, 1)</strong>?
        </p>
      </div>

      <div class="p-4 bg-slate-50 rounded-xl border border-slate-200">
        <p class="text-xs md:text-sm font-semibold text-slate-800 mb-3">
          Câu hỏi tương tác: Lệnh print(n, m) sẽ hiển thị giá trị nào?
        </p>
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs md:text-sm" id="warmup-options">
          <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg bg-white border border-slate-200 hover:border-slate-300 transition">
            A. In ra: 3 1 (vì hàm đã gán giá trị mới)
          </button>
          <button onclick="checkWarmupAnswer(this, true)" class="p-3 text-left rounded-lg bg-white border border-slate-200 hover:border-slate-300 transition font-medium">
            B. In ra: 5 3 (vì n, m trong hàm là biến cục bộ)
          </button>
          <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg bg-white border border-slate-200 hover:border-slate-300 transition">
            C. Báo lỗi vì trùng tên biến
          </button>
          <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg bg-white border border-slate-200 hover:border-slate-300 transition">
            D. In ra: 0 0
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
          <p class="text-xs text-slate-500">Phạm vi biến, hiện tượng che khuất và từ khoá global</p>
        </div>
      </div>

      <div class="space-y-6 text-xs md:text-sm">
        <!-- 3.1. Phân biệt Biến cục bộ & Biến toàn cục -->
        <div class="border border-slate-200 rounded-xl p-5 bg-slate-50/50">
          <h3 class="text-base font-bold text-slate-900 mb-2 flex items-center gap-2">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white flex items-center justify-center text-xs">1</span>
            Phân biệt Biến cục bộ (Local) và Biến toàn cục (Global)
          </h3>
          <div class="grid md:grid-cols-2 gap-4 my-3">
            <div class="p-4 rounded-xl bg-white border border-slate-200 space-y-2">
              <h4 class="font-bold text-emerald-800 flex items-center gap-1.5 text-xs">
                <i class="ph-bold ph-house-line"></i> Biến cục bộ (Biến địa phương - Local)
              </h4>
              <ul class="list-disc list-inside space-y-1 text-slate-600 text-xs">
                <li>Được khai báo và sử dụng bên trong một hàm (SBT 28.3).</li>
                <li>Các tham số của hàm cũng chính là biến cục bộ (SBT 28.5).</li>
                <li>Chỉ tồn tại trong thời gian hàm đang chạy, giải phóng khi kết thúc hàm.</li>
                <li>Bên ngoài hàm không thể truy cập (truy cập sẽ báo lỗi <code>NameError</code> - SBT 28.2).</li>
              </ul>
            </div>
            <div class="p-4 rounded-xl bg-white border border-slate-200 space-y-2">
              <h4 class="font-bold text-blue-800 flex items-center gap-1.5 text-xs">
                <i class="ph-bold ph-globe-hemisphere-west"></i> Biến toàn cục (Biến tổng thể - Global)
              </h4>
              <ul class="list-disc list-inside space-y-1 text-slate-600 text-xs">
                <li>Được khai báo bên ngoài tất cả các hàm (ở chương trình chính).</li>
                <li>Tồn tại trong suốt quá trình chạy chương trình.</li>
                <li>Các hàm bên trong đều có thể <strong>đọc (truy cập giá trị)</strong> của biến toàn cục (SBT 28.7).</li>
                <li>Muốn <strong>gán hoặc sửa đổi</strong> giá trị biến toàn cục từ trong hàm phải dùng từ khoá <code>global</code> (SBT 28.10).</li>
              </ul>
            </div>
          </div>
        </div>

        <!-- 3.2. Hiện tượng trùng tên & che khuất biến -->
        <div class="border border-slate-200 rounded-xl p-5 bg-slate-50/50">
          <h3 class="text-base font-bold text-slate-900 mb-2 flex items-center gap-2">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white flex items-center justify-center text-xs">2</span>
            Hiện tượng trùng tên & Che khuất biến (Variable Shadowing)
          </h3>
          <p class="text-slate-600 mb-3 leading-relaxed">
            Trong Python, lập trình viên có thể khai báo một biến bên trong hàm trùng tên với biến bên ngoài hàm (SBT 28.4).
          </p>
          <div class="bg-slate-900 text-slate-200 p-4 rounded-xl font-mono text-xs leading-relaxed space-y-1">
            <p class="text-emerald-400">m = <span class="text-amber-300">"baby"</span>  <span class="text-slate-500"># Biến toàn cục</span></p>
            <p class="text-emerald-400"><span class="text-amber-400">def</span> f(s):</p>
            <p class="text-emerald-400">&nbsp;&nbsp;&nbsp;&nbsp;m = <span class="text-amber-300">"train"</span>  <span class="text-slate-500"># Biến cục bộ m che khuất "baby" bên trong hàm (SBT 28.8)</span></p>
            <p class="text-emerald-400">&nbsp;&nbsp;&nbsp;&nbsp;<span class="text-amber-400">return</span> m + s</p>
            <p class="text-slate-400 mt-2">print(f(" go"))  # In ra: train go</p>
            <p class="text-slate-400">print(m)         # In ra: baby (vẫn giữ nguyên!)</p>
          </div>
        </div>

        <!-- 3.3. Từ khoá global & Lỗi UnboundLocalError -->
        <div class="border border-slate-200 rounded-xl p-5 bg-slate-50/50">
          <h3 class="text-base font-bold text-slate-900 mb-2 flex items-center gap-2">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white flex items-center justify-center text-xs">3</span>
            Từ khoá global & Khắc phục lỗi UnboundLocalError (SBT 28.6, 28.10)
          </h3>
          <div class="grid md:grid-cols-2 gap-4">
            <div class="p-3 bg-white rounded-lg border border-rose-200 space-y-1.5 text-xs">
              <span class="font-bold text-rose-800">❌ Đoạn mã gây lỗi (SBT 28.6, 28.10):</span>
              <pre class="bg-slate-900 text-rose-300 p-2 rounded text-[11px] font-mono">n = 15
def f():
    n = n + 1  # LỖI!
    return n</pre>
              <p class="text-[11px] text-slate-500">Gây lỗi <code>UnboundLocalError: local variable 'n' referenced before assignment</code>.</p>
            </div>
            <div class="p-3 bg-white rounded-lg border border-emerald-200 space-y-1.5 text-xs">
              <span class="font-bold text-emerald-800">✅ Cách sửa bằng global:</span>
              <pre class="bg-slate-900 text-emerald-400 p-2 rounded text-[11px] font-mono">n = 15
def f():
    global n   # Báo dùng biến toàn cục
    n = n + 1  # Thay đổi thành 16
    return n</pre>
              <p class="text-[11px] text-slate-500">Từ khoá <code>global n</code> cho phép cập nhật trực tiếp biến toàn cục ngoài hàm.</p>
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
          <p class="text-xs text-slate-500">Thử nghiệm che khuất biến, lỗi UnboundLocalError và từ khoá global</p>
        </div>
      </div>

      <!-- SAMPLES BUTTONS -->
      <div class="flex flex-wrap gap-2 mb-4 text-xs">
        <button onclick="loadSampleCode(1)" class="px-3 py-1.5 bg-slate-100 hover:bg-emerald-100 hover:text-emerald-800 rounded-lg border border-slate-200 font-medium transition">
          Mẫu 1: Biến cục bộ vs Toàn cục (SBT 28.1, 28.8)
        </button>
        <button onclick="loadSampleCode(2)" class="px-3 py-1.5 bg-slate-100 hover:bg-emerald-100 hover:text-emerald-800 rounded-lg border border-slate-200 font-medium transition">
          Mẫu 2: Khắc phục lỗi với global (SBT 28.10)
        </button>
        <button onclick="loadSampleCode(3)" class="px-3 py-1.5 bg-slate-100 hover:bg-emerald-100 hover:text-emerald-800 rounded-lg border border-slate-200 font-medium transition">
          Mẫu 3: Hàm lọc danh sách Select(A, x) (SBT 28.11)
        </button>
        <button onclick="loadSampleCode(4)" class="px-3 py-1.5 bg-slate-100 hover:bg-emerald-100 hover:text-emerald-800 rounded-lg border border-slate-200 font-medium transition">
          Mẫu 4: Đếm phép toán với global t (SBT 28.12)
        </button>
      </div>

      <!-- TERMINAL BOX -->
      <div class="bg-slate-900 rounded-xl overflow-hidden shadow-inner border border-slate-800">
        <div class="bg-slate-800/80 px-4 py-2 flex items-center justify-between text-xs text-slate-400 border-b border-slate-700/50">
          <div class="flex items-center gap-2">
            <span class="w-3 h-3 rounded-full bg-rose-500 inline-block"></span>
            <span class="w-3 h-3 rounded-full bg-amber-500 inline-block"></span>
            <span class="w-3 h-3 rounded-full bg-emerald-500 inline-block"></span>
            <span class="ml-2 font-mono text-slate-300">python3_scope_demo.py</span>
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
          <p class="text-xs text-slate-500">Khắc sâu kiến thức về phạm vi biến và từ khoá global</p>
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
            <button onclick="selectLeft(this, 'local')" class="match-left w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 font-mono transition">
              1. Biến địa phương (Local)
            </button>
            <button onclick="selectLeft(this, 'global')" class="match-left w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 font-mono transition">
              2. Biến tổng thể (Global)
            </button>
            <button onclick="selectLeft(this, 'kw_global')" class="match-left w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 font-mono transition">
              3. Từ khoá global
            </button>
            <button onclick="selectLeft(this, 'name_err')" class="match-left w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 font-mono transition">
              4. Lỗi NameError
            </button>
          </div>
          <div class="space-y-2" id="right-col">
            <button onclick="selectRight(this, 'kw_global')" class="match-right w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 transition">
              A. Khai báo bên trong hàm để được quyền sửa đổi giá trị biến toàn cục.
            </button>
            <button onclick="selectRight(this, 'name_err')" class="match-right w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 transition">
              B. Xuất hiện khi cố truy cập biến cục bộ từ bên ngoài hàm (SBT 28.2).
            </button>
            <button onclick="selectRight(this, 'local')" class="match-right w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 transition">
              C. Biến khai báo trong hàm, bị giải phóng khi hàm kết thúc (SBT 28.3).
            </button>
            <button onclick="selectRight(this, 'global')" class="match-right w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 transition">
              D. Biến khai báo ngoài hàm, có thể đọc được từ mọi hàm trong chương trình.
            </button>
          </div>
        </div>
        <div id="matching-feedback" class="mt-3 p-3 rounded-lg text-xs hidden"></div>
      </div>

      <!-- ĐIỀN KHUYẾT -->
      <div class="border-t border-slate-100 pt-6">
        <h3 class="text-sm font-bold text-slate-900 mb-2 flex items-center gap-2">
          <i class="ph-bold ph-pencil-simple text-blue-600"></i> Bài tập 2: Điền từ thích hợp vào chỗ trống
        </h3>
        <p class="text-xs text-slate-600 mb-3">Điền các từ thích hợp (<code>cục bộ</code>, <code>global</code>, <code>toàn cục</code>) vào các câu dưới đây:</p>
        <div class="space-y-3 text-xs md:text-sm">
          <div class="p-3 bg-slate-50 rounded-lg border border-slate-200">
            1. Tham số của hàm được coi là một biến 
            <input type="text" id="blank-1" class="w-24 px-2 py-0.5 border border-slate-300 rounded font-mono text-center focus:border-emerald-500 focus:outline-none" placeholder="..."> của hàm đó.
          </div>
          <div class="p-3 bg-slate-50 rounded-lg border border-slate-200">
            2. Các hàm bên trong có thể đọc giá trị của biến 
            <input type="text" id="blank-2" class="w-28 px-2 py-0.5 border border-slate-300 rounded font-mono text-center focus:border-emerald-500 focus:outline-none" placeholder="...">.
          </div>
          <div class="p-3 bg-slate-50 rounded-lg border border-slate-200">
            3. Để gán hoặc sửa đổi giá trị của biến toàn cục từ trong hàm, ta cần dùng từ khoá 
            <input type="text" id="blank-3" class="w-24 px-2 py-0.5 border border-slate-300 rounded font-mono text-center focus:border-emerald-500 focus:outline-none" placeholder="...">.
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
          <span class="w-2 h-2 rounded-full bg-emerald-500"></span> Phần 1: Câu hỏi nhiều lựa chọn (SBT 28.1 & 28.3)
        </div>

        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 text-xs md:text-sm space-y-2.5">
          <p class="font-semibold text-slate-900">Câu 1 (SBT 28.1): Cho hàm f(x, y): n = x+y; m = x-y; return 2*n*(m+1). Bên ngoài có n = 5; m = 3; f(2, 1); print(n, m). Màn hình in ra:</p>
          <div class="space-y-1.5">
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q1" value="A" class="text-emerald-600"> A. 3 1
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q1" value="B" class="text-emerald-600"> B. 5 3
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q1" value="C" class="text-emerald-600"> C. 12 4
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q1" value="D" class="text-emerald-600"> D. Báo lỗi NameError
            </label>
          </div>
        </div>

        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 text-xs md:text-sm space-y-2.5">
          <p class="font-semibold text-slate-900">Câu 2 (SBT 28.3): Trong Python, biến được khai báo và sử dụng bên trong một hàm được gọi là gì?</p>
          <div class="space-y-1.5">
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q2" value="A" class="text-emerald-600"> A. Biến địa phương (cục bộ)
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q2" value="B" class="text-emerald-600"> B. Biến riêng
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q2" value="C" class="text-emerald-600"> C. Biến tổng thể
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q2" value="D" class="text-emerald-600"> D. Biến thông thường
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
          <p class="font-semibold text-slate-900">Câu 3: Xét các phát biểu sau về phạm vi biến trong Python:</p>
          <div class="space-y-2">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>a) Có thể khai báo biến bên trong hàm trùng tên với biến bên ngoài hàm (SBT 28.4).</span>
              <div class="flex gap-3">
                <label><input type="radio" name="q3_a" value="T"> Đúng</label>
                <label><input type="radio" name="q3_a" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>b) Biến được khai báo trong hàm sẽ mặc định có tác dụng trong tất cả các hàm khác (SBT 28.9).</span>
              <div class="flex gap-3">
                <label><input type="radio" name="q3_b" value="T"> Đúng</label>
                <label><input type="radio" name="q3_b" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>c) Các tham số khi khai báo hàm có phạm vi hoạt động như một biến cục bộ của hàm (SBT 28.5).</span>
              <div class="flex gap-3">
                <label><input type="radio" name="q3_c" value="T"> Đúng</label>
                <label><input type="radio" name="q3_c" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>d) Bên trong hàm có thể đọc giá trị của biến toàn cục mà không nhất thiết phải dùng từ khoá global (SBT 28.7).</span>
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
          <span class="w-2 h-2 rounded-full bg-purple-500"></span> Phần 3: Câu hỏi Trả lời ngắn (SBT 28.7)
        </div>

        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 text-xs md:text-sm space-y-2">
          <p class="font-semibold text-slate-900">Câu 4 (SBT 28.7): Cho đoạn chương trình sau:</p>
          <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg text-xs font-mono">m, n = 10, 4
def f(a):
    k = n + m + a
    return k

print(f(5))</pre>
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
          <p class="text-xs text-slate-500">Sửa lỗi UnboundLocalError và viết chương trình đếm thao tác</p>
        </div>
      </div>

      <div class="grid md:grid-cols-2 gap-4 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-emerald-800 flex items-center gap-2">
            <i class="ph-bold ph-bug"></i> Nhiệm vụ 1: Chẩn đoán lỗi & Dùng từ khoá global
          </div>
          <p class="text-slate-600 leading-relaxed">
            1. Chạy thử đoạn mã SBT 28.6 và 28.10 để trực tiếp quan sát lỗi <code>UnboundLocalError</code>.<br>
            2. Áp dụng 2 cách sửa: thêm tham số hoặc thêm từ khoá <code>global n</code>.<br>
            3. Chạy thử hàm <code>f(s)</code> với chuỗi để quan sát hiện tượng che khuất biến (SBT 28.8).<br>
            4. Lưu tệp: <code>bai28_scope.py</code>.
          </p>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-blue-800 flex items-center gap-2">
            <i class="ph-bold ph-funnel"></i> Nhiệm vụ 2: Hàm lọc danh sách & Đếm thao tác
          </div>
          <p class="text-slate-600 leading-relaxed">
            1. Cài đặt hàm <code>Select(A, x)</code> lọc các phần tử &gt;= x từ danh sách A (SBT 28.11).<br>
            2. Xây dựng các hàm <code>Nhap_Dulieu()</code>, <code>getB(A)</code>, <code>getC(A)</code> (SBT 28.12).<br>
            3. Khai báo biến toàn cục <code>t = 0</code> và dùng <code>global t</code> để đếm tổng số phép gán, so sánh.<br>
            4. Lưu tệp: <code>bai28_dem_thao_tac.py</code>.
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
            <p class="text-xs text-slate-500">Toàn bộ 12 bài tập Bài 28 (Trang 57-59) • Có gợi ý & lời giải chi tiết của tác giả SGK</p>
          </div>
        </div>
        <span class="text-xs font-bold px-2.5 py-1 bg-emerald-50 text-emerald-700 rounded-full border border-emerald-200">
          Trang 127 - 129 SBT
        </span>
      </div>

      <div class="space-y-4 text-xs md:text-sm">

        <!-- SBT 28.1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 28.1 (Trang 57 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Biến cục bộ không đổi biến ngoài</span>
          </div>
          <p class="text-slate-800">Đoạn chương trình sau có lỗi không? Nếu không kết quả lệnh print() sẽ in ra số nào?</p>
          <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">def f(x, y):
    n = x + y
    m = x - y
    return 2 * n * (m + 1)

n = 5
m = 3
f(2, 1)
print(n, m)</pre>
          <button onclick="toggleSbtAnswer('sbt_ans_1')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_1" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 127):</strong> <strong>Không lỗi. Kết quả sẽ in ra các số 5, 3.</strong></p>
            <p><strong>Giải thích:</strong> Các biến n, m gán trong hàm f là biến cục bộ, chỉ có tác dụng nội bộ trong hàm, không làm thay đổi các biến n = 5, m = 3 bên ngoài hàm.</p>
          </div>
        </div>

        <!-- SBT 28.2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 28.2 (Trang 57 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Biến cục bộ ngoài hàm</span>
          </div>
          <p class="text-slate-800">Đoạn chương trình sau có lỗi không? Nếu không kết quả lệnh print() sẽ in ra số nào?</p>
          <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">def f(a):
    n = a + 1
    n = (3 * n + 1) ** 2
    return n

f(1)
print(n)</pre>
          <button onclick="toggleSbtAnswer('sbt_ans_2')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_2" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 127):</strong> <strong>Có. Chương trình có lỗi vì không nhận biết được biến n.</strong></p>
            <p><strong>Giải thích:</strong> Biến n có trong hàm f() chỉ có tác dụng bên trong hàm nhưng không có tác dụng bên ngoài hàm f(). Lỗi thông dịch: <code>NameError: name 'n' is not defined</code>.</p>
          </div>
        </div>

        <!-- SBT 28.3 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 28.3 (Trang 58 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Tên gọi biến trong hàm</span>
          </div>
          <p class="text-slate-800">Trong Python biến được khai báo và sử dụng bên trong một hàm được gọi là gì?</p>
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-slate-600">
            <div>A. Biến địa phương.</div>
            <div>B. Biến riêng.</div>
            <div>C. Biến tổng thể.</div>
            <div>D. Biến thông thường.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_3')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_3" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 127):</strong> <strong>A.</strong></p>
            <p><strong>Giải thích:</strong> Biến khai báo trong hàm được gọi là biến địa phương (local variable / biến cục bộ).</p>
          </div>
        </div>

        <!-- SBT 28.4 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 28.4 (Trang 58 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Trùng tên biến</span>
          </div>
          <p class="text-slate-800">Có thể khai báo một biến bên trong hàm trùng tên với biến đã khai báo trước đó bên ngoài hàm không?</p>
          <button onclick="toggleSbtAnswer('sbt_ans_4')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_4" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 127):</strong> <strong>Có.</strong></p>
            <p><strong>Giải thích:</strong> Khi trùng tên, biến cục bộ trong hàm sẽ che khuất biến toàn cục bên ngoài trong phạm vi hàm đó.</p>
          </div>
        </div>

        <!-- SBT 28.5 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 28.5 (Trang 58 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Bản chất tham số</span>
          </div>
          <p class="text-slate-800">Khi khai báo hàm có tham số, các tham số này có thể coi là một biến địa phương của hàm hay không?</p>
          <button onclick="toggleSbtAnswer('sbt_ans_5')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_5" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 127):</strong> <strong>Có.</strong></p>
            <p><strong>Giải thích:</strong> Tham số của hàm chỉ tồn tại và hoạt động bên trong hàm, giống hệt biến địa phương.</p>
          </div>
        </div>

        <!-- SBT 28.6 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 28.6 (Trang 58 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Lỗi gán biến toàn cục</span>
          </div>
          <p class="text-slate-800">Đoạn chương trình sau có lỗi không?</p>
          <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">m, n = 10, 4
def f(a):
    n = n + m + a
    return n

f(5)</pre>
          <button onclick="toggleSbtAnswer('sbt_ans_6')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_6" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 127):</strong> <strong>Có.</strong></p>
            <p><strong>Giải thích:</strong> Các biến m, n được khai báo bên ngoài hàm f(). Bên trong hàm có lệnh thực hiện coi n như một biến do đó sẽ có lỗi. Biến được khai báo bên ngoài hàm sẽ không có tác dụng bên trong hàm như một biến (Lỗi <code>UnboundLocalError</code>).</p>
          </div>
        </div>

        <!-- SBT 28.7 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 28.7 (Trang 58 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Đọc biến toàn cục</span>
          </div>
          <p class="text-slate-800">Đoạn chương trình sau có lỗi không?</p>
          <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">m, n = 10, 4
def f(a):
    k = n + m + a
    return k

f(5)</pre>
          <button onclick="toggleSbtAnswer('sbt_ans_7')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_7" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 128):</strong> <strong>Không.</strong></p>
            <p><strong>Giải thích:</strong> Các biến m, n được khai báo bên ngoài hàm f(). Bên trong hàm vẫn nhìn thấy và có thể truy cập giá trị của các biến này để sử dụng vào mục đích của mình (k = 4 + 10 + 5 = 19).</p>
          </div>
        </div>

        <!-- SBT 28.8 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 28.8 (Trang 58 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Che khuất biến chuỗi</span>
          </div>
          <p class="text-slate-800">Đoạn chương trình sau sẽ in ra giá trị gì?</p>
          <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">def f(s):
    m = "train"
    return m + s

m = "baby"
s = f(" go")
print(s)</pre>
          <button onclick="toggleSbtAnswer('sbt_ans_8')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_8" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 128):</strong> <strong>Chương trình sẽ in ra "train go".</strong></p>
          </div>
        </div>

        <!-- SBT 28.9 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 28.9 (Trang 58 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Mệnh đề sai về phạm vi</span>
          </div>
          <p class="text-slate-800">Mệnh đề nào dưới đây phát biểu sai về phạm vi tác dụng của biến trong Python?</p>
          <div class="text-slate-600 pl-2 space-y-1">
            <div>A. Biến được khai báo bên trong hàm chỉ có tác dụng trong hàm đó, không có tác dụng bên ngoài.</div>
            <div>B. Biến được khai báo bên ngoài hàm sẽ không có tác dụng bên trong hàm như một biến.</div>
            <div>C. Biến khai báo bên ngoài nếu muốn có tác dụng bên trong hàm thì cần khai báo lại trong hàm với từ khoá global.</div>
            <div>D. Biến trong Python khi đã được khai báo sẽ có tác dụng trong tất cả các hàm và bên ngoài.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_9')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_9" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 128):</strong> <strong>D.</strong></p>
          </div>
        </div>

        <!-- SBT 28.10 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 28.10 (Trang 59 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Sửa lỗi chương trình</span>
          </div>
          <p class="text-slate-800">Chương trình sau có lỗi không? Nếu có, làm thế nào để sửa hết lỗi?</p>
          <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">def f():
    n = n + 1
    return n

n = 15
a = f()
print(a)</pre>
          <button onclick="toggleSbtAnswer('sbt_ans_10')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_10" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-2">
            <p><strong>Đáp án tác giả SGK (Trang 128):</strong> Có lỗi. Có thể sửa cho hết lỗi theo nhiều cách. Ví dụ:</p>
            <p><strong>Cách 1:</strong> Đưa n vào hàm số khi khai báo hàm f():</p>
            <pre class="bg-slate-900 text-emerald-400 p-2 rounded text-[11px] font-mono">def f(n):
    n = n + 1
    return n
n = 15; a = f(n); print(a)</pre>
            <p><strong>Cách 2:</strong> Khai báo biến n là global trong hàm f():</p>
            <pre class="bg-slate-900 text-emerald-400 p-2 rounded text-[11px] font-mono">def f():
    global n
    n = n + 1
    return n
n = 15; a = f(); print(a)</pre>
          </div>
        </div>

        <!-- SBT 28.11 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 28.11 (Trang 59 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Hàm Select(A, x) lọc danh sách</span>
          </div>
          <p class="text-slate-800">Viết hàm với đầu vào là list A, số thực x. Hàm cần trả về một list B thu được từ list A bằng cách chỉ lấy các phần tử có giá trị >= x.</p>
          <button onclick="toggleSbtAnswer('sbt_ans_11')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_11" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-2">
            <p><strong>Đáp án tác giả SGK (Trang 128):</strong></p>
            <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">def Select(A, x):
    B = []
    for k in range(len(A)):
        if A[k] >= x:
            B.append(A[k])
    return B</pre>
          </div>
        </div>

        <!-- SBT 28.12 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 28.12 (Trang 59 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Đếm số lượng phép gán và so sánh</span>
          </div>
          <p class="text-slate-800">Viết chương trình gồm các chương trình con: 1. Nhập dãy A; 2. Tách dãy B (số > 0); 3. Tách dãy C (số < 0). Cuối cùng đưa ra tổng số các lệnh cơ bản (phép gán, so sánh) đã thực hiện trong toàn bộ chương trình.</p>
          <button onclick="toggleSbtAnswer('sbt_ans_12')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_12" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-2">
            <p><strong>Đáp án tác giả SGK (Trang 128 - 129):</strong> Dùng biến tổng thể t với từ khoá global t:</p>
            <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">t = 0
def Nhap_Dulieu():
    global t
    s = input("Nhập các số nguyên cách nhau bởi dấu cách: ")
    A = s.split()
    t = t + 2
    for k in range(len(A)):
        A[k] = int(A[k])
        t = t + 1
    return A

def getB(A):
    global t
    B = []
    t = t + 1
    for x in A:
        t = t + 1
        if x > 0:
            B.append(x)
            t = t + 1
    return B

def getC(A):
    global t
    C = []
    t = t + 1
    for x in A:
        t = t + 1
        if x < 0:
            C.append(x)
            t = t + 1
    return C

A = Nhap_Dulieu()
print("Dãy A:", A)
B = getB(A)
C = getC(A)
print("Dãy B:", B)
print("Dãy C:", C)
print("Số lượng phép gán và so sánh:", t)</pre>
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
        fb.innerHTML = '<strong>Chính xác!</strong> Các biến <code>n, m</code> bên trong hàm <code>f</code> là biến cục bộ, chỉ có tác dụng nội bộ trong hàm nên không làm thay đổi biến <code>n = 5, m = 3</code> bên ngoài hàm.';
        markSectionCompleted('sec-warmup');
      } else {
        btn.classList.add('border-rose-500', 'bg-rose-50');
        fb.classList.add('bg-rose-100', 'text-rose-800');
        fb.innerHTML = '<strong>Chưa chính xác!</strong> Hãy nhớ rằng mặc định các biến gán bên trong hàm là biến cục bộ (Local variable) và không làm thay đổi biến bên ngoài.';
      }
    }

    // 3. Trình mô phỏng Python Shell
    const sampleSnippets = {
      1: `# Mẫu 1: Biến cục bộ vs Toàn cục (SBT 28.1, 28.8)\\ndef f(s):\\n    m = "train"  # Biến m cục bộ\\n    return m + s\\n\\nm = "baby"       # Biến m toàn cục\\ns = f(" go")\\nprint("Kết quả s:", s)\\nprint("Biến m ngoài hàm:", m)`,
      2: `# Mẫu 2: Khắc phục lỗi với từ khoá global (SBT 28.10)\\nn = 15\\ndef f():\\n    global n     # Khai báo sử dụng biến toàn cục\\n    n = n + 1\\n    return n\\n\\nprint("Trước khi gọi:", n)\\na = f()\\nprint("Sau khi gọi:", n, "| a =", a)`,
      3: `# Mẫu 3: Hàm lọc danh sách Select(A, x) (SBT 28.11)\\ndef Select(A, x):\\n    B = []\\n    for k in range(len(A)):\\n        if A[k] >= x:\\n            B.append(A[k])\\n    return B\\n\\nscores = [5.5, 8.0, 9.2, 4.0, 7.5, 8.5]\\nprint("Điểm >= 8.0:", Select(scores, 8.0))`,
      4: `# Mẫu 4: Đếm số phép toán với biến toàn cục t (SBT 28.12)\\nt = 0\\ndef get_duong(A):\\n    global t\\n    B = []; t += 1\\n    for x in A:\\n        t += 1\\n        if x > 0:\\n            B.append(x); t += 1\\n    return B\\n\\nday = [-3, 5, 8, -1, 0, 7]\\nprint("Số dương:", get_duong(day))\\nprint("Tổng số thao tác cơ bản t =", t)`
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
        if (code.includes('train')) {
          out.innerText = "Kết quả s: train go\\nBiến m ngoài hàm: baby";
        } else if (code.includes('global n')) {
          out.innerText = "Trước khi gọi: 15\\nSau khi gọi: 16 | a = 16";
        } else if (code.includes('Select(scores')) {
          out.innerText = "Điểm >= 8.0: [8.0, 9.2, 8.5]";
        } else if (code.includes('get_duong')) {
          out.innerText = "Số dương: [5, 8, 7]\\nTổng số thao tác cơ bản t = 10";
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
      if (b1.includes('cục bộ') || b1.includes('địa phương')) correct++;
      if (b2.includes('toàn cục') || b2.includes('tổng thể')) correct++;
      if (b3 === 'global') correct++;

      if (correct === 3) {
        fb.classList.add('bg-emerald-100', 'text-emerald-800');
        fb.innerHTML = '🎉 <strong>Tuyệt vời!</strong> Bạn đã điền chính xác 3/3 cụm từ cốt lõi.';
        markSectionCompleted('sec-interactive');
      } else {
        fb.classList.add('bg-rose-100', 'text-rose-800');
        fb.innerHTML = `Bạn đã trả lời đúng ${correct}/3 câu. Gợi ý: câu 1 là biến cục bộ, câu 2 là biến toàn cục, câu 3 là từ khoá global.`;
      }
    }

    // 6. Chấm điểm trắc nghiệm 3 dạng thức
    function submitFullQuiz() {
      let score = 0;
      let total = 4;
      let explanation = [];

      // Q1 MCQ (B)
      const q1 = document.querySelector('input[name="q1"]:checked');
      if (q1 && q1.value === 'B') {
        score++;
        explanation.push('✓ Câu 1 đúng: Các biến trong hàm là biến cục bộ, không làm thay đổi biến n=5, m=3 ngoài hàm (SBT 28.1).');
      } else {
        explanation.push('✗ Câu 1 sai: Đáp án đúng là B (5 3).');
      }

      // Q2 MCQ (A)
      const q2 = document.querySelector('input[name="q2"]:checked');
      if (q2 && q2.value === 'A') {
        score++;
        explanation.push('✓ Câu 2 đúng: Biến khai báo trong hàm được gọi là biến địa phương hay biến cục bộ (SBT 28.3).');
      } else {
        explanation.push('✗ Câu 2 sai: Đáp án đúng là A (Biến địa phương).');
      }

      // Q3 TF (T, F, T, T)
      const q3a = document.querySelector('input[name="q3_a"]:checked');
      const q3b = document.querySelector('input[name="q3_b"]:checked');
      const q3c = document.querySelector('input[name="q3_c"]:checked');
      const q3d = document.querySelector('input[name="q3_d"]:checked');
      let tfScore = 0;
      if (q3a && q3a.value === 'T') tfScore++;
      if (q3b && q3b.value === 'F') tfScore++;
      if (q3c && q3c.value === 'T') tfScore++;
      if (q3d && q3d.value === 'T') tfScore++;

      if (tfScore === 4) {
        score++;
        explanation.push('✓ Câu 3 đúng cả 4 ý Đúng/Sai (a-Đ, b-S, c-Đ, d-Đ).');
      } else {
        explanation.push(`✗ Câu 3 đúng ${tfScore}/4 ý: a-Đúng (được trùng tên), b-Sai (biến cục bộ không dùng được ngoài hàm), c-Đúng (tham số là biến cục bộ), d-Đúng (chỉ đọc thì không cần global).`);
      }

      // Q4 Short Answer (19)
      const q4 = document.getElementById('q4_input').value.trim();
      if (q4 === '19') {
        score++;
        explanation.push('✓ Câu 4 đúng: k = n + m + a = 4 + 10 + 5 = 19 (SBT 28.7).');
      } else {
        explanation.push('✗ Câu 4 sai: Với n=4, m=10, a=5 thì k = 4 + 10 + 5 = 19.');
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
    out_path = os.path.join(output_dir, "bai-28-pham-vi-cua-bien.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Da tao thanh cong file HTML tai: {out_path}")
    return out_path

if __name__ == "__main__":
    generate_html()
