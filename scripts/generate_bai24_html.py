# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 24: Xâu kí tự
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
  <title>Môn Tin học 10 - Bài 24: Xâu kí tự | VietTeach</title>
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
        <h1 class="text-sm font-bold text-white uppercase tracking-tight truncate">BÀI 24: Xâu kí tự (String)</h1>
        <div class="flex items-center justify-center gap-2 mt-1">
          <div class="w-32 bg-white/20 rounded-full h-1.5 overflow-hidden">
            <div id="progress-bar" class="bg-amber-400 h-1.5 rounded-full transition-all duration-300" style="width: 0%"></div>
          </div>
          <span id="progress-text" class="text-[10px] font-mono font-bold text-emerald-200">0/8 mục</span>
        </div>
      </div>

      <!-- Action Buttons (Downloads Word + PPTX) -->
      <div class="flex items-center gap-2">
        <a href="bai-24-xau-ki-tu.docx" download class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-white/10 hover:bg-white/20 text-white text-xs font-semibold border border-white/20 transition shadow-sm" title="Tải Kế hoạch bài dạy Word (CV 5512)">
          <i class="ph-bold ph-file-doc text-blue-300"></i>
          <span class="hidden sm:inline">Giáo án Word</span>
        </a>
        <a href="bai-24-xau-ki-tu.pptx" download class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-amber-500 hover:bg-amber-600 text-slate-900 text-xs font-bold transition shadow-sm" title="Tải bài giảng PowerPoint 16:9 chuẩn">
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
            <li>Hiểu khái niệm kiểu dữ liệu xâu kí tự (str) biểu diễn dãy kí tự theo bảng mã Unicode.</li>
            <li>Nắm vững cách đánh chỉ số index, hàm <code>len()</code>, cú pháp cắt lát <code>s[start:stop]</code>.</li>
            <li>Hiểu sâu sắc đặc điểm cốt lõi: Xâu là kiểu dữ liệu <strong>BẤT BIẾN (Immutable)</strong>.</li>
            <li>Sử dụng thành thạo toán tử <code>in</code> và các phép so sánh kí tự theo mã số Unicode.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
          <div class="flex items-center gap-2 font-bold text-blue-800">
            <i class="ph-fill ph-lightning text-base text-blue-600"></i> Về năng lực
          </div>
          <ul class="list-disc list-inside space-y-1.5 text-slate-600">
            <li><strong>NLa:</strong> Phân tích nguyên nhân lỗi TypeError khi cố tình thay đổi từng kí tự xâu.</li>
            <li><strong>NLc:</strong> Cài đặt giải thuật đếm chữ số, chữ cái, đan xen xâu (24.11), tìm tiền tố chung (24.12).</li>
            <li><strong>Giải quyết vấn đề:</strong> Xử lý dữ liệu dạng văn bản tiếng Việt và xác thực tính hợp lệ của chuỗi.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
          <div class="flex items-center gap-2 font-bold text-amber-800">
            <i class="ph-fill ph-shield-check text-base text-amber-600"></i> Về phẩm chất
          </div>
          <ul class="list-disc list-inside space-y-1.5 text-slate-600">
            <li>Tư duy cẩn trọng, tỉ mỉ khi xử lý chỉ số và khoảng cắt lát của xâu văn bản.</li>
            <li>Ý thức ứng dụng công nghệ thông tin trong lưu trữ và chuẩn hoá tiếng Việt số hoá.</li>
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
            <p class="text-xs text-slate-500">Xử lý dữ liệu dạng chữ viết và văn bản trong đời sống số</p>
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
            Trong thực tế, bên cạnh các con số để tính toán, máy tính còn phải xử lý một khối lượng khổng lồ thông tin dạng <strong>chữ viết và văn bản</strong>:
          </p>
          <ul class="list-disc list-inside space-y-1 text-slate-700 pl-2">
            <li>Họ và tên học sinh, địa chỉ nhà riêng, địa chỉ email.</li>
            <li>Nội dung tin nhắn, bài báo, cuốn sách điện tử hay mã nguồn phần mềm.</li>
            <li>Mật khẩu đăng nhập tài khoản (yêu cầu độ dài tối thiểu 8 kí tự và chứa ít nhất một chữ số).</li>
          </ul>
          <p class="font-semibold text-emerald-800">
            👉 Trong Python, kiểu dữ liệu nào đại diện cho dãy các kí tự văn bản, và làm thế nào để chúng ta truy cập, cắt lấy từng phần văn bản một cách tự động?
          </p>
        </div>

        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 space-y-3">
          <p class="font-bold text-slate-800">Câu hỏi tương tác khởi động: Trong Python, kiểu dữ liệu xâu kí tự có tên viết tắt là gì?</p>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2" id="warmup-options">
            <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-xs font-medium transition">
              A. Kiểu <code>text</code>
            </button>
            <button onclick="checkWarmupAnswer(this, true)" class="p-3 text-left rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-xs font-medium transition">
              B. Kiểu <code>str</code> (String)
            </button>
            <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-xs font-medium transition">
              C. Kiểu <code>char</code>
            </button>
            <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-xs font-medium transition">
              D. Kiểu <code>list</code>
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
            <p class="text-xs text-slate-500">Toàn bộ kiến thức trọng tâm về Xâu kí tự trong Python</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-6 text-xs md:text-sm text-slate-700">

        <!-- 3.1 Khái niệm xâu & Unicode -->
        <div class="space-y-3">
          <h3 class="text-base font-bold text-slate-900 flex items-center gap-2">
            <span class="w-6 h-6 rounded-full bg-emerald-600 text-white flex items-center justify-center text-xs">1</span>
            Khái niệm Xâu kí tự và Bảng mã Unicode
          </h3>
          <div class="p-4 bg-emerald-50/50 rounded-xl border border-emerald-200 space-y-2">
            <p><strong>Xâu kí tự (str)</strong> trong Python là dãy các kí tự trong chuẩn bảng mã quốc tế Unicode, được đặt trong cặp dấu nháy đơn <code class="bg-emerald-100 text-emerald-900 px-1 py-0.5 rounded font-bold">'...'</code> hoặc nháy kép <code class="bg-emerald-100 text-emerald-900 px-1 py-0.5 rounded font-bold">"..."</code>.</p>
            <p><strong>Đặc điểm nổi bật:</strong></p>
            <ul class="list-disc list-inside space-y-1 text-slate-600 pl-2">
              <li>Python 3 hỗ trợ Unicode toàn diện (SBT 24.9), cho phép viết tiếng Việt có dấu thoải mái.</li>
              <li>Hàm <code>len(s)</code> đếm toàn bộ kí tự bao gồm cả <strong>dấu cách</strong> (SBT 24.1: <code>len("Thời khoá biểu") = 14</code>).</li>
              <li>Chuyển đổi mã: Hàm <code>ord(ch)</code> lấy mã số kí tự, hàm <code>chr(code)</code> đổi mã số về kí tự.</li>
            </ul>
          </div>
        </div>

        <!-- 3.2 Chỉ số & Cắt lát -->
        <div class="space-y-3 pt-2">
          <h3 class="text-base font-bold text-slate-900 flex items-center gap-2">
            <span class="w-6 h-6 rounded-full bg-emerald-600 text-white flex items-center justify-center text-xs">2</span>
            Chỉ số (Index) và Phép cắt lát (Slicing)
          </h3>
          <p>Mỗi kí tự trong xâu có một vị trí chỉ số từ <code>0</code> đến <code>len(s) - 1</code> (hoặc <code>-1</code> từ cuối về đầu):</p>
          <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-xl shadow-inner space-y-1">
            s = "1234567890"<br>
            print(s[0])        <span class="text-slate-500"># '1' (kí tự đầu tiên)</span><br>
            print(s[-1])       <span class="text-slate-500"># '0' (kí tự cuối cùng)</span><br>
            print(s[0:4])      <span class="text-slate-500"># '1234' (cắt từ 0 đến trước 4 - SBT 24.6)</span><br>
            print(s[::-1])     <span class="text-slate-500"># '0987654321' (đảo ngược xâu bước nhảy -1)</span>
          </div>
        </div>

        <!-- 3.3 Tính BẤT BIẾN (Immutable) -->
        <div class="space-y-3 pt-2">
          <h3 class="text-base font-bold text-slate-900 flex items-center gap-2">
            <span class="w-6 h-6 rounded-full bg-emerald-600 text-white flex items-center justify-center text-xs">3</span>
            Đặc điểm cốt lõi: Tính BẤT BIẾN (Immutable) của Xâu
          </h3>
          <div class="p-3.5 rounded-xl bg-rose-50 border border-rose-200 text-xs text-rose-900 space-y-1">
            <p><strong>⚠️ NGUYÊN TẮC QUAN TRỌNG:</strong> Khác với danh sách (list), xâu kí tự trong Python là kiểu dữ liệu <strong>bất biến</strong>. Ta KHÔNG THỂ gán lại hay thay đổi từng kí tự:</p>
            <p class="font-mono bg-rose-100 p-1.5 rounded text-rose-950">s = "Python"<br>s[0] = "J"  # ❌ BÁO LỖI: TypeError: 'str' object does not support item assignment</p>
            <p>Muốn thay đổi, ta bắt buộc phải tạo ra một xâu mới bằng phép ghép chuỗi: <code class="font-bold">s_moi = "J" + s[1:]</code>.</p>
          </div>

          <div class="overflow-x-auto">
            <table class="min-w-full text-xs border border-slate-200 rounded-xl overflow-hidden">
              <thead class="bg-emerald-700 text-white">
                <tr>
                  <th class="p-2.5 text-left font-bold">Tiêu chí</th>
                  <th class="p-2.5 text-left font-bold">Danh sách (List)</th>
                  <th class="p-2.5 text-left font-bold">Xâu kí tự (String)</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-200 bg-white">
                <tr>
                  <td class="p-2.5 font-bold text-slate-800">Khả năng biến đổi</td>
                  <td class="p-2.5 text-emerald-700 font-bold">Khả biến (Mutable) - Cho phép A[i] = ...</td>
                  <td class="p-2.5 text-rose-700 font-bold">Bất biến (Immutable) - KHÔNG cho phép s[i] = ...</td>
                </tr>
                <tr class="bg-slate-50">
                  <td class="p-2.5 font-bold text-slate-800">Thêm / Xoá phần tử</td>
                  <td class="p-2.5">Dùng append(), insert(), remove(), del</td>
                  <td class="p-2.5">Không hỗ trợ, bắt buộc tạo xâu mới qua phép nối (+)</td>
                </tr>
                <tr>
                  <td class="p-2.5 font-bold text-slate-800">Toán tử in</td>
                  <td class="p-2.5">So khớp toàn bộ từng phần tử</td>
                  <td class="p-2.5">Kiểm tra xâu con xuất hiện liên tiếp</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>

        <!-- 3.4 Toán tử in & So sánh kí tự -->
        <div class="space-y-3 pt-2">
          <h3 class="text-base font-bold text-slate-900 flex items-center gap-2">
            <span class="w-6 h-6 rounded-full bg-emerald-600 text-white flex items-center justify-center text-xs">4</span>
            Toán tử <code>in</code> và So sánh thứ tự kí tự
          </h3>
          <div class="grid md:grid-cols-2 gap-3">
            <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
              <h4 class="font-bold text-emerald-800">Toán tử in kiểm tra xâu con (SBT 24.2)</h4>
              <p>• <code class="bg-slate-200 px-1 rounded">'01' in '10101'</code> ➔ <strong>True</strong></p>
              <p>• <code class="bg-slate-200 px-1 rounded">'10110' in '111000101'</code> ➔ <strong>False</strong></p>
              <p>• <code class="bg-slate-200 px-1 rounded">'abcab' in 'bcabcabcabcb'</code> ➔ <strong>True</strong></p>
            </div>
            <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
              <h4 class="font-bold text-blue-800">So sánh thứ tự kí tự (SBT 24.3, 24.4)</h4>
              <p>• Kiểm tra chữ số: <code class="bg-slate-200 px-1 rounded">'0' &lt;= ch &lt;= '9'</code></p>
              <p>• Kiểm tra chữ cái: <code class="bg-slate-200 px-1 rounded">('a' &lt;= ch &lt;= 'z') or ('A' &lt;= ch &lt;= 'Z')</code></p>
              <p>• Các phép so sánh trên hoàn toàn tương đương với việc so sánh mã <code>ord(ch)</code>.</p>
            </div>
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
            <p class="text-xs text-slate-500">Chạy thử các thao tác chỉ số, cắt lát và bất biến của xâu</p>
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
            1. len() & Unicode
          </button>
          <button onclick="loadSimSnippet(2)" class="sim-tab px-3 py-1.5 rounded-lg bg-slate-100 text-slate-700 font-medium hover:bg-slate-200 transition">
            2. Cắt lát & Đảo ngược
          </button>
          <button onclick="loadSimSnippet(3)" class="sim-tab px-3 py-1.5 rounded-lg bg-slate-100 text-slate-700 font-medium hover:bg-slate-200 transition">
            3. Kiểm tra tính Bất biến
          </button>
          <button onclick="loadSimSnippet(4)" class="sim-tab px-3 py-1.5 rounded-lg bg-slate-100 text-slate-700 font-medium hover:bg-slate-200 transition">
            4. Tiền tố chung dài nhất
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
              <span class="text-xs text-slate-400 font-mono ml-2">python3 string_basics.py</span>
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
            <p class="text-xs text-slate-500">Củng cố thao tác cắt lát và tính chất xâu kí tự</p>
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
              <i class="ph-fill ph-shuffle text-indigo-600"></i> Bài 1: Ghép biểu thức xử lý xâu với kết quả đúng
            </h3>
            <span id="match-score" class="text-xs font-bold text-indigo-700 bg-indigo-100 px-2 py-0.5 rounded-full">0/4 cặp</span>
          </div>
          <p class="text-slate-600">Bấm chọn 1 ô ở Cột A rồi bấm chọn 1 ô ở Cột B để tạo cặp tương ứng:</p>
          
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3 mt-2">
            <!-- Left Column -->
            <div class="space-y-2" id="match-col-left">
              <div onclick="selectMatchCard(this, 'L1')" data-id="L1" class="match-card p-3 rounded-lg border border-slate-200 bg-white font-mono text-xs cursor-pointer hover:border-emerald-400 transition">
                len("Thời khoá biểu")
              </div>
              <div onclick="selectMatchCard(this, 'L2')" data-id="L2" class="match-card p-3 rounded-lg border border-slate-200 bg-white font-mono text-xs cursor-pointer hover:border-emerald-400 transition">
                "123456"[0:4]
              </div>
              <div onclick="selectMatchCard(this, 'L3')" data-id="L3" class="match-card p-3 rounded-lg border border-slate-200 bg-white font-mono text-xs cursor-pointer hover:border-emerald-400 transition">
                "abc"[::-1]
              </div>
              <div onclick="selectMatchCard(this, 'L4')" data-id="L4" class="match-card p-3 rounded-lg border border-slate-200 bg-white font-mono text-xs cursor-pointer hover:border-emerald-400 transition">
                "01" in "10101"
              </div>
            </div>

            <!-- Right Column (shuffled) -->
            <div class="space-y-2" id="match-col-right">
              <div onclick="selectMatchCard(this, 'R3')" data-id="R3" data-target="L3" class="match-card p-3 rounded-lg border border-slate-200 bg-white text-xs cursor-pointer hover:border-emerald-400 transition">
                Đảo ngược thành xâu "cba"
              </div>
              <div onclick="selectMatchCard(this, 'R1')" data-id="R1" data-target="L1" class="match-card p-3 rounded-lg border border-slate-200 bg-white text-xs cursor-pointer hover:border-emerald-400 transition">
                Trả về giá trị 14 (tính cả dấu cách)
              </div>
              <div onclick="selectMatchCard(this, 'R4')" data-id="R4" data-target="L4" class="match-card p-3 rounded-lg border border-slate-200 bg-white text-xs cursor-pointer hover:border-emerald-400 transition">
                Trả về giá trị True
              </div>
              <div onclick="selectMatchCard(this, 'R2')" data-id="R2" data-target="L2" class="match-card p-3 rounded-lg border border-slate-200 bg-white text-xs cursor-pointer hover:border-emerald-400 transition">
                Cắt lấy 4 kí tự đầu "1234"
              </div>
            </div>
          </div>
          <div id="match-alert" class="hidden p-2 rounded-lg text-xs font-bold"></div>
        </div>

        <!-- Game 2: Fill in the Blanks -->
        <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-800 flex items-center gap-1.5">
            <i class="ph-fill ph-textbox text-emerald-600"></i> Bài 2: Điền từ còn thiếu vào chỗ trống
          </h3>
          <p class="text-slate-600">Điền từ thích hợp (Gợi ý: <code>unicode</code>, <code>bất biến</code>, <code>len</code>, <code>in</code>):</p>
          
          <div class="p-4 bg-white rounded-xl border border-slate-200 leading-loose text-slate-800 space-y-2">
            <p>
              1. Trong Python, xâu kí tự được hỗ trợ theo chuẩn bảng mã quốc tế 
              <input type="text" id="blank-1" class="blank-input" placeholder="...">.
            </p>
            <p>
              2. Không thể gán lại từng kí tự của xâu vì xâu là kiểu dữ liệu 
              <input type="text" id="blank-2" class="blank-input" placeholder="...">.
            </p>
            <p>
              3. Để đo tổng số kí tự (kể cả dấu cách) của xâu s, ta dùng hàm 
              <input type="text" id="blank-3" class="blank-input" placeholder="..."> (s).
            </p>
            <p>
              4. Để kiểm tra xâu con có nằm trong xâu mẹ hay không, ta dùng toán tử 
              <input type="text" id="blank-4" class="blank-input" placeholder="...">.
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
            <p class="font-bold text-slate-800">Câu 1 (SBT 24.1). Cho xâu s = 'Thời khoá biểu'. Giá trị của len(s) bằng bao nhiêu?</p>
            <div class="space-y-1.5 pl-2">
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_1" value="A" class="text-emerald-600">
                <span>A. 3</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_1" value="B" class="text-emerald-600">
                <span>B. 5</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_1" value="C" class="text-emerald-600">
                <span>C. 14</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_1" value="D" class="text-emerald-600">
                <span>D. 17</span>
              </label>
            </div>
            <div id="mcq-feedback-1" class="hidden text-xs font-bold mt-1"></div>
          </div>

          <!-- Q2 -->
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <p class="font-bold text-slate-800">Câu 2 (SBT 24.6). Cho xâu S = '1234567890'. Kết quả của biểu thức cắt lát S[0:4] là:</p>
            <div class="space-y-1.5 pl-2">
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_2" value="A" class="text-emerald-600">
                <span>A. '123'</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_2" value="B" class="text-emerald-600">
                <span>B. '0123'</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_2" value="C" class="text-emerald-600">
                <span>C. '01234'</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_2" value="D" class="text-emerald-600">
                <span>D. '1234'</span>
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
              Câu 3. Xét tính đúng/sai của các phát biểu sau về kiểu dữ liệu xâu kí tự:
            </p>
            <div class="space-y-2">
              <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
                <span class="text-xs">a) Xâu kí tự trong Python sử dụng chuẩn bảng mã quốc tế Unicode (SBT 24.9).</span>
                <div class="flex items-center gap-3">
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_a" value="T"> Đúng</label>
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_a" value="F"> Sai</label>
                </div>
              </div>
              <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
                <span class="text-xs">b) Ta có thể thay đổi kí tự đầu tiên của xâu bằng câu lệnh: <code>s[0] = "A"</code>.</span>
                <div class="flex items-center gap-3">
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_b" value="T"> Đúng</label>
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_b" value="F"> Sai</label>
                </div>
              </div>
              <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
                <span class="text-xs">c) Biểu thức <code>"01" in "10101"</code> trả về kết quả True (SBT 24.2a).</span>
                <div class="flex items-center gap-3">
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_c" value="T"> Đúng</label>
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_c" value="F"> Sai</label>
                </div>
              </div>
              <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
                <span class="text-xs">d) Biểu thức <code>'0' &lt;= ch &lt;= '9'</code> kiểm tra kí tự ch có phải chữ số không (SBT 24.3).</span>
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
              Câu 4. Cho hai xâu <code>s1 = "abcdeghik"</code> và <code>s2 = "abcmnopq"</code>. Độ dài của tiền tố chung dài nhất (phần chung đầu tiên cực đại) giữa s1 và s2 bằng bao nhiêu? (SBT 24.12)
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
            <p class="text-xs text-slate-500">Hai bài toán rèn luyện kỹ năng xử lý và ghép chuỗi xâu kí tự</p>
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
              <span class="text-slate-400 font-mono text-[10px]">dan_xen_xau.py</span>
            </div>
            <h3 class="font-bold text-slate-900">Đan xen hai xâu kí tự s1 và s2 (SBT 24.11)</h3>
            <p class="text-slate-600">
              Cho hai xâu <code class="bg-slate-200 px-1 rounded">s1 = '012'</code> và <code class="bg-slate-200 px-1 rounded">s2 = 'abcde'</code>. Lần lượt lấy 1 kí tự của s1 rồi 1 kí tự của s2 đan xen vào nhau, xâu nào dài hơn thì nối phần còn lại vào cuối.
            </p>
            <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
              # Output yêu cầu:<br>
              s = "0a1b2cde"
            </div>
          </div>
        </div>

        <!-- Lab 2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 flex flex-col justify-between">
          <div class="space-y-2">
            <div class="flex items-center justify-between">
              <span class="bg-blue-100 text-blue-800 text-[10px] font-bold px-2 py-0.5 rounded-full">Nhiệm vụ 2 (13 phút)</span>
              <span class="text-slate-400 font-mono text-[10px]">dem_chu_so.py</span>
            </div>
            <h3 class="font-bold text-slate-900">Đếm số lượng chữ số và chữ cái tiếng Anh (SBT 24.8)</h3>
            <p class="text-slate-600">
              Nhập vào xâu S bất kỳ. Viết vòng lặp đếm và in ra màn hình có bao nhiêu kí tự chữ số và bao nhiêu chữ cái tiếng Anh xuất hiện trong xâu.
            </p>
            <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
              # Gợi ý:<br>
              if '0' &lt;= ch &lt;= '9': count_digit += 1<br>
              if ('a' &lt;= ch &lt;= 'z') or ('A' &lt;= ch &lt;= 'Z'): count_alpha += 1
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
                12 BÀI TẬP (24.1 - 24.12)
              </span>
            </div>
            <p class="text-xs text-slate-500">Kèm hướng dẫn thuật toán & mã nguồn Python chuẩn xác (Trang 123 - 124 SBT)</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-4">
        
        <!-- Bài 24.1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 24.1: Giả sử s = "Thời khoá biểu" thì len(s) bằng bao nhiêu?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 50</span>
          </div>
          <div class="text-xs text-slate-700">A. 3&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B. 5&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;C. 14&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;D. 17</div>
          <button onclick="toggleSbtAnswer('sbt_ans_1')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_1" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 123):</strong> <strong>C.</strong></p>
            <p><strong>Giải thích:</strong> Hàm len(s) đếm toàn bộ các kí tự kể cả khoảng cách: "Thời" (4) + cách (1) + "khoá" (4) + cách (1) + "biểu" (4) = 14 kí tự.</p>
          </div>
        </div>

        <!-- Bài 24.2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 24.2: Các biểu thức logic sau trả về giá trị gì?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 50</span>
          </div>
          <div class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            a) "01" in "10101"<br>
            b) "10110" in "111000101"<br>
            c) "abcab" in "bcabcabcabcb"
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_2')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_2" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 123):</strong></p>
            <p>• <strong>a) True.</strong> (Xâu con "01" xuất hiện ở vị trí thứ hai trong xâu mẹ).</p>
            <p>• <strong>b) False.</strong> (Không có cụm "10110" nào xuất hiện liên tiếp trong xâu mẹ).</p>
            <p>• <strong>c) True.</strong> (Xâu "abcab" xuất hiện liên tiếp trong xâu mẹ).</p>
          </div>
        </div>

        <!-- Bài 24.3 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 24.3: Hai biểu thức sau có tương đương không?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 51</span>
          </div>
          <div class="text-xs text-slate-700">a) ch in "0123456789"&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;b) "0" &lt;= ch &lt;= "9"</div>
          <button onclick="toggleSbtAnswer('sbt_ans_3')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_3" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 123):</strong> <strong>Có.</strong></p>
            <p><strong>Giải thích:</strong> Cả hai biểu thức đều kiểm tra xem kí tự ch có thuộc tập hợp các chữ số từ 0 đến 9 hay không.</p>
          </div>
        </div>

        <!-- Bài 24.4 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 24.4: Hai biểu thức sau có tương đương không?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 51</span>
          </div>
          <div class="text-xs text-slate-700">a) "0" &lt;= ch &lt;= "9"&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;b) ord("0") &lt;= ord(ch) &lt;= ord("9")</div>
          <button onclick="toggleSbtAnswer('sbt_ans_4')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_4" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 123):</strong> <strong>Có.</strong></p>
            <p><strong>Giải thích:</strong> Khi so sánh hai kí tự, Python so sánh trực tiếp mã số Unicode/ASCII của chúng.</p>
          </div>
        </div>

        <!-- Bài 24.5 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 24.5: Cách nhận được xâu đảo ngược từ xâu S cho trước (ví dụ '01ab' thành 'ba10'):</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 51</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_5')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_5" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 123):</strong> Có nhiều cách, ví dụ:</p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
# Cách 1: Vòng lặp ghép chuỗi
S1 = ""
for ch in S:
    S1 = ch + S1

# Cách 2: Cắt lát bước nhảy -1 (chỉ bằng một lệnh)
S1 = S[::-1]</pre>
          </div>
        </div>

        <!-- Bài 24.6 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 24.6: Nếu S = "1234567890" thì S[0:4] là gì?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 51</span>
          </div>
          <div class="text-xs text-slate-700">A. "123"&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B. "0123"&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;C. "01234"&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;D. "1234"</div>
          <button onclick="toggleSbtAnswer('sbt_ans_6')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_6" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 123):</strong> <strong>D.</strong> ("1234")</p>
            <p><strong>Giải thích:</strong> Cắt từ chỉ số 0 đến trước chỉ số 4 gồm 4 kí tự tại vị trí 0, 1, 2, 3 là "1234".</p>
          </div>
        </div>

        <!-- Bài 24.7 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 24.7: Kết quả đoạn chương trình lấy các chỉ số chẵn của xâu S:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 51</span>
          </div>
          <div class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            S = "0123456789"; T = ""<br>
            for i in range(0, len(S), 2): T = T + S[i]<br>
            print(T)
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_7')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_7" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 123):</strong> <strong>B.</strong> ("02468")</p>
            <p><strong>Giải thích:</strong> range(0, len(S), 2) lấy các chỉ số chẵn 0, 2, 4, 6, 8 tương ứng các kí tự '0', '2', '4', '6', '8'.</p>
          </div>
        </div>

        <!-- Bài 24.8 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 24.8: Viết chương trình đếm số chữ số và chữ cái tiếng Anh trong xâu S bất kì:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 51</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_8')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_8" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 123):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
# a) Đếm chữ số
count = 0
for ch in S:
    if "0" <= ch <= "9":
        count = count + 1
print(count)

# b) Đếm chữ cái tiếng Anh
count = 0
for ch in S:
    if "a" <= ch <= "z" or "A" <= ch <= "Z":
        count = count + 1
print(count)</pre>
          </div>
        </div>

        <!-- Bài 24.9 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 24.9: Mệnh đề nào dưới đây đúng về xâu kí tự trong Python?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 51</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_9')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_9" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 123):</strong> <strong>C.</strong></p>
            <p><strong>Giải thích:</strong> Xâu kí tự trong Python là xâu bao gồm các kí tự nằm trong bảng mã quốc tế Unicode.</p>
          </div>
        </div>

        <!-- Bài 24.10 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 24.10: Muốn biết biến s thuộc kiểu xâu kí tự hay không thì cần kiểm tra bằng lệnh gì?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 51</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_10')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_10" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 123):</strong></p>
            <p>Có thể kiểm tra bằng biểu thức logic sau: <code>type(s) == type("")</code> (hoặc <code>type(s) == str</code>).</p>
          </div>
        </div>

        <!-- Bài 24.11 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 24.11: Đan xen hai xâu kí tự s1 và s2 (ví dụ s1 = "012", s2 = "abcde" -> "0a1b2cde"):</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 51</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_11')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_11" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn chuẩn theo gợi ý tác giả SGK (Trang 123):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
m1 = len(s1)
m2 = len(s2)
m = min(m1, m2)
s = ""
# Phần 1: Lấy xen kẽ m kí tự đầu
for i in range(m):
    s = s + s1[i] + s2[i]
# Phần 2: Nối phần còn lại của xâu dài hơn
if m1 > m2:
    s = s + s1[m:]
else:
    s = s + s2[m:]
print(s)</pre>
          </div>
        </div>

        <!-- Bài 24.12 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 24.12: Tìm tiền tố chung dài nhất (phần chung đầu tiên cực đại) của hai xâu:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 51</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_12')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_12" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 124):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
m = min(len(s1), len(s2))
i = 0
s = ""
while i < m and s1[i] == s2[i]:
    s = s + s1[i]
    i = i + 1
print(s)</pre>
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
        fb.innerHTML = '<strong>Chính xác!</strong> Kiểu dữ liệu xâu kí tự trong Python có tên gọi và từ khoá là <code>str</code> (String).';
        markSectionCompleted('sec-warmup');
      } else {
        btn.classList.add('border-rose-500', 'bg-rose-50');
        fb.classList.add('bg-rose-100', 'text-rose-800');
        fb.innerHTML = '<strong>Chưa đúng!</strong> Trong Python không có kiểu char riêng lẻ, chuỗi kí tự được gọi là <code>str</code>.';
      }
    }

    // 3. Trình mô phỏng Python Shell
    const simSnippets = {
      1: `# 1. Độ dài len() và Bảng mã Unicode\\ns = 'Thời khoá biểu'\\nprint('Xâu s:', s)\\nprint('len(s):', len(s))  # 14 kí tự\\nprint('Mã ord(\"A\"):', ord('A'))\\nprint('Kí tự chr(65):', chr(65))`,
      2: `# 2. Cắt lát và Đảo ngược xâu\\ns = '1234567890'\\nprint('s[0:4]:', s[0:4])   # '1234' (SBT 24.6)\\nprint('s[2:6]:', s[2:6])   # '2345'\\nprint('s[::-1]:', s[::-1]) # Đảo ngược xâu`,
      3: `# 3. Kiểm tra tính BẤT BIẾN (Immutable)\\ns = 'Python'\\nprint('Ban đầu:', s)\\n# Thử thay chữ cái đầu bằng cách ghép xâu mới\\ns_moi = 'J' + s[1:]\\nprint('Xâu mới sau khi đổi chữ đầu:', s_moi)`,
      4: `# 4. Tiền tố chung dài nhất (SBT 24.12)\\ns1 = 'abcdeghik'\\ns2 = 'abcmnopq'\\nm = min(len(s1), len(s2))\\ni = 0\\ns_chung = ''\\nwhile i < m and s1[i] == s2[i]:\\n    s_chung = s_chung + s1[i]\\n    i = i + 1\\nprint('Tiền tố chung:', s_chung)`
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

      if (code.includes("s = 'Thời khoá biểu'")) {
        out.innerText = `Xâu s: Thời khoá biểu\\nlen(s): 14\\nMã ord("A"): 65\\nKí tự chr(65): A\\n\\n>>> Quá trình thực thi hoàn tất (Exit code 0).`;
      } else if (code.includes("s[0:4]")) {
        out.innerText = `s[0:4]: 1234\\ns[2:6]: 2345\\ns[::-1]: 0987654321\\n\\n>>> Quá trình thực thi hoàn tất (Exit code 0).`;
      } else if (code.includes("s_moi = 'J' + s[1:]")) {
        out.innerText = `Ban đầu: Python\\nXâu mới sau khi đổi chữ đầu: Jython\\n\\n>>> Quá trình thực thi hoàn tất (Exit code 0).`;
      } else if (code.includes("s1 = 'abcdeghik'")) {
        out.innerText = `Tiền tố chung: abc\\n\\n>>> Quá trình thực thi hoàn tất (Exit code 0).`;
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
      const b1 = document.getElementById('blank-1').value.trim().toLowerCase();
      const b2 = document.getElementById('blank-2').value.trim().toLowerCase();
      const b3 = document.getElementById('blank-3').value.trim().toLowerCase();
      const b4 = document.getElementById('blank-4').value.trim().toLowerCase();

      let correct = 0;
      if (b1 === 'unicode') {
        document.getElementById('blank-1').className = 'blank-input blank-correct';
        correct++;
      } else {
        document.getElementById('blank-1').className = 'blank-input blank-wrong';
      }

      if (b2.includes('bất biến') || b2 === 'immutable') {
        document.getElementById('blank-2').className = 'blank-input blank-correct';
        correct++;
      } else {
        document.getElementById('blank-2').className = 'blank-input blank-wrong';
      }

      if (b3 === 'len' || b3 === 'len()') {
        document.getElementById('blank-3').className = 'blank-input blank-correct';
        correct++;
      } else {
        document.getElementById('blank-3').className = 'blank-input blank-wrong';
      }

      if (b4 === 'in') {
        document.getElementById('blank-4').className = 'blank-input blank-correct';
        correct++;
      } else {
        document.getElementById('blank-4').className = 'blank-input blank-wrong';
      }

      const fb = document.getElementById('blank-feedback');
      if (correct === 4) {
        fb.className = 'text-xs font-bold text-emerald-700';
        fb.innerText = 'Chính xác 4/4 chỗ trống! Em đã nắm rất vững kiến thức xâu kí tự.';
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
      if (q1 && q1.value === 'C') {
        fb1.className = 'text-xs font-bold text-emerald-700';
        fb1.innerText = '✓ Đúng! len("Thời khoá biểu") = 14.';
        score++;
      } else {
        fb1.className = 'text-xs font-bold text-rose-700';
        fb1.innerText = '✗ Chưa đúng! Tính cả dấu cách thì xâu có 14 kí tự. Đáp án là C.';
      }

      // Q2 MCQ
      const q2 = document.querySelector('input[name="mcq_2"]:checked');
      const fb2 = document.getElementById('mcq-feedback-2');
      fb2.classList.remove('hidden');
      if (q2 && q2.value === 'D') {
        fb2.className = 'text-xs font-bold text-emerald-700';
        fb2.innerText = '✓ Đúng! S[0:4] cắt lấy "1234".';
        score++;
      } else {
        fb2.className = 'text-xs font-bold text-rose-700';
        fb2.innerText = '✗ Chưa đúng! S[0:4] lấy chỉ số 0, 1, 2, 3 -> "1234". Đáp án là D.';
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
      if (tfb && tfb.value === 'F') tfCorrect++;
      if (tfc && tfc.value === 'T') tfCorrect++;
      if (tfd && tfd.value === 'T') tfCorrect++;

      if (tfCorrect === 4) {
        fbtf.className = 'text-xs font-bold text-emerald-700';
        fbtf.innerText = '✓ Xuất sắc! Em trả lời đúng cả 4 ý Đúng/Sai (Đúng - Sai - Đúng - Đúng).';
        score += 2;
      } else {
        fbtf.className = 'text-xs font-bold text-amber-700';
        fbtf.innerText = `Đúng ${tfCorrect}/4 ý. Đáp án chuẩn: a-Đúng, b-Sai (xâu bất biến, báo TypeError), c-Đúng, d-Đúng.`;
        if (tfCorrect >= 2) score += 1;
      }

      // Q4 Short Answer
      const sa1 = document.getElementById('short-answer-1').value.trim();
      const fbsa = document.getElementById('sa-feedback-1');
      fbsa.classList.remove('hidden');
      if (sa1 === '3') {
        fbsa.className = 'text-xs font-bold text-emerald-700';
        fbsa.innerText = '✓ Chính xác! Tiền tố chung là "abc", có độ dài bằng 3.';
        score += 2;
      } else {
        fbsa.className = 'text-xs font-bold text-rose-700';
        fbsa.innerText = '✗ Chưa đúng! Phần chung đầu tiên cực đại là "abc" (3 kí tự). Đáp số: 3.';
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
    out_path = os.path.join(output_dir, "bai-24-xau-ki-tu.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Da tao thanh cong file HTML tai: {out_path}")
    return out_path

if __name__ == "__main__":
    generate_html()
