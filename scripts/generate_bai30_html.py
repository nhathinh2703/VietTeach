# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 30: Kiểm thử và gỡ lỗi chương trình
Bao gồm đầy đủ 8 mục sư phạm, trình giả lập terminal, bài tập ghép cặp, điền khuyết,
trắc nghiệm 3 dạng chuẩn BGD, và Mục 8 chứa toàn bộ 10 bài tập SBT kèm lời giải thuật toán.
"""

import os

def generate_html():
    html_content = '''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Môn Tin học 10 - Bài 30: Kiểm thử và gỡ lỗi chương trình | VietTeach</title>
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
            Bài 30: Kiểm thử và gỡ lỗi chương trình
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
            <li>Nắm vững mục đích kiểm thử phần mềm: phát hiện lỗi hiện tại và phòng ngừa lỗi tương lai (SBT 30.1).</li>
            <li>Hiểu nguyên lý Dijkstra: kiểm thử chỉ chỉ ra sự có mặt của lỗi chứ không chứng minh tính đúng đắn tuyệt đối (SBT 30.2).</li>
            <li>Nắm vững cách thiết kế bộ test case phủ kín dữ liệu vùng biên (SBT 30.5, 30.6).</li>
            <li>Làm chủ 2 kỹ thuật gỡ lỗi: In thông số trung gian (Printline) và Điểm dừng Breakpoint (SBT 30.4, 30.8).</li>
          </ul>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
          <div class="flex items-center gap-2 font-bold text-emerald-800">
            <i class="ph-fill ph-wrench text-base text-emerald-600"></i> Về năng lực
          </div>
          <ul class="list-disc list-inside space-y-1.5 text-slate-600">
            <li>Thiết kế các bộ test case độc lập gồm dữ liệu thông thường, dữ liệu biên và bất thường.</li>
            <li>Chèn các câu lệnh <code>print()</code> thông minh để theo dõi biến biến đổi qua các vòng lặp.</li>
            <li>Đặt Breakpoint và chạy chế độ Debugger để kiểm tra bộ nhớ RAM và chạy từng bước.</li>
            <li>Cài đặt thuật toán chèn trực tiếp khi nhập dữ liệu (SBT 30.9).</li>
          </ul>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
          <div class="flex items-center gap-2 font-bold text-emerald-800">
            <i class="ph-fill ph-heart text-base text-emerald-600"></i> Về phẩm chất
          </div>
          <ul class="list-disc list-inside space-y-1.5 text-slate-600">
            <li>Tác phong làm việc chuẩn mực, kiểm tra kỹ lưỡng sản phẩm trước khi bàn giao.</li>
            <li>Ý thức không chủ quan khi chương trình mới chỉ chạy đúng với vài bộ dữ liệu thử.</li>
            <li>Kiên trì, cẩn trọng tìm ra nguyên nhân gốc rễ (Root Cause) của lỗi chương trình.</li>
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
          <p class="text-xs text-slate-500">Tình huống thực tế: Chương trình chạy đúng 20 bộ test thì đã hết lỗi chưa?</p>
        </div>
      </div>

      <div class="bg-amber-50/70 border border-amber-200 rounded-xl p-5 mb-5 space-y-3">
        <h3 class="text-sm font-bold text-amber-900 flex items-center gap-2">
          <i class="ph-bold ph-lightbulb"></i> Bài toán phản biện (SBT 30.2): Nguyên lý kiểm thử phần mềm
        </h3>
        <p class="text-xs md:text-sm text-slate-700 leading-relaxed">
          Bạn An viết một phần mềm quản lý điểm trung bình cho lớp. An đã tự tạo ra <strong>20 bộ dữ liệu test</strong> khác nhau với điểm số từ 5 đến 10. Với tất cả 20 bộ dữ liệu này, chương trình đều chạy hoàn toàn chính xác.
        </p>
        <p class="text-xs md:text-sm text-slate-700 leading-relaxed">
          An kết luận: <em>"Chương trình của mình đã hoàn hảo 100%, không còn bất kỳ một lỗi nào!"</em>. Kết luận của An có đúng về mặt khoa học máy tính hay không?
        </p>
      </div>

      <div class="p-4 bg-slate-50 rounded-xl border border-slate-200">
        <p class="text-xs md:text-sm font-semibold text-slate-800 mb-3">
          Câu hỏi tương tác: Có thể kết luận chương trình hết lỗi khi nó chạy đúng với mọi bộ test đã tạo hay chưa?
        </p>
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs md:text-sm" id="warmup-options">
          <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg bg-white border border-slate-200 hover:border-slate-300 transition">
            A. Đã có thể kết luận hết lỗi 100%
          </button>
          <button onclick="checkWarmupAnswer(this, true)" class="p-3 text-left rounded-lg bg-white border border-slate-200 hover:border-slate-300 transition font-medium">
            B. Chưa, vì kiểm thử chỉ phát hiện lỗi chứ không chứng minh chương trình đúng với mọi dữ liệu
          </button>
          <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg bg-white border border-slate-200 hover:border-slate-300 transition">
            C. Tuỳ thuộc vào việc có dùng hàm hay không
          </button>
          <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg bg-white border border-slate-200 hover:border-slate-300 transition">
            D. Chỉ cần chạy đúng trên 10 bộ test là chắc chắn hết lỗi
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
          <p class="text-xs text-slate-500">Mục đích kiểm thử, dữ liệu biên, in trung gian và Breakpoint</p>
        </div>
      </div>

      <div class="space-y-6 text-xs md:text-sm">
        <!-- 3.1. Mục đích & Nguyên lý kiểm thử -->
        <div class="border border-slate-200 rounded-xl p-5 bg-slate-50/50">
          <h3 class="text-base font-bold text-slate-900 mb-2 flex items-center gap-2">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white flex items-center justify-center text-xs">1</span>
            Mục đích & Nguyên lý kiểm thử chương trình (Software Testing)
          </h3>
          <div class="grid md:grid-cols-2 gap-4 my-3">
            <div class="p-4 rounded-xl bg-white border border-slate-200 space-y-2">
              <h4 class="font-bold text-emerald-800 flex items-center gap-1.5 text-xs">
                <i class="ph-bold ph-target"></i> Mục đích của kiểm thử (SBT 30.1)
              </h4>
              <p class="text-slate-600 text-xs leading-relaxed">
                Kiểm thử là quá trình chạy chương trình với các bộ dữ liệu thử nghiệm (test cases) nhằm <strong>tìm ra lỗi</strong> của chương trình và <strong>phòng ngừa, ngăn chặn</strong> các lỗi phát sinh trong tương lai.
              </p>
            </div>
            <div class="p-4 rounded-xl bg-white border border-slate-200 space-y-2">
              <h4 class="font-bold text-blue-800 flex items-center gap-1.5 text-xs">
                <i class="ph-bold ph-scales"></i> Nguyên lý Dijkstra (SBT 30.2)
              </h4>
              <p class="text-slate-600 text-xs leading-relaxed">
                Kiểm thử chỉ có thể chứng minh <em>sự có mặt của lỗi</em>, chứ không thể chứng minh <em>chương trình hoàn toàn không có lỗi</em> với mọi dữ liệu khả dĩ. Vì vậy không bao giờ được chủ quan kết luận hết lỗi!
              </p>
            </div>
          </div>
        </div>

        <!-- 3.2. Thiết kế bộ test case & Vùng biên -->
        <div class="border border-slate-200 rounded-xl p-5 bg-slate-50/50">
          <h3 class="text-base font-bold text-slate-900 mb-2 flex items-center gap-2">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white flex items-center justify-center text-xs">2</span>
            Thiết kế bộ dữ liệu test & Kiểm thử vùng biên (Boundary Testing)
          </h3>
          <p class="text-slate-600 mb-2 leading-relaxed">
            SBT 30.5: Bộ dữ liệu test cần được sinh ngẫu nhiên và đặc biệt phải <strong>phủ kín các trường hợp biên</strong> của bài toán.
          </p>
          <div class="bg-white p-3.5 rounded-xl border border-slate-200 space-y-2">
            <span class="font-bold text-slate-800 text-xs">Ví dụ: Bài toán có miền dữ liệu x &ge; 0 (SBT 30.6):</span>
            <ul class="list-disc list-inside space-y-1 text-slate-600 text-xs">
              <li><strong>Điểm biên dưới:</strong> <code>x = 0</code> (điểm nhạy cảm nhất, dễ gây chia cho 0).</li>
              <li><strong>Lân cận biên:</strong> <code>x = 0.0001</code> (sát biên trong) hoặc <code>x = -0.001</code> (ngoài miền hợp lệ).</li>
              <li><strong>Biên trên (cực lớn):</strong> <code>x = 10^9</code> hoặc <code>x = 10^12</code> (kiểm tra tràn số hoặc thời gian chạy).</li>
            </ul>
          </div>
        </div>

        <!-- 3.3. Các phương pháp kiểm thử và gỡ lỗi -->
        <div class="border border-slate-200 rounded-xl p-5 bg-slate-50/50">
          <h3 class="text-base font-bold text-slate-900 mb-2 flex items-center gap-2">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white flex items-center justify-center text-xs">3</span>
            Hai kỹ thuật gỡ lỗi cốt lõi: Printline và Breakpoint (SBT 30.8)
          </h3>
          <div class="grid md:grid-cols-2 gap-4">
            <div class="p-3.5 bg-white rounded-lg border border-slate-200 space-y-1.5 text-xs">
              <span class="font-bold text-emerald-800">1. In thông số trung gian (Printline):</span>
              <p class="text-slate-600">
                Chèn các lệnh <code>print(f"[DEBUG] biến = {x}")</code> vào các vòng lặp hoặc sau khi tính toán để theo dõi biến đổi của dữ liệu từng bước (SBT 30.10).
              </p>
            </div>
            <div class="p-3.5 bg-white rounded-lg border border-slate-200 space-y-1.5 text-xs">
              <span class="font-bold text-blue-800">2. Điểm dừng (Breakpoint) trong IDE:</span>
              <p class="text-slate-600">
                Vị trí chương trình tạm dừng để người lập trình quan sát toàn bộ biến trên RAM và điều khiển chạy từng dòng lệnh (SBT 30.4). Số lượng điểm dừng là <strong>không hạn chế</strong> (SBT 30.7).
              </p>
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
          <p class="text-xs text-slate-500">Thử nghiệm kiểm thử biên, sửa lỗi chia cho 0 và chèn dữ liệu sắp xếp</p>
        </div>
      </div>

      <!-- SAMPLES BUTTONS -->
      <div class="flex flex-wrap gap-2 mb-4 text-xs">
        <button onclick="loadSampleCode(1)" class="px-3 py-1.5 bg-slate-100 hover:bg-emerald-100 hover:text-emerald-800 rounded-lg border border-slate-200 font-medium transition">
          Mẫu 1: Phòng chống lỗi ZeroDivisionError (SBT 30.3)
        </button>
        <button onclick="loadSampleCode(2)" class="px-3 py-1.5 bg-slate-100 hover:bg-emerald-100 hover:text-emerald-800 rounded-lg border border-slate-200 font-medium transition">
          Mẫu 2: Kiểm thử dữ liệu vùng biên (SBT 30.6)
        </button>
        <button onclick="loadSampleCode(3)" class="px-3 py-1.5 bg-slate-100 hover:bg-emerald-100 hover:text-emerald-800 rounded-lg border border-slate-200 font-medium transition">
          Mẫu 3: Gỡ lỗi Printline bài toán BMI (SBT 30.10)
        </button>
        <button onclick="loadSampleCode(4)" class="px-3 py-1.5 bg-slate-100 hover:bg-emerald-100 hover:text-emerald-800 rounded-lg border border-slate-200 font-medium transition">
          Mẫu 4: Sắp xếp chèn trực tiếp khi nhập (SBT 30.9)
        </button>
      </div>

      <!-- TERMINAL BOX -->
      <div class="bg-slate-900 rounded-xl overflow-hidden shadow-inner border border-slate-800">
        <div class="bg-slate-800/80 px-4 py-2 flex items-center justify-between text-xs text-slate-400 border-b border-slate-700/50">
          <div class="flex items-center gap-2">
            <span class="w-3 h-3 rounded-full bg-rose-500 inline-block"></span>
            <span class="w-3 h-3 rounded-full bg-amber-500 inline-block"></span>
            <span class="w-3 h-3 rounded-full bg-emerald-500 inline-block"></span>
            <span class="ml-2 font-mono text-slate-300">python3_testing_demo.py</span>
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
          <p class="text-xs text-slate-500">Khắc sâu kiến thức về kiểm thử, điểm dừng và kỹ thuật gỡ lỗi</p>
        </div>
      </div>

      <!-- GHÉP CẶP -->
      <div>
        <h3 class="text-sm font-bold text-slate-900 mb-3 flex items-center gap-2">
          <i class="ph-bold ph-arrows-left-right text-emerald-600"></i> Bài tập 1: Ghép nối thuật ngữ và định nghĩa
        </h3>
        <p class="text-xs text-slate-600 mb-3">Nhấp chọn thuật ngữ ở cột trái rồi nhấp chọn định nghĩa tương ứng ở cột phải:</p>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs" id="matching-container">
          <div class="space-y-2" id="left-col">
            <button onclick="selectLeft(this, 'printline')" class="match-left w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 font-mono transition">
              1. In thông số trung gian
            </button>
            <button onclick="selectLeft(this, 'breakpoint')" class="match-left w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 font-mono transition">
              2. Điểm dừng (Breakpoint)
            </button>
            <button onclick="selectLeft(this, 'boundary')" class="match-left w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 font-mono transition">
              3. Kiểm thử vùng biên
            </button>
            <button onclick="selectLeft(this, 'dijkstra')" class="match-left w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 font-mono transition">
              4. Nguyên lý Dijkstra
            </button>
          </div>
          <div class="space-y-2" id="right-col">
            <button onclick="selectRight(this, 'breakpoint')" class="match-right w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 transition">
              A. Vị trí tạm dừng trong IDE để kiểm tra biến trên RAM và chạy từng bước (SBT 30.4).
            </button>
            <button onclick="selectRight(this, 'printline')" class="match-right w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 transition">
              B. Chèn các câu lệnh print() để theo dõi sự biến đổi của dữ liệu từng bước (SBT 30.8).
            </button>
            <button onclick="selectRight(this, 'dijkstra')" class="match-right w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 transition">
              C. Kiểm thử chỉ phát hiện sự tồn tại của lỗi chứ không chứng minh hết lỗi (SBT 30.2).
            </button>
            <button onclick="selectRight(this, 'boundary')" class="match-right w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 transition">
              D. Thiết kế bộ test tập trung vào các điểm nhạy cảm: 0, lân cận 0, cực lớn (SBT 30.6).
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
        <p class="text-xs text-slate-600 mb-3">Điền các từ thích hợp (<code>không hạn chế</code>, <code>vùng biên</code>, <code>ZeroDivisionError</code>) vào các câu dưới đây:</p>
        <div class="space-y-3 text-xs md:text-sm">
          <div class="p-3 bg-slate-50 rounded-lg border border-slate-200">
            1. Bộ dữ liệu kiểm thử tốt cần được sinh ngẫu nhiên và phủ kín các trường hợp 
            <input type="text" id="blank-1" class="w-28 px-2 py-0.5 border border-slate-300 rounded font-mono text-center focus:border-emerald-500 focus:outline-none" placeholder="...">.
          </div>
          <div class="p-3 bg-slate-50 rounded-lg border border-slate-200">
            2. Phần mềm soạn thảo lập trình cho phép tạo 
            <input type="text" id="blank-2" class="w-36 px-2 py-0.5 border border-slate-300 rounded font-mono text-center focus:border-emerald-500 focus:outline-none" placeholder="..."> số lượng điểm dừng Breakpoint.
          </div>
          <div class="p-3 bg-slate-50 rounded-lg border border-slate-200">
            3. Khi thực hiện phép chia cho 0, chương trình Python sẽ báo lỗi ngoại lệ 
            <input type="text" id="blank-3" class="w-36 px-2 py-0.5 border border-slate-300 rounded font-mono text-center focus:border-emerald-500 focus:outline-none" placeholder="...">.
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
          <span class="w-2 h-2 rounded-full bg-emerald-500"></span> Phần 1: Câu hỏi nhiều lựa chọn (SBT 30.1 & 30.7)
        </div>

        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 text-xs md:text-sm space-y-2.5">
          <p class="font-semibold text-slate-900">Câu 1 (SBT 30.1): Mục đích chính của việc kiểm thử chương trình là gì?</p>
          <div class="space-y-1.5">
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q1" value="A" class="text-emerald-600"> A. Để tự động sửa lỗi chương trình.
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q1" value="B" class="text-emerald-600"> B. Để tìm ra lỗi của chương trình.
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q1" value="C" class="text-emerald-600"> C. Để tìm ra lỗi và tự động sửa chương trình.
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q1" value="D" class="text-emerald-600"> D. Để tìm ra lỗi và phòng ngừa, ngăn chặn các lỗi phát sinh trong tương lai.
            </label>
          </div>
        </div>

        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 text-xs md:text-sm space-y-2.5">
          <p class="font-semibold text-slate-900">Câu 2 (SBT 30.7): Trong phần mềm soạn thảo lập trình (IDE), có thể tạo bao nhiêu điểm dừng (breakpoint)?</p>
          <div class="space-y-1.5">
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q2" value="A" class="text-emerald-600"> A. 0
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q2" value="B" class="text-emerald-600"> B. 1
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q2" value="C" class="text-emerald-600"> C. Không hạn chế số lượng
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q2" value="D" class="text-emerald-600"> D. 10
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
          <p class="font-semibold text-slate-900">Câu 3: Xét các phát biểu sau về kiểm thử và gỡ lỗi chương trình:</p>
          <div class="space-y-2">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>a) Chương trình chạy đúng với 100 bộ dữ liệu test thì chắc chắn đã hết lỗi tuyệt đối (SBT 30.2).</span>
              <div class="flex gap-3">
                <label><input type="radio" name="q3_a" value="T"> Đúng</label>
                <label><input type="radio" name="q3_a" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>b) Điểm dừng Breakpoint giúp tạm dừng chương trình để lập trình viên quan sát biến và chạy từng bước (SBT 30.4).</span>
              <div class="flex gap-3">
                <label><input type="radio" name="q3_b" value="T"> Đúng</label>
                <label><input type="radio" name="q3_b" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>c) Viết chú thích (comment) trong mã nguồn là một phương pháp kiểm thử chương trình (SBT 30.8).</span>
              <div class="flex gap-3">
                <label><input type="radio" name="q3_c" value="T"> Đúng</label>
                <label><input type="radio" name="q3_c" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>d) Để xử lý lỗi ZeroDivisionError, ta nên thêm câu lệnh rẽ nhánh if kiểm tra mẫu số trước khi chia (SBT 30.3).</span>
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
          <span class="w-2 h-2 rounded-full bg-purple-500"></span> Phần 3: Câu hỏi Trả lời ngắn (SBT 30.6)
        </div>

        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 text-xs md:text-sm space-y-2">
          <p class="font-semibold text-slate-900">Câu 4 (SBT 30.6): Với bài toán có miền dữ liệu đầu vào là tập các số thực x &ge; 0, giá trị biên dưới chính xác bằng bao nhiêu?</p>
          <div class="flex items-center gap-2 mt-2">
            <span class="text-xs text-slate-500">Giá trị biên:</span>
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
          <p class="text-xs text-slate-500">Chèn sắp xếp dữ liệu và gỡ lỗi Printline</p>
        </div>
      </div>

      <div class="grid md:grid-cols-2 gap-4 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-emerald-800 flex items-center gap-2">
            <i class="ph-bold ph-sort-ascending"></i> Nhiệm vụ 1: Chèn sắp xếp trực tiếp khi nhập
          </div>
          <p class="text-slate-600 leading-relaxed">
            1. Cài đặt chương trình nhập n số nguyên từ bàn phím (SBT 30.9).<br>
            2. Sử dụng vòng lặp <code>while</code> và phương thức <code>A.insert(k, num)</code> để chèn đúng vị trí.<br>
            3. Chèn lệnh <code>print("[DEBUG]", A)</code> sau mỗi lần chèn.<br>
            4. Lưu tệp: <code>bai30_chen_sapxep.py</code>.
          </p>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-blue-800 flex items-center gap-2">
            <i class="ph-bold ph-bug"></i> Nhiệm vụ 2: Kiểm thử bài toán lọc BMI
          </div>
          <p class="text-slate-600 leading-relaxed">
            1. Cài đặt hàm <code>bmi(m, h)</code> và nhập danh sách học sinh (SBT 30.10).<br>
            2. Chèn các câu lệnh in giá trị trung gian theo dõi BMI của từng bạn.<br>
            3. Chạy thử với bộ test biên: chiều cao = 0 để kiểm tra bẫy lỗi chia cho 0.<br>
            4. Lưu tệp: <code>bai30_kiemthu_bmi.py</code>.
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
            <p class="text-xs text-slate-500">Toàn bộ 10 bài tập Bài 30 (Trang 61-63) • Có gợi ý & lời giải chi tiết của tác giả SGK</p>
          </div>
        </div>
        <span class="text-xs font-bold px-2.5 py-1 bg-emerald-50 text-emerald-700 rounded-full border border-emerald-200">
          Trang 130 - 131 SBT
        </span>
      </div>

      <div class="space-y-4 text-xs md:text-sm">

        <!-- SBT 30.1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 30.1 (Trang 61 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Mục đích kiểm thử</span>
          </div>
          <p class="text-slate-800">Mục đích của kiểm thử chương trình là gì?</p>
          <div class="text-slate-600 pl-2 space-y-1">
            <div>A. Để tự động sửa lỗi chương trình.</div>
            <div>B. Để tìm ra lỗi của chương trình.</div>
            <div>C. Để tìm ra lỗi và tự động sửa chương trình.</div>
            <div>D. Để tìm ra lỗi và phòng ngừa, ngăn chặn các lỗi phát sinh trong tương lai.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_1')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_1" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 130):</strong> <strong>D.</strong></p>
          </div>
        </div>

        <!-- SBT 30.2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 30.2 (Trang 61 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Nguyên lý kiểm thử</span>
          </div>
          <p class="text-slate-800">Để kiểm thử một chương trình bạn An đã tạo ra rất nhiều bộ dữ liệu test. Với tất cả các bộ dữ liệu test chương trình đều chạy đúng. Có thể kết luận chương trình hết lỗi hay chưa?</p>
          <button onclick="toggleSbtAnswer('sbt_ans_2')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_2" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 130):</strong> <strong>Chưa.</strong></p>
            <p><strong>Giải thích:</strong> Kiểm thử chỉ có chức năng phát hiện lỗi (nếu có) ứng với các bộ dữ liệu test, không có chức năng chứng minh chương trình chạy đúng với mọi bộ dữ liệu.</p>
          </div>
        </div>

        <!-- SBT 30.3 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 30.3 (Trang 61 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Sửa lỗi ZeroDivisionError</span>
          </div>
          <p class="text-slate-800">Nếu chương trình chạy bị lỗi ZeroDivisionError thì em cần sửa lỗi như thế nào?</p>
          <div class="text-slate-600 pl-2 space-y-1">
            <div>A. Đây là lỗi không thể sửa được.</div>
            <div>B. Xoá lệnh này khỏi chương trình.</div>
            <div>C. Thay thế phép toán khác.</div>
            <div>D. Tìm hiểu nguyên nhân vì sao lại xuất hiện 0 khi chia, bổ sung lệnh kiểm tra trước khi thực hiện phép chia.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_3')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_3" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 130):</strong> <strong>D.</strong></p>
          </div>
        </div>

        <!-- SBT 30.4 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 30.4 (Trang 62 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Ý nghĩa Breakpoint</span>
          </div>
          <p class="text-slate-800">Điểm dừng (break point) trong các phần mềm soạn thảo lập trình có ý nghĩa gì?</p>
          <div class="text-slate-600 pl-2 space-y-1">
            <div>A. Đó là vị trí chương trình chạy tới đó thì kết thúc.</div>
            <div>B. Đó là vị trí chương trình dừng lại để người lập trình quan sát phát hiện lỗi.</div>
            <div>C. Đó là vị trí chương trình mỗi khi chạy đến dòng lệnh đó sẽ kêu pip pip.</div>
            <div>D. Đó là vị trí chương trình tạm dừng, người lập trình sẽ quan sát các biến của chương trình và có thể điều khiển để chương trình tiếp tục chạy.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_4')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_4" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 130):</strong> <strong>D.</strong></p>
          </div>
        </div>

        <!-- SBT 30.5 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 30.5 (Trang 62 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Tính chất bộ test</span>
          </div>
          <p class="text-slate-800">Bộ dữ liệu kiểm thử (test) có những tính chất gì?</p>
          <div class="text-slate-600 pl-2 space-y-1">
            <div>A. Tính chất phát hiện lỗi của chương trình.</div>
            <div>B. Cần có càng nhiều càng tốt.</div>
            <div>C. Cần được sinh ngẫu nhiên và phủ kín các trường hợp biên của dữ liệu đầu vào bài toán.</div>
            <div>D. Không cần có tính chất gì.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_5')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_5" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 130):</strong> <strong>C.</strong></p>
          </div>
        </div>

        <!-- SBT 30.6 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 30.6 (Trang 62 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Dữ liệu vùng biên {x >= 0}</span>
          </div>
          <p class="text-slate-800">Giả sử đầu vào của dữ liệu bài toán là vùng {x >= 0}. Khi đó dữ liệu ở vùng biên là những dữ liệu nào?</p>
          <div class="grid grid-cols-2 gap-2 text-slate-600">
            <div>A. x = 0.</div>
            <div>B. x = 1000000.</div>
            <div>C. x ở gần 0.</div>
            <div>D. x ở gần 0 hoặc x rất lớn.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_6')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_6" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 130):</strong> <strong>D.</strong></p>
          </div>
        </div>

        <!-- SBT 30.7 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 30.7 (Trang 62 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Số lượng điểm dừng</span>
          </div>
          <p class="text-slate-800">Phần mềm soạn thảo lập trình có thể tạo bao nhiêu điểm dừng?</p>
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-slate-600">
            <div>A. 0.</div>
            <div>B. 1.</div>
            <div>C. Không hạn chế.</div>
            <div>D. 10.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_7')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_7" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 130):</strong> <strong>C. Không hạn chế.</strong></p>
          </div>
        </div>

        <!-- SBT 30.8 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 30.8 (Trang 62 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Các phương pháp kiểm thử</span>
          </div>
          <p class="text-slate-800">Các phương pháp nào dưới đây được coi là phương pháp kiểm thử chương trình?</p>
          <div class="text-slate-600 pl-2 space-y-1">
            <div>A. In các dữ liệu trung gian.</div>
            <div>B. Viết chú thích chi tiết trong chương trình.</div>
            <div>C. Sinh các bộ dữ liệu test để kiểm tra chương trình.</div>
            <div>D. Đặt tên biến và hàm có ý nghĩa.</div>
            <div>E. Tạo điểm dừng để quan sát và phát hiện lỗi chương trình.</div>
            <div>F. Ghi nhớ các mã lỗi ngoại lệ khi phát sinh.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_8')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_8" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 130):</strong> <strong>A, C, E.</strong></p>
          </div>
        </div>

        <!-- SBT 30.9 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 30.9 (Trang 62 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Chèn sắp xếp trực tiếp</span>
          </div>
          <p class="text-slate-800">Viết chương trình nhập số n, sau đó lần lượt nhập n số của dãy. Yêu cầu khi nhập vào các số sẽ được sắp xếp ngay theo thứ tự tăng dần. Viết chương trình sau đó thực hiện các công việc kiểm thử.</p>
          <button onclick="toggleSbtAnswer('sbt_ans_9')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_9" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-2">
            <p><strong>Đáp án tác giả SGK (Trang 130):</strong></p>
            <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">A = []
n = int(input("Nhập số tự nhiên n: "))
for i in range(n):
    num = eval(input("Nhập số thứ " + str(i + 1) + ": "))
    k = 0
    while k < len(A) and A[k] < num:
        k = k + 1
    A.insert(k, num)
print("Dãy số đã nhập:", A)</pre>
          </div>
        </div>

        <!-- SBT 30.10 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 30.10 (Trang 63 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">In thông số trung gian</span>
          </div>
          <p class="text-slate-800">Quan sát chương trình nhập danh sách học sinh tính BMI và đưa thêm các lệnh in giá trị trung gian để kiểm soát lỗi chương trình.</p>
          <button onclick="toggleSbtAnswer('sbt_ans_10')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_10" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-2">
            <p><strong>Đáp án tác giả SGK (Trang 130 - 131):</strong></p>
            <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">def bmi(m, h):
    return m / (h * h)

def NhapDL():
    DS = []
    n = int(input("Nhập số học sinh: "))
    for k in range(n):
        ten = input("Nhập tên học sinh thứ " + str(k + 1) + ": ")
        mass = float(input("Nhập cân nặng: "))
        h = float(input("Nhập chiều cao: "))
        DS.append([ten, mass, h])
    return DS

# Chương trình chính
DS = NhapDL()
DSBP = []
for k in range(len(DS)):
    hs = DS[k]
    if bmi(hs[1], hs[2]) > 25:
        DSBP.append(hs[0])
print("Danh sách học sinh béo phì trong lớp:")
for hs in DSBP:
    print(hs)</pre>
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
        fb.innerHTML = '<strong>Chính xác!</strong> Theo nguyên lý Dijkstra: kiểm thử chỉ phát hiện sự hiện diện của lỗi, chứ không thể chứng minh phần mềm không có lỗi với mọi bộ dữ liệu khả dĩ (SBT 30.2).';
        markSectionCompleted('sec-warmup');
      } else {
        btn.classList.add('border-rose-500', 'bg-rose-50');
        fb.classList.add('bg-rose-100', 'text-rose-800');
        fb.innerHTML = '<strong>Chưa chính xác!</strong> Hãy suy nghĩ xem liệu 20 bộ test đã có thể bao phủ hết mọi trường hợp bất thường như 0 điểm hay vắng thi chưa.';
      }
    }

    // 3. Trình mô phỏng Python Shell
    const sampleSnippets = {
      1: `# Mẫu 1: Phòng chống lỗi chia cho 0 (SBT 30.3)\\ndef phep_chia_an_toan(a, b):\\n    if b == 0:\\n        return 'Lỗi: Mẫu số bằng 0, không thể chia!'\\n    return a / b\\n\\nprint('10 / 2 =', phep_chia_an_toan(10, 2))\\nprint('10 / 0 =', phep_chia_an_toan(10, 0))`,
      2: `# Mẫu 2: Kiểm thử dữ liệu vùng biên x >= 0 (SBT 30.6)\\nimport math\\ndef can_bac_hai(x):\\n    if x < 0:\\n        return 'Biên ngoài: Không tính căn số âm'\\n    return math.sqrt(x)\\n\\nfor test in [0, 0.0001, 16, -5, 1000000]:\\n    print(f'x = {test:7} -> Kết quả: {can_bac_hai(test)}')`,
      3: `# Mẫu 3: Gỡ lỗi bằng in giá trị trung gian Printline (SBT 30.10)\\ndef bmi(m, h): return m / (h * h)\\n\\nhs = ['Minh', 78, 1.70]\\nchi_so = bmi(hs[1], hs[2])\\nprint(f'[PRINTLINE DEBUG] {hs[0]}: m={hs[1]}, h={hs[2]} -> BMI={chi_so:.2f}')\\nprint('Đánh giá béo phì:', chi_so > 25)`,
      4: `# Mẫu 4: Sắp xếp chèn trực tiếp khi nhập (SBT 30.9)\\nA = []\\nfor num in [15, 8, 42, 4, 23]:\\n    k = 0\\n    while k < len(A) and A[k] < num:\\n        k += 1\\n    A.insert(k, num)\\n    print(f'[DEBUG Chèn {num:2d} tại k={k}]: {A}')\\nprint('Dãy hoàn chỉnh tăng dần:', A)`
    };

    function loadSampleCode(id) {
      document.getElementById('code-input').value = sampleSnippets[id];
      document.getElementById('code-output').innerText = "Nhấn 'Chạy mã lệnh' để xem kết quả...";
    }

    function runCode() {
      const code = document.getElementById('code-input').value;
      const out = document.getElementById('code-output');
      out.innerText = "Đang chạy chương trình kiểm thử...\\n";

      setTimeout(() => {
        if (code.includes('phep_chia_an_toan')) {
          out.innerText = "10 / 2 = 5.0\\n10 / 0 = Lỗi: Mẫu số bằng 0, không thể chia!";
        } else if (code.includes('can_bac_hai')) {
          out.innerText = "x =       0 -> Kết quả: 0.0\\nx =  0.0001 -> Kết quả: 0.01\\nx =      16 -> Kết quả: 4.0\\nx =      -5 -> Kết quả: Biên ngoài: Không tính căn số âm\\nx = 1000000 -> Kết quả: 1000.0";
        } else if (code.includes('[PRINTLINE DEBUG]')) {
          out.innerText = "[PRINTLINE DEBUG] Minh: m=78, h=1.7 -> BMI=26.99\\nĐánh giá béo phì: True";
        } else if (code.includes('[DEBUG Chèn')) {
          out.innerText = "[DEBUG Chèn 15 tại k=0]: [15]\\n[DEBUG Chèn  8 tại k=0]: [8, 15]\\n[DEBUG Chèn 42 tại k=2]: [8, 15, 42]\\n[DEBUG Chèn  4 tại k=0]: [4, 8, 15, 42]\\n[DEBUG Chèn 23 tại k=3]: [4, 8, 15, 23, 42]\\nDãy hoàn chỉnh tăng dần: [4, 8, 15, 23, 42]";
        } else {
          out.innerText = "[Chương trình kết thúc thành công với mã 0]";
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
            fb.innerHTML = '🎉 <strong>Xuất sắc!</strong> Bạn đã ghép đúng toàn bộ 4 khái niệm kiểm thử!';
            markSectionCompleted('sec-interactive');
          }
        } else {
          fb.classList.add('bg-rose-100', 'text-rose-800');
          fb.innerHTML = '<strong>Chưa chính xác!</strong> Hãy xem kỹ định nghĩa và thử lại.';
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
      if (b1.includes('vùng biên') || b1.includes('biên')) correct++;
      if (b2.includes('không hạn chế')) correct++;
      if (b3.includes('zerodivisionerror')) correct++;

      if (correct === 3) {
        fb.classList.add('bg-emerald-100', 'text-emerald-800');
        fb.innerHTML = '🎉 <strong>Tuyệt vời!</strong> Bạn đã điền chính xác 3/3 thuật ngữ kiểm thử.';
        markSectionCompleted('sec-interactive');
      } else {
        fb.classList.add('bg-rose-100', 'text-rose-800');
        fb.innerHTML = `Bạn đã trả lời đúng ${correct}/3 câu. Gợi ý: câu 1 là vùng biên, câu 2 là không hạn chế, câu 3 là ZeroDivisionError.`;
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
        explanation.push('✓ Câu 1 đúng: Mục đích của kiểm thử là tìm ra lỗi và phòng ngừa lỗi trong tương lai (SBT 30.1).');
      } else {
        explanation.push('✗ Câu 1 sai: Đáp án đúng là D (tìm lỗi và phòng ngừa lỗi).');
      }

      // Q2 MCQ (C)
      const q2 = document.querySelector('input[name="q2"]:checked');
      if (q2 && q2.value === 'C') {
        score++;
        explanation.push('✓ Câu 2 đúng: Trong IDE, lập trình viên có thể tạo không hạn chế số lượng Breakpoint (SBT 30.7).');
      } else {
        explanation.push('✗ Câu 2 sai: Đáp án đúng là C (Không hạn chế số lượng).');
      }

      // Q3 TF (F, T, F, T)
      const q3a = document.querySelector('input[name="q3_a"]:checked');
      const q3b = document.querySelector('input[name="q3_b"]:checked');
      const q3c = document.querySelector('input[name="q3_c"]:checked');
      const q3d = document.querySelector('input[name="q3_d"]:checked');
      let tfScore = 0;
      if (q3a && q3a.value === 'F') tfScore++;
      if (q3b && q3b.value === 'T') tfScore++;
      if (q3c && q3c.value === 'F') tfScore++;
      if (q3d && q3d.value === 'T') tfScore++;

      if (tfScore === 4) {
        score++;
        explanation.push('✓ Câu 3 đúng cả 4 ý Đúng/Sai (a-S, b-Đ, c-S, d-Đ).');
      } else {
        explanation.push(`✗ Câu 3 đúng ${tfScore}/4 ý: a-Sai (kiểm thử không chứng minh hết lỗi), b-Đúng (Breakpoint tạm dừng xem RAM), c-Sai (comment không phải kiểm thử), d-Đúng (dùng if phòng lỗi chia 0).`);
      }

      // Q4 Short Answer (0)
      const q4 = document.getElementById('q4_input').value.trim();
      if (q4 === '0') {
        score++;
        explanation.push('✓ Câu 4 đúng: Điểm biên dưới của miền x >= 0 là số 0 (SBT 30.6).');
      } else {
        explanation.push('✗ Câu 4 sai: Với x >= 0, điểm biên dưới chính xác là 0.');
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
    out_path = os.path.join(output_dir, "bai-30-kiem-thu-va-go-loi-chuong-trinh.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Da tao thanh cong file HTML tai: {out_path}")
    return out_path

if __name__ == "__main__":
    generate_html()
