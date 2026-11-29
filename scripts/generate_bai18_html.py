# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 18: Các lệnh vào ra đơn giản
Bao gồm đầy đủ 8 mục sư phạm, trình giả lập terminal, bài tập ghép cặp, điền khuyết,
trắc nghiệm 3 dạng chuẩn BGD, và Mục 8 chứa toàn bộ 11 bài tập SBT kèm đáp án tác giả.
"""

import os

def generate_html():
    html_content = '''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Môn Tin học 10 - Bài 18: Các lệnh vào ra đơn giản | VietTeach</title>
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
        <h1 class="text-sm font-bold text-white uppercase tracking-tight truncate">BÀI 18: Các lệnh vào ra đơn giản</h1>
        <div class="flex items-center justify-center gap-2 mt-1">
          <div class="w-32 bg-white/20 rounded-full h-1.5 overflow-hidden">
            <div id="progress-bar" class="bg-amber-400 h-1.5 rounded-full transition-all duration-300" style="width: 0%"></div>
          </div>
          <span id="progress-text" class="text-[10px] font-bold text-amber-300">0%</span>
        </div>
      </div>

      <!-- Right: Action Buttons & Navigation -->
      <div class="flex items-center gap-2">
        <a href="bai-17-bien-va-lenh-gan.html" class="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-white/10 hover:bg-white/20 text-xs font-semibold text-white transition"><i class="ph-bold ph-arrow-left"></i> <span class="hidden sm:inline">Bài 17</span></a>
        <a href="../../index.html" class="px-3 py-1.5 rounded-xl bg-white/10 hover:bg-white/20 text-xs font-semibold text-white transition flex items-center gap-1" title="Xem danh mục bài học">
          <i class="ph-bold ph-squares-four"></i> <span class="hidden sm:inline">Mục lục</span>
        </a>
        <a href="bai-19-cau-lenh-re-nhanh-if.html" class="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-slate-950 text-xs font-bold transition shadow-sm"><span class="hidden sm:inline">Bài 19</span> <i class="ph-bold ph-arrow-right"></i></a>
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
          <i class="ph-bold ph-package"></i> BỘ HỌC LIỆU BÀI 18
        </span>
        <span class="text-emerald-100">Gồm Kế hoạch bài dạy Word 5512, Slide PowerPoint 16:9 đồng bộ và 11 bài tập SBT</span>
      </div>
      <div class="flex items-center gap-2">
        <a href="bai-18-cac-lenh-vao-ra-don-gian.docx" download class="inline-flex items-center gap-1.5 bg-blue-600 hover:bg-blue-500 text-white font-bold px-3 py-1.5 rounded-lg transition shadow-sm">
          <i class="ph-bold ph-file-doc"></i> Tải Giáo án Word (.docx)
        </a>
        <a href="bai-18-cac-lenh-vao-ra-don-gian.pptx" download class="inline-flex items-center gap-1.5 bg-orange-600 hover:bg-orange-500 text-white font-bold px-3 py-1.5 rounded-lg transition shadow-sm">
          <i class="ph-bold ph-presentation"></i> Tải Slide PowerPoint (.pptx)
        </a>
        <a href="../../mindmaps/lop-10/bai-18.md" target="_blank" class="inline-flex items-center gap-1.5 bg-emerald-700 hover:bg-emerald-600 text-emerald-100 font-bold px-3 py-1.5 rounded-lg transition">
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
            <li>Hiểu chức năng và cú pháp lệnh <code>print()</code> cùng các tham số mở rộng <code>sep</code> và <code>end</code>.</li>
            <li>Biết cách sử dụng lệnh <code>input()</code> để nhận dữ liệu từ bàn phím.</li>
            <li>Hiểu rõ giá trị trả về của <code>input()</code> luôn là xâu kí tự và biết cách ép kiểu dữ liệu bằng <code>int()</code>, <code>float()</code>, <code>str()</code>.</li>
            <li>Thành thạo các phép toán số học: <code>+</code>, <code>-</code>, <code>*</code>, <code>/</code>, <code>//</code>, <code>%</code>, <code>**</code>.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-blue-700 flex items-center gap-1.5">
            <i class="ph-bold ph-lightning"></i> Về năng lực
          </div>
          <ul class="list-disc pl-4 space-y-1 text-slate-600">
            <li><strong>NLa:</strong> Nhận biết đúng lệnh nhập/xuất và các hàm ép kiểu dữ liệu.</li>
            <li><strong>NLc:</strong> Viết được chương trình tương tác người - máy hoàn chỉnh (nhập tham số, tính toán và xuất kết quả theo mẫu).</li>
            <li><strong>Giải quyết vấn đề:</strong> Vận dụng công thức Heron tính diện tích tam giác và bài toán tính tiền điện tiêu thụ.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-amber-700 flex items-center gap-1.5">
            <i class="ph-bold ph-heart"></i> Về phẩm chất
          </div>
          <ul class="list-disc pl-4 space-y-1 text-slate-600">
            <li>Cẩn thận, tỉ mỉ khi kiểm soát kiểu dữ liệu nhập từ người dùng.</li>
            <li>Ý thức thiết kế giao diện tương tác thân thiện, câu hỏi rõ ràng.</li>
            <li>Chủ động thực hành, tìm hiểu nguyên nhân các lỗi ép kiểu dữ liệu (ValueError).</li>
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
            <p class="text-xs text-slate-500">Tại sao chương trình cần phải tương tác và nhận dữ liệu từ người dùng?</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="p-4 rounded-xl bg-amber-50/70 border border-amber-200 space-y-3 text-xs md:text-sm">
        <p class="font-bold text-amber-900">🤔 Tình huống suy ngẫm:</p>
        <p class="text-slate-700">
          Ở Bài 17, để tính diện tích hình thang ta viết: <code>day_tren = 10; day_duoi = 15; h = 8</code> ngay trong mã nguồn. Mỗi khi muốn tính cho một hình thang mới có kích thước khác, ta lại phải mở code ra để sửa số rồi chạy lại.
        </p>
        <p class="text-slate-700 font-medium">
          Nếu viết phần mềm tính tiền siêu thị cho hàng nghìn khách hàng, ta có thể sửa code cho từng khách hàng như vậy không? Ta cần tính năng gì?
        </p>
        <div class="space-y-2 mt-2">
          <label class="flex items-center gap-2 p-2 bg-white rounded-lg border border-slate-200 cursor-pointer hover:bg-slate-50">
            <input type="radio" name="warmup_q" value="A" class="text-emerald-600 focus:ring-emerald-500">
            <span>A. Không cần thay đổi, mở code ra sửa mỗi khi có khách mua hàng.</span>
          </label>
          <label class="flex items-center gap-2 p-2 bg-white rounded-lg border border-slate-200 cursor-pointer hover:bg-slate-50">
            <input type="radio" name="warmup_q" value="B" class="text-emerald-600 focus:ring-emerald-500">
            <span>B. Chương trình cần dừng lại để hỏi và nhận số liệu do người dùng gõ từ bàn phím khi chạy.</span>
          </label>
          <label class="flex items-center gap-2 p-2 bg-white rounded-lg border border-slate-200 cursor-pointer hover:bg-slate-50">
            <input type="radio" name="warmup_q" value="C" class="text-emerald-600 focus:ring-emerald-500">
            <span>C. Viết sẵn 1 triệu dòng code chứa tất cả các trường hợp có thể xảy ra.</span>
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
            <p class="text-xs text-slate-500">Lệnh xuất print(), Lệnh nhập input(), Ép kiểu và Các phép toán số học</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-6 text-xs md:text-sm">
        
        <!-- 3.1 Hàm print và tham số sep, end -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-900 flex items-center gap-2 text-sm">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white flex items-center justify-center text-xs">3.1</span>
            Lệnh xuất dữ liệu print() và các tham số mở rộng sep, end
          </h3>
          <p class="text-slate-700">
            Hàm <code>print()</code> dùng để hiển thị dữ liệu ra màn hình. Cú pháp mở rộng:
          </p>
          <div class="p-3 bg-slate-900 text-emerald-400 font-mono rounded-lg">
            print(giá_trị_1, giá_trị_2, ..., sep=' ', end='\n')
          </div>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
            <div class="p-3 rounded-lg bg-white border border-slate-200">
              <span class="font-bold text-emerald-700">Tham số sep (Separator):</span>
              <p class="text-slate-600 mt-1">Quy định kí tự phân cách giữa các giá trị khi in. Mặc định là một dấu cách (<code>sep=' '</code>).</p>
              <div class="p-2 bg-slate-100 rounded font-mono text-[11px] mt-2 text-slate-800">
                print(1, 2, 3, sep=' - ')<br>
                <span class="text-emerald-700 font-bold">➔ Kết quả: 1 - 2 - 3</span>
              </div>
            </div>
            <div class="p-3 rounded-lg bg-white border border-slate-200">
              <span class="font-bold text-blue-700">Tham số end (End of line):</span>
              <p class="text-slate-600 mt-1">Quy định kí tự in ở cuối cùng. Mặc định là kí tự xuống dòng (<code>end='\n'</code>).</p>
              <div class="p-2 bg-slate-100 rounded font-mono text-[11px] mt-2 text-slate-800">
                print('Xin', end='_'); print('chào')<br>
                <span class="text-blue-700 font-bold">➔ Kết quả: Xin_chào (không xuống dòng)</span>
              </div>
            </div>
          </div>
        </div>

        <!-- 3.2 Hàm input và Ép kiểu dữ liệu -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-900 flex items-center gap-2 text-sm">
            <span class="w-6 h-6 rounded-lg bg-blue-600 text-white flex items-center justify-center text-xs">3.2</span>
            Lệnh nhập dữ liệu input() và chuyển đổi kiểu (Ép kiểu)
          </h3>
          <p class="text-slate-700">
            Cú pháp: <code>biến = input("Dòng thông báo: ")</code>
          </p>
          <div class="p-3 bg-rose-50 border-l-4 border-rose-500 text-rose-900 rounded-r-lg space-y-1">
            <span class="font-bold flex items-center gap-1.5"><i class="ph-bold ph-warning-circle"></i> NGUYÊN TẮC VÀNG CẦN GHI NHỚ:</span>
            <p>Dữ liệu nhận được từ hàm <code>input()</code> <strong>LUÔN LUÔN là kiểu xâu kí tự (str)</strong>, ngay cả khi người dùng gõ vào các chữ số! Nếu muốn tính toán số học, bắt buộc phải sử dụng các hàm chuyển đổi kiểu dữ liệu:</p>
          </div>

          <div class="overflow-x-auto">
            <table class="w-full text-left border-collapse bg-white rounded-lg border border-slate-200 text-xs">
              <thead class="bg-slate-100 font-bold text-slate-700">
                <tr>
                  <th class="p-2.5 border-b">Hàm chuyển đổi</th>
                  <th class="p-2.5 border-b">Mục đích sử dụng</th>
                  <th class="p-2.5 border-b">Ví dụ mẫu</th>
                  <th class="p-2.5 border-b">Giải thích</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100">
                <tr>
                  <td class="p-2.5 font-mono font-bold text-emerald-700">int(x)</td>
                  <td class="p-2.5">Chuyển sang số nguyên</td>
                  <td class="p-2.5 font-mono">n = int(input("Nhập n: "))</td>
                  <td class="p-2.5">Nhập "15" ➔ n = 15. Nếu gõ "15.5" sẽ báo lỗi <em>ValueError</em>.</td>
                </tr>
                <tr>
                  <td class="p-2.5 font-mono font-bold text-blue-700">float(x)</td>
                  <td class="p-2.5">Chuyển sang số thực</td>
                  <td class="p-2.5 font-mono">r = float(input("Bán kính: "))</td>
                  <td class="p-2.5">Nhập "3.5" ➔ r = 3.5. Nhập "4" ➔ r = 4.0.</td>
                </tr>
                <tr>
                  <td class="p-2.5 font-mono font-bold text-purple-700">str(x)</td>
                  <td class="p-2.5">Chuyển sang xâu kí tự</td>
                  <td class="p-2.5 font-mono">s = str(100)</td>
                  <td class="p-2.5">Chuyển số 100 thành xâu "100" để ghép chuỗi.</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>

        <!-- 3.3 Bảng toán tử số học -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-900 flex items-center gap-2 text-sm">
            <span class="w-6 h-6 rounded-lg bg-purple-600 text-white flex items-center justify-center text-xs">3.3</span>
            Các toán tử số học trong Python
          </h3>
          <div class="grid grid-cols-2 md:grid-cols-4 gap-2 text-xs">
            <div class="p-2.5 bg-white rounded-lg border border-slate-200 text-center">
              <span class="font-mono font-black text-base text-emerald-600">+ / -</span>
              <p class="font-semibold text-slate-700">Cộng & Trừ</p>
              <p class="text-[11px] text-slate-500 font-mono">10 + 3 = 13</p>
            </div>
            <div class="p-2.5 bg-white rounded-lg border border-slate-200 text-center">
              <span class="font-mono font-black text-base text-blue-600">*</span>
              <p class="font-semibold text-slate-700">Phép nhân</p>
              <p class="text-[11px] text-slate-500 font-mono">4 * 5 = 20</p>
            </div>
            <div class="p-2.5 bg-white rounded-lg border border-slate-200 text-center">
              <span class="font-mono font-black text-base text-indigo-600">/</span>
              <p class="font-semibold text-slate-700">Chia thực (float)</p>
              <p class="text-[11px] text-slate-500 font-mono">7 / 2 = 3.5</p>
            </div>
            <div class="p-2.5 bg-white rounded-lg border border-slate-200 text-center">
              <span class="font-mono font-black text-base text-amber-600">//</span>
              <p class="font-semibold text-slate-700">Chia lấy phần nguyên</p>
              <p class="text-[11px] text-slate-500 font-mono">17 // 5 = 3</p>
            </div>
            <div class="p-2.5 bg-white rounded-lg border border-slate-200 text-center">
              <span class="font-mono font-black text-base text-rose-600">%</span>
              <p class="font-semibold text-slate-700">Chia lấy số dư</p>
              <p class="text-[11px] text-slate-500 font-mono">17 % 5 = 2</p>
            </div>
            <div class="p-2.5 bg-white rounded-lg border border-slate-200 text-center">
              <span class="font-mono font-black text-base text-teal-600">**</span>
              <p class="font-semibold text-slate-700">Lũy thừa (Mũ)</p>
              <p class="text-[11px] text-slate-500 font-mono">2 ** 3 = 8</p>
            </div>
            <div class="p-2.5 bg-white rounded-lg border border-slate-200 text-center">
              <span class="font-mono font-black text-base text-cyan-600">x ** 0.5</span>
              <p class="font-semibold text-slate-700">Căn bậc hai</p>
              <p class="text-[11px] text-slate-500 font-mono">16 ** 0.5 = 4.0</p>
            </div>
            <div class="p-2.5 bg-white rounded-lg border border-slate-200 text-center">
              <span class="font-mono font-black text-base text-slate-700">( )</span>
              <p class="font-semibold text-slate-700">Ưu tiên ngoặc</p>
              <p class="text-[11px] text-slate-500 font-mono">(2 + 3) * 4 = 20</p>
            </div>
          </div>
        </div>

        <!-- 3.4 TRÌNH GIẢ LẬP PYTHON SHELL (INTERACTIVE TERMINAL) -->
        <div class="p-4 rounded-xl bg-slate-900 text-white space-y-3">
          <div class="flex items-center justify-between border-b border-slate-700 pb-2">
            <div class="flex items-center gap-2 text-xs font-mono text-emerald-400">
              <i class="ph-bold ph-terminal-window text-base"></i>
              <span>Python 3.10.8 Interactive Shell Simulator (Thử nghiệm lệnh vào ra)</span>
            </div>
            <button onclick="clearTerminal()" class="text-[10px] text-slate-400 hover:text-white px-2 py-0.5 rounded bg-slate-800">
              Xóa màn hình
            </button>
          </div>
          <div id="sim-terminal" class="space-y-1 font-mono text-xs max-h-56 overflow-y-auto p-2 bg-slate-950 rounded-lg">
            <div class="text-slate-500">Python 3.10.8 (main, Oct 2026) [MSC v.1928 64 bit (AMD64)] on win32</div>
            <div class="text-slate-500">Gõ thử các lệnh print() hoặc chọn nút mẫu bên dưới:</div>
          </div>
          <div class="flex flex-wrap items-center gap-2 pt-1 text-xs">
            <span class="text-slate-400 text-[11px]">Lệnh mẫu:</span>
            <button onclick="insertSample('print(\"Hà Nội\", \"Việt Nam\", sep=\" - \")')" class="px-2 py-1 bg-slate-800 hover:bg-slate-700 rounded text-emerald-300 font-mono text-[11px]">
              print(sep=" - ")
            </button>
            <button onclick="insertSample('print(\"A\", end=\" \"); print(\"B\")')" class="px-2 py-1 bg-slate-800 hover:bg-slate-700 rounded text-emerald-300 font-mono text-[11px]">
              print(end=" ")
            </button>
            <button onclick="insertSample('print(17 // 5, 17 % 5)')" class="px-2 py-1 bg-slate-800 hover:bg-slate-700 rounded text-emerald-300 font-mono text-[11px]">
              // và %
            </button>
            <button onclick="insertSample('print(2 ** 4, 25 ** 0.5)')" class="px-2 py-1 bg-slate-800 hover:bg-slate-700 rounded text-emerald-300 font-mono text-[11px]">
              Lũy thừa **
            </button>
          </div>
          <div class="flex items-center gap-2 pt-1">
            <span class="text-emerald-400 font-mono font-bold text-sm">&gt;&gt;&gt;</span>
            <input id="sim-input" type="text" placeholder="Gõ lệnh Python rồi nhấn Enter (ví dụ: print(123*456))" class="flex-1 bg-slate-800 border border-slate-700 rounded-lg px-3 py-1.5 text-xs text-white font-mono focus:outline-none focus:border-emerald-500">
            <button onclick="runSimCommand()" class="px-3 py-1.5 bg-emerald-600 hover:bg-emerald-500 text-white font-bold rounded-lg text-xs transition">
              Chạy
            </button>
          </div>
        </div>

        <!-- 3.5 BÀI TẬP GHÉP CẶP NỐI KHÁI NIỆM (MATCHING PAIRS) -->
        <div class="p-4 rounded-xl bg-emerald-50/60 border border-emerald-200 space-y-3">
          <div class="flex items-center justify-between">
            <h4 class="font-bold text-emerald-950 flex items-center gap-2">
              <i class="ph-bold ph-git-merge text-emerald-700"></i> Thử thách tương tác 1: Ghép cặp Cú pháp & Chức năng
            </h4>
            <span id="match-score" class="text-xs bg-emerald-200 text-emerald-900 font-bold px-2 py-0.5 rounded-full">
              0/5 Cặp
            </span>
          </div>
          <p class="text-xs text-slate-600">Nhấp vào một thẻ ở Cột trái, sau đó nhấp vào thẻ tương ứng ở Cột phải để hoàn thành cặp ghép đúng:</p>
          
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4 pt-2">
            <!-- Cột Trái -->
            <div class="space-y-2">
              <div class="match-left p-2.5 rounded-xl bg-white border-2 border-slate-200 font-mono text-xs cursor-pointer hover:border-emerald-400 transition" data-id="1">
                A. input("Thông báo: ")
              </div>
              <div class="match-left p-2.5 rounded-xl bg-white border-2 border-slate-200 font-mono text-xs cursor-pointer hover:border-emerald-400 transition" data-id="2">
                B. sep = " "
              </div>
              <div class="match-left p-2.5 rounded-xl bg-white border-2 border-slate-200 font-mono text-xs cursor-pointer hover:border-emerald-400 transition" data-id="3">
                C. end = "\n"
              </div>
              <div class="match-left p-2.5 rounded-xl bg-white border-2 border-slate-200 font-mono text-xs cursor-pointer hover:border-emerald-400 transition" data-id="4">
                D. a // b
              </div>
              <div class="match-left p-2.5 rounded-xl bg-white border-2 border-slate-200 font-mono text-xs cursor-pointer hover:border-emerald-400 transition" data-id="5">
                E. a % b
              </div>
            </div>

            <!-- Cột Phải -->
            <div class="space-y-2">
              <div class="match-right p-2.5 rounded-xl bg-white border-2 border-slate-200 text-xs cursor-pointer hover:border-emerald-400 transition" data-id="4">
                1. Phép chia lấy phần nguyên (bỏ phần thập phân)
              </div>
              <div class="match-right p-2.5 rounded-xl bg-white border-2 border-slate-200 text-xs cursor-pointer hover:border-emerald-400 transition" data-id="1">
                2. Dừng chương trình chờ người dùng gõ từ bàn phím, trả về xâu str
              </div>
              <div class="match-right p-2.5 rounded-xl bg-white border-2 border-slate-200 text-xs cursor-pointer hover:border-emerald-400 transition" data-id="5">
                3. Phép chia lấy phần dư trong phép chia số nguyên
              </div>
              <div class="match-right p-2.5 rounded-xl bg-white border-2 border-slate-200 text-xs cursor-pointer hover:border-emerald-400 transition" data-id="2">
                4. Kí tự phân cách giữa các đối tượng in trong lệnh print()
              </div>
              <div class="match-right p-2.5 rounded-xl bg-white border-2 border-slate-200 text-xs cursor-pointer hover:border-emerald-400 transition" data-id="3">
                5. Kí tự in ở cuối dòng của lệnh print() (mặc định xuống dòng)
              </div>
            </div>
          </div>
          <div id="match-feedback" class="hidden mt-2 p-2 rounded-lg text-xs font-bold"></div>
        </div>

        <!-- 3.6 ĐIỀN TỪ KHUYẾT VÀO CÂU LỆNH -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h4 class="font-bold text-slate-900 flex items-center gap-2">
            <i class="ph-bold ph-pencil-line text-blue-600"></i> Thử thách tương tác 2: Điền lệnh khuyết (Fill-in-the-blanks)
          </h4>
          <p class="text-xs text-slate-600">Gõ từ khóa thích hợp vào các ô trống dưới đây rồi bấm "Kiểm tra":</p>
          <div class="p-3 bg-white rounded-lg border border-slate-200 font-mono text-xs leading-loose">
            # Nhập chiều dài hình chữ nhật kiểu số nguyên:<br>
            d = <input type="text" class="blank-input" data-ans="int" placeholder="...">(input("Chiều dài: "))<br>
            # Nhập chiều rộng kiểu số thực:<br>
            r = <input type="text" class="blank-input" data-ans="float" placeholder="...">(input("Chiều rộng: "))<br>
            # In chu vi và diện tích ngăn cách bởi dấu gạch ngang:<br>
            print(2*(d+r), d*r, <input type="text" class="blank-input" data-ans="sep" placeholder="...">=" - ")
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
            <p class="text-xs text-slate-500">Lập trình tương tác vào ra trên Python IDLE</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-4 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <span class="font-bold text-emerald-800">Bài thực hành 1: Tính tiền mua thiệp chúc mừng</span>
          <p class="text-slate-600">
            Viết chương trình cho phép người dùng nhập vào đơn giá 1 tấm thiệp (đồng) và số lượng thiệp cần mua. Chương trình tính và in ra số tiền cần thanh toán theo định dạng mẫu:
          </p>
          <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            Đơn giá 1 thiệp: 8500<br>
            Số lượng thiệp mua: 12<br>
            Số tiền bạn cần thanh toán là: 102000 đồng
          </div>
        </div>

        <!-- Dự đoán output -->
        <div class="p-4 rounded-xl bg-amber-50/60 border border-amber-200 space-y-3">
          <span class="font-bold text-amber-900 flex items-center gap-1.5">
            <i class="ph-bold ph-eye"></i> Thử thách dự đoán Output:
          </span>
          <p class="text-slate-700">Khi chạy đoạn code sau, người dùng gõ vào số <code>10</code>. Chương trình sẽ in ra kết quả gì?</p>
          <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            x = input("Nhập số: ")<br>
            print(x + x)
          </div>
          <div class="grid grid-cols-2 md:grid-cols-4 gap-2 pt-1">
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer text-center hover:bg-slate-50">
              <input type="radio" name="predict_q" value="A"> A. 20
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer text-center hover:bg-slate-50">
              <input type="radio" name="predict_q" value="B"> B. '1010'
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer text-center hover:bg-slate-50">
              <input type="radio" name="predict_q" value="C"> C. Báo lỗi TypeError
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer text-center hover:bg-slate-50">
              <input type="radio" name="predict_q" value="D"> D. 100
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
            <p class="text-xs text-slate-500">Áp dụng giải quyết các bài toán thực tiễn</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-4 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-purple-900">Bài toán: Tính tiền điện tiêu thụ sinh hoạt</div>
          <p class="text-slate-700">
            Một hộ gia đình sử dụng điện. Tiền điện được tính như sau: 100 kW đầu tiên tính theo đơn giá quy định <code>don_gia</code>. Mỗi 1 kW sau 100 kW đầu tiên phải trả thêm 10% đơn giá. Viết chương trình nhập đơn giá và lượng điện tiêu thụ (>100 kW), sau đó tính và in ra số tiền điện phải trả.
          </p>
          <button onclick="toggleAnswerApp()" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-code"></i> <span>Xem gợi ý giải pháp Python</span>
          </button>
          <div id="app-solution" class="hidden p-3 rounded-lg bg-slate-900 text-emerald-400 font-mono text-xs space-y-1">
            <div class="text-slate-400"># Giải thuật tính tiền điện:</div>
            <div>don_gia = int(input("Đơn giá điện (đồng/kW): "))</div>
            <div>so_kW = int(input("Lượng điện tiêu thụ (kW > 100): "))</div>
            <div>tien_dien = 100 * don_gia + (so_kW - 100) * don_gia * 1.1</div>
            <div>print("Số tiền điện phải thanh toán là:", tien_dien, "đồng")</div>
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
          <span class="font-bold text-emerald-900 text-sm">1. Lệnh print()</span>
          <p class="text-slate-700">
            • <code>sep</code>: phân cách giữa các đối tượng in (mặc định 1 dấu cách).<br>
            • <code>end</code>: kí tự in cuối dòng (mặc định xuống dòng <code>\n</code>).<br>
            • Có thể in đồng thời nhiều biểu thức thuộc các kiểu dữ liệu khác nhau cách nhau bởi dấu phẩy.
          </p>
        </div>

        <div class="p-4 rounded-xl bg-blue-50/60 border border-blue-200 space-y-2">
          <span class="font-bold text-blue-900 text-sm">2. Lệnh input() & Ép kiểu</span>
          <p class="text-slate-700">
            • <code>input()</code> luôn trả về xâu kí tự.<br>
            • Nhập số nguyên: <code>int(input())</code>.<br>
            • Nhập số thực: <code>float(input())</code>.<br>
            • Phép toán <code>//</code> lấy thương nguyên, <code>%</code> lấy số dư, <code>**</code> là lũy thừa.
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
          <p class="font-semibold text-slate-800">Câu 1: Lệnh nào sau đây dùng để nhận dữ liệu gõ từ bàn phím trong Python?</p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q1" value="A"> <span>A. print()</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q1" value="B"> <span>B. input()</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q1" value="C"> <span>C. scan()</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q1" value="D"> <span>D. read()</span>
            </label>
          </div>
          <div id="d1_q1_fb" class="hidden"></div>
        </div>

        <!-- Câu 2 -->
        <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <p class="font-semibold text-slate-800">Câu 2: Để nhập một số thực từ bàn phím và lưu vào biến x, cú pháp đúng là:</p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q2" value="A"> <span>A. x = int(input())</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q2" value="B"> <span>B. x = float(input())</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q2" value="C"> <span>C. x = input(float)</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q2" value="D"> <span>D. x = real(input())</span>
            </label>
          </div>
          <div id="d1_q2_fb" class="hidden"></div>
        </div>

        <!-- Câu 3 -->
        <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <p class="font-semibold text-slate-800">Câu 3: Kết quả của các phép tính <code>20 // 6</code> và <code>20 % 6</code> lần lượt là:</p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q3" value="A"> <span>A. 3 và 2</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q3" value="B"> <span>B. 3.33 và 2</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q3" value="C"> <span>C. 2 và 3</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q3" value="D"> <span>D. 3 và 0</span>
            </label>
          </div>
          <div id="d1_q3_fb" class="hidden"></div>
        </div>

        <!-- Câu 4 -->
        <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <p class="font-semibold text-slate-800">Câu 4: Lệnh nào sau đây sẽ sinh lỗi cú pháp / lỗi kiểu dữ liệu (ValueError)?</p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q4" value="A"> <span>A. float(123)</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q4" value="B"> <span>B. str(5.5)</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q4" value="C"> <span>C. int("5*2")</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q4" value="D"> <span>D. int(5 + 3)</span>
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
            a = input("Nhập a: ")<br>
            b = int(input("Nhập b: "))<br>
            c = a * b<br>
            print(c, sep="-", end="!")
          </div>
          <p class="text-xs text-slate-600">Xét tính đúng/sai của các nhận định dưới đây khi người dùng nhập <code>a = "3"</code> và <code>b = 4</code>:</p>

          <div class="space-y-2">
            <div class="flex items-center justify-between p-2 bg-white rounded-lg border border-slate-200">
              <span class="text-xs">a) Biến <code>a</code> có kiểu dữ liệu là số nguyên (int).</span>
              <div class="flex items-center gap-3">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_a" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_a" value="S"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2 bg-white rounded-lg border border-slate-200">
              <span class="text-xs">b) Phép toán <code>a * b</code> là phép nhân bản xâu kí tự.</span>
              <div class="flex items-center gap-3">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_b" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_b" value="S"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2 bg-white rounded-lg border border-slate-200">
              <span class="text-xs">c) Giá trị của biến <code>c</code> nhận được sau khi chạy là số nguyên 12.</span>
              <div class="flex items-center gap-3">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_c" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_c" value="S"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2 bg-white rounded-lg border border-slate-200">
              <span class="text-xs">d) Màn hình sẽ xuất hiện kết quả <code>3333!</code> mà không tự động xuống dòng tiếp theo.</span>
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
            Câu hỏi: Em hãy viết một câu lệnh Python duy nhất để in ra ngày, tháng, năm theo định dạng <code>19/05/1890</code> từ ba biến <code>d = 19; m = 5; y = 1890</code> bằng cách sử dụng tham số <code>sep</code>.
          </p>
          <button onclick="toggleD3Answer()" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem đáp án mẫu</span>
          </button>
          <div id="d3_answer" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs font-mono">
            print(d, m, y, sep="/")
          </div>
        </div>
      </div>

      <div class="text-right border-t pt-4 mt-6">
        <button onclick="toggleSectionDone('sec-danhgia')" class="btn-mark px-4 py-2 rounded-xl text-xs font-bold border border-slate-300 bg-slate-100 hover:bg-emerald-600 hover:text-white transition flex items-center gap-1.5 ml-auto">
          <i class="ph-bold ph-check-circle text-base"></i> <span>Đánh dấu đã xem</span>
        </button>
      </div>
    </section>

    <!-- 8. BÀI TẬP VỀ NHÀ (SBT TOÀN BỘ 11 CÂU CÓ LỜI GIẢI TÁC GIẢ) -->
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
                11 BÀI TẬP (18.1 - 18.11)
              </span>
            </div>
            <p class="text-xs text-slate-500">Kèm đáp án & lời giải chi tiết chuẩn của tác giả viết sách (Trang 103 - 105 SBT)</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-4">
        
        <!-- Bài 18.1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 18.1: Em hãy viết chương trình in ra hình sau:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 38</span>
          </div>
          <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">   *
  ***
 *****
*******</pre>
          <button onclick="toggleSbtAnswer('sbt_ans_1')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_1" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 103):</strong>
            <p class="mt-1">Có thể dùng các câu lệnh <code>print</code> liên tiếp như sau:</p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1">print("   *")
print("  ***")
print(" *****")
print("*******")</pre>
            <p class="mt-1 text-slate-600">(Ở đây dùng dấu cách để căn chỉnh các dấu sao tạo thành hình tam giác cân).</p>
          </div>
        </div>

        <!-- Bài 18.2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 18.2: Em hãy cho biết kết quả thực hiện các câu lệnh sau:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 38</span>
          </div>
          <div class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            a) print("m" + "m" + "m")<br>
            b) print("m" + 3*"k")
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_2')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_2" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 103):</strong>
            <p class="mt-1"><strong>a)</strong> <code>mmm</code> (Phép cộng xâu là phép nối chuỗi).</p>
            <p><strong>b)</strong> <code>mkkk</code> (3*"k" tạo xâu "kkk", sau đó nối với "m").</p>
          </div>
        </div>

        <!-- Bài 18.3 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 18.3: Những lệnh nào trong các lệnh sau sẽ báo lỗi?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 38</span>
          </div>
          <div class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            a) int("5*2")<br>
            b) float(123)<br>
            c) str(5)<br>
            d) float("123 + 5.5")
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_3')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_3" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 103):</strong>
            <p class="mt-1 font-bold">18.3. Lệnh a và d báo lỗi.</p>
            <p class="mt-1"><strong>Lí do:</strong> Các câu lệnh <code>int()</code>, <code>float()</code> không chuyển đổi xâu dạng biểu thức (chứa dấu * hoặc +) sang kiểu số mà chỉ chấp nhận chuỗi thuần chữ số hợp lệ.</p>
          </div>
        </div>

        <!-- Bài 18.4 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 18.4: Em hãy cho biết giá trị mà các câu lệnh sau trả lại:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 38</span>
          </div>
          <div class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            a) int(5 + 3)<br>
            b) str(5 + 3)<br>
            c) float(4 + 5)<br>
            d) int(4.3 + 2)
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_4')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_4" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <strong>Đáp án tác giả viết sách (Trang 103):</strong>
            <p><strong>a)</strong> <code>8</code></p>
            <p><strong>b)</strong> <code>'8'</code> (dữ liệu kiểu xâu kí tự)</p>
            <p><strong>c)</strong> <code>9.0</code> (dữ liệu kiểu số thực)</p>
            <p><strong>d)</strong> <code>6</code> (vì 4.3 + 2 = 6.3, hàm <code>int()</code> cắt bỏ phần thập phân lấy phần nguyên là 6).</p>
          </div>
        </div>

        <!-- Bài 18.5 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 18.5: Khi thực hiện câu lệnh x = input("Nhập giá trị x: ") bạn Lan gõ vào số 5. Câu lệnh tiếp theo print(2*x) sẽ cho kết quả như thế nào?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 38</span>
          </div>
          <div class="p-2 text-slate-700">
            A. 10 &nbsp;&nbsp;&nbsp;&nbsp; B. 2*x &nbsp;&nbsp;&nbsp;&nbsp; C. '55' &nbsp;&nbsp;&nbsp;&nbsp; D. Thông báo câu lệnh sai.
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_5')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_5" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 104):</strong>
            <p class="mt-1 font-bold text-emerald-800">18.5. Đáp án C.</p>
            <p class="mt-1"><strong>Giải thích:</strong> Số 5 bạn Lan gõ vào được hiểu là kí tự <code>'5'</code>, câu lệnh <code>print(2*x)</code> sẽ in ra trên màn hình xâu kí tự có giá trị là <code>'55' = 2*'5'</code>.</p>
          </div>
        </div>

        <!-- Bài 18.6 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 18.6: Em hãy viết chương trình để tính số tiền bạn Lan phải trả khi mua thiệp mừng năm mới. Yêu cầu giá tiền 1 thiệp và số thiệp bạn Lan mua là các số nguyên được nhập vào từ bàn phím.</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 39</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_6')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_6" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 104):</strong>
            <p class="mt-1">Chương trình có thể được viết như sau:</p>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto"># Tính tiền mua hàng
dongia = int(input("Giá tiền 1 thiệp: "))
soluong = int(input("Số thiệp bạn Lan mua: "))
print("Số tiền bạn Lan cần thanh toán là: ", dongia*soluong, "đồng")</pre>
          </div>
        </div>

        <!-- Bài 18.7 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 18.7: Em hãy viết chương trình đổi thời gian được tính bằng ngày, giờ, phút, giây được nhập vào từ bàn phím thành thời gian được tính bằng giây.</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 39</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_7')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_7" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 104):</strong>
            <p class="mt-1">Lưu ý 1 ngày = 24 giờ, 1 giờ = 60 phút, 1 phút = 60 giây. Chương trình có thể viết như sau:</p>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto"># Đổi thời gian ngày, giờ, phút, giây thành giây
so_ngay = int(input("Số ngày: "))
so_gio = int(input("Số giờ: "))
so_phut = int(input("Số phút: "))
so_giay = int(input("Số giây: "))
ss = ((((so_ngay*24) + so_gio)*60) + so_phut)*60 + so_giay
print(so_ngay, "ngày", so_gio, "giờ", so_phut, "phút và", so_giay, "giây =", ss, "giây")</pre>
          </div>
        </div>

        <!-- Bài 18.8 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 18.8: Em hãy viết chương trình đổi thời gian được tính bằng số giây được nhập vào từ bàn phím thành thời gian được tính bằng ngày, giờ, phút, giây.</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 39</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_8')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_8" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 104):</strong>
            <p class="mt-1">(Tham khảo Câu 17.12) Chương trình có thể viết như sau:</p>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto"># Đổi giây thành ngày, giờ, phút, giây
ss = int(input("Thời gian tính bằng số giây: "))
songay = ss // 86400
sogiay = ss % 86400
sogio = sogiay // 3600
sogiay = sogiay % 3600
sophut = sogiay // 60
sogiay = sogiay % 60
print(ss, "giây =", songay, "ngày", sogio, "giờ", sophut, "phút", sogiay, "giây")</pre>
          </div>
        </div>

        <!-- Bài 18.9 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 18.9: Em hãy viết chương trình tính diện tích hình thang với độ dài đáy trên, đáy dưới và chiều cao được nhập vào từ bàn phím.</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 39</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_9')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_9" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 104):</strong>
            <p class="mt-1">Chương trình có thể viết như sau:</p>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto"># Tính diện tích hình thang
day_tren = float(input("Độ dài đáy trên: "))
day_duoi = float(input("Độ dài đáy dưới: "))
chieucao = float(input("Độ dài chiều cao: "))
S_hinhthang = (day_tren + day_duoi)*chieucao/2
print("Diện tích hình thang đã cho: ", S_hinhthang)</pre>
          </div>
        </div>

        <!-- Bài 18.10 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 18.10: Tiền điện được tính như sau: mỗi 1 kW sau 100 kW đầu tiên phải trả thêm 10% đơn giá điện quy định. Em hãy viết chương trình tính tiền điện, trong đó đơn giá và lượng điện tiêu thụ (lớn hơn 100 kW) là các số nguyên được nhập vào từ bàn phím.</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 39</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_10')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_10" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 105):</strong>
            <p class="mt-1">Chương trình có thể viết như sau:</p>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto"># Tính tiền điện tiêu thụ
don_gia = int(input("Đơn giá điện: "))
so_kW_tieuthu = int(input("Lượng điện tiêu thụ: ")) # Lớn hơn 100kW
tien_dien = 100*don_gia + (so_kW_tieuthu - 100)*don_gia*1.1 # Thêm 10% cho mỗi kW sau 100kW đầu
print("Tiền điện phải trả là: ", tien_dien, "đồng")</pre>
          </div>
        </div>

        <!-- Bài 18.11 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 18.11: Em hãy viết chương trình nhập ba số thực dương a, b, c và tính chu vi, diện tích của tam giác có độ dài các cạnh là a, b, c (a, b, c > 0 và thoả mãn bất đẳng thức tam giác).</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 39</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_11')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_11" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 105):</strong>
            <p class="mt-1">Sử dụng công thức Heron tính diện tích tam giác: <code>S = [p(p - a)(p - b)(p - c)]^0.5</code> với <code>p</code> là nửa chu vi tam giác. Chương trình có thể viết như sau:</p>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto"># Tính diện tích tam giác có ba cạnh a, b, c
a = float(input("Nhập độ dài cạnh a của tam giác: "))
b = float(input("Nhập độ dài cạnh b của tam giác: "))
c = float(input("Nhập độ dài cạnh c của tam giác: "))
p = (a + b + c)/2
S_tamgiac = (p*(p - a)*(p - b)*(p - c))**0.5
print("Chu vi tam giác =: ", p*2)
print("Diện tích tam giác =: ", S_tamgiac)</pre>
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
        fb.innerHTML = "✅ Chính xác! Chương trình cần có lệnh input() để người dùng nhập dữ liệu linh hoạt khi thực thi.";
      } else {
        fb.className = "text-xs font-bold text-rose-600";
        fb.innerHTML = "❌ Chưa chính xác. Đáp án đúng là B (Dừng chờ người dùng nhập từ bàn phím).";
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
        if (cmd.includes('sep=" - "')) {
          outLine.textContent = 'Hà Nội - Việt Nam';
        } else if (cmd.includes('end=" "')) {
          outLine.textContent = 'A B';
        } else if (cmd.includes('17 // 5')) {
          outLine.textContent = '3 2';
        } else if (cmd.includes('2 ** 4')) {
          outLine.textContent = '16 5.0';
        } else if (cmd.includes('print(')) {
          const match = cmd.match(/print\((.*)\)/);
          if (match) {
            outLine.textContent = match[1].replace(/["']/g, '');
          }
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
            fb.innerHTML = "🎉 Xuất sắc! Bạn đã ghép nối chính xác 100% tất cả các khái niệm về vào ra đơn giản!";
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
        fb.textContent = "🎉 Hoàn hảo! Bạn đã điền chính xác tất cả các từ khóa cú pháp!";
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
        fb.innerHTML = "✅ Chính xác! Do x nhận từ input() là kiểu xâu '10', phép x + x là ghép xâu ➔ '1010'.";
      } else {
        fb.className = "text-xs font-bold text-rose-600";
        fb.innerHTML = "❌ Chưa đúng! input() luôn trả về chuỗi str, phép cộng giữa 2 chuỗi là phép nối chuỗi ('10' + '10' = '1010'). Đáp án đúng là B.";
      }
    }

    // 7. Xem đáp án vận dụng
    function toggleAnswerApp() {
      const sol = document.getElementById('app-solution');
      sol.classList.toggle('hidden');
    }

    // 8. Chấm điểm Trắc nghiệm Dạng 1
    const d1_answers = {"d1_q1": "B", "d1_q2": "B", "d1_q3": "A", "d1_q4": "C"};
    const d1_exps = {
      "d1_q1": "input() là hàm nhập dữ liệu chuẩn từ bàn phím.",
      "d1_q2": "float(input()) ép dữ liệu xâu vừa nhập sang kiểu số thực.",
      "d1_q3": "20 chia 6 được thương nguyên là 3 và số dư là 2.",
      "d1_q4": "int('5*2') báo lỗi vì hàm ép kiểu không thể tính toán biểu thức bên trong chuỗi."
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
    const d2_answers = {"d2_q1_a": "S", "d2_q1_b": "D", "d2_q1_c": "S", "d2_q1_d": "D"};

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
        fb.innerHTML = `Bạn trả lời đúng <strong>${correctCount}/4 ý</strong>. Điểm đạt được: <strong>${score} điểm</strong>.`;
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
    out_path = os.path.join(out_dir, "bai-18-cac-lenh-vao-ra-don-gian.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Da tao thanh cong file HTML tai: {out_path}")

if __name__ == "__main__":
    generate_html()
