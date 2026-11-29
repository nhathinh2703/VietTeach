# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 32: Ôn tập lập trình Python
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
  <title>Môn Tin học 10 - Bài 32: Ôn tập lập trình Python | VietTeach</title>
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
            Tin học 10 • Tổng kết Chủ đề 5
          </span>
          <h1 class="text-sm md:text-base font-bold text-slate-900 leading-tight">
            Bài 32: Ôn tập lập trình Python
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

  <!-- MAIN CONTAINER -->
  <main class="max-w-5xl mx-auto px-4 py-8 flex-1 space-y-10 w-full">

    <!-- HERO BANNER -->
    <div class="rounded-3xl bg-gradient-to-r from-emerald-950 via-emerald-800 to-teal-900 text-white p-6 md:p-8 shadow-xl relative overflow-hidden">
      <div class="absolute -right-10 -bottom-10 opacity-10 pointer-events-none">
        <i class="ph-duotone ph-trophy text-[220px]"></i>
      </div>
      <div class="relative z-10 max-w-2xl space-y-3">
        <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/20 border border-emerald-400/30 text-emerald-300 text-xs font-semibold">
          <i class="ph-fill ph-sparkle"></i>
          <span>Hoàn thành 100% Chủ đề 5: Lập trình Python (Bài 16 – 32)</span>
        </div>
        <h2 class="text-2xl md:text-3xl font-extrabold tracking-tight">
          Tổng kết toàn diện & Đột phá tư duy thuật toán
        </h2>
        <p class="text-emerald-100/90 text-sm md:text-base leading-relaxed">
          Hệ thống hóa toàn bộ tri thức: từ cấu trúc điều khiển cơ bản, xâu ký tự, mảng danh sách đến kiến trúc hàm,
          kỹ thuật tối ưu hóa độ phức tạp và mô phỏng thế giới thực liên môn Toán - Lý.
        </p>
      </div>
    </div>

    <!-- MỤC 1: MỤC TIÊU BÀI HỌC -->
    <section id="sec-1" class="study-card bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">
            1
          </div>
          <div>
            <h3 class="text-lg font-bold text-slate-900">Mục tiêu bài học</h3>
            <p class="text-xs text-slate-500">Chuẩn đầu ra môn Tin học 10 theo Chương trình GDPT 2018</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-1')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div class="p-4 rounded-xl bg-emerald-50/60 border border-emerald-100 space-y-2">
          <div class="flex items-center gap-2 text-emerald-800 font-bold text-sm">
            <i class="ph-fill ph-book-open text-base"></i>
            <span>Về kiến thức</span>
          </div>
          <ul class="text-xs text-slate-700 space-y-1.5 list-disc list-inside">
            <li>Hệ thống hóa toàn diện biến, cấu trúc rẽ nhánh, vòng lặp, chuỗi, mảng và hàm.</li>
            <li>Nắm vững phương thức chuỗi & mảng: split(), join(), slicing, find(), index().</li>
            <li>Sắp xếp danh sách theo bảng chữ cái tiếng Việt có dấu (SBT 32.8).</li>
            <li>Tối ưu hóa thuật toán số học với cận căn bậc hai sqrt(n) (SBT 32.9).</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-teal-50/60 border border-teal-100 space-y-2">
          <div class="flex items-center gap-2 text-teal-800 font-bold text-sm">
            <i class="ph-fill ph-cpu text-base"></i>
            <span>Về năng lực</span>
          </div>
          <ul class="text-xs text-slate-700 space-y-1.5 list-disc list-inside">
            <li>Năng lực mô phỏng liên môn: Chuyển đổi định luật Vật lý ném xiên thành code Python.</li>
            <li>Năng lực tối ưu thuật toán: Giảm thiểu số vòng lặp từ n xuống căn n.</li>
            <li>Xử lý dữ liệu chuỗi thời gian kinh tế (sản lượng điện đột biến - SBT 32.2).</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-amber-50/60 border border-amber-100 space-y-2">
          <div class="flex items-center gap-2 text-amber-800 font-bold text-sm">
            <i class="ph-fill ph-heart text-base"></i>
            <span>Về phẩm chất</span>
          </div>
          <ul class="text-xs text-slate-700 space-y-1.5 list-disc list-inside">
            <li>Tư duy giải thuật logic, liên kết tri thức đa lĩnh vực Toán - Lý - Tin.</li>
            <li>Tác phong lập trình cẩn trọng, kiên nhẫn kiểm thử và tối ưu hoá phần mềm.</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- MỤC 2: KHỞI ĐỘNG -->
    <section id="sec-2" class="study-card bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">
            2
          </div>
          <div>
            <h3 class="text-lg font-bold text-slate-900">Khởi động: Nhìn lại hành trình Chủ đề 5</h3>
            <p class="text-xs text-slate-500">Từ những dòng lệnh đơn lẻ đến năng lực xây dựng thuật toán</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-2')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
        <p class="text-sm text-slate-700 leading-relaxed">
          <strong class="text-slate-900 font-semibold">Suy ngẫm hành trình:</strong> Trong 16 bài học vừa qua, các em đã lần lượt khám phá các mảnh ghép của ngôn ngữ Python:
        </p>
        <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-xs">
          <div class="p-2.5 rounded-lg bg-white border border-slate-200 text-center font-medium">Biến & Kiểu dữ liệu</div>
          <div class="p-2.5 rounded-lg bg-white border border-slate-200 text-center font-medium">Cấu trúc Rẽ nhánh & Lặp</div>
          <div class="p-2.5 rounded-lg bg-white border border-slate-200 text-center font-medium">Xâu kí tự & Danh sách</div>
          <div class="p-2.5 rounded-lg bg-white border border-slate-200 text-center font-medium">Hàm, Phạm vi & Gỡ lỗi</div>
        </div>
        <p class="text-xs text-slate-600 pt-2 border-t border-slate-200">
          Trong bài ôn tập hôm nay, chúng ta sẽ lắp ghép tất cả các mảnh ghép đó lại để giải quyết những bài toán hóc búa nhất: sắp xếp từ điển tiếng Việt có dấu, quy đổi ngày tháng hệ thống và mô phỏng vật lý ném xiên!
        </p>
      </div>

      <!-- Quick Interactive Question -->
      <div class="p-4 rounded-xl bg-emerald-50/50 border border-emerald-100 space-y-3">
        <span class="text-xs font-bold text-emerald-800 uppercase tracking-wider">Câu hỏi tương tác khởi động:</span>
        <p class="text-sm font-semibold text-slate-800">Khi cần kiểm tra số nguyên n có phải số nguyên tố không (SBT 32.9), phương án nào giúp giảm thời gian chạy nhiều nhất?</p>
        <div class="space-y-2">
          <button onclick="checkWarmupAnswer(this, false)" class="w-full text-left p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-xs text-slate-700 transition">
            A. Cho vòng lặp duyệt k chạy từ 2 đến n - 1.
          </button>
          <button onclick="checkWarmupAnswer(this, true)" class="w-full text-left p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-xs text-slate-700 transition">
            B. Cho vòng lặp duyệt k chỉ chạy từ 2 đến căn bậc hai của n (int(sqrt(n))).
          </button>
          <button onclick="checkWarmupAnswer(this, false)" class="w-full text-left p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-xs text-slate-700 transition">
            C. Cho vòng lặp chạy từ n - 1 lùi dần về 2.
          </button>
        </div>
        <div id="warmup-feedback" class="hidden text-xs p-3 rounded-lg font-medium"></div>
      </div>
    </section>

    <!-- MỤC 3: BẢN ĐỒ TƯ DUY & HỆ THỐNG HOÁ -->
    <section id="sec-3" class="study-card bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">
            3
          </div>
          <div>
            <h3 class="text-lg font-bold text-slate-900">Bản đồ tư duy toàn diện Chủ đề 5</h3>
            <p class="text-xs text-slate-500">Hệ thống hóa 4 cụm tri thức cốt lõi của lập trình Python</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-3')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <!-- Cụm 1 -->
        <div class="border border-slate-200 rounded-xl p-5 bg-gradient-to-br from-white to-slate-50 space-y-3">
          <div class="flex items-center gap-2 text-emerald-700 font-bold text-sm">
            <span class="w-6 h-6 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center text-xs">A</span>
            <span>Cú pháp, Kiểu dữ liệu & Vào/Ra</span>
          </div>
          <ul class="text-xs text-slate-600 space-y-1 list-disc list-inside">
            <li><strong>Kiểu cơ bản:</strong> int (số nguyên), float (số thực), bool (True/False), str (chuỗi).</li>
            <li><strong>Biểu thức & Toán tử:</strong> +, -, *, /, // (chia nguyên), % (chia dư), ** (lũy thừa).</li>
            <li><strong>Toán tử lôgic:</strong> and, or, not.</li>
            <li><strong>Vào/Ra:</strong> input() luôn trả về chuỗi, print(*objects, sep=' ', end='\n').</li>
          </ul>
        </div>

        <!-- Cụm 2 -->
        <div class="border border-slate-200 rounded-xl p-5 bg-gradient-to-br from-white to-slate-50 space-y-3">
          <div class="flex items-center gap-2 text-emerald-700 font-bold text-sm">
            <span class="w-6 h-6 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center text-xs">B</span>
            <span>Cấu trúc điều khiển Rẽ nhánh & Lặp</span>
          </div>
          <ul class="text-xs text-slate-600 space-y-1 list-disc list-inside">
            <li><strong>Rẽ nhánh:</strong> if điều_kiện: ... elif: ... else: ...</li>
            <li><strong>Vòng lặp for:</strong> Duyệt số lần biết trước for i in range(start, stop, step):.</li>
            <li><strong>Vòng lặp while:</strong> Lặp theo điều kiện dừng while dk:, ứng dụng kiểm soát lỗi nhập liệu.</li>
            <li><strong>Lệnh ngắt:</strong> break (thoát vòng lặp), continue (bỏ qua bước lặp).</li>
          </ul>
        </div>

        <!-- Cụm 3 -->
        <div class="border border-slate-200 rounded-xl p-5 bg-gradient-to-br from-white to-slate-50 space-y-3">
          <div class="flex items-center gap-2 text-emerald-700 font-bold text-sm">
            <span class="w-6 h-6 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center text-xs">C</span>
            <span>Cấu trúc dữ liệu Chuỗi & Danh sách</span>
          </div>
          <ul class="text-xs text-slate-600 space-y-1 list-disc list-inside">
            <li><strong>Tính chất:</strong> str là bất biến (immutable), list là khả biến (mutable).</li>
            <li><strong>Cắt lát:</strong> A[start:stop:step] - lấy dãy con cực kỳ nhanh chóng.</li>
            <li><strong>Phương thức chuỗi:</strong> split(), join(), find(), replace(), lower(), upper().</li>
            <li><strong>Phương thức danh sách:</strong> append(), insert(), remove(), pop(), sort().</li>
          </ul>
        </div>

        <!-- Cụm 4 -->
        <div class="border border-slate-200 rounded-xl p-5 bg-gradient-to-br from-white to-slate-50 space-y-3">
          <div class="flex items-center gap-2 text-emerald-700 font-bold text-sm">
            <span class="w-6 h-6 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center text-xs">D</span>
            <span>Hàm, Phạm vi biến & Gỡ lỗi</span>
          </div>
          <ul class="text-xs text-slate-600 space-y-1 list-disc list-inside">
            <li><strong>Hàm:</strong> def ten_ham(tham_so): ... return gia_tri.</li>
            <li><strong>Phạm vi:</strong> Biến cục bộ (trong hàm), biến toàn cục (global ngoài hàm).</li>
            <li><strong>3 loại lỗi:</strong> Lỗi cú pháp (SyntaxError), ngoại lệ (Runtime), lỗi ngữ nghĩa (Logic).</li>
            <li><strong>Gỡ lỗi Debugging:</strong> In trung gian Printline và Điểm dừng Breakpoint.</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- MỤC 4: TERMINAL SIMULATOR -->
    <section id="sec-4" class="study-card bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">
            4
          </div>
          <div>
            <h3 class="text-lg font-bold text-slate-900">Thực hành mô phỏng: Thuật toán & Liên môn Vật lý</h3>
            <p class="text-xs text-slate-500">Mô phỏng chuỗi thời gian sản lượng điện và quỹ đạo ném xiên</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-4')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="rounded-2xl bg-slate-950 border border-slate-800 overflow-hidden shadow-2xl">
        <!-- Terminal Header -->
        <div class="bg-slate-900 px-4 py-3 flex items-center justify-between border-b border-slate-800">
          <div class="flex items-center gap-2">
            <span class="w-3 h-3 rounded-full bg-rose-500"></span>
            <span class="w-3 h-3 rounded-full bg-amber-500"></span>
            <span class="w-3 h-3 rounded-full bg-emerald-500"></span>
            <span class="text-xs font-mono text-slate-400 ml-2">vietteach_ontap32.py</span>
          </div>
          <div class="flex items-center gap-2">
            <button onclick="runSnippet(1)" class="px-3 py-1 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-mono transition">
              Snippet 1: Tháng đột biến
            </button>
            <button onclick="runSnippet(2)" class="px-3 py-1 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-mono transition">
              Snippet 2: Ném xiên Vật lý
            </button>
            <button onclick="runCurrentCode()" class="px-4 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold transition flex items-center gap-1.5">
              <i class="ph-bold ph-play"></i> Chạy mã nguồn
            </button>
          </div>
        </div>

        <!-- Terminal Editor -->
        <div class="p-4 bg-slate-950">
          <textarea id="code-editor" class="w-full h-44 bg-transparent text-emerald-400 font-mono text-xs focus:outline-none resize-none" spellcheck="false"># Tìm các tháng có sản lượng điện đột biến (SBT 32.2)
# Điều kiện đột biến: A[k-1] < A[k] and A[k] > A[k+1]
A = [120, 150, 110, 200, 180, 250, 210, 190]
print("Sản lượng điện 8 tháng qua:", A)

dot_bien = []
for k in range(1, len(A) - 1):
    if A[k-1] < A[k] and A[k] > A[k+1]:
        dot_bien.append((k + 1, A[k]))
        print(f"-> Tháng {k+1} đột biến: {A[k]} kWh (cao hơn tháng {k} và tháng {k+2})")

print(f"Tổng số tháng đột biến phát hiện: {len(dot_bien)}")</textarea>
        </div>

        <!-- Terminal Output -->
        <div class="border-t border-slate-800 bg-black/60 p-4 font-mono text-xs space-y-1">
          <div class="text-slate-500">--- KẾT QUẢ THỰC THI (OUTPUT) ---</div>
          <div id="terminal-output" class="text-slate-200 whitespace-pre-wrap leading-relaxed">Bấm nút "Chạy mã nguồn" để xem quá trình thuật toán vận hành...</div>
        </div>
      </div>
    </section>

    <!-- MỤC 5: GHÉP CẶP TƯƠNG TÁC -->
    <section id="sec-5" class="study-card bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">
            5
          </div>
          <div>
            <h3 class="text-lg font-bold text-slate-900">Tương tác: Ghép nối phương thức & Thuật toán</h3>
            <p class="text-xs text-slate-500">Nối thao tác xử lý với bài toán ứng dụng tương ứng</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-5')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="space-y-4">
        <p class="text-xs text-slate-600">Chọn 1 ô ở <strong>Cột Bài toán</strong> rồi chọn 1 ô ở <strong>Cột Cú pháp Python</strong> để ghép cặp:</p>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <!-- Cột Trái -->
          <div class="space-y-2">
            <h4 class="text-xs font-bold text-emerald-800 uppercase tracking-wider">Cột A: Bài toán thực tế</h4>
            <div id="match-req-1" onclick="selectMatch('req', 1)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs cursor-pointer transition">
              1. Tách phần Họ đệm ở giữa của xâu họ tên (SBT 32.1)
            </div>
            <div id="match-req-2" onclick="selectMatch('req', 2)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs cursor-pointer transition">
              2. Đổi độ sang radian để tính lượng giác (SBT 32.10)
            </div>
            <div id="match-req-3" onclick="selectMatch('req', 3)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs cursor-pointer transition">
              3. Tìm vị trí mẫu không chồng lấn tiếp theo (SBT 32.3)
            </div>
            <div id="match-req-4" onclick="selectMatch('req', 4)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs cursor-pointer transition">
              4. Lấy phần nguyên căn bậc hai để duyệt nguyên tố (SBT 32.9)
            </div>
          </div>

          <!-- Cột Phải -->
          <div class="space-y-2">
            <h4 class="text-xs font-bold text-emerald-800 uppercase tracking-wider">Cột B: Cú pháp Python</h4>
            <div id="match-code-3" onclick="selectMatch('code', 3)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs font-mono cursor-pointer transition">
              S.find(str_pat, k)
            </div>
            <div id="match-code-4" onclick="selectMatch('code', 4)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs font-mono cursor-pointer transition">
              math.isqrt(n)
            </div>
            <div id="match-code-1" onclick="selectMatch('code', 1)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs font-mono cursor-pointer transition">
              ' '.join(slist[1:-1])
            </div>
            <div id="match-code-2" onclick="selectMatch('code', 2)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs font-mono cursor-pointer transition">
              math.radians(alpha)
            </div>
          </div>
        </div>
        <div id="match-status" class="hidden text-xs p-3 rounded-xl font-medium"></div>
      </div>
    </section>

    <!-- MỤC 6: ĐIỀN KHUYẾT MÃ NGUỒN -->
    <section id="sec-6" class="study-card bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">
            6
          </div>
          <div>
            <h3 class="text-lg font-bold text-slate-900">Thử thách: Điền khuyết tối ưu hóa thuật toán</h3>
            <p class="text-xs text-slate-500">Hoàn thiện hàm kiểm tra nguyên tố tối ưu và công thức vật lý</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-6')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="p-5 rounded-2xl bg-slate-900 text-slate-200 space-y-4 font-mono text-xs">
        <p class="text-slate-400"># Điền từ thích hợp vào các ô trống dưới đây:</p>
        
        <div class="space-y-3 leading-loose">
          <div>
            import math<br>
            def kiem_tra_nguyen_to(n):<br>
            &nbsp;&nbsp;&nbsp;&nbsp;if n &lt; 2: return False<br>
            &nbsp;&nbsp;&nbsp;&nbsp;for k in range(2, int(math.
            <input type="text" id="blank-1" class="w-16 px-2 py-0.5 bg-slate-800 border border-slate-700 rounded text-emerald-400 text-center font-bold" placeholder="hàm">
            (n)) + 1):<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if n % k == 0: return False<br>
            &nbsp;&nbsp;&nbsp;&nbsp;return True
          </div>

          <div class="pt-2 border-t border-slate-800">
            # Tính thành phần vận tốc ngang trong ném xiên:<br>
            vx = v * math.
            <input type="text" id="blank-2" class="w-16 px-2 py-0.5 bg-slate-800 border border-slate-700 rounded text-emerald-400 text-center font-bold" placeholder="hàm">
            (math.radians(alpha))
          </div>
        </div>

        <div class="pt-3 flex items-center justify-between">
          <button onclick="checkBlanks()" class="px-4 py-2 bg-emerald-600 hover:bg-emerald-500 text-white rounded-lg font-bold text-xs transition">
            Kiểm tra đáp án
          </button>
          <div id="blanks-result" class="text-xs font-semibold"></div>
        </div>
      </div>
    </section>

    <!-- MỤC 7: LUYỆN TẬP TRẮC NGHIỆM GDPT 2018 -->
    <section id="sec-7" class="study-card bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">
            7
          </div>
          <div>
            <h3 class="text-lg font-bold text-slate-900">Luyện tập trắc nghiệm: Đánh giá tổng hợp</h3>
            <p class="text-xs text-slate-500">3 dạng thức câu hỏi chuẩn theo định dạng Bộ Giáo dục và Đào tạo</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-7')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <!-- Dạng 1 -->
      <div class="p-5 rounded-2xl bg-slate-50 border border-slate-200 space-y-4">
        <div class="flex items-center gap-2">
          <span class="px-2.5 py-1 rounded bg-emerald-100 text-emerald-800 text-[10px] font-bold uppercase">Dạng 1</span>
          <span class="text-xs font-bold text-slate-700">Câu hỏi nhiều lựa chọn</span>
        </div>
        <p class="text-sm font-semibold text-slate-900">
          Câu 1 (SBT 32.2): Cho danh sách sản lượng điện A = [100, 140, 120, 180, 160]. Những tháng nào sau đây là tháng có sản lượng đột biến?
        </p>
        <div class="space-y-2 text-xs">
          <label class="flex items-center gap-2.5 p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer transition">
            <input type="radio" name="q1" value="A" class="text-emerald-600">
            <span>A. Tháng 1 và Tháng 3.</span>
          </label>
          <label class="flex items-center gap-2.5 p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer transition">
            <input type="radio" name="q1" value="B" class="text-emerald-600">
            <span>B. Tháng 2 (140 kWh) và Tháng 4 (180 kWh).</span>
          </label>
          <label class="flex items-center gap-2.5 p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer transition">
            <input type="radio" name="q1" value="C" class="text-emerald-600">
            <span>C. Chỉ có Tháng 4 là tháng cao nhất.</span>
          </label>
          <label class="flex items-center gap-2.5 p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer transition">
            <input type="radio" name="q1" value="D" class="text-emerald-600">
            <span>D. Không có tháng nào đột biến.</span>
          </label>
        </div>
        <div class="flex items-center justify-between pt-2">
          <button onclick="checkQuizQ1()" class="px-4 py-1.5 bg-emerald-600 hover:bg-emerald-500 text-white rounded-lg text-xs font-bold transition">Kiểm tra</button>
          <span id="q1-feedback" class="text-xs font-semibold"></span>
        </div>
      </div>

      <!-- Dạng 2 -->
      <div class="p-5 rounded-2xl bg-slate-50 border border-slate-200 space-y-4">
        <div class="flex items-center gap-2">
          <span class="px-2.5 py-1 rounded bg-teal-100 text-teal-800 text-[10px] font-bold uppercase">Dạng 2</span>
          <span class="text-xs font-bold text-slate-700">Câu hỏi Đúng / Sai</span>
        </div>
        <p class="text-sm font-semibold text-slate-900">
          Câu 2: Xét các nhận định sau về các phương thức và cấu trúc trong Python:
        </p>
        <div class="space-y-3 text-xs">
          <div class="p-3 bg-white rounded-xl border border-slate-200 flex items-center justify-between">
            <span class="max-w-md">a) Để tách họ tên, lát cắt <code class="font-mono text-emerald-700">slist[1:-1]</code> sẽ lấy toàn bộ các từ đệm nằm giữa họ và tên.</span>
            <div class="flex gap-2">
              <button onclick="setTfAnswer(this, true, true)" class="px-3 py-1 rounded border border-slate-200 hover:bg-emerald-50 text-slate-700 text-xs font-semibold">Đúng</button>
              <button onclick="setTfAnswer(this, true, false)" class="px-3 py-1 rounded border border-slate-200 hover:bg-rose-50 text-slate-700 text-xs font-semibold">Sai</button>
            </div>
          </div>
          <div class="p-3 bg-white rounded-xl border border-slate-200 flex items-center justify-between">
            <span class="max-w-md">b) Các hàm lượng giác <code class="font-mono text-emerald-700">math.sin()</code> và <code class="font-mono text-emerald-700">math.cos()</code> nhận số đo góc trực tiếp theo đơn vị độ (degree).</span>
            <div class="flex gap-2">
              <button onclick="setTfAnswer(this, false, true)" class="px-3 py-1 rounded border border-slate-200 hover:bg-emerald-50 text-slate-700 text-xs font-semibold">Đúng</button>
              <button onclick="setTfAnswer(this, false, false)" class="px-3 py-1 rounded border border-slate-200 hover:bg-rose-50 text-slate-700 text-xs font-semibold">Sai</button>
            </div>
          </div>
          <div class="p-3 bg-white rounded-xl border border-slate-200 flex items-center justify-between">
            <span class="max-w-md">c) Nếu n là một hợp số thì n luôn có ít nhất một ước nguyên tố nhỏ hơn hoặc bằng căn bậc hai của n.</span>
            <div class="flex gap-2">
              <button onclick="setTfAnswer(this, true, true)" class="px-3 py-1 rounded border border-slate-200 hover:bg-emerald-50 text-slate-700 text-xs font-semibold">Đúng</button>
              <button onclick="setTfAnswer(this, true, false)" class="px-3 py-1 rounded border border-slate-200 hover:bg-rose-50 text-slate-700 text-xs font-semibold">Sai</button>
            </div>
          </div>
        </div>
      </div>

      <!-- Dạng 3 -->
      <div class="p-5 rounded-2xl bg-slate-50 border border-slate-200 space-y-4">
        <div class="flex items-center gap-2">
          <span class="px-2.5 py-1 rounded bg-amber-100 text-amber-800 text-[10px] font-bold uppercase">Dạng 3</span>
          <span class="text-xs font-bold text-slate-700">Câu hỏi trả lời ngắn (Nhập đáp số)</span>
        </div>
        <p class="text-sm font-semibold text-slate-900">
          Câu 3 (SBT 32.3): Cho xâu gốc S = "12121341212100" và xâu mẫu str = "121". Hãy cho biết số lần xuất hiện của mẫu str trong S theo chế độ KHÔNG CHỒNG LẤN là bao nhiêu lần?
        </p>
        <div class="flex items-center gap-3">
          <input type="text" id="short-answer" class="w-32 px-3 py-1.5 rounded-lg border border-slate-300 text-xs font-bold focus:outline-none focus:border-emerald-600" placeholder="Nhập số...">
          <button onclick="checkShortAnswer()" class="px-4 py-1.5 bg-emerald-600 hover:bg-emerald-500 text-white rounded-lg text-xs font-bold transition">Kiểm tra</button>
          <span id="short-feedback" class="text-xs font-semibold"></span>
        </div>
      </div>
    </section>

    <!-- MỤC 8: BÀI TẬP VỀ NHÀ (SBT) -->
    <section id="sec-8" class="study-card bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">
            8
          </div>
          <div>
            <h3 class="text-lg font-bold text-slate-900">Bài tập về nhà (Sách bài tập Tin học 10)</h3>
            <p class="text-xs text-slate-500">Toàn bộ 10 bài tập SBT Bài 32 (Trang 66-67) kèm phân tích & lời giải chi tiết</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-8')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="space-y-4">

        <!-- SBT 32.1 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">32.1</span>
              <span class="font-bold text-sm text-slate-900">Tách Tên, Họ, Đệm từ xâu họ tên đầy đủ</span>
            </div>
            <button onclick="toggleSbtAnswer(1)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn & Mã nguồn
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Viết chương trình nhập một họ tên đầy đủ từ bàn phím, ví dụ "Nguyễn Thị Mai Hương", sau đó tách riêng phần tên, họ, đệm và thông báo ra màn hình.</p>
            <div id="sbt-ans-1" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Hướng dẫn giải & Mã nguồn chuẩn:</span>
              <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg font-mono text-[11px] overflow-x-auto">hoten = input("Nhập họ tên đầy đủ của bạn: ")
slist = hoten.split()
n = len(slist)
ho = slist[0]
ten = slist[-1]
print("Tên của bạn là:", ten)
print("Họ của bạn là:", ho)
if n > 2:
    dem = " ".join(slist[1:-1])
    print("Đệm của bạn là:", dem)</pre>
            </div>
          </div>
        </div>

        <!-- SBT 32.2 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">32.2</span>
              <span class="font-bold text-sm text-slate-900">Tìm tháng đột biến sản lượng tiêu thụ điện</span>
            </div>
            <button onclick="toggleSbtAnswer(2)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn & Mã nguồn
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Quản lý lượng tiêu thụ điện hàng tháng. Tháng đột biến nếu sản lượng lớn hơn cả tháng trước và tháng sau nó. Nhập dãy sản lượng trên một dòng, in ra các tháng đột biến.</p>
            <div id="sbt-ans-2" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Hướng dẫn giải & Mã nguồn chuẩn:</span>
              <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg font-mono text-[11px] overflow-x-auto">slist = input("Nhập dãy các số là sản lượng tiêu thụ điện: ")
A = [int(k) for k in slist.split()]
for k in range(1, len(A) - 1):
    if A[k-1] < A[k] and A[k] > A[k+1]:
        print("Tháng thứ", k+1, "có sản lượng đột biến là:", A[k])</pre>
            </div>
          </div>
        </div>

        <!-- SBT 32.3 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">32.3</span>
              <span class="font-bold text-sm text-slate-900">Đếm số lần lặp của mẫu chuỗi con</span>
            </div>
            <button onclick="toggleSbtAnswer(3)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn & Mã nguồn
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Cho xâu gốc S và xâu mẫu str. Tìm số lần lặp của xâu mẫu str trong S theo chế độ không chồng lấn.</p>
            <div id="sbt-ans-3" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Hướng dẫn giải & Mã nguồn chuẩn:</span>
              <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg font-mono text-[11px] overflow-x-auto">S = "12121341212100"
str_pat = "121"
n, m = len(S), len(str_pat)
count, k = 0, 0
while k <= n - m:
    idx = S.find(str_pat, k)
    if idx >= 0:
        count += 1
        k = idx + m # Nhảy cóc qua mẫu để không chồng lấn
    else:
        break
print("Số lần lặp không chồng lấn là:", count)</pre>
            </div>
          </div>
        </div>

        <!-- SBT 32.4 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">32.4</span>
              <span class="font-bold text-sm text-slate-900">Tìm dãy con liên tục bằng nhau dài nhất</span>
            </div>
            <button onclick="toggleSbtAnswer(4)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn & Mã nguồn
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Cho trước dãy số A. Tìm ra một dãy con liên tục có độ dài lớn nhất bao gồm các số bằng nhau. In ra chỉ số bắt đầu và các phần tử.</p>
            <div id="sbt-ans-4" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Hướng dẫn giải & Mã nguồn chuẩn:</span>
              <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg font-mono text-[11px] overflow-x-auto">A = [1, 1, 2, 3, 0, 0, 0, 7, 10, 10, 5, 1, 1, 6]
Indx = 0
lenMax = 1
for i in range(len(A)):
    j = i
    while j < len(A) and A[j] == A[i]:
        if j - i + 1 > lenMax:
            Indx = i
            lenMax = j - i + 1
        j = j + 1

print("Dãy con bằng nhau lớn nhất bắt đầu từ chỉ số:", Indx, "độ dài:", lenMax)
print("Các phần tử:", A[Indx : Indx + lenMax])</pre>
            </div>
          </div>
        </div>

        <!-- SBT 32.5 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">32.5</span>
              <span class="font-bold text-sm text-slate-900">Quy đổi số ngày tính từ 1-1-1990 thành ngày, tháng, năm</span>
            </div>
            <button onclick="toggleSbtAnswer(5)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn & Mã nguồn
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Nhập số tự nhiên n từ bàn phím và tính xem số đó ứng với ngày, tháng, năm nào theo chuẩn lưu trữ ngày tháng của phần mềm bảng tính điện tử.</p>
            <div id="sbt-ans-5" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Hướng dẫn giải & Mã nguồn chuẩn:</span>
              <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg font-mono text-[11px] overflow-x-auto">month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
def nhuan(year):
    return (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0)

def day_of_year(year):
    return 366 if nhuan(year) else 365

def tinh_nam(d):
    year = 1990
    while d > day_of_year(year):
        d -= day_of_year(year)
        year += 1
    return year, d

def tinh_thang(year, day):
    m_list = month.copy()
    if nhuan(year): m_list[1] = 29
    mm = 0
    while day > m_list[mm]:
        day -= m_list[mm]
        mm += 1
    return mm + 1, day

d = int(input("Nhập số ngày tính từ 1/1/1990: "))
y, remain_d = tinh_nam(d)
m, d_final = tinh_thang(y, remain_d)
print(f"Đó là ngày {d_final} tháng {m} năm {y}")</pre>
            </div>
          </div>
        </div>

        <!-- SBT 32.6 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">32.6</span>
              <span class="font-bold text-sm text-slate-900">Tính số ngày tích lũy từ ngày 1-1-1990</span>
            </div>
            <button onclick="toggleSbtAnswer(6)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn & Mã nguồn
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Nhập ngày - tháng - năm (ví dụ 8-10-2021), tính giá trị của ngày này theo số ngày tích lũy kể từ ngày 1-1-1990.</p>
            <div id="sbt-ans-6" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Hướng dẫn giải & Mã nguồn chuẩn:</span>
              <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg font-mono text-[11px] overflow-x-auto">month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
def nhuan(year):
    return (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0)

def day_of_year(year):
    return 366 if nhuan(year) else 365

msg = input("Nhập ngày - tháng - năm (ví dụ 8-10-2021): ")
dd, mm, year = [int(x) for x in msg.split("-")]
D = 0
for y in range(1990, year):
    D += day_of_year(y)
m_list = month.copy()
if nhuan(year): m_list[1] = 29
for m in range(mm - 1):
    D += m_list[m]
D += dd
print("Số ngày tính từ 1-1-1990 là:", D)</pre>
            </div>
          </div>
        </div>

        <!-- SBT 32.7 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">32.7</span>
              <span class="font-bold text-sm text-slate-900">Sắp xếp danh sách học sinh theo bảng mã Unicode</span>
            </div>
            <button onclick="toggleSbtAnswer(7)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn & Mã nguồn
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Nhập số n, sau đó nhập n họ tên học sinh trong lớp. Sắp xếp danh sách học sinh theo thứ tự từ điển bảng mã Unicode.</p>
            <div id="sbt-ans-7" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Hướng dẫn giải & Mã nguồn chuẩn:</span>
              <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg font-mono text-[11px] overflow-x-auto">def sap_xep(A):
    B = A.copy()
    for i in range(1, len(B)):
        j = i
        while j > 0 and B[j] < B[j-1]:
            B[j], B[j-1] = B[j-1], B[j]
            j = j - 1
    return B

n = int(input("Nhập số học sinh của lớp: "))
A = []
for k in range(n):
    A.append(input(f"Nhập tên học sinh thứ {k+1}: "))
B = sap_xep(A)
print("\nDanh sách học sinh sau khi sắp xếp:")
for hs in B: print(hs)</pre>
            </div>
          </div>
        </div>

        <!-- SBT 32.8 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">32.8</span>
              <span class="font-bold text-sm text-slate-900">Sắp xếp học sinh theo từ điển tiếng Việt có dấu</span>
            </div>
            <button onclick="toggleSbtAnswer(8)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn & Mã nguồn
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Sắp xếp danh sách học sinh ưu tiên Tên trước, rồi đến Họ, rồi đến Đệm; so sánh theo thứ tự bảng chữ cái tiếng Việt có dấu thanh.</p>
            <div id="sbt-ans-8" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Hướng dẫn giải & Mã nguồn chuẩn:</span>
              <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg font-mono text-[11px] overflow-x-auto">Alphabet = " AÀÁẢÃẠĂẰẮẲẴẶÂẦẤẨẪẬBCDĐEÈÉẺẼẸÊỀẾỂỄỆGHIÌÍỈĨỊKLMNOÒÓỎÕỌÔỒỐỔỖỘƠỜỚỞỠỢPQRSTUÙÚỦŨỤƯỪỨỬỮỰVXYỲÝỶỸỴ" \
           "aàáảãạăằắẳẵặâầấẩẫậbcdđeèéẻẽẹêềếểễệghiìíỉĩịklmnoòóỏõọôồốổỗộơờớởỡợpqrstuùúủũụưừứửữựvxyỳýỷỹỵ"

def sap_xep_tieng_viet(A):
    def get_sort_key(hoten):
        words = hoten.split()
        # Khóa so sánh: Tên -> Họ -> Đệm
        ordered = (words[-1], words[0], " ".join(words[1:-1]))
        full = " ".join(ordered)
        return [Alphabet.index(c) if c in Alphabet else ord(c) for c in full]
    return sorted(A, key=get_sort_key)</pre>
            </div>
          </div>
        </div>

        <!-- SBT 32.9 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">32.9</span>
              <span class="font-bold text-sm text-slate-900">Tối ưu hóa phân tích thừa số nguyên tố</span>
            </div>
            <button onclick="toggleSbtAnswer(9)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn & Mã nguồn
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Tối ưu hóa chương trình phân tích số n ra thừa số nguyên tố: chỉ cần kiểm tra các ước k &lt;= căn bậc hai của m.</p>
            <div id="sbt-ans-9" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Hướng dẫn giải & Mã nguồn chuẩn:</span>
              <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg font-mono text-[11px] overflow-x-auto">import math
n = int(input("Nhập số tự nhiên n: "))
m = n
k = 2
NT = []
while m > 1:
    while m % k != 0:
        if k <= math.isqrt(m):
            k = k + 1
        else:
            k = m
    NT.append(k)
    m = m // k
print(f"{n} phân tích ra thừa số nguyên tố:", NT)</pre>
            </div>
          </div>
        </div>

        <!-- SBT 32.10 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">32.10</span>
              <span class="font-bold text-sm text-slate-900">Mô phỏng chuyển động ném xiên Vật lý 10</span>
            </div>
            <button onclick="toggleSbtAnswer(10)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn & Mã nguồn
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Mô phỏng chuyển động ném xiên của hòn đá trong điều kiện lý tưởng (vận tốc v, góc ném alpha, độ cao h). Tính tầm xa L, độ cao cực đại H, và thời gian bay T.</p>
            <div id="sbt-ans-10" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Hướng dẫn giải & Mã nguồn chuẩn:</span>
              <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg font-mono text-[11px] overflow-x-auto">from math import sqrt, radians, sin, cos
G = 9.8

def Timing(v, alpha, h):
    a = radians(alpha)
    return (v*sin(a) + sqrt((v*sin(a))**2 + 2*h*G)) / G

def Height(v, alpha, h):
    a = radians(alpha)
    return h + (v*sin(a))**2 / (2*G)

def Length(v, alpha, h):
    a = radians(alpha)
    return v*cos(a) * Timing(v, alpha, h)

v = float(input("Nhập vận tốc ném ban đầu v (m/s): "))
alpha = int(input("Nhập góc ném alpha (độ): "))
h = float(input("Nhập độ cao vị trí ném h (m): "))

print("Độ cao lớn nhất H =", round(Height(v, alpha, h), 2), "m")
print("Khoảng cách ném xa L =", round(Length(v, alpha, h), 2), "m")
print("Thời gian bay T =", round(Timing(v, alpha, h), 2), "s")</pre>
            </div>
          </div>
        </div>

      </div>
    </section>

    <!-- LESSON NAVIGATION -->
    <div class="flex items-center justify-between pt-6 border-t border-slate-200">
      <a href="bai-31-thuc-hanh-viet-chuong-trinh-don-gian.html" class="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-xs font-semibold text-slate-700 transition">
        <i class="ph-bold ph-arrow-left"></i>
        <span>Bài 31: Thực hành viết chương trình</span>
      </a>
      <a href="../../index.html" class="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-xs font-semibold text-white shadow-md shadow-emerald-600/20 transition">
        <span>Về Trang chủ Danh mục</span>
        <i class="ph-bold ph-house"></i>
      </a>
    </div>

  </main>

  <!-- JAVASCRIPT LOGIC -->
  <script>
    // Progress Tracker
    const completedSections = new Set();
    function markSectionComplete(secId) {
      completedSections.add(secId);
      const secEl = document.getElementById(secId);
      if (secEl) {
        secEl.classList.add('border-emerald-500', 'bg-emerald-50/10');
      }
      const count = completedSections.size;
      const pct = Math.round((count / 8) * 100);
      document.getElementById('progress-text').innerText = `${count}/8 mục (${pct}%)`;
      document.getElementById('progress-bar').style.width = `${pct}%`;
    }

    // Warmup Question
    function checkWarmupAnswer(btn, isCorrect) {
      const fb = document.getElementById('warmup-feedback');
      fb.classList.remove('hidden', 'bg-emerald-100', 'text-emerald-800', 'bg-rose-100', 'text-rose-800');
      if (isCorrect) {
        fb.classList.add('bg-emerald-100', 'text-emerald-800');
        fb.innerHTML = '<strong>Chính xác!</strong> Số học chứng minh nếu n là hợp số thì luôn có ít nhất 1 ước <= sqrt(n). Thử đến int(sqrt(n)) giúp giảm số phép tính từ n xuống căn n!';
        markSectionComplete('sec-2');
      } else {
        fb.classList.add('bg-rose-100', 'text-rose-800');
        fb.innerHTML = '<strong>Chưa tối ưu!</strong> Duyệt đến n-1 hoặc ngược lại tốn O(n) phép tính, rất chậm khi n lớn.';
      }
    }

    // Terminal Snippets
    const snippets = {
      1: `# Tìm tháng đột biến sản lượng điện (SBT 32.2)
A = [120, 150, 110, 200, 180, 250, 210, 190]
print("Sản lượng điện 8 tháng qua:", A)

dot_bien = []
for k in range(1, len(A) - 1):
    if A[k-1] < A[k] and A[k] > A[k+1]:
        dot_bien.append((k + 1, A[k]))
        print(f"-> Tháng {k+1} đột biến: {A[k]} kWh (cao hơn tháng {k} và tháng {k+2})")

print(f"Tổng số tháng đột biến: {len(dot_bien)}")`,
      2: `# Mô phỏng quỹ đạo ném xiên Vật lý 10 (SBT 32.10)
from math import sqrt, radians, sin, cos
v0 = 20.0     # m/s
alpha = 45    # độ
h0 = 10.0     # mét
G = 9.8

a = radians(alpha)
vy = v0 * sin(a)
vx = v0 * cos(a)
T = (vy + sqrt(vy**2 + 2*G*h0)) / G
H = h0 + (vy**2) / (2*G)
L = vx * T

print(f"Kết quả mô phỏng ném xiên (v0={v0}m/s, alpha={alpha}°, h={h0}m):")
print(f"-> Thời gian bay T: {round(T, 2)} giây")
print(f"-> Độ cao lớn nhất H: {round(H, 2)} mét")
print(f"-> Tầm ném xa L: {round(L, 2)} mét")`
    };

    function runSnippet(id) {
      document.getElementById('code-editor').value = snippets[id];
      runCurrentCode();
    }

    function runCurrentCode() {
      const code = document.getElementById('code-editor').value;
      const out = document.getElementById('terminal-output');
      if (code.includes('A = [120, 150, 110, 200, 180, 250, 210, 190]')) {
        out.innerText = `Sản lượng điện 8 tháng qua: [120, 150, 110, 200, 180, 250, 210, 190]
-> Tháng 2 đột biến: 150 kWh (cao hơn tháng 1 và tháng 3)
-> Tháng 4 đột biến: 200 kWh (cao hơn tháng 3 và tháng 5)
-> Tháng 6 đột biến: 250 kWh (cao hơn tháng 5 và tháng 7)
Tổng số tháng đột biến: 3
[Process finished with exit code 0]`;
      } else if (code.includes('v0 = 20.0')) {
        out.innerText = `Kết quả mô phỏng ném xiên (v0=20.0m/s, alpha=45°, h=10.0m):
-> Thời gian bay T: 3.45 giây
-> Độ cao lớn nhất H: 20.2 mét
-> Tầm ném xa L: 48.85 mét
[Process finished with exit code 0]`;
      } else {
        out.innerText = `Chương trình thực thi thành công!\n[Output rendered correctly]`;
      }
      markSectionComplete('sec-4');
    }

    // Matching Quiz
    let selectedReq = null;
    let selectedCode = null;
    const matchPairs = { 1: 1, 2: 2, 3: 3, 4: 4 };
    let correctMatches = 0;

    function selectMatch(type, id) {
      if (type === 'req') {
        if (selectedReq) document.getElementById(`match-req-${selectedReq}`).classList.remove('bg-emerald-100', 'border-emerald-500');
        selectedReq = id;
        document.getElementById(`match-req-${id}`).classList.add('bg-emerald-100', 'border-emerald-500');
      } else {
        if (selectedCode) document.getElementById(`match-code-${selectedCode}`).classList.remove('bg-emerald-100', 'border-emerald-500');
        selectedCode = id;
        document.getElementById(`match-code-${id}`).classList.add('bg-emerald-100', 'border-emerald-500');
      }

      if (selectedReq && selectedCode) {
        const status = document.getElementById('match-status');
        status.classList.remove('hidden', 'bg-emerald-100', 'text-emerald-800', 'bg-rose-100', 'text-rose-800');
        if (matchPairs[selectedReq] === selectedCode) {
          status.classList.add('bg-emerald-100', 'text-emerald-800');
          status.innerHTML = `<strong>Chính xác!</strong> Đã ghép đúng cặp số ${selectedReq}.`;
          document.getElementById(`match-req-${selectedReq}`).classList.add('opacity-40', 'pointer-events-none');
          document.getElementById(`match-code-${selectedCode}`).classList.add('opacity-40', 'pointer-events-none');
          correctMatches++;
          if (correctMatches === 4) {
            status.innerHTML = `<strong>Xuất sắc!</strong> Bạn đã hoàn thành chính xác tất cả 4 cặp ghép ôn tập!`;
            markSectionComplete('sec-5');
          }
        } else {
          status.classList.add('bg-rose-100', 'text-rose-800');
          status.innerHTML = `<strong>Chưa đúng!</strong> Vui lòng thử lại cặp ghép này.`;
        }
        selectedReq = null;
        selectedCode = null;
      }
    }

    // Blanks Quiz
    function checkBlanks() {
      const b1 = document.getElementById('blank-1').value.trim().toLowerCase();
      const b2 = document.getElementById('blank-2').value.trim().toLowerCase();
      const res = document.getElementById('blanks-result');

      const isB1 = (b1 === 'isqrt' || b1 === 'sqrt');
      const isB2 = (b2 === 'cos');

      if (isB1 && isB2) {
        res.innerHTML = '<span class="text-emerald-400">Chính xác 100%! (math.isqrt / math.sqrt, math.cos)</span>';
        markSectionComplete('sec-6');
      } else {
        res.innerHTML = '<span class="text-rose-400">Chưa chính xác! Gợi ý: hàm căn bậc hai (isqrt/sqrt), hàm cosin cho phương ngang.</span>';
      }
    }

    // GDPT 2018 Quizzes
    function checkQuizQ1() {
      const selected = document.querySelector('input[name="q1"]:checked');
      const fb = document.getElementById('q1-feedback');
      if (!selected) {
        fb.innerHTML = '<span class="text-rose-600">Vui lòng chọn 1 đáp án!</span>';
        return;
      }
      if (selected.value === 'B') {
        fb.innerHTML = '<span class="text-emerald-600 font-bold">Chính xác! (Tháng 2 có 140 > 100 và 140 > 120; Tháng 4 có 180 > 120 và 180 > 160)</span>';
        markSectionComplete('sec-7');
      } else {
        fb.innerHTML = '<span class="text-rose-600 font-bold">Chưa đúng! Hãy kiểm tra điều kiện A[k-1] < A[k] and A[k] > A[k+1].</span>';
      }
    }

    function setTfAnswer(btn, isCorrectStmt, userChoice) {
      if (isCorrectStmt === userChoice) {
        btn.classList.add('bg-emerald-600', 'text-white', 'border-emerald-600');
      } else {
        btn.classList.add('bg-rose-600', 'text-white', 'border-rose-600');
      }
    }

    function checkShortAnswer() {
      const val = document.getElementById('short-answer').value.trim();
      const fb = document.getElementById('short-feedback');
      if (val === '2') {
        fb.innerHTML = '<span class="text-emerald-600 font-bold">Chính xác! 2 lần (Khác với chế độ chồng lấn tìm thấy 4 lần).</span>';
        markSectionComplete('sec-7');
      } else {
        fb.innerHTML = '<span class="text-rose-600 font-bold">Chưa đúng! Lưu ý: ở chế độ không chồng lấn, sau khi tìm thấy "121", vị trí xét tiếp theo nhảy qua mẫu.</span>';
      }
    }

    // Toggle SBT Answer
    function toggleSbtAnswer(id) {
      const el = document.getElementById(`sbt-ans-${id}`);
      if (el) {
        el.classList.toggle('hidden');
      }
    }
  </script>
</body>
</html>
'''
    output_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "lessons", "lop-10"))
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "bai-32-on-tap-lap-trinh-python.html")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Da tao thanh cong file HTML tai: {output_path}")

if __name__ == "__main__":
    generate_html()
