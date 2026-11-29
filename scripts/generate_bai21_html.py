# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 21: Câu lệnh lặp while
Bao gồm đầy đủ 8 mục sư phạm, trình giả lập terminal, bài tập ghép cặp, điền khuyết,
trắc nghiệm 3 dạng chuẩn BGD, và Mục 8 chứa toàn bộ 14 bài tập SBT kèm lời giải thuật toán.
"""

import os

def generate_html():
    html_content = '''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Môn Tin học 10 - Bài 21: Câu lệnh lặp while | VietTeach</title>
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
      min-width: 110px;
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
        <h1 class="text-sm font-bold text-white uppercase tracking-tight truncate">BÀI 21: Câu lệnh lặp while</h1>
        <div class="flex items-center justify-center gap-2 mt-1">
          <div class="w-32 bg-white/20 rounded-full h-1.5 overflow-hidden">
            <div id="progress-bar" class="bg-amber-400 h-1.5 rounded-full transition-all duration-300" style="width: 0%"></div>
          </div>
          <span id="progress-text" class="text-[10px] font-bold text-amber-300">0%</span>
        </div>
      </div>

      <!-- Right: Action Buttons & Navigation -->
      <div class="flex items-center gap-2">
        <a href="bai-20-cau-lenh-lap-for.html" class="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-white/10 hover:bg-white/20 text-xs font-semibold text-white transition"><i class="ph-bold ph-arrow-left"></i> <span class="hidden sm:inline">Bài 20</span></a>
        <a href="../../index.html" class="px-3 py-1.5 rounded-xl bg-white/10 hover:bg-white/20 text-xs font-semibold text-white transition flex items-center gap-1" title="Xem danh mục bài học">
          <i class="ph-bold ph-squares-four"></i> <span class="hidden sm:inline">Mục lục</span>
        </a>
        <a href="bai-22-kieu-du-lieu-danh-sach.html" class="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-slate-950 text-xs font-bold transition shadow-sm"><span class="hidden sm:inline">Bài 22</span> <i class="ph-bold ph-arrow-right"></i></a>
      </div>
    </div>

    <!-- Thanh Menu 8 mục sư phạm chuẩn GDPT 2018 (kèm SBT) -->
    <nav class="bg-emerald-950/80 backdrop-blur-md border-t border-white/10 overflow-x-auto">
      <div class="max-w-5xl mx-auto px-4 flex items-center gap-1 py-1.5 text-xs whitespace-nowrap">
        <a href="#sec-muctieu" class="px-3 py-1.5 rounded-lg text-emerald-100 hover:bg-white/10 hover:text-white transition">1. Mục tiêu</a>
        <a href="#sec-khoidong" class="px-3 py-1.5 rounded-lg text-emerald-100 hover:bg-white/10 hover:text-white transition">2. Khởi động</a>
        <a href="#sec-kienthuc" class="px-3 py-1.5 rounded-lg text-emerald-100 hover:bg-white/10 hover:text-white transition">3. Khám phá kiến thức</a>
        <a href="#sec-luyentap" class="px-3 py-1.5 rounded-lg text-emerald-100 hover:bg-white/10 hover:text-white transition">4. Luyện tập</a>
        <a href="#sec-vandung" class="px-3 py-1.5 rounded-lg text-emerald-100 hover:bg-white/10 hover:text-white transition">5. Vận dụng</a>
        <a href="#sec-tomtat" class="px-3 py-1.5 rounded-lg text-emerald-100 hover:bg-white/10 hover:text-white transition">6. Tóm tắt cốt lõi</a>
        <a href="#sec-danhgia" class="px-3 py-1.5 rounded-lg text-emerald-100 hover:bg-white/10 hover:text-white transition">7. Đánh giá trắc nghiệm</a>
        <a href="#sec-sbt" class="px-3 py-1.5 rounded-lg bg-amber-400 text-slate-950 font-bold hover:bg-amber-300 transition">8. Bài tập về nhà (SBT)</a>
      </div>
    </nav>
  </header>

  <!-- BANNER TẢI TÀI LIỆU ĐỒNG BỘ (WORD + POWERPOINT) -->
  <div class="bg-emerald-900 text-white py-2.5 px-4 border-b border-emerald-700/50">
    <div class="max-w-5xl mx-auto flex flex-wrap items-center justify-between gap-3 text-xs">
      <div class="flex items-center gap-2">
        <span class="inline-flex items-center gap-1 bg-amber-400 text-slate-950 font-bold px-2 py-0.5 rounded-full text-[10px]">
          <i class="ph-bold ph-package"></i> BỘ HỌC LIỆU BÀI 21
        </span>
        <span class="text-emerald-100">Gồm Kế hoạch bài dạy Word 5512, Slide PowerPoint 16:9 đồng bộ và 14 bài tập SBT</span>
      </div>
      <div class="flex items-center gap-2">
        <a href="bai-21-cau-lenh-lap-while.docx" download class="inline-flex items-center gap-1.5 bg-blue-600 hover:bg-blue-500 text-white font-bold px-3 py-1.5 rounded-lg transition shadow-sm">
          <i class="ph-bold ph-file-doc"></i> Tải Giáo án Word (.docx)
        </a>
        <a href="bai-21-cau-lenh-lap-while.pptx" download class="inline-flex items-center gap-1.5 bg-orange-600 hover:bg-orange-500 text-white font-bold px-3 py-1.5 rounded-lg transition shadow-sm">
          <i class="ph-bold ph-presentation"></i> Tải Slide PowerPoint (.pptx)
        </a>
        <a href="../../mindmaps/lop-10/bai-21.md" target="_blank" class="inline-flex items-center gap-1.5 bg-emerald-700 hover:bg-emerald-600 text-emerald-100 font-bold px-3 py-1.5 rounded-lg transition">
          <i class="ph-bold ph-tree-structure"></i> Sơ đồ tư duy
        </a>
      </div>
    </div>
  </div>

  <!-- MAIN CONTENT CONTAINER -->
  <main class="max-w-5xl mx-auto px-4 mt-8 space-y-10 flex-grow w-full">

    <!-- 1. MỤC TIÊU BÀI HỌC -->
    <section id="sec-muctieu" class="study-card bg-white border-2 border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm transition-all duration-300">
      <div class="flex items-center justify-between mb-5 border-b pb-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-xl">
            🎯
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">1. Mục tiêu bài học (Yêu cầu cần đạt)</h2>
            <p class="text-xs text-slate-500">Chuẩn chương trình giáo dục phổ thông môn Tin học 2018</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-emerald-700 flex items-center gap-1.5">
            <i class="ph-bold ph-book-open"></i> Về kiến thức
          </div>
          <ul class="list-disc pl-4 space-y-1 text-slate-600">
            <li>Hiểu được cấu trúc lặp với số lần chưa biết trước trong giải thuật.</li>
            <li>Nắm vững cú pháp, cơ chế hoạt động của câu lệnh <code>while</code> trong Python.</li>
            <li>Hiểu nguyên nhân và cách khắc phục lỗi vòng lặp vô tận (Infinite loop).</li>
            <li>Nắm vững 3 cấu trúc lập trình cơ bản: tuần tự, rẽ nhánh và lặp.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-blue-700 flex items-center gap-1.5">
            <i class="ph-bold ph-lightning"></i> Về năng lực
          </div>
          <ul class="list-disc pl-4 space-y-1 text-slate-600">
            <li><strong>NLa:</strong> Nhận biết và chuyển đổi thành thạo giữa vòng lặp <code>for</code> và <code>while</code>.</li>
            <li><strong>NLc:</strong> Viết chương trình xử lý bài toán lặp theo điều kiện dừng (tính tổng chữ số, tách số, số Palindrom, số hoàn hảo).</li>
            <li><strong>Giải quyết vấn đề:</strong> Thiết kế chương trình thu thập dữ liệu tự động dừng khi gặp tín hiệu kết thúc.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-amber-700 flex items-center gap-1.5">
            <i class="ph-bold ph-heart"></i> Về phẩm chất
          </div>
          <ul class="list-disc pl-4 space-y-1 text-slate-600">
            <li>Tư duy thuật toán cẩn trọng, luôn kiểm soát điều kiện dừng.</li>
            <li>Ý thức kiểm tra tính an toàn của vòng lặp, tránh lãng phí tài nguyên máy tính.</li>
          </ul>
        </div>
      </div>

      <div class="text-right border-t pt-4 mt-6">
        <button onclick="toggleSectionDone('sec-muctieu')" class="btn-mark px-4 py-2 rounded-xl text-xs font-bold border border-slate-300 bg-slate-100 hover:bg-emerald-600 hover:text-white transition flex items-center gap-1.5 ml-auto">
          <i class="ph-bold ph-check-circle text-base"></i> <span>Đánh dấu đã xem</span>
        </button>
      </div>
    </section>

    <!-- 2. KHỞI ĐỘNG -->
    <section id="sec-khoidong" class="study-card bg-white border-2 border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm transition-all duration-300">
      <div class="flex items-center justify-between mb-5 border-b pb-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-amber-100 text-amber-700 flex items-center justify-center font-bold text-xl">
            🚀
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">2. Hoạt động Khởi động (Tình huống tương tác)</h2>
            <p class="text-xs text-slate-500">Làm sao để máy tính lặp lại khi chưa biết trước số lần?</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="p-4 rounded-xl bg-amber-50/70 border border-amber-200 space-y-3 text-xs md:text-sm">
        <p class="font-bold text-amber-900">🏧 Tình huống suy ngẫm:</p>
        <p class="text-slate-700">
          Khi bạn thực hiện thao tác nhập điểm khảo sát hoặc nhập mật khẩu, chương trình sẽ cho phép nhập liên tục cho đến khi người dùng nhập đúng hoặc nhập số 0 để dừng lại. Trong trường hợp này, chúng ta không thể biết trước người dùng sẽ nhập 3 lần, 10 lần hay 100 lần.
        </p>
        <p class="text-slate-700 font-medium">
          Tại sao trong tình huống này ta không thể dùng câu lệnh <code>for i in range(...)</code>? Ta cần cấu trúc lặp nào?
        </p>
        <div class="space-y-2 mt-2">
          <label class="flex items-center gap-2 p-2 bg-white rounded-lg border border-slate-200 cursor-pointer hover:bg-slate-50">
            <input type="radio" name="warmup_q" value="A" class="text-emerald-600 focus:ring-emerald-500">
            <span>A. Vẫn dùng lệnh for với range(1000000) thật lớn để phòng hờ.</span>
          </label>
          <label class="flex items-center gap-2 p-2 bg-white rounded-lg border border-slate-200 cursor-pointer hover:bg-slate-50">
            <input type="radio" name="warmup_q" value="B" class="text-emerald-600 focus:ring-emerald-500">
            <span>B. Sử dụng câu lệnh lặp while lặp theo điều kiện dừng.</span>
          </label>
          <label class="flex items-center gap-2 p-2 bg-white rounded-lg border border-slate-200 cursor-pointer hover:bg-slate-50">
            <input type="radio" name="warmup_q" value="C" class="text-emerald-600 focus:ring-emerald-500">
            <span>C. Sử dụng câu lệnh rẽ nhánh if - else đơn thuần.</span>
          </label>
        </div>
        <div class="flex items-center gap-3 pt-2">
          <button onclick="checkWarmup()" class="px-4 py-2 bg-amber-500 hover:bg-amber-600 text-slate-950 font-bold rounded-xl text-xs transition">
            Kiểm tra câu trả lời
          </button>
          <div id="warmup_fb" class="hidden text-xs font-bold"></div>
        </div>
      </div>

      <div class="text-right border-t pt-4 mt-6">
        <button onclick="toggleSectionDone('sec-khoidong')" class="btn-mark px-4 py-2 rounded-xl text-xs font-bold border border-slate-300 bg-slate-100 hover:bg-emerald-600 hover:text-white transition flex items-center gap-1.5 ml-auto">
          <i class="ph-bold ph-check-circle text-base"></i> <span>Đánh dấu đã xem</span>
        </button>
      </div>
    </section>

    <!-- 3. KHÁM PHÁ KIẾN THỨC -->
    <section id="sec-kienthuc" class="study-card bg-white border-2 border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm transition-all duration-300">
      <div class="flex items-center justify-between mb-5 border-b pb-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-blue-100 text-blue-700 flex items-center justify-center font-bold text-xl">
            💡
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">3. Khám phá kiến thức cốt lõi</h2>
            <p class="text-xs text-slate-500">Cú pháp while, Chuyển đổi for - while và 3 cấu trúc lập trình cơ bản</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-6 text-xs md:text-sm">
        
        <!-- 3.1 Cú pháp và cơ chế while -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-900 flex items-center gap-2 text-sm">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white flex items-center justify-center text-xs">3.1</span>
            Cú pháp và cơ chế hoạt động của câu lệnh while
          </h3>
          <p class="text-slate-700">
            Câu lệnh <code>while</code> thực hiện lặp lại một khối lệnh <em>chừng nào điều kiện kiểm tra vẫn còn đúng (True)</em>.
          </p>
          
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
            <div class="p-3 bg-slate-900 text-emerald-400 font-mono rounded-lg">
              # Cú pháp lệnh while:<br>
              while &lt;điều kiện&gt;:<br>
              &nbsp;&nbsp;&nbsp;&nbsp;&lt;khối lệnh lặp&gt;
            </div>
            <div class="p-3 bg-white border border-slate-200 rounded-lg space-y-1">
              <span class="font-bold text-slate-900">Ví dụ in số từ 1 đến 5:</span>
              <pre class="p-2 bg-slate-100 text-slate-800 font-mono text-[11px] rounded">i = 1
while i &lt;= 5:
    print(i, end=" ")
    i = i + 1  # BƯỚC CẬP NHẬT BIẾN</pre>
            </div>
          </div>
          <div class="p-2.5 bg-rose-50 text-rose-900 border border-rose-200 rounded-lg text-xs">
            ⚠️ <strong>Cảnh báo bẫy lặp vô tận (Infinite loop):</strong> Nếu trong thân vòng lặp không có câu lệnh làm thay đổi giá trị điều kiện (như quên <code>i = i + 1</code>), điều kiện lặp luôn True khiến máy tính bị treo. Khi gặp sự cố này, nhấn <code>Ctrl + C</code> để dừng chương trình!
          </div>
        </div>

        <!-- 3.2 So sánh và chuyển đổi for - while -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-900 flex items-center gap-2 text-sm">
            <span class="w-6 h-6 rounded-lg bg-blue-600 text-white flex items-center justify-center text-xs">3.2</span>
            So sánh và chuyển đổi tương đương giữa for và while
          </h3>
          <div class="overflow-x-auto">
            <table class="w-full text-left border-collapse bg-white rounded-lg border border-slate-200 text-xs">
              <thead class="bg-slate-100 font-bold text-slate-700">
                <tr>
                  <th class="p-2.5 border-b">Tiêu chí</th>
                  <th class="p-2.5 border-b">Vòng lặp for</th>
                  <th class="p-2.5 border-b">Vòng lặp while</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100">
                <tr>
                  <td class="p-2.5 font-bold">Số lần lặp</td>
                  <td class="p-2.5">Biết trước (theo range hoặc danh sách)</td>
                  <td class="p-2.5">Chưa biết trước (phụ thuộc điều kiện dừng)</td>
                </tr>
                <tr>
                  <td class="p-2.5 font-bold">Biến điều khiển</td>
                  <td class="p-2.5">Tự động nhận giá trị qua từng bước</td>
                  <td class="p-2.5">Lập trình viên tự khởi tạo và tự cập nhật</td>
                </tr>
                <tr>
                  <td class="p-2.5 font-bold">Mô hình chuyển đổi</td>
                  <td class="p-2.5 font-mono">for i in range(m, n):</td>
                  <td class="p-2.5 font-mono">i = m; while i &lt; n: ...; i += 1</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>

        <!-- 3.3 Ba cấu trúc lập trình cơ bản -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-900 flex items-center gap-2 text-sm">
            <span class="w-6 h-6 rounded-lg bg-purple-600 text-white flex items-center justify-center text-xs">3.3</span>
            Ba cấu trúc lập trình cơ bản trong khoa học máy tính
          </h3>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs">
            <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-1">
              <span class="font-bold text-emerald-700">1. Cấu trúc Tuần tự</span>
              <p class="text-slate-600">Thực hiện từng câu lệnh nối tiếp nhau từ trên xuống dưới một cách tự nhiên.</p>
            </div>
            <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-1">
              <span class="font-bold text-blue-700">2. Cấu trúc Rẽ nhánh</span>
              <p class="text-slate-600">Lựa chọn thực thi khối lệnh dựa trên điều kiện Đúng hoặc Sai (<code>if</code>, <code>if - else</code>).</p>
            </div>
            <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-1">
              <span class="font-bold text-purple-700">3. Cấu trúc Lặp</span>
              <p class="text-slate-600">Lặp lại khối lệnh với số lần xác định (<code>for</code>) hoặc theo điều kiện (<code>while</code>).</p>
            </div>
          </div>
        </div>

        <!-- 3.4 TRÌNH GIẢ LẬP PYTHON SHELL (INTERACTIVE TERMINAL) -->
        <div class="p-4 rounded-xl bg-slate-900 text-white space-y-3">
          <div class="flex items-center justify-between border-b border-slate-700 pb-2">
            <div class="flex items-center gap-2 text-xs font-mono text-emerald-400">
              <i class="ph-bold ph-terminal-window text-base"></i>
              <span>Python 3.10.8 Interactive Shell Simulator (Thử nghiệm lệnh while)</span>
            </div>
            <button onclick="clearTerminal()" class="text-[10px] text-slate-400 hover:text-white px-2 py-0.5 rounded bg-slate-800">
              Xóa màn hình
            </button>
          </div>
          <div id="sim-terminal" class="space-y-1 font-mono text-xs max-h-56 overflow-y-auto p-2 bg-slate-950 rounded-lg">
            <div class="text-slate-500">Python 3.10.8 (main, Oct 2026) [MSC v.1928 64 bit (AMD64)] on win32</div>
            <div class="text-slate-500">Chọn nút mẫu bên dưới để xem kết quả thuật toán while:</div>
          </div>
          <div class="flex flex-wrap items-center gap-2 pt-1 text-xs">
            <span class="text-slate-400 text-[11px]">Lệnh mẫu:</span>
            <button onclick="insertSample('tách số: 12345 % 10, 12345 // 10')" class="px-2 py-1 bg-slate-800 hover:bg-slate-700 rounded text-emerald-300 font-mono text-[11px]">
              Tách chữ số
            </button>
            <button onclick="insertSample('tổng chữ số 12345')" class="px-2 py-1 bg-slate-800 hover:bg-slate-700 rounded text-emerald-300 font-mono text-[11px]">
              Tổng chữ số n = 12345
            </button>
            <button onclick="insertSample('tìm i nhỏ nhất: 1 + 1/2 + ... >= 2')" class="px-2 py-1 bg-slate-800 hover:bg-slate-700 rounded text-emerald-300 font-mono text-[11px]">
              Tổng nghịch đảo >= 2
            </button>
          </div>
          <div class="flex items-center gap-2 pt-1">
            <span class="text-emerald-400 font-mono font-bold text-sm">&gt;&gt;&gt;</span>
            <input id="sim-input" type="text" placeholder="Gõ biểu thức Python rồi nhấn Enter" class="flex-1 bg-slate-800 border border-slate-700 rounded-lg px-3 py-1.5 text-xs text-white font-mono focus:outline-none focus:border-emerald-500">
            <button onclick="runSimCommand()" class="px-3 py-1.5 bg-emerald-600 hover:bg-emerald-500 text-white font-bold rounded-lg text-xs transition">
              Chạy
            </button>
          </div>
        </div>

        <!-- 3.5 BÀI TẬP GHÉP CẶP NỐI KHÁI NIỆM (MATCHING PAIRS) -->
        <div class="p-4 rounded-xl bg-emerald-50/60 border border-emerald-200 space-y-3">
          <div class="flex items-center justify-between">
            <h4 class="font-bold text-emerald-950 flex items-center gap-2">
              <i class="ph-bold ph-git-merge text-emerald-700"></i> Thử thách tương tác 1: Ghép cặp Cấu trúc & Đặc tính
            </h4>
            <span id="match-score" class="text-xs bg-emerald-200 text-emerald-900 font-bold px-2 py-0.5 rounded-full">
              0/5 Cặp
            </span>
          </div>
          <p class="text-xs text-slate-600">Nhấp vào một thẻ ở Cột trái, sau đó nhấp vào thẻ tương ứng ở Cột phải:</p>
          
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4 pt-2">
            <!-- Cột Trái -->
            <div class="space-y-2">
              <div class="match-left p-2.5 rounded-xl bg-white border-2 border-slate-200 font-mono text-xs cursor-pointer hover:border-emerald-400 transition" data-id="1">
                A. while &lt;điều kiện&gt;:
              </div>
              <div class="match-left p-2.5 rounded-xl bg-white border-2 border-slate-200 font-mono text-xs cursor-pointer hover:border-emerald-400 transition" data-id="2">
                B. i = i + 1 trong thân while
              </div>
              <div class="match-left p-2.5 rounded-xl bg-white border-2 border-slate-200 font-mono text-xs cursor-pointer hover:border-emerald-400 transition" data-id="3">
                C. n % 10 và n // 10
              </div>
              <div class="match-left p-2.5 rounded-xl bg-white border-2 border-slate-200 font-mono text-xs cursor-pointer hover:border-emerald-400 transition" data-id="4">
                D. Phím tắt Ctrl + C
              </div>
              <div class="match-left p-2.5 rounded-xl bg-white border-2 border-slate-200 font-mono text-xs cursor-pointer hover:border-emerald-400 transition" data-id="5">
                E. Cấu trúc lặp
              </div>
            </div>

            <!-- Cột Phải -->
            <div class="space-y-2">
              <div class="match-right p-2.5 rounded-xl bg-white border-2 border-slate-200 text-xs cursor-pointer hover:border-emerald-400 transition" data-id="4">
                1. Ngắt cưỡng bức chương trình khi bị treo vòng lặp vô tận
              </div>
              <div class="match-right p-2.5 rounded-xl bg-white border-2 border-slate-200 text-xs cursor-pointer hover:border-emerald-400 transition" data-id="1">
                2. Lặp lại khối lệnh chừng nào điều kiện vẫn nhận giá trị True
              </div>
              <div class="match-right p-2.5 rounded-xl bg-white border-2 border-slate-200 text-xs cursor-pointer hover:border-emerald-400 transition" data-id="5">
                3. Một trong 3 cấu trúc điều khiển cơ bản của khoa học máy tính
              </div>
              <div class="match-right p-2.5 rounded-xl bg-white border-2 border-slate-200 text-xs cursor-pointer hover:border-emerald-400 transition" data-id="3">
                4. Cặp toán tử dùng để tách lần lượt các chữ số của số nguyên n
              </div>
              <div class="match-right p-2.5 rounded-xl bg-white border-2 border-slate-200 text-xs cursor-pointer hover:border-emerald-400 transition" data-id="2">
                5. Lệnh cập nhật biến để đưa trạng thái tiến về điều kiện dừng
              </div>
            </div>
          </div>
          <div id="match-feedback" class="hidden mt-2 p-2 rounded-lg text-xs font-bold"></div>
        </div>

        <!-- 3.6 ĐIỀN TỪ KHUYẾT VÀO CÂU LỆNH -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h4 class="font-bold text-slate-900 flex items-center gap-2">
            <i class="ph-bold ph-pencil-line text-blue-600"></i> Thử thách tương tác 2: Điền cú pháp lặp while (Fill-in-the-blanks)
          </h4>
          <p class="text-xs text-slate-600">Điền từ khóa thích hợp vào ô trống để tính tổng các chữ số của n:</p>
          <div class="p-3 bg-white rounded-lg border border-slate-200 font-mono text-xs leading-loose">
            tong = 0; n = 123<br>
            <input type="text" class="blank-input" data-ans="while" placeholder="..."> n &gt; 0:<br>
            &nbsp;&nbsp;&nbsp;&nbsp;tong = tong + n % 10<br>
            &nbsp;&nbsp;&nbsp;&nbsp;n = n <input type="text" class="blank-input" data-ans="//" placeholder="..."> 10<br>
            print("Tổng chữ số:", tong)
          </div>
          <div class="flex items-center gap-3">
            <button onclick="checkFillBlanks()" class="px-4 py-1.5 bg-blue-600 hover:bg-blue-500 text-white font-bold rounded-lg text-xs transition">
              Kiểm tra đáp án
            </button>
            <div id="fill-feedback" class="hidden text-xs font-bold"></div>
          </div>
        </div>

      </div>

      <div class="text-right border-t pt-4 mt-6">
        <button onclick="toggleSectionDone('sec-kienthuc')" class="btn-mark px-4 py-2 rounded-xl text-xs font-bold border border-slate-300 bg-slate-100 hover:bg-emerald-600 hover:text-white transition flex items-center gap-1.5 ml-auto">
          <i class="ph-bold ph-check-circle text-base"></i> <span>Đánh dấu đã xem</span>
        </button>
      </div>
    </section>

    <!-- 4. LUYỆN TẬP -->
    <section id="sec-luyentap" class="study-card bg-white border-2 border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm transition-all duration-300">
      <div class="flex items-center justify-between mb-5 border-b pb-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-xl">
            💻
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">4. Hoạt động Luyện tập thực hành</h2>
            <p class="text-xs text-slate-500">Lập trình điều khiển vòng lặp while trên Python IDLE</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-4 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <span class="font-bold text-emerald-800">Bài thực hành: Tính tổng các chữ số của số tự nhiên n (SBT 21.9)</span>
          <p class="text-slate-600">
            Sử dụng vòng lặp <code>while</code> liên tục lấy phần dư khi chia cho 10 và cắt bỏ chữ số cuối:
          </p>
          <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            n = int(input("Nhập n: "))<br>
            tong = 0; tam = n<br>
            while tam > 0:<br>
            &nbsp;&nbsp;&nbsp;&nbsp;tong += tam % 10<br>
            &nbsp;&nbsp;&nbsp;&nbsp;tam = tam // 10<br>
            print("Tổng chữ số của", n, "là:", tong)
          </div>
        </div>

        <!-- Dự đoán output -->
        <div class="p-4 rounded-xl bg-amber-50/60 border border-amber-200 space-y-3">
          <span class="font-bold text-amber-900 flex items-center gap-1.5">
            <i class="ph-bold ph-eye"></i> Thử thách dự đoán Output (SBT 21.1):
          </span>
          <p class="text-slate-700">Đoạn code sau sẽ in ra màn hình kết quả như thế nào?</p>
          <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            i = 5<br>
            while i &lt; 5:<br>
            &nbsp;&nbsp;&nbsp;&nbsp;print(i)<br>
            &nbsp;&nbsp;&nbsp;&nbsp;i = i + 1
          </div>
          <div class="grid grid-cols-2 md:grid-cols-4 gap-2 pt-1">
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer text-center hover:bg-slate-50">
              <input type="radio" name="predict_q" value="A"> A. In số 5
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer text-center hover:bg-slate-50">
              <input type="radio" name="predict_q" value="B"> B. Không in gì cả
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer text-center hover:bg-slate-50">
              <input type="radio" name="predict_q" value="C"> C. In từ 0 đến 4
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer text-center hover:bg-slate-50">
              <input type="radio" name="predict_q" value="D"> D. Lặp vô tận
            </label>
          </div>
          <div class="flex items-center gap-3">
            <button onclick="checkPredict()" class="px-4 py-1.5 bg-amber-500 hover:bg-amber-600 text-slate-950 font-bold rounded-lg text-xs transition">
              Kiểm tra dự đoán
            </button>
            <div id="predict_fb" class="hidden text-xs font-bold"></div>
          </div>
        </div>
      </div>

      <div class="text-right border-t pt-4 mt-6">
        <button onclick="toggleSectionDone('sec-luyentap')" class="btn-mark px-4 py-2 rounded-xl text-xs font-bold border border-slate-300 bg-slate-100 hover:bg-emerald-600 hover:text-white transition flex items-center gap-1.5 ml-auto">
          <i class="ph-bold ph-check-circle text-base"></i> <span>Đánh dấu đã xem</span>
        </button>
      </div>
    </section>

    <!-- 5. VẬN DỤNG -->
    <section id="sec-vandung" class="study-card bg-white border-2 border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm transition-all duration-300">
      <div class="flex items-center justify-between mb-5 border-b pb-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-purple-100 text-purple-700 flex items-center justify-center font-bold text-xl">
            🌟
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">5. Hoạt động Vận dụng sáng tạo</h2>
            <p class="text-xs text-slate-500">Các bài toán số học đặc biệt và xử lý dữ liệu thực tế</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-4 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-purple-900">Bài toán 1: Kiểm tra số đối xứng Palindrom (SBT 21.13)</div>
          <p class="text-slate-700">
            Số Palindrom là số đọc xuôi hay ngược đều bằng nhau (ví dụ: 121, 135531). Viết chương trình kiểm tra một số có phải Palindrom.
          </p>
          <button onclick="toggleAnswerApp('app-solution-1')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-code"></i> <span>Xem mã nguồn Python</span>
          </button>
          <div id="app-solution-1" class="hidden p-3 rounded-lg bg-slate-900 text-emerald-400 font-mono text-xs space-y-1">
            <div>n = int(input("Nhập số tự nhiên n: "))</div>
            <div>so_dao = 0; tam = n</div>
            <div>while tam > 0:</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;so_dao = so_dao * 10 + tam % 10</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;tam = tam // 10</div>
            <div>if so_dao == n:</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;print(n, "là số Palindrom")</div>
            <div>else:</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;print(n, "không phải là số Palindrom")</div>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-purple-900">Bài toán 2: Tìm số tự nhiên i nhỏ nhất để tổng nghịch đảo >= 2 (SBT 21.6)</div>
          <p class="text-slate-700">
            Tìm số tự nhiên i nhỏ nhất sao cho: <code>S = 1 + 1/2 + 1/3 + ... + 1/i &gt;= 2</code>.
          </p>
          <button onclick="toggleAnswerApp('app-solution-2')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-code"></i> <span>Xem mã nguồn Python</span>
          </button>
          <div id="app-solution-2" class="hidden p-3 rounded-lg bg-slate-900 text-emerald-400 font-mono text-xs space-y-1">
            <div>S = 0; i = 0</div>
            <div>while S < 2:</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;i += 1</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;S += 1 / i</div>
            <div>print("Số tự nhiên i nhỏ nhất là:", i, "với tổng S =", S)</div>
          </div>
        </div>
      </div>

      <div class="text-right border-t pt-4 mt-6">
        <button onclick="toggleSectionDone('sec-vandung')" class="btn-mark px-4 py-2 rounded-xl text-xs font-bold border border-slate-300 bg-slate-100 hover:bg-emerald-600 hover:text-white transition flex items-center gap-1.5 ml-auto">
          <i class="ph-bold ph-check-circle text-base"></i> <span>Đánh dấu đã xem</span>
        </button>
      </div>
    </section>

    <!-- 6. TÓM TẮT CỐT LÕI -->
    <section id="sec-tomtat" class="study-card bg-white border-2 border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm transition-all duration-300">
      <div class="flex items-center justify-between mb-5 border-b pb-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-xl">
            📌
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">6. Tóm tắt kiến thức cốt lõi (Ghi nhớ vàng)</h2>
            <p class="text-xs text-slate-500">Các quy tắc cú pháp cần khắc sâu</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs">
        <div class="p-4 rounded-xl bg-emerald-50/60 border border-emerald-200 space-y-2">
          <span class="font-bold text-emerald-900 text-sm">1. Lệnh lặp while</span>
          <p class="text-slate-700">
            • Lặp theo điều kiện, không biết trước số lần.<br>
            • Điều kiện kiểm tra trước mỗi lần lặp.<br>
            • Thân vòng lặp BẮT BUỘC có lệnh cập nhật biến để tránh lặp vô tận.
          </p>
        </div>

        <div class="p-4 rounded-xl bg-blue-50/60 border border-blue-200 space-y-2">
          <span class="font-bold text-blue-900 text-sm">2. Ba cấu trúc nền tảng</span>
          <p class="text-slate-700">
            • Cấu trúc tuần tự (từng bước).<br>
            • Cấu trúc rẽ nhánh (if - else).<br>
            • Cấu trúc lặp (for, while). Mọi thuật toán đều xây dựng từ 3 cấu trúc này.
          </p>
        </div>
      </div>

      <div class="text-right border-t pt-4 mt-6">
        <button onclick="toggleSectionDone('sec-tomtat')" class="btn-mark px-4 py-2 rounded-xl text-xs font-bold border border-slate-300 bg-slate-100 hover:bg-emerald-600 hover:text-white transition flex items-center gap-1.5 ml-auto">
          <i class="ph-bold ph-check-circle text-base"></i> <span>Đánh dấu đã xem</span>
        </button>
      </div>
    </section>

    <!-- 7. ĐÁNH GIÁ TRẮC NGHIỆM -->
    <section id="sec-danhgia" class="study-card bg-white border-2 border-slate-200 rounded-2xl p-6 md:p-8 shadow-sm transition-all duration-300">
      <div class="flex items-center justify-between mb-5 border-b pb-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-xl">
            📝
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">7. Đánh giá kiểm tra trắc nghiệm (Chuẩn GDPT 2018)</h2>
            <p class="text-xs text-slate-500">Đầy đủ 3 dạng: Trắc nghiệm 4 lựa chọn, Đúng/Sai đa ý và Câu hỏi ngắn</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <!-- DẠNG 1: 4 LỰA CHỌN -->
      <div class="space-y-4 text-xs md:text-sm">
        <div class="flex items-center justify-between">
          <h3 class="font-bold text-slate-900 text-sm">Dạng 1: Trắc nghiệm 4 lựa chọn (Nhiều lựa chọn)</h3>
          <span id="d1-score" class="text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
            Điểm: 0/4
          </span>
        </div>

        <!-- Câu 1 -->
        <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <p class="font-semibold text-slate-800">Câu 1: Câu lệnh while kết thúc việc lặp khi nào?</p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q1" value="A"> <span>A. Khi điều kiện nhận giá trị True</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q1" value="B"> <span>B. Khi điều kiện nhận giá trị False</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q1" value="C"> <span>C. Sau đúng 10 lần lặp</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q1" value="D"> <span>D. Khi biến đếm vượt quá 100</span>
            </label>
          </div>
          <div id="d1_q1_fb" class="hidden"></div>
        </div>

        <!-- Câu 2 -->
        <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <p class="font-semibold text-slate-800">Câu 2: Phím tắt nào dùng để ngắt chương trình khi bị treo vòng lặp vô tận trong Python?</p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q2" value="A"> <span>A. Ctrl + Z</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q2" value="B"> <span>B. Ctrl + C</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q2" value="C"> <span>C. Alt + F4</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q2" value="D"> <span>D. Shift + Delete</span>
            </label>
          </div>
          <div id="d1_q2_fb" class="hidden"></div>
        </div>

        <!-- Câu 3 -->
        <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <p class="font-semibold text-slate-800">Câu 3: Đoạn mã: <code>i = 1; while i &lt; 4: print(i, end=" "); i += 1</code> in ra kết quả gì?</p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q3" value="A"> <span>A. 1 2 3 4</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q3" value="B"> <span>B. 1 2 3</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q3" value="C"> <span>C. 0 1 2 3</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q3" value="D"> <span>D. 2 3 4</span>
            </label>
          </div>
          <div id="d1_q3_fb" class="hidden"></div>
        </div>

        <!-- Câu 4 -->
        <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <p class="font-semibold text-slate-800">Câu 4: Ba cấu trúc điều khiển cơ bản trong lập trình gồm những cấu trúc nào?</p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q4" value="A"> <span>A. Tuần tự, Rẽ nhánh, Lặp</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q4" value="B"> <span>B. Nhập, Xuất, Tính toán</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q4" value="C"> <span>C. Khởi tạo, Thân chương trình, Kết thúc</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q4" value="D"> <span>D. Số nguyên, Số thực, Xâu kí tự</span>
            </label>
          </div>
          <div id="d1_q4_fb" class="hidden"></div>
        </div>

        <button onclick="gradeD1()" class="px-4 py-2 bg-emerald-600 hover:bg-emerald-500 text-white font-bold rounded-xl text-xs transition">
          Chấm điểm Dạng 1
        </button>
      </div>

      <!-- DẠNG 2: ĐÚNG / SAI CHUẨN GDPT 2018 -->
      <div class="space-y-4 pt-6 border-t mt-6 text-xs md:text-sm">
        <div class="flex items-center justify-between">
          <h3 class="font-bold text-slate-900 text-sm">Dạng 2: Câu hỏi Đúng / Sai (Quy chuẩn đánh giá năng lực GDPT 2018)</h3>
          <span id="d2-score" class="text-xs bg-blue-100 text-blue-800 font-bold px-2.5 py-1 rounded-full">
            Điểm: 0 điểm
          </span>
        </div>
        <p class="text-xs text-slate-600">Thang điểm: Đúng 1 ý: 0.1 đ | Đúng 2 ý: 0.25 đ | Đúng 3 ý: 0.5 đ | Đúng 4 ý: 1.0 đ</p>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <p class="font-semibold text-slate-900">
            Cho đoạn chương trình Python sau:
          </p>
          <div class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            n = 100<br>
            dem = 0<br>
            while n &gt; 0:<br>
            &nbsp;&nbsp;&nbsp;&nbsp;dem += 1<br>
            &nbsp;&nbsp;&nbsp;&nbsp;n = n // 10
          </div>
          <p class="text-xs text-slate-600">Xét tính đúng/sai của các nhận định dưới đây:</p>

          <div class="space-y-2">
            <div class="flex items-center justify-between p-2 bg-white rounded-lg border border-slate-200">
              <span class="text-xs">a) Vòng lặp while trên thực hiện đúng 3 lần lặp.</span>
              <div class="flex items-center gap-3">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_a" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_a" value="S"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2 bg-white rounded-lg border border-slate-200">
              <span class="text-xs">b) Giá trị cuối cùng của biến <code>dem</code> là 3 (chính là số chữ số của 100).</span>
              <div class="flex items-center gap-3">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_b" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_b" value="S"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2 bg-white rounded-lg border border-slate-200">
              <span class="text-xs">c) Nếu xóa bỏ dòng lệnh <code>n = n // 10</code>, chương trình sẽ báo lỗi SyntaxError.</span>
              <div class="flex items-center gap-3">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_c" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_c" value="S"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2 bg-white rounded-lg border border-slate-200">
              <span class="text-xs">d) Mọi câu lệnh for lặp với dãy range đều có thể chuyển thành câu lệnh while tương đương.</span>
              <div class="flex items-center gap-3">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_d" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_d" value="S"> Sai</label>
              </div>
            </div>
          </div>
          <div id="d2_q1_fb" class="hidden"></div>
          <button onclick="gradeD2()" class="px-4 py-2 bg-blue-600 hover:bg-blue-500 text-white font-bold rounded-xl text-xs transition">
            Chấm điểm Dạng 2
          </button>
        </div>
      </div>

      <!-- DẠNG 3: TRẢ LỜI NGẮN -->
      <div class="space-y-4 pt-6 border-t mt-6 text-xs md:text-sm">
        <h3 class="font-bold text-slate-900 text-sm">Dạng 3: Câu hỏi Trả lời ngắn / Viết mã lệnh</h3>
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <p class="font-semibold text-slate-800">
            Câu hỏi: Em hãy viết điều kiện dừng của vòng lặp while để nhập số nguyên <code>x</code> từ bàn phím cho tới khi người dùng nhập vào số 0 thì dừng lại.
          </p>
          <button onclick="toggleD3Answer()" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem đáp án mẫu</span>
          </button>
          <div id="d3_answer" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs font-mono">
            while x != 0: (hoặc while x > 0: nếu chỉ nhập số dương)
          </div>
        </div>
      </div>

      <div class="text-right border-t pt-4 mt-6">
        <button onclick="toggleSectionDone('sec-danhgia')" class="btn-mark px-4 py-2 rounded-xl text-xs font-bold border border-slate-300 bg-slate-100 hover:bg-emerald-600 hover:text-white transition flex items-center gap-1.5 ml-auto">
          <i class="ph-bold ph-check-circle text-base"></i> <span>Đánh dấu đã xem</span>
        </button>
      </div>
    </section>

    <!-- 8. BÀI TẬP VỀ NHÀ (SBT TOÀN BỘ 14 CÂU CÓ LỜI GIẢI TÁC GIẢ) -->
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
                14 BÀI TẬP (21.1 - 21.14)
              </span>
            </div>
            <p class="text-xs text-slate-500">Kèm hướng dẫn thuật toán & mã nguồn Python chuẩn xác (Trang 113 - 117 SBT)</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-4">
        
        <!-- Bài 21.1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 21.1: Cho hai đoạn chương trình sau, xác định kết quả in và thời điểm kết thúc:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 43-44</span>
          </div>
          <div class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            a) i = 1; while i &lt; 5: print(1/(i + 2), end=" "); i = i + 1<br>
            b) i = 5; while i &lt; 5: print(1/(i + 2), end=" "); i = i + 1
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_1')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_1" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>a)</strong> Lần lượt in ra các giá trị xấp xỉ của 1/3, 1/4, 1/5, 1/6 trên cùng dòng. Quá trình dừng lại khi i = 5.</p>
            <p><strong>b)</strong> Chương trình không in ra gì và kết thúc ngay lập tức vì điều kiện <code>i &lt; 5</code> (5 &lt; 5) nhận giá trị False ngay từ đầu.</p>
          </div>
        </div>

        <!-- Bài 21.2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 21.2: Đoạn chương trình sau thực hiện công việc gì và khi nào vòng lặp kết thúc?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 44</span>
          </div>
          <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">x = 1
while x > 0:
    x = int(input("Thu nhập của hộ tiếp theo: "))</pre>
          <button onclick="toggleSbtAnswer('sbt_ans_2')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_2" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <p>Chương trình thực hiện việc nhập dữ liệu thu nhập của các hộ gia đình từ bàn phím. Quá trình lặp kết thúc khi người dùng nhập vào một giá trị nhỏ hơn hoặc bằng 0 (x &lt;= 0).</p>
          </div>
        </div>

        <!-- Bài 21.3 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 21.3: So sánh kết quả thực hiện của 2 đoạn chương trình tính tổng từ 1 đến 10:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 44</span>
          </div>
          <p class="text-slate-700">Đoạn a dùng vòng for <code>range(1, 11)</code>; Đoạn b dùng while <code>i &lt; 11</code>.</p>
          <button onclick="toggleSbtAnswer('sbt_ans_3')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_3" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <p>Cả hai đoạn chương trình đều tính và in ra màn hình tổng các số tự nhiên từ 1 đến 10 (kết quả <code>s = 55</code>).</p>
          </div>
        </div>

        <!-- Bài 21.4 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 21.4: Dùng lệnh lặp while để thay thế câu lệnh for tính tổng bình phương từ 5 đến 10:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 44</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_4')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_4" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">s = 0
i = 5
while i &lt; 11:
    s = s + i*i
    i = i + 1
print(s)</pre>
          </div>
        </div>

        <!-- Bài 21.5 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 21.5: Nêu cách thay thế câu lệnh for dạng tổng quát bằng nhóm câu lệnh while tương ứng:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 44</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_5')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_5" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">&lt;biến&gt; = gia_tri1
while &lt;biến&gt; &lt; gia_tri2:
    &lt;khối lệnh&gt;
    &lt;biến&gt; = &lt;biến&gt; + 1</pre>
          </div>
        </div>

        <!-- Bài 21.6 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 21.6: Tìm số tự nhiên i nhỏ nhất sao cho tổng: s = 1 + 1/2 + 1/3 + ... + 1/i >= 2.</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 45</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_6')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_6" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">s = 0; i = 0
while s &lt; 2:
    i += 1
    s += 1/i
print("Giá trị i cần tìm =", i)</pre>
            <p class="mt-1 text-slate-600">(Kết quả là <strong>i = 4</strong> vì 1 + 1/2 + 1/3 + 1/4 = 25/12 ≈ 2.0833 >= 2).</p>
          </div>
        </div>

        <!-- Bài 21.7 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 21.7: Đếm xem trong 100 số tự nhiên đầu tiên (1..100) có bao nhiêu số chia hết cho 5 hoặc chia 3 dư 1:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 45</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_7')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_7" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">dem = 0; i = 1
while i &lt;= 100:
    if (i % 5 == 0) or (i % 3 == 1):
        dem += 1
    i += 1
print("Số các số cần tìm =", dem)</pre>
          </div>
        </div>

        <!-- Bài 21.8 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 21.8: Sử dụng câu lệnh while để giải bài toán Vừa gà vừa chó (36 con, 100 chân):</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 45</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_8')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_8" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">k = 0
while k &lt;= 36:
    if (k * 2 + (36 - k) * 4 == 100):
        print("Số gà là:", k)
        print("Số chó là:", 36 - k)
    k += 1</pre>
          </div>
        </div>

        <!-- Bài 21.9 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 21.9: Viết chương trình tính tổng các chữ số của một số tự nhiên n nhập từ bàn phím:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 45</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_9')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_9" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">n = int(input("Nhập số nguyên dương n: "))
tong = 0; tam = n
while tam > 0:
    tong += tam % 10
    tam = tam // 10
print("Tổng các chữ số của", n, "là:", tong)</pre>
          </div>
        </div>

        <!-- Bài 21.10 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 21.10: In các số từ 1 đến 100 thành bảng gồm 10 hàng, mỗi hàng 10 số bằng vòng lặp while:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 45</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_10')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_10" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">i = 0
while i &lt; 10:
    j = 1
    while j &lt;= 10:
        print(i * 10 + j, end="\\t")
        j += 1
    print()
    i += 1</pre>
          </div>
        </div>

        <!-- Bài 21.11 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 21.11: Chương trình khảo sát thu nhập hộ gia đình (kết thúc khi nhập 0), tính số hộ nghèo (&lt; 20 triệu) và thu nhập bình quân:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 45</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_11')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_11" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">so_ho = 0; so_ho_ngheo = 0
tong_thunhap = 0; tong_thunhap_ngheo = 0
thunhap = float(input("Thu nhập hộ (triệu đồng, nhập 0 dừng): "))
while thunhap > 0:
    so_ho += 1
    tong_thunhap += thunhap
    if thunhap &lt; 20:
        so_ho_ngheo += 1
        tong_thunhap_ngheo += thunhap
    thunhap = float(input("Thu nhập hộ tiếp theo: "))
if so_ho > 0:
    print("Tổng số hộ khảo sát:", so_ho, "- Bình quân:", tong_thunhap/so_ho)
    if so_ho_ngheo > 0:
        print("Số hộ nghèo:", so_ho_ngheo, "- Bình quân hộ nghèo:", tong_thunhap_ngheo/so_ho_ngheo)</pre>
          </div>
        </div>

        <!-- Bài 21.12 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 21.12: Chỉ ra các khối lệnh tương ứng với 3 cấu trúc lập trình cơ bản trong bài toán khảo sát thu nhập:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 45</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_12')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_12" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p>• <strong>Cấu trúc tuần tự:</strong> Các câu lệnh gán khởi tạo giá trị ban đầu trước vòng lặp và câu lệnh in kết quả cuối cùng.</p>
            <p>• <strong>Cấu trúc lặp:</strong> Câu lệnh <code>while thunhap &gt; 0:</code> điều khiển việc lặp lại nhập liệu.</p>
            <p>• <strong>Cấu trúc rẽ nhánh:</strong> Câu lệnh <code>if thunhap &lt; 20:</code> kiểm tra điều kiện để phân loại hộ nghèo.</p>
          </div>
        </div>

        <!-- Bài 21.13 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 21.13: Kiểm tra một số tự nhiên n có phải số Palindrom (số đối xứng) hay không:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 45</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_13')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_13" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">n = int(input("Nhập số tự nhiên n: "))
so_dao = 0; k = n
while k > 0:
    so_dao = so_dao * 10 + k % 10
    k = k // 10
if so_dao == n:
    print(n, "là số Palindrom")
else:
    print(n, "không phải là số Palindrom")</pre>
          </div>
        </div>

        <!-- Bài 21.14 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 21.14: Tìm số hoàn hảo (Perfect Number) đầu tiên lớn hơn số tự nhiên n cho trước:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 45</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_14')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_14" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">n = int(input("Nhập n: "))
tim_thay = False
s = n + 1
while not tim_thay:
    tong_uoc = 0
    for i in range(1, s // 2 + 1):
        if s % i == 0:
            tong_uoc += i
    if tong_uoc == s:
        tim_thay = True
        print("Số hoàn hảo đầu tiên lớn hơn", n, "là:", s)
    else:
        s += 1</pre>
          </div>
        </div>

      </div>

      <div class="text-right border-t pt-4 mt-6">
        <button onclick="toggleSectionDone('sec-sbt')" class="btn-mark px-4 py-2 rounded-xl text-xs font-bold border border-slate-300 bg-slate-100 hover:bg-emerald-600 hover:text-white transition flex items-center gap-1.5 ml-auto">
          <i class="ph-bold ph-check-circle text-base"></i> <span>Đánh dấu đã xem</span>
        </button>
      </div>
    </section>

  </main>

  <!-- FOOTER TRANG WEB -->
  <footer class="bg-slate-900 text-slate-400 text-xs py-8 mt-12 border-t border-slate-800">
    <div class="max-w-5xl mx-auto px-4 flex flex-col md:flex-row items-center justify-between gap-4">
      <div class="flex items-center gap-2">
        <span class="text-lg">👨‍🏫</span>
        <span class="font-bold text-slate-200">VietTeach - Nền tảng học liệu Tin học GDPT 2018</span>
      </div>
      <div>
        Phát triển môn Tin học 10 (Bộ sách Kết nối tri thức với cuộc sống) • Chủ đề 5: Lập trình Python
      </div>
    </div>
  </footer>

  <!-- SCRIPT XỬ LÝ TƯƠNG TÁC TOÀN BÀI -->
  <script>
    // 1. Quản lý trạng thái hoàn thành và thanh tiến độ (8 mục)
    const completedSections = new Set();
    const totalSections = 8;

    function toggleSectionDone(secId) {
      const section = document.getElementById(secId);
      const btn = section.querySelector('.btn-mark');
      const badge = section.querySelector('.status-badge');

      if (completedSections.has(secId)) {
        completedSections.delete(secId);
        section.classList.remove('section-completed');
        if (badge) badge.classList.add('hidden');
        if (btn) {
          btn.innerHTML = '<i class="ph-bold ph-check-circle text-base"></i> <span>Đánh dấu đã xem</span>';
          btn.classList.remove('bg-emerald-600', 'text-white');
          btn.classList.add('bg-slate-100', 'text-slate-700');
        }
      } else {
        completedSections.add(secId);
        section.classList.add('section-completed');
        if (badge) badge.classList.remove('hidden');
        if (btn) {
          btn.innerHTML = '<i class="ph-bold ph-check text-base"></i> <span>Đã hoàn thành</span>';
          btn.classList.remove('bg-slate-100', 'text-slate-700');
          btn.classList.add('bg-emerald-600', 'text-white');
        }
      }

      const percent = Math.round((completedSections.size / totalSections) * 100);
      document.getElementById('progress-bar').style.width = percent + '%';
      document.getElementById('progress-text').textContent = percent + '%';
    }

    // 2. Chấm điểm Khởi động
    function checkWarmup() {
      const sel = document.querySelector('input[name="warmup_q"]:checked');
      const fb = document.getElementById('warmup_fb');
      fb.classList.remove('hidden');
      if (sel && sel.value === 'B') {
        fb.className = "text-xs font-bold text-emerald-700";
        fb.innerHTML = "✅ Chính xác! Câu lệnh while giúp lặp theo điều kiện khi chưa biết trước số lần lặp.";
      } else {
        fb.className = "text-xs font-bold text-rose-600";
        fb.innerHTML = "❌ Chưa chính xác. Đáp án đúng là B (Câu lệnh lặp while).";
      }
    }

    // 3. Trình giả lập Python Shell
    const simTerminal = document.getElementById('sim-terminal');
    const simInput = document.getElementById('sim-input');

    if (simInput) {
      simInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') runSimCommand();
      });
    }

    function insertSample(cmd) {
      simInput.value = cmd;
      runSimCommand();
    }

    function clearTerminal() {
      simTerminal.innerHTML = '<div class="text-slate-500">Python 3.10.8 Shell (Terminal cleared). Type commands below:</div>';
    }

    function runSimCommand() {
      const cmd = simInput.value.trim();
      if (!cmd) return;

      const cmdLine = document.createElement('div');
      cmdLine.className = 'text-emerald-400 font-mono';
      cmdLine.textContent = '>>> ' + cmd;
      simTerminal.appendChild(cmdLine);

      const outLine = document.createElement('div');
      outLine.className = 'text-slate-100 pl-4 font-mono';

      try {
        if (cmd.includes('tách số')) {
          outLine.textContent = '5 1234';
        } else if (cmd.includes('tổng chữ số')) {
          outLine.textContent = '15 (1 + 2 + 3 + 4 + 5 = 15)';
        } else if (cmd.includes('tìm i nhỏ nhất')) {
          outLine.textContent = 'i = 4 (S = 2.0833 >= 2)';
        } else {
          outLine.textContent = 'VietTeach Simulated Execution: OK';
        }
      } catch (err) {
        outLine.className = 'text-rose-400 pl-4 font-mono';
        outLine.textContent = 'SyntaxError';
      }

      simTerminal.appendChild(outLine);
      simTerminal.scrollTop = simTerminal.scrollHeight;
      simInput.value = '';
    }

    // 4. Ghép cặp Nối cột
    let selectedLeft = null;
    let pairedCount = 0;
    const totalPairs = 5;

    document.querySelectorAll('.match-left').forEach(el => {
      el.addEventListener('click', () => {
        if (el.classList.contains('match-paired')) return;
        document.querySelectorAll('.match-left').forEach(l => l.classList.remove('match-selected'));
        el.classList.add('match-selected');
        selectedLeft = el.getAttribute('data-id');
      });
    });

    document.querySelectorAll('.match-right').forEach(el => {
      el.addEventListener('click', () => {
        if (el.classList.contains('match-paired') || !selectedLeft) return;
        const rightId = el.getAttribute('data-id');
        const leftEl = document.querySelector(`.match-left[data-id="${selectedLeft}"]`);
        const fb = document.getElementById('match-feedback');

        if (selectedLeft === rightId) {
          leftEl.classList.remove('match-selected');
          leftEl.classList.add('match-paired');
          leftEl.innerHTML += ' <i class="ph-bold ph-check text-white"></i>';
          el.classList.add('match-paired');
          el.innerHTML = '<i class="ph-bold ph-check text-white mr-1.5"></i> ' + el.innerHTML;
          pairedCount++;
          document.getElementById('match-score').textContent = `${pairedCount}/${totalPairs} Cặp`;
          selectedLeft = null;

          if (pairedCount === totalPairs) {
            fb.classList.remove('hidden');
            fb.className = "p-3 rounded-xl text-xs font-bold bg-emerald-100 text-emerald-900 border border-emerald-300";
            fb.innerHTML = "🎉 Xuất sắc! Bạn đã ghép nối chính xác 100% tất cả các khái niệm về vòng lặp while!";
          }
        } else {
          fb.classList.remove('hidden');
          fb.className = "p-3 rounded-xl text-xs font-bold bg-rose-100 text-rose-900 border border-rose-300";
          fb.innerHTML = "❌ Chưa chính xác, hãy đọc kĩ lại chức năng và thử lại nhé!";
          setTimeout(() => fb.classList.add('hidden'), 2500);
        }
      });
    });

    // 5. Kiểm tra điền từ khuyết
    function checkFillBlanks() {
      const inputs = document.querySelectorAll('.blank-input');
      let allCorrect = true;
      inputs.forEach(inp => {
        const val = inp.value.trim().toLowerCase();
        const expected = inp.getAttribute('data-ans').trim().toLowerCase();
        if (val === expected) {
          inp.classList.remove('blank-wrong');
          inp.classList.add('blank-correct');
        } else {
          inp.classList.remove('blank-correct');
          inp.classList.add('blank-wrong');
          allCorrect = false;
        }
      });
      const fb = document.getElementById('fill-feedback');
      fb.classList.remove('hidden');
      if (allCorrect) {
        fb.className = "text-xs font-bold text-emerald-700";
        fb.textContent = "🎉 Hoàn hảo! Bạn đã điền chính xác cú pháp vòng lặp while!";
      } else {
        fb.className = "text-xs font-bold text-rose-600";
        fb.textContent = "❌ Có chỗ chưa chính xác. Bạn hãy kiểm tra lại nhé!";
      }
    }

    // 6. Kiểm tra dự đoán output
    function checkPredict() {
      const sel = document.querySelector('input[name="predict_q"]:checked');
      const fb = document.getElementById('predict_fb');
      fb.classList.remove('hidden');
      if (sel && sel.value === 'B') {
        fb.className = "text-xs font-bold text-emerald-700";
        fb.innerHTML = "✅ Chính xác! Ban đầu i = 5, điều kiện 5 < 5 là False nên vòng lặp kết thúc ngay mà không in gì.";
      } else {
        fb.className = "text-xs font-bold text-rose-600";
        fb.innerHTML = "❌ Chưa đúng! Đáp án đúng là B (Không in gì cả).";
      }
    }

    // 7. Xem đáp án vận dụng
    function toggleAnswerApp(appId) {
      const el = document.getElementById(appId);
      if (el) el.classList.toggle('hidden');
    }

    // 8. Chấm điểm Trắc nghiệm Dạng 1
    const d1_answers = {"d1_q1": "B", "d1_q2": "B", "d1_q3": "B", "d1_q4": "A"};
    const d1_exps = {
      "d1_q1": "while lặp chừng nào điều kiện còn True và dừng ngay khi điều kiện False.",
      "d1_q2": "Ctrl + C gửi tín hiệu KeyboardInterrupt ngắt chương trình bị treo.",
      "d1_q3": "i nhận lần lượt 1, 2, 3 và dừng khi i = 4.",
      "d1_q4": "Ba cấu trúc cơ bản là Tuần tự, Rẽ nhánh và Lặp."
    };

    function gradeD1() {
      let score = 0;
      for (const [q, correct] of Object.entries(d1_answers)) {
        const selected = document.querySelector(`input[name="${q}"]:checked`);
        const fb = document.getElementById(`${q}_fb`);
        if (fb) fb.classList.remove('hidden');

        if (selected && selected.value === correct) {
          score += 1;
          if (fb) {
            fb.className = "text-xs mt-2 font-medium text-emerald-700";
            fb.innerHTML = `✅ Đúng! (${d1_exps[q]})`;
          }
        } else {
          if (fb) {
            fb.className = "text-xs mt-2 font-medium text-rose-700";
            fb.innerHTML = `❌ Chưa đúng. Đáp án đúng là <strong>${correct}</strong>. (${d1_exps[q]})`;
          }
        }
      }
      document.getElementById('d1-score').textContent = `Điểm: ${score}/${Object.keys(d1_answers).length}`;
    }

    // 9. Chấm điểm Đúng/Sai Dạng 2
    const d2_answers = {"d2_q1_a": "D", "d2_q1_b": "D", "d2_q1_c": "S", "d2_q1_d": "D"};

    function gradeD2() {
      let correctCount = 0;
      for (const [sid, ans] of Object.entries(d2_answers)) {
        const sel = document.querySelector(`input[name="${sid}"]:checked`);
        if (sel && sel.value === ans) {
          correctCount++;
        }
      }
      let score = 0;
      if (correctCount === 1) score = 0.1;
      else if (correctCount === 2) score = 0.25;
      else if (correctCount === 3) score = 0.5;
      else if (correctCount === 4) score = 1.0;

      const fb = document.getElementById('d2_q1_fb');
      if (fb) {
        fb.classList.remove('hidden');
        fb.className = "text-xs mt-2 font-medium text-emerald-800 bg-emerald-50 p-2.5 rounded-xl border border-emerald-200";
        fb.innerHTML = `Bạn trả lời đúng <strong>${correctCount}/4 ý</strong>. Điểm đạt được: <strong>${score} điểm</strong>.<br><span class="text-[11px] text-slate-600">Giải thích: Xóa dòng n = n // 10 sẽ khiến biến n không đổi (n = 100 > 0) dẫn tới lỗi vòng lặp vô tận chứ không phải lỗi cú pháp SyntaxError.</span>`;
      }
      document.getElementById('d2-score').textContent = `Điểm: ${score} điểm`;
    }

    // 10. Xem đáp án Dạng 3 & SBT
    function toggleD3Answer() {
      document.getElementById('d3_answer').classList.toggle('hidden');
    }

    function toggleSbtAnswer(ansId) {
      const el = document.getElementById(ansId);
      if (el) el.classList.toggle('hidden');
    }
  </script>
</body>
</html>
'''
    out_dir = r"D:\GitHub\VietTeach\lessons\lop-10"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "bai-21-cau-lenh-lap-while.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Da tao thanh cong file HTML tai: {out_path}")

if __name__ == "__main__":
    generate_html()
