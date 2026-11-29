# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 19: Câu lệnh rẽ nhánh if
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
  <title>Môn Tin học 10 - Bài 19: Câu lệnh rẽ nhánh if | VietTeach</title>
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
        <h1 class="text-sm font-bold text-white uppercase tracking-tight truncate">BÀI 19: Câu lệnh rẽ nhánh if</h1>
        <div class="flex items-center justify-center gap-2 mt-1">
          <div class="w-32 bg-white/20 rounded-full h-1.5 overflow-hidden">
            <div id="progress-bar" class="bg-amber-400 h-1.5 rounded-full transition-all duration-300" style="width: 0%"></div>
          </div>
          <span id="progress-text" class="text-[10px] font-bold text-amber-300">0%</span>
        </div>
      </div>

      <!-- Right: Action Buttons & Navigation -->
      <div class="flex items-center gap-2">
        <a href="bai-18-cac-lenh-vao-ra-don-gian.html" class="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-white/10 hover:bg-white/20 text-xs font-semibold text-white transition"><i class="ph-bold ph-arrow-left"></i> <span class="hidden sm:inline">Bài 18</span></a>
        <a href="../../index.html" class="px-3 py-1.5 rounded-xl bg-white/10 hover:bg-white/20 text-xs font-semibold text-white transition flex items-center gap-1" title="Xem danh mục bài học">
          <i class="ph-bold ph-squares-four"></i> <span class="hidden sm:inline">Mục lục</span>
        </a>
        <a href="bai-20-cau-lenh-lap-for.html" class="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-slate-950 text-xs font-bold transition shadow-sm"><span class="hidden sm:inline">Bài 20</span> <i class="ph-bold ph-arrow-right"></i></a>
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
          <i class="ph-bold ph-package"></i> BỘ HỌC LIỆU BÀI 19
        </span>
        <span class="text-emerald-100">Gồm Kế hoạch bài dạy Word 5512, Slide PowerPoint 16:9 đồng bộ và toàn bộ 12 bài tập SBT</span>
      </div>
      <div class="flex items-center gap-2">
        <a href="bai-19-cau-lenh-re-nhanh-if.docx" download class="inline-flex items-center gap-1.5 bg-blue-600 hover:bg-blue-500 text-white font-bold px-3 py-1.5 rounded-lg transition shadow-sm">
          <i class="ph-bold ph-file-doc"></i> Tải Giáo án Word (.docx)
        </a>
        <a href="bai-19-cau-lenh-re-nhanh-if.pptx" download class="inline-flex items-center gap-1.5 bg-orange-600 hover:bg-orange-500 text-white font-bold px-3 py-1.5 rounded-lg transition shadow-sm">
          <i class="ph-bold ph-presentation"></i> Tải Slide PowerPoint (.pptx)
        </a>
        <a href="../../mindmaps/lop-10/bai-19.md" target="_blank" class="inline-flex items-center gap-1.5 bg-emerald-700 hover:bg-emerald-600 text-emerald-100 font-bold px-3 py-1.5 rounded-lg transition">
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
            <li>Hiểu khái niệm biểu thức lôgic và kiểu dữ liệu Boolean (True / False).</li>
            <li>Sử dụng thành thạo các toán tử so sánh (<code>==</code>, <code>!=</code>, <code>&lt;</code>, <code>&lt;=</code>, <code>&gt;</code>, <code>&gt;=</code>) và toán tử lôgic (<code>and</code>, <code>or</code>, <code>not</code>).</li>
            <li>Nắm vững cú pháp, cơ chế hoạt động của câu lệnh <code>if</code> dạng thiếu và <code>if - else</code> dạng đủ.</li>
            <li>Hiểu vai trò bắt buộc của dấu hai chấm (<code>:</code>) và quy tắc thụt lề (Indentation).</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-blue-700 flex items-center gap-1.5">
            <i class="ph-bold ph-lightning"></i> Về năng lực
          </div>
          <ul class="list-disc pl-4 space-y-1 text-slate-600">
            <li><strong>NLa:</strong> Nhận biết đúng điều kiện rẽ nhánh, sửa lỗi cú pháp về dấu hai chấm và thụt lề.</li>
            <li><strong>NLc:</strong> Viết được chương trình tương tác người - máy giải quyết các bài toán rẽ nhánh thực tế (chẵn lẻ, năm nhuận, phân loại BMI, bán cam).</li>
            <li><strong>Giải quyết vấn đề:</strong> Áp dụng câu lệnh if lồng nhau để giải phương trình bậc nhất và bậc hai.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-amber-700 flex items-center gap-1.5">
            <i class="ph-bold ph-heart"></i> Về phẩm chất
          </div>
          <ul class="list-disc pl-4 space-y-1 text-slate-600">
            <li>Tư duy logic mạch lạc, cẩn trọng khi bao quát đầy đủ mọi trường hợp điều kiện.</li>
            <li>Kiên trì gỡ lỗi cú pháp và kiểm thử các bộ dữ liệu biên (edge cases).</li>
            <li>Thói quen trình bày mã nguồn khoa học, thụt dòng chuẩn xác.</li>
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
            <p class="text-xs text-slate-500">Tại sao chương trình máy tính cần phải có khả năng ra quyết định?</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="p-4 rounded-xl bg-amber-50/70 border border-amber-200 space-y-3 text-xs md:text-sm">
        <p class="font-bold text-amber-900">🚦 Tình huống suy ngẫm:</p>
        <p class="text-slate-700">
          Khi tham gia giao thông, bạn gặp đèn tín hiệu:
          <br>• <strong>NẾU</strong> đèn đỏ <strong>THÌ</strong> dừng lại.
          <br>• <strong>NGƯỢC LẠI NẾU</strong> đèn xanh <strong>THÌ</strong> được phép đi.
        </p>
        <p class="text-slate-700 font-medium">
          Các chương trình chúng ta đã viết ở Bài 16-18 chỉ chạy từ trên xuống dưới một cách tuần tự (máy móc). Cấu trúc điều khiển nào sẽ giúp máy tính biết tự "lựa chọn" hành động dựa theo điều kiện?
        </p>
        <div class="space-y-2 mt-2">
          <label class="flex items-center gap-2 p-2 bg-white rounded-lg border border-slate-200 cursor-pointer hover:bg-slate-50">
            <input type="radio" name="warmup_q" value="A" class="text-emerald-600 focus:ring-emerald-500">
            <span>A. Cấu trúc lặp tuần hoàn (vòng lặp vô tận).</span>
          </label>
          <label class="flex items-center gap-2 p-2 bg-white rounded-lg border border-slate-200 cursor-pointer hover:bg-slate-50">
            <input type="radio" name="warmup_q" value="B" class="text-emerald-600 focus:ring-emerald-500">
            <span>B. Cấu trúc rẽ nhánh (Câu lệnh điều kiện IF - ELSE).</span>
          </label>
          <label class="flex items-center gap-2 p-2 bg-white rounded-lg border border-slate-200 cursor-pointer hover:bg-slate-50">
            <input type="radio" name="warmup_q" value="C" class="text-emerald-600 focus:ring-emerald-500">
            <span>C. Cấu trúc khai báo biến số nguyên.</span>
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
            <p class="text-xs text-slate-500">Biểu thức logic, Các toán tử so sánh, Cú pháp if và if-else</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-6 text-xs md:text-sm">
        
        <!-- 3.1 Biểu thức logic và phép toán so sánh -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-900 flex items-center gap-2 text-sm">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white flex items-center justify-center text-xs">3.1</span>
            Biểu thức lôgic và các phép toán so sánh
          </h3>
          <p class="text-slate-700">
            <strong>Biểu thức lôgic:</strong> Là biểu thức chỉ nhận một trong hai giá trị chân lí: <code>True</code> (Đúng) hoặc <code>False</code> (Sai).
          </p>
          
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
            <div class="p-3 rounded-lg bg-white border border-slate-200 space-y-2">
              <span class="font-bold text-emerald-700">Toán tử so sánh (Relational Operators):</span>
              <ul class="space-y-1 font-mono text-[11px] text-slate-700">
                <li><code>==</code> : So sánh bằng (Ví dụ: <code>5 == 5</code> ➔ <strong>True</strong>)</li>
                <li><code>!=</code> : So sánh khác nhau (Ví dụ: <code>5 != 3</code> ➔ <strong>True</strong>)</li>
                <li><code>&lt;</code>, <code>&lt;=</code> : Nhỏ hơn, Nhỏ hơn hoặc bằng</li>
                <li><code>&gt;</code>, <code>&gt;=</code> : Lớn hơn, Lớn hơn hoặc bằng</li>
              </ul>
              <div class="p-2 bg-amber-50 text-amber-900 border border-amber-200 rounded text-[11px]">
                ⚠️ <strong>Cực kỳ chú ý:</strong> Dấu <code>=</code> là phép gán, còn phép so sánh bằng BẮT BUỘC phải dùng 2 dấu bằng <code>==</code>.
              </div>
            </div>

            <div class="p-3 rounded-lg bg-white border border-slate-200 space-y-2">
              <span class="font-bold text-blue-700">Toán tử lôgic kết hợp (Boolean Operators):</span>
              <ul class="space-y-1 text-slate-700 text-xs">
                <li>• <code>and</code>: Trả về <code>True</code> khi <strong>cả hai</strong> điều kiện cùng đúng.</li>
                <li>• <code>or</code>: Trả về <code>True</code> khi <strong>có ít nhất một</strong> điều kiện đúng.</li>
                <li>• <code>not</code>: Đảo ngược giá trị chân lí (<code>not True</code> ➔ <code>False</code>).</li>
              </ul>
              <div class="p-2 bg-slate-100 font-mono text-[11px] text-slate-800 rounded">
                (x &gt; 0) and (x &lt; 100) # Kiểm tra x thuộc khoảng (0; 100)<br>
                (n % 2 == 0) or (n % 3 == 0) # n chia hết cho 2 hoặc cho 3
              </div>
            </div>
          </div>
        </div>

        <!-- 3.2 Câu lệnh if dạng thiếu -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-900 flex items-center gap-2 text-sm">
            <span class="w-6 h-6 rounded-lg bg-blue-600 text-white flex items-center justify-center text-xs">3.2</span>
            Câu lệnh điều kiện if dạng thiếu
          </h3>
          <p class="text-slate-700">
            Dùng khi chỉ muốn thực hiện hành động nếu điều kiện thỏa mãn; nếu không thỏa mãn thì bỏ qua.
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
            <div class="p-3 bg-slate-900 text-emerald-400 font-mono rounded-lg">
              # Cú pháp:<br>
              if &lt;điều kiện&gt;:<br>
              &nbsp;&nbsp;&nbsp;&nbsp;&lt;khối lệnh&gt;
            </div>
            <div class="p-3 bg-white border border-slate-200 rounded-lg space-y-1">
              <span class="font-bold text-slate-900">Cơ chế hoạt động:</span>
              <p class="text-slate-600">• Bước 1: Máy tính kiểm tra &lt;điều kiện&gt;.</p>
              <p class="text-slate-600">• Bước 2: Nếu <strong>True</strong> ➔ thực hiện &lt;khối lệnh&gt; thụt lề.</p>
              <p class="text-slate-600">• Bước 3: Nếu <strong>False</strong> ➔ bỏ qua khối lệnh, chạy tiếp các câu lệnh sau if.</p>
            </div>
          </div>
        </div>

        <!-- 3.3 Câu lệnh if - else dạng đủ -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-900 flex items-center gap-2 text-sm">
            <span class="w-6 h-6 rounded-lg bg-purple-600 text-white flex items-center justify-center text-xs">3.3</span>
            Câu lệnh điều kiện if - else dạng đủ
          </h3>
          <p class="text-slate-700">
            Dùng khi muốn xử lý trọn vẹn cả hai trường hợp: Khi điều kiện Đúng và Khi điều kiện Sai.
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
            <div class="p-3 bg-slate-900 text-emerald-400 font-mono rounded-lg">
              # Cú pháp:<br>
              if &lt;điều kiện&gt;:<br>
              &nbsp;&nbsp;&nbsp;&nbsp;&lt;khối lệnh 1&gt;  # Khi Đúng<br>
              else:<br>
              &nbsp;&nbsp;&nbsp;&nbsp;&lt;khối lệnh 2&gt;  # Khi Sai
            </div>
            <div class="p-3 bg-white border border-slate-200 rounded-lg space-y-1">
              <span class="font-bold text-slate-900">Ví dụ: Kiểm tra số chẵn lẻ (SBT 19.5):</span>
              <pre class="p-2 bg-slate-100 text-slate-800 font-mono text-[11px] rounded">n = int(input("Nhập n: "))
if n % 2 == 0:
    print("Số chẵn")
else:
    print("Số lẻ")</pre>
            </div>
          </div>

          <div class="p-3 bg-rose-50 border-l-4 border-rose-500 text-rose-900 rounded-r-lg space-y-1">
            <span class="font-bold flex items-center gap-1.5"><i class="ph-bold ph-warning-circle"></i> QUY TẮC THỤT LỀ BẮT BUỘC (INDENTATION):</span>
            <p>Trong Python, các khối lệnh không dùng dấu ngoặc nhọn <code>{ }</code> hay <code>begin ... end</code> mà được nhận diện hoàn toàn dựa vào <strong>thụt lề (Indentation - chuẩn 4 dấu cách)</strong>. Tất cả các dòng lệnh trong cùng một khối bắt buộc phải thụt vào cùng một khoảng cách thẳng hàng!</p>
          </div>
        </div>

        <!-- 3.4 TRÌNH GIẢ LẬP PYTHON SHELL (INTERACTIVE TERMINAL) -->
        <div class="p-4 rounded-xl bg-slate-900 text-white space-y-3">
          <div class="flex items-center justify-between border-b border-slate-700 pb-2">
            <div class="flex items-center gap-2 text-xs font-mono text-emerald-400">
              <i class="ph-bold ph-terminal-window text-base"></i>
              <span>Python 3.10.8 Interactive Shell Simulator (Thử nghiệm điều kiện if)</span>
            </div>
            <button onclick="clearTerminal()" class="text-[10px] text-slate-400 hover:text-white px-2 py-0.5 rounded bg-slate-800">
              Xóa màn hình
            </button>
          </div>
          <div id="sim-terminal" class="space-y-1 font-mono text-xs max-h-56 overflow-y-auto p-2 bg-slate-950 rounded-lg">
            <div class="text-slate-500">Python 3.10.8 (main, Oct 2026) [MSC v.1928 64 bit (AMD64)] on win32</div>
            <div class="text-slate-500">Gõ thử biểu thức so sánh hoặc chọn nút lệnh mẫu bên dưới:</div>
          </div>
          <div class="flex flex-wrap items-center gap-2 pt-1 text-xs">
            <span class="text-slate-400 text-[11px]">Lệnh mẫu:</span>
            <button onclick="insertSample('15 > 4 and 10 == 20')" class="px-2 py-1 bg-slate-800 hover:bg-slate-700 rounded text-emerald-300 font-mono text-[11px]">
              and logic
            </button>
            <button onclick="insertSample('15 > 4 or 10 == 20')" class="px-2 py-1 bg-slate-800 hover:bg-slate-700 rounded text-emerald-300 font-mono text-[11px]">
              or logic
            </button>
            <button onclick="insertSample('2024 % 400 == 0 or (2024 % 4 == 0 and 2024 % 100 != 0)')" class="px-2 py-1 bg-slate-800 hover:bg-slate-700 rounded text-emerald-300 font-mono text-[11px]">
              Kiểm tra năm 2024
            </button>
            <button onclick="insertSample('not (5 > 10)')" class="px-2 py-1 bg-slate-800 hover:bg-slate-700 rounded text-emerald-300 font-mono text-[11px]">
              not logic
            </button>
          </div>
          <div class="flex items-center gap-2 pt-1">
            <span class="text-emerald-400 font-mono font-bold text-sm">&gt;&gt;&gt;</span>
            <input id="sim-input" type="text" placeholder="Gõ biểu thức Python rồi nhấn Enter (ví dụ: 10 > 5 and 3 != 4)" class="flex-1 bg-slate-800 border border-slate-700 rounded-lg px-3 py-1.5 text-xs text-white font-mono focus:outline-none focus:border-emerald-500">
            <button onclick="runSimCommand()" class="px-3 py-1.5 bg-emerald-600 hover:bg-emerald-500 text-white font-bold rounded-lg text-xs transition">
              Chạy
            </button>
          </div>
        </div>

        <!-- 3.5 BÀI TẬP GHÉP CẶP NỐI KHÁI NIỆM (MATCHING PAIRS) -->
        <div class="p-4 rounded-xl bg-emerald-50/60 border border-emerald-200 space-y-3">
          <div class="flex items-center justify-between">
            <h4 class="font-bold text-emerald-950 flex items-center gap-2">
              <i class="ph-bold ph-git-merge text-emerald-700"></i> Thử thách tương tác 1: Ghép cặp Biểu thức điều kiện & Ý nghĩa
            </h4>
            <span id="match-score" class="text-xs bg-emerald-200 text-emerald-900 font-bold px-2 py-0.5 rounded-full">
              0/5 Cặp
            </span>
          </div>
          <p class="text-xs text-slate-600">Nhấp vào một thẻ ở Cột trái, sau đó nhấp vào thẻ tương ứng ở Cột phải để ghép nối chính xác:</p>
          
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4 pt-2">
            <!-- Cột Trái -->
            <div class="space-y-2">
              <div class="match-left p-2.5 rounded-xl bg-white border-2 border-slate-200 font-mono text-xs cursor-pointer hover:border-emerald-400 transition" data-id="1">
                A. n % 2 == 0
              </div>
              <div class="match-left p-2.5 rounded-xl bg-white border-2 border-slate-200 font-mono text-xs cursor-pointer hover:border-emerald-400 transition" data-id="2">
                B. (x &gt; 50) and (x &lt;= 100)
              </div>
              <div class="match-left p-2.5 rounded-xl bg-white border-2 border-slate-200 font-mono text-xs cursor-pointer hover:border-emerald-400 transition" data-id="3">
                C. (x &lt; 0) or (x &gt; 2)
              </div>
              <div class="match-left p-2.5 rounded-xl bg-white border-2 border-slate-200 font-mono text-xs cursor-pointer hover:border-emerald-400 transition" data-id="4">
                D. m % 400 == 0
              </div>
              <div class="match-left p-2.5 rounded-xl bg-white border-2 border-slate-200 font-mono text-xs cursor-pointer hover:border-emerald-400 transition" data-id="5">
                E. a != 0
              </div>
            </div>

            <!-- Cột Phải -->
            <div class="space-y-2">
              <div class="match-right p-2.5 rounded-xl bg-white border-2 border-slate-200 text-xs cursor-pointer hover:border-emerald-400 transition" data-id="3">
                1. Giá trị của x không thuộc đoạn [0; 2]
              </div>
              <div class="match-right p-2.5 rounded-xl bg-white border-2 border-slate-200 text-xs cursor-pointer hover:border-emerald-400 transition" data-id="1">
                2. Điều kiện kiểm tra số nguyên n là số chẵn
              </div>
              <div class="match-right p-2.5 rounded-xl bg-white border-2 border-slate-200 text-xs cursor-pointer hover:border-emerald-400 transition" data-id="5">
                3. Điều kiện hệ số a khác không để phương trình là bậc nhất
              </div>
              <div class="match-right p-2.5 rounded-xl bg-white border-2 border-slate-200 text-xs cursor-pointer hover:border-emerald-400 transition" data-id="4">
                4. Năm thế kỉ chia hết cho 400 (chắc chắn là năm nhuận)
              </div>
              <div class="match-right p-2.5 rounded-xl bg-white border-2 border-slate-200 text-xs cursor-pointer hover:border-emerald-400 transition" data-id="2">
                5. Giá trị của x nằm trong nửa khoảng (50; 100]
              </div>
            </div>
          </div>
          <div id="match-feedback" class="hidden mt-2 p-2 rounded-lg text-xs font-bold"></div>
        </div>

        <!-- 3.6 ĐIỀN TỪ KHUYẾT VÀO CÂU LỆNH -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h4 class="font-bold text-slate-900 flex items-center gap-2">
            <i class="ph-bold ph-pencil-line text-blue-600"></i> Thử thách tương tác 2: Điền cú pháp rẽ nhánh (Fill-in-the-blanks)
          </h4>
          <p class="text-xs text-slate-600">Điền từ khóa thích hợp vào ô trống dưới đây để hoàn thành chương trình:</p>
          <div class="p-3 bg-white rounded-lg border border-slate-200 font-mono text-xs leading-loose">
            # Kiểm tra số n là dương hay âm:<br>
            n = float(input("Nhập n: "))<br>
            <input type="text" class="blank-input" data-ans="if" placeholder="..."> n &gt; 0:<br>
            &nbsp;&nbsp;&nbsp;&nbsp;print("Số dương")<br>
            <input type="text" class="blank-input" data-ans="else" placeholder="...">:<br>
            &nbsp;&nbsp;&nbsp;&nbsp;print("Số không âm hoặc số âm")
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
            <p class="text-xs text-slate-500">Lập trình điều khiển rẽ nhánh trên Python IDLE</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-4 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <span class="font-bold text-emerald-800">Bài thực hành 1: Chương trình kiểm tra năm nhuận (SBT 19.6)</span>
          <p class="text-slate-600">
            Năm nhuận là năm chia hết cho 400 hoặc chia hết cho 4 nhưng không chia hết cho 100. Hãy hoàn thiện chương trình kiểm tra:
          </p>
          <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            m = int(input("Nhập năm: "))<br>
            if (m % 400 == 0) or ((m % 4 == 0) and (m % 100 != 0)):<br>
            &nbsp;&nbsp;&nbsp;&nbsp;print("Năm", m, "là năm nhuận")<br>
            else:<br>
            &nbsp;&nbsp;&nbsp;&nbsp;print("Năm", m, "không phải là năm nhuận")
          </div>
        </div>

        <!-- Dự đoán output -->
        <div class="p-4 rounded-xl bg-amber-50/60 border border-amber-200 space-y-3">
          <span class="font-bold text-amber-900 flex items-center gap-1.5">
            <i class="ph-bold ph-eye"></i> Thử thách dự đoán Output (SBT 19.4):
          </span>
          <p class="text-slate-700">Cho đoạn code sau, giá trị của <code>a, b, c</code> lần lượt là gì?</p>
          <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            a, b, c = 1, 2, 3<br>
            a = (a &lt; b) and (b &lt; c)<br>
            b = (b &lt; c) or (c % b == 0)<br>
            c = c % 2 != 0<br>
            print(a, b, c)
          </div>
          <div class="grid grid-cols-2 md:grid-cols-4 gap-2 pt-1">
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer text-center hover:bg-slate-50">
              <input type="radio" name="predict_q" value="A"> A. True True False
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer text-center hover:bg-slate-50">
              <input type="radio" name="predict_q" value="B"> B. True True True
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer text-center hover:bg-slate-50">
              <input type="radio" name="predict_q" value="C"> C. False True True
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer text-center hover:bg-slate-50">
              <input type="radio" name="predict_q" value="D"> D. False False False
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
            <p class="text-xs text-slate-500">Áp dụng giải quyết các bài toán khoa học và đời sống</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-4 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-purple-900">Bài toán 1: Giải phương trình bậc hai ax^2 + bx + c = 0 (SBT 19.11)</div>
          <p class="text-slate-700">
            Sử dụng câu lệnh if lồng nhau để phân loại nghiệm theo dấu của biệt thức <code>delta = b*b - 4*a*c</code>.
          </p>
          <button onclick="toggleAnswerApp('app-solution-1')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-code"></i> <span>Xem giải pháp Python</span>
          </button>
          <div id="app-solution-1" class="hidden p-3 rounded-lg bg-slate-900 text-emerald-400 font-mono text-xs space-y-1">
            <div class="text-slate-400"># ax^2 + bx + c = 0 (a != 0):</div>
            <div>a = float(input("Nhập a: "))</div>
            <div>b = float(input("Nhập b: "))</div>
            <div>c = float(input("Nhập c: "))</div>
            <div>delta = b*b - 4*a*c</div>
            <div>if delta == 0:</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;print("Phương trình có nghiệm kép x =", -b/(2*a))</div>
            <div>else:</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;if delta > 0:</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;x1 = (-b + delta**0.5)/(2*a)</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;x2 = (-b - delta**0.5)/(2*a)</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print("Phương trình có 2 nghiệm:", x1, "và", x2)</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;else:</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print("Phương trình vô nghiệm!")</div>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-purple-900">Bài toán 2: Tính tiền mua cam khuyến mại (SBT 19.8)</div>
          <p class="text-slate-700">
            Nếu mua trên 10kg cam, phần vượt quá 10kg chỉ tính giá bằng 90% đơn giá.
          </p>
          <button onclick="toggleAnswerApp('app-solution-2')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-code"></i> <span>Xem giải pháp Python</span>
          </button>
          <div id="app-solution-2" class="hidden p-3 rounded-lg bg-slate-900 text-emerald-400 font-mono text-xs space-y-1">
            <div>don_gia = float(input("Đơn giá 1 kg cam: "))</div>
            <div>so_cam = float(input("Số cam mua (kg): "))</div>
            <div>if so_cam &lt;= 10:</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;thanh_tien = so_cam * don_gia</div>
            <div>else:</div>
            <div>&nbsp;&nbsp;&nbsp;&nbsp;thanh_tien = 10 * don_gia + (so_cam - 10) * don_gia * 0.9</div>
            <div>print("Tổng số tiền phải trả là:", thanh_tien, "đồng")</div>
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
          <span class="font-bold text-emerald-900 text-sm">1. Biểu thức điều kiện</span>
          <p class="text-slate-700">
            • Chỉ nhận <code>True</code> hoặc <code>False</code>.<br>
            • So sánh bằng: <code>==</code> (không nhầm với <code>=</code>).<br>
            • Toán tử <code>and</code> (cả hai cùng đúng), <code>or</code> (ít nhất một đúng), <code>not</code> (phủ định).
          </p>
        </div>

        <div class="p-4 rounded-xl bg-blue-50/60 border border-blue-200 space-y-2">
          <span class="font-bold text-blue-900 text-sm">2. Cú pháp & Thụt lề</span>
          <p class="text-slate-700">
            • <code>if &lt;điều kiện&gt;:</code> bắt buộc có dấu hai chấm.<br>
            • Khối lệnh bên trong bắt buộc thụt lề 4 dấu cách.<br>
            • Từ khóa <code>else:</code> cùng cấp cột với từ khóa <code>if</code>.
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
          <p class="font-semibold text-slate-800">Câu 1: Câu lệnh rẽ nhánh dạng thiếu trong Python kết thúc dòng điều kiện bằng kí tự nào?</p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q1" value="A"> <span>A. Dấu chấm phẩy (;)</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q1" value="B"> <span>B. Dấu hai chấm (:)</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q1" value="C"> <span>C. Từ khóa then</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q1" value="D"> <span>D. Dấu ngoặc nhọn {</span>
            </label>
          </div>
          <div id="d1_q1_fb" class="hidden"></div>
        </div>

        <!-- Câu 2 -->
        <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <p class="font-semibold text-slate-800">Câu 2: Biểu thức Python nào sau đây kiểm tra: "x thuộc nửa khoảng (50; 100]"?</p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q2" value="A"> <span>A. (x &gt;= 50) and (x &lt; 100)</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q2" value="B"> <span>B. (x &gt; 50) and (x &lt;= 100)</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q2" value="C"> <span>C. (x &gt; 50) or (x &lt;= 100)</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q2" value="D"> <span>D. 50 &lt;= x &lt;= 100</span>
            </label>
          </div>
          <div id="d1_q2_fb" class="hidden"></div>
        </div>

        <!-- Câu 3 -->
        <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <p class="font-semibold text-slate-800">Câu 3: Trong Python, điều gì sẽ xảy ra nếu lập trình viên không thụt lề khối lệnh sau if?</p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q3" value="A"> <span>A. Chương trình báo lỗi IndentationError</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q3" value="B"> <span>B. Chương trình tự động nhận diện và chạy bình thường</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q3" value="C"> <span>C. Báo lỗi ValueError</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q3" value="D"> <span>D. Khối lệnh bị bỏ qua không chạy</span>
            </label>
          </div>
          <div id="d1_q3_fb" class="hidden"></div>
        </div>

        <!-- Câu 4 -->
        <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <p class="font-semibold text-slate-800">Câu 4: Kết quả của biểu thức <code>not (10 &gt; 5 and 3 == 4)</code> trong Python là:</p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q4" value="A"> <span>A. False</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q4" value="B"> <span>B. True</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q4" value="C"> <span>C. None</span>
            </label>
            <label class="p-2 bg-white rounded border border-slate-200 cursor-pointer hover:bg-slate-50 flex items-center gap-2">
              <input type="radio" name="d1_q4" value="D"> <span>D. Báo lỗi cú pháp SyntaxError</span>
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
            Cho đoạn chương trình kiểm tra năm nhuận dương lịch sau:
          </p>
          <div class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            m = int(input("Nhập năm: "))<br>
            if (m % 400 == 0) or ((m % 4 == 0) and (m % 100 != 0)):<br>
            &nbsp;&nbsp;&nbsp;&nbsp;print("Nhuận")<br>
            else:<br>
            &nbsp;&nbsp;&nbsp;&nbsp;print("Không nhuận")
          </div>
          <p class="text-xs text-slate-600">Xét tính đúng/sai của các nhận định dưới đây:</p>

          <div class="space-y-2">
            <div class="flex items-center justify-between p-2 bg-white rounded-lg border border-slate-200">
              <span class="text-xs">a) Khi nhập <code>m = 2024</code>, màn hình in ra kết quả <code>Nhuận</code>.</span>
              <div class="flex items-center gap-3">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_a" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_a" value="S"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2 bg-white rounded-lg border border-slate-200">
              <span class="text-xs">b) Khi nhập <code>m = 1900</code>, màn hình in ra kết quả <code>Nhuận</code>.</span>
              <div class="flex items-center gap-3">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_b" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_b" value="S"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2 bg-white rounded-lg border border-slate-200">
              <span class="text-xs">c) Năm 2000 là năm nhuận vì thỏa mãn điều kiện <code>m % 400 == 0</code>.</span>
              <div class="flex items-center gap-3">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_c" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="d2_q1_c" value="S"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2 bg-white rounded-lg border border-slate-200">
              <span class="text-xs">d) Nếu xóa bỏ dòng <code>else:</code> và lệnh sau nó, chương trình sẽ báo lỗi cú pháp và không thể chạy.</span>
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
            Câu hỏi: Em hãy viết câu lệnh điều kiện <code>if - else</code> để in ra chữ "Đạt" nếu điểm <code>dtb &gt;= 5.0</code>, ngược lại in ra "Chưa đạt".
          </p>
          <button onclick="toggleD3Answer()" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem đáp án mẫu</span>
          </button>
          <div id="d3_answer" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs font-mono">
            if dtb >= 5.0:<br>
            &nbsp;&nbsp;&nbsp;&nbsp;print("Đạt")<br>
            else:<br>
            &nbsp;&nbsp;&nbsp;&nbsp;print("Chưa đạt")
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
                12 BÀI TẬP (19.1 - 19.12)
              </span>
            </div>
            <p class="text-xs text-slate-500">Kèm đáp án & lời giải chi tiết chuẩn của tác giả viết sách (Trang 105 - 109 SBT)</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-4">
        
        <!-- Bài 19.1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 19.1: Em hãy viết biểu thức lôgic trong Python tương ứng với mỗi câu sau:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 40</span>
          </div>
          <p class="text-slate-700">
            a) Số x nhỏ hơn 50.<br>
            b) Số x nằm trong khoảng (50; 100].<br>
            c) Số x nằm trong đoạn [0; 50] hoặc lớn hơn 100.
          </p>
          <button onclick="toggleSbtAnswer('sbt_ans_1')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_1" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs font-mono space-y-1">
            <strong class="font-sans">Đáp án tác giả viết sách (Trang 105):</strong>
            <div>a) x &lt; 50</div>
            <div>b) (x &gt; 50) and (x &lt;= 100)</div>
            <div>c) ((x &gt;= 0) and (x &lt;= 50)) or (x &gt; 100)</div>
          </div>
        </div>

        <!-- Bài 19.2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 19.2: Em hãy tìm một vài giá trị m, n thoả mãn các biểu thức sau:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 40</span>
          </div>
          <div class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            a) 50%m == 0 and n%4 != 0<br>
            b) m%100 == 0 and m%400 != 0<br>
            c) n%5 == 0 or (n%5 != 0 and n%3 == 0)
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_2')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_2" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <strong>Đáp án tác giả viết sách (Trang 105):</strong>
            <p><strong>a)</strong> m là ước số của 50 và n không chia hết cho 4. Vậy có thể chọn, ví dụ: <code>m = 5, 10, 25,...; n = 3, 6, 7, 9,...</code></p>
            <p><strong>b)</strong> m chia hết cho 100 nhưng không chia hết cho 400. Vậy có thể chọn, ví dụ: <code>m = 200, 300, 500,...</code></p>
            <p><strong>c)</strong> n chia hết cho 5 hoặc n không chia hết cho 5 nhưng phải chia hết cho 3. Vậy có thể chọn, ví dụ: <code>n = 5, 6, 9, 10, 12,...</code></p>
          </div>
        </div>

        <!-- Bài 19.3 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 19.3: Em hãy viết biểu thức điều kiện tương ứng với các phát biểu sau:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 40</span>
          </div>
          <p class="text-slate-700">
            a) m chia hết cho 100 nhưng không chia hết cho 400.<br>
            b) x có giá trị không thuộc đoạn [0; 2].<br>
            c) x có giá trị thuộc khoảng (2; 4) hoặc thuộc khoảng (5; 6).
          </p>
          <button onclick="toggleSbtAnswer('sbt_ans_3')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_3" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs font-mono space-y-1">
            <strong class="font-sans">Đáp án tác giả viết sách (Trang 105):</strong>
            <div>a) (m%100==0) and (m%400!=0)</div>
            <div>b) not(x &gt;= 0 and x &lt;= 2) hoặc (x &lt; 0) or (x &gt; 2)</div>
            <div>c) (x &gt; 2 and x &lt; 4) or (x &gt; 5 and x &lt; 6)</div>
          </div>
        </div>

        <!-- Bài 19.4 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 19.4: Em hãy xác định giá trị của các biến a, b, c sau khi thực hiện các câu lệnh sau:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 40</span>
          </div>
          <div class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            a, b, c = 1, 2, 3<br>
            a = (a &lt; b) and (b &lt; c)<br>
            b = (b &lt; c) or (c%b==0)<br>
            c = c%2 != 0
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_4')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_4" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <strong>Đáp án tác giả viết sách (Trang 105):</strong>
            <p class="font-bold text-emerald-800">19.4. a = True, b = True, c = True.</p>
            <p><strong>Giải thích chi tiết:</strong></p>
            <p>• <code>a = (1 &lt; 2) and (2 &lt; 3) = True and True = True</code>.</p>
            <p>• <code>b = (2 &lt; 3) or (3 % 2 == 0) = True or False = True</code>.</p>
            <p>• <code>c = 3 % 2 != 0 ➔ 1 != 0 = True</code>.</p>
          </div>
        </div>

        <!-- Bài 19.5 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 19.5: Em hãy viết câu lệnh điều kiện để in ra các thông báo tương ứng tuỳ theo giá trị của số nguyên n là số chẵn hay số lẻ.</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 40</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_5')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_5" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 105):</strong>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1">if n%2 == 0:
    print("Số chẵn")
else:
    print("Số lẻ")</pre>
          </div>
        </div>

        <!-- Bài 19.6 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 19.6: Cho m là một năm dương lịch. Nếu m chia hết cho 400 hoặc m chia hết cho 4 nhưng không chia hết cho 100 thì năm đó là năm nhuận. Viết câu lệnh điều kiện in thông báo tương ứng.</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 40</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_6')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_6" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 106):</strong>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1">if (m%400==0) or ((m%4==0) and (m%100!=0)):
    print("Năm", m, "là năm nhuận")
else:
    print("Năm", m, "không phải là năm nhuận")</pre>
          </div>
        </div>

        <!-- Bài 19.7 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 19.7: Chỉ số BMI = can_nang / (chieu_cao^2). Phân loại Châu Á: BMI &lt; 18.5 (Thiếu cân); 18.5 - 22.9 (Bình thường); &gt;= 23 (Thừa cân). Viết chương trình tính và đưa ra thông báo.</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 40-41</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_7')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_7" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 106):</strong>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto"># Tính chỉ số BMI
can_nang = float(input("Cân nặng của bạn là: "))
chieu_cao = float(input("Chiều cao của bạn là: "))
BMI = can_nang/(chieu_cao*chieu_cao)
if BMI < 18.5:
    print("Bạn có vẻ gầy còm! BMI =", BMI, "Chịu khó ăn nhiều thêm nhé! : ) ")
if (BMI>=18.5) and (BMI < 23):
    print("Bạn có dáng chuẩn đấy! BMI =", BMI, "Tiếp tục phát huy nhé! : ) ")
if BMI >= 23:
    print("Bạn thừa cân rồi! BMI =", BMI, "Phải chịu khó tập thể thao và ăn nhiều hoa quả! : ) ")</pre>
          </div>
        </div>

        <!-- Bài 19.8 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 19.8: Bán cam khuyến mại: Nếu mua lớn hơn 10kg thì đơn giá phần vượt chỉ bằng 90% đơn giá cho 10kg cam đầu. Viết chương trình tính số tiền mua cam phải trả.</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 41</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_8')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_8" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 106):</strong>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">don_gia = float(input("Giá 1 kg cam là: "))
so_luong_mua = float(input("Số cam bạn mua: "))
if so_luong_mua <= 10:
    thanh_tien = so_luong_mua * don_gia
else:
    thanh_tien = 10 * don_gia + (so_luong_mua - 10) * don_gia * 0.9
print("Số tiền phải trả là: ", thanh_tien)</pre>
          </div>
        </div>

        <!-- Bài 19.9 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 19.9: Nhập 3 số dương a, b, c, kiểm tra xem có thể là độ dài các cạnh tam giác hay không, nếu có tính chu vi và diện tích theo công thức Heron.</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 41</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_9')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_9" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 106-107):</strong>
            <p>Ba số a, b, c là các cạnh tam giác nếu: <code>(a + b - c &gt; 0) and (b + c - a &gt; 0) and (c + a - b &gt; 0)</code>.</p>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">a = float(input("Nhập số a: "))
b = float(input("Nhập số b: "))
c = float(input("Nhập số c: "))
if (a + b - c > 0) and (b + c - a > 0) and (c + a - b > 0):
    p = (a + b + c)/2
    S_tamgiac = (p*(p - a)*(p - b)*(p - c))**0.5
    print("Chu vi tam giác =: ", p*2)
    print("Diện tích tam giác =: ", S_tamgiac)
else:
    print("Ba số đã cho không phải là độ dài các cạnh của một tam giác")</pre>
          </div>
        </div>

        <!-- Bài 19.10 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 19.10: Em hãy viết chương trình giải phương trình bậc nhất dạng tổng quát ax + b = c, các hệ số a, b, c nhập từ bàn phím.</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 41</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_10')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_10" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <strong>Đáp án tác giả viết sách (Trang 107):</strong>
            <p>• a != 0: nghiệm x = (c - b)/a.<br>• a == 0 và c - b == 0: vô số nghiệm.<br>• a == 0 và c - b != 0: vô nghiệm.</p>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">a = float(input("Nhập số a: "))
b = float(input("Nhập số b: "))
c = float(input("Nhập số c: "))
if a != 0:
    print("Phương trình có nghiệm duy nhất x = ", (c - b)/a)
else:
    if c - b == 0:
        print("Phương trình có vô số nghiệm (x có thể là một số bất kì)!")
    else:
        print("Phương trình đã cho vô nghiệm!")</pre>
          </div>
        </div>

        <!-- Bài 19.11 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 19.11: Em hãy viết chương trình giải phương trình bậc hai dạng tổng quát ax^2 + bx + c = 0 (với a khác 0).</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 41</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_11')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_11" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 108):</strong>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">a = float(input("Nhập số a (a <> 0): "))
b = float(input("Nhập số b: "))
c = float(input("Nhập số c: "))
delta = b*b - 4*a*c
if delta == 0:
    print("Phương trình có nghiệm kép x1 = x2 = ", -b/(2*a))
else:
    if delta > 0:
        print("Phương trình có 2 nghiệm x1 = ", (-b + delta**0.5)/(2*a), "và x2 = ", (-b - delta**0.5)/(2*a))
    else:
        print("Phương trình đã cho vô nghiệm!")</pre>
          </div>
        </div>

        <!-- Bài 19.12 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 19.12: Tính tiền điện tiêu thụ theo 4 bậc thang: bậc 1 (0-50 kWh), bậc 2 (51-100 kWh), bậc 3 (101-200 kWh), bậc 4 (> 200 kWh).</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 41</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_12')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem gợi ý / Đáp án tác giả</span>
          </button>
          <div id="sbt_ans_12" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs">
            <strong>Đáp án tác giả viết sách (Trang 108-109):</strong>
            <pre class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded mt-1 overflow-x-auto">don_gia1 = int(input("Đơn giá điện 1: "))
don_gia2 = int(input("Đơn giá điện 2: "))
don_gia3 = int(input("Đơn giá điện 3: "))
don_gia4 = int(input("Đơn giá điện 4: "))
so_kW_tieuthu = int(input("Lượng điện tiêu thụ: "))
if so_kW_tieuthu <= 50:
    tien_dien = don_gia1 * so_kW_tieuthu
else:
    if so_kW_tieuthu <= 100:
        tien_dien = don_gia1 * 50 + don_gia2 * (so_kW_tieuthu - 50)
    else:
        if so_kW_tieuthu <= 200:
            tien_dien = don_gia1 * 50 + don_gia2 * 50 + don_gia3 * (so_kW_tieuthu - 100)
        else:
            tien_dien = don_gia1 * 50 + don_gia2 * 50 + don_gia3 * 100 + don_gia4 * (so_kW_tieuthu - 200)
print("Tiền điện phải trả là: ", tien_dien, "đồng")</pre>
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
        fb.innerHTML = "✅ Chính xác! Cấu trúc rẽ nhánh (IF - ELSE) giúp chương trình biết ra quyết định tùy biến theo điều kiện.";
      } else {
        fb.className = "text-xs font-bold text-rose-600";
        fb.innerHTML = "❌ Chưa chính xác. Đáp án đúng là B (Cấu trúc rẽ nhánh IF - ELSE).";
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
        if (cmd === '15 > 4 and 10 == 20') {
          outLine.textContent = 'False';
        } else if (cmd === '15 > 4 or 10 == 20') {
          outLine.textContent = 'True';
        } else if (cmd.includes('2024')) {
          outLine.textContent = 'True';
        } else if (cmd === 'not (5 > 10)') {
          outLine.textContent = 'True';
        } else if (cmd.includes('==') || cmd.includes('>') || cmd.includes('<') || cmd.includes('!=')) {
          outLine.textContent = 'True';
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
            fb.innerHTML = "🎉 Xuất sắc! Bạn đã ghép nối chính xác 100% tất cả các biểu thức điều kiện!";
          }
        } else {
          fb.classList.remove('hidden');
          fb.className = "p-3 rounded-xl text-xs font-bold bg-rose-100 text-rose-900 border border-rose-300";
          fb.innerHTML = "❌ Chưa chính xác, hãy đọc kĩ lại ý nghĩa và thử lại nhé!";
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
        fb.textContent = "🎉 Hoàn hảo! Bạn đã điền chính xác cú pháp câu lệnh if - else!";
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
        fb.innerHTML = "✅ Chính xác! Cả 3 biến a, b, c đều nhận giá trị True (Xem lời giải chi tiết tại SBT 19.4).";
      } else {
        fb.className = "text-xs font-bold text-rose-600";
        fb.innerHTML = "❌ Chưa đúng! Đáp án đúng là B (True True True).";
      }
    }

    // 7. Xem đáp án vận dụng
    function toggleAnswerApp(appId) {
      const el = document.getElementById(appId);
      if (el) el.classList.toggle('hidden');
    }

    // 8. Chấm điểm Trắc nghiệm Dạng 1
    const d1_answers = {"d1_q1": "B", "d1_q2": "B", "d1_q3": "A", "d1_q4": "B"};
    const d1_exps = {
      "d1_q1": "Dòng lệnh if luôn kết thúc bằng dấu hai chấm (:).",
      "d1_q2": "(x > 50) and (x <= 100) biểu diễn chính xác nửa khoảng (50; 100].",
      "d1_q3": "Không thụt lề câu lệnh bên trong if sẽ bị lỗi IndentationError.",
      "d1_q4": "10 > 5 là True, 3 == 4 là False; True and False = False; not False = True."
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
    const d2_answers = {"d2_q1_a": "D", "d2_q1_b": "S", "d2_q1_c": "D", "d2_q1_d": "S"};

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
        fb.innerHTML = `Bạn trả lời đúng <strong>${correctCount}/4 ý</strong>. Điểm đạt được: <strong>${score} điểm</strong>.<br><span class="text-[11px] text-slate-600">Giải thích: 1900 chia hết cho 100 nhưng không chia hết cho 400 nên KHÔNG phải năm nhuận. Bỏ else thì câu lệnh chuyển sang dạng thiếu vẫn chạy bình thường.</span>`;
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
    out_path = os.path.join(out_dir, "bai-19-cau-lenh-re-nhanh-if.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Da tao thanh cong file HTML tai: {out_path}")

if __name__ == "__main__":
    generate_html()
