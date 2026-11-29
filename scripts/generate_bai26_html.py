# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 26: Hàm trong Python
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
  <title>Môn Tin học 10 - Bài 26: Hàm trong Python | VietTeach</title>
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
            Bài 26: Hàm trong Python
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
            <li>Hiểu rõ khái niệm hàm trong lập trình để đóng gói và tái sử dụng mã nguồn.</li>
            <li>Nắm vững cú pháp <code>def</code>, danh sách tham số, thụt lề 4 space và cách gọi hàm.</li>
            <li>Phân biệt hàm trả lại giá trị (<code>return</code>) và hàm không trả lại giá trị (thủ tục, trả về <code>None</code>).</li>
            <li>Hiểu rõ hàm và thủ tục trong Python là đồng nhất; nắm quy tắc đặt tên hàm tránh trùng từ khoá.</li>
          </ul>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
          <div class="flex items-center gap-2 font-bold text-emerald-800">
            <i class="ph-fill ph-wrench text-base text-emerald-600"></i> Về năng lực
          </div>
          <ul class="list-disc list-inside space-y-1.5 text-slate-600">
            <li>Tự xây dựng các hàm giải quyết bài toán số học: nhập dữ liệu, đếm ước số, tính tổng ước số.</li>
            <li>Làm chủ kỹ thuật trả về nhiều giá trị đồng thời dạng tuple (<code>return p, q</code>).</li>
            <li>Áp dụng tư duy chia để trị, phân rã chương trình lớn thành các mô đun con độc lập.</li>
            <li>Nâng cao kỹ năng kiểm thử và gỡ lỗi từng hàm thành phần.</li>
          </ul>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
          <div class="flex items-center gap-2 font-bold text-emerald-800">
            <i class="ph-fill ph-heart text-base text-emerald-600"></i> Về phẩm chất
          </div>
          <ul class="list-disc list-inside space-y-1.5 text-slate-600">
            <li>Ý thức tối ưu hoá mã nguồn theo nguyên lý DRY (Don't Repeat Yourself).</li>
            <li>Tư duy cẩn trọng, tính chính xác khi thiết kế giao diện đầu vào/đầu ra của hàm.</li>
            <li>Tác phong làm việc khoa học, tuân thủ quy chuẩn PEP 8.</li>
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
          <p class="text-xs text-slate-500">Tình huống dẫn dắt: Tại sao chúng ta cần đến hàm?</p>
        </div>
      </div>

      <div class="bg-amber-50/70 border border-amber-200 rounded-xl p-5 mb-5 space-y-3">
        <h3 class="text-sm font-bold text-amber-900 flex items-center gap-2">
          <i class="ph-bold ph-lightbulb"></i> Tình huống thực tế: Tránh lặp lại mã nguồn
        </h3>
        <p class="text-xs md:text-sm text-slate-700 leading-relaxed">
          Trong một trò chơi toán học, bạn cần kiểm tra xem một số có phải là <strong>số nguyên tố</strong> hay không tại 4 vị trí khác nhau: khi bắt đầu chơi, khi vượt chướng ngại vật, khi tính điểm thưởng và khi xếp hạng.
        </p>
        <p class="text-xs md:text-sm text-slate-700 leading-relaxed">
          Nếu mỗi lần kiểm tra ta lại sao chép (copy-paste) cùng 1 đoạn mã lặp 10 dòng thì chương trình sẽ dài dòng, khó kiểm soát và nếu có lỗi thì phải sửa ở cả 4 nơi. Làm thế nào để giải quyết vấn đề này?
        </p>
      </div>

      <div class="p-4 bg-slate-50 rounded-xl border border-slate-200">
        <p class="text-xs md:text-sm font-semibold text-slate-800 mb-3">
          Câu hỏi tương tác: Trong lập trình Python, cơ chế nào cho phép đóng gói một đoạn mã để gọi dùng lại nhiều lần với các đối số khác nhau?
        </p>
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs md:text-sm" id="warmup-options">
          <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg bg-white border border-slate-200 hover:border-slate-300 transition">
            A. Biến số (Variables)
          </button>
          <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg bg-white border border-slate-200 hover:border-slate-300 transition">
            B. Vòng lặp (for / while)
          </button>
          <button onclick="checkWarmupAnswer(this, true)" class="p-3 text-left rounded-lg bg-white border border-slate-200 hover:border-slate-300 transition font-medium">
            C. Hàm (Function / Chương trình con)
          </button>
          <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg bg-white border border-slate-200 hover:border-slate-300 transition">
            D. Cấu trúc rẽ nhánh (if - else)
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
          <p class="text-xs text-slate-500">Cú pháp định nghĩa hàm, return và quy tắc đặt tên</p>
        </div>
      </div>

      <div class="space-y-6 text-xs md:text-sm">
        <!-- 3.1. Cú pháp định nghĩa hàm -->
        <div class="border border-slate-200 rounded-xl p-5 bg-slate-50/50">
          <h3 class="text-base font-bold text-slate-900 mb-2 flex items-center gap-2">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white flex items-center justify-center text-xs">1</span>
            Khái niệm & Cú pháp định nghĩa hàm bằng từ khoá def
          </h3>
          <p class="text-slate-600 mb-3 leading-relaxed">
            Hàm (Function) là một khối lệnh độc lập được đặt tên, thực hiện một nhiệm vụ cụ thể và có thể được gọi thực thi nhiều lần từ các vị trí khác nhau trong chương trình.
          </p>
          <div class="bg-slate-900 text-emerald-400 p-4 rounded-xl terminal-font text-xs leading-relaxed mb-3">
            <span class="text-slate-500"># Cú pháp định nghĩa hàm:</span><br>
            <span class="text-amber-400 font-bold">def</span> &lt;tên_hàm&gt;([tham số 1, tham số 2, ...]):<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&lt;khối lệnh của hàm - thụt lề 4 dấu cách&gt;<br>
            &nbsp;&nbsp;&nbsp;&nbsp;[<span class="text-amber-400 font-bold">return</span> &lt;giá trị trả lại&gt;]<br><br>
            <span class="text-slate-500"># Cú pháp gọi hàm (Function Call):</span><br>
            &lt;tên_hàm&gt;([đối số 1, đối số 2, ...])
          </div>
          <div class="bg-blue-50 border border-blue-200 text-blue-900 p-3 rounded-lg text-xs space-y-1">
            <p><strong>Lưu ý:</strong> Từ khoá <code>def</code> viết thường, sau tên hàm là cặp ngoặc đơn <code>()</code> và bắt buộc có dấu hai chấm <code>:</code> ở cuối dòng khai báo.</p>
          </div>
        </div>

        <!-- 3.2. Hàm có trả lại giá trị vs Thủ tục -->
        <div class="border border-slate-200 rounded-xl p-5 bg-slate-50/50">
          <h3 class="text-base font-bold text-slate-900 mb-2 flex items-center gap-2">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white flex items-center justify-center text-xs">2</span>
            Hàm có giá trị trả lại và hàm không trả lại giá trị (Thủ tục)
          </h3>
          <div class="grid md:grid-cols-2 gap-4 my-3">
            <div class="p-4 rounded-xl bg-white border border-slate-200 space-y-2">
              <h4 class="font-bold text-emerald-800 flex items-center gap-1.5 text-xs">
                <i class="ph-bold ph-arrow-fat-line-right"></i> Hàm có giá trị trả lại (dùng return)
              </h4>
              <ul class="list-disc list-inside space-y-1 text-slate-600 text-xs">
                <li>Sử dụng lệnh <code>return &lt;giá trị&gt;</code> để đưa kết quả ra ngoài.</li>
                <li>Khi gặp lệnh <code>return</code>, hàm <strong>lập tức kết thúc</strong> ngay tại đó.</li>
                <li><strong>Không hạn chế</strong> số lượng lệnh return trong định nghĩa hàm (SBT 26.2).</li>
                <li>Có thể trả lại nhiều giá trị đồng thời (dạng tuple): <code>return p, q</code> (SBT 26.12).</li>
              </ul>
            </div>
            <div class="p-4 rounded-xl bg-white border border-slate-200 space-y-2">
              <h4 class="font-bold text-blue-800 flex items-center gap-1.5 text-xs">
                <i class="ph-bold ph-stop-circle"></i> Hàm không trả lại giá trị (Thủ tục)
              </h4>
              <ul class="list-disc list-inside space-y-1 text-slate-600 text-xs">
                <li>Thực hiện một hành động (như in ra màn hình, ghi dữ liệu) mà không trả về kết quả số học.</li>
                <li>Không chứa lệnh <code>return</code> hoặc chỉ có <code>return</code> rỗng (SBT 26.6).</li>
                <li>Trên thực tế, Python ngầm định trả về giá trị đặc biệt <code>None</code>.</li>
                <li>Trong Python, <strong>hàm và thủ tục là hai khái niệm đồng nhất</strong> (SBT 26.1). Lệnh <code>print()</code> là ví dụ điển hình (SBT 26.5).</li>
              </ul>
            </div>
          </div>
        </div>

        <!-- 3.3. Quy tắc đặt tên và các hàm có sẵn -->
        <div class="border border-slate-200 rounded-xl p-5 bg-slate-50/50">
          <h3 class="text-base font-bold text-slate-900 mb-2 flex items-center gap-2">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white flex items-center justify-center text-xs">3</span>
            Quy tắc đặt tên hàm & Hàm có sẵn trong Python
          </h3>
          <div class="grid md:grid-cols-2 gap-4">
            <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-1.5 text-xs">
              <span class="font-bold text-amber-800">⚠️ Trùng tên với hàm có sẵn (SBT 26.3):</span>
              <p class="text-slate-600">
                Có thể tạo hàm trùng tên với hàm tích hợp sẵn của Python (như <code>len</code>, <code>abs</code>). Tuy nhiên, hàm tự tạo sẽ <strong>che khuất</strong> hàm gốc trong phạm vi làm việc, dẫn đến việc không thể dùng được hàm gốc nữa. Vì vậy KHÔNG NÊN làm điều này.
              </p>
            </div>
            <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-1.5 text-xs">
              <span class="font-bold text-rose-800">🚫 Trùng tên với từ khoá hệ thống (SBT 26.4):</span>
              <p class="text-slate-600">
                Tuyệt đối <strong>KHÔNG THỂ</strong> đặt tên hàm trùng với từ khoá (như <code>for</code>, <code>while</code>, <code>def</code>, <code>return</code>, <code>if</code>, <code>else</code>...). Trình thông dịch Python sẽ báo lỗi cú pháp <code>SyntaxError: invalid syntax</code> ngay lập tức.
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
          <p class="text-xs text-slate-500">Trực tiếp quan sát cơ chế thực thi hàm, lời gọi hàm và giá trị trả về</p>
        </div>
      </div>

      <!-- SAMPLES BUTTONS -->
      <div class="flex flex-wrap gap-2 mb-4 text-xs">
        <button onclick="loadSampleCode(1)" class="px-3 py-1.5 bg-slate-100 hover:bg-emerald-100 hover:text-emerald-800 rounded-lg border border-slate-200 font-medium transition">
          Mẫu 1: Hàm chào & Hàm tính diện tích
        </button>
        <button onclick="loadSampleCode(2)" class="px-3 py-1.5 bg-slate-100 hover:bg-emerald-100 hover:text-emerald-800 rounded-lg border border-slate-200 font-medium transition">
          Mẫu 2: Hàm đếm ước số thực sự (SBT 26.10)
        </button>
        <button onclick="loadSampleCode(3)" class="px-3 py-1.5 bg-slate-100 hover:bg-emerald-100 hover:text-emerald-800 rounded-lg border border-slate-200 font-medium transition">
          Mẫu 3: Tổng ước số thực sự (SBT 26.11)
        </button>
        <button onclick="loadSampleCode(4)" class="px-3 py-1.5 bg-slate-100 hover:bg-emerald-100 hover:text-emerald-800 rounded-lg border border-slate-200 font-medium transition">
          Mẫu 4: Đếm chẵn lẻ Number(A) (SBT 26.12)
        </button>
      </div>

      <!-- TERMINAL BOX -->
      <div class="bg-slate-900 rounded-xl overflow-hidden shadow-inner border border-slate-800">
        <div class="bg-slate-800/80 px-4 py-2 flex items-center justify-between text-xs text-slate-400 border-b border-slate-700/50">
          <div class="flex items-center gap-2">
            <span class="w-3 h-3 rounded-full bg-rose-500 inline-block"></span>
            <span class="w-3 h-3 rounded-full bg-amber-500 inline-block"></span>
            <span class="w-3 h-3 rounded-full bg-emerald-500 inline-block"></span>
            <span class="ml-2 font-mono text-slate-300">python3_function_demo.py</span>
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
          <p class="text-xs text-slate-500">Củng cố thuật ngữ, cú pháp và câu lệnh hàm</p>
        </div>
      </div>

      <!-- GHÉP CẶP -->
      <div>
        <h3 class="text-sm font-bold text-slate-900 mb-3 flex items-center gap-2">
          <i class="ph-bold ph-arrows-left-right text-emerald-600"></i> Bài tập 1: Ghép nối cặp đôi tương ứng
        </h3>
        <p class="text-xs text-slate-600 mb-3">Nhấp chọn một mục ở cột trái rồi nhấp chọn định nghĩa đúng ở cột phải:</p>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs" id="matching-container">
          <div class="space-y-2" id="left-col">
            <button onclick="selectLeft(this, 'def')" class="match-left w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 font-mono transition">
              1. def &lt;tên_hàm&gt;()
            </button>
            <button onclick="selectLeft(this, 'return')" class="match-left w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 font-mono transition">
              2. return &lt;giá trị&gt;
            </button>
            <button onclick="selectLeft(this, 'none')" class="match-left w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 font-mono transition">
              3. Giá trị None
            </button>
            <button onclick="selectLeft(this, 'print')" class="match-left w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 font-mono transition">
              4. print()
            </button>
          </div>
          <div class="space-y-2" id="right-col">
            <button onclick="selectRight(this, 'none')" class="match-right w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 transition">
              A. Giá trị trả về của hàm không có lệnh return (hàm thủ tục).
            </button>
            <button onclick="selectRight(this, 'def')" class="match-right w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 transition">
              B. Cú pháp mở đầu khai báo và định nghĩa hàm mới trong Python.
            </button>
            <button onclick="selectRight(this, 'print')" class="match-right w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 transition">
              C. Ví dụ điển hình của hàm có sẵn và không trả lại giá trị.
            </button>
            <button onclick="selectRight(this, 'return')" class="match-right w-full p-3 text-left rounded-lg bg-slate-50 border border-slate-200 hover:border-emerald-500 transition">
              D. Kết thúc ngay lập tức hàm và trả kết quả về nơi gọi.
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
        <p class="text-xs text-slate-600 mb-3">Điền các từ khoá thích hợp (<code>def</code>, <code>return</code>, <code>None</code>, <code>đồng nhất</code>) vào các câu dưới đây:</p>
        <div class="space-y-3 text-xs md:text-sm">
          <div class="p-3 bg-slate-50 rounded-lg border border-slate-200">
            1. Để định nghĩa một hàm mới, ta bắt đầu bằng từ khoá 
            <input type="text" id="blank-1" class="w-24 px-2 py-0.5 border border-slate-300 rounded font-mono text-center focus:border-emerald-500 focus:outline-none" placeholder="...">.
          </div>
          <div class="p-3 bg-slate-50 rounded-lg border border-slate-200">
            2. Trong Python, hàm và thủ tục là hai khái niệm 
            <input type="text" id="blank-2" class="w-32 px-2 py-0.5 border border-slate-300 rounded font-mono text-center focus:border-emerald-500 focus:outline-none" placeholder="...">.
          </div>
          <div class="p-3 bg-slate-50 rounded-lg border border-slate-200">
            3. Để kết thúc hàm và trả kết quả về nơi gọi, ta sử dụng câu lệnh 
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
          <span class="w-2 h-2 rounded-full bg-emerald-500"></span> Phần 1: Câu hỏi nhiều lựa chọn (SBT 26.1 & 26.2)
        </div>

        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 text-xs md:text-sm space-y-2.5">
          <p class="font-semibold text-slate-900">Câu 1 (SBT 26.1): Mệnh đề nào dưới đây mô tả đúng quan hệ giữa hàm và thủ tục trong Python?</p>
          <div class="space-y-1.5">
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q1" value="A" class="text-emerald-600"> A. Hàm và thủ tục là hai khái niệm hoàn toàn khác nhau.
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q1" value="B" class="text-emerald-600"> B. Hàm là thủ tục nhưng thủ tục có thể không phải là hàm.
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q1" value="C" class="text-emerald-600"> C. Trong Python, hàm và thủ tục là hai khái niệm đồng nhất.
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q1" value="D" class="text-emerald-600"> D. Thủ tục là hàm nhưng hàm có thể không là thủ tục.
            </label>
          </div>
        </div>

        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 text-xs md:text-sm space-y-2.5">
          <p class="font-semibold text-slate-900">Câu 2 (SBT 26.2): Trong định nghĩa của hàm Python có thể có bao nhiêu từ khoá return?</p>
          <div class="space-y-1.5">
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q2" value="A" class="text-emerald-600"> A. Chỉ đúng 1 từ khoá return duy nhất.
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q2" value="B" class="text-emerald-600"> B. Tối đa 2 từ khoá return.
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q2" value="C" class="text-emerald-600"> C. Tối đa 5 từ khoá return.
            </label>
            <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 cursor-pointer hover:bg-emerald-50">
              <input type="radio" name="q2" value="D" class="text-emerald-600"> D. Không hạn chế số lượng từ khoá return.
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
          <p class="font-semibold text-slate-900">Câu 3: Xét các phát biểu sau về hàm trong Python:</p>
          <div class="space-y-2">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>a) Cú pháp định nghĩa hàm bắt đầu bằng từ khoá <code>def</code>.</span>
              <div class="flex gap-3">
                <label><input type="radio" name="q3_a" value="T"> Đúng</label>
                <label><input type="radio" name="q3_a" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>b) Trong Python có thể định nghĩa hàm trùng tên với các từ khoá như <code>for</code> hay <code>while</code>.</span>
              <div class="flex gap-3">
                <label><input type="radio" name="q3_b" value="T"> Đúng</label>
                <label><input type="radio" name="q3_b" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>c) Khi thực thi gặp câu lệnh <code>return</code>, hàm sẽ lập tức kết thúc.</span>
              <div class="flex gap-3">
                <label><input type="radio" name="q3_c" value="T"> Đúng</label>
                <label><input type="radio" name="q3_c" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>d) Lệnh <code>print()</code> không phải là hàm mà là một câu lệnh điều khiển của Python.</span>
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
          <span class="w-2 h-2 rounded-full bg-purple-500"></span> Phần 3: Câu hỏi Trả lời ngắn
        </div>

        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 text-xs md:text-sm space-y-2">
          <p class="font-semibold text-slate-900">Câu 4: Cho định nghĩa hàm sau:</p>
          <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg text-xs font-mono">def f(x, y):
    return x * 2 + y

print(f(3, 4))</pre>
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
          <p class="text-xs text-slate-500">Cài đặt hàm toán học và hàm thống kê mảng số</p>
        </div>
      </div>

      <div class="grid md:grid-cols-2 gap-4 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-emerald-800 flex items-center gap-2">
            <i class="ph-bold ph-terminal"></i> Nhiệm vụ 1: Đóng gói hàm nhập và tính ước số
          </div>
          <p class="text-slate-600 leading-relaxed">
            1. Cài đặt hàm <code>NhapDL()</code> nhập số nguyên dương n từ bàn phím.<br>
            2. Cài đặt hàm <code>dem_uoc(n)</code> đếm số ước số thực sự khác 1 và n.<br>
            3. Cài đặt hàm <code>tong_uoc(n)</code> tính tổng các ước số thực sự (kể cả 1).<br>
            4. Lưu tệp: <code>bai26_lab1.py</code> và kiểm thử với n = 6, n = 12, n = 28.
          </p>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-blue-800 flex items-center gap-2">
            <i class="ph-bold ph-list-numbers"></i> Nhiệm vụ 2: Hàm đếm chẵn lẻ Number(A)
          </div>
          <p class="text-slate-600 leading-relaxed">
            1. Cài đặt hàm <code>Number(A)</code> nhận dãy số nguyên A, duyệt và đếm số lượng số chẵn p và số lượng số lẻ q.<br>
            2. Sử dụng lệnh <code>return p, q</code> để trả lại đồng thời 2 giá trị.<br>
            3. Nhập dãy số từ bàn phím bằng <code>[int(k) for k in input().split()]</code>.<br>
            4. In kết quả số chẵn, số lẻ ra màn hình theo định dạng.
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
            <p class="text-xs text-slate-500">Toàn bộ 12 bài tập Bài 26 (Trang 53-55) • Có gợi ý & lời giải chi tiết của tác giả SGK</p>
          </div>
        </div>
        <span class="text-xs font-bold px-2.5 py-1 bg-emerald-50 text-emerald-700 rounded-full border border-emerald-200">
          Trang 125 - 126 SBT
        </span>
      </div>

      <div class="space-y-4 text-xs md:text-sm">

        <!-- SBT 26.1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 26.1 (Trang 53 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Quan hệ hàm & thủ tục</span>
          </div>
          <p class="text-slate-800">Trong ngôn ngữ lập trình Python, hàm có phải thủ tục hay không? Mệnh đề nào dưới đây mô tả đúng quan hệ giữa hàm và thủ tục?</p>
          <div class="text-slate-600 pl-2 space-y-1">
            <div>A. Hàm và thủ tục là hai khái niệm hoàn toàn khác nhau.</div>
            <div>B. Hàm là thủ tục nhưng thủ tục có thể không phải là hàm.</div>
            <div>C. Trong Python, hàm và thủ tục là hai khái niệm đồng nhất.</div>
            <div>D. Thủ tục là hàm nhưng hàm có thể không là thủ tục.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_1')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_1" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 125):</strong> <strong>C.</strong></p>
            <p><strong>Giải thích:</strong> Trong Python, cả hàm trả về giá trị và thủ tục (không trả về giá trị) đều được định nghĩa thống nhất bằng từ khoá <code>def</code>. Thủ tục thực chất là một hàm trả về giá trị đặc biệt <code>None</code>.</p>
          </div>
        </div>

        <!-- SBT 26.2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 26.2 (Trang 54 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Từ khoá return trong hàm</span>
          </div>
          <p class="text-slate-800">Trong định nghĩa của hàm có thể có bao nhiêu từ khoá return?</p>
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-slate-600">
            <div>A. 1.</div>
            <div>B. 2.</div>
            <div>C. 5.</div>
            <div>D. Không hạn chế.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_2')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_2" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 125):</strong> <strong>D. Không hạn chế.</strong></p>
            <p><strong>Giải thích:</strong> Lập trình viên có thể đặt nhiều lệnh return ở các nhánh rẽ điều kiện if-elif-else khác nhau tuỳ theo logic bài toán.</p>
          </div>
        </div>

        <!-- SBT 26.3 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 26.3 (Trang 54 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Tự tạo hàm trùng tên hàm có sẵn</span>
          </div>
          <p class="text-slate-800">Trong Python có thể tự tạo hàm trùng tên với một hàm có sẵn hay không?</p>
          <button onclick="toggleSbtAnswer('sbt_ans_3')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_3" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 125):</strong> <strong>Có.</strong></p>
            <p><strong>Giải thích:</strong> Python cho phép định nghĩa hàm trùng tên với hàm tích hợp sẵn (ví dụ <code>def len():</code>), khi đó hàm mới sẽ che khuất hàm có sẵn. Dù vậy, ta không nên làm để tránh gây hiểu lầm mã nguồn.</p>
          </div>
        </div>

        <!-- SBT 26.4 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 26.4 (Trang 54 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Đặt tên hàm trùng từ khoá</span>
          </div>
          <p class="text-slate-800">Trong Python có thể định nghĩa hàm với tên trùng với từ khoá hay không?</p>
          <button onclick="toggleSbtAnswer('sbt_ans_4')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_4" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 125):</strong> <strong>Không thể.</strong></p>
            <p><strong>Giải thích:</strong> Từ khoá là các định danh riêng của Python (như def, return, for, if...). Đặt tên hàm trùng từ khoá sẽ gây lỗi cú pháp <code>SyntaxError</code> ngay khi phân tích chương trình.</p>
          </div>
        </div>

        <!-- SBT 26.5 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 26.5 (Trang 54 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Bản chất của lệnh print()</span>
          </div>
          <p class="text-slate-800">Trong Python lệnh print() có phải là hàm không?</p>
          <button onclick="toggleSbtAnswer('sbt_ans_5')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_5" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 125):</strong> <strong>Có. print() là hàm không trả lại giá trị.</strong></p>
            <p><strong>Giải thích:</strong> <code>print()</code> là một hàm tích hợp sẵn (built-in function). Khi gọi thực thi, nó in dữ liệu ra đầu ra tiêu chuẩn (stdout) và trả về giá trị <code>None</code>.</p>
          </div>
        </div>

        <!-- SBT 26.6 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 26.6 (Trang 54 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Hàm không trả lại giá trị</span>
          </div>
          <p class="text-slate-800">Mệnh đề nào dưới đây mô tả đúng về hàm tự định nghĩa không trả lại giá trị?</p>
          <div class="text-slate-600 pl-2 space-y-1">
            <div>A. Trong mô tả hàm không có từ khoá return.</div>
            <div>B. Trong mô tả hàm chỉ có một từ khoá return.</div>
            <div>C. Trong mô tả hàm phải có tối thiểu hai từ khoá return.</div>
            <div>D. Trong mô tả hàm hoặc không có return hoặc có return nhưng không có giá trị sau từ khoá return.</div>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_6')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_6" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 125):</strong> <strong>D.</strong></p>
            <p><strong>Giải thích:</strong> Hàm không trả lại giá trị có thể hoàn toàn không viết return, hoặc viết câu lệnh return đứng một mình không kèm theo biểu thức nào.</p>
          </div>
        </div>

        <!-- SBT 26.7 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 26.7 (Trang 54 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Phân tích ý nghĩa hàm h(x, y)</span>
          </div>
          <p class="text-slate-800">Hàm sau có ý nghĩa gì?</p>
          <pre class="bg-slate-900 text-emerald-400 p-3 rounded-lg font-mono text-xs">def h(x, y):
    if x > y:
        return x
    else:
        return x + y</pre>
          <button onclick="toggleSbtAnswer('sbt_ans_7')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_7" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 125):</strong> <strong>Hàm trả lại x nếu x là số lớn hơn, ngược lại trả về tổng của x và y.</strong></p>
          </div>
        </div>

        <!-- SBT 26.8 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 26.8 (Trang 54 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Phân tích hàm msg(s)</span>
          </div>
          <p class="text-slate-800">Hàm sau có ý nghĩa gì?</p>
          <pre class="bg-slate-900 text-emerald-400 p-3 rounded-lg font-mono text-xs">def msg(s):
    return s[::-1]</pre>
          <button onclick="toggleSbtAnswer('sbt_ans_8')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_8" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 125):</strong> <strong>Hàm trả về xâu (hoặc danh sách) ngược của xâu s.</strong></p>
            <p><strong>Giải thích:</strong> Cú pháp cắt lát <code>s[::-1]</code> duyệt từ cuối chuỗi về đầu với bước nhảy -1, tạo ra chuỗi đảo ngược hoàn hảo.</p>
          </div>
        </div>

        <!-- SBT 26.9 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 26.9 (Trang 54 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Viết hàm nhập số nguyên</span>
          </div>
          <p class="text-slate-800">Viết hàm nhập số nguyên n từ bàn phím. Hàm sẽ trả lại số đã nhập.</p>
          <button onclick="toggleSbtAnswer('sbt_ans_9')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_9" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-2">
            <p><strong>Đáp án tác giả SGK (Trang 125):</strong></p>
            <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">def NhapDL():
    n = int(input("Nhập số nguyên n: "))
    return n</pre>
          </div>
        </div>

        <!-- SBT 26.10 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 26.10 (Trang 54 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Đếm số ước thực sự</span>
          </div>
          <p class="text-slate-800">Hàm sau thực hiện công việc gì?</p>
          <pre class="bg-slate-900 text-emerald-400 p-3 rounded-lg font-mono text-xs">def func(n):
    c = 0
    for k in range(2, n):
        if n % k == 0:
            c = c + 1
    return c</pre>
          <button onclick="toggleSbtAnswer('sbt_ans_10')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_10" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 125):</strong> <strong>Hàm trả lại số các ước số thực sự của n, không tính 1 và n.</strong></p>
            <p><strong>Giải thích:</strong> Vòng lặp duyệt từ 2 đến n-1, mỗi khi gặp số k mà n chia hết cho k thì biến c tăng thêm 1.</p>
          </div>
        </div>

        <!-- SBT 26.11 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 26.11 (Trang 55 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Tính tổng các ước thực sự</span>
          </div>
          <p class="text-slate-800">Hàm sau thực hiện công việc gì?</p>
          <pre class="bg-slate-900 text-emerald-400 p-3 rounded-lg font-mono text-xs">def func(n):
    c = 0
    for k in range(1, n):
        if n % k == 0:
            c = c + k
    return c</pre>
          <button onclick="toggleSbtAnswer('sbt_ans_11')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_11" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 125):</strong> <strong>Hàm trả lại tổng các ước số thực sự của n, tính cả 1 (không tính n).</strong></p>
            <p><strong>Mở rộng:</strong> Nếu <code>func(n) == n</code> thì n là số hoàn hảo (ví dụ 6 = 1 + 2 + 3, 28 = 1 + 2 + 4 + 7 + 14).</p>
          </div>
        </div>

        <!-- SBT 26.12 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-800">Bài 26.12 (Trang 55 - SBT)</span>
            <span class="text-[11px] text-slate-500 font-mono">Hàm đếm chẵn lẻ Number(A)</span>
          </div>
          <p class="text-slate-800">Viết hàm số Number() có tính năng sau:<br>
            - Tham số của hàm là dãy các số nguyên A.<br>
            - Hàm sẽ trả lại giá trị là 2 số p, q với ý nghĩa sau: p - số các số chẵn của dãy A, q - số các số lẻ của dãy A.</p>
          <button onclick="toggleSbtAnswer('sbt_ans_12')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_12" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-2">
            <p><strong>Đáp án tác giả SGK (Trang 125 - 126):</strong></p>
            <pre class="bg-slate-900 text-emerald-400 p-2.5 rounded-lg font-mono text-xs">def Number(A):
    p = 0
    q = 0
    for n in A:
        if n % 2 == 0:
            p = p + 1
        else:
            q = q + 1
    return p, q</pre>
            <p><strong>Kiểm thử:</strong> <code>chan, le = Number([1, 4, 6, 9, 10])</code> cho kết quả chan = 3, le = 2.</p>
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
        fb.innerHTML = '<strong>Chính xác!</strong> Khái niệm <code>Hàm (Function)</code> giúp gom nhóm khối lệnh để gọi lại nhiều lần từ bất kỳ vị trí nào.';
        markSectionCompleted('sec-warmup');
      } else {
        btn.classList.add('border-rose-500', 'bg-rose-50');
        fb.classList.add('bg-rose-100', 'text-rose-800');
        fb.innerHTML = '<strong>Chưa chính xác!</strong> Hãy chọn khái niệm cho phép đóng gói toàn bộ đoạn mã kèm tham số để tái sử dụng.';
      }
    }

    // 3. Trình mô phỏng Python Shell
    const sampleSnippets = {
      1: `# Mẫu 1: Định nghĩa và gọi hàm cơ bản\\ndef xin_chao(ten):\\n    print(f'Xin chào bạn {ten}!')\\n\\ndef dien_tich_hcn(dai, rong):\\n    return dai * rong\\n\\nxin_chao('Lan Anh')\\ns = dien_tich_hcn(5, 8)\\nprint('Diện tích hình chữ nhật:', s)`,
      2: `# Mẫu 2: Hàm đếm số ước thực sự (SBT 26.10)\\ndef dem_uoc_thuc_su(n):\\n    c = 0\\n    for k in range(2, n):\\n        if n % k == 0:\\n            c += 1\\n    return c\\n\\nn = 12\\nprint(f'Số {n} có {dem_uoc_thuc_su(n)} ước thực sự khác 1 và {n}.')`,
      3: `# Mẫu 3: Tổng ước số thực sự & Số hoàn hảo (SBT 26.11)\\ndef tong_uoc(n):\\n    c = 0\\n    for k in range(1, n):\\n        if n % k == 0:\\n            c += k\\n    return c\\n\\nfor num in [6, 12, 28]:\\n    tong = tong_uoc(num)\\n    is_perfect = (tong == num)\\n    print(f'Số {num}: Tổng ước = {tong} -> Hoàn hảo: {is_perfect}')`,
      4: `# Mẫu 4: Đếm chẵn lẻ Number(A) (SBT 26.12)\\ndef Number(A):\\n    p = 0\\n    q = 0\\n    for n in A:\\n        if n % 2 == 0:\\n            p += 1\\n        else:\\n            q += 1\\n    return p, q\\n\\nday_so = [10, 3, 7, 8, 12, 15, 20]\\nchan, le = Number(day_so)\\nprint('Dãy số:', day_so)\\nprint(f'Số lượng số chẵn: {chan}, số lẻ: {le}')`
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
        if (code.includes('xin_chao')) {
          out.innerText = "Xin chào bạn Lan Anh!\\nDiện tích hình chữ nhật: 40";
        } else if (code.includes('dem_uoc_thuc_su')) {
          out.innerText = "Số 12 có 4 ước thực sự khác 1 và 12.";
        } else if (code.includes('tong_uoc')) {
          out.innerText = "Số 6: Tổng ước = 6 -> Hoàn hảo: True\\nSố 12: Tổng ước = 16 -> Hoàn hảo: False\\nSố 28: Tổng ước = 28 -> Hoàn hảo: True";
        } else if (code.includes('Number(A)')) {
          out.innerText = "Dãy số: [10, 3, 7, 8, 12, 15, 20]\\nSố lượng số chẵn: 4, số lẻ: 3";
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
            fb.innerHTML = '🎉 <strong>Xuất sắc!</strong> Bạn đã ghép đúng toàn bộ 4 thuật ngữ về hàm!';
            markSectionCompleted('sec-interactive');
          }
        } else {
          fb.classList.add('bg-rose-100', 'text-rose-800');
          fb.innerHTML = '<strong>Chưa chính xác!</strong> Hãy đối chiếu lại định nghĩa và thử lại.';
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
      if (b1 === 'def') correct++;
      if (b2.includes('đồng nhất')) correct++;
      if (b3 === 'return') correct++;

      if (correct === 3) {
        fb.classList.add('bg-emerald-100', 'text-emerald-800');
        fb.innerHTML = '🎉 <strong>Tuyệt vời!</strong> Bạn đã điền chính xác 3/3 từ khoá cốt lõi.';
        markSectionCompleted('sec-interactive');
      } else {
        fb.classList.add('bg-rose-100', 'text-rose-800');
        fb.innerHTML = `Bạn đã trả lời đúng ${correct}/3 câu. Gợi ý: câu 1 là từ khoá định nghĩa (def), câu 2 là quan hệ (đồng nhất), câu 3 là lệnh trả kết quả (return).`;
      }
    }

    // 6. Chấm điểm trắc nghiệm 3 dạng thức
    function submitFullQuiz() {
      let score = 0;
      let total = 4;
      let explanation = [];

      // Q1 MCQ (C)
      const q1 = document.querySelector('input[name="q1"]:checked');
      if (q1 && q1.value === 'C') {
        score++;
        explanation.push('✓ Câu 1 đúng: Trong Python, hàm và thủ tục là hai khái niệm đồng nhất (SBT 26.1).');
      } else {
        explanation.push('✗ Câu 1 sai: Đáp án đúng là C (hàm và thủ tục là đồng nhất).');
      }

      // Q2 MCQ (D)
      const q2 = document.querySelector('input[name="q2"]:checked');
      if (q2 && q2.value === 'D') {
        score++;
        explanation.push('✓ Câu 2 đúng: Trong hàm có thể có không hạn chế số lượng từ khoá return (SBT 26.2).');
      } else {
        explanation.push('✗ Câu 2 sai: Đáp án đúng là D (không hạn chế số lượng return).');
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
        explanation.push(`✗ Câu 3 đúng ${tfScore}/4 ý: a-Đúng (def), b-Sai (cấm đặt trùng từ khoá), c-Đúng (return kết thúc hàm), d-Sai (print là hàm có sẵn).`);
      }

      // Q4 Short Answer (10)
      const q4 = document.getElementById('q4_input').value.trim();
      if (q4 === '10') {
        score++;
        explanation.push('✓ Câu 4 đúng: f(3, 4) = 3*2 + 4 = 10.');
      } else {
        explanation.push('✗ Câu 4 sai: Với x=3, y=4 thì x*2 + y = 3*2 + 4 = 10.');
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
    out_path = os.path.join(output_dir, "bai-26-ham-trong-python.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Da tao thanh cong file HTML tai: {out_path}")
    return out_path

if __name__ == "__main__":
    generate_html()
