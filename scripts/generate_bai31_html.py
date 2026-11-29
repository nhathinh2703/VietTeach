# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 31: Thực hành viết chương trình đơn giản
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
  <title>Môn Tin học 10 - Bài 31: Thực hành viết chương trình đơn giản | VietTeach</title>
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
            Bài 31: Thực hành viết chương trình đơn giản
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
    <div class="rounded-3xl bg-gradient-to-r from-emerald-900 via-emerald-800 to-teal-900 text-white p-6 md:p-8 shadow-xl relative overflow-hidden">
      <div class="absolute -right-10 -bottom-10 opacity-10 pointer-events-none">
        <i class="ph-duotone ph-code text-[220px]"></i>
      </div>
      <div class="relative z-10 max-w-2xl space-y-3">
        <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/20 border border-emerald-400/30 text-emerald-300 text-xs font-semibold">
          <i class="ph-fill ph-check-circle"></i>
          <span>Thực hành tổng hợp Chủ đề 5: Lập trình Python</span>
        </div>
        <h2 class="text-2xl md:text-3xl font-extrabold tracking-tight">
          Xây dựng ứng dụng hoàn chỉnh & Cài đặt thuật toán
        </h2>
        <p class="text-emerald-100/90 text-sm md:text-base leading-relaxed">
          Vận dụng tổng hòa cấu trúc điều khiển, kỹ thuật phòng thủ kiểm soát đầu vào (Input Validation),
          định dạng ma trận văn bản chuyên nghiệp, và cài đặt các thuật toán kinh điển trong Khoa học máy tính.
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
            <p class="text-xs text-slate-500">Yêu cầu cần đạt chuẩn Chương trình GDPT 2018</p>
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
            <li>Kỹ thuật kiểm soát dữ liệu đầu vào (Input Validation) bằng vòng lặp while.</li>
            <li>Kỹ thuật định dạng ma trận xuất dữ liệu và tổ chức module hàm con.</li>
            <li>Cài đặt thuật toán sắp xếp chèn (Insertion sort) và kỹ thuật gỡ lỗi printline.</li>
            <li>Thuật toán Euclid tìm UCLN, phân tích thừa số nguyên tố và tìm đoạn con lớn nhất.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-teal-50/60 border border-teal-100 space-y-2">
          <div class="flex items-center gap-2 text-teal-800 font-bold text-sm">
            <i class="ph-fill ph-cpu text-base"></i>
            <span>Về năng lực</span>
          </div>
          <ul class="text-xs text-slate-700 space-y-1.5 list-disc list-inside">
            <li>Tự lập trình ứng dụng giải quyết bài toán quản lý lớp học và xử lý họ tên.</li>
            <li>Phát hiện và khắc phục các lỗi điều kiện biên (như lỗi j >= 0).</li>
            <li>Vận dụng linh hoạt phương thức chuỗi (split, join) và danh sách (slicing).</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-amber-50/60 border border-amber-100 space-y-2">
          <div class="flex items-center gap-2 text-amber-800 font-bold text-sm">
            <i class="ph-fill ph-heart text-base"></i>
            <span>Về phẩm chất</span>
          </div>
          <ul class="text-xs text-slate-700 space-y-1.5 list-disc list-inside">
            <li>Tác phong lập trình cẩn trọng, kiểm soát lỗi trước khi đưa vào vận hành.</li>
            <li>Tư duy giải thuật kiên trì và tinh thần học tập khám phá công nghệ.</li>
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
            <h3 class="text-lg font-bold text-slate-900">Khởi động: Thách thức chương trình thực tế</h3>
            <p class="text-xs text-slate-500">Tình huống xung đột nhận thức về dữ liệu không hợp lệ</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-2')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
        <p class="text-sm text-slate-700 leading-relaxed">
          <strong class="text-slate-900 font-semibold">Tình huống:</strong> Một nhóm bạn viết phần mềm tính diện tích hình chữ nhật:
        </p>
        <pre class="bg-slate-900 text-emerald-400 p-3 rounded-lg text-xs overflow-x-auto">a = float(input("Nhập chiều dài: "))
b = float(input("Nhập chiều rộng: "))
print("Diện tích hình chữ nhật là:", a * b)</pre>
        <p class="text-sm text-slate-700 leading-relaxed">
          Khi người dùng cố tình nhập <code class="text-rose-600 bg-rose-50 px-1 py-0.5 rounded font-mono">a = -5</code> và <code class="text-rose-600 bg-rose-50 px-1 py-0.5 rounded font-mono">b = 10</code>,
          chương trình không hề báo lỗi cú pháp mà vẫn vui vẻ in ra kết quả <code class="text-rose-600 bg-rose-50 px-1 py-0.5 rounded font-mono">Diện tích = -50</code>!
        </p>
        <div class="pt-2 border-t border-slate-200 text-xs text-slate-600">
          <strong>Câu hỏi suy ngẫm:</strong> Trong thực tế hình học, cạnh làm sao có thể âm? Làm cách nào để chương trình có cơ chế "tự vệ", bắt buộc người dùng phải nhập lại liên tục cho đến khi nhận được một số thực dương?
        </div>
      </div>

      <!-- Quick Interactive Question -->
      <div class="p-4 rounded-xl bg-emerald-50/50 border border-emerald-100 space-y-3">
        <span class="text-xs font-bold text-emerald-800 uppercase tracking-wider">Câu hỏi tương tác nhanh:</span>
        <p class="text-sm font-semibold text-slate-800">Cấu trúc nào sau đây là giải pháp tối ưu nhất để kiểm soát lỗi nhập liệu số dương?</p>
        <div class="space-y-2">
          <button onclick="checkWarmupAnswer(this, false)" class="w-full text-left p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-xs text-slate-700 transition">
            A. Dùng 1 lệnh <code class="font-mono text-emerald-700 font-bold">if a &lt;= 0:</code> để in cảnh báo rồi kết thúc chương trình.
          </button>
          <button onclick="checkWarmupAnswer(this, true)" class="w-full text-left p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-xs text-slate-700 transition">
            B. Dùng vòng lặp <code class="font-mono text-emerald-700 font-bold">while a &lt;= 0:</code> yêu cầu nhập lại cho đến khi a &gt; 0.
          </button>
          <button onclick="checkWarmupAnswer(this, false)" class="w-full text-left p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-xs text-slate-700 transition">
            C. Ép kiểu dữ liệu bằng hàm <code class="font-mono text-emerald-700 font-bold">abs()</code> mà không thông báo cho người dùng.
          </button>
        </div>
        <div id="warmup-feedback" class="hidden text-xs p-3 rounded-lg font-medium"></div>
      </div>
    </section>

    <!-- MỤC 3: KHÁM PHÁ KIẾN THỨC -->
    <section id="sec-3" class="study-card bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">
            3
          </div>
          <div>
            <h3 class="text-lg font-bold text-slate-900">Khám phá kiến thức: 4 Trụ cột phát triển chương trình</h3>
            <p class="text-xs text-slate-500">Các kỹ thuật chuẩn mực từ phân tích đề bài đến gỡ lỗi</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-3')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <!-- Trụ cột 1 -->
        <div class="border border-slate-200 rounded-xl p-5 bg-gradient-to-br from-white to-slate-50 space-y-3">
          <div class="flex items-center gap-2 text-emerald-700 font-bold text-sm">
            <span class="w-6 h-6 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center text-xs">1</span>
            <span>Kiểm soát dữ liệu đầu vào (Input Validation)</span>
          </div>
          <p class="text-xs text-slate-600 leading-relaxed">
            Chương trình trong thực tế luôn phải đối mặt với người dùng nhập sai kiểu hoặc sai miền dữ liệu. Vòng lặp <code class="text-emerald-700 font-mono font-bold">while</code> kiểm tra điều kiện dữ liệu không hợp lệ là chốt chặn an toàn giúp phần mềm không bị văng lỗi.
          </p>
          <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg text-[11px] overflow-x-auto">a = float(input("Nhập số thực dương a: "))
while a <= 0:
    print("Nhập sai! Số a phải lớn hơn 0.")
    a = float(input("Hãy nhập lại số thực dương a: "))</pre>
        </div>

        <!-- Trụ cột 2 -->
        <div class="border border-slate-200 rounded-xl p-5 bg-gradient-to-br from-white to-slate-50 space-y-3">
          <div class="flex items-center gap-2 text-emerald-700 font-bold text-sm">
            <span class="w-6 h-6 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center text-xs">2</span>
            <span>Định dạng đầu ra & Thiết kế hàm phụ trợ</span>
          </div>
          <p class="text-xs text-slate-600 leading-relaxed">
            Để in ma trận dữ liệu (như bảng cửu chương 2 hàng x 5 cột) thẳng hàng, ta xây dựng các hàm định dạng con như <code class="text-emerald-700 font-mono font-bold">st(n)</code> (chèn thêm dấu cách trước số có 1 chữ số) và <code class="text-emerald-700 font-mono font-bold">space(k)</code>.
          </p>
          <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg text-[11px] overflow-x-auto">def st(n):
    return " " + str(n) if n < 10 else str(n)

def space(k):
    return " " * k</pre>
        </div>

        <!-- Trụ cột 3 -->
        <div class="border border-slate-200 rounded-xl p-5 bg-gradient-to-br from-white to-slate-50 space-y-3">
          <div class="flex items-center gap-2 text-emerald-700 font-bold text-sm">
            <span class="w-6 h-6 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center text-xs">3</span>
            <span>Xử lý chuỗi & Mảng nâng cao</span>
          </div>
          <p class="text-xs text-slate-600 leading-relaxed">
            Sử dụng linh hoạt <code class="text-emerald-700 font-mono font-bold">split()</code> và <code class="text-emerald-700 font-mono font-bold">join()</code> để tách Tên học sinh (<code class="font-mono text-emerald-600">sline[-1]</code>) và Họ đệm (<code class="font-mono text-emerald-600">" ".join(sline[:-1])</code>); sử dụng kỹ thuật cắt lát <code class="font-mono text-emerald-600">A[i:i+3]</code> để tìm mẫu con trong danh sách.
          </p>
          <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg text-[11px] overflow-x-auto">sline = full_name.split()
ten = sline[-1]
ho_dem = " ".join(sline[:-1])</pre>
        </div>

        <!-- Trụ cột 4 -->
        <div class="border border-slate-200 rounded-xl p-5 bg-gradient-to-br from-white to-slate-50 space-y-3">
          <div class="flex items-center gap-2 text-emerald-700 font-bold text-sm">
            <span class="w-6 h-6 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center text-xs">4</span>
            <span>Cài đặt thuật toán & Gỡ lỗi Printline</span>
          </div>
          <p class="text-xs text-slate-600 leading-relaxed">
            Trong thuật toán sắp xếp chèn (Insertion sort), điều kiện dừng vòng lặp lùi là <code class="text-emerald-700 font-mono font-bold">while j &gt;= 0 and A[j] &gt; A[j+1]</code>. Nếu viết nhầm <code class="text-rose-600 font-mono font-bold">j &gt; 0</code> thì phần tử đầu mảng <code class="font-mono">A[0]</code> sẽ không bao giờ được hoán đổi!
          </p>
          <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg text-[11px] overflow-x-auto">while j >= 0 and A[j] > A[j+1]:
    A[j], A[j+1] = A[j+1], A[j]
    j = j - 1</pre>
        </div>
      </div>
    </section>

    <!-- MỤC 4: PYTHON TERMINAL SIMULATOR -->
    <section id="sec-4" class="study-card bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">
            4
          </div>
          <div>
            <h3 class="text-lg font-bold text-slate-900">Thực hành mô phỏng: Chạy thử nghiệm Python</h3>
            <p class="text-xs text-slate-500">Trải nghiệm tương tác thuật toán sắp xếp chèn và bảng cửu chương</p>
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
            <span class="text-xs font-mono text-slate-400 ml-2">vietteach_thuchanh31.py</span>
          </div>
          <div class="flex items-center gap-2">
            <button onclick="runSnippet(1)" class="px-3 py-1 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-mono transition">
              Snippet 1: Sắp xếp chèn
            </button>
            <button onclick="runSnippet(2)" class="px-3 py-1 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-mono transition">
              Snippet 2: Bảng cửu chương
            </button>
            <button onclick="runCurrentCode()" class="px-4 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold transition flex items-center gap-1.5">
              <i class="ph-bold ph-play"></i> Chạy mã nguồn
            </button>
          </div>
        </div>

        <!-- Terminal Editor -->
        <div class="p-4 bg-slate-950">
          <textarea id="code-editor" class="w-full h-44 bg-transparent text-emerald-400 font-mono text-xs focus:outline-none resize-none" spellcheck="false"># Thuật toán Sắp xếp chèn (Insertion Sort) với Printline gỡ lỗi (SBT 31.2)
dayA = [5, 1, 8, 4, 2]
print("Dãy ban đầu:", dayA)

n = len(dayA)
for k in range(1, n):
    val = dayA[k]
    j = k - 1
    # Kiểm tra điều kiện j >= 0 để dịch chuyển phần tử về tận đầu mảng
    while j >= 0 and dayA[j] > dayA[j+1]:
        dayA[j], dayA[j+1] = dayA[j+1], dayA[j]
        j = j - 1
    print(f"-> Sau vòng lặp k={k} (chèn {val}): {dayA}")

print("KẾT QUẢ SẮP XẾP:", dayA)</textarea>
        </div>

        <!-- Terminal Output -->
        <div class="border-t border-slate-800 bg-black/60 p-4 font-mono text-xs space-y-1">
          <div class="text-slate-500">--- KẾT QUẢ THỰC THI (OUTPUT) ---</div>
          <div id="terminal-output" class="text-slate-200 whitespace-pre-wrap leading-relaxed">Bấm nút "Chạy mã nguồn" để xem quá trình thuật toán vận hành...</div>
        </div>
      </div>
    </section>

    <!-- MỤC 5: BÀI TẬP GHÉP CẶP TƯƠNG TÁC -->
    <section id="sec-5" class="study-card bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">
            5
          </div>
          <div>
            <h3 class="text-lg font-bold text-slate-900">Tương tác: Ghép nối giải pháp thuật toán</h3>
            <p class="text-xs text-slate-500">Nối yêu cầu bài toán với đoạn mã / phương thức Python tương ứng</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-5')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="space-y-4">
        <p class="text-xs text-slate-600">Chọn 1 ô ở <strong>Cột Yêu cầu</strong> rồi chọn 1 ô ở <strong>Cột Mã Python</strong> để tạo thành cặp ghép chính xác:</p>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <!-- Cột Trái -->
          <div class="space-y-2">
            <h4 class="text-xs font-bold text-emerald-800 uppercase tracking-wider">Cột A: Yêu cầu bài toán</h4>
            <div id="match-req-1" onclick="selectMatch('req', 1)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs cursor-pointer transition">
              1. Bắt buộc nhập số thực dương cho đến khi đúng (SBT 31.1)
            </div>
            <div id="match-req-2" onclick="selectMatch('req', 2)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs cursor-pointer transition">
              2. Tách tên học sinh từ chuỗi họ tên đầy đủ (SBT 31.6)
            </div>
            <div id="match-req-3" onclick="selectMatch('req', 3)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs cursor-pointer transition">
              3. Tìm mẫu con gồm 3 phần tử [1, 2, 3] trong mảng A (SBT 31.4)
            </div>
            <div id="match-req-4" onclick="selectMatch('req', 4)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs cursor-pointer transition">
              4. Thuật toán Euclid tìm ước chung lớn nhất (SBT 31.8)
            </div>
          </div>

          <!-- Cột Phải -->
          <div class="space-y-2">
            <h4 class="text-xs font-bold text-emerald-800 uppercase tracking-wider">Cột B: Cú pháp / Đoạn mã Python</h4>
            <div id="match-code-3" onclick="selectMatch('code', 3)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs font-mono cursor-pointer transition">
              A[i : i + 3] == [1, 2, 3]
            </div>
            <div id="match-code-1" onclick="selectMatch('code', 1)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs font-mono cursor-pointer transition">
              while a &lt;= 0: a = float(input(...))
            </div>
            <div id="match-code-4" onclick="selectMatch('code', 4)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs font-mono cursor-pointer transition">
              while b &gt; 0: a, b = b, a % b
            </div>
            <div id="match-code-2" onclick="selectMatch('code', 2)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs font-mono cursor-pointer transition">
              hoten.split()[-1]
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
            <h3 class="text-lg font-bold text-slate-900">Thử thách: Điền khuyết hoàn thiện mã nguồn</h3>
            <p class="text-xs text-slate-500">Hoàn thành đoạn mã thuật toán sắp xếp chèn và đếm năm nhuận</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-6')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="p-5 rounded-2xl bg-slate-900 text-slate-200 space-y-4 font-mono text-xs">
        <p class="text-slate-400"># Điền từ thích hợp vào các ô trống dưới đây để hoàn thiện chương trình:</p>
        
        <div class="space-y-3 leading-loose">
          <div>
            def sap_xep_chen(A):<br>
            &nbsp;&nbsp;&nbsp;&nbsp;n = len(A)<br>
            &nbsp;&nbsp;&nbsp;&nbsp;for k in range(1, n):<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;j = k - 1<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;while j 
            <input type="text" id="blank-1" class="w-16 px-2 py-0.5 bg-slate-800 border border-slate-700 rounded text-emerald-400 text-center font-bold" placeholder="toán tử"> 
            and A[j] &gt; A[j+1]:<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;A[j], A[j+1] = A[j+1], A[j]<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;j = j - 
            <input type="text" id="blank-2" class="w-12 px-2 py-0.5 bg-slate-800 border border-slate-700 rounded text-emerald-400 text-center font-bold" placeholder="số">
          </div>

          <div class="pt-2 border-t border-slate-800">
            def la_nam_nhuan(year):<br>
            &nbsp;&nbsp;&nbsp;&nbsp;if (year % 
            <input type="text" id="blank-3" class="w-16 px-2 py-0.5 bg-slate-800 border border-slate-700 rounded text-emerald-400 text-center font-bold" placeholder="số"> 
            == 0) or (year % 4 == 0 and year % 100 != 0):<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return True<br>
            &nbsp;&nbsp;&nbsp;&nbsp;return False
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
            <h3 class="text-lg font-bold text-slate-900">Luyện tập trắc nghiệm: Đánh giá năng lực</h3>
            <p class="text-xs text-slate-500">3 dạng thức câu hỏi chuẩn theo định dạng Bộ Giáo dục và Đào tạo</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-7')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <!-- Dạng 1: Trắc nghiệm nhiều lựa chọn -->
      <div class="p-5 rounded-2xl bg-slate-50 border border-slate-200 space-y-4">
        <div class="flex items-center gap-2">
          <span class="px-2.5 py-1 rounded bg-emerald-100 text-emerald-800 text-[10px] font-bold uppercase">Dạng 1</span>
          <span class="text-xs font-bold text-slate-700">Câu hỏi nhiều lựa chọn (Chọn 1 đáp án đúng nhất)</span>
        </div>
        <p class="text-sm font-semibold text-slate-900">
          Câu 1 (SBT 31.2): Trong thuật toán sắp xếp chèn, nếu lập trình viên viết điều kiện lặp là <code class="font-mono text-rose-600 bg-rose-50 px-1 py-0.5 rounded">while j &gt; 0 and A[j] &gt; A[j+1]:</code> thì dãy ban đầu <code class="font-mono">[5, 1, 8, 4, 2]</code> sẽ nhận kết quả nào?
        </p>
        <div class="space-y-2 text-xs">
          <label class="flex items-center gap-2.5 p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer transition">
            <input type="radio" name="q1" value="A" class="text-emerald-600">
            <span>A. Dãy được sắp xếp đúng hoàn toàn thành [1, 2, 4, 5, 8].</span>
          </label>
          <label class="flex items-center gap-2.5 p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer transition">
            <input type="radio" name="q1" value="B" class="text-emerald-600">
            <span>B. Chương trình báo lỗi ngoại lệ IndexOutOfBoundsError.</span>
          </label>
          <label class="flex items-center gap-2.5 p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer transition">
            <input type="radio" name="q1" value="C" class="text-emerald-600">
            <span>C. Phần tử số 1 không được đẩy về đầu (vị trí 0), kết quả là [5, 1, 2, 4, 8].</span>
          </label>
          <label class="flex items-center gap-2.5 p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer transition">
            <input type="radio" name="q1" value="D" class="text-emerald-600">
            <span>D. Chương trình bị rơi vào vòng lặp vô hạn không bao giờ dừng.</span>
          </label>
        </div>
        <div class="flex items-center justify-between pt-2">
          <button onclick="checkQuizQ1()" class="px-4 py-1.5 bg-emerald-600 hover:bg-emerald-500 text-white rounded-lg text-xs font-bold transition">Kiểm tra</button>
          <span id="q1-feedback" class="text-xs font-semibold"></span>
        </div>
      </div>

      <!-- Dạng 2: Trắc nghiệm Đúng / Sai -->
      <div class="p-5 rounded-2xl bg-slate-50 border border-slate-200 space-y-4">
        <div class="flex items-center gap-2">
          <span class="px-2.5 py-1 rounded bg-teal-100 text-teal-800 text-[10px] font-bold uppercase">Dạng 2</span>
          <span class="text-xs font-bold text-slate-700">Câu hỏi Đúng / Sai (Đánh giá từng mệnh đề)</span>
        </div>
        <p class="text-sm font-semibold text-slate-900">
          Câu 2: Xét các kỹ thuật lập trình và xử lý thuật toán trong Python:
        </p>
        <div class="space-y-3 text-xs">
          <div class="p-3 bg-white rounded-xl border border-slate-200 flex items-center justify-between">
            <span class="max-w-md">a) Để kiểm soát lỗi nhập số thực dương a, ta có thể dùng vòng lặp <code class="font-mono text-emerald-700">while a &lt;= 0:</code>.</span>
            <div class="flex gap-2">
              <button onclick="setTfAnswer(this, true, true)" class="px-3 py-1 rounded border border-slate-200 hover:bg-emerald-50 text-slate-700 text-xs font-semibold">Đúng</button>
              <button onclick="setTfAnswer(this, true, false)" class="px-3 py-1 rounded border border-slate-200 hover:bg-rose-50 text-slate-700 text-xs font-semibold">Sai</button>
            </div>
          </div>
          <div class="p-3 bg-white rounded-xl border border-slate-200 flex items-center justify-between">
            <span class="max-w-md">b) Phương thức <code class="font-mono text-emerald-700">split()</code> luôn trả về một xâu ký tự đã được loại bỏ khoảng trắng.</span>
            <div class="flex gap-2">
              <button onclick="setTfAnswer(this, false, true)" class="px-3 py-1 rounded border border-slate-200 hover:bg-emerald-50 text-slate-700 text-xs font-semibold">Đúng</button>
              <button onclick="setTfAnswer(this, false, false)" class="px-3 py-1 rounded border border-slate-200 hover:bg-rose-50 text-slate-700 text-xs font-semibold">Sai</button>
            </div>
          </div>
          <div class="p-3 bg-white rounded-xl border border-slate-200 flex items-center justify-between">
            <span class="max-w-md">c) Kỹ thuật cắt lát <code class="font-mono text-emerald-700">A[i : i+3]</code> lấy ra 3 phần tử liên tiếp từ chỉ số i đến i+2 của mảng A.</span>
            <div class="flex gap-2">
              <button onclick="setTfAnswer(this, true, true)" class="px-3 py-1 rounded border border-slate-200 hover:bg-emerald-50 text-slate-700 text-xs font-semibold">Đúng</button>
              <button onclick="setTfAnswer(this, true, false)" class="px-3 py-1 rounded border border-slate-200 hover:bg-rose-50 text-slate-700 text-xs font-semibold">Sai</button>
            </div>
          </div>
        </div>
      </div>

      <!-- Dạng 3: Trắc nghiệm trả lời ngắn -->
      <div class="p-5 rounded-2xl bg-slate-50 border border-slate-200 space-y-4">
        <div class="flex items-center gap-2">
          <span class="px-2.5 py-1 rounded bg-amber-100 text-amber-800 text-[10px] font-bold uppercase">Dạng 3</span>
          <span class="text-xs font-bold text-slate-700">Câu hỏi trả lời ngắn (Nhập đáp số)</span>
        </div>
        <p class="text-sm font-semibold text-slate-900">
          Câu 3 (SBT 31.7): Áp dụng quy tắc năm nhuận (chia hết cho 400 hoặc chia hết cho 4 nhưng không chia hết cho 100), trong thế kỉ XXI (từ năm 2001 đến năm 2100) có chính xác bao nhiêu năm nhuận?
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
            <p class="text-xs text-slate-500">Toàn bộ 10 bài tập SBT Bài 31 (Trang 63-66) kèm phân tích & lời giải chi tiết</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-8')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="space-y-4">

        <!-- SBT 31.1 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">31.1</span>
              <span class="font-bold text-sm text-slate-900">Kiểm soát nhập số thực dương</span>
            </div>
            <button onclick="toggleSbtAnswer(1)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn & Mã nguồn
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Viết chương trình yêu cầu nhập số thực dương a. Chương trình cần kiểm soát lỗi nhập dữ liệu: Nếu số đã nhập nhỏ hơn hoặc bằng 0 thì thông báo "Nhập sai, số a phải lớn hơn 0. Hãy nhập lại." cho đến khi nhập đúng.</p>
            <div id="sbt-ans-1" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Hướng dẫn giải & Mã nguồn chuẩn:</span>
              <p class="text-slate-600">Sử dụng vòng lặp while với điều kiện a &lt;= 0. Khi điều kiện này còn đúng, ta in thông báo nhắc nhở và đọc lại giá trị a từ bàn phím.</p>
              <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg font-mono text-[11px] overflow-x-auto">a = float(input("Nhập số thực dương a: "))
while a <= 0:
    print("Nhập sai, số a phải lớn hơn 0. Hãy nhập lại.")
    a = float(input("Nhập số thực dương a: "))
print("Đã nhận số hợp lệ a =", a)</pre>
            </div>
          </div>
        </div>

        <!-- SBT 31.2 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">31.2</span>
              <span class="font-bold text-sm text-slate-900">Thuật toán sắp xếp chèn và Gỡ lỗi Printline</span>
            </div>
            <button onclick="toggleSbtAnswer(2)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn & Mã nguồn
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Cho trước dãy số A = [5, 1, 8, 4, 2]. Viết chương trình sắp xếp theo thuật toán sắp xếp chèn. Bổ sung lệnh printline in giá trị trung gian để theo dõi và tìm lỗi.</p>
            <div id="sbt-ans-2" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Hướng dẫn giải & Mã nguồn chuẩn:</span>
              <p class="text-slate-600">Lỗi trong đoạn code ban đầu: điều kiện while là <code class="font-mono text-rose-600 font-bold">j &gt; 0</code> làm cho phần tử tại vị trí j=0 không được so sánh với A[1]. Sửa lại thành <code class="font-mono text-emerald-700 font-bold">j &gt;= 0</code>.</p>
              <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg font-mono text-[11px] overflow-x-auto">dayA = [5, 1, 8, 4, 2]
def sap_xep(A):
    n = len(A)
    for k in range(1, n):
        print("vòng", k, "số đang xét:", A[k], end=" ")
        j = k - 1
        while j >= 0 and A[j] > A[j+1]: # Đã sửa thành j >= 0
            A[j], A[j+1] = A[j+1], A[j]
            j = j - 1
        print(A)

A = dayA.copy()
sap_xep(A)
print("Dãy đích:", A)</pre>
            </div>
          </div>
        </div>

        <!-- SBT 31.3 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">31.3</span>
              <span class="font-bold text-sm text-slate-900">In bảng cửu chương dạng khối 2 hàng x 5 cột</span>
            </div>
            <button onclick="toggleSbtAnswer(3)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn & Mã nguồn
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Viết chương trình in bảng cửu chương thành 10 khối gồm 2 hàng, 5 cột (Hàng 1: bảng từ 1 đến 5; Hàng 2: bảng từ 6 đến 10) căn lề thẳng hàng đều đặn.</p>
            <div id="sbt-ans-3" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Hướng dẫn giải & Mã nguồn chuẩn:</span>
              <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg font-mono text-[11px] overflow-x-auto">def st(n):
    return " " + str(n) if n < 10 else str(n)

def space(k):
    return " " * k

def printBCC():
    # Hàng 1: Từ 1 đến 5
    for h in range(10):
        i = h + 1
        for j in range(1, 6):
            print(st(j) + " x " + st(i) + " = " + st(i*j) + space(2), end=" ")
        print()
    print()
    # Hàng 2: Từ 6 đến 10
    for h in range(10):
        i = h + 1
        for j in range(6, 11):
            print(st(j) + " x " + st(i) + " = " + st(i*j) + space(2), end=" ")
        print()

printBCC()</pre>
            </div>
          </div>
        </div>

        <!-- SBT 31.4 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">31.4</span>
              <span class="font-bold text-sm text-slate-900">Tìm vị trí đầu tiên của mẫu con [1, 2, 3]</span>
            </div>
            <button onclick="toggleSbtAnswer(4)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn & Mã nguồn
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Cho trước dãy số A. Viết chương trình tìm và chỉ ra vị trí đầu tiên của dãy mà 3 số hạng liên tiếp có giá trị là 1, 2, 3 (hoặc p, q, s bất kì).</p>
            <div id="sbt-ans-4" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Hướng dẫn giải & Mã nguồn chuẩn:</span>
              <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg font-mono text-[11px] overflow-x-auto">A = [0, 4, 0, 1, 2, 3, 8, 9, 0, 1, 2, 3, 17, -16, 0, 1, 2]
p = [1, 2, 3]
pkq = -1
i = 0
while i <= len(A) - 3 and pkq == -1:
    if A[i : i+3] == p:
        pkq = i
    else:
        i = i + 1

if pkq >= 0:
    print("Tìm thấy mẫu", p, "tại vị trí", pkq)
else:
    print("Không tìm thấy mẫu", p)</pre>
            </div>
          </div>
        </div>

        <!-- SBT 31.5 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">31.5</span>
              <span class="font-bold text-sm text-slate-900">Sắp xếp xâu kí tự: Chữ số sang trái, chữ cái sang phải</span>
            </div>
            <button onclick="toggleSbtAnswer(5)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn & Mã nguồn
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Nhập xâu kí tự bất kì từ bàn phím. Cần sắp xếp lại: các chữ số dồn sang trái, các chữ cái tiếng Anh dồn sang phải, các kí tự khác giữ nguyên vị trí.</p>
            <div id="sbt-ans-5" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Hướng dẫn giải & Mã nguồn chuẩn:</span>
              <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg font-mono text-[11px] overflow-x-auto">S = input("Nhập xâu kí tự bất kì: ")
s_tr = ""
s_ph = ""
s_gi = ""
for ch in S:
    if "0" <= ch <= "9":
        s_tr = s_tr + ch
    elif ("a" <= ch <= "z") or ("A" <= ch <= "Z"):
        s_ph = s_ph + ch
    else:
        s_gi = s_gi + ch

Skq = s_tr + s_gi + s_ph
print("Xâu kết quả:", Skq)</pre>
            </div>
          </div>
        </div>

        <!-- SBT 31.6 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">31.6</span>
              <span class="font-bold text-sm text-slate-900">Tách riêng Tên và Họ đệm học sinh</span>
            </div>
            <button onclick="toggleSbtAnswer(6)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn & Mã nguồn
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Nhập số tự nhiên n, sau đó nhập n họ tên đầy đủ học sinh trong lớp. Khi kết thúc in ra danh sách học sinh với 2 cột: cột 1 là tên, cột 2 là họ đệm.</p>
            <div id="sbt-ans-6" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Hướng dẫn giải & Mã nguồn chuẩn:</span>
              <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg font-mono text-[11px] overflow-x-auto">n = int(input("Nhập số học sinh trong lớp: "))
ten = []
hodem = []
for i in range(n):
    s = input("Nhập họ tên học sinh thứ " + str(i+1) + ": ")
    sline = s.split()
    m = len(sline) - 1
    ten.append(sline[m])
    del sline[m]
    hodem.append(" ".join(sline))

print("\nDanh sách học sinh (Cột 1: Tên | Cột 2: Họ đệm):")
for i in range(n):
    print(f"{ten[i]:<15} | {hodem[i]}")</pre>
            </div>
          </div>
        </div>

        <!-- SBT 31.7 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">31.7</span>
              <span class="font-bold text-sm text-slate-900">Đếm số năm nhuận trong khoảng [Y1, Y2]</span>
            </div>
            <button onclick="toggleSbtAnswer(7)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn & Mã nguồn
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Nhập hai số tự nhiên Y1, Y2 (Y2 &gt; Y1). Tính xem trong khoảng từ Y1 đến Y2 có bao nhiêu năm nhuận. Áp dụng tính xem trong thế kỉ XXI (2001-2100) có bao nhiêu năm nhuận.</p>
            <div id="sbt-ans-7" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Hướng dẫn giải & Mã nguồn chuẩn:</span>
              <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg font-mono text-[11px] overflow-x-auto">def nhuan(year):
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        return True
    return False

def Tinh_nhuan(Y1, Y2):
    count = 0
    for year in range(Y1, Y2 + 1):
        if nhuan(year):
            count += 1
    return count

Y1 = int(input("Nhập năm đầu: "))
Y2 = int(input("Nhập năm cuối: "))
print(f"Từ năm {Y1} đến năm {Y2} có {Tinh_nhuan(Y1, Y2)} năm nhuận.")
print("Thế kỉ XXI (2001-2100) có:", Tinh_nhuan(2001, 2100), "năm nhuận.")</pre>
            </div>
          </div>
        </div>

        <!-- SBT 31.8 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">31.8</span>
              <span class="font-bold text-sm text-slate-900">Thuật toán Euclid tìm Ước chung lớn nhất (UCLN)</span>
            </div>
            <button onclick="toggleSbtAnswer(8)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn & Mã nguồn
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Cài đặt hàm UCLN(a, b) = UCLN(b, a % b) nếu b &gt; 0 và UCLN(a, 0) = a. Viết chương trình nhập hai số a, b và in ra UCLN.</p>
            <div id="sbt-ans-8" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Hướng dẫn giải & Mã nguồn chuẩn:</span>
              <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg font-mono text-[11px] overflow-x-auto">def UCLN(a, b):
    while b > 0:
        r = a % b
        a = b
        b = r
    return a

a = int(input("Nhập số a: "))
b = int(input("Nhập số b: "))
print("UCLN là:", UCLN(a, b))</pre>
            </div>
          </div>
        </div>

        <!-- SBT 31.9 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">31.9</span>
              <span class="font-bold text-sm text-slate-900">In các ước số nguyên tố khác nhau của n</span>
            </div>
            <button onclick="toggleSbtAnswer(9)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn & Mã nguồn
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Nhập số tự nhiên n &gt; 1, in ra tất cả các ước số nguyên tố khác nhau của n theo hàng ngang trên màn hình. (Ví dụ: n = 10 in ra 2 5; n = 12 in ra 2 3).</p>
            <div id="sbt-ans-9" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Hướng dẫn giải & Mã nguồn chuẩn:</span>
              <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg font-mono text-[11px] overflow-x-auto">n = int(input("Nhập số tự nhiên n: "))
print(n, ":", end=" ")
k = 2
while n > 1:
    while k < n and n % k != 0:
        k = k + 1
    if k <= n and n % k == 0:
        print(k, end=" ")
        while n % k == 0:
            n = n // k
    k = k + 1
print()</pre>
            </div>
          </div>
        </div>

        <!-- SBT 31.10 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">31.10</span>
              <span class="font-bold text-sm text-slate-900">Bài toán tìm tổng con lớn nhất (Maximum Subarray)</span>
            </div>
            <button onclick="toggleSbtAnswer(10)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn & Mã nguồn
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Cho dãy điểm đánh giá địa điểm du lịch A = [1, 7, -5, -9, 3, -1, 10, -6, 5]. Hãy thiết kế chương trình tìm một đoạn con liên tục A[i ... j] có tổng lớn nhất.</p>
            <div id="sbt-ans-10" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Hướng dẫn giải & Mã nguồn chuẩn:</span>
              <pre class="bg-slate-900 text-emerald-300 p-3 rounded-lg font-mono text-[11px] overflow-x-auto">A = [1, 7, -5, -9, 3, -1, 10, -6, 5]
n = len(A)
imax = 0
jmax = 0
Smax = A[0]
for i in range(n):
    S = 0
    for j in range(i, n):
        S = S + A[j]
        if S > Smax:
            imax = i
            jmax = j
            Smax = S

print("Chương trình du lịch tối ưu là:")
print(f"Từ chỉ số {imax} đến {jmax} với tổng điểm:", Smax)
for i in range(imax, jmax + 1):
    print(A[i], end=" ")
print()</pre>
            </div>
          </div>
        </div>

      </div>
    </section>

    <!-- LESSON NAVIGATION -->
    <div class="flex items-center justify-between pt-6 border-t border-slate-200">
      <a href="bai-30-kiem-thu-va-go-loi-chuong-trinh.html" class="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-xs font-semibold text-slate-700 transition">
        <i class="ph-bold ph-arrow-left"></i>
        <span>Bài 30: Kiểm thử & Gỡ lỗi</span>
      </a>
      <a href="bai-32-on-tap-lap-trinh-python.html" class="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-xs font-semibold text-white shadow-md shadow-emerald-600/20 transition">
        <span>Bài 32: Ôn tập lập trình Python</span>
        <i class="ph-bold ph-arrow-right"></i>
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
        fb.innerHTML = '<strong>Chính xác!</strong> Vòng lặp while a <= 0 là kỹ thuật phòng vệ chuẩn mực giúp kiểm soát lỗi nhập liệu và bắt người dùng nhập lại.';
        markSectionComplete('sec-2');
      } else {
        fb.classList.add('bg-rose-100', 'text-rose-800');
        fb.innerHTML = '<strong>Chưa tối ưu!</strong> Câu lệnh if chỉ kiểm tra 1 lần rồi thoát, không thể bắt người dùng nhập lại liên tục cho đến khi đúng.';
      }
    }

    // Terminal Snippets
    const snippets = {
      1: `# Thuật toán Sắp xếp chèn (Insertion Sort) với Printline gỡ lỗi (SBT 31.2)
dayA = [5, 1, 8, 4, 2]
print("Dãy ban đầu:", dayA)

n = len(dayA)
for k in range(1, n):
    val = dayA[k]
    j = k - 1
    while j >= 0 and dayA[j] > dayA[j+1]:
        dayA[j], dayA[j+1] = dayA[j+1], dayA[j]
        j = j - 1
    print(f"-> Sau vòng k={k} (chèn {val}): {dayA}")

print("KẾT QUẢ SẮP XẾP:", dayA)`,
      2: `# In bảng cửu chương 2 hàng x 5 cột cân đối (SBT 31.3)
def st(n):
    return " " + str(n) if n < 10 else str(n)

# In khối 1: Từ 1 đến 5
print("=== BẢNG CỬU CHƯƠNG KHỐI 1 (1 đến 5) ===")
for i in range(1, 10):
    for j in range(1, 6):
        print(f"{st(j)} x {st(i)} = {st(j*i)}", end="  |  ")
    print()`
    };

    function runSnippet(id) {
      document.getElementById('code-editor').value = snippets[id];
      runCurrentCode();
    }

    function runCurrentCode() {
      const code = document.getElementById('code-editor').value;
      const out = document.getElementById('terminal-output');
      if (code.includes('dayA = [5, 1, 8, 4, 2]')) {
        out.innerText = `Dãy ban đầu: [5, 1, 8, 4, 2]
-> Sau vòng k=1 (chèn 1): [1, 5, 8, 4, 2]
-> Sau vòng k=2 (chèn 8): [1, 5, 8, 4, 2]
-> Sau vòng k=3 (chèn 4): [1, 4, 5, 8, 2]
-> Sau vòng k=4 (chèn 2): [1, 2, 4, 5, 8]
KẾT QUẢ SẮP XẾP: [1, 2, 4, 5, 8]
[Process finished with exit code 0]`;
      } else if (code.includes('BẢNG CỬU CHƯƠNG KHỐI 1')) {
        out.innerText = `=== BẢNG CỬU CHƯƠNG KHỐI 1 (1 đến 5) ===
 1 x  1 =  1  |   2 x  1 =  2  |   3 x  1 =  3  |   4 x  1 =  4  |   5 x  1 =  5  |  
 1 x  2 =  2  |   2 x  2 =  4  |   3 x  2 =  6  |   4 x  2 =  8  |   5 x  2 = 10  |  
 1 x  3 =  3  |   2 x  3 =  6  |   3 x  3 =  9  |   4 x  3 = 12  |   5 x  3 = 15  |  
 1 x  4 =  4  |   2 x  4 =  8  |   3 x  4 = 12  |   4 x  4 = 16  |   5 x  4 = 20  |  
 1 x  5 =  5  |   2 x  5 = 10  |   3 x  5 = 15  |   4 x  5 = 20  |   5 x  5 = 25  |  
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
            status.innerHTML = `<strong>Tuyệt vời!</strong> Bạn đã hoàn thành chính xác tất cả 4 cặp ghép thuật toán!`;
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
      const b1 = document.getElementById('blank-1').value.trim();
      const b2 = document.getElementById('blank-2').value.trim();
      const b3 = document.getElementById('blank-3').value.trim();
      const res = document.getElementById('blanks-result');

      const isB1 = (b1 === '>=' || b1 === '>= 0' || b1 === '>=0');
      const isB2 = (b2 === '1');
      const isB3 = (b3 === '400');

      if (isB1 && isB2 && isB3) {
        res.innerHTML = '<span class="text-emerald-400">Chính xác 100%! (j >= 0, j - 1, year % 400 == 0)</span>';
        markSectionComplete('sec-6');
      } else {
        res.innerHTML = '<span class="text-rose-400">Chưa chính xác! Gợi ý: điều kiện j >=, bước nhảy lùi 1, năm nhuận chia hết 400.</span>';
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
      if (selected.value === 'C') {
        fb.innerHTML = '<span class="text-emerald-600 font-bold">Chính xác! (SBT 31.2: Vòng lặp dừng khi j=0 nên không hoán đổi được A[0], dãy đích là [5, 1, 2, 4, 8])</span>';
        markSectionComplete('sec-7');
      } else {
        fb.innerHTML = '<span class="text-rose-600 font-bold">Chưa đúng! Hãy nhớ lại điều kiện dừng j > 0 khi j giảm về 0.</span>';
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
      if (val === '24') {
        fb.innerHTML = '<span class="text-emerald-600 font-bold">Chính xác! 24 năm nhuận (Năm 2100 chia hết cho 100 nhưng không chia hết cho 400 nên không nhuận: 25 - 1 = 24).</span>';
        markSectionComplete('sec-7');
      } else {
        fb.innerHTML = '<span class="text-rose-600 font-bold">Chưa đúng! Gợi ý: Từ 2001 đến 2100 có 25 năm chia hết cho 4, nhưng năm 2100 có phải năm nhuận không?</span>';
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
    output_path = os.path.join(output_dir, "bai-31-thuc-hanh-viet-chuong-trinh-don-gian.html")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Da tao thanh cong file HTML tai: {output_path}")

if __name__ == "__main__":
    generate_html()
