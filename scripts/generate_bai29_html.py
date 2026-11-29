# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 29: Nhận biết lỗi chương trình
Bao gồm đầy đủ 8 mục sư phạm, trình giả lập terminal, bài tập ghép cặp, điền khuyết,
trắc nghiệm 3 dạng chuẩn BGD, và Mục 8 chứa toàn bộ 11 bài tập SBT kèm lời giải thuật toán.
"""

import os

def generate_html():
    html_content = '''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Môn Tin học 10 - Bài 29: Nhận biết lỗi chương trình | VietTeach</title>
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
            Bài 29: Nhận biết lỗi chương trình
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
            <li>Phân loại chính xác 3 nhóm lỗi: Lỗi cú pháp (SyntaxError), Lỗi ngoại lệ (Exception) và Lỗi logic/ngữ nghĩa.</li>
            <li>Nhận diện nguyên nhân và đọc hiểu các lỗi ngoại lệ: TypeError, NameError, IndexError, ValueError, ZeroDivisionError.</li>
            <li>Phân biệt rạch ròi: Ngoại lệ làm dừng chương trình, còn lỗi logic chạy hết nhưng kết quả sai.</li>
            <li>Lường trước các nguy cơ lỗi khi nhập dữ liệu và viết điều kiện biên.</li>
          </ul>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
          <div class="flex items-center gap-2 font-bold text-emerald-800">
            <i class="ph-fill ph-wrench text-base text-emerald-600"></i> Về năng lực
          </div>
          <ul class="list-disc list-inside space-y-1.5 text-slate-600">
            <li>Đọc hiểu thông báo lỗi tiếng Anh (Traceback) để định vị dòng lệnh gây lỗi.</li>
            <li>Sửa nhanh các lỗi cú pháp và kiểm soát lỗi nhập liệu dữ liệu số bằng ép kiểu phù hợp.</li>
            <li>Kiểm thử logic thuật toán bằng các bộ dữ liệu test điển hình và dữ liệu biên.</li>
            <li>Khắc phục triệt để lỗi nhân chuỗi (SBT 29.6) và lỗi thuật toán sắp xếp (SBT 29.10).</li>
          </ul>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
          <div class="flex items-center gap-2 font-bold text-emerald-800">
            <i class="ph-fill ph-heart text-base text-emerald-600"></i> Về phẩm chất
          </div>
          <ul class="list-disc list-inside space-y-1.5 text-slate-600">
            <li>Thái độ điềm tĩnh, tích cực và kiên trì khi gặp lỗi lập trình.</li>
            <li>Ý thức viết mã nguồn cẩn trọng, kiểm tra tính hợp lệ của dữ liệu đầu vào.</li>
            <li>Tác phong tự kiểm tra và kiểm thử nghiêm túc trước khi nộp sản phẩm.</li>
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
          <p class="text-xs text-slate-500">Tình huống thực tế: Chương trình chạy trơn tru nhưng kết quả sai</p>
        </div>
      </div>

      <div class="bg-amber-50/70 border border-amber-200 rounded-xl p-5 mb-5 space-y-3">
        <h3 class="text-sm font-bold text-amber-900 flex items-center gap-2">
          <i class="ph-bold ph-lightbulb"></i> Bài toán thực tế (SBT 29.6): Tại sao 5 * 3 lại bằng '555'?
        </h3>
        <p class="text-xs md:text-sm text-slate-700 leading-relaxed">
          Một bạn học sinh viết đoạn mã nhân đôi số tự nhiên:
        </p>
        <pre class="bg-slate-900 text-emerald-400 p-3 rounded-xl font-mono text-xs">n = input("Nhập số tự nhiên n: ")
k = int(input("Nhập số lần cần nhân lên: "))
print("Kết quả là:", n * k)</pre>
        <p class="text-xs md:text-sm text-slate-700 leading-relaxed">
          Khi nhập n = 5, k = 3, màn hình lại in ra: <strong>'555'</strong> thay vì số 15! Chương trình không có bất kỳ dòng chữ đỏ báo lỗi nào. Đây là loại lỗi gì trong lập trình?
        </p>
      </div>

      <div class="p-4 bg-slate-50 rounded-xl border border-slate-200">
        <p class="text-xs md:text-sm font-semibold text-slate-800 mb-3">
          Câu hỏi tương tác: Lỗi chương trình chạy hết từ đầu đến cuối nhưng kết quả bị sai thuộc nhóm nào?
        </p>
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs md:text-sm" id="warmup-options">
          <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg bg-white border border-slate-200 hover:border-slate-300 transition">
            A. Lỗi cú pháp (SyntaxError)
          </button>
          <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg bg-white border border-slate-200 hover:border-slate-300 transition">
            B. Lỗi ngoại lệ (Runtime Exception)
          </button>
          <button onclick="checkWarmupAnswer(this, true)" class="p-3 text-left rounded-lg bg-white border border-slate-200 hover:border-slate-300 transition font-medium">
            C. Lỗi logic / Ngữ nghĩa (Semantic Error)
          </button>
          <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg bg-white border border-slate-200 hover:border-slate-300 transition">
            D. Không phải lỗi, máy tính luôn đúng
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
          <p class="text-xs text-slate-500">Phân loại 3 nhóm lỗi và bảng tra cứu mã lỗi ngoại lệ</p>
        </div>
      </div>

      <div class="space-y-6 text-xs md:text-sm">
        <!-- 3.1. Ba nhóm lỗi cơ bản -->
        <div class="border border-slate-200 rounded-xl p-5 bg-slate-50/50">
          <h3 class="text-base font-bold text-slate-900 mb-2 flex items-center gap-2">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white flex items-center justify-center text-xs">1</span>
            Ba nhóm lỗi cơ bản trong lập trình Python
          </h3>
          <div class="grid md:grid-cols-3 gap-3 my-3">
            <div class="p-3.5 rounded-xl bg-white border border-slate-200 space-y-1.5">
              <span class="font-bold text-rose-700 flex items-center gap-1">
                <i class="ph-bold ph-x-circle"></i> 1. Lỗi cú pháp (SyntaxError)
              </span>
              <p class="text-slate-600 text-xs">
                Viết sai quy tắc ngữ pháp của Python (thiếu dấu <code>:</code>, sai thụt lề, tên biến bắt đầu bằng số như <code>123ab</code> - SBT 29.2).<br>
                <em>Bị phát hiện ngay khi dịch chương trình trước khi chạy.</em>
              </p>
            </div>
            <div class="p-3.5 rounded-xl bg-white border border-slate-200 space-y-1.5">
              <span class="font-bold text-amber-700 flex items-center gap-1">
                <i class="ph-bold ph-warning"></i> 2. Lỗi ngoại lệ (Exceptions)
              </span>
              <p class="text-slate-600 text-xs">
                Cú pháp đúng nhưng gặp thao tác bất khả thi khi thực thi (chia cho 0, chỉ số vượt biên, sai kiểu - SBT 29.3).<br>
                <em>Chương trình dừng lại ngay lập tức và in thông báo màu đỏ (Traceback).</em>
              </p>
            </div>
            <div class="p-3.5 rounded-xl bg-white border border-slate-200 space-y-1.5">
              <span class="font-bold text-blue-700 flex items-center gap-1">
                <i class="ph-bold ph-question"></i> 3. Lỗi logic / Ngữ nghĩa
              </span>
              <p class="text-slate-600 text-xs">
                Chương trình chạy trơn tru đến lệnh cuối cùng nhưng kết quả đầu ra sai so với yêu cầu thuật toán (SBT 29.6, 29.10).<br>
                <em>Khó phát hiện nhất vì máy tính không thể tự báo lỗi.</em>
              </p>
            </div>
          </div>
        </div>

        <!-- 3.2. Bảng tra cứu mã lỗi ngoại lệ -->
        <div class="border border-slate-200 rounded-xl p-5 bg-slate-50/50">
          <h3 class="text-base font-bold text-slate-900 mb-2 flex items-center gap-2">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white flex items-center justify-center text-xs">2</span>
            Bảng tra cứu các mã lỗi ngoại lệ (Exceptions) thường gặp
          </h3>
          <div class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-xs">
              <thead>
                <tr class="bg-slate-200/70 text-slate-800 font-bold">
                  <th class="p-2.5 border border-slate-300">Mã lỗi ngoại lệ</th>
                  <th class="p-2.5 border border-slate-300">Ý nghĩa & Nguyên nhân</th>
                  <th class="p-2.5 border border-slate-300">Ví dụ minh hoạ từ SBT</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-200 bg-white">
                <tr>
                  <td class="p-2.5 border border-slate-300 font-mono font-bold text-rose-700">TypeError</td>
                  <td class="p-2.5 border border-slate-300">Thao tác không tương thích với kiểu dữ liệu, hoặc gọi hàm thiếu/thừa đối số.</td>
                  <td class="p-2.5 border border-slate-300 font-mono text-[11px]">list(12) (SBT 29.1) • f(10) thiếu tham số (SBT 29.7)</td>
                </tr>
                <tr>
                  <td class="p-2.5 border border-slate-300 font-mono font-bold text-rose-700">NameError</td>
                  <td class="p-2.5 border border-slate-300">Truy cập tên biến hoặc hàm chưa được định nghĩa (thường do gõ sai chính tả/chữ hoa).</td>
                  <td class="p-2.5 border border-slate-300 font-mono text-[11px]">Print("Hi") viết hoa chữ P (SBT 29.5) • prime(n) chưa viết</td>
                </tr>
                <tr>
                  <td class="p-2.5 border border-slate-300 font-mono font-bold text-rose-700">IndexError</td>
                  <td class="p-2.5 border border-slate-300">Truy cập chỉ số vượt quá phạm vi của danh sách hoặc xâu kí tự.</td>
                  <td class="p-2.5 border border-slate-300 font-mono text-[11px]">s = "abc"; s[10] (SBT 29.8) • A[3] với len(A)=3 (SBT 29.4)</td>
                </tr>
                <tr>
                  <td class="p-2.5 border border-slate-300 font-mono font-bold text-rose-700">ValueError</td>
                  <td class="p-2.5 border border-slate-300">Kiểu dữ liệu hợp lệ nhưng giá trị không thể chuyển đổi được.</td>
                  <td class="p-2.5 border border-slate-300 font-mono text-[11px]">int("1.5") hoặc int("abc") (SBT 29.9, 29.11)</td>
                </tr>
                <tr>
                  <td class="p-2.5 border border-slate-300 font-mono font-bold text-rose-700">ZeroDivisionError</td>
                  <td class="p-2.5 border border-slate-300">Thực hiện phép chia (/ hoặc // hoặc %) cho số 0.</td>
                  <td class="p-2.5 border border-slate-300 font-mono text-[11px]">10 / 0 • x % 0</td>
                </tr>
              </tbody>
            </table>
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
          <p class="text-xs text-slate-500">Mô phỏng các tình huống lỗi và xem thông báo Traceback trực quan</p>
        </div>
      </div>

      <!-- SAMPLES BUTTONS -->
      <div class="flex flex-wrap gap-2 mb-4 text-xs">
        <button onclick="loadSampleCode(1)" class="px-3 py-1.5 bg-slate-100 hover:bg-emerald-100 hover:text-emerald-800 rounded-lg border border-slate-200 font-medium transition">
          Mẫu 1: Lỗi cú pháp (SBT 29.2)
        </button>
        <button onclick="loadSampleCode(2)" class="px-3 py-1.5 bg-slate-100 hover:bg-emerald-100 hover:text-emerald-800 rounded-lg border border-slate-200 font-medium transition">
          Mẫu 2: Lỗi ngoại lệ TypeError & IndexError (SBT 29.1, 29.8)
        </button>
        <button onclick="loadSampleCode(3)" class="px-3 py-1.5 bg-slate-100 hover:bg-emerald-100 hover:text-emerald-800 rounded-lg border border-slate-200 font-medium transition">
          Mẫu 3: Lỗi logic nhân chuỗi (SBT 29.6)
        </button>
        <button onclick="loadSampleCode(4)" class="px-3 py-1.5 bg-slate-100 hover:bg-emerald-100 hover:text-emerald-800 rounded-lg border border-slate-200 font-medium transition">
          Mẫu 4: Sửa lỗi logic sắp xếp (SBT 29.10)
        </button>
      </div>

      <!-- TERMINAL BOX -->
      <div class="bg-slate-900 rounded-xl overflow-hidden shadow-inner border border-slate-800">
        <div class="bg-slate-800/80 px-4 py-2 flex items-center justify-between text-xs text-slate-400 border-b border-slate-700/50">
          <div class="flex items-center gap-2">
            <span class="w-3 h-3 rounded-full bg-rose-500 inline-block"></span>
            <span class="w-3 h-3 rounded-full bg-amber-500 inline-block"></span>
            <span class="w-3 h-3 rounded-full bg-emerald-500 inline-block"></span>
            <span class="ml-2 font-mono text-slate-300">python3_debug_simulator.py</span>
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
          <p class="text-xs text-slate-500">Nhận diện mã lỗi và ghép nối đúng nguyên nhân phát sinh</p>
        </div>
      </div>

      <!-- GHÉP CẶP -->
      <div>
        <h3 class="text-sm font-bold text-slate-900 mb-3 flex items-center gap-2">
          <i class="ph-bold ph-arrows-left-right text-emerald-600"></i> Bài tập 1: Ghép nối mã lỗi và tình huống gây lỗi
        </h3>
        <p class="text-xs text-slate-600 mb-3">Nhấp chọn mã lỗi ở cột trái rồi nhấp chọn tình huống tương ứng ở cột phải:</p>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs" id="matching-container">
          <div class="space-y-2" id="left-col">
            <button onclick="selectLeft(this, 'syntax')" class="match-left w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 font-mono transition">
              1. SyntaxError
            </button>
            <button onclick="selectLeft(this, 'type')" class="match-left w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 font-mono transition">
              2. TypeError
            </button>
            <button onclick="selectLeft(this, 'index')" class="match-left w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 font-mono transition">
              3. IndexError
            </button>
            <button onclick="selectLeft(this, 'logic')" class="match-left w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 font-mono transition">
              4. Lỗi Logic
            </button>
          </div>
          <div class="space-y-2" id="right-col">
            <button onclick="selectRight(this, 'type')" class="match-right w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 transition">
              A. Gọi hàm list(12) với số nguyên không thể duyệt lặp (SBT 29.1).
            </button>
            <button onclick="selectRight(this, 'syntax')" class="match-right w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 transition">
              B. Đặt tên biến bắt đầu bằng số như 123ab = [1, 2, 3] (SBT 29.2).
            </button>
            <button onclick="selectRight(this, 'logic')" class="match-right w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 transition">
              C. Nhân chuỗi '5' * 3 ra '555' thay vì số 15 (SBT 29.6).
            </button>
            <button onclick="selectRight(this, 'index')" class="match-right w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 transition">
              D. Truy cập s[10] khi chuỗi s chỉ có độ dài bằng 3 (SBT 29.8).
            </button>
          </div>
        </div>
        <div id="matching-feedback" class="mt-3 p-3 rounded-lg text-xs hidden"></div>
      </div>

      <!-- ĐIỀN KHUYẾT -->
      <div class="border-t border-slate-100 pt-6">
        <h3 class="text-sm font-bold text-slate-900 mb-2 flex items-center gap-2">
          <i class="ph-bold ph-pencil-simple text-blue-600"></i> Bài tập 2: Điền tên mã lỗi thích hợp
        </h3>
        <p class="text-xs text-slate-600 mb-3">Điền các mã lỗi thích hợp (<code>SyntaxError</code>, <code>ValueError</code>, <code>NameError</code>) vào chỗ trống:</p>
        <div class="space-y-3 text-xs md:text-sm">
          <div class="p-3 bg-slate-50 rounded-lg border border-slate-200">
            1. Khi gõ nhầm lệnh in chữ hoa <code>Print("Xin chào")</code>, Python sẽ báo lỗi ngoại lệ 
            <input type="text" id="blank-1" class="w-28 px-2 py-0.5 border border-slate-300 rounded font-mono text-center focus:border-emerald-500 focus:outline-none" placeholder="...">.
          </div>
          <div class="p-3 bg-slate-50 rounded-lg border border-slate-200">
            2. Khi nhập số thực 1.5 vào câu lệnh <code>int(input())</code>, Python sẽ phát sinh lỗi 
            <input type="text" id="blank-2" class="w-28 px-2 py-0.5 border border-slate-300 rounded font-mono text-center focus:border-emerald-500 focus:outline-none" placeholder="...">.
          </div>
          <div class="p-3 bg-slate-50 rounded-lg border border-slate-200">
            3. Khi thiếu dấu hai chấm <code>:</code> ở cuối dòng lệnh if hoặc for, chương trình phát sinh lỗi 
            <input type="text" id="blank-3" class="w-28 px-2 py-0.5 border border-slate-300 rounded font-mono text-center focus:border-emerald-500 focus:outline-none" placeholder="...">.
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
          <span class="w-2 h-2 rounded-full bg-emerald-500"></span> Phần 1: Câu hỏi nhiều lựa chọn (SBT 29.2 & 29.8)
        </div>

        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 text-xs md:text-sm space-y-2.5">
          <p class="font-semibold text-slate-900">Câu 1 (SBT 29.2): Lệnh sau có lỗi không? Nếu có thì thuộc loại nào: <code>123ab = {1, 2, 3}</code></p>
          <div class="space-y-1.5">
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q1" value="A" class="text-emerald-600"> A. Lỗi cú pháp (SyntaxError)
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q1" value="B" class="text-emerald-600"> B. Lỗi ngoại lệ (TypeError)
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q1" value="C" class="text-emerald-600"> C. Lỗi logic
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q1" value="D" class="text-emerald-600"> D. Không có lỗi
            </label>
          </div>
        </div>

        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 text-xs md:text-sm space-y-2.5">
          <p class="font-semibold text-slate-900">Câu 2 (SBT 29.8): Cho chuỗi s = "abc". Lệnh gọi s[10] sẽ phát sinh mã lỗi ngoại lệ nào?</p>
          <div class="space-y-1.5">
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q2" value="A" class="text-emerald-600"> A. SyntaxError
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q2" value="B" class="text-emerald-600"> B. NameError
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q2" value="C" class="text-emerald-600"> C. TypeError
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q2" value="D" class="text-emerald-600"> D. IndexError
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
          <p class="font-semibold text-slate-900">Câu 3: Xét các phát biểu sau về lỗi chương trình trong Python:</p>
          <div class="space-y-2">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>a) Lỗi cú pháp được phát hiện trước khi chương trình bắt đầu chạy thực thi.</span>
              <div class="flex gap-3">
                <label><input type="radio" name="q3_a" value="T"> Đúng</label>
                <label><input type="radio" name="q3_a" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>b) Khi gặp lỗi ngoại lệ, chương trình vẫn tiếp tục chạy bình thường đến lệnh cuối cùng.</span>
              <div class="flex gap-3">
                <label><input type="radio" name="q3_b" value="T"> Đúng</label>
                <label><input type="radio" name="q3_b" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>c) Lỗi logic là loại lỗi nguy hiểm nhất vì máy tính không thể tự phát hiện bằng thông báo lỗi màu đỏ.</span>
              <div class="flex gap-3">
                <label><input type="radio" name="q3_c" value="T"> Đúng</label>
                <label><input type="radio" name="q3_c" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>d) Lệnh gọi hàm thiếu đối số theo vị trí sẽ phát sinh lỗi ngoại lệ TypeError (SBT 29.7).</span>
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
          <span class="w-2 h-2 rounded-full bg-purple-500"></span> Phần 3: Câu hỏi Trả lời ngắn (SBT 29.9)
        </div>

        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 text-xs md:text-sm space-y-2">
          <p class="font-semibold text-slate-900">Câu 4 (SBT 29.9): Khi người dùng nhập chuỗi "1.5" vào câu lệnh <code>int(input())</code>, tên mã lỗi ngoại lệ phát sinh là gì?</p>
          <div class="flex items-center gap-2 mt-2">
            <span class="text-xs text-slate-500">Tên mã lỗi:</span>
            <input type="text" id="q4_input" class="w-36 px-3 py-1 border border-slate-300 rounded font-mono font-bold text-slate-900 text-center focus:border-emerald-500 focus:outline-none" placeholder="...">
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
          <p class="text-xs text-slate-500">Chẩn đoán thông báo Traceback và sửa lỗi logic</p>
        </div>
      </div>

      <div class="grid md:grid-cols-2 gap-4 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-emerald-800 flex items-center gap-2">
            <i class="ph-bold ph-terminal"></i> Nhiệm vụ 1: Chẩn đoán 4 mã lỗi ngoại lệ
          </div>
          <p class="text-slate-600 leading-relaxed">
            1. Khởi động Python IDLE, lần lượt thực thi các lệnh gây lỗi: <code>list(12)</code>, <code>Print("Hi")</code>, <code>"abc"[10]</code>, <code>int("1.5")</code>.<br>
            2. Đọc dòng cuối cùng của Traceback để xác định mã lỗi và nguyên nhân.<br>
            3. Sửa lại mã lệnh để chương trình chạy thành công.<br>
            4. Lưu tệp: <code>bai29_chandoan.py</code>.
          </p>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-blue-800 flex items-center gap-2">
            <i class="ph-bold ph-check-circle"></i> Nhiệm vụ 2: Khắc phục lỗi logic nhập liệu
          </div>
          <p class="text-slate-600 leading-relaxed">
            1. Cài đặt lại đoạn mã nhân số (SBT 29.6) với phép ép kiểu số nguyên.<br>
            2. Cài đặt chương trình phân loại số nguyên tố và hợp số (SBT 29.11).<br>
            3. Thêm cấu trúc điều kiện xử lý riêng cho số 0, 1 và các số âm để không bị lỗi logic.<br>
            4. Lưu tệp: <code>bai29_sua_logic.py</code>.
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
            <p class="text-xs text-slate-500">Toàn bộ 11 bài tập Bài 29 (Trang 59-61) • Có gợi ý & lời giải chi tiết của tác giả SGK</p>
          </div>
        </div>
        <span class="text-xs font-bold px-2.5 py-1 bg-emerald-50 text-emerald-700 rounded-full border border-emerald-200">
          Trang 129 - 130 SBT
        </span>
      </div>

      <div class="space-y-4 text-xs md:text-sm">

        <!-- SBT 29.1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 29.1 (Trang 59 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Loại lỗi list(12)</span>
          </div>
          <p class="text-slate-800">Xác định loại lỗi của câu lệnh sau: <code>>>> A = list(12)</code></p>
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-slate-600">
            <div>A. Lỗi cú pháp.</div>
            <div>B. Lỗi ngoại lệ.</div>
            <div>C. Lỗi khác.</div>
            <div>D. Không có lỗi.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_1')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_1" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 129):</strong> <strong>B.</strong></p>
            <p><strong>Giải thích:</strong> Lỗi ngoại lệ <code>TypeError: 'int' object is not iterable</code> vì số nguyên 12 không phải kiểu dữ liệu có thể lặp.</p>
          </div>
        </div>

        <!-- SBT 29.2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 29.2 (Trang 60 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Tên biến bắt đầu bằng số</span>
          </div>
          <p class="text-slate-800">Lệnh sau có lỗi không? Nếu có thì lỗi thuộc loại nào?</p>
          <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">123ab = {1, 2, 3}
print(123ab)</pre>
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-slate-600">
            <div>A. Lỗi cú pháp.</div>
            <div>B. Lỗi ngoại lệ.</div>
            <div>C. Lỗi khác.</div>
            <div>D. Không có lỗi.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_2')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_2" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 129):</strong> <strong>A.</strong></p>
            <p><strong>Giải thích:</strong> Tên biến bắt đầu bằng số vi phạm cú pháp đặt tên định danh của Python (<code>SyntaxError</code>).</p>
          </div>
        </div>

        <!-- SBT 29.3 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 29.3 (Trang 60 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Khái niệm lỗi ngoại lệ</span>
          </div>
          <p class="text-slate-800">Lỗi ngoại lệ trong Python là lỗi gì?</p>
          <div class="text-slate-600 pl-2 space-y-1">
            <div>A. Lỗi khi viết một câu lệnh sai cú pháp của ngôn ngữ lập trình.</div>
            <div>B. Lỗi khi truy cập một biến chưa được khai báo.</div>
            <div>C. Lỗi khi không thể thực hiện một lệnh nào đó của chương trình.</div>
            <div>D. Lỗi khi chương trình biên dịch sang tệp exe.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_3')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_3" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 129):</strong> <strong>C.</strong></p>
            <p><strong>Giải thích:</strong> Lỗi ngoại lệ là lỗi xuất hiện trong thời gian chạy (runtime) khi máy tính không thể thực thi câu lệnh.</p>
          </div>
        </div>

        <!-- SBT 29.4 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 29.4 (Trang 60 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Duyệt mảng vượt biên</span>
          </div>
          <p class="text-slate-800">Chương trình sau có lỗi không? Nếu có thì lỗi thuộc loại nào?</p>
          <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">A = [1, 2, 3]
for i in range(4):
    print(A[i])</pre>
          <button onclick="toggleSbtAnswer('sbt_ans_4')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_4" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 129):</strong> <strong>Có lỗi. Đó là lỗi ngoại lệ.</strong></p>
            <p><strong>Giải thích:</strong> Lỗi <code>IndexError: list index out of range</code> khi i = 3.</p>
          </div>
        </div>

        <!-- SBT 29.5 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 29.5 (Trang 60 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Viết hoa chữ P trong Print</span>
          </div>
          <p class="text-slate-800">Chương trình sau có lỗi không? Nếu có thì lỗi thuộc loại nào?</p>
          <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">n = 10
for i in range(n):
    Print(i, end = " ")</pre>
          <button onclick="toggleSbtAnswer('sbt_ans_5')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_5" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 129):</strong> <strong>Có lỗi. Đó là lỗi ngoại lệ.</strong></p>
            <p><strong>Giải thích:</strong> Lỗi ngoại lệ <code>NameError: name 'Print' is not defined</code> vì Python phân biệt hoa/thường.</p>
          </div>
        </div>

        <!-- SBT 29.6 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 29.6 (Trang 60 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Nhân bản xâu</span>
          </div>
          <p class="text-slate-800">Đoạn chương trình sau có lỗi không? Nếu có thì lỗi thuộc loại nào?</p>
          <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">n = input("Nhập số tự nhiên n: ")
k = int(input("Nhập số lần cần nhân lên: "))
print("Kết quả là:", n * k)</pre>
          <button onclick="toggleSbtAnswer('sbt_ans_6')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_6" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 129):</strong> <strong>Có lỗi, lỗi này thuộc loại ngữ nghĩa, không thuộc lỗi ngoại lệ hay lỗi cú pháp.</strong></p>
            <p><strong>Giải thích:</strong> n là chuỗi kí tự nên n * k lặp lại xâu thay vì nhân toán học. Cần sửa thành <code>int(n) * k</code>.</p>
          </div>
        </div>

        <!-- SBT 29.7 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 29.7 (Trang 60 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Thiếu đối số khi gọi hàm</span>
          </div>
          <p class="text-slate-800">Trong lời gọi hàm, nếu các đối số được truyền vào hàm bị thiếu thì lỗi ngoại lệ phát sinh thuộc loại nào dưới đây?</p>
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-slate-600">
            <div>A. SyntaxError.</div>
            <div>B. NameError.</div>
            <div>C. TypeError.</div>
            <div>D. Không lỗi.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_7')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_7" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 129):</strong> <strong>C. TypeError.</strong></p>
          </div>
        </div>

        <!-- SBT 29.8 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 29.8 (Trang 60 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Chỉ số chuỗi s[10]</span>
          </div>
          <p class="text-slate-800">Các lệnh sau sẽ phát sinh lỗi ngoại lệ nào?</p>
          <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">>>> s = "abc"
>>> s[10]</pre>
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-slate-600">
            <div>A. SyntaxError.</div>
            <div>B. NameError.</div>
            <div>C. TypeError.</div>
            <div>D. IndexError.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_8')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_8" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 129):</strong> <strong>D. IndexError.</strong></p>
          </div>
        </div>

        <!-- SBT 29.9 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 29.9 (Trang 60-61 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Nhập 1.5 vào int()</span>
          </div>
          <p class="text-slate-800">Giả sử chương trình có lệnh: <code>n = int(input("Nhập số nguyên n: "))</code>. Khi nhập 1.5 thì chương trình có lỗi ngoại lệ nào?</p>
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-slate-600">
            <div>A. SyntaxError.</div>
            <div>B. ValueError.</div>
            <div>C. TypeError.</div>
            <div>D. IndexError.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_9')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_9" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 130):</strong> <strong>B. ValueError.</strong></p>
          </div>
        </div>

        <!-- SBT 29.10 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 29.10 (Trang 61 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Sắp xếp mảng sai</span>
          </div>
          <p class="text-slate-800">Yêu cầu sắp xếp dãy tăng dần. Dãy gốc: [3, 1, 8, 10, 5]. Kết quả thu được: [1, 3, 8, 5, 10]. Chương trình có lỗi không? Nếu có thì thuộc loại gì?</p>
          <button onclick="toggleSbtAnswer('sbt_ans_10')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_10" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 130):</strong> <strong>Có lỗi. Đây là lỗi loại 3, tức là lỗi ngữ nghĩa bên trong chương trình, không phải lỗi ngoại lệ.</strong></p>
            <p><strong>Giải thích:</strong> Dãy kết quả số 8 đứng trước số 5 nên chưa được sắp xếp tăng dần.</p>
          </div>
        </div>

        <!-- SBT 29.11 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 29.11 (Trang 61 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Phân tích nguy cơ lỗi</span>
          </div>
          <p class="text-slate-800">Các lệnh sau khi thực hiện có thể sinh lỗi không? Nếu có thì lỗi có thể là gì?</p>
          <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">1. n = int(input("Nhập số nguyên n: "))
2. if prime(n):
3.     print(n, "là số nguyên tố")
4. else:
5.     print(n, "là hợp số")</pre>
          <button onclick="toggleSbtAnswer('sbt_ans_11')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_11" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-2">
            <p><strong>Đáp án tác giả SGK (Trang 130):</strong></p>
            <ul class="list-disc list-inside space-y-1 text-slate-700">
              <li>Lệnh 1 có thể phát sinh lỗi <code>ValueError</code> khi người dùng nhập dữ liệu chưa chính xác (nhập chữ cái hoặc số thực có dấu chấm).</li>
              <li>Lệnh 3 (hoặc 2) có thể phát sinh lỗi <code>NameError</code> khi hàm <code>prime()</code> chưa được định nghĩa.</li>
              <li>Kết quả của chương trình có thể sai nếu hàm <code>prime()</code> không được viết chính xác, hoặc khi nhập n &lt;= 1 chương trình in ra n 'là hợp số' (trong khi 0, 1 và số âm không phải là hợp số). Khi đó chương trình có lỗi lôgic bên trong.</li>
            </ul>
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
        fb.innerHTML = '<strong>Chính xác!</strong> Đây là <code>Lỗi logic / Ngữ nghĩa (Semantic Error)</code>: chương trình không bị dừng đột ngột nhưng cho ra kết quả sai so với mục tiêu thực tế.';
        markSectionCompleted('sec-warmup');
      } else {
        btn.classList.add('border-rose-500', 'bg-rose-50');
        fb.classList.add('bg-rose-100', 'text-rose-800');
        fb.innerHTML = '<strong>Chưa chính xác!</strong> Vì chương trình chạy không hề báo lỗi màu đỏ nên không phải lỗi cú pháp hay ngoại lệ.';
      }
    }

    // 3. Trình mô phỏng Python Shell
    const sampleSnippets = {
      1: `# Mẫu 1: Lỗi cú pháp đặt tên biến (SBT 29.2)\\n# Tên biến bắt đầu bằng số là vi phạm cú pháp\\ntry:\\n    exec('123ab = [1, 2, 3]')\\nexcept SyntaxError as e:\\n    print('Bắt được lỗi SyntaxError:', e)`,
      2: `# Mẫu 2: Lỗi ngoại lệ TypeError & IndexError (SBT 29.1, 29.8)\\ntry:\\n    A = list(12)\\nexcept TypeError as e:\\n    print('TypeError (list trên số nguyên):', e)\\n\\ntry:\\n    s = 'abc'; print(s[10])\\nexcept IndexError as e:\\n    print('IndexError (vượt chỉ số):', e)`,
      3: `# Mẫu 3: Lỗi logic nhân chuỗi (SBT 29.6)\\nn_str = '5'\\nk = 3\\nprint('Kết quả sai logic:', n_str * k)\\nprint('Kết quả đúng toán học:', int(n_str) * k)`,
      4: `# Mẫu 4: Sắp xếp đúng logic (SBT 29.10)\\nA_sai = [1, 3, 8, 5, 10]\\nprint('Dãy sai logic:', A_sai)\\nA_dung = sorted([3, 1, 8, 10, 5])\\nprint('Dãy sắp xếp đúng:', A_dung)`
    };

    function loadSampleCode(id) {
      document.getElementById('code-input').value = sampleSnippets[id];
      document.getElementById('code-output').innerText = "Nhấn 'Chạy mã lệnh' để xem kết quả...";
    }

    function runCode() {
      const code = document.getElementById('code-input').value;
      const out = document.getElementById('code-output');
      out.innerText = "Đang phân tích và thực thi mã nguồn...\\n";

      setTimeout(() => {
        if (code.includes('SyntaxError')) {
          out.innerText = "Bắt được lỗi SyntaxError: invalid decimal literal\\n>>> Lỗi cú pháp được phát hiện ngay khi dịch chương trình!";
        } else if (code.includes('TypeError')) {
          out.innerText = "TypeError (list trên số nguyên): 'int' object is not iterable\\nIndexError (vượt chỉ số): string index out of range";
        } else if (code.includes('n_str')) {
          out.innerText = "Kết quả sai logic: 555\\nKết quả đúng toán học: 15";
        } else if (code.includes('A_sai')) {
          out.innerText = "Dãy sai logic: [1, 3, 8, 5, 10]\\nDãy sắp xếp đúng: [1, 3, 5, 8, 10]";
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
          fb.innerHTML = '<strong>Chính xác!</strong> Bạn đã ghép đúng 1 cặp mã lỗi.';
          matchedPairs++;
          if (matchedPairs === 4) {
            fb.innerHTML = '🎉 <strong>Xuất sắc!</strong> Bạn đã phân biệt chính xác toàn bộ 4 mã lỗi!';
            markSectionCompleted('sec-interactive');
          }
        } else {
          fb.classList.add('bg-rose-100', 'text-rose-800');
          fb.innerHTML = '<strong>Chưa chính xác!</strong> Hãy xem kỹ bản chất mã lỗi và thử lại.';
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
      if (b1.includes('nameerror')) correct++;
      if (b2.includes('valueerror')) correct++;
      if (b3.includes('syntaxerror')) correct++;

      if (correct === 3) {
        fb.classList.add('bg-emerald-100', 'text-emerald-800');
        fb.innerHTML = '🎉 <strong>Tuyệt vời!</strong> Bạn đã điền đúng 3/3 tên mã lỗi chuẩn xác.';
        markSectionCompleted('sec-interactive');
      } else {
        fb.classList.add('bg-rose-100', 'text-rose-800');
        fb.innerHTML = `Bạn đã trả lời đúng ${correct}/3 câu. Gợi ý: câu 1 là NameError, câu 2 là ValueError, câu 3 là SyntaxError.`;
      }
    }

    // 6. Chấm điểm trắc nghiệm 3 dạng thức
    function submitFullQuiz() {
      let score = 0;
      let total = 4;
      let explanation = [];

      // Q1 MCQ (A)
      const q1 = document.querySelector('input[name="q1"]:checked');
      if (q1 && q1.value === 'A') {
        score++;
        explanation.push('✓ Câu 1 đúng: Tên biến bắt đầu bằng số là lỗi cú pháp SyntaxError (SBT 29.2).');
      } else {
        explanation.push('✗ Câu 1 sai: Đáp án đúng là A (Lỗi cú pháp).');
      }

      // Q2 MCQ (D)
      const q2 = document.querySelector('input[name="q2"]:checked');
      if (q2 && q2.value === 'D') {
        score++;
        explanation.push('✓ Câu 2 đúng: s[10] vượt quá độ dài chuỗi phát sinh IndexError (SBT 29.8).');
      } else {
        explanation.push('✗ Câu 2 sai: Đáp án đúng là D (IndexError).');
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
        explanation.push(`✗ Câu 3 đúng ${tfScore}/4 ý: a-Đúng (phát hiện trước khi chạy), b-Sai (ngoại lệ làm dừng chương trình ngay), c-Đúng (lỗi logic khó phát hiện nhất), d-Đúng (thiếu tham số gây TypeError).`);
      }

      // Q4 Short Answer (ValueError)
      const q4 = document.getElementById('q4_input').value.trim().toLowerCase();
      if (q4.includes('valueerror')) {
        score++;
        explanation.push('✓ Câu 4 đúng: int("1.5") phát sinh lỗi ngoại lệ ValueError (SBT 29.9).');
      } else {
        explanation.push('✗ Câu 4 sai: Đáp án chính xác là ValueError.');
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
    out_path = os.path.join(output_dir, "bai-29-nhan-biet-loi-chuong-trinh.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Da tao thanh cong file HTML tai: {out_path}")
    return out_path

if __name__ == "__main__":
    generate_html()
