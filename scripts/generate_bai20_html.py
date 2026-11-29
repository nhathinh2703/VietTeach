# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 20: Câu lệnh lặp for
Bao gồm đầy đủ 8 mục sư phạm, trình giả lập terminal, bài tập ghép cặp, điền khuyết,
trắc nghiệm 3 dạng chuẩn BGD, và Mục 8 chứa toàn bộ 12 bài tập SBT kèm đáp án tác giả.
"""

import os

def generate_html():
    html_content = '''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Môn Tin học 10 - Bài 20: Câu lệnh lặp for | VietTeach</title>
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
        <h1 class="text-sm font-bold text-white uppercase tracking-tight truncate">BÀI 20: Câu lệnh lặp for</h1>
        <div class="flex items-center justify-center gap-2 mt-1">
          <div class="w-32 bg-white/20 rounded-full h-1.5 overflow-hidden">
            <div id="progress-bar" class="bg-amber-400 h-1.5 rounded-full transition-all duration-300" style="width: 0%"></div>
          </div>
          <span id="progress-text" class="text-[10px] font-bold text-amber-300">0%</span>
        </div>
      </div>

      <!-- Right: Action Buttons & Navigation -->
      <div class="flex items-center gap-2">
        <a href="bai-19-cau-lenh-re-nhanh-if.html" class="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-white/10 hover:bg-white/20 text-xs font-semibold text-white transition"><i class="ph-bold ph-arrow-left"></i> <span class="hidden sm:inline">Bài 19</span></a>
        <a href="../../index.html" class="px-3 py-1.5 rounded-xl bg-white/10 hover:bg-white/20 text-xs font-semibold text-white transition flex items-center gap-1" title="Xem danh mục bài học">
          <i class="ph-bold ph-squares-four"></i> <span class="hidden sm:inline">Mục lục</span>
        </a>
        <a href="bai-21-cau-lenh-lap-while.html" class="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-slate-950 text-xs font-bold transition shadow-sm"><span class="hidden sm:inline">Bài 21</span> <i class="ph-bold ph-arrow-right"></i></a>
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
          <i class="ph-bold ph-package"></i> BỘ HỌC LIỆU BÀI 20
        </span>
        <span class="text-emerald-100">Gồm Kế hoạch bài dạy Word 5512, Slide PowerPoint 16:9 đồng bộ và toàn bộ 12 bài tập SBT</span>
      </div>
      <div class="flex items-center gap-2">
        <a href="bai-20-cau-lenh-lap-for.docx" download class="inline-flex items-center gap-1.5 bg-blue-600 hover:bg-blue-500 text-white font-bold px-3 py-1.5 rounded-lg transition shadow-sm">
          <i class="ph-bold ph-file-doc"></i> Tải Giáo án Word (.docx)
        </a>
        <a href="bai-20-cau-lenh-lap-for.pptx" download class="inline-flex items-center gap-1.5 bg-orange-600 hover:bg-orange-500 text-white font-bold px-3 py-1.5 rounded-lg transition shadow-sm">
          <i class="ph-bold ph-presentation"></i> Tải Slide PowerPoint (.pptx)
        </a>
        <a href="../../mindmaps/lop-10/bai-20.md" target="_blank" class="inline-flex items-center gap-1.5 bg-emerald-700 hover:bg-emerald-600 text-emerald-100 font-bold px-3 py-1.5 rounded-lg transition">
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
            <li>Hiểu khái niệm cấu trúc lặp với số lần biết trước trong lập trình.</li>
            <li>Nắm vững cú pháp và cơ chế sinh số của hàm <code>range(n)</code> và <code>range(m, n)</code>.</li>
            <li>Hiểu cơ chế biến chạy (loop variable) nhận lần lượt từng giá trị trong vùng lặp của lệnh <code>for</code>.</li>
            <li>Thành thạo kỹ thuật dùng biến tích lũy để tính tổng, tích hoặc đếm số lượng thỏa mãn điều kiện.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-blue-700 flex items-center gap-1.5">
            <i class="ph-bold ph-lightning"></i> Về năng lực
          </div>
          <ul class="list-disc pl-4 space-y-1 text-slate-600">
            <li><strong>NLa:</strong> Xác định đúng số lần lặp và phạm vi giá trị của biến chạy trong vòng for.</li>
            <li><strong>NLc:</strong> Viết được chương trình tính tổng nghịch đảo <code>1/n</code>, tổng chẵn/lẻ, tìm ước số của số nguyên.</li>
            <li><strong>Giải quyết vấn đề:</strong> Lập trình giải các bài toán dân gian kinh điển bằng phương pháp duyệt vét cạn (Vừa gà vừa chó, Trăm trâu trăm cỏ).</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-amber-700 flex items-center gap-1.5">
            <i class="ph-bold ph-heart"></i> Về phẩm chất
          </div>
          <ul class="list-disc pl-4 space-y-1 text-slate-600">
            <li>Tư duy tự động hóa, cẩn trọng khi xác định cận trên của hàm range().</li>
            <li>Kiên nhẫn kiểm thử mã nguồn, tính toán chính xác biến tích lũy.</li>
            <li>Hứng thú tìm hiểu các bài toán văn hóa dân gian Việt Nam qua lăng kính tin học.</li>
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
            <p class="text-xs text-slate-500">Tại sao máy tính là công cụ tuyệt vời cho các công việc lặp đi lặp lại?</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="p-4 rounded-xl bg-amber-50/70 border border-amber-200 space-y-3 text-xs md:text-sm">
        <p class="font-bold text-amber-900">🔄 Tình huống suy ngẫm:</p>
        <p class="text-slate-700">
          Giả sử bạn cần in ra bảng cửu chương nhân 7 từ <code>7 x 1 = 7</code> đến <code>7 x 10 = 70</code> hoặc tính tổng các số từ 1 đến 1000. Nếu viết thủ công bằng các lệnh <code>print()</code> riêng biệt thì sẽ mất rất nhiều công sức và dễ nhầm lẫn.
        </p>
        <p class="text-slate-700 font-medium">
          Cấu trúc điều khiển nào trong ngôn ngữ lập trình cho phép lặp lại một khối lệnh nhiều lần mà không phải viết lại mã nguồn?
        </p>
        <div class="space-y-2 mt-2">
          <label class="flex items-center gap-2 p-2 bg-white rounded-lg border border-slate-200 cursor-pointer hover:bg-slate-50">
            <input type="radio" name="warmup_q" value="A" class="text-emerald-600 focus:ring-emerald-500">
            <span>A. Câu lệnh rẽ nhánh if - else.</span>
          </label>
          <label class="flex items-center gap-2 p-2 bg-white rounded-lg border border-slate-200 cursor-pointer hover:bg-slate-50">
            <input type="radio" name="warmup_q" value="B" class="text-emerald-600 focus:ring-emerald-500">
            <span>B. Cấu trúc lặp với số lần biết trước (Câu lệnh FOR).</span>
          </label>
          <label class="flex items-center gap-2 p-2 bg-white rounded-lg border border-slate-200 cursor-pointer hover:bg-slate-50">
            <input type="radio" name="warmup_q" value="C" class="text-emerald-600 focus:ring-emerald-500">
            <span>C. Câu lệnh nhập xuất print() và input().</span>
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
            <p class="text-xs text-slate-500">Lệnh range(), Cú pháp câu lệnh lặp for và Kỹ thuật biến tích lũy</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-6 text-xs md:text-sm">
        
        <!-- 3.1 Hàm sinh dãy số range() -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-900 flex items-center gap-2 text-sm">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white flex items-center justify-center text-xs">3.1</span>
            Hàm sinh dãy số range() trong Python
          </h3>
          <p class="text-slate-700">
            Hàm <code>range()</code> tạo ra một vùng các số nguyên liên tiếp xác định phạm vi chạy của biến lặp.
          </p>
          
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
            <div class="p-3 rounded-lg bg-white border border-slate-200 space-y-2">
              <span class="font-bold text-emerald-700">Dạng 1: range(n)</span>
              <p class="text-slate-600">Sinh ra dãy n số nguyên bắt đầu từ 0 đến n - 1:</p>
              <div class="p-2 bg-slate-100 rounded font-mono text-[11px] text-slate-800">
                range(5) ➔ 0, 1, 2, 3, 4 (gồm đúng 5 số)<br>
                range(10) ➔ 0, 1, 2, ..., 9
              </div>
            </div>

            <div class="p-3 rounded-lg bg-white border border-slate-200 space-y-2">
              <span class="font-bold text-blue-700">Dạng 2: range(m, n)</span>
              <p class="text-slate-600">Sinh ra dãy số nguyên từ m đến n - 1 (với m &lt; n):</p>
              <div class="p-2 bg-slate-100 rounded font-mono text-[11px] text-slate-800">
                range(1, 11) ➔ 1, 2, 3, ..., 10<br>
                range(5, 21) ➔ 5, 6, 7, ..., 20<br>
                range(-2, 9) ➔ -2, -1, 0, 1, ..., 8
              </div>
            </div>
          </div>
          <div class="p-2.5 bg-amber-50 text-amber-900 border border-amber-200 rounded-lg text-xs">
            ⭐ <strong>Quy tắc vàng:</strong> Dãy số luôn dừng lại ngay trước giá trị cận trên <code>n</code> (tức là chỉ lấy đến <code>n - 1</code>). Muốn lặp tới số k, ta phải đặt cận trên là <code>k + 1</code>.
          </div>
        </div>

        <!-- 3.2 Cú pháp câu lệnh lặp for -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-900 flex items-center gap-2 text-sm">
            <span class="w-6 h-6 rounded-lg bg-blue-600 text-white flex items-center justify-center text-xs">3.2</span>
            Cú pháp và cơ chế hoạt động của câu lệnh for
          </h3>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
            <div class="p-3 bg-slate-900 text-emerald-400 font-mono rounded-lg">
              # Cú pháp câu lệnh for:<br>
              for &lt;biến chạy&gt; in &lt;vùng lặp&gt;:<br>
              &nbsp;&nbsp;&nbsp;&nbsp;&lt;khối lệnh lặp&gt;
            </div>
            <div class="p-3 bg-white border border-slate-200 rounded-lg space-y-1">
              <span class="font-bold text-slate-900">Ví dụ in bảng cửu chương 5:</span>
              <pre class="p-2 bg-slate-100 text-slate-800 font-mono text-[11px] rounded">for i in range(1, 11):
    print("5 x", i, "=", 5 * i)</pre>
            </div>
          </div>

          <div class="p-3 bg-slate-100 rounded-lg space-y-1 text-xs">
            <span class="font-bold text-slate-800">Cơ chế hoạt động:</span>
            <p class="text-slate-600">• Biến chạy <code>i</code> nhận lần lượt từng giá trị trong vùng <code>range()</code>.</p>
            <p class="text-slate-600">• Sau mỗi lần nhận một giá trị, khối lệnh thụt lề bên dưới sẽ được thực hiện một lần.</p>
            <p class="text-slate-600">• Sau khi biến chạy duyệt hết phần tử cuối cùng, vòng lặp dừng lại.</p>
          </div>
        </div>

        <!-- 3.3 Kỹ thuật biến tích lũy -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-900 flex items-center gap-2 text-sm">
            <span class="w-6 h-6 rounded-lg bg-purple-600 text-white flex items-center justify-center text-xs">3.3</span>
            Kỹ thuật biến tích lũy (Tính tổng dồn, nhân dồn)
          </h3>
          <p class="text-slate-700">
            Dùng biến phụ (thường đặt tên là <code>S</code>, <code>tong</code>, <code>sum</code>) để cộng dồn các giá trị qua từng bước lặp.
          </p>
          <div class="p-3 bg-white border border-slate-200 rounded-lg space-y-2 text-xs">
            <div class="font-bold text-purple-900">Quy trình 3 bước chuẩn mực:</div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-2">
              <div class="p-2 bg-slate-50 rounded border border-slate-200">
                <strong>Bước 1: Khởi tạo</strong>
                <p class="font-mono text-emerald-700 mt-1">tong = 0</p>
                <span class="text-[11px] text-slate-500">(Đặt ngoài vòng lặp)</span>
              </div>
              <div class="p-2 bg-slate-50 rounded border border-slate-200">
                <strong>Bước 2: Cộng dồn</strong>
                <p class="font-mono text-blue-700 mt-1">tong = tong + i</p>
                <span class="text-[11px] text-slate-500">(Trong thân vòng for)</span>
              </div>
              <div class="p-2 bg-slate-50 rounded border border-slate-200">
                <strong>Bước 3: In kết quả</strong>
                <p class="font-mono text-purple-700 mt-1">print(tong)</p>
                <span class="text-[11px] text-slate-500">(Đặt ngoài vòng lặp)</span>
              </div>
            </div>
          </div>
        </div>

        <!-- 3.4 TRÌNH GIẢ LẬP PYTHON SHELL (INTERACTIVE TERMINAL) -->
        <div class="p-4 rounded-xl bg-slate-900 text-white space-y-3">
          <div class="flex items-center justify-between border-b border-slate-700 pb-2">
            <div class="flex items-center gap-2 text-xs font-mono text-emerald-400">
              <i class="ph-bold ph-terminal-window text-base"></i>
              <span>Python 3.10.8 Interactive Shell Simulator (Thử nghiệm vòng lặp for)</span>
            </div>
            <button onclick="clearTerminal()" class="text-[10px] text-slate-400 hover:text-white px-2 py-0.5 rounded bg-slate-800">
              Xóa màn hình
            </button>
          </div>
          <div id="sim-terminal" class="space-y-1 font-mono text-xs max-h-56 overflow-y-auto p-2 bg-slate-950 rounded-lg">
            <div class="text-slate-500">Python 3.10.8 (main, Oct 2026) [MSC v.1928 64 bit (AMD64)] on win32</div>
            <div class="text-slate-500">Chọn nút mẫu bên dưới để xem kết quả vòng lặp:</div>
          </div>
          <div class="flex flex-wrap items-center gap-2 pt-1 text-xs">
            <span class="text-slate-400 text-[11px]">Lệnh mẫu:</span>
            <button onclick="insertSample('list(range(5))')" class="px-2 py-1 bg-slate-800 hover:bg-slate-700 rounded text-emerald-300 font-mono text-[11px]">
              range(5)
            </button>
            <button onclick="insertSample('list(range(1, 11))')" class="px-2 py-1 bg-slate-800 hover:bg-slate-700 rounded text-emerald-300 font-mono text-[11px]">
              range(1, 11)
            </button>
            <button onclick="insertSample('sum(range(1, 11))')" class="px-2 py-1 bg-slate-800 hover:bg-slate-700 rounded text-emerald-300 font-mono text-[11px]">
              Tổng 1 tới 10
            </button>
            <button onclick="insertSample('[i*i for i in range(10)]')" class="px-2 py-1 bg-slate-800 hover:bg-slate-700 rounded text-emerald-300 font-mono text-[11px]">
              Bình phương i*i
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
              <i class="ph-bold ph-git-merge text-emerald-700"></i> Thử thách tương tác 1: Ghép cặp Hàm range() & Dãy số sinh ra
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
                A. range(12)
              </div>
              <div class="match-left p-2.5 rounded-xl bg-white border-2 border-slate-200 font-mono text-xs cursor-pointer hover:border-emerald-400 transition" data-id="2">
                B. range(-2, 9)
              </div>
              <div class="match-left p-2.5 rounded-xl bg-white border-2 border-slate-200 font-mono text-xs cursor-pointer hover:border-emerald-400 transition" data-id="3">
                C. range(5, 21)
              </div>
              <div class="match-left p-2.5 rounded-xl bg-white border-2 border-slate-200 font-mono text-xs cursor-pointer hover:border-emerald-400 transition" data-id="4">
                D. range(1, 11)
              </div>
              <div class="match-left p-2.5 rounded-xl bg-white border-2 border-slate-200 font-mono text-xs cursor-pointer hover:border-emerald-400 transition" data-id="5">
                E. range(10)
              </div>
            </div>

            <!-- Cột Phải -->
            <div class="space-y-2">
              <div class="match-right p-2.5 rounded-xl bg-white border-2 border-slate-200 text-xs cursor-pointer hover:border-emerald-400 transition" data-id="3">
                1. Dãy số: 5, 6, 7, ..., 20
              </div>
              <div class="match-right p-2.5 rounded-xl bg-white border-2 border-slate-200 text-xs cursor-pointer hover:border-emerald-400 transition" data-id="1">
                2. Dãy số: 0, 1, 2, ..., 11 (gồm 12 số)
              </div>
              <div class="match-right p-2.5 rounded-xl bg-white border-2 border-slate-200 text-xs cursor-pointer hover:border-emerald-400 transition" data-id="5">
                3. Dãy số: 0, 1, 2, ..., 9 (gồm 10 số)
              </div>
              <div class="match-right p-2.5 rounded-xl bg-white border-2 border-slate-200 text-xs cursor-pointer hover:border-emerald-400 transition" data-id="2">
                4. Dãy số: -2, -1, 0, 1, ..., 8
              </div>
              <div class="match-right p-2.5 rounded-xl bg-white border-2 border-slate-200 text-xs cursor-pointer hover:border-emerald-400 transition" data-id="4">
                5. Dãy số: 1, 2, 3, ..., 10
              </div>
            </div>
          </div>
          <div id="match-feedback" class="hidden mt-2 p-2 rounded-lg text-xs font-bold"></div>
        </div>

        <!-- 3.6 ĐIỀN TỪ KHUYẾT VÀO CÂU LỆNH -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h4 class="font-bold text-slate-900 flex items-center gap-2">
            <i class="ph-bold ph-pencil-line text-blue-600"></i> Thử thách tương tác 2: Điền cú pháp lặp for (Fill-in-the-blanks)
          </h4>
          <p class="text-xs text-slate-600">Điền từ khóa thích hợp vào ô trống để tính tổng các số từ 1 đến n:</p>
          <div class="p-3 bg-white rounded-lg border border-slate-200 font-mono text-xs leading-loose">
            s = 0<br>
            n = int(input("Nhập n: "))<br>
            <input type="text" class="blank-input" data-ans="for" placeholder="..."> i in <input type="text" class="blank-input" data-ans="range" placeholder="..."> (1, n + 1):<br>
            &nbsp;&nbsp;&nbsp;&nbsp;s = s + i<br>
            print("Tổng là:", s)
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
            <p class="text-xs text-slate-500">Lập trình tính toán lặp trên Python IDLE</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-4 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <span class="font-bold text-emerald-800">Bài thực hành: Tính tổng số chẵn và số lẻ không vượt quá n (SBT 20.6)</span>
          <p class="text-slate-600">
            Kết hợp vòng lặp <code>for</code> và câu lệnh điều kiện <code>if - else</code> để tính riêng tổng chẵn và tổng lẻ:
          </p>
          <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            tong_chan = 0; tong_le = 0<br>
            n = int(input("Nhập n: "))<br>
            for i in range(1, n + 1):<br>
            &nbsp;&nbsp;&nbsp;&nbsp;if i % 2 == 0:<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;tong_chan += i<br>
            &nbsp;&nbsp;&nbsp;&nbsp;else:<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;tong_le += i<br>
            print("Tổng chẵn:", tong_chan, "Tổng lẻ:", tong_le)
          </div>
        </div>

        <!-- Dự đoán output -->
        <div class="p-4 rounded-xl bg-amber-50/60 border border-amber-200 space-y-3">
          <span class="font-bold text-amber-900 flex items-center gap-1.5">
            <i class="ph-bold ph-eye"></i> Thử thách dự đoán Output (SBT 20.3):
          </span>
          <p class="text-slate-700">Khi chạy đoạn code sau, màn hình in ra giá trị gì?</p>
          <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            sum = 0<br>
            for i in range(1, 11):<br>
            &nbsp;&nbsp;&nbsp;&nbsp;sum = sum + i * i<br>
            print(sum)
          </div>
          <div class="grid grid-cols-2 md:grid-cols-4 gap-2 pt-1">
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer text-center hover:bg-slate-50">
              <input type="radio" name="predict_q" value="A"> A. 55
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer text-center hover:bg-slate-50">
              <input type="radio" name="predict_q" value="B"> B. 385
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer text-center hover:bg-slate-50">
              <input type="radio" name="predict_q" value="C"> C. 100
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer text-center hover:bg-slate-50">
              <input type="radio" name="predict_q" value="D"> D. 285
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
            <p class="text-xs text-slate-500">Giải các bài toán dân gian kinh điển bằng phương pháp vét cạn</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-4 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-purple-900">Bài toán 1: Vừa gà vừa chó (SBT 20.9)</div>
          <p class="text-slate-700">
            "Vừa gà vừa chó / Bó lại cho tròn / Ba mươi sáu con / Một trăm chân chẵn / Hỏi mấy gà, mấy chó?"
          </p>
          <button onclick="toggleAnswerApp('app-solution-1')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-code"></i> <span>Xem mã nguồn Python</span>
          </button>
          <div id="app-solution-1" class="hidden p-3 rounded-lg bg-slate-900 text-emerald-400 font-mono text-xs space-y-1">
            <div class="text-slate-400"># Duyệt số gà k từ 0 đến 36:</div>
            <div>for k in range(37):</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;if ((k * 2 + (36 - k) * 4) == 100):</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print("Số gà là:", k)</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print("Số chó là:", 36 - k)</div>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-purple-900">Bài toán 2: Trăm trâu trăm cỏ (SBT 20.10)</div>
          <p class="text-slate-700">
            "Trâu đứng ăn năm, trâu nằm ăn ba, lụ khụ trâu già ba con một bó. Trăm con ăn cỏ, trăm bó no nê."
          </p>
          <button onclick="toggleAnswerApp('app-solution-2')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-code"></i> <span>Xem mã nguồn Python (2 vòng for lồng nhau)</span>
          </button>
          <div id="app-solution-2" class="hidden p-3 rounded-lg bg-slate-900 text-emerald-400 font-mono text-xs space-y-1">
            <div>for i in range(1, 21):  # Trâu đứng tối đa 100/5 = 20</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;for j in range(1, 34):  # Trâu nằm tối đa 100/3 = 33</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;k = 100 - i - j  # Số trâu già còn lại</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if 5 * i + 3 * j + k / 3 == 100:</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print("Trâu đứng:", i, "Trâu nằm:", j, "Trâu già:", k)</div>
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
          <span class="font-bold text-emerald-900 text-sm">1. Hàm range()</span>
          <p class="text-slate-700">
            • <code>range(n)</code> sinh từ <code>0</code> đến <code>n - 1</code>.<br>
            • <code>range(m, n)</code> sinh từ <code>m</code> đến <code>n - 1</code>.<br>
            • Không bao giờ lấy đến giá trị cận trên <code>n</code>!
          </p>
        </div>

        <div class="p-4 rounded-xl bg-blue-50/60 border border-blue-200 space-y-2">
          <span class="font-bold text-blue-900 text-sm">2. Vòng lặp for & Biến tích lũy</span>
          <p class="text-slate-700">
            • Khối lệnh lặp bắt buộc thụt lề 4 dấu cách.<br>
            • Khởi tạo biến tổng <code>S = 0</code> ngoài vòng lặp.<br>
            • In kết quả <code>print(S)</code> đặt ngoài vòng lặp.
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
          <p class="font-semibold text-slate-800">Câu 1: Lệnh <code>range(2, 7)</code> sinh ra dãy các số nguyên nào?</p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q1" value="A"> <span>A. 2, 3, 4, 5, 6, 7</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q1" value="B"> <span>B. 2, 3, 4, 5, 6</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q1" value="C"> <span>C. 3, 4, 5, 6, 7</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q1" value="D"> <span>D. 0, 1, 2, 3, 4, 5, 6</span>
            </label>
          </div>
          <div id="d1_q1_fb" class="hidden"></div>
        </div>

        <!-- Câu 2 -->
        <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <p class="font-semibold text-slate-800">Câu 2: Vòng lặp <code>for i in range(10):</code> thực hiện bao nhiêu lần lặp?</p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q2" value="A"> <span>A. 9 lần</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q2" value="B"> <span>B. 10 lần</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q2" value="C"> <span>C. 11 lần</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q2" value="D"> <span>D. Vô số lần</span>
            </label>
          </div>
          <div id="d1_q2_fb" class="hidden"></div>
        </div>

        <!-- Câu 3 -->
        <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <p class="font-semibold text-slate-800">Câu 3: Để tính tổng các số từ 1 đến 50, ta dùng hàm range nào?</p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q3" value="A"> <span>A. range(1, 50)</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q3" value="B"> <span>B. range(1, 51)</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q3" value="C"> <span>C. range(50)</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q3" value="D"> <span>D. range(0, 50)</span>
            </label>
          </div>
          <div id="d1_q3_fb" class="hidden"></div>
        </div>

        <!-- Câu 4 -->
        <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <p class="font-semibold text-slate-800">Câu 4: Kết quả in ra của câu lệnh: <code>for i in range(1, 5): print(i, end=" ")</code> là:</p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q4" value="A"> <span>A. 1 2 3 4 5</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q4" value="B"> <span>B. 1 2 3 4</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q4" value="C"> <span>C. 0 1 2 3 4</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q4" value="D"> <span>D. 5</span>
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
            Cho đoạn chương trình tính tổng sau:
          </p>
          <div class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            S = 0<br>
            for i in range(1, 11):<br>
            &nbsp;&nbsp;&nbsp;&nbsp;S = S + i<br>
            print(S)
          </div>
          <p class="text-xs text-slate-600">Xét tính đúng/sai của các phát biểu sau:</p>

          <div class="space-y-2">
            <div class="flex items-center justify-between p-2 bg-white rounded-lg border border-slate-200">
              <span class="text-xs">a) Vòng lặp for trên được thực hiện đúng 10 lần lặp.</span>
              <div class="flex items-center gap-3">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_a" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_a" value="S"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2 bg-white rounded-lg border border-slate-200">
              <span class="text-xs">b) Giá trị cuối cùng của biến <code>S</code> in ra màn hình là 55.</span>
              <div class="flex items-center gap-3">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_b" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_b" value="S"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2 bg-white rounded-lg border border-slate-200">
              <span class="text-xs">c) Nếu thụt lề câu lệnh <code>print(S)</code> vào bên trong vòng for, kết quả in ra không thay đổi.</span>
              <div class="flex items-center gap-3">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_c" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_c" value="S"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2 bg-white rounded-lg border border-slate-200">
              <span class="text-xs">d) Thay <code>range(1, 11)</code> bằng <code>range(11)</code> thì kết quả của S vẫn bằng 55.</span>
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
            Câu hỏi: Em hãy viết hàm <code>range()</code> để sinh ra dãy số nguyên gồm: <code>-3, -2, -1, 0, 1, 2, 3, 4</code>.
          </p>
          <button onclick="toggleD3Answer()" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem đáp án mẫu</span>
          </button>
          <div id="d3_answer" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs font-mono">
            range(-3, 5)
          </div>
        </div>
      </div>

      <div class="text-right border-t pt-4 mt-6">
        <button onclick="toggleSectionDone('sec-danhgia')" class="btn-mark px-4 py-2 rounded-xl text-xs font-bold border border-slate-300 bg-slate-100 hover:bg-emerald-600 hover:text-white transition flex items-center gap-1.5 ml-auto">
          <i class="ph-bold ph-check-circle text-base"></i> <span>Đánh dấu đã xem</span>
        </button>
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
                12 BÀI TẬP (20.1 - 20.12)
              </span>
            </div>
            <p class="text-xs text-slate-500">Kèm đáp án & lời giải chi tiết chuẩn của tác giả viết sách (Trang 109 - 114 SBT)</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-4">
        
        <!-- Bài 20.1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 20.1: Hãy viết câu lệnh range cho kết quả là các dãy số sau:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 42</span>
          </div>
          <p class="text-slate-700">
            a) 0, 1, 2, 3, ..., 11.<br>
            b) -2, -1, 0, 1, 2, ..., 8.<br>
            c) 5, 6, 7, ..., 20.
          </p>
          <button onclick="toggleSbtAnswer('sbt_ans_1')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_1" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs font-mono space-y-1">
            <strong class="font-sans">Đáp án tác giả viết sách (Trang 109):</strong>
            <div>a) range(12) (hoặc range(0, 12))</div>
            <div>b) range(-2, 9)</div>
            <div>c) range(5, 21)</div>
          </div>
        </div>

        <!-- Bài 20.2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 20.2: Kết quả thực hiện câu lệnh for dưới đây là gì?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 42</span>
          </div>
          <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">for i in range(10):
    print(i*i)</pre>
          <button onclick="toggleSbtAnswer('sbt_ans_2')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_2" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 109):</strong>
            <p class="mt-1"><strong>20.2. Dãy 0, 1, 4, 9,..., 81</strong> (bình phương các số 0, 1, 2,..., 9).</p>
          </div>
        </div>

        <!-- Bài 20.3 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 20.3: Cho đoạn chương trình tính tổng bình phương:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 42</span>
          </div>
          <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">sum=0
for i in range(1,11):
    sum=sum+i*i
print(sum)</pre>
          <p class="text-slate-700">
            a) Kết quả thực hiện các câu lệnh trên là gì?<br>
            b) Nếu thay câu lệnh <code>for i in range(1,11)</code> bằng <code>for i in range(11)</code> thì kết quả thu được có thay đổi không? Vì sao?
          </p>
          <button onclick="toggleSbtAnswer('sbt_ans_3')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_3" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <strong>Đáp án tác giả viết sách (Trang 109-110):</strong>
            <p><strong>a)</strong> Giá trị trong sum là tổng các bình phương của 1, 2, 3,..., 10 (kết quả là <strong>385</strong>).</p>
            <p><strong>b)</strong> <strong>Kết quả không thay đổi.</strong> Vì giá trị i khi đó sẽ bắt đầu từ 0, tổng các bình phương của các số 0, 1, 2,..., 10 vẫn chính là tổng các bình phương của các số 1, 2,..., 10 (vì 0*0 = 0).</p>
          </div>
        </div>

        <!-- Bài 20.4 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 20.4: Viết chương trình nhập số tự nhiên n từ bàn phím và tính tổng: S = 1 + 1/2 + 1/3 + ... + 1/n.</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 42</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_4')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_4" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 110):</strong>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">S = 0
n = int(input("Nhập số tự nhiên n: "))
for i in range(1, n + 1):
    S = S + 1/i
print("Tổng nghịch đảo các số từ 1 tới ", n, " là: ", S)</pre>
          </div>
        </div>

        <!-- Bài 20.5 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 20.5: Viết chương trình nhập số tự nhiên n từ bàn phím và tính tổng: S = 1*2 + 2*3 + 3*4 + ... + (n - 1)*n.</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 42</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_5')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_5" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 110):</strong>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">S = 0
n = int(input("Nhập số tự nhiên n: "))
for i in range(2, n + 1):
    S = S + (i - 1)*i
print("Với n = ", n, ", tổng cần tìm là: ", S)</pre>
          </div>
        </div>

        <!-- Bài 20.6 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 20.6: Viết chương trình tính tổng các số tự nhiên chẵn và tổng các số tự nhiên lẻ không vượt quá n (n nhập từ bàn phím).</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 42</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_6')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_6" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 110):</strong>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto"># Tổng các số lẻ và tổng các số chẵn không lớn hơn n
tong_sole = 0
tong_sochan = 0
n = int(input("Nhập số tự nhiên n: "))
for i in range(1, n + 1):
    if i%2 == 0:    # i là số chẵn: thêm i vào tong_sochan
        tong_sochan = tong_sochan + i
    else:           # i là số lẻ: thêm i vào tong_sole
        tong_sole = tong_sole + i
print("Tổng các số chẵn và các số lẻ không lớn hơn", n, "tương ứng là", tong_sochan, "và", tong_sole)</pre>
          </div>
        </div>

        <!-- Bài 20.7 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 20.7: Viết chương trình nhập số tự nhiên n từ bàn phím rồi tính tổng và tích các ước số thực sự của n (số k là ước thực sự nếu n%k = 0, k < n).</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 42</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_7')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_7" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 110-111):</strong>
            <p>Có thể thấy rằng các ước số thật sự của n không vượt quá giá trị n//2. Chương trình có thể viết như sau:</p>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">tong_uocso = 0
tich_uocso = 1
n = int(input("Nhập số tự nhiên n: "))
k = n//2 + 1
for i in range(1, k):
    if n%i == 0:    # i là ước số của n
        tong_uocso = tong_uocso + i
        tich_uocso = tich_uocso * i
print("Tổng và tích các ước số thực sự của", n, "tương ứng là", tong_uocso, "và", tich_uocso)</pre>
          </div>
        </div>

        <!-- Bài 20.8 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 20.8: Điểm tổng kết TB cả năm học được tính theo công thức có hệ số. Viết chương trình tính điểm TB với số môn học k, điểm và hệ số nhập từ bàn phím.</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 42</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_8')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_8" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <strong>Đáp án tác giả viết sách (Trang 111):</strong>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">tong_diem = 0
tong_heso = 0
n = int(input("Nhập số môn học: "))
for i in range(1, n + 1):
    diem = float(input("Điểm môn thứ " + str(i) + ": "))
    heso = float(input("Hệ số môn thứ " + str(i) + ": "))
    tong_diem = tong_diem + diem*heso
    tong_heso = tong_heso + heso
print("Điểm trung bình cả năm học của em là:", tong_diem/tong_heso)</pre>
            <p class="text-slate-600"><strong>Câu hỏi mở rộng:</strong> Không thể thay thế bằng <code>input("Điểm môn thứ ", i, ": ")</code> được vì hàm input() chỉ nhận đúng 1 tham số xâu kí tự.</p>
          </div>
        </div>

        <!-- Bài 20.9 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 20.9: Lập trình giải bài toán dân gian VỪA GÀ VỪA CHÓ (36 con, 100 chân chẵn).</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 43</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_9')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_9" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 111):</strong>
            <p>Gọi k là số gà thì số chó là 36 - k. Cho k duyệt từ 0 tới 36:</p>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">print("GIẢI BÀI TOÁN GÀ VÀ CHÓ")
for k in range(37):
    if ((k * 2 + (36 - k) * 4) == 100):
        print("Số gà là: ", k)
        print("Số chó là: ", 36 - k)</pre>
          </div>
        </div>

        <!-- Bài 20.10 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 20.10: Lập trình giải bài toán dân gian TRĂM TRÂU TRĂM CỎ (trâu đứng ăn 5, trâu nằm ăn 3, trâu già 3 con ăn 1 bó).</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 43</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_10')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_10" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 111-112):</strong>
            <p>Trâu đứng tối đa 100/5 = 20 con; trâu nằm tối đa 100/3 = 33 con; trâu già k = 100 - i - j:</p>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto"># Trăm trâu, trăm cỏ
for i in range(1, 21):
    for j in range(1, 34):
        k = 100 - i - j
        if 5*i + 3*j + k/3 == 100:
            print("Trâu đứng ", i, " trâu nằm ", j, " trâu già ", k)</pre>
          </div>
        </div>

        <!-- Bài 20.11 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 20.11: Viết chương trình giải bài toán gà và chó tổng quát với tổng m con và n chân nhập từ bàn phím.</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 43</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_11')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_11" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 112):</strong>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">print("GIẢI BÀI TOÁN GÀ VÀ CHÓ TỔNG QUÁT")
co_nghiem = False
m = int(input("Tổng số gà và chó là: "))
n = int(input("Tổng số chân là: "))
for k in range(m + 1):
    if ((k * 2 + (m - k) * 4) == n):
        print("Số gà là: ", k)
        print("Số chó là: ", m - k)
        co_nghiem = True
if co_nghiem == False:
    print("Bài toán có ", m, " gà và chó với ", n, " chân vô nghiệm!")</pre>
          </div>
        </div>

        <!-- Bài 20.12 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 20.12: Viết chương trình giải bài toán tổng quát m trâu, n bó cỏ, trâu đứng ăn k1 bó, trâu nằm ăn k2 bó, k3 trâu già ăn 1 bó cỏ.</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 43</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_12')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_12" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 112-113):</strong>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">m = int(input("Số trâu: "))
n = int(input("Số bó cỏ: "))
k1 = int(input("Số bó cỏ 1 trâu đứng ăn: "))
k2 = int(input("Số bó cỏ 1 trâu nằm ăn: "))
k3 = int(input("Số trâu già ăn chung 1 bó cỏ: "))
co_nghiem = False
max_traudung = m // k1 + 1
max_traunam = m // k2 + 1
for i in range(1, max_traudung):
    for j in range(1, max_traunam):
        k = m - i - j
        if k1*i + k2*j + k/k3 == n:
            print("Trâu đứng ", i, " trâu nằm ", j, " trâu già ", k)
            co_nghiem = True
if co_nghiem == False:
    print("Bài toán vô nghiệm")</pre>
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
        fb.innerHTML = "✅ Chính xác! Cấu trúc lặp (vòng for) cho phép lặp lại khối lệnh với số lần xác định trước.";
      } else {
        fb.className = "text-xs font-bold text-rose-600";
        fb.innerHTML = "❌ Chưa chính xác. Đáp án đúng là B (Cấu trúc lặp FOR).";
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
        if (cmd === 'list(range(5))') {
          outLine.textContent = '[0, 1, 2, 3, 4]';
        } else if (cmd === 'list(range(1, 11))') {
          outLine.textContent = '[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]';
        } else if (cmd === 'sum(range(1, 11))') {
          outLine.textContent = '55';
        } else if (cmd.includes('i*i')) {
          outLine.textContent = '[0, 1, 4, 9, 16, 25, 36, 49, 64, 81]';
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
            fb.innerHTML = "🎉 Xuất sắc! Bạn đã ghép nối chính xác 100% tất cả các dãy số của hàm range()!";
          }
        } else {
          fb.classList.remove('hidden');
          fb.className = "p-3 rounded-xl text-xs font-bold bg-rose-100 text-rose-900 border border-rose-300";
          fb.innerHTML = "❌ Chưa chính xác, hãy đọc kĩ cận bắt đầu và kết thúc rồi thử lại nhé!";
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
        fb.textContent = "🎉 Hoàn hảo! Bạn đã điền chính xác cú pháp vòng lặp for!";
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
        fb.innerHTML = "✅ Chính xác! Tổng bình phương từ 1 đến 10 là 1 + 4 + 9 + ... + 100 = 385.";
      } else {
        fb.className = "text-xs font-bold text-rose-600";
        fb.innerHTML = "❌ Chưa đúng! Đáp án đúng là B (385).";
      }
    }

    // 7. Xem đáp án vận dụng
    function toggleAnswerApp(appId) {
      const el = document.getElementById(appId);
      if (el) el.classList.toggle('hidden');
    }

    // 8. Chấm điểm Trắc nghiệm Dạng 1
    const d1_answers = {"d1_q1": "B", "d1_q2": "B", "d1_q3": "B", "d1_q4": "B"};
    const d1_exps = {
      "d1_q1": "range(2, 7) sinh từ 2 đến 6 (gồm 5 số: 2, 3, 4, 5, 6).",
      "d1_q2": "range(10) lặp đúng 10 lần (i nhận từ 0 đến 9).",
      "d1_q3": "Muốn lấy đến 50, cận trên phải là 50 + 1 = 51.",
      "d1_q4": "range(1, 5) sinh ra các số 1, 2, 3, 4."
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
        fb.innerHTML = `Bạn trả lời đúng <strong>${correctCount}/4 ý</strong>. Điểm đạt được: <strong>${score} điểm</strong>.<br><span class="text-[11px] text-slate-600">Giải thích: Thụt lề print(S) vào trong for sẽ làm máy in ra 10 dòng kết quả trung gian thay vì 1 dòng cuối cùng.</span>`;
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
    out_path = os.path.join(out_dir, "bai-20-cau-lenh-lap-for.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Da tao thanh cong file HTML tai: {out_path}")

if __name__ == "__main__":
    generate_html()
