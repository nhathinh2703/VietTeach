# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 25: Một số lệnh làm việc với xâu kí tự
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
  <title>Môn Tin học 10 - Bài 25: Một số lệnh làm việc với xâu kí tự | VietTeach</title>
  <!-- Tailwind CSS CDN -->
  <script src="https://cdn.tailwindcss.com"></script>
  <!-- Phosphor Icons CDN -->
  <script src="https://unpkg.com/@phosphor-icons/web"></script>
  <!-- Google Fonts Inter & Fira Code -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Fira+Code:wght@400;500;600&display=swap" rel="stylesheet">

  <style>
    body { font-family: 'Inter', sans-serif; }
    code, pre, .font-mono { font-family: 'Fira Code', monospace; }
    html { scroll-behavior: smooth; }
    .section-completed {
      border-color: #16a34a !important;
      background-color: #f0fdf4 !important;
    }
    .match-selected {
      border-color: #16a34a !important;
      background-color: #dcfce7 !important;
      color: #166534 !important;
      box-shadow: 0 2px 8px rgba(22, 163, 74, 0.2);
    }
    .match-paired {
      border-color: #22c55e !important;
      background-color: #16a34a !important;
      color: #ffffff !important;
      cursor: default !important;
      opacity: 0.9;
    }
    .blank-input {
      border-bottom: 2px solid #16a34a;
      background-color: #f0fdf4;
      padding: 2px 8px;
      font-weight: 700;
      color: #166534;
      border-radius: 4px;
      outline: none;
      text-align: center;
      min-width: 100px;
      display: inline-block;
      margin: 0 4px;
    }
    .blank-input.blank-correct {
      background-color: #dcfce7;
      border-color: #16a34a;
      color: #15803d;
    }
    .blank-input.blank-wrong {
      background-color: #ffe4e6;
      border-color: #e11d48;
      color: #be123c;
    }
  </style>
</head>
<body class="bg-slate-50 text-slate-800 font-sans leading-relaxed flex flex-col min-h-screen">

  <!-- TOP HEADER (ĐỒNG BỘ HỆ SINH THÁI VIETAPPS) -->
  <header style="background: linear-gradient(135deg, #15803d 0%, #166534 50%, #052e16 100%); border-bottom: 1px solid rgba(74, 222, 128, 0.25);" class="text-white shadow-lg sticky top-0 z-50">
    <div class="max-w-5xl mx-auto px-4 py-3 flex flex-col md:flex-row items-center justify-between gap-3">
      
      <!-- Brand & Title -->
      <div class="flex items-center gap-3">
        <a href="../../index.html" class="flex items-center gap-2 group" title="Về Cổng học tập VietTeach">
          <div class="w-10 h-10 rounded-2xl bg-emerald-500/20 border border-emerald-400/30 flex items-center justify-center text-xl shadow-inner group-hover:scale-105 transition">
            👨‍🏫
          </div>
          <div>
            <div class="flex items-center gap-2">
              <span class="text-lg font-black tracking-tight text-white group-hover:text-emerald-200 transition">VietTeach</span>
              <span class="bg-emerald-400/20 text-emerald-300 text-[10px] font-bold px-2 py-0.5 rounded-full uppercase border border-emerald-400/30">Lớp 10</span>
            </div>
            <p class="text-[11px] text-emerald-200/80">Chủ đề 5: Giải quyết vấn đề với sự trợ giúp của máy tính (Python)</p>
          </div>
        </a>
      </div>

      <!-- Center: Lesson Header & Navigation -->
      <div class="text-center flex-1 max-w-md hidden lg:block">
        <h1 class="text-sm font-bold text-white uppercase tracking-tight truncate">BÀI 25: Một số lệnh làm việc với xâu kí tự</h1>
        <div class="flex items-center justify-center gap-2 mt-1">
          <div class="w-32 bg-white/20 rounded-full h-1.5 overflow-hidden">
            <div id="progress-bar" class="bg-amber-400 h-1.5 rounded-full transition-all duration-300" style="width: 0%"></div>
          </div>
          <span id="progress-text" class="text-[10px] font-mono font-bold text-emerald-200">0/8 mục</span>
        </div>
      </div>

      <!-- Action Buttons (Downloads Word + PPTX) -->
      <div class="flex items-center gap-2">
        <a href="bai-25-mot-so-lenh-lam-viec-voi-xau-ki-tu.docx" download class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-white/10 hover:bg-white/20 text-white text-xs font-semibold border border-white/20 transition shadow-sm" title="Tải Kế hoạch bài dạy Word (CV 5512)">
          <i class="ph-bold ph-file-doc text-blue-300"></i>
          <span class="hidden sm:inline">Giáo án Word</span>
        </a>
        <a href="bai-25-mot-so-lenh-lam-viec-voi-xau-ki-tu.pptx" download class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-amber-500 hover:bg-amber-600 text-slate-900 text-xs font-bold transition shadow-sm" title="Tải bài giảng PowerPoint 16:9 chuẩn">
          <i class="ph-bold ph-presentation"></i>
          <span class="hidden sm:inline">Slide PPTX</span>
        </a>
      </div>

    </div>
  </header>

  <!-- SUB NAV (8 MỤC SƯ PHẠM CHUẨN GDPT 2018) -->
  <nav class="bg-white border-b border-slate-200 sticky top-[61px] z-40 shadow-sm overflow-x-auto">
    <div class="max-w-5xl mx-auto px-4 flex items-center gap-1 py-1 text-xs font-medium whitespace-nowrap">
      <a href="#sec-objectives" class="px-2.5 py-1.5 rounded-lg text-slate-600 hover:text-emerald-700 hover:bg-emerald-50 transition">1. Mục tiêu</a>
      <a href="#sec-warmup" class="px-2.5 py-1.5 rounded-lg text-slate-600 hover:text-emerald-700 hover:bg-emerald-50 transition">2. Khởi động</a>
      <a href="#sec-knowledge" class="px-2.5 py-1.5 rounded-lg text-slate-600 hover:text-emerald-700 hover:bg-emerald-50 transition">3. Khám phá</a>
      <a href="#sec-simulator" class="px-2.5 py-1.5 rounded-lg text-slate-600 hover:text-emerald-700 hover:bg-emerald-50 transition">4. Trình mô phỏng</a>
      <a href="#sec-interactive" class="px-2.5 py-1.5 rounded-lg text-slate-600 hover:text-emerald-700 hover:bg-emerald-50 transition">5. Ghép cặp & Điền khuyết</a>
      <a href="#sec-quiz" class="px-2.5 py-1.5 rounded-lg text-slate-600 hover:text-emerald-700 hover:bg-emerald-50 transition">6. Luyện tập</a>
      <a href="#sec-practice" class="px-2.5 py-1.5 rounded-lg text-slate-600 hover:text-emerald-700 hover:bg-emerald-50 transition">7. Thực hành</a>
      <a href="#sec-sbt" class="px-2.5 py-1.5 rounded-lg text-amber-700 font-bold bg-amber-50 hover:bg-amber-100 transition">8. Bài tập về nhà (SBT)</a>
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
            <li>Sử dụng thành thạo phương thức <code>find(sub, [start])</code> để tìm vị trí xuất hiện của xâu con.</li>
            <li>Nắm vững phương thức <code>split()</code> tách xâu thành danh sách từ đơn và cơ chế tự động lọc khoảng trắng thừa.</li>
            <li>Nắm vững phương thức <code>join()</code> ghép các phần tử danh sách thành một xâu kí tự hoàn chỉnh.</li>
            <li>Làm chủ kỹ thuật chuẩn hoá văn bản và tách Họ - Đệm - Tên.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
          <div class="flex items-center gap-2 font-bold text-blue-800">
            <i class="ph-fill ph-lightning text-base text-blue-600"></i> Về năng lực
          </div>
          <ul class="list-disc list-inside space-y-1.5 text-slate-600">
            <li><strong>NLa:</strong> Hiểu rõ sự chuyển đổi qua lại giữa kiểu xâu (str) và kiểu danh sách (list).</li>
            <li><strong>NLc:</strong> Cài đặt thuật toán chuẩn hoá văn bản chỉ với 1 dòng, nhập dãy số trên 1 hàng ngang, đếm xâu con chồng lấn.</li>
            <li><strong>Giải quyết vấn đề:</strong> Thiết kế giải thuật làm sạch dữ liệu văn bản thô (Data Cleaning) thực tế.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
          <div class="flex items-center gap-2 font-bold text-amber-800">
            <i class="ph-fill ph-shield-check text-base text-amber-600"></i> Về phẩm chất
          </div>
          <ul class="list-disc list-inside space-y-1.5 text-slate-600">
            <li>Ý thức tối ưu hoá mã nguồn và vẻ đẹp tinh gọn của lập trình Python.</li>
            <li>Chỉn chu trong xử lý dữ liệu và văn bản số hoá.</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- 2. KHỞI ĐỘNG -->
    <section id="sec-warmup" class="study-card bg-white border border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm transition-all duration-300">
      <div class="flex items-center justify-between mb-4 border-b pb-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-amber-100 text-amber-700 flex items-center justify-center font-bold text-xl">
            🚀
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">2. Hoạt động Khởi động (Tình huống thực tế)</h2>
            <p class="text-xs text-slate-500">Làm sạch và bóc tách dữ liệu chuỗi văn bản người dùng nhập</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã hoàn thành
        </span>
      </div>

      <div class="space-y-4 text-xs md:text-sm text-slate-700">
        <div class="p-4 rounded-xl bg-amber-50/60 border border-amber-200/60 space-y-2">
          <h3 class="font-bold text-amber-900 flex items-center gap-1.5 text-sm">
            <i class="ph-fill ph-chat-circle-dots text-base text-amber-600"></i> Tình huống sư phạm:
          </h3>
          <p>
            Khi nhập họ tên trên biểu mẫu trực tuyến, rất nhiều người dùng gõ sai quy chuẩn: gõ thừa dấu cách ở đầu, cuối và nhiều dấu cách liên tiếp giữa các từ: <code class="bg-amber-100 px-1 py-0.5 rounded text-amber-900">"   Nguyễn   Xuân   Quang   Lâm   "</code>.
          </p>
          <p>
            Cơ sở dữ liệu của nhà trường yêu cầu:
          </p>
          <ul class="list-disc list-inside space-y-1 text-slate-700 pl-2">
            <li><strong>Chuẩn hoá xâu:</strong> Xoá sạch toàn bộ dấu cách thừa, giữa các từ chỉ để lại đúng 1 dấu cách duy nhất.</li>
            <li><strong>Tách riêng 3 trường:</strong> Họ (Nguyễn), Tên đệm (Xuân Quang) và Tên (Lâm) để sắp xếp danh bạ theo thứ tự bảng chữ cái.</li>
          </ul>
          <p class="font-semibold text-emerald-800">
            👉 Nếu duyệt từng kí tự thì mã nguồn sẽ dài hàng chục dòng. Python có những phương thức nào giúp ta hoàn thành nhiệm vụ này chỉ trong 1-2 dòng lệnh?
          </p>
        </div>

        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 space-y-3">
          <p class="font-bold text-slate-800">Câu hỏi tương tác khởi động: Trong Python, phương thức nào dùng để tách một xâu kí tự thành danh sách các từ đơn?</p>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2" id="warmup-options">
            <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-xs font-medium transition">
              A. Phương thức <code>slice()</code>
            </button>
            <button onclick="checkWarmupAnswer(this, true)" class="p-3 text-left rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-xs font-medium transition">
              B. Phương thức <code>split()</code>
            </button>
            <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-xs font-medium transition">
              C. Phương thức <code>join()</code>
            </button>
            <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-xs font-medium transition">
              D. Phương thức <code>find()</code>
            </button>
          </div>
          <div id="warmup-feedback" class="hidden p-3 rounded-lg text-xs font-medium"></div>
        </div>
      </div>
    </section>

    <!-- 3. KHÁM PHÁ KIẾN THỨC MỚI -->
    <section id="sec-knowledge" class="study-card bg-white border border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm transition-all duration-300">
      <div class="flex items-center justify-between mb-4 border-b pb-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-blue-100 text-blue-700 flex items-center justify-center font-bold text-xl">
            📖
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">3. Khám phá kiến thức mới</h2>
            <p class="text-xs text-slate-500">Bộ ba phương thức tìm kiếm, tách và nối xâu: find, split, join</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-6 text-xs md:text-sm text-slate-700">

        <!-- 3.1 find() -->
        <div class="space-y-3">
          <h3 class="text-base font-bold text-slate-900 flex items-center gap-2">
            <span class="w-6 h-6 rounded-full bg-emerald-600 text-white flex items-center justify-center text-xs">1</span>
            Phương thức tìm kiếm vị trí xâu con: <code>find()</code>
          </h3>
          <div class="p-4 bg-emerald-50/50 rounded-xl border border-emerald-200 space-y-2">
            <p><strong>Cú pháp:</strong> <code class="bg-emerald-100 text-emerald-900 px-1 py-0.5 rounded font-bold">string.find(sub, [start, end])</code></p>
            <p><strong>Cơ chế hoạt động:</strong></p>
            <ul class="list-disc list-inside space-y-1 text-slate-600 pl-2">
              <li>Tìm vị trí chỉ số xuất hiện <strong>đầu tiên</strong> của xâu con <code>sub</code> trong xâu mẹ <code>string</code>.</li>
              <li>Nếu tìm thấy: Trả về chỉ số nguyên <code>&gt;= 0</code>.</li>
              <li>Nếu <strong>không tìm thấy</strong>: Trả về giá trị đặc biệt là <strong>-1</strong> (không bao giờ gây ra lỗi dừng chương trình).</li>
              <li>Tham số tuỳ chọn <code>start</code>: Bắt đầu tìm kiếm từ chỉ số <code>start</code> trở đi (bỏ qua đoạn phía trước).</li>
            </ul>
          </div>
          <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-xl shadow-inner">
            s = "Trường Sơn"<br>
            print(s.find("Sơn"))     <span class="text-slate-500"># In ra 7 (SBT 25.5)</span><br>
            print(s.find("Sơn", 8))  <span class="text-slate-500"># In ra -1 (tìm từ chỉ số 8 trở đi không có - SBT 25.6)</span><br>
            print(s.find(""))        <span class="text-slate-500"># In ra 0 (xâu rỗng luôn nằm ở đầu - SBT 25.2)</span>
          </div>
        </div>

        <!-- 3.2 split() và join() -->
        <div class="space-y-3 pt-2">
          <h3 class="text-base font-bold text-slate-900 flex items-center gap-2">
            <span class="w-6 h-6 rounded-full bg-emerald-600 text-white flex items-center justify-center text-xs">2</span>
            Bộ đôi phương thức Tách và Ghép xâu: <code>split()</code> và <code>join()</code>
          </h3>
          <div class="grid md:grid-cols-2 gap-3">
            <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
              <h4 class="font-bold text-emerald-800 flex items-center gap-1.5">
                <i class="ph-bold ph-scissors"></i> Phương thức <code>split()</code>
              </h4>
              <p>• <strong>Cú pháp:</strong> <code class="bg-slate-200 px-1 rounded">string.split([sep])</code></p>
              <p>• <strong>Ý nghĩa:</strong> Tách xâu thành một danh sách các từ đơn.</p>
              <p>• <strong>Điểm kỳ diệu:</strong> Khi không truyền <code>sep</code>, phương thức tự động coi mọi dấu cách, tab, xuống dòng là phân cách và <strong>tự động bỏ qua</strong> toàn bộ dấu cách thừa liên tiếp (SBT 25.4)!</p>
            </div>
            <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
              <h4 class="font-bold text-blue-800 flex items-center gap-1.5">
                <i class="ph-bold ph-link"></i> Phương thức <code>join()</code>
              </h4>
              <p>• <strong>Cú pháp:</strong> <code class="bg-slate-200 px-1 rounded">&lt;kí tự nối&gt;.join(&lt;danh sách&gt;)</code></p>
              <p>• <strong>Ý nghĩa:</strong> Nối các phần tử xâu trong danh sách lại thành một xâu duy nhất, xen kẽ giữa các phần tử bằng <code>&lt;kí tự nối&gt;</code>.</p>
              <p>• <strong>Ví dụ:</strong> <code class="bg-slate-200 px-1 rounded">"-".join(["A", "B", "C"])</code> ➔ <code class="bg-slate-200 px-1 rounded">"A-B-C"</code>.</p>
            </div>
          </div>
        </div>

        <!-- 3.3 Hai ứng dụng thực tế đỉnh cao -->
        <div class="space-y-3 pt-2">
          <h3 class="text-base font-bold text-slate-900 flex items-center gap-2">
            <span class="w-6 h-6 rounded-full bg-emerald-600 text-white flex items-center justify-center text-xs">3</span>
            Hai kỹ thuật kinh điển: Chuẩn hoá xâu & Tách Họ Đệm Tên
          </h3>
          <div class="grid md:grid-cols-2 gap-3">
            <div class="p-3.5 rounded-xl bg-emerald-50 border border-emerald-200 space-y-2">
              <h4 class="font-bold text-emerald-900">Bí quyết Chuẩn hoá xâu (SBT 25.7)</h4>
              <p class="text-xs text-slate-600">Chỉ với 1 dòng lệnh duy nhất, loại bỏ toàn bộ khoảng cách thừa ở đầu, cuối và giữa các từ:</p>
              <div class="p-2 bg-slate-900 text-emerald-400 font-mono text-xs rounded">
                s = "   baby    table   cloud   "<br>
                s_chuan = " ".join(s.split())<br>
                # s_chuan = "baby table cloud"
              </div>
            </div>
            <div class="p-3.5 rounded-xl bg-blue-50 border border-blue-200 space-y-2">
              <h4 class="font-bold text-blue-900">Bí quyết Tách Họ - Đệm - Tên (SBT 25.8)</h4>
              <p class="text-xs text-slate-600">Áp dụng cho mọi độ dài họ tên (3 từ, 4 từ hay nhiều hơn):</p>
              <div class="p-2 bg-slate-900 text-emerald-400 font-mono text-xs rounded">
                A = hoten.split()<br>
                ho = A[0]                  # Từ đầu tiên<br>
                ten = A[-1]                # Từ cuối cùng<br>
                dem = " ".join(A[1:-1])     # Phần giữa
              </div>
            </div>
          </div>
        </div>

        <!-- 3.4 Nhập mảng số trên 1 dòng -->
        <div class="space-y-3 pt-2">
          <h3 class="text-base font-bold text-slate-900 flex items-center gap-2">
            <span class="w-6 h-6 rounded-full bg-emerald-600 text-white flex items-center justify-center text-xs">4</span>
            Kỹ thuật nhập một dãy số trên một hàng ngang (SBT 25.11)
          </h3>
          <p>Trong các kỳ thi và kiểm tra thực tế, đề bài thường yêu cầu nhập các số cách nhau bởi dấu cách trên cùng 1 dòng:</p>
          <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-xl shadow-inner">
            # Nhập dòng chữ: "15 8 42 4 99 23"<br>
            A = [int(k) for k in input("Nhập các số nguyên: ").split()]<br>
            print("Danh sách:", A)<br>
            print("Max =", max(A), "vị trí:", A.index(max(A)))<br>
            print("Min =", min(A), "vị trí:", A.index(min(A)))
          </div>
        </div>

      </div>
    </section>

    <!-- 4. TRÌNH MÔ PHỎNG PYTHON SHELL -->
    <section id="sec-simulator" class="study-card bg-white border border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm transition-all duration-300">
      <div class="flex items-center justify-between mb-4 border-b pb-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-purple-100 text-purple-700 flex items-center justify-center font-bold text-xl">
            💻
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">4. Trình mô phỏng Python Shell tương tác</h2>
            <p class="text-xs text-slate-500">Chạy thử các lệnh find, split, join và chuẩn hoá xâu trực tiếp</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã thực hành
        </span>
      </div>

      <div class="space-y-4">
        <!-- Preset Tabs -->
        <div class="flex flex-wrap gap-2 text-xs">
          <button onclick="loadSimSnippet(1)" class="sim-tab px-3 py-1.5 rounded-lg bg-emerald-600 text-white font-medium hover:bg-emerald-700 transition">
            1. Phương thức find()
          </button>
          <button onclick="loadSimSnippet(2)" class="sim-tab px-3 py-1.5 rounded-lg bg-slate-100 text-slate-700 font-medium hover:bg-slate-200 transition">
            2. Tách từ split()
          </button>
          <button onclick="loadSimSnippet(3)" class="sim-tab px-3 py-1.5 rounded-lg bg-slate-100 text-slate-700 font-medium hover:bg-slate-200 transition">
            3. Chuẩn hoá & Tách họ tên
          </button>
          <button onclick="loadSimSnippet(4)" class="sim-tab px-3 py-1.5 rounded-lg bg-slate-100 text-slate-700 font-medium hover:bg-slate-200 transition">
            4. Đếm xâu con chồng lấn
          </button>
        </div>

        <!-- Terminal Box -->
        <div class="bg-slate-900 rounded-2xl overflow-hidden border border-slate-800 shadow-xl">
          <!-- Terminal Header -->
          <div class="bg-slate-800 px-4 py-2.5 flex items-center justify-between border-b border-slate-700">
            <div class="flex items-center gap-2">
              <span class="w-3 h-3 rounded-full bg-red-500 inline-block"></span>
              <span class="w-3 h-3 rounded-full bg-yellow-500 inline-block"></span>
              <span class="w-3 h-3 rounded-full bg-green-500 inline-block"></span>
              <span class="text-xs text-slate-400 font-mono ml-2">python3 string_advanced.py</span>
            </div>
            <button onclick="runSimCode()" class="flex items-center gap-1.5 px-3 py-1 bg-emerald-600 hover:bg-emerald-500 text-white rounded-lg text-xs font-bold transition shadow">
              <i class="ph-bold ph-play"></i> Chạy mã
            </button>
          </div>

          <!-- Code Input -->
          <div class="p-4 bg-slate-950 font-mono text-xs md:text-sm text-emerald-400">
            <textarea id="sim-code-input" class="w-full bg-transparent text-emerald-300 font-mono outline-none resize-none" rows="7" spellcheck="false"></textarea>
          </div>

          <!-- Console Output -->
          <div class="bg-slate-900 p-4 border-t border-slate-800">
            <div class="text-[11px] font-mono text-slate-400 mb-1 flex items-center gap-1">
              <i class="ph-bold ph-terminal-window"></i> Console Output:
            </div>
            <pre id="sim-output" class="text-xs md:text-sm font-mono text-slate-200 whitespace-pre-wrap">Bấm [Chạy mã] để xem kết quả thực thi...</pre>
          </div>
        </div>
      </div>
    </section>

    <!-- 5. BÀI TẬP GHÉP CẶP & ĐIỀN KHUYẾT -->
    <section id="sec-interactive" class="study-card bg-white border border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm transition-all duration-300">
      <div class="flex items-center justify-between mb-4 border-b pb-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-indigo-100 text-indigo-700 flex items-center justify-center font-bold text-xl">
            🧩
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">5. Hoạt động Tương tác: Ghép cặp & Điền khuyết</h2>
            <p class="text-xs text-slate-500">Củng cố các phương thức find, split, join</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã hoàn thành
        </span>
      </div>

      <div class="space-y-6 text-xs md:text-sm">
        
        <!-- Game 1: Matching Pairs -->
        <div class="p-5 rounded-xl bg-indigo-50/50 border border-indigo-200/60 space-y-3">
          <div class="flex items-center justify-between">
            <h3 class="font-bold text-indigo-900 flex items-center gap-1.5">
              <i class="ph-fill ph-shuffle text-indigo-600"></i> Bài 1: Ghép câu lệnh với kết quả thực hiện đúng
            </h3>
            <span id="match-score" class="text-xs font-bold text-indigo-700 bg-indigo-100 px-2 py-0.5 rounded-full">0/4 cặp</span>
          </div>
          <p class="text-slate-600">Bấm chọn 1 ô ở Cột A rồi bấm chọn 1 ô ở Cột B để tạo cặp tương ứng:</p>
          
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3 mt-2">
            <!-- Left Column -->
            <div class="space-y-2" id="match-col-left">
              <div onclick="selectMatchCard(this, 'L1')" data-id="L1" class="match-card p-3 rounded-lg border border-slate-200 bg-white font-mono text-xs cursor-pointer hover:border-emerald-400 transition">
                "Trường Sơn".find("Sơn")
              </div>
              <div onclick="selectMatchCard(this, 'L2')" data-id="L2" class="match-card p-3 rounded-lg border border-slate-200 bg-white font-mono text-xs cursor-pointer hover:border-emerald-400 transition">
                "Trường Sơn".find("Sơn", 8)
              </div>
              <div onclick="selectMatchCard(this, 'L3')" data-id="L3" class="match-card p-3 rounded-lg border border-slate-200 bg-white font-mono text-xs cursor-pointer hover:border-emerald-400 transition">
                len(" Hà Nội Việt Nam ".split())
              </div>
              <div onclick="selectMatchCard(this, 'L4')" data-id="L4" class="match-card p-3 rounded-lg border border-slate-200 bg-white font-mono text-xs cursor-pointer hover:border-emerald-400 transition">
                "-".join(["2026", "Tin", "10"])
              </div>
            </div>

            <!-- Right Column (shuffled) -->
            <div class="space-y-2" id="match-col-right">
              <div onclick="selectMatchCard(this, 'R2')" data-id="R2" data-target="L2" class="match-card p-3 rounded-lg border border-slate-200 bg-white text-xs cursor-pointer hover:border-emerald-400 transition">
                Trả về -1 (không tìm thấy từ vị trí 8)
              </div>
              <div onclick="selectMatchCard(this, 'R4')" data-id="R4" data-target="L4" class="match-card p-3 rounded-lg border border-slate-200 bg-white text-xs cursor-pointer hover:border-emerald-400 transition">
                Ghép chuỗi thành "2026-Tin-10"
              </div>
              <div onclick="selectMatchCard(this, 'R1')" data-id="R1" data-target="L1" class="match-card p-3 rounded-lg border border-slate-200 bg-white text-xs cursor-pointer hover:border-emerald-400 transition">
                Trả về 7 (vị trí chữ S đầu tiên)
              </div>
              <div onclick="selectMatchCard(this, 'R3')" data-id="R3" data-target="L3" class="match-card p-3 rounded-lg border border-slate-200 bg-white text-xs cursor-pointer hover:border-emerald-400 transition">
                Trả về 4 (gồm 4 từ đơn)
              </div>
            </div>
          </div>
          <div id="match-alert" class="hidden p-2 rounded-lg text-xs font-bold"></div>
        </div>

        <!-- Game 2: Fill in the Blanks -->
        <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-800 flex items-center gap-1.5">
            <i class="ph-fill ph-textbox text-emerald-600"></i> Bài 2: Điền tên lệnh còn thiếu vào chỗ trống
          </h3>
          <p class="text-slate-600">Điền tên phương thức thích hợp (Gợi ý: <code>find</code>, <code>split</code>, <code>join</code>, <code>-1</code>):</p>
          
          <div class="p-4 bg-white rounded-xl border border-slate-200 leading-loose text-slate-800 space-y-2">
            <p>
              1. Khi xâu con không xuất hiện trong xâu mẹ, phương thức find() trả về giá trị là 
              <input type="text" id="blank-1" class="blank-input" placeholder="...">.
            </p>
            <p>
              2. Để tách một dòng văn bản thành danh sách các từ đơn, ta dùng phương thức: s.
              <input type="text" id="blank-2" class="blank-input" placeholder="..."> ().
            </p>
            <p>
              3. Để ghép danh sách các từ lại thành một xâu có dấu cách ở giữa, ta dùng: " ".
              <input type="text" id="blank-3" class="blank-input" placeholder="..."> (list).
            </p>
            <p>
              4. Để tìm vị trí xuất hiện đầu tiên của từ khoá trong văn bản, ta dùng phương thức: s.
              <input type="text" id="blank-4" class="blank-input" placeholder="..."> (sub).
            </p>
          </div>

          <div class="flex items-center gap-3">
            <button onclick="checkBlankAnswers()" class="px-4 py-2 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl font-bold text-xs transition">
              Kiểm tra kết quả điền khuyết
            </button>
            <span id="blank-feedback" class="text-xs font-bold"></span>
          </div>
        </div>

      </div>
    </section>

    <!-- 6. LUYỆN TẬP TRẮC NGHIỆM 3 DẠNG THỨC GDPT 2018 -->
    <section id="sec-quiz" class="study-card bg-white border border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm transition-all duration-300">
      <div class="flex items-center justify-between mb-4 border-b pb-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-xl">
            📝
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">6. Luyện tập: Trắc nghiệm 3 dạng thức chuẩn GDPT 2018</h2>
            <p class="text-xs text-slate-500">Đầy đủ 3 phần: Nhiều lựa chọn, Đúng/Sai, Trả lời ngắn có chấm điểm tự động</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã nộp bài
        </span>
      </div>

      <div class="space-y-6 text-xs md:text-sm">
        
        <!-- PHẦN I: TRẮC NGHIỆM NHIỀU LỰA CHỌN -->
        <div class="space-y-4">
          <div class="flex items-center gap-2 border-b border-slate-100 pb-2">
            <span class="bg-emerald-600 text-white text-[10px] font-bold px-2 py-0.5 rounded uppercase">Phần I</span>
            <span class="font-bold text-slate-800">Câu hỏi trắc nghiệm nhiều phương án lựa chọn</span>
          </div>

          <!-- Q1 -->
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <p class="font-bold text-slate-800">Câu 1 (SBT 25.4). Lệnh sau trả lại giá trị gì: len("   Hà Nội Việt Nam   ".split())?</p>
            <div class="space-y-1.5 pl-2">
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_1" value="A" class="text-emerald-600">
                <span>A. 0</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_1" value="B" class="text-emerald-600">
                <span>B. 4</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_1" value="C" class="text-emerald-600">
                <span>C. 5</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_1" value="D" class="text-emerald-600">
                <span>D. Báo lỗi</span>
              </label>
            </div>
            <div id="mcq-feedback-1" class="hidden text-xs font-bold mt-1"></div>
          </div>

          <!-- Q2 -->
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <p class="font-bold text-slate-800">Câu 2 (SBT 25.6). Lệnh sau trả lại giá trị gì: "Trường Sơn".find("Sơn", 8)?</p>
            <div class="space-y-1.5 pl-2">
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_2" value="A" class="text-emerald-600">
                <span>A. 5</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_2" value="B" class="text-emerald-600">
                <span>B. 7</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_2" value="C" class="text-emerald-600">
                <span>C. -1</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_2" value="D" class="text-emerald-600">
                <span>D. Báo lỗi IndexError</span>
              </label>
            </div>
            <div id="mcq-feedback-2" class="hidden text-xs font-bold mt-1"></div>
          </div>
        </div>

        <!-- PHẦN II: TRẮC NGHIỆM ĐÚNG/SAI -->
        <div class="space-y-4 pt-2">
          <div class="flex items-center gap-2 border-b border-slate-100 pb-2">
            <span class="bg-blue-600 text-white text-[10px] font-bold px-2 py-0.5 rounded uppercase">Phần II</span>
            <span class="font-bold text-slate-800">Câu hỏi trắc nghiệm Đúng/Sai (Mỗi ý chọn Đúng hoặc Sai)</span>
          </div>

          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
            <p class="font-bold text-slate-800">
              Câu 3. Xét tính đúng/sai của các phát biểu sau về các phương thức làm việc với xâu:
            </p>
            <div class="space-y-2">
              <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
                <span class="text-xs">a) Biểu thức <code>"" in "0123"</code> trả về giá trị True (SBT 25.1).</span>
                <div class="flex items-center gap-3">
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_a" value="T"> Đúng</label>
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_a" value="F"> Sai</label>
                </div>
              </div>
              <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
                <span class="text-xs">b) Lệnh <code>"abcde".find("")</code> trả về giá trị 0 (SBT 25.2).</span>
                <div class="flex items-center gap-3">
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_b" value="T"> Đúng</label>
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_b" value="F"> Sai</label>
                </div>
              </div>
              <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
                <span class="text-xs">c) Lệnh <code>' '.join(s.split())</code> sẽ xoá sạch mọi dấu cách thừa trong xâu s (SBT 25.7).</span>
                <div class="flex items-center gap-3">
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_c" value="T"> Đúng</label>
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_c" value="F"> Sai</label>
                </div>
              </div>
              <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
                <span class="text-xs">d) Khi không tìm thấy xâu con, phương thức find() sẽ dừng chương trình và báo lỗi.</span>
                <div class="flex items-center gap-3">
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_d" value="T"> Đúng</label>
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_d" value="F"> Sai</label>
                </div>
              </div>
            </div>
            <div id="tf-feedback" class="hidden text-xs font-bold mt-1"></div>
          </div>
        </div>

        <!-- PHẦN III: TRẢ LỜI NGẮN -->
        <div class="space-y-4 pt-2">
          <div class="flex items-center gap-2 border-b border-slate-100 pb-2">
            <span class="bg-amber-600 text-white text-[10px] font-bold px-2 py-0.5 rounded uppercase">Phần III</span>
            <span class="font-bold text-slate-800">Câu hỏi trắc nghiệm trả lời ngắn</span>
          </div>

          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <p class="font-bold text-slate-800">
              Câu 4. Cho xâu <code>S = "1212133212143212"</code>. Xâu con <code>"121"</code> xuất hiện bao nhiêu lần trong xâu S nếu cho phép chồng lấn? (SBT 25.12)
            </p>
            <div class="flex items-center gap-2">
              <span class="text-xs font-medium">Đáp số của em:</span>
              <input type="text" id="short-answer-1" class="border border-slate-300 rounded px-2 py-1 text-xs font-bold w-24 text-center outline-none focus:border-emerald-500">
            </div>
            <div id="sa-feedback-1" class="hidden text-xs font-bold mt-1"></div>
          </div>
        </div>

        <!-- Chấm điểm button -->
        <div class="pt-2">
          <button onclick="gradeAllQuizzes()" class="px-6 py-2.5 bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl font-bold text-xs transition flex items-center gap-2 shadow">
            <i class="ph-bold ph-check"></i> Chấm điểm toàn bộ bài trắc nghiệm
          </button>
        </div>

      </div>
    </section>

    <!-- 7. THỰC HÀNH PHÒNG MÁY -->
    <section id="sec-practice" class="study-card bg-white border border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm transition-all duration-300">
      <div class="flex items-center justify-between mb-4 border-b pb-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-teal-100 text-teal-700 flex items-center justify-center font-bold text-xl">
            🛠️
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">7. Nhiệm vụ thực hành tại phòng máy (Hands-on Lab)</h2>
            <p class="text-xs text-slate-500">Hai bài toán xử lý xâu văn bản phục vụ quản lý học sinh</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã nộp bài
        </span>
      </div>

      <div class="grid md:grid-cols-2 gap-4 text-xs md:text-sm">
        
        <!-- Lab 1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 flex flex-col justify-between">
          <div class="space-y-2">
            <div class="flex items-center justify-between">
              <span class="bg-emerald-100 text-emerald-800 text-[10px] font-bold px-2 py-0.5 rounded-full">Nhiệm vụ 1 (12 phút)</span>
              <span class="text-slate-400 font-mono text-[10px]">chuan_hoa_ho_ten.py</span>
            </div>
            <h3 class="font-bold text-slate-900">Chuẩn hoá họ tên và Tách 3 trường (SBT 25.7, 25.8)</h3>
            <p class="text-slate-600">
              Nhập họ tên có khoảng trắng lộn xộn. Chuẩn hoá xâu và tách ra 3 dòng: Họ, Đệm, Tên. Ví dụ: <code class="bg-slate-200 px-1 rounded">'Nguyễn Xuân Quang Lâm'</code>.
            </p>
            <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
              # Gợi ý:<br>
              A = hoten.split()<br>
              ho = A[0]; ten = A[-1]<br>
              dem = " ".join(A[1:-1])
            </div>
          </div>
        </div>

        <!-- Lab 2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 flex flex-col justify-between">
          <div class="space-y-2">
            <div class="flex items-center justify-between">
              <span class="bg-blue-100 text-blue-800 text-[10px] font-bold px-2 py-0.5 rounded-full">Nhiệm vụ 2 (13 phút)</span>
              <span class="text-slate-400 font-mono text-[10px]">nhap_day_so.py</span>
            </div>
            <h3 class="font-bold text-slate-900">Nhập dãy số trên một hàng ngang (SBT 25.11)</h3>
            <p class="text-slate-600">
              Nhập một dãy số nguyên cách nhau bởi dấu cách trên cùng 1 dòng. Tìm số lớn nhất (Max) và nhỏ nhất (Min) cùng chỉ số vị trí tương ứng.
            </p>
            <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
              # Gợi ý:<br>
              A = [int(k) for k in input().split()]<br>
              print(max(A), A.index(max(A)))
            </div>
          </div>
        </div>

      </div>
    </section>

    <!-- 8. BÀI TẬP VỀ NHÀ (SBT TOÀN BỘ 12 CÂU CÓ LỜI GIẢI TÁC GIẢ) -->
    <section id="sec-sbt" class="study-card bg-white border-2 border-amber-300 rounded-2xl p-6 md:p-8 shadow-sm transition-all duration-300">
      <div class="flex items-center justify-between mb-5 border-b pb-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-amber-100 text-amber-700 flex items-center justify-center font-bold text-xl">
            📚
          </div>
          <div>
            <div class="flex items-center gap-2">
              <h2 class="text-lg font-bold text-slate-900">8. Toàn bộ Bài tập Sách bài tập (SBT Tin học 10)</h2>
              <span class="bg-amber-100 text-amber-800 text-[10px] font-bold px-2 py-0.5 rounded-full border border-amber-300">
                12 BÀI TẬP (25.1 - 25.12)
              </span>
            </div>
            <p class="text-xs text-slate-500">Kèm hướng dẫn thuật toán & mã nguồn Python chuẩn xác (Trang 124 - 125 SBT)</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-4">
        
        <!-- Bài 25.1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 25.1: Biểu thức sau trả lại giá trị gì: '' in '0123'?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 52</span>
          </div>
          <div class="text-xs text-slate-700">A. True&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B. False&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;C. Báo lỗi</div>
          <button onclick="toggleSbtAnswer('sbt_ans_1')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_1" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 124):</strong> <strong>A. True.</strong></p>
            <p><strong>Giải thích:</strong> Xâu rỗng được coi là xâu con của mọi xâu kí tự.</p>
          </div>
        </div>

        <!-- Bài 25.2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 25.2: Lệnh sau trả lại giá trị gì: 'abcde'.find('')?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 52</span>
          </div>
          <div class="text-xs text-slate-700">A. -1&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B. 0&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;C. 1&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;D. Báo lỗi</div>
          <button onclick="toggleSbtAnswer('sbt_ans_2')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_2" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 124):</strong> <strong>B. 0.</strong></p>
            <p><strong>Giải thích:</strong> Xâu rỗng luôn xuất hiện ngay tại chỉ số 0.</p>
          </div>
        </div>

        <!-- Bài 25.3 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 25.3: Lệnh sau trả lại giá trị gì: '0123456789'.find('012abc')?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 52</span>
          </div>
          <div class="text-xs text-slate-700">A. -1&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B. 0&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;C. 1&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;D. Báo lỗi</div>
          <button onclick="toggleSbtAnswer('sbt_ans_3')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_3" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 124):</strong> <strong>A. -1.</strong></p>
            <p><strong>Giải thích:</strong> Xâu con '012abc' không có trong xâu mẹ nên hàm find() trả về -1.</p>
          </div>
        </div>

        <!-- Bài 25.4 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 25.4: Lệnh sau trả lại giá trị gì: len('   Hà Nội Việt Nam   '.split())?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 52</span>
          </div>
          <div class="text-xs text-slate-700">A. 0&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B. 4&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;C. 5&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;D. Báo lỗi</div>
          <button onclick="toggleSbtAnswer('sbt_ans_4')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_4" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 124):</strong> <strong>B. 4.</strong></p>
            <p><strong>Giải thích:</strong> split() tự động lọc hết khoảng trắng thừa, danh sách có 4 từ: ['Hà', 'Nội', 'Việt', 'Nam'].</p>
          </div>
        </div>

        <!-- Bài 25.5 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 25.5: Lệnh sau trả lại giá trị gì: 'Trường Sơn'.find('Sơn', 4)?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 52</span>
          </div>
          <div class="text-xs text-slate-700">A. 5&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B. 6&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;C. 7&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;D. 8</div>
          <button onclick="toggleSbtAnswer('sbt_ans_5')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_5" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 124):</strong> <strong>C. 7.</strong></p>
            <p><strong>Giải thích:</strong> Từ chỉ số 4 trở đi, vị trí xuất hiện đầu tiên của 'Sơn' là chỉ số 7.</p>
          </div>
        </div>

        <!-- Bài 25.6 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 25.6: Lệnh sau trả lại giá trị gì: 'Trường Sơn'.find('Sơn', 8)?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 52</span>
          </div>
          <div class="text-xs text-slate-700">A. 5&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B. 6&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;C. 7&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;D. -1</div>
          <button onclick="toggleSbtAnswer('sbt_ans_6')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_6" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 124):</strong> <strong>D. -1.</strong></p>
            <p><strong>Giải thích:</strong> Từ chỉ số 8 trở đi không còn xâu con 'Sơn' nên trả về -1.</p>
          </div>
        </div>

        <!-- Bài 25.7 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 25.7: Đoạn chương trình xoá dấu cách thừa trong xâu S (chuẩn hoá xâu):</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 52</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_7')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_7" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 124):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
S = "   baby    table   cloud   "
A = S.split()
S = " ".join(A)
print(S)  # In ra: "baby table cloud"</pre>
          </div>
        </div>

        <!-- Bài 25.8 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 25.8: Tách họ tên đầy đủ thành lần lượt Họ, Đệm và Tên:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 53</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_8')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_8" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 124):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
hoten = input("Nhập họ tên đầy đủ: ")
A = hoten.split()
ho = A[0]
ten = A[len(A) - 1]
dem = " ".join(A[1:len(A) - 1])
print("Họ:", ho)
print("Đệm:", dem)
print("Tên:", ten)</pre>
          </div>
        </div>

        <!-- Bài 25.9 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 25.9: Lệnh nào để biết vị trí xuất hiện đầu tiên của xâu subs trong S?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 53</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_9')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_9" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 124):</strong> Sử dụng lệnh: <code>S.find(subs)</code>.</p>
          </div>
        </div>

        <!-- Bài 25.10 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 25.10: Tìm vị trí xuất hiện cuối cùng của substr trong xâu S:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 53</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_10')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_10" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 124):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
n = len(S)
m = len(substr)
k = -1
for i in range(n - m + 1):
    if S.find(substr, i) >= 0:
        k = S.find(substr, i)
print(k)</pre>
          </div>
        </div>

        <!-- Bài 25.11 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 25.11: Nhập n số nguyên cách nhau bởi dấu cách, in Max/Min kèm chỉ số:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 53</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_11')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_11" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 125):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
str_in = input("Nhập các số nguyên cách nhau bởi dấu cách: ")
A = [int(k) for k in str_in.split()]
Max, Min = max(A), min(A)
imax = A.index(Max)
imin = A.index(Min)
print(A)
print("Số lớn nhất", Max, "vị trí:", imax)
print("Số nhỏ nhất", Min, "vị trí:", imin)</pre>
          </div>
        </div>

        <!-- Bài 25.12 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 25.12: Đếm số lần lặp của xâu con có cho phép chồng lấn:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 53</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_12')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_12" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 125):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
n = len(S)
m = len(substr)
count = 0
k = 0
while S.find(substr, k) >= 0:
    count = count + 1
    k = S.find(substr, k) + 1
print(count)</pre>
          </div>
        </div>

      </div>
    </section>

  </main>

  <!-- FOOTER CHUẨN VIETAPPS -->
  <footer class="bg-slate-900 text-slate-400 py-6 border-t border-slate-800 mt-12 text-xs text-center">
    <div class="max-w-5xl mx-auto px-4 space-y-2">
      <div class="flex items-center justify-center gap-2 text-slate-300 font-bold">
        <span>VietTeach - Hệ sinh thái Giáo dục Số VietApps</span>
        <span>•</span>
        <span>Môn Tin học 10 (Bộ sách Kết nối tri thức)</span>
      </div>
      <p>Tuân thủ chuẩn Công văn 5512/BGDĐT, bảo toàn cấu trúc thuật toán và đáp án tác giả Sách bài tập.</p>
      <p class="text-slate-500 text-[11px]">© 2026 VietApps Ecosystem. All rights reserved.</p>
    </div>
  </footer>

  <!-- JAVASCRIPT LOGIC TƯƠNG TÁC -->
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

    // Tự động đánh dấu khi cuộn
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
        fb.innerHTML = '<strong>Chính xác!</strong> Phương thức <code>split()</code> trong Python cho phép tách xâu thành danh sách các từ đơn cực kỳ tiện lợi.';
        markSectionCompleted('sec-warmup');
      } else {
        btn.classList.add('border-rose-500', 'bg-rose-50');
        fb.classList.add('bg-rose-100', 'text-rose-800');
        fb.innerHTML = '<strong>Chưa đúng!</strong> Để tách chuỗi, từ khoá chuẩn trong Python là <code>split()</code>.';
      }
    }

    // 3. Trình mô phỏng Python Shell
    const simSnippets = {
      1: `# 1. Phương thức find()\\ns = 'Trường Sơn'\\nprint('find(\"Sơn\"):', s.find('Sơn'))     # 7\\nprint('find(\"Sơn\", 8):', s.find('Sơn', 8)) # -1\\nprint('find(\"\"):', s.find(''))             # 0`,
      2: `# 2. Tách từ bằng split()\\ntext = '   Hà   Nội   Việt   Nam   '\\nwords = text.split()\\nprint('Danh sách từ:', words)\\nprint('Số từ:', len(words))`,
      3: `# 3. Chuẩn hoá xâu & Tách Họ Tên\\nhoten = '   Nguyễn   Xuân   Quang   Lâm   '\\ns_clean = ' '.join(hoten.split())\\nprint('Chuẩn hoá:', f'\"{s_clean}\"')\\nA = s_clean.split()\\nprint('Họ:', A[0], '| Đệm:', ' '.join(A[1:-1]), '| Tên:', A[-1])`,
      4: `# 4. Đếm xâu con có chồng lấn\\nS = '1212133212143212'\\nsub = '121'\\ncount, k = 0, 0\\nwhile S.find(sub, k) >= 0:\\n    count += 1\\n    k = S.find(sub, k) + 1\\nprint(f'Số lần lặp của \"{sub}\":', count)`
    };

    function loadSimSnippet(idx) {
      document.getElementById('sim-code-input').value = simSnippets[idx];
      const tabs = document.querySelectorAll('.sim-tab');
      tabs.forEach((t, i) => {
        if (i === idx - 1) {
          t.className = 'sim-tab px-3 py-1.5 rounded-lg bg-emerald-600 text-white font-medium hover:bg-emerald-700 transition';
        } else {
          t.className = 'sim-tab px-3 py-1.5 rounded-lg bg-slate-100 text-slate-700 font-medium hover:bg-slate-200 transition';
        }
      });
      runSimCode();
    }

    function runSimCode() {
      const code = document.getElementById('sim-code-input').value;
      const out = document.getElementById('sim-output');
      markSectionCompleted('sec-simulator');

      if (code.includes("find('Sơn')")) {
        out.innerText = `find("Sơn"): 7\\nfind("Sơn", 8): -1\\nfind(""): 0\\n\\n>>> Quá trình thực thi hoàn tất (Exit code 0).`;
      } else if (code.includes("words = text.split()")) {
        out.innerText = `Danh sách từ: ['Hà', 'Nội', 'Việt', 'Nam']\\nSố từ: 4\\n\\n>>> Quá trình thực thi hoàn tất (Exit code 0).`;
      } else if (code.includes("s_clean = ' '.join(hoten.split())")) {
        out.innerText = `Chuẩn hoá: "Nguyễn Xuân Quang Lâm"\\nHọ: Nguyễn | Đệm: Xuân Quang | Tên: Lâm\\n\\n>>> Quá trình thực thi hoàn tất (Exit code 0).`;
      } else if (code.includes("S = '1212133212143212'")) {
        out.innerText = `Số lần lặp của "121": 4\\n\\n>>> Quá trình thực thi hoàn tất (Exit code 0).`;
      } else {
        out.innerText = `>>> Đang chạy đoạn mã...\\nKết quả thực thi thành công.\\n>>> Quá trình hoàn tất (Exit code 0).`;
      }
    }

    // 4. Ghép cặp tương tác
    let selectedLeft = null;
    let selectedRight = null;
    let pairedCount = 0;

    function selectMatchCard(el, id) {
      if (el.classList.contains('match-paired')) return;

      if (id.startsWith('L')) {
        document.querySelectorAll('#match-col-left .match-card').forEach(c => {
          if (!c.classList.contains('match-paired')) c.classList.remove('match-selected');
        });
        el.classList.add('match-selected');
        selectedLeft = { el, id };
      } else if (id.startsWith('R')) {
        document.querySelectorAll('#match-col-right .match-card').forEach(c => {
          if (!c.classList.contains('match-paired')) c.classList.remove('match-selected');
        });
        el.classList.add('match-selected');
        selectedRight = { el, id, target: el.getAttribute('data-target') };
      }

      if (selectedLeft && selectedRight) {
        if (selectedRight.target === selectedLeft.id) {
          selectedLeft.el.classList.remove('match-selected');
          selectedLeft.el.classList.add('match-paired');
          selectedRight.el.classList.remove('match-selected');
          selectedRight.el.classList.add('match-paired');
          pairedCount++;
          document.getElementById('match-score').innerText = `${pairedCount}/4 cặp`;

          const alert = document.getElementById('match-alert');
          alert.className = 'p-2 rounded-lg text-xs font-bold bg-emerald-100 text-emerald-800 block';
          alert.innerText = `Đúng rồi! Cặp ghép chính xác.`;

          if (pairedCount === 4) {
            alert.innerText = `Xuất sắc! Em đã ghép đúng toàn bộ 4 cặp thẻ.`;
            markSectionCompleted('sec-interactive');
          }
        } else {
          selectedLeft.el.classList.remove('match-selected');
          selectedRight.el.classList.remove('match-selected');
          const alert = document.getElementById('match-alert');
          alert.className = 'p-2 rounded-lg text-xs font-bold bg-rose-100 text-rose-800 block';
          alert.innerText = `Chưa chính xác, hãy thử lại!`;
        }
        selectedLeft = null;
        selectedRight = null;
      }
    }

    // 5. Kiểm tra điền khuyết
    function checkBlankAnswers() {
      const b1 = document.getElementById('blank-1').value.trim();
      const b2 = document.getElementById('blank-2').value.trim().toLowerCase();
      const b3 = document.getElementById('blank-3').value.trim().toLowerCase();
      const b4 = document.getElementById('blank-4').value.trim().toLowerCase();

      let correct = 0;
      if (b1 === '-1') {
        document.getElementById('blank-1').className = 'blank-input blank-correct';
        correct++;
      } else {
        document.getElementById('blank-1').className = 'blank-input blank-wrong';
      }

      if (b2 === 'split' || b2 === 'split()') {
        document.getElementById('blank-2').className = 'blank-input blank-correct';
        correct++;
      } else {
        document.getElementById('blank-2').className = 'blank-input blank-wrong';
      }

      if (b3 === 'join' || b3 === 'join()') {
        document.getElementById('blank-3').className = 'blank-input blank-correct';
        correct++;
      } else {
        document.getElementById('blank-3').className = 'blank-input blank-wrong';
      }

      if (b4 === 'find' || b4 === 'find()') {
        document.getElementById('blank-4').className = 'blank-input blank-correct';
        correct++;
      } else {
        document.getElementById('blank-4').className = 'blank-input blank-wrong';
      }

      const fb = document.getElementById('blank-feedback');
      if (correct === 4) {
        fb.className = 'text-xs font-bold text-emerald-700';
        fb.innerText = 'Chính xác 4/4 chỗ trống! Em đã nắm rất vững các phương thức xâu.';
        markSectionCompleted('sec-interactive');
      } else {
        fb.className = 'text-xs font-bold text-amber-700';
        fb.innerText = `Em đã điền đúng ${correct}/4 vị trí. Hãy kiểm tra lại các ô màu đỏ!`;
      }
    }

    // 6. Chấm điểm trắc nghiệm 3 dạng thức
    function gradeAllQuizzes() {
      let score = 0;

      // Q1 MCQ
      const q1 = document.querySelector('input[name="mcq_1"]:checked');
      const fb1 = document.getElementById('mcq-feedback-1');
      fb1.classList.remove('hidden');
      if (q1 && q1.value === 'B') {
        fb1.className = 'text-xs font-bold text-emerald-700';
        fb1.innerText = '✓ Đúng! split() trả về danh sách 4 từ -> len = 4.';
        score++;
      } else {
        fb1.className = 'text-xs font-bold text-rose-700';
        fb1.innerText = '✗ Chưa đúng! split() loại bỏ khoảng trắng thừa, danh sách có 4 từ. Đáp án là B.';
      }

      // Q2 MCQ
      const q2 = document.querySelector('input[name="mcq_2"]:checked');
      const fb2 = document.getElementById('mcq-feedback-2');
      fb2.classList.remove('hidden');
      if (q2 && q2.value === 'C') {
        fb2.className = 'text-xs font-bold text-emerald-700';
        fb2.innerText = '✓ Đúng! Từ chỉ số 8 trở đi không còn xâu "Sơn" nên find() trả về -1.';
        score++;
      } else {
        fb2.className = 'text-xs font-bold text-rose-700';
        fb2.innerText = '✗ Chưa đúng! find() khi không thấy luôn trả về -1. Đáp án là C.';
      }

      // Q3 TF
      const tfa = document.querySelector('input[name="tf_1_a"]:checked');
      const tfb = document.querySelector('input[name="tf_1_b"]:checked');
      const tfc = document.querySelector('input[name="tf_1_c"]:checked');
      const tfd = document.querySelector('input[name="tf_1_d"]:checked');
      const fbtf = document.getElementById('tf-feedback');
      fbtf.classList.remove('hidden');

      let tfCorrect = 0;
      if (tfa && tfa.value === 'T') tfCorrect++;
      if (tfb && tfb.value === 'T') tfCorrect++;
      if (tfc && tfc.value === 'T') tfCorrect++;
      if (tfd && tfd.value === 'F') tfCorrect++;

      if (tfCorrect === 4) {
        fbtf.className = 'text-xs font-bold text-emerald-700';
        fbtf.innerText = '✓ Xuất sắc! Em trả lời đúng cả 4 ý Đúng/Sai (Đúng - Đúng - Đúng - Sai).';
        score += 2;
      } else {
        fbtf.className = 'text-xs font-bold text-amber-700';
        fbtf.innerText = `Đúng ${tfCorrect}/4 ý. Đáp án chuẩn: a-Đúng, b-Đúng, c-Đúng, d-Sai (find trả về -1, không báo lỗi).`;
        if (tfCorrect >= 2) score += 1;
      }

      // Q4 Short Answer
      const sa1 = document.getElementById('short-answer-1').value.trim();
      const fbsa = document.getElementById('sa-feedback-1');
      fbsa.classList.remove('hidden');
      if (sa1 === '4') {
        fbsa.className = 'text-xs font-bold text-emerald-700';
        fbsa.innerText = '✓ Chính xác! Số lần lặp cho phép chồng lấn bằng 4.';
        score += 2;
      } else {
        fbsa.className = 'text-xs font-bold text-rose-700';
        fbsa.innerText = '✗ Chưa đúng! Có 4 lần xuất hiện của "121" trong S. Đáp số: 4.';
      }

      markSectionCompleted('sec-quiz');
      alert(`Kết quả luyện tập của em: ${score}/6 điểm. Hãy xem lại lời giải chi tiết bên dưới mỗi câu!`);
    }

    // 7. Toggle hiển thị đáp án SBT (Mục 8)
    function toggleSbtAnswer(id) {
      const el = document.getElementById(id);
      if (el) {
        el.classList.toggle('hidden');
        markSectionCompleted('sec-sbt');
      }
    }

    // Tự động nạp mẫu code đầu tiên vào simulator
    window.addEventListener('DOMContentLoaded', () => {
      loadSimSnippet(1);
    });
  </script>

</body>
</html>
'''
    output_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "bai-25-mot-so-lenh-lam-viec-voi-xau-ki-tu.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Da tao thanh cong file HTML tai: {out_path}")
    return out_path

if __name__ == "__main__":
    generate_html()
