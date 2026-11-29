# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 22: Kiểu dữ liệu danh sách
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
  <title>Môn Tin học 10 - Bài 22: Kiểu dữ liệu danh sách | VietTeach</title>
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
        <h1 class="text-sm font-bold text-white uppercase tracking-tight truncate">BÀI 22: Kiểu dữ liệu danh sách (List)</h1>
        <div class="flex items-center justify-center gap-2 mt-1">
          <div class="w-32 bg-white/20 rounded-full h-1.5 overflow-hidden">
            <div id="progress-bar" class="bg-amber-400 h-1.5 rounded-full transition-all duration-300" style="width: 0%"></div>
          </div>
          <span id="progress-text" class="text-[10px] font-mono font-bold text-emerald-200">0/8 mục</span>
        </div>
      </div>

      <!-- Action Buttons (Downloads Word + PPTX) -->
      <div class="flex items-center gap-2">
        <a href="bai-22-kieu-du-lieu-danh-sach.docx" download class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-white/10 hover:bg-white/20 text-white text-xs font-semibold border border-white/20 transition shadow-sm" title="Tải Kế hoạch bài dạy Word (CV 5512)">
          <i class="ph-bold ph-file-doc text-blue-300"></i>
          <span class="hidden sm:inline">Giáo án Word</span>
        </a>
        <a href="bai-22-kieu-du-lieu-danh-sach.pptx" download class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-amber-500 hover:bg-amber-600 text-slate-900 text-xs font-bold transition shadow-sm" title="Tải bài giảng PowerPoint 16:9 chuẩn">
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
            <li>Hiểu khái niệm kiểu dữ liệu danh sách (list), tập hợp dãy phần tử có thứ tự.</li>
            <li>Nắm vững cách đánh chỉ số index từ 0 đến len - 1 và chỉ số âm từ -1.</li>
            <li>Thành thạo các thao tác: truy cập, gán lại, len(), del, ghép nối (+), append().</li>
            <li>Phân biệt 2 cách duyệt danh sách bằng for (theo giá trị và theo chỉ số).</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
          <div class="flex items-center gap-2 font-bold text-blue-800">
            <i class="ph-fill ph-lightning text-base text-blue-600"></i> Về năng lực
          </div>
          <ul class="list-disc list-inside space-y-1.5 text-slate-600">
            <li><strong>NLa:</strong> Nhận biết đúng cấu trúc list, giải thích sự thay đổi kích thước danh sách.</li>
            <li><strong>NLc:</strong> Cài đặt thuật toán tính tổng, đếm phần tử, tìm Max/Min, đảo ngược danh sách.</li>
            <li><strong>Giải quyết vấn đề:</strong> Quản lý dữ liệu khảo sát nhiều trường bằng danh sách song song.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
          <div class="flex items-center gap-2 font-bold text-amber-800">
            <i class="ph-fill ph-shield-check text-base text-amber-600"></i> Về phẩm chất
          </div>
          <ul class="list-disc list-inside space-y-1.5 text-slate-600">
            <li>Cẩn thận, chính xác khi truy xuất chỉ số mảng để tránh lỗi IndexError.</li>
            <li>Ý thức tổ chức dữ liệu khoa học, logic trong giải quyết bài toán thực tế.</li>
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
            <p class="text-xs text-slate-500">Khám phá nhu cầu gom nhiều phần tử dữ liệu vào một biến duy nhất</p>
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
            Giả sử em cần viết chương trình quản lý điểm kiểm tra Tin học của <strong>45 bạn học sinh</strong> trong lớp để tính điểm trung bình chung và tìm bạn có điểm số cao nhất.
          </p>
          <p>
            Nếu dùng biến đơn lẻ, ta phải khai báo: <code class="bg-amber-100 px-1 py-0.5 rounded text-amber-900">diem1, diem2, ..., diem45</code>. Khi cần tính tổng hay tìm điểm lớn nhất, ta phải viết một biểu thức cộng 45 số hoặc 45 lệnh rẽ nhánh rườm rà và không thể dùng vòng lặp để xử lý tự động!
          </p>
          <p class="font-semibold text-emerald-800">
            👉 Trong Python, có cấu trúc dữ liệu nào cho phép ta gom 45 con số này vào MỘT TÊN BIẾN DUY NHẤT và có thể truy cập từng con số theo thứ tự hay không?
          </p>
        </div>

        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 space-y-3">
          <p class="font-bold text-slate-800">Câu hỏi tương tác khởi động: Kiểu dữ liệu nào trong Python lưu trữ một tập hợp phần tử có thứ tự?</p>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2" id="warmup-options">
            <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-xs font-medium transition">
              A. Kiểu số nguyên <code>int</code>
            </button>
            <button onclick="checkWarmupAnswer(this, true)" class="p-3 text-left rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-xs font-medium transition">
              B. Kiểu danh sách <code>list</code>
            </button>
            <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-xs font-medium transition">
              C. Kiểu logic <code>bool</code>
            </button>
            <button onclick="checkWarmupAnswer(this, false)" class="p-3 text-left rounded-lg border border-slate-200 bg-white hover:bg-slate-100 text-xs font-medium transition">
              D. Kiểu số thực <code>float</code>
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
            <p class="text-xs text-slate-500">Toàn bộ kiến thức trọng tâm về Kiểu dữ liệu danh sách (List)</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-6 text-xs md:text-sm text-slate-700">

        <!-- 3.1 Khái niệm List -->
        <div class="space-y-3">
          <h3 class="text-base font-bold text-slate-900 flex items-center gap-2">
            <span class="w-6 h-6 rounded-full bg-emerald-600 text-white flex items-center justify-center text-xs">1</span>
            Khái niệm Danh sách và Cách khởi tạo
          </h3>
          <div class="p-4 bg-emerald-50/50 rounded-xl border border-emerald-200 space-y-2">
            <p><strong>Danh sách (list)</strong> trong Python là một dãy các giá trị (phần tử) có thứ tự, được đặt trong cặp dấu ngoặc vuông <code class="bg-emerald-100 text-emerald-900 px-1 py-0.5 rounded font-bold">[ ]</code> và phân cách nhau bởi dấu phẩy <code class="bg-emerald-100 text-emerald-900 px-1 py-0.5 rounded font-bold">,</code>.</p>
            <p><strong>Đặc điểm đặc biệt của List trong Python:</strong></p>
            <ul class="list-disc list-inside space-y-1 text-slate-600 pl-2">
              <li>Các phần tử trong danh sách có thể chứa <strong>nhiều kiểu dữ liệu khác nhau</strong> (số nguyên, số thực, xâu kí tự, boolean).</li>
              <li>Danh sách là kiểu dữ liệu có thể thay đổi (<strong>mutable</strong>): có thể thêm, bớt hoặc sửa đổi các phần tử sau khi tạo.</li>
            </ul>
          </div>
          <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-xl shadow-inner">
            <div class="text-slate-400"># Các cách khởi tạo danh sách trong Python:</div>
            ds_rong = []                        <span class="text-slate-500"># Danh sách rỗng (độ dài = 0)</span><br>
            ds_so = [1, 2, 3, 10]               <span class="text-slate-500"># Danh sách các số nguyên</span><br>
            A = [1, 2, 3, 10, 'Việt', True]     <span class="text-slate-500"># Đa kiểu dữ liệu: int, str, bool (SBT 22.1)</span><br>
            zeros = [0] * 5                     <span class="text-slate-500"># Danh sách 5 số 0: [0, 0, 0, 0, 0]</span>
          </div>
        </div>

        <!-- 3.2 Chỉ số & len() -->
        <div class="space-y-3 pt-2">
          <h3 class="text-base font-bold text-slate-900 flex items-center gap-2">
            <span class="w-6 h-6 rounded-full bg-emerald-600 text-white flex items-center justify-center text-xs">2</span>
            Chỉ số (Index) và Cách truy cập phần tử
          </h3>
          <p>Mỗi phần tử trong danh sách được gán một số thứ tự vị trí gọi là <strong>chỉ số (index)</strong>:</p>
          <div class="overflow-x-auto">
            <table class="min-w-full text-center border-collapse border border-slate-200 text-xs font-mono">
              <tr class="bg-slate-100">
                <td class="p-2 font-bold text-slate-500 font-sans">Chỉ số dương (trái qua phải)</td>
                <td class="p-2 font-bold text-emerald-700">0</td>
                <td class="p-2 font-bold text-emerald-700">1</td>
                <td class="p-2 font-bold text-emerald-700">2</td>
                <td class="p-2 font-bold text-emerald-700">3</td>
                <td class="p-2 font-bold text-emerald-700">4</td>
                <td class="p-2 font-bold text-emerald-700">5</td>
              </tr>
              <tr class="bg-emerald-50 text-emerald-900 font-bold text-sm">
                <td class="p-2 font-bold text-slate-700 font-sans">Giá trị phần tử A</td>
                <td class="p-2 border">1</td>
                <td class="p-2 border">2</td>
                <td class="p-2 border">3</td>
                <td class="p-2 border">10</td>
                <td class="p-2 border">'Việt'</td>
                <td class="p-2 border">True</td>
              </tr>
              <tr class="bg-slate-100">
                <td class="p-2 font-bold text-slate-500 font-sans">Chỉ số âm (phải qua trái)</td>
                <td class="p-2 font-bold text-blue-700">-6</td>
                <td class="p-2 font-bold text-blue-700">-5</td>
                <td class="p-2 font-bold text-blue-700">-4</td>
                <td class="p-2 font-bold text-blue-700">-3</td>
                <td class="p-2 font-bold text-blue-700">-2</td>
                <td class="p-2 font-bold text-blue-700">-1</td>
              </tr>
            </table>
          </div>
          <div class="p-3 bg-amber-50 rounded-xl border border-amber-200 text-xs text-amber-900 space-y-1">
            <p><strong>⚠️ Cảnh báo lỗi IndexError:</strong> Danh sách A có 6 phần tử thì chỉ số hợp lệ là từ <code class="bg-amber-100 px-1 py-0.5 rounded font-bold">0</code> đến <code class="bg-amber-100 px-1 py-0.5 rounded font-bold">5</code>. Nếu truy cập <code class="bg-amber-100 px-1 py-0.5 rounded font-bold">A[6]</code>, chương trình sẽ báo lỗi dừng ngay lập tức: <em>IndexError: list index out of range</em>.</p>
          </div>
        </div>

        <!-- 3.3 Các thao tác cơ bản -->
        <div class="space-y-3 pt-2">
          <h3 class="text-base font-bold text-slate-900 flex items-center gap-2">
            <span class="w-6 h-6 rounded-full bg-emerald-600 text-white flex items-center justify-center text-xs">3</span>
            Các thao tác cơ bản trên Danh sách
          </h3>
          <div class="grid md:grid-cols-2 gap-3">
            <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
              <h4 class="font-bold text-emerald-800 flex items-center gap-1.5">
                <i class="ph-bold ph-pencil-simple"></i> Gán lại và Xoá phần tử
              </h4>
              <p>• <strong>Gán lại giá trị:</strong> <code class="bg-slate-200 px-1 rounded">A[1] = 4</code> (thay đổi giá trị phần tử tại vị trí 1).</p>
              <p>• <strong>Lệnh del xoá đầu:</strong> <code class="bg-slate-200 px-1 rounded">del A[0]</code> (xoá phần tử đầu tiên, kích thước giảm 1).</p>
              <p>• <strong>Lệnh del xoá cuối:</strong> <code class="bg-slate-200 px-1 rounded">del A[-1]</code> hoặc <code class="bg-slate-200 px-1 rounded">del A[len(A)-1]</code>.</p>
              <p>• <strong>Lệnh del xoá vị trí bất kỳ:</strong> <code class="bg-slate-200 px-1 rounded">del A[i]</code>.</p>
            </div>
            <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
              <h4 class="font-bold text-blue-800 flex items-center gap-1.5">
                <i class="ph-bold ph-plus-circle"></i> Ghép nối và Thêm phần tử
              </h4>
              <p>• <strong>Ghép danh sách (+):</strong> <code class="bg-slate-200 px-1 rounded">A = [0, 2] + A</code> (chèn 0, 2 vào đầu danh sách).</p>
              <p>• <strong>Nối vào cuối (+):</strong> <code class="bg-slate-200 px-1 rounded">A = A + [15]</code> (nối số 15 vào cuối danh sách).</p>
              <p>• <strong>Phương thức append():</strong> <code class="bg-slate-200 px-1 rounded">A.append(15)</code> (thêm trực tiếp vào cuối, rất nhanh và tiết kiệm bộ nhớ).</p>
              <p>• <strong>Hàm len(A):</strong> Trả về số lượng phần tử hiện tại của danh sách.</p>
            </div>
          </div>
        </div>

        <!-- 3.4 Duyệt danh sách bằng for -->
        <div class="space-y-3 pt-2">
          <h3 class="text-base font-bold text-slate-900 flex items-center gap-2">
            <span class="w-6 h-6 rounded-full bg-emerald-600 text-white flex items-center justify-center text-xs">4</span>
            Hai phương pháp duyệt Danh sách bằng vòng lặp for
          </h3>
          <div class="overflow-x-auto">
            <table class="min-w-full text-xs border border-slate-200 rounded-xl overflow-hidden">
              <thead class="bg-emerald-700 text-white">
                <tr>
                  <th class="p-2.5 text-left font-bold">Tiêu chí</th>
                  <th class="p-2.5 text-left font-bold">Cách 1: Duyệt theo GIÁ TRỊ</th>
                  <th class="p-2.5 text-left font-bold">Cách 2: Duyệt theo CHỈ SỐ</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-200 bg-white">
                <tr>
                  <td class="p-2.5 font-bold text-slate-800">Cú pháp</td>
                  <td class="p-2.5 font-mono text-emerald-700">for x in A:<br>&nbsp;&nbsp;&nbsp;&nbsp;&lt;khối lệnh&gt;</td>
                  <td class="p-2.5 font-mono text-blue-700">for i in range(len(A)):<br>&nbsp;&nbsp;&nbsp;&nbsp;&lt;khối lệnh với A[i]&gt;</td>
                </tr>
                <tr class="bg-slate-50">
                  <td class="p-2.5 font-bold text-slate-800">Biến chạy</td>
                  <td class="p-2.5">Biến <code class="bg-slate-200 px-1 rounded">x</code> lần lượt nhận trực tiếp từng giá trị phần tử</td>
                  <td class="p-2.5">Biến <code class="bg-slate-200 px-1 rounded">i</code> nhận các chỉ số nguyên từ <code class="bg-slate-200 px-1 rounded">0</code> đến <code class="bg-slate-200 px-1 rounded">len(A) - 1</code></td>
                </tr>
                <tr>
                  <td class="p-2.5 font-bold text-slate-800">Khi nào sử dụng?</td>
                  <td class="p-2.5">Khi chỉ cần <strong>đọc dữ liệu</strong> để tính tổng, đếm, in ra màn hình.</td>
                  <td class="p-2.5">Khi cần <strong>thay đổi giá trị</strong> phần tử (<code class="bg-slate-200 px-1 rounded">A[i] = A[i] + 3</code>) hoặc cần biết vị trí index.</td>
                </tr>
              </tbody>
            </table>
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
            <p class="text-xs text-slate-500">Chạy thử các đoạn mã thao tác danh sách trực tiếp trên trình duyệt</p>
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
            1. Khởi tạo & len()
          </button>
          <button onclick="loadSimSnippet(2)" class="sim-tab px-3 py-1.5 rounded-lg bg-slate-100 text-slate-700 font-medium hover:bg-slate-200 transition">
            2. Chỉ số âm & del
          </button>
          <button onclick="loadSimSnippet(3)" class="sim-tab px-3 py-1.5 rounded-lg bg-slate-100 text-slate-700 font-medium hover:bg-slate-200 transition">
            3. Ghép nối list (+)
          </button>
          <button onclick="loadSimSnippet(4)" class="sim-tab px-3 py-1.5 rounded-lg bg-slate-100 text-slate-700 font-medium hover:bg-slate-200 transition">
            4. Tìm Max trong list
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
              <span class="text-xs text-slate-400 font-mono ml-2">python3 interactive_list.py</span>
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
            <p class="text-xs text-slate-500">Củng cố thao tác chỉ số và câu lệnh xử lý danh sách</p>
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
              <i class="ph-fill ph-shuffle text-indigo-600"></i> Bài 1: Ghép câu lệnh Python với chức năng tương ứng
            </h3>
            <span id="match-score" class="text-xs font-bold text-indigo-700 bg-indigo-100 px-2 py-0.5 rounded-full">0/4 cặp</span>
          </div>
          <p class="text-slate-600">Bấm chọn 1 ô ở Cột A (Mã lệnh) rồi bấm chọn 1 ô ở Cột B (Ý nghĩa) để tạo cặp tương ứng:</p>
          
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3 mt-2">
            <!-- Left Column -->
            <div class="space-y-2" id="match-col-left">
              <div onclick="selectMatchCard(this, 'L1')" data-id="L1" class="match-card p-3 rounded-lg border border-slate-200 bg-white font-mono text-xs cursor-pointer hover:border-emerald-400 transition">
                len(A)
              </div>
              <div onclick="selectMatchCard(this, 'L2')" data-id="L2" class="match-card p-3 rounded-lg border border-slate-200 bg-white font-mono text-xs cursor-pointer hover:border-emerald-400 transition">
                del A[0]
              </div>
              <div onclick="selectMatchCard(this, 'L3')" data-id="L3" class="match-card p-3 rounded-lg border border-slate-200 bg-white font-mono text-xs cursor-pointer hover:border-emerald-400 transition">
                A = [0, 2] + A
              </div>
              <div onclick="selectMatchCard(this, 'L4')" data-id="L4" class="match-card p-3 rounded-lg border border-slate-200 bg-white font-mono text-xs cursor-pointer hover:border-emerald-400 transition">
                A[-1]
              </div>
            </div>

            <!-- Right Column (shuffled) -->
            <div class="space-y-2" id="match-col-right">
              <div onclick="selectMatchCard(this, 'R2')" data-id="R2" data-target="L2" class="match-card p-3 rounded-lg border border-slate-200 bg-white text-xs cursor-pointer hover:border-emerald-400 transition">
                Xoá phần tử đầu tiên của danh sách
              </div>
              <div onclick="selectMatchCard(this, 'R4')" data-id="R4" data-target="L4" class="match-card p-3 rounded-lg border border-slate-200 bg-white text-xs cursor-pointer hover:border-emerald-400 transition">
                Truy cập phần tử cuối cùng của danh sách
              </div>
              <div onclick="selectMatchCard(this, 'R1')" data-id="R1" data-target="L1" class="match-card p-3 rounded-lg border border-slate-200 bg-white text-xs cursor-pointer hover:border-emerald-400 transition">
                Trả về độ dài (số lượng phần tử) của danh sách
              </div>
              <div onclick="selectMatchCard(this, 'R3')" data-id="R3" data-target="L3" class="match-card p-3 rounded-lg border border-slate-200 bg-white text-xs cursor-pointer hover:border-emerald-400 transition">
                Chèn hai số 0 và 2 vào đầu danh sách
              </div>
            </div>
          </div>
          <div id="match-alert" class="hidden p-2 rounded-lg text-xs font-bold"></div>
        </div>

        <!-- Game 2: Fill in the Blanks -->
        <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-800 flex items-center gap-1.5">
            <i class="ph-fill ph-textbox text-emerald-600"></i> Bài 2: Điền từ/cụm từ còn thiếu vào chỗ trống
          </h3>
          <p class="text-slate-600">Điền từ thích hợp vào các ô trống bên dưới (Gợi ý: <code>0</code>, <code>len</code>, <code>ngoặc vuông</code>, <code>del</code>):</p>
          
          <div class="p-4 bg-white rounded-xl border border-slate-200 leading-loose text-slate-800 space-y-2">
            <p>
              1. Trong Python, danh sách được biểu diễn bên trong cặp dấu 
              <input type="text" id="blank-1" class="blank-input" placeholder="...">.
            </p>
            <p>
              2. Phần tử đầu tiên trong danh sách luôn có chỉ số bắt đầu bằng 
              <input type="text" id="blank-2" class="blank-input" placeholder="...">.
            </p>
            <p>
              3. Để lấy số lượng phần tử của danh sách A, ta sử dụng hàm 
              <input type="text" id="blank-3" class="blank-input" placeholder="..."> (A).
            </p>
            <p>
              4. Để xoá một phần tử tại vị trí chỉ số đã biết, ta dùng câu lệnh 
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
            <p class="font-bold text-slate-800">Câu 1 (SBT 22.1). Cho danh sách A = [1, 2, 3, 10, 'Việt', True]. Lệnh print(A[2], A[4], A[5], len(A)) cho kết quả gì?</p>
            <div class="space-y-1.5 pl-2">
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_1" value="A" class="text-emerald-600">
                <span>A. 2 10 Việt 6</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_1" value="B" class="text-emerald-600">
                <span>B. 3 'Việt' True 5</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_1" value="C" class="text-emerald-600">
                <span>C. 3 Việt True 6</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_1" value="D" class="text-emerald-600">
                <span>D. 3 Việt True 5</span>
              </label>
            </div>
            <div id="mcq-feedback-1" class="hidden text-xs font-bold mt-1"></div>
          </div>

          <!-- Q2 -->
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <p class="font-bold text-slate-800">Câu 2. Cho danh sách A = [10, 20, 30, 40]. Sau khi thực hiện lệnh del A[1], danh sách A có giá trị là:</p>
            <div class="space-y-1.5 pl-2">
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_2" value="A" class="text-emerald-600">
                <span>A. [20, 30, 40]</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_2" value="B" class="text-emerald-600">
                <span>B. [10, 30, 40]</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_2" value="C" class="text-emerald-600">
                <span>C. [10, 20, 40]</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="mcq_2" value="D" class="text-emerald-600">
                <span>D. [10, 20, 30]</span>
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
              Câu 3. Cho danh sách A = [1, -2, -3.5, 4, 6, -2.5]. Xét tính đúng/sai của các phát biểu sau:
            </p>
            <div class="space-y-2">
              <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
                <span class="text-xs">a) Lệnh <code>len(A)</code> trả về kết quả là 6.</span>
                <div class="flex items-center gap-3">
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_a" value="T"> Đúng</label>
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_a" value="F"> Sai</label>
                </div>
              </div>
              <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
                <span class="text-xs">b) Phần tử cuối cùng của A là <code>A[-1]</code> có giá trị bằng 1.</span>
                <div class="flex items-center gap-3">
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_b" value="T"> Đúng</label>
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_b" value="F"> Sai</label>
                </div>
              </div>
              <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
                <span class="text-xs">c) Tổng các phần tử dương trong A (1 + 4 + 6) bằng 11 (SBT 22.3a).</span>
                <div class="flex items-center gap-3">
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_c" value="T"> Đúng</label>
                  <label class="flex items-center gap-1 text-xs cursor-pointer"><input type="radio" name="tf_1_c" value="F"> Sai</label>
                </div>
              </div>
              <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
                <span class="text-xs">d) Khi thực hiện lệnh <code>A[6]</code>, chương trình in ra phần tử rỗng.</span>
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
              Câu 4. Cho danh sách <code>A = [2, 4, 6]</code>. Sau khi thực hiện lệnh <code>A = A + [8, 10]</code>, độ dài của danh sách A bằng bao nhiêu?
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
            <p class="text-xs text-slate-500">Hai bài toán rèn luyện kỹ năng xử lý danh sách thực tế</p>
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
              <span class="text-slate-400 font-mono text-[10px]">dao_nguoc_list.py</span>
            </div>
            <h3 class="font-bold text-slate-900">Đảo ngược danh sách bằng lệnh cơ bản (SBT 22.6)</h3>
            <p class="text-slate-600">
              Cho danh sách họ tên <code class="bg-slate-200 px-1 rounded">A = ['Long', 'Thế', 'Phạm']</code>. Viết chương trình tạo danh sách B có thứ tự các phần tử đảo ngược mà không dùng hàm đảo ngược có sẵn.
            </p>
            <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
              # Gợi ý thuật toán:<br>
              B = []<br>
              while len(A) > 0:<br>
              &nbsp;&nbsp;&nbsp;&nbsp;B.append(A[len(A) - 1])<br>
              &nbsp;&nbsp;&nbsp;&nbsp;del A[len(A) - 1]
            </div>
          </div>
        </div>

        <!-- Lab 2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 flex flex-col justify-between">
          <div class="space-y-2">
            <div class="flex items-center justify-between">
              <span class="bg-blue-100 text-blue-800 text-[10px] font-bold px-2 py-0.5 rounded-full">Nhiệm vụ 2 (13 phút)</span>
              <span class="text-slate-400 font-mono text-[10px]">khao_sat_thu_nhap.py</span>
            </div>
            <h3 class="font-bold text-slate-900">Khảo sát thu nhập và Thống kê hộ nghèo (SBT 22.8 - 22.9)</h3>
            <p class="text-slate-600">
              Nhập họ tên và mức thu nhập của n hộ gia đình vào 2 danh sách song song. Tính thu nhập bình quân của toàn bộ các hộ, đếm số hộ nghèo (&lt; 20 triệu) và tính thu nhập bình quân của riêng nhóm hộ nghèo này.
            </p>
            <div class="p-3 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
              # Output yêu cầu:<br>
              - Thu nhập bình quân cả xã/phường.<br>
              - Số hộ nghèo (&lt; 20 triệu).<br>
              - Thu nhập bình quân của nhóm hộ nghèo.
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
                10 BÀI TẬP (22.1 - 22.10)
              </span>
            </div>
            <p class="text-xs text-slate-500">Kèm hướng dẫn thuật toán & mã nguồn Python chuẩn xác (Trang 117 - 120 SBT)</p>
          </div>
        </div>
        <span class="status-badge hidden text-xs bg-emerald-100 text-emerald-800 font-bold px-2.5 py-1 rounded-full">
          ✓ Đã đọc
        </span>
      </div>

      <div class="space-y-4">
        
        <!-- Bài 22.1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 22.1: Cho danh sách A = [1, 2, 3, 10, 'Việt', True]. Xác định kết quả in:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 46</span>
          </div>
          <div class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            print(A[2], A[4], A[5], len(A))
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_1')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_1" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 117):</strong> Câu lệnh in ra màn hình: <code>3 Việt True 6</code></p>
            <p><strong>Giải thích chi tiết:</strong> Chỉ số bắt đầu từ 0: A[0]=1, A[1]=2, A[2]=3, A[3]=10, A[4]='Việt', A[5]=True. Hàm len(A) trả về tổng số phần tử là 6.</p>
          </div>
        </div>

        <!-- Bài 22.2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 22.2: Với danh sách A ở Câu 22.1, các câu lệnh sau cho kết quả gì?</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 46</span>
          </div>
          <div class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            a) del A[0]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;b) A = [0, 2] + A<br>
            c) A[1] = A[1] * 2&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;d) A = A + [15]
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_2')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_2" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1.5">
            <p><strong>Đáp án tác giả SGK (Trang 117):</strong></p>
            <p><strong>a)</strong> Xoá phần tử đầu tiên của danh sách (phần tử giá trị 1). Danh sách còn lại: <code>[2, 3, 10, 'Việt', True]</code>.</p>
            <p><strong>b)</strong> Thêm hai phần tử mới là các số 0, 2 vào đầu danh sách A.</p>
            <p><strong>c)</strong> Nhân phần tử thứ hai của danh sách đã cho với 2 (giá trị A[1] sau câu lệnh này sẽ là 4).</p>
            <p><strong>d)</strong> Thêm vào cuối danh sách A phần tử một số có giá trị là 15.</p>
          </div>
        </div>

        <!-- Bài 22.3 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 22.3: Cho danh sách A = [1, -2, -3.5, 4, 6, -2.5]. Cho biết kết quả thực hiện các câu lệnh:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 46</span>
          </div>
          <div class="p-2.5 bg-slate-900 text-emerald-400 font-mono text-xs rounded-lg">
            a) s = 0; for i in range(len(A)): if A[i] &gt; 0: s = s + A[i]; print(s)<br>
            b) for i in range(len(A)): A[i] = A[i] + 3<br>
            c) k = 0; for i in range(1, 4): if A[i] &lt; 0: k = k + 1; print(k)
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_3')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_3" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1.5">
            <p><strong>Đáp án tác giả SGK (Trang 117):</strong></p>
            <p><strong>a)</strong> 11 (là tổng các phần tử lớn hơn 0 của A: 1 + 4 + 6 = 11).</p>
            <p><strong>b)</strong> Mỗi phần tử của danh sách A sau câu lệnh này được cộng thêm 3, nghĩa là: <code>A = [4, 1, -0.5, 7, 9, 0.5]</code>.</p>
            <p><strong>c)</strong> 2 (là số phần tử nhỏ hơn 0 trong các phần tử A[1], A[2], A[3] gồm các giá trị -2, -3.5, 4; có 2 số âm).</p>
          </div>
        </div>

        <!-- Bài 22.4 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 22.4: Viết câu lệnh xoá phần tử đầu tiên và phần tử cuối cùng trong danh sách A:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 47</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_4')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_4" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Đáp án tác giả SGK (Trang 117):</strong></p>
            <p>• Lệnh xoá phần tử đầu tiên trong danh sách A: <code>del A[0]</code></p>
            <p>• Lệnh xoá phần tử cuối cùng trong danh sách A: <code>del A[len(A) - 1]</code> (hoặc có thể dùng <code>del A[-1]</code>).</p>
          </div>
        </div>

        <!-- Bài 22.5 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 22.5: Viết chương trình nhập số tự nhiên n và tạo danh sách các ước số thực sự của n:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 47</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_5')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_5" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 117-118):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
# Dãy ước số thực sự của n
day_uocso = []
n = int(input("Nhập số tự nhiên n: "))
k = n // 2  # Các ước số thực sự của n đều không vượt quá n/2
for i in range(1, k + 1):
    if (n % i == 0):
        day_uocso.append(i)
print("Dãy các ước số thực sự của ", n, " là ", day_uocso)</pre>
          </div>
        </div>

        <!-- Bài 22.6 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 22.6: Cho danh sách A. Viết chương trình tạo danh sách B có các phần tử của A theo trình tự ngược lại:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 47</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_6')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_6" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 118):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
# Danh sách theo trình tự ngược lại
A = ["Long", "Thế", "Phạm"]  # Đây chỉ là minh hoạ
B = []
while len(A) > 0:
    B.append(A[len(A) - 1])  # Thêm vào B phần tử cuối cùng của A
    del A[len(A) - 1]        # Xoá phần tử cuối cùng của A
print("Danh sách nghịch đảo: ", B)</pre>
          </div>
        </div>

        <!-- Bài 22.7 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 22.7: Viết chương trình tạo danh sách gồm các chữ số của một số tự nhiên n:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 47</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_7')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_7" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 118):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
# Danh sách các chữ số của số n
n = int(input("Nhập số nguyên dương n = "))
ds = []
luu = n
while n > 0:
    ds = [n % 10] + ds  # Ghép chữ số tách được vào ĐẦU danh sách
    n = n // 10
print("Danh sách các chữ số của ", luu, " là ", ds)</pre>
          </div>
        </div>

        <!-- Bài 22.8 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 22.8: Nhập dữ liệu khảo sát thu nhập của n hộ gia đình vào hai danh sách song song:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 47</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_8')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_8" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 118):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
so_ho_gd = int(input("Số hộ gia đình được khảo sát: "))
ds_chuho = []
ds_thunhap = []
for i in range(so_ho_gd):
    hoten = input("Họ tên chủ hộ thứ " + str(i + 1) + ": ")
    ds_chuho.append(hoten)
    thunhap = float(input("Thu nhập của hộ gia đình thứ " + str(i + 1) + ": "))
    ds_thunhap.append(thunhap)</pre>
          </div>
        </div>

        <!-- Bài 22.9 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 22.9: Xác định thu nhập bình quân và phân tích số hộ nghèo (&lt; 20 triệu) từ dữ liệu Câu 22.8:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 47</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_9')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_9" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 118-119):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
# Kế thừa dữ liệu từ Câu 22.8
so_ho_ngheo = 0
tongthunhap_ngheo = 0
tongthunhap = 0
for i in range(so_ho_gd):
    thunhap = ds_thunhap[i]
    tongthunhap = tongthunhap + thunhap
    if ds_thunhap[i] < 20:
        tongthunhap_ngheo = tongthunhap_ngheo + thunhap
        so_ho_ngheo = so_ho_ngheo + 1
print("Số các hộ gia đình được khảo sát = ", so_ho_gd, 
      "Thu nhập bình quân 1 hộ = ", tongthunhap / so_ho_gd)
if so_ho_ngheo > 0:
    print("Số các hộ gia đình nghèo được khảo sát = ", so_ho_ngheo,
          "Thu nhập bình quân 1 hộ = ", tongthunhap_ngheo / so_ho_ngheo)
else:
    print("Không có hộ gia đình nghèo")</pre>
          </div>
        </div>

        <!-- Bài 22.10 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <div class="flex items-start justify-between gap-2">
            <span class="font-bold text-slate-900">Bài 22.10: Tìm họ tên và thu nhập của hộ có thu nhập cao nhất và thấp nhất trong khảo sát:</span>
            <span class="text-[10px] bg-slate-200 text-slate-700 px-2 py-0.5 rounded">SBT Trang 47</span>
          </div>
          <button onclick="toggleSbtAnswer('sbt_ans_10')" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-white rounded-lg text-xs font-bold transition flex items-center gap-1.5">
            <i class="ph-bold ph-key"></i> <span>Xem hướng dẫn / Lời giải</span>
          </button>
          <div id="sbt_ans_10" class="hidden p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs space-y-1">
            <p><strong>Mã nguồn tác giả SGK (Trang 119-120):</strong></p>
            <pre class="p-2 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded">
# Kế thừa dữ liệu từ Câu 22.8
max_thunhap = ds_thunhap[0]
min_thunhap = ds_thunhap[0]
max_chuho = ds_chuho[0]
min_chuho = ds_chuho[0]
for i in range(so_ho_gd):
    if max_thunhap < ds_thunhap[i]:
        max_thunhap = ds_thunhap[i]
        max_chuho = ds_chuho[i]
    if min_thunhap > ds_thunhap[i]:
        min_thunhap = ds_thunhap[i]
        min_chuho = ds_chuho[i]
print("Chủ hộ có thu nhập cao nhất là ông/bà ", max_chuho, "với thu nhập 1 năm = ", max_thunhap)
print("Chủ hộ có thu nhập ít nhất là ông/bà ", min_chuho, "với thu nhập 1 năm = ", min_thunhap)</pre>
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
        fb.innerHTML = '<strong>Chính xác!</strong> Kiểu dữ liệu danh sách <code>list</code> trong Python cho phép lưu trữ một tập hợp phần tử có thứ tự trong một biến duy nhất.';
        markSectionCompleted('sec-warmup');
      } else {
        btn.classList.add('border-rose-500', 'bg-rose-50');
        fb.classList.add('bg-rose-100', 'text-rose-800');
        fb.innerHTML = '<strong>Chưa đúng!</strong> Kiểu int hay float chỉ lưu được 1 giá trị đơn lẻ. Hãy chọn kiểu danh sách <code>list</code>.';
      }
    }

    // 3. Trình mô phỏng Python Shell
    const simSnippets = {
      1: `# 1. Khởi tạo danh sách & đo độ dài len()\\nA = [1, 2, 3, 10, 'Việt', True]\\nprint('Danh sách A:', A)\\nprint('Số phần tử len(A):', len(A))\\nprint('Phần tử tại chỉ số 4 A[4]:', A[4])`,
      2: `# 2. Chỉ số âm và lệnh xoá del\\nA = [10, 20, 30, 40, 50]\\nprint('Phần tử cuối cùng A[-1]:', A[-1])\\nprint('Phần tử áp chót A[-2]:', A[-2])\\ndel A[0]  # Xoá phần tử đầu tiên\\nprint('A sau khi del A[0]:', A)\\ndel A[-1] # Xoá phần tử cuối cùng\\nprint('A sau khi del A[-1]:', A)`,
      3: `# 3. Phép ghép nối danh sách (+)\\nA = [10, 20, 30]\\nA = [0, 5] + A      # Thêm vào đầu\\nprint('Thêm vào đầu:', A)\\nA = A + [40, 50]    # Thêm vào cuối\\nprint('Thêm vào cuối:', A)\\nzeros = [0] * 4\\nprint('Nhân bản list [0]*4:', zeros)`,
      4: `# 4. Thuật toán tìm giá trị lớn nhất trong list\\nds_diem = [7.5, 9.0, 8.5, 9.5, 6.0]\\nmax_val = ds_diem[0]\\nfor i in range(1, len(ds_diem)):\\n    if ds_diem[i] > max_val:\\n        max_val = ds_diem[i]\\nprint('Danh sách điểm:', ds_diem)\\nprint('Điểm cao nhất:', max_val)`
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

      if (code.includes("A = [1, 2, 3, 10, 'Việt', True]")) {
        out.innerText = `Danh sách A: [1, 2, 3, 10, 'Việt', True]\\nSố phần tử len(A): 6\\nPhần tử tại chỉ số 4 A[4]: Việt\\n\\n>>> Quá trình thực thi hoàn tất (Exit code 0).`;
      } else if (code.includes("A = [10, 20, 30, 40, 50]")) {
        out.innerText = `Phần tử cuối cùng A[-1]: 50\\nPhần tử áp chót A[-2]: 40\\nA sau khi del A[0]: [20, 30, 40, 50]\\nA sau khi del A[-1]: [20, 30, 40]\\n\\n>>> Quá trình thực thi hoàn tất (Exit code 0).`;
      } else if (code.includes("A = [0, 5] + A")) {
        out.innerText = `Thêm vào đầu: [0, 5, 10, 20, 30]\\nThêm vào cuối: [0, 5, 10, 20, 30, 40, 50]\\nNhân bản list [0]*4: [0, 0, 0, 0]\\n\\n>>> Quá trình thực thi hoàn tất (Exit code 0).`;
      } else if (code.includes("ds_diem = [7.5, 9.0, 8.5, 9.5, 6.0]")) {
        out.innerText = `Danh sách điểm: [7.5, 9.0, 8.5, 9.5, 6.0]\\nĐiểm cao nhất: 9.5\\n\\n>>> Quá trình thực thi hoàn tất (Exit code 0).`;
      } else {
        out.innerText = `>>> Đang mô phỏng chạy đoạn mã...\\nKết quả thực thi thành công.\\n>>> Quá trình hoàn tất (Exit code 0).`;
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
      if (b1.includes('ngoặc vuông') || b1 === '[]' || b1 === '[ ]') {
        document.getElementById('blank-1').className = 'blank-input blank-correct';
        correct++;
      } else {
        document.getElementById('blank-1').className = 'blank-input blank-wrong';
      }

      if (b2 === '0' || b2 === 'không') {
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

      if (b4 === 'del') {
        document.getElementById('blank-4').className = 'blank-input blank-correct';
        correct++;
      } else {
        document.getElementById('blank-4').className = 'blank-input blank-wrong';
      }

      const fb = document.getElementById('blank-feedback');
      if (correct === 4) {
        fb.className = 'text-xs font-bold text-emerald-700';
        fb.innerText = 'Chính xác 4/4 chỗ trống! Em đã nắm rất vững kiến thức.';
        markSectionCompleted('sec-interactive');
      } else {
        fb.className = 'text-xs font-bold text-amber-700';
        fb.innerText = `Em đã điền đúng ${correct}/4 vị trí. Hãy kiểm tra lại các ô màu đỏ!`;
      }
    }

    // 6. Chấm điểm trắc nghiệm 3 dạng thức
    function gradeAllQuizzes() {
      let score = 0;
      let total = 6; // 2 MCQ, 4 TF, 1 SA (tính điểm theo tiêu chí)

      // Q1 MCQ
      const q1 = document.querySelector('input[name="mcq_1"]:checked');
      const fb1 = document.getElementById('mcq-feedback-1');
      fb1.classList.remove('hidden');
      if (q1 && q1.value === 'C') {
        fb1.className = 'text-xs font-bold text-emerald-700';
        fb1.innerText = '✓ Đúng! print(A[2], A[4], A[5], len(A)) in ra: 3 Việt True 6.';
        score++;
      } else {
        fb1.className = 'text-xs font-bold text-rose-700';
        fb1.innerText = '✗ Chưa đúng! A[2]=3, A[4]="Việt", A[5]=True, len(A)=6 -> Đáp án là C.';
      }

      // Q2 MCQ
      const q2 = document.querySelector('input[name="mcq_2"]:checked');
      const fb2 = document.getElementById('mcq-feedback-2');
      fb2.classList.remove('hidden');
      if (q2 && q2.value === 'B') {
        fb2.className = 'text-xs font-bold text-emerald-700';
        fb2.innerText = '✓ Đúng! del A[1] xoá phần tử 20, A còn lại [10, 30, 40].';
        score++;
      } else {
        fb2.className = 'text-xs font-bold text-rose-700';
        fb2.innerText = '✗ Chưa đúng! Chỉ số 1 có giá trị là 20. Xoá 20 thì còn [10, 30, 40]. Đáp án là B.';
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
      if (tfd && tfd.value === 'F') tfCorrect++;

      if (tfCorrect === 4) {
        fbtf.className = 'text-xs font-bold text-emerald-700';
        fbtf.innerText = '✓ Xuất sắc! Em trả lời đúng cả 4 ý Đúng/Sai (Đúng - Sai - Đúng - Sai).';
        score += 2;
      } else {
        fbtf.className = 'text-xs font-bold text-amber-700';
        fbtf.innerText = `Đúng ${tfCorrect}/4 ý. Đáp án chuẩn: a-Đúng, b-Sai (A[-1]=-2.5), c-Đúng, d-Sai (báo lỗi IndexError).`;
        if (tfCorrect >= 2) score += 1;
      }

      // Q4 Short Answer
      const sa1 = document.getElementById('short-answer-1').value.trim();
      const fbsa = document.getElementById('sa-feedback-1');
      fbsa.classList.remove('hidden');
      if (sa1 === '5') {
        fbsa.className = 'text-xs font-bold text-emerald-700';
        fbsa.innerText = '✓ Chính xác! A có 3 phần tử nối thêm 2 phần tử, tổng độ dài bằng 5.';
        score += 2;
      } else {
        fbsa.className = 'text-xs font-bold text-rose-700';
        fbsa.innerText = '✗ Chưa đúng! [2, 4, 6] (3 phần tử) + [8, 10] (2 phần tử) = 5 phần tử. Đáp số: 5.';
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
    out_path = os.path.join(output_dir, "bai-22-kieu-du-lieu-danh-sach.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Da tao thanh cong file HTML tai: {out_path}")
    return out_path

if __name__ == "__main__":
    generate_html()
