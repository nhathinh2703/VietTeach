# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 23: Một số lệnh làm việc với dữ liệu danh sách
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
  <title>Môn Tin học 10 - Bài 23: Một số lệnh làm việc với dữ liệu danh sách | VietTeach</title>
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
        <h1 class="text-sm font-bold text-white uppercase tracking-tight truncate">BÀI 23: Một số lệnh làm việc với dữ liệu danh sách</h1>
        <div class="flex items-center justify-center gap-2 mt-1">
          <div class="w-32 bg-white/20 rounded-full h-1.5 overflow-hidden">
            <div id="progress-bar" class="bg-amber-400 h-1.5 rounded-full transition-all duration-300" style="width: 0%"></div>
          </div>
          <span id="progress-text" class="text-[10px] font-mono font-bold text-emerald-200">0/8 mục</span>
        </div>
      </div>

      <!-- Action Buttons (Downloads Word + PPTX) -->
      <div class="flex items-center gap-2">
        <a href="bai-23-mot-so-lenh-lam-viec-voi-du-lieu-danh-sach.docx" download class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-white/10 hover:bg-white/20 text-white text-xs font-semibold border border-white/20 transition shadow-sm" title="Tải Kế hoạch bài dạy Word (CV 5512)">
          <i class="ph-bold ph-file-doc text-blue-300"></i>
          <span class="hidden sm:inline">Giáo án Word</span>
        </a>
        <a href="bai-23-mot-so-lenh-lam-viec-voi-du-lieu-danh-sach.pptx" download class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-amber-500 hover:bg-amber-600 text-slate-900 text-xs font-bold transition shadow-sm" title="Tải bài giảng PowerPoint 16:9 chuẩn">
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
            <li>Sử dụng thành thạo toán tử <code>in</code> để kiểm tra sự tồn tại của phần tử trong danh sách.</li>
            <li>Nắm vững cú pháp, ý nghĩa và cơ chế hoạt động của <code>append()</code>, <code>insert()</code>, <code>remove()</code>, <code>clear()</code>.</li>
            <li>Phân biệt sự khác nhau giữa lệnh <code>del A[i]</code> và phương thức <code>A.remove(x)</code>.</li>
            <li>Hiểu nguyên tắc kiểm tra chặt chẽ về kiểu dữ liệu khi so khớp phần tử.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
          <div class="flex items-center gap-2 font-bold text-blue-800">
            <i class="ph-fill ph-lightning text-base text-blue-600"></i> Về năng lực
          </div>
          <ul class="list-disc list-inside space-y-1.5 text-slate-600">
            <li><strong>NLa:</strong> Dự đoán sự thay đổi kích thước danh sách và dịch chuyển chỉ số khi chèn/xoá.</li>
            <li><strong>NLc:</strong> Cài đặt giải thuật tạo dãy Fibonacci, bài toán mã hoá/giải mã Caesar, lọc xoá trùng lặp.</li>
            <li><strong>Giải quyết vấn đề:</strong> Xử lý dữ liệu động trong bài toán tìm kiếm và chèn địa danh du lịch.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
          <div class="flex items-center gap-2 font-bold text-amber-800">
            <i class="ph-fill ph-shield-check text-base text-amber-600"></i> Về phẩm chất
          </div>
          <ul class="list-disc list-inside space-y-1.5 text-slate-600">
            <li>Tư duy lập trình cẩn trọng, kiểm tra an toàn trước khi gọi lệnh <code>remove()</code> tránh dừng đột ngột.</li>
            <li>Hào hứng khám phá ứng dụng thực tế của danh sách trong mật mã và mô hình hoá sinh học.</li>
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
            <p class="text-xs text-slate-500">Nhu cầu chèn và xoá linh hoạt trong danh sách ứng dụng thực tế</p>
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
            Trong một ứng dụng mua sắm trực tuyến, giỏ hàng của khách hàng liên tục thay đổi:
          </p>
          <ul class="list-disc list-inside space-y-1 text-slate-700 pl-2">
            <li>Khách hàng muốn <strong>bỏ bớt món hàng 'Tai nghe Bluetooth'</strong> ra khỏi giỏ. Ta biết tên sản phẩm chứ không biết nó đang ở vị trí thứ mấy trong giỏ!</li>
            <li>Khách hàng muốn <strong>chèn một mã giảm giá</strong> vào đúng vị trí ưu tiên số 1 trong danh sách đơn hàng.</li>
            <li>Hệ thống cần <strong>kiểm tra xem món đồ đã có trong giỏ hàng chưa</strong> để tránh khách bấm nhầm nhiều lần.</li>
          </ul>
          <p class="font-semibold text-emerald-800">
            👉 Nếu chỉ dùng lệnh <code class="bg-emerald-100 px-1 py-0.5 rounded text-emerald-900">del A[i]</code> theo chỉ số thì việc lập trình sẽ rất phức tạp. Python cung cấp những công cụ chuyên dụng nào để giải quyết những nhu cầu trên?
          </p>
        </div>

        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 space-y-3">
          <p class="font-bold text-slate-800">Câu hỏi tương tác khởi động: Trong Python, toán tử nào dùng để kiểm tra một phần tử có nằm trong danh sách hay không?</p>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2" id="warmup-options">
            <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-xs font-medium transition">
              A. Toán tử <code>is</code>
            </button>
            <button onclick="checkWarmupAnswer(this, true)" class="p-3 text-left rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-xs font-medium transition">
              B. Toán tử <code>in</code>
            </button>
            <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-xs font-medium transition">
              C. Toán tử <code>has</code>
            </button>
            <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-xs font-medium transition">
              D. Toán tử <code>find</code>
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
            <p class="text-xs text-slate-500">Các phương thức mở rộng làm việc với Danh sách trong Python</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-6 text-xs md:text-sm text-slate-700">

        <!-- 3.1 Toán tử in -->
        <div class="space-y-3">
          <h3 class="text-base font-bold text-slate-900 flex items-center gap-2">
            <span class="w-6 h-6 rounded-full bg-emerald-600 text-white flex items-center justify-center text-xs">1</span>
            Toán tử <code>in</code> kiểm tra sự tồn tại của phần tử
          </h3>
          <div class="p-4 bg-emerald-50/50 rounded-xl border border-emerald-200 space-y-2">
            <p>Cú pháp: <code class="bg-emerald-100 text-emerald-900 px-1 py-0.5 rounded font-bold">&lt;giá trị&gt; in &lt;danh sách&gt;</code></p>
            <p>Trả về giá trị logic: <strong>True</strong> nếu giá trị có xuất hiện trong danh sách, và <strong>False</strong> nếu không xuất hiện.</p>
            <p><strong>Lưu ý quan trọng về kiểu dữ liệu (SBT 23.1):</strong></p>
            <ul class="list-disc list-inside space-y-1 text-slate-600 pl-2">
              <li>Số nguyên <code>5</code> và xâu kí tự <code>'5'</code> là hai đối tượng hoàn toàn khác nhau.</li>
              <li>Toán tử <code>in</code> trên list so khớp <em>toàn bộ</em> từng phần tử, không tìm từ con trong xâu phần tử (ví dụ: <code>'Hà' in ['Hà Nội']</code> trả về <code>False</code>).</li>
            </ul>
          </div>
          <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-xl shadow-inner">
            A = [2, 4, '5', 'Hà Nội', 'Việt Nam', 9]<br>
            print(4 in A)            <span class="text-slate-500"># True (số 4 có trong A)</span><br>
            print(5 in A)            <span class="text-slate-500"># False (trong A chỉ có xâu '5')</span><br>
            print('Hà' in A)          <span class="text-slate-500"># False ('Hà' chỉ là từ con của 'Hà Nội')</span><br>
            print('Việt Nam' in A)   <span class="text-slate-500"># True</span>
          </div>
        </div>

        <!-- 3.2 append và insert -->
        <div class="space-y-3 pt-2">
          <h3 class="text-base font-bold text-slate-900 flex items-center gap-2">
            <span class="w-6 h-6 rounded-full bg-emerald-600 text-white flex items-center justify-center text-xs">2</span>
            Phương thức thêm và chèn phần tử: <code>append()</code> và <code>insert()</code>
          </h3>
          <div class="grid md:grid-cols-2 gap-3">
            <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
              <h4 class="font-bold text-emerald-800 flex items-center gap-1.5">
                <i class="ph-bold ph-plus"></i> Phương thức <code>append(x)</code>
              </h4>
              <p>• <strong>Cú pháp:</strong> <code class="bg-slate-200 px-1 rounded">A.append(x)</code></p>
              <p>• <strong>Ý nghĩa:</strong> Bổ sung phần tử <code class="bg-slate-200 px-1 rounded">x</code> vào <strong>CUỐI</strong> danh sách A.</p>
              <p>• <strong>Đặc điểm:</strong> Tốc độ thực thi cực nhanh, độ dài danh sách tự động tăng thêm 1.</p>
              <p>• <strong>Ví dụ:</strong> <code class="bg-slate-200 px-1 rounded">[1, 2].append(3)</code> ➔ <code class="bg-slate-200 px-1 rounded">[1, 2, 3]</code>.</p>
            </div>
            <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
              <h4 class="font-bold text-blue-800 flex items-center gap-1.5">
                <i class="ph-bold ph-arrow-down-right"></i> Phương thức <code>insert(i, x)</code>
              </h4>
              <p>• <strong>Cú pháp:</strong> <code class="bg-slate-200 px-1 rounded">A.insert(i, x)</code></p>
              <p>• <strong>Ý nghĩa:</strong> Chèn phần tử <code class="bg-slate-200 px-1 rounded">x</code> vào đúng vị trí chỉ số <code class="bg-slate-200 px-1 rounded">i</code>.</p>
              <p>• <strong>Cơ chế:</strong> Phần tử đang ở vị trí <code class="bg-slate-200 px-1 rounded">i</code> và toàn bộ phần tử phía sau tự động dời sang phải 1 bước.</p>
              <p>• <strong>Ví dụ (SBT 23.8):</strong> Chèn ngay sau số âm đầu tiên: <code class="bg-slate-200 px-1 rounded">A.insert(i + 1, "Số âm")</code>.</p>
            </div>
          </div>
        </div>

        <!-- 3.3 remove, clear và so sánh del -->
        <div class="space-y-3 pt-2">
          <h3 class="text-base font-bold text-slate-900 flex items-center gap-2">
            <span class="w-6 h-6 rounded-full bg-emerald-600 text-white flex items-center justify-center text-xs">3</span>
            Phương thức xoá: <code>remove()</code>, <code>clear()</code> và So sánh với lệnh <code>del</code>
          </h3>
          <div class="p-3.5 rounded-xl bg-amber-50/60 border border-amber-200 text-xs text-amber-900 space-y-1">
            <p>• <code class="bg-amber-100 px-1 rounded font-bold">A.remove(x)</code>: Tìm và xoá phần tử <strong>ĐẦU TIÊN</strong> có giá trị bằng <code class="font-bold">x</code> trong danh sách. Nếu trong A không có x, Python sẽ báo lỗi <em>ValueError</em>! Vì vậy nên viết: <code class="bg-amber-100 px-1 rounded font-bold">if x in A: A.remove(x)</code>.</p>
            <p>• <code class="bg-amber-100 px-1 rounded font-bold">A.clear()</code>: Xoá sạch toàn bộ các phần tử trong danh sách, đưa A về danh sách rỗng <code class="font-bold">[]</code> (độ dài 0).</p>
          </div>
          <div class="overflow-x-auto">
            <table class="min-w-full text-xs border border-slate-200 rounded-xl overflow-hidden">
              <thead class="bg-emerald-700 text-white">
                <tr>
                  <th class="p-2.5 text-left font-bold">Lệnh / Phương thức</th>
                  <th class="p-2.5 text-left font-bold">Xoá dựa trên...</th>
                  <th class="p-2.5 text-left font-bold">Tham số cần truyền</th>
                  <th class="p-2.5 text-left font-bold">Khi phần tử không tồn tại</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-200 bg-white">
                <tr>
                  <td class="p-2.5 font-bold font-mono text-emerald-700">del A[i]</td>
                  <td class="p-2.5">Chỉ số vị trí</td>
                  <td class="p-2.5">Số nguyên chỉ số <code class="bg-slate-100 px-1 rounded">i</code></td>
                  <td class="p-2.5 text-rose-600 font-semibold">Báo lỗi IndexError</td>
                </tr>
                <tr class="bg-slate-50">
                  <td class="p-2.5 font-bold font-mono text-blue-700">A.remove(x)</td>
                  <td class="p-2.5">Giá trị của phần tử</td>
                  <td class="p-2.5">Giá trị cần tìm xoá <code class="bg-slate-100 px-1 rounded">x</code></td>
                  <td class="p-2.5 text-rose-600 font-semibold">Báo lỗi ValueError</td>
                </tr>
                <tr>
                  <td class="p-2.5 font-bold font-mono text-amber-700">A.clear()</td>
                  <td class="p-2.5">Toàn bộ danh sách</td>
                  <td class="p-2.5">Không truyền tham số</td>
                  <td class="p-2.5 text-emerald-600 font-semibold">Không bao giờ báo lỗi</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>

        <!-- 3.4 Ứng dụng giải thuật Fibonacci -->
        <div class="space-y-3 pt-2">
          <h3 class="text-base font-bold text-slate-900 flex items-center gap-2">
            <span class="w-6 h-6 rounded-full bg-emerald-600 text-white flex items-center justify-center text-xs">4</span>
            Ứng dụng giải thuật kinh điển: Dãy số Fibonacci (SBT 23.4)
          </h3>
          <p>Dãy Fibonacci là dãy số tự nhiên bắt đầu từ 0 và 1, mỗi số hạng tiếp theo bằng tổng hai số hạng đứng ngay trước nó: <code>F(0)=0, F(1)=1, F(n) = F(n-1) + F(n-2)</code>.</p>
          <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-xl shadow-inner">
            Fibonacci = [0, 1]<br>
            n = int(input("Nhập số tự nhiên n >= 2: "))<br>
            i = 2<br>
            while i <= n:<br>
            &nbsp;&nbsp;&nbsp;&nbsp;Fibonacci.append(Fibonacci[i - 1] + Fibonacci[i - 2])<br>
            &nbsp;&nbsp;&nbsp;&nbsp;i = i + 1<br>
            print("Dãy Fibonacci:", Fibonacci)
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
            <p class="text-xs text-slate-500">Chạy thử các lệnh append, insert, remove, in trực tiếp trên trình duyệt</p>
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
            1. Toán tử in & Kiểu
          </button>
          <button onclick="loadSimSnippet(2)" class="sim-tab px-3 py-1.5 rounded-lg bg-slate-100 text-slate-700 font-medium hover:bg-slate-200 transition">
            2. Chèn với insert()
          </button>
          <button onclick="loadSimSnippet(3)" class="sim-tab px-3 py-1.5 rounded-lg bg-slate-100 text-slate-700 font-medium hover:bg-slate-200 transition">
            3. Xoá với remove()
          </button>
          <button onclick="loadSimSnippet(4)" class="sim-tab px-3 py-1.5 rounded-lg bg-slate-100 text-slate-700 font-medium hover:bg-slate-200 transition">
            4. Dãy số Fibonacci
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
              <span class="text-xs text-slate-400 font-mono ml-2">python3 list_methods.py</span>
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
            <p class="text-xs text-slate-500">Củng cố các phương thức append, insert, remove, clear</p>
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
              <i class="ph-fill ph-shuffle text-indigo-600"></i> Bài 1: Ghép phương thức danh sách với chức năng đúng
            </h3>
            <span id="match-score" class="text-xs font-bold text-indigo-700 bg-indigo-100 px-2 py-0.5 rounded-full">0/4 cặp</span>
          </div>
          <p class="text-slate-600">Bấm chọn 1 ô ở Cột A rồi bấm chọn 1 ô ở Cột B để tạo cặp tương ứng:</p>
          
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3 mt-2">
            <!-- Left Column -->
            <div class="space-y-2" id="match-col-left">
              <div onclick="selectMatchCard(this, 'L1')" data-id="L1" class="match-card p-3 rounded-lg border border-slate-200 bg-white font-mono text-xs cursor-pointer hover:border-emerald-400 transition">
                A.append(x)
              </div>
              <div onclick="selectMatchCard(this, 'L2')" data-id="L2" class="match-card p-3 rounded-lg border border-slate-200 bg-white font-mono text-xs cursor-pointer hover:border-emerald-400 transition">
                A.insert(i, x)
              </div>
              <div onclick="selectMatchCard(this, 'L3')" data-id="L3" class="match-card p-3 rounded-lg border border-slate-200 bg-white font-mono text-xs cursor-pointer hover:border-emerald-400 transition">
                A.remove(x)
              </div>
              <div onclick="selectMatchCard(this, 'L4')" data-id="L4" class="match-card p-3 rounded-lg border border-slate-200 bg-white font-mono text-xs cursor-pointer hover:border-emerald-400 transition">
                A.clear()
              </div>
            </div>

            <!-- Right Column (shuffled) -->
            <div class="space-y-2" id="match-col-right">
              <div onclick="selectMatchCard(this, 'R3')" data-id="R3" data-target="L3" class="match-card p-3 rounded-lg border border-slate-200 bg-white text-xs cursor-pointer hover:border-emerald-400 transition">
                Tìm và xoá phần tử đầu tiên có giá trị bằng x
              </div>
              <div onclick="selectMatchCard(this, 'R1')" data-id="R1" data-target="L1" class="match-card p-3 rounded-lg border border-slate-200 bg-white text-xs cursor-pointer hover:border-emerald-400 transition">
                Thêm phần tử x vào vị trí cuối cùng của danh sách
              </div>
              <div onclick="selectMatchCard(this, 'R4')" data-id="R4" data-target="L4" class="match-card p-3 rounded-lg border border-slate-200 bg-white text-xs cursor-pointer hover:border-emerald-400 transition">
                Xoá sạch toàn bộ các phần tử, đưa về danh sách rỗng
              </div>
              <div onclick="selectMatchCard(this, 'R2')" data-id="R2" data-target="L2" class="match-card p-3 rounded-lg border border-slate-200 bg-white text-xs cursor-pointer hover:border-emerald-400 transition">
                Chèn phần tử x vào đúng vị trí chỉ số i
              </div>
            </div>
          </div>
          <div id="match-alert" class="hidden p-2 rounded-lg text-xs font-bold"></div>
        </div>

        <!-- Game 2: Fill in the Blanks -->
        <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-800 flex items-center gap-1.5">
            <i class="ph-fill ph-textbox text-emerald-600"></i> Bài 2: Điền lệnh còn thiếu vào chỗ trống
          </h3>
          <p class="text-slate-600">Điền tên lệnh thích hợp (Gợi ý: <code>in</code>, <code>append</code>, <code>insert</code>, <code>remove</code>):</p>
          
          <div class="p-4 bg-white rounded-xl border border-slate-200 leading-loose text-slate-800 space-y-2">
            <p>
              1. Để kiểm tra giá trị v có nằm trong danh sách A không, ta viết biểu thức: v 
              <input type="text" id="blank-1" class="blank-input" placeholder="..."> A.
            </p>
            <p>
              2. Muốn bổ sung số 10 vào cuối danh sách A, ta sử dụng: A.
              <input type="text" id="blank-2" class="blank-input" placeholder="..."> (10).
            </p>
            <p>
              3. Muốn chèn số 99 vào vị trí chỉ số 2 trong danh sách A, ta viết: A.
              <input type="text" id="blank-3" class="blank-input" placeholder="..."> (2, 99).
            </p>
            <p>
              4. Để xoá phần tử đầu tiên có giá trị 'Hà Nội' khỏi danh sách A, ta dùng: A.
              <input type="text" id="blank-4" class="blank-input" placeholder="..."> ('Hà Nội').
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
            <p class="font-bold text-slate-800">Câu 1 (SBT 23.1). Cho danh sách A = [2, 4, '5', 'Hà Nội', 'Việt Nam', 9]. Biểu thức nào sau đây trả về kết quả True?</p>
            <div class="space-y-1.5 pl-2">
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_1" value="A" class="text-emerald-600">
                <span>A. 5 in A</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_1" value="B" class="text-emerald-600">
                <span>B. 'Hà' in A</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_1" value="C" class="text-emerald-600">
                <span>C. 'Việt Nam' in A</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_1" value="D" class="text-emerald-600">
                <span>D. '9' in A</span>
              </label>
            </div>
            <div id="mcq-feedback-1" class="hidden text-xs font-bold mt-1"></div>
          </div>

          <!-- Q2 -->
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <p class="font-bold text-slate-800">Câu 2. Cho danh sách A = [1, 2, 3, 4]. Sau khi thực hiện lệnh A.insert(2, 99), danh sách A có giá trị là:</p>
            <div class="space-y-1.5 pl-2">
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_2" value="A" class="text-emerald-600">
                <span>A. [1, 99, 2, 3, 4]</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_2" value="B" class="text-emerald-600">
                <span>B. [1, 2, 99, 3, 4]</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_2" value="C" class="text-emerald-600">
                <span>C. [1, 2, 3, 99, 4]</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_2" value="D" class="text-emerald-600">
                <span>D. [99, 1, 2, 3, 4]</span>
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
              Câu 3. Xét các phát biểu sau về các phương thức danh sách trong Python:
            </p>
            <div class="space-y-2">
              <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
                <span class="text-xs">a) Phương thức <code>A.append(x)</code> luôn chèn phần tử x vào vị trí đầu tiên của danh sách.</span>
                <div class="flex items-center gap-3">
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_a" value="T"> Đúng</label>
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_a" value="F"> Sai</label>
                </div>
              </div>
              <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
                <span class="text-xs">b) Phương thức <code>A.remove(x)</code> xoá phần tử đầu tiên có giá trị bằng x trong danh sách.</span>
                <div class="flex items-center gap-3">
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_b" value="T"> Đúng</label>
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_b" value="F"> Sai</label>
                </div>
              </div>
              <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
                <span class="text-xs">c) Lệnh <code>A.clear()</code> sẽ xoá biến A ra khỏi bộ nhớ máy tính.</span>
                <div class="flex items-center gap-3">
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_c" value="T"> Đúng</label>
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_c" value="F"> Sai</label>
                </div>
              </div>
              <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
                <span class="text-xs">d) Nếu phần tử x không có trong danh sách A, việc gọi <code>A.remove(x)</code> sẽ gây ra lỗi <em>ValueError</em>.</span>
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
              Câu 4. Cho dãy số Fibonacci ban đầu <code>F = [0, 1]</code>. Sau khi thực hiện 3 lần lệnh: <code>F.append(F[-1] + F[-2])</code>, giá trị của phần tử cuối cùng trong F bằng bao nhiêu?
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
            <p class="text-xs text-slate-500">Hai bài toán rèn luyện kỹ năng sử dụng insert() và remove()</p>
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
              <span class="text-slate-400 font-mono text-[10px]">chen_so_am.py</span>
            </div>
            <h3 class="font-bold text-slate-900">Chèn xâu "Số âm" sau phần tử âm đầu tiên (SBT 23.8)</h3>
            <p class="text-slate-600">
              Cho dãy số <code class="bg-slate-200 px-1 rounded">A = [1, 2, -5, 5, 8, -8]</code>. Tìm phần tử nhỏ hơn 0 đầu tiên và chèn xâu "Số âm" ngay sau nó bằng lệnh insert.
            </p>
            <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
              # Gợi ý cú pháp:<br>
              for i in range(len(A)):<br>
              &nbsp;&nbsp;&nbsp;&nbsp;if A[i] &lt; 0:<br>
              &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;A.insert(i + 1, "Số âm")<br>
              &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;break
            </div>
          </div>
        </div>

        <!-- Lab 2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 flex flex-col justify-between">
          <div class="space-y-2">
            <div class="flex items-center justify-between">
              <span class="bg-blue-100 text-blue-800 text-[10px] font-bold px-2 py-0.5 rounded-full">Nhiệm vụ 2 (13 phút)</span>
              <span class="text-slate-400 font-mono text-[10px]">loc_trung_lap.py</span>
            </div>
            <h3 class="font-bold text-slate-900">Xoá các địa danh trùng lặp (SBT 23.10)</h3>
            <p class="text-slate-600">
              Cho danh sách chứa các địa danh lặp lại nhiều lần. Viết thuật toán dùng hai vòng lặp lồng nhau và lệnh remove() để mỗi địa danh chỉ còn xuất hiện đúng 1 lần.
            </p>
            <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
              # Gợi ý:<br>
              if ten == tentieptheo:<br>
              &nbsp;&nbsp;&nbsp;&nbsp;dia_danh.remove(tentieptheo)
            </div>
          </div>
        </div>

      </div>
    </section>

    <!-- 8. BÀI TẬP VỀ NHÀ (SBT TOÀN BỘ 10 CÂU CÓ LỜI GIẢI TÁC GIẢ) -->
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
                10 BÀI TẬP (23.1 - 23.10)
              </span>
            </div>
            <p class="text-xs text-slate-500">Kèm hướng dẫn thuật toán & mã nguồn Python chuẩn xác (Trang 120 - 123 SBT)</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-4">
        
        <!-- Bài 23.1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 23.1: Cho danh sách A = [2, 4, '5', 'Hà Nội', 'Việt Nam', 9]. Cho biết kết quả các câu lệnh sau:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 48</span>
          </div>
          <div class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            a) 4 in A&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;b) 5 in A&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;c) 'Hà' in A<br>
            d) "Việt Nam" in A&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;e) '9' in A
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_1')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_1" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 120):</strong></p>
            <p>• <strong>a) True.</strong> (Số nguyên 4 có trong A).</p>
            <p>• <strong>b) False.</strong> (Trong A chỉ có xâu '5', không có số nguyên 5).</p>
            <p>• <strong>c) False.</strong> (Toán tử in so khớp cả phần tử, 'Hà' chỉ là một từ con của 'Hà Nội').</p>
            <p>• <strong>d) True.</strong> (Xâu 'Việt Nam' là một phần tử có trong A).</p>
            <p>• <strong>e) False.</strong> (Trong A là số nguyên 9, không phải xâu '9').</p>
          </div>
        </div>

        <!-- Bài 23.2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 23.2: Cho A là danh sách số nguyên. Viết các câu lệnh xác định và in ra số các phần tử lớn hơn 0 của A:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 48</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_2')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_2" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 120):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
dem = 0
for k in A:
    if k > 0:
        dem = dem + 1
print("Số các phần tử lớn hơn 0 của A = ", dem)</pre>
          </div>
        </div>

        <!-- Bài 23.3 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 23.3: Cho A là danh sách số nguyên. Viết các câu lệnh tạo và in ra danh sách B chỉ gồm các số chẵn trong A:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 48</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_3')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_3" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 120):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
B = []
for k in A:
    if k % 2 == 0:
        B.append(k)
print("Danh sách các số chẵn có trong A là: ", B)</pre>
          </div>
        </div>

        <!-- Bài 23.4 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 23.4: Viết chương trình nhập số tự nhiên n >= 2, tạo và in ra dãy số Fibonacci gồm n số đầu tiên:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 48</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_4')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_4" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 120):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
# Dãy Fibonacci
Fibonacci = [0, 1]
n = int(input("Nhập số tự nhiên n >= 2: "))
i = 2
while i <= n:
    Fibonacci.append(Fibonacci[i - 1] + Fibonacci[i - 2])
    i = i + 1
print(Fibonacci)</pre>
          </div>
        </div>

        <!-- Bài 23.5 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 23.5: Mã hoá thông điệp dạng danh sách kí tự bằng phương pháp tịnh tiến Caesar (khoá k < 5):</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 49</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_5')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_5" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 121):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
# Mã hoá Caesar
ban_ro = ['M', 'Y', ' ', 'N', 'A', 'M', 'E', ':', ' ', 'L', 'O', 'N', 'G']
khoa = int(input("Nhập số tự nhiên k < 5: "))
ban_ma = []
for kitu in ban_ro:
    ban_ma.append(chr(ord(kitu) + khoa))
print(ban_ma)</pre>
          </div>
        </div>

        <!-- Bài 23.6 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 23.6: Giải mã thông điệp nhận được từ Câu 23.5 với khoá k < 5:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 50</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_6')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_6" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 121):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
# Giải mã Caesar
ban_ma = ['Q', ']', '$', 'R', 'E', 'Q', 'I', '>', '$', 'P', 'S', 'R', 'K']
khoa = int(input("Nhập số tự nhiên k < 5: "))
ban_ro = []
for kitu in ban_ma:
    ban_ro.append(chr(ord(kitu) - khoa))
print(ban_ro)</pre>
          </div>
        </div>

        <!-- Bài 23.7 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 23.7: Cho danh sách số nguyên A. Viết các câu lệnh xoá tất cả các phần tử nhỏ hơn 0 trong A:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 50</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_7')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_7" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 121):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
for k in A:
    if k < 0:
        A.remove(k)
print("Danh sách các số >= 0 của A = ", A)</pre>
          </div>
        </div>

        <!-- Bài 23.8 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 23.8: Cho dãy số [1, 2, -5, 5, 8, -8]. Viết chương trình chèn xâu "Số âm" vào sau phần tử nhỏ hơn 0 đầu tiên:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 50</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_8')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_8" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 121):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
A = [1, 2, -5, 5, 8, -8]
i = 0
while i < len(A):
    if A[i] < 0:
        A.insert(i + 1, "Số âm")
        break
    i = i + 1
print(A)
# Lưu ý: Khi tìm thấy phần tử < 0 tại vị trí i, chèn vào ngay sau nó là vị trí i + 1.</pre>
          </div>
        </div>

        <!-- Bài 23.9 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 23.9: Tìm kiếm địa danh du lịch trong danh sách; nếu có in số thứ tự, nếu chưa có thì thêm vào cuối:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 50</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_9')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_9" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 122):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
dia_danh = ["Hồ Gươm", "Hạ Long", "Mù Cang Chải", "Lũng Cú", "Hội An", 
            "Nha Trang", "Mũi Né", "Bến Nhà Rồng", "Phú Quốc", "Mũi Cà Mau"]
i = 0
ten = input("Địa danh cần tìm: ")
da_co = False
while i < len(dia_danh):
    if ten == dia_danh[i]:
        da_co = True
        thu_tu_diadanh = i + 1
        break
    i = i + 1
if da_co == False:
    dia_danh.append(ten)
    print("Địa danh ", ten, " chưa có. Đã được thêm vào danh sách")
else:
    print("Địa danh ", ten, " đã có ở vị trí thứ ", thu_tu_diadanh, " trong danh sách")</pre>
          </div>
        </div>

        <!-- Bài 23.10 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 23.10: Xoá các địa danh xuất hiện trùng lặp nhiều lần trong danh sách:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 50</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_10')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_10" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 122):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
dia_danh = ["Hồ Gươm", "Hồ Gươm", "Hồ Gươm", "Hạ Long", "Hồ Gươm", "Mù Cang Chải", 
            "Hồ Gươm", "Mù Cang Chải", "Mù Cang Chải", "Mù Cang Chải"]
i = 0
while i < len(dia_danh):
    ten = dia_danh[i]
    j = i + 1
    while j < len(dia_danh):
        tentieptheo = dia_danh[j]
        if ten == tentieptheo:
            dia_danh.remove(tentieptheo)
        else:
            j = j + 1
    i = i + 1
print(dia_danh)</pre>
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
        fb.innerHTML = '<strong>Chính xác!</strong> Toán tử <code>in</code> trong Python dùng để kiểm tra sự tồn tại của một phần tử trong danh sách.';
        markSectionCompleted('sec-warmup');
      } else {
        btn.classList.add('border-rose-500', 'bg-rose-50');
        fb.classList.add('bg-rose-100', 'text-rose-800');
        fb.innerHTML = '<strong>Chưa đúng!</strong> Hãy nhớ lại cú pháp <code>x in list</code> trả về True hoặc False.';
      }
    }

    // 3. Trình mô phỏng Python Shell
    const simSnippets = {
      1: `# 1. Toán tử in & Phân biệt kiểu dữ liệu\\nA = [2, 4, '5', 'Hà Nội', 'Việt Nam', 9]\\nprint('4 in A:', 4 in A)\\nprint('5 in A:', 5 in A)           # False vì trong A chỉ có xâu '5'\\nprint(\"'Hà' in A:\", 'Hà' in A)     # False vì chỉ có 'Hà Nội'\\nprint('\"Việt Nam\" in A:', 'Việt Nam' in A)`,
      2: `# 2. Chèn phần tử với insert()\\nA = [10, 20, 40, 50]\\nprint('Ban đầu:', A)\\nA.insert(2, 30)  # Chèn 30 vào vị trí chỉ số 2\\nprint('Sau insert(2, 30):', A)\\nA.insert(0, 0)   # Chèn 0 vào đầu\\nprint('Sau insert(0, 0):', A)`,
      3: `# 3. Xoá phần tử với remove() và clear()\\nA = ['Táo', 'Lê', 'Cam', 'Lê', 'Chuối']\\nprint('Ban đầu:', A)\\nA.remove('Lê')   # Xoá phần tử 'Lê' đầu tiên tìm thấy\\nprint('Sau remove(\"Lê\"):', A)\\nif 'Nho' in A: A.remove('Nho')  # Kiểm tra an toàn\\nA.clear()\\nprint('Sau clear():', A, 'len =', len(A))`,
      4: `# 4. Tạo dãy số Fibonacci bằng append()\\nFibonacci = [0, 1]\\nn = 7\\ni = 2\\nwhile i <= n:\\n    Fibonacci.append(Fibonacci[i - 1] + Fibonacci[i - 2])\\n    i = i + 1\\nprint(f'{n + 1} số đầu của Fibonacci:', Fibonacci)`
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

      if (code.includes("A = [2, 4, '5', 'Hà Nội', 'Việt Nam', 9]")) {
        out.innerText = `4 in A: True\\n5 in A: False\\n'Hà' in A: False\\n"Việt Nam" in A: True\\n\\n>>> Quá trình thực thi hoàn tất (Exit code 0).`;
      } else if (code.includes("A.insert(2, 30)")) {
        out.innerText = `Ban đầu: [10, 20, 40, 50]\\nSau insert(2, 30): [10, 20, 30, 40, 50]\\nSau insert(0, 0): [0, 10, 20, 30, 40, 50]\\n\\n>>> Quá trình thực thi hoàn tất (Exit code 0).`;
      } else if (code.includes("A.remove('Lê')")) {
        out.innerText = `Ban đầu: ['Táo', 'Lê', 'Cam', 'Lê', 'Chuối']\\nSau remove("Lê"): ['Táo', 'Cam', 'Lê', 'Chuối']\\nSau clear(): [] len = 0\\n\\n>>> Quá trình thực thi hoàn tất (Exit code 0).`;
      } else if (code.includes("Fibonacci = [0, 1]")) {
        out.innerText = `8 số đầu của Fibonacci: [0, 1, 1, 2, 3, 5, 8, 13]\\n\\n>>> Quá trình thực thi hoàn tất (Exit code 0).`;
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
            alert.innerText = `Xuất sắc! Em đã ghép đúng toàn bộ 4 cặp phương thức.`;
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
      if (b1 === 'in') {
        document.getElementById('blank-1').className = 'blank-input blank-correct';
        correct++;
      } else {
        document.getElementById('blank-1').className = 'blank-input blank-wrong';
      }

      if (b2 === 'append' || b2 === 'append()') {
        document.getElementById('blank-2').className = 'blank-input blank-correct';
        correct++;
      } else {
        document.getElementById('blank-2').className = 'blank-input blank-wrong';
      }

      if (b3 === 'insert' || b3 === 'insert()') {
        document.getElementById('blank-3').className = 'blank-input blank-correct';
        correct++;
      } else {
        document.getElementById('blank-3').className = 'blank-input blank-wrong';
      }

      if (b4 === 'remove' || b4 === 'remove()') {
        document.getElementById('blank-4').className = 'blank-input blank-correct';
        correct++;
      } else {
        document.getElementById('blank-4').className = 'blank-input blank-wrong';
      }

      const fb = document.getElementById('blank-feedback');
      if (correct === 4) {
        fb.className = 'text-xs font-bold text-emerald-700';
        fb.innerText = 'Chính xác 4/4 chỗ trống! Em đã nắm rất vững các phương thức danh sách.';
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
        fb1.innerText = '✓ Đúng! \'Việt Nam\' in A trả về True.';
        score++;
      } else {
        fb1.className = 'text-xs font-bold text-rose-700';
        fb1.innerText = '✗ Chưa đúng! Trong A có xâu \'Việt Nam\' nên đáp án đúng là C.';
      }

      // Q2 MCQ
      const q2 = document.querySelector('input[name="mcq_2"]:checked');
      const fb2 = document.getElementById('mcq-feedback-2');
      fb2.classList.remove('hidden');
      if (q2 && q2.value === 'B') {
        fb2.className = 'text-xs font-bold text-emerald-700';
        fb2.innerText = '✓ Đúng! insert(2, 99) chèn 99 vào chỉ số 2 -> [1, 2, 99, 3, 4].';
        score++;
      } else {
        fb2.className = 'text-xs font-bold text-rose-700';
        fb2.innerText = '✗ Chưa đúng! Vị trí chỉ số 2 là sau phần tử 2 -> Đáp án là B.';
      }

      // Q3 TF
      const tfa = document.querySelector('input[name="tf_1_a"]:checked');
      const tfb = document.querySelector('input[name="tf_1_b"]:checked');
      const tfc = document.querySelector('input[name="tf_1_c"]:checked');
      const tfd = document.querySelector('input[name="tf_1_d"]:checked');
      const fbtf = document.getElementById('tf-feedback');
      fbtf.classList.remove('hidden');

      let tfCorrect = 0;
      if (tfa && tfa.value === 'F') tfCorrect++;
      if (tfb && tfb.value === 'T') tfCorrect++;
      if (tfc && tfc.value === 'F') tfCorrect++;
      if (tfd && tfd.value === 'T') tfCorrect++;

      if (tfCorrect === 4) {
        fbtf.className = 'text-xs font-bold text-emerald-700';
        fbtf.innerText = '✓ Xuất sắc! Em trả lời đúng cả 4 ý Đúng/Sai (Sai - Đúng - Sai - Đúng).';
        score += 2;
      } else {
        fbtf.className = 'text-xs font-bold text-amber-700';
        fbtf.innerText = `Đúng ${tfCorrect}/4 ý. Đáp án: a-Sai (append thêm vào cuối), b-Đúng, c-Sai (clear chỉ xoá phần tử, không xoá biến), d-Đúng.`;
        if (tfCorrect >= 2) score += 1;
      }

      // Q4 Short Answer
      const sa1 = document.getElementById('short-answer-1').value.trim();
      const fbsa = document.getElementById('sa-feedback-1');
      fbsa.classList.remove('hidden');
      if (sa1 === '2') {
        fbsa.className = 'text-xs font-bold text-emerald-700';
        fbsa.innerText = '✓ Chính xác! F = [0, 1] -> [0, 1, 1] -> [0, 1, 1, 2] -> phần tử cuối là 2.';
        score += 2;
      } else {
        fbsa.className = 'text-xs font-bold text-rose-700';
        fbsa.innerText = '✗ Chưa đúng! Lần 1 thêm 1 (0+1), lần 2 thêm 2 (1+1), lần 3 thêm 3 (1+2)... Hãy tính kỹ nhé!';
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
    out_path = os.path.join(output_dir, "bai-23-mot-so-lenh-lam-viec-voi-du-lieu-danh-sach.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Da tao thanh cong file HTML tai: {out_path}")
    return out_path

if __name__ == "__main__":
    generate_html()
