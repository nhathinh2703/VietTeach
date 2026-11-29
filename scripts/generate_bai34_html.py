# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 34: Nghề phát triển phần mềm
Bao gồm đầy đủ 8 mục sư phạm, role explorer, bài tập ghép cặp, điền khuyết,
trắc nghiệm 3 dạng chuẩn BGD, và Mục 8 chứa toàn bộ 4 bài tập SBT kèm hướng dẫn chi tiết.
"""

import os

def generate_html():
    html_content = '''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Môn Tin học 10 - Bài 34: Nghề phát triển phần mềm | VietTeach</title>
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
            Tin học 10 • Chủ đề 6: Hướng nghiệp
          </span>
          <h1 class="text-sm md:text-base font-bold text-slate-900 leading-tight">
            Bài 34: Nghề phát triển phần mềm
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
    <div class="rounded-3xl bg-gradient-to-r from-emerald-950 via-teal-900 to-slate-900 text-white p-6 md:p-8 shadow-xl relative overflow-hidden">
      <div class="absolute -right-10 -bottom-10 opacity-10 pointer-events-none">
        <i class="ph-duotone ph-terminal-window text-[220px]"></i>
      </div>
      <div class="relative z-10 max-w-2xl space-y-3">
        <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/20 border border-emerald-400/30 text-emerald-300 text-xs font-semibold">
          <i class="ph-fill ph-code-block"></i>
          <span>Bài tổng kết chương trình Tin học 10 GDPT 2018</span>
        </div>
        <h2 class="text-2xl md:text-3xl font-extrabold tracking-tight">
          Nghề Phát triển Phần mềm & Kiến trúc sư Thế giới số
        </h2>
        <p class="text-emerald-100/90 text-sm md:text-base leading-relaxed">
          Khám phá toàn diện bức tranh ngành Kỹ thuật phần mềm (Software Engineering), vòng đời phát triển SDLC,
          các vị trí việc làm đắt giá (Dev, QA, BA, PM) và bệ phóng tri thức vững chắc thời phổ thông.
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
            <p class="text-xs text-slate-500">Chuẩn năng lực định hướng nghề nghiệp CNTT theo GDPT 2018</p>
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
            <li>Nắm rõ 6 giai đoạn của vòng đời phần mềm (SDLC).</li>
            <li>Phân biệt vai trò và tố chất của Lập trình viên, Tester, BA, PM.</li>
            <li>Xác định kiềng ba chân tri thức thời phổ thông: Tin học, Toán học, Tiếng Anh (SBT 34.1).</li>
            <li>Thông tin tuyển sinh đại học (A00, A01, D01, D07) và Top 10 doanh nghiệp phần mềm (SBT 34.2, 34.3, 34.4).</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-teal-50/60 border border-teal-100 space-y-2">
          <div class="flex items-center gap-2 text-teal-800 font-bold text-sm">
            <i class="ph-fill ph-cpu text-base"></i>
            <span>Về năng lực</span>
          </div>
          <ul class="text-xs text-slate-700 space-y-1.5 list-disc list-inside">
            <li>Tự xây dựng lộ trình học tập và rèn luyện kỹ năng giải quyết vấn đề.</li>
            <li>Khai thác diễn đàn và nguồn học liệu lập trình quốc tế (GitHub, Stack Overflow).</li>
            <li>Tra cứu và so sánh đề án tuyển sinh ngành CNTT/Kỹ thuật phần mềm.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-amber-50/60 border border-amber-100 space-y-2">
          <div class="flex items-center gap-2 text-amber-800 font-bold text-sm">
            <i class="ph-fill ph-shield-check text-base"></i>
            <span>Về phẩm chất</span>
          </div>
          <ul class="text-xs text-slate-700 space-y-1.5 list-disc list-inside">
            <li>Ý thức kỷ luật, tỉ mỉ, kiên nhẫn và tinh thần trách nhiệm với sản phẩm công nghệ.</li>
            <li>Đạo đức nghề nghiệp: tôn trọng bản quyền phần mềm và bảo mật thông tin người dùng.</li>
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
            <h3 class="text-lg font-bold text-slate-900">Khởi động: Sức mạnh vô hình của các dòng code</h3>
            <p class="text-xs text-slate-500">Thế giới hiện đại vận hành trên các hệ thống phần mềm</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-2')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
        <p class="text-sm text-slate-700 leading-relaxed">
          <strong class="text-slate-900 font-semibold">Tình huống suy ngẫm:</strong> Hãy tưởng tượng một buổi sáng bạn thức dậy và tất cả phần mềm trên thế giới đều ngừng hoạt động:
        </p>
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 pt-2 text-xs">
          <div class="p-3 bg-white rounded-xl border border-slate-200 space-y-1">
            <span class="font-bold text-emerald-700">Giao thông tê liệt</span>
            <p class="text-slate-500">Đèn tín hiệu giao thông, hệ thống điều phối bay và định vị GPS đều ngừng chạy.</p>
          </div>
          <div class="p-3 bg-white rounded-xl border border-slate-200 space-y-1">
            <span class="font-bold text-emerald-700">Tài chính đóng băng</span>
            <p class="text-slate-500">Mọi cây ATM, ứng dụng ngân hàng số và cổng thanh toán online không thể giao dịch.</p>
          </div>
          <div class="p-3 bg-white rounded-xl border border-slate-200 space-y-1">
            <span class="font-bold text-emerald-700">Thông tin gián đoạn</span>
            <p class="text-slate-500">Không có mạng xã hội, tin tức truyền hình hay các nền tảng y tế số quản lý bệnh viện.</p>
          </div>
        </div>
        <p class="text-xs text-slate-600 pt-2 border-t border-slate-200">
          Điều đó chứng minh rằng những kỹ sư phát triển phần mềm đang nắm giữ huyết mạch vận hành của toàn bộ nền kinh tế số thế giới!
        </p>
      </div>

      <!-- Quick Interactive Question -->
      <div class="p-4 rounded-xl bg-emerald-50/50 border border-emerald-100 space-y-3">
        <span class="text-xs font-bold text-emerald-800 uppercase tracking-wider">Câu hỏi tương tác nhanh:</span>
        <p class="text-sm font-semibold text-slate-800">Trong 3 môn học sau, môn nào đóng vai trò chìa khóa giúp kỹ sư phần mềm tra cứu thư viện, đọc hiểu tài liệu quốc tế và giao tiếp toàn cầu?</p>
        <div class="space-y-2">
          <button onclick="checkWarmupAnswer(this, false)" class="w-full text-left p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-xs text-slate-700 transition">
            A. Môn Lịch sử.
          </button>
          <button onclick="checkWarmupAnswer(this, true)" class="w-full text-left p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-xs text-slate-700 transition">
            B. Môn Tiếng Anh (Đặc biệt là khả năng đọc hiểu tài liệu chuyên ngành CNTT).
          </button>
          <button onclick="checkWarmupAnswer(this, false)" class="w-full text-left p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-xs text-slate-700 transition">
            C. Môn Giáo dục thể chất.
          </button>
        </div>
        <div id="warmup-feedback" class="hidden text-xs p-3 rounded-lg font-medium"></div>
      </div>
    </section>

    <!-- MỤC 3: QUY TRÌNH PHÁT TRIỂN PHẦN MỀM (SDLC) -->
    <section id="sec-3" class="study-card bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">
            3
          </div>
          <div>
            <h3 class="text-lg font-bold text-slate-900">Quy trình Phát triển phần mềm (SDLC)</h3>
            <p class="text-xs text-slate-500">6 giai đoạn chuẩn mực từ ý tưởng đến sản phẩm hoàn chỉnh</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-3')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <!-- Bước 1 -->
        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 space-y-2">
          <div class="flex items-center gap-2 text-emerald-700 font-bold text-xs uppercase">
            <span class="w-5 h-5 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center text-[10px]">1</span>
            <span>Khảo sát & Phân tích</span>
          </div>
          <p class="text-xs text-slate-600">Tìm hiểu nhu cầu của người dùng, xác định bài toán thực tế và viết tài liệu đặc tả yêu cầu phần mềm (Software Requirement Specification - SRS).</p>
        </div>

        <!-- Bước 2 -->
        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 space-y-2">
          <div class="flex items-center gap-2 text-emerald-700 font-bold text-xs uppercase">
            <span class="w-5 h-5 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center text-[10px]">2</span>
            <span>Thiết kế hệ thống</span>
          </div>
          <p class="text-xs text-slate-600">Thiết kế kiến trúc tổng thể, mô hình cơ sở dữ liệu (Database), thiết kế giao diện màn hình (UI/UX) và các thuật toán xử lý dữ liệu.</p>
        </div>

        <!-- Bước 3 -->
        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 space-y-2">
          <div class="flex items-center gap-2 text-emerald-700 font-bold text-xs uppercase">
            <span class="w-5 h-5 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center text-[10px]">3</span>
            <span>Lập trình (Coding)</span>
          </div>
          <p class="text-xs text-slate-600">Các lập trình viên sử dụng ngôn ngữ lập trình (Python, C++, Java, JS) để chuyển bản thiết kế thành các đoạn mã lệnh chạy được trên máy tính.</p>
        </div>

        <!-- Bước 4 -->
        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 space-y-2">
          <div class="flex items-center gap-2 text-emerald-700 font-bold text-xs uppercase">
            <span class="w-5 h-5 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center text-[10px]">4</span>
            <span>Kiểm thử (Testing)</span>
          </div>
          <p class="text-xs text-slate-600">Thực thi các bộ dữ liệu test case, kiểm tra tính năng, hiệu năng và an ninh bảo mật để phát hiện lỗi (bugs) trước khi phát hành.</p>
        </div>

        <!-- Bước 5 -->
        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 space-y-2">
          <div class="flex items-center gap-2 text-emerald-700 font-bold text-xs uppercase">
            <span class="w-5 h-5 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center text-[10px]">5</span>
            <span>Chuyển giao (Deploy)</span>
          </div>
          <p class="text-xs text-slate-600">Cài đặt phần mềm lên hệ thống máy chủ, đám mây (Cloud) hoặc kho ứng dụng để khách hàng và người dùng bắt đầu khai thác vận hành.</p>
        </div>

        <!-- Bước 6 -->
        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200 space-y-2">
          <div class="flex items-center gap-2 text-emerald-700 font-bold text-xs uppercase">
            <span class="w-5 h-5 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center text-[10px]">6</span>
            <span>Bảo trì & Nâng cấp</span>
          </div>
          <p class="text-xs text-slate-600">Theo dõi hoạt động, khắc phục lỗi phát sinh trong thực tế, cập nhật bản vá bảo mật và bổ sung các tính năng mới theo yêu cầu thời đại.</p>
        </div>
      </div>
    </section>

    <!-- MỤC 4: CAREER EXPLORER: CÁC VỊ TRÍ CHUYÊN MÔN -->
    <section id="sec-4" class="study-card bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">
            4
          </div>
          <div>
            <h3 class="text-lg font-bold text-slate-900">Khám phá vị trí việc làm: Bạn phù hợp với vai trò nào?</h3>
            <p class="text-xs text-slate-500">Đặc tả nhiệm vụ và tố chất của từng chuyên gia trong đội ngũ dự án</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-4')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <!-- Interactive Role Tabs -->
      <div class="border border-slate-200 rounded-2xl overflow-hidden bg-white">
        <div class="flex overflow-x-auto border-b border-slate-200 bg-slate-50 p-2 gap-2">
          <button onclick="selectRoleTab('dev')" id="tab-btn-dev" class="px-3.5 py-1.5 rounded-xl font-bold text-xs bg-emerald-600 text-white transition">
            1. Lập trình viên (Developer)
          </button>
          <button onclick="selectRoleTab('tester')" id="tab-btn-tester" class="px-3.5 py-1.5 rounded-xl font-bold text-xs text-slate-600 hover:bg-slate-200 transition">
            2. Kỹ sư kiểm thử (QA/QC)
          </button>
          <button onclick="selectRoleTab('ba')" id="tab-btn-ba" class="px-3.5 py-1.5 rounded-xl font-bold text-xs text-slate-600 hover:bg-slate-200 transition">
            3. Phân tích nghiệp vụ (BA)
          </button>
          <button onclick="selectRoleTab('pm')" id="tab-btn-pm" class="px-3.5 py-1.5 rounded-xl font-bold text-xs text-slate-600 hover:bg-slate-200 transition">
            4. Quản lý dự án (PM)
          </button>
        </div>

        <div id="role-content" class="p-6 space-y-3">
          <div class="flex items-center justify-between">
            <h4 id="role-title" class="text-base font-bold text-slate-900">Lập trình viên (Software Developer / Coder)</h4>
            <span id="role-tag" class="px-2.5 py-0.5 rounded-full bg-emerald-100 text-emerald-800 text-[10px] font-bold">Xây dựng mã nguồn</span>
          </div>
          <p id="role-desc" class="text-xs text-slate-600 leading-relaxed">
            Người trực tiếp hiện thực hóa ý tưởng thiết kế thành các đoạn mã lệnh chạy được. Đòi hỏi tính kỷ luật cao, tỉ mỉ, thành thạo một hoặc nhiều ngôn ngữ lập trình, nắm vững cấu trúc dữ liệu và giải thuật.
          </p>
          <div class="p-3 bg-slate-50 rounded-xl border border-slate-200 grid grid-cols-2 gap-3 text-xs">
            <div><strong>Tố chất then chốt:</strong> <span id="role-trait" class="text-emerald-700 font-semibold">Tỉ mỉ, tư duy thuật toán, cẩn thận</span></div>
            <div><strong>Công việc hàng ngày:</strong> <span id="role-daily" class="text-slate-700">Viết code, tối ưu giải thuật, gỡ lỗi (debug)</span></div>
          </div>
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
            <h3 class="text-lg font-bold text-slate-900">Tương tác: Ghép nối Vai trò với Trách nhiệm</h3>
            <p class="text-xs text-slate-500">Nối vị trí nhân sự với nhiệm vụ cốt lõi trong dự án phần mềm</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-5')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="space-y-4">
        <p class="text-xs text-slate-600">Chọn 1 ô ở <strong>Cột Vị trí việc làm</strong> rồi chọn 1 ô ở <strong>Cột Trách nhiệm chính</strong> để ghép cặp:</p>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <!-- Cột Trái -->
          <div class="space-y-2">
            <h4 class="text-xs font-bold text-emerald-800 uppercase tracking-wider">Cột A: Vị trí việc làm</h4>
            <div id="match-req-1" onclick="selectMatch('req', 1)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs cursor-pointer transition">
              1. Lập trình viên (Developer)
            </div>
            <div id="match-req-2" onclick="selectMatch('req', 2)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs cursor-pointer transition">
              2. Kỹ sư kiểm thử (QA/QC Tester)
            </div>
            <div id="match-req-3" onclick="selectMatch('req', 3)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs cursor-pointer transition">
              3. Chuyên viên phân tích nghiệp vụ (BA)
            </div>
            <div id="match-req-4" onclick="selectMatch('req', 4)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs cursor-pointer transition">
              4. Quản lý dự án (Project Manager)
            </div>
          </div>

          <!-- Cột Phải -->
          <div class="space-y-2">
            <h4 class="text-xs font-bold text-emerald-800 uppercase tracking-wider">Cột B: Trách nhiệm chính</h4>
            <div id="match-code-3" onclick="selectMatch('code', 3)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs font-bold text-slate-800 cursor-pointer transition">
              Khảo sát nhu cầu khách hàng và lập tài liệu đặc tả yêu cầu
            </div>
            <div id="match-code-1" onclick="selectMatch('code', 1)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs font-bold text-slate-800 cursor-pointer transition">
              Viết code, cài đặt thuật toán và hiện thực hóa tính năng
            </div>
            <div id="match-code-4" onclick="selectMatch('code', 4)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs font-bold text-slate-800 cursor-pointer transition">
              Điều phối tiến độ, ngân sách, nhân lực và dẫn dắt toàn bộ dự án
            </div>
            <div id="match-code-2" onclick="selectMatch('code', 2)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs font-bold text-slate-800 cursor-pointer transition">
              Thiết kế test case, phát hiện lỗi và đảm bảo chất lượng phần mềm
            </div>
          </div>
        </div>
        <div id="match-status" class="hidden text-xs p-3 rounded-xl font-medium"></div>
      </div>
    </section>

    <!-- MỤC 6: ĐIỀN KHUYẾT THÔNG TIN HƯỚNG NGHIỆP -->
    <section id="sec-6" class="study-card bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">
            6
          </div>
          <div>
            <h3 class="text-lg font-bold text-slate-900">Thử thách: Khám phá Khối thi & Trụ cột tri thức</h3>
            <p class="text-xs text-slate-500">Hoàn thiện các thông tin định hướng ngành Kỹ thuật phần mềm (SBT 34.1, 34.2)</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-6')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="p-5 rounded-2xl bg-slate-900 text-slate-200 space-y-4 text-xs font-mono">
        <p class="text-slate-400"># Điền từ thích hợp vào các ô trống dưới đây:</p>
        
        <div class="space-y-3 leading-loose">
          <div>
            1. Tổ hợp xét tuyển đại học gồm 3 môn Toán, Vật lí, Tiếng Anh có mã khối là 
            <input type="text" id="blank-1" class="w-16 px-2 py-0.5 bg-slate-800 border border-slate-700 rounded text-emerald-400 text-center font-bold" placeholder="mã khối">.
          </div>
          <div class="pt-2 border-t border-slate-800">
            2. Tổ hợp xét tuyển đại học gồm 3 môn Toán, Ngữ văn, Tiếng Anh có mã khối là 
            <input type="text" id="blank-2" class="w-16 px-2 py-0.5 bg-slate-800 border border-slate-700 rounded text-emerald-400 text-center font-bold" placeholder="mã khối">.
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
            <h3 class="text-lg font-bold text-slate-900">Luyện tập trắc nghiệm: Đánh giá hiểu biết nghề nghiệp</h3>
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
          Câu 1 (SBT 34.1): Kiến thức môn học nào ở bậc phổ thông giúp rèn luyện tư duy logic chặt chẽ, tối ưu hóa và là cơ sở toán học cho các thuật toán phần mềm?
        </p>
        <div class="space-y-2 text-xs">
          <label class="flex items-center gap-2.5 p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer transition">
            <input type="radio" name="q1" value="A" class="text-emerald-600">
            <span>A. Môn Toán học.</span>
          </label>
          <label class="flex items-center gap-2.5 p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer transition">
            <input type="radio" name="q1" value="B" class="text-emerald-600">
            <span>B. Môn Lịch sử.</span>
          </label>
          <label class="flex items-center gap-2.5 p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer transition">
            <input type="radio" name="q1" value="C" class="text-emerald-600">
            <span>C. Môn Hóa học.</span>
          </label>
          <label class="flex items-center gap-2.5 p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer transition">
            <input type="radio" name="q1" value="D" class="text-emerald-600">
            <span>D. Môn Địa lí.</span>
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
          Câu 2: Xét các nhận định sau về nghề phát triển phần mềm:
        </p>
        <div class="space-y-3 text-xs">
          <div class="p-3 bg-white rounded-xl border border-slate-200 flex items-center justify-between">
            <span class="max-w-md">a) Nghề phát triển phần mềm chỉ bao gồm một công đoạn duy nhất là ngồi gõ code lập trình.</span>
            <div class="flex gap-2">
              <button onclick="setTfAnswer(this, false, true)" class="px-3 py-1 rounded border border-slate-200 hover:bg-emerald-50 text-slate-700 text-xs font-semibold">Đúng</button>
              <button onclick="setTfAnswer(this, false, false)" class="px-3 py-1 rounded border border-slate-200 hover:bg-rose-50 text-slate-700 text-xs font-semibold">Sai</button>
            </div>
          </div>
          <div class="p-3 bg-white rounded-xl border border-slate-200 flex items-center justify-between">
            <span class="max-w-md">b) Kỹ năng đọc hiểu Tiếng Anh chuyên ngành là năng lực cực kỳ cần thiết đối với một kỹ sư phần mềm.</span>
            <div class="flex gap-2">
              <button onclick="setTfAnswer(this, true, true)" class="px-3 py-1 rounded border border-slate-200 hover:bg-emerald-50 text-slate-700 text-xs font-semibold">Đúng</button>
              <button onclick="setTfAnswer(this, true, false)" class="px-3 py-1 rounded border border-slate-200 hover:bg-rose-50 text-slate-700 text-xs font-semibold">Sai</button>
            </div>
          </div>
          <div class="p-3 bg-white rounded-xl border border-slate-200 flex items-center justify-between">
            <span class="max-w-md">c) FPT Software và Viettel Solutions là các doanh nghiệp công nghệ thông tin quy mô lớn hàng đầu tại Việt Nam.</span>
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
          Câu 3: Quy trình phát triển phần mềm (SDLC) tiêu chuẩn được chia thành bao nhiêu công đoạn chính (từ khảo sát đến bảo trì)?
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
            <p class="text-xs text-slate-500">Toàn bộ 4 bài tập SBT Bài 34 (Trang 69 & 147-148) kèm gợi ý và hướng dẫn chi tiết</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-8')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="space-y-4">

        <!-- SBT 34.1 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">34.1</span>
              <span class="font-bold text-sm text-slate-900">Các kiến thức phổ thông có ích nhất đối với nghề phần mềm</span>
            </div>
            <button onclick="toggleSbtAnswer(1)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn trả lời
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Theo em, những kiến thức nào ở bậc học phổ thông có ích nhất nếu sau này em muốn làm việc trong lĩnh vực phát triển phần mềm?</p>
            <div id="sbt-ans-1" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Đáp án chuẩn từ tác giả SBT (Trang 147):</span>
              <ul class="text-slate-600 list-disc list-inside space-y-1">
                <li><strong>Môn Tin học:</strong> Cung cấp các kiến thức cơ bản về máy tính, công nghệ thông tin, hiểu biết cơ bản về lập trình, thuật toán và cấu trúc dữ liệu. Đây là nền tảng ban đầu trực tiếp cho việc theo học phát triển phần mềm.</li>
                <li><strong>Môn Toán học:</strong> Giúp học sinh hiểu rõ và vận dụng toán để giải quyết vấn đề, rèn luyện tư duy logic sắc bén.</li>
                <li><strong>Môn Tiếng Anh:</strong> Đặc biệt là khả năng đọc hiểu, bởi hầu hết các tài liệu công nghệ quan trọng và diễn đàn toàn cầu đều được viết bằng tiếng Anh.</li>
                <li><strong>Các môn học khác:</strong> Giúp người làm phần mềm hiểu rộng về các lĩnh vực đời sống (y tế, giáo dục, tài chính) để xây dựng ứng dụng sát thực tế.</li>
              </ul>
            </div>
          </div>
        </div>

        <!-- SBT 34.2 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">34.2</span>
              <span class="font-bold text-sm text-slate-900">Các khối thi tuyển sinh vào ngành Kỹ thuật phần mềm</span>
            </div>
            <button onclick="toggleSbtAnswer(2)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn trả lời
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Em hãy tìm hiểu thông tin về các khối thi để theo học ngành phát triển phần mềm (Kỹ thuật phần mềm - Software Engineering).</p>
            <div id="sbt-ans-2" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Đáp án chuẩn từ tác giả SBT (Trang 147):</span>
              <p class="text-slate-600">Chuyên ngành phát triển phần mềm đòi hỏi kiến thức Toán tốt và ngoại ngữ. Các khối thi tuyển sinh chủ yếu gồm:</p>
              <ul class="text-slate-600 list-disc list-inside space-y-1">
                <li><strong>Khối A00:</strong> Toán, Vật lí, Hóa học.</li>
                <li><strong>Khối A01:</strong> Toán, Vật lí, Tiếng Anh.</li>
                <li><strong>Khối D01:</strong> Toán, Ngữ văn, Tiếng Anh.</li>
                <li><strong>Khối D07:</strong> Toán, Hóa học, Tiếng Anh.</li>
              </ul>
            </div>
          </div>
        </div>

        <!-- SBT 34.3 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">34.3</span>
              <span class="font-bold text-sm text-slate-900">Top 10 công ty phần mềm lớn nhất tại Việt Nam</span>
            </div>
            <button onclick="toggleSbtAnswer(3)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn trả lời
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Em hãy tìm hiểu danh sách 10 công ty phần mềm lớn nhất ở Việt Nam.</p>
            <div id="sbt-ans-3" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Đáp án chuẩn từ tác giả SBT (Trang 147-148):</span>
              <ol class="text-slate-600 list-decimal list-inside space-y-1">
                <li><strong>Viettel Solutions (Tập đoàn Viettel):</strong> Giải pháp chính phủ số, y tế và thành phố thông minh.</li>
                <li><strong>FPT Software:</strong> Công ty xuất khẩu phần mềm quy mô toàn cầu lớn nhất Việt Nam.</li>
                <li><strong>VNPT-IT (Tập đoàn VNPT):</strong> Hệ sinh thái giải pháp số và hạ tầng dữ liệu quốc gia.</li>
                <li><strong>VNG Corporation:</strong> Doanh nghiệp công nghệ hàng đầu về game, nền tảng Zalo và dịch vụ số.</li>
                <li><strong>Công ty Cổ phần MISA:</strong> Phần mềm kế toán và quản trị doanh nghiệp phổ biến nhất.</li>
                <li><strong>VNPAY:</strong> Kỳ lân fintech cung cấp giải pháp thanh toán điện tử và ngân hàng số.</li>
                <li><strong>CMC Global / CMC Telecom:</strong> Dịch vụ gia công phần mềm và hạ tầng đám mây quốc tế.</li>
                <li><strong>TMA Solutions:</strong> Doanh nghiệp gia công phần mềm lớn với hơn 4.000 kỹ sư tại TP.HCM.</li>
                <li><strong>KMS Technology:</strong> Chuyên phát triển và kiểm thử phần mềm cho thị trường quốc tế.</li>
                <li><strong>NashTech Vietnam:</strong> Tư vấn giải pháp công nghệ và dịch vụ phần mềm đa quốc gia.</li>
              </ol>
            </div>
          </div>
        </div>

        <!-- SBT 34.4 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">34.4</span>
              <span class="font-bold text-sm text-slate-900">Các trường đại học tiêu biểu đào tạo ngành Kỹ thuật phần mềm</span>
            </div>
            <button onclick="toggleSbtAnswer(4)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn trả lời
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Em hãy tìm hiểu về một số trường đại học tiêu biểu có đào tạo nghề phát triển phần mềm.</p>
            <div id="sbt-ans-4" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Đáp án chuẩn từ tác giả SBT (Trang 147):</span>
              <ul class="text-slate-600 list-disc list-inside space-y-1">
                <li><strong>Trường ĐH Công nghệ (UET) - ĐHQGHN:</strong> Cơ sở nghiên cứu và đào tạo công nghệ chất lượng cao.</li>
                <li><strong>Trường ĐH Công nghệ Thông tin (UIT) & ĐH Bách khoa - ĐHQG TP.HCM.</strong></li>
                <li><strong>Đại học Bách khoa Hà Nội:</strong> Trung tâm đào tạo kỹ thuật công nghệ hàng đầu Việt Nam.</li>
                <li><strong>Trường ĐH Bách khoa - ĐH Đà Nẵng:</strong> Cơ sở đào tạo kỹ sư công nghệ trọng điểm miền Trung.</li>
                <li><strong>Học viện Kỹ thuật Quân sự & Học viện Công nghệ Bưu chính Viễn thông (PTIT).</strong></li>
                <li><strong>Trường Đại học FPT:</strong> Đào tạo gắn liền với thực tiễn doanh nghiệp và 100% tiếng Anh.</li>
                <li><strong>Đại học Cần Thơ, ĐH Sư phạm Kỹ thuật TP.HCM, ĐH Công nghiệp Hà Nội.</strong></li>
              </ul>
            </div>
          </div>
        </div>

      </div>
    </section>

    <!-- LESSON NAVIGATION -->
    <div class="flex items-center justify-between pt-6 border-t border-slate-200">
      <a href="bai-33-nghe-thiet-ke-do-hoa-may-tinh.html" class="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-xs font-semibold text-slate-700 transition">
        <i class="ph-bold ph-arrow-left"></i>
        <span>Bài 33: Thiết kế đồ hoạ</span>
      </a>
      <a href="../../index.html" class="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-xs font-semibold text-white shadow-md shadow-emerald-600/20 transition">
        <span>Hoàn thành Khóa học • Về Trang chủ</span>
        <i class="ph-bold ph-check-circle"></i>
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
        fb.innerHTML = '<strong>Chính xác!</strong> Tiếng Anh là ngôn ngữ chung của ngành công nghệ thế giới. Mọi tài liệu chuyên sâu, thư viện và mã nguồn chuẩn đều được viết bằng tiếng Anh.';
        markSectionComplete('sec-2');
      } else {
        fb.classList.add('bg-rose-100', 'text-rose-800');
        fb.innerHTML = '<strong>Chưa chính xác!</strong> Hãy cân nhắc môn học giúp em tra cứu tài liệu quốc tế và học các công nghệ mới nhất.';
      }
    }

    // Role Explorer Data
    const roleData = {
      dev: {
        title: 'Lập trình viên (Software Developer / Coder)',
        tag: 'Xây dựng mã nguồn',
        desc: 'Người trực tiếp hiện thực hóa ý tưởng thiết kế thành các đoạn mã lệnh chạy được. Đòi hỏi tính kỷ luật cao, tỉ mỉ, thành thạo một hoặc nhiều ngôn ngữ lập trình, nắm vững cấu trúc dữ liệu và giải thuật.',
        trait: 'Tỉ mỉ, tư duy thuật toán, cẩn thận',
        daily: 'Viết code, tối ưu giải thuật, gỡ lỗi (debug)'
      },
      tester: {
        title: 'Kỹ sư kiểm thử phần mềm (QA / QC Tester)',
        tag: 'Đảm bảo chất lượng',
        desc: 'Người đóng vai trò "người dùng khó tính nhất", thiết kế các kịch bản kiểm thử (test cases) tinh vi nhằm tìm ra mọi lỗi tiềm ẩn, lỗ hổng bảo mật và sự cố giật lag trước khi bàn giao cho khách hàng.',
        trait: 'Tư duy phản biện, kiên trì, quan sát chi tiết',
        daily: 'Thiết kế test case, kiểm thử tự động, lập báo cáo lỗi (bug report)'
      },
      ba: {
        title: 'Chuyên viên phân tích nghiệp vụ (Business Analyst - BA)',
        tag: 'Cầu nối giải pháp',
        desc: 'Cầu nối giao tiếp giữa khách hàng (doanh nghiệp) và đội ngũ kỹ thuật. Lắng nghe nhu cầu thực tế của người dùng, phân tích quy trình và chuyển dịch thành tài liệu đặc tả chức năng phần mềm cho lập trình viên.',
        trait: 'Kỹ năng giao tiếp, thấu cảm, tư duy phân tích',
        daily: 'Phỏng vấn khách hàng, vẽ sơ đồ luồng quy trình, viết tài liệu SRS'
      },
      pm: {
        title: 'Quản trị dự án phần mềm (Project Manager - PM)',
        tag: 'Lãnh đạo & Điều phối',
        desc: 'Người chịu trách nhiệm cao nhất về sự thành bại của dự án. Lập kế hoạch phân bổ nhân sự, theo dõi tiến độ từng tuần, kiểm soát ngân sách chi phí và giải quyết các xung đột phát sinh trong nhóm.',
        trait: 'Kỹ năng lãnh đạo, quản lý thời gian, giải quyết khủng hoảng',
        daily: 'Họp điều phối (Daily Scrum), theo dõi tiến độ, báo cáo ban giám đốc'
      }
    };

    function selectRoleTab(id) {
      document.querySelectorAll('[id^="tab-btn-"]').forEach(btn => {
        btn.classList.remove('bg-emerald-600', 'text-white');
        btn.classList.add('text-slate-600', 'hover:bg-slate-200');
      });
      const activeBtn = document.getElementById(`tab-btn-${id}`);
      activeBtn.classList.remove('text-slate-600', 'hover:bg-slate-200');
      activeBtn.classList.add('bg-emerald-600', 'text-white');

      const data = roleData[id];
      document.getElementById('role-title').innerText = data.title;
      document.getElementById('role-tag').innerText = data.tag;
      document.getElementById('role-desc').innerText = data.desc;
      document.getElementById('role-trait').innerText = data.trait;
      document.getElementById('role-daily').innerText = data.daily;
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
          status.innerHTML = `<strong>Chính xác!</strong> Đã ghép đúng vị trí số ${selectedReq}.`;
          document.getElementById(`match-req-${selectedReq}`).classList.add('opacity-40', 'pointer-events-none');
          document.getElementById(`match-code-${selectedCode}`).classList.add('opacity-40', 'pointer-events-none');
          correctMatches++;
          if (correctMatches === 4) {
            status.innerHTML = `<strong>Xuất sắc!</strong> Bạn đã nắm vững toàn bộ các vai trò trong đội ngũ phát triển phần mềm!`;
            markSectionComplete('sec-5');
          }
        } else {
          status.classList.add('bg-rose-100', 'text-rose-800');
          status.innerHTML = `<strong>Chưa đúng!</strong> Vui lòng chọn lại nhiệm vụ phù hợp hơn.`;
        }
        selectedReq = null;
        selectedCode = null;
      }
    }

    // Blanks Quiz
    function checkBlanks() {
      const b1 = document.getElementById('blank-1').value.trim().toUpperCase();
      const b2 = document.getElementById('blank-2').value.trim().toUpperCase();
      const res = document.getElementById('blanks-result');

      const isB1 = (b1 === 'A01');
      const isB2 = (b2 === 'D01');

      if (isB1 && isB2) {
        res.innerHTML = '<span class="text-emerald-400">Chính xác 100%! (Khối A01: Toán-Lý-Anh; Khối D01: Toán-Văn-Anh)</span>';
        markSectionComplete('sec-6');
      } else {
        res.innerHTML = '<span class="text-rose-400">Chưa chính xác! Gợi ý: mã khối gồm chữ cái A/D kèm số 01.</span>';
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
      if (selected.value === 'A') {
        fb.innerHTML = '<span class="text-emerald-600 font-bold">Chính xác! Môn Toán học là nền tảng cốt lõi rèn luyện tư duy logic và tối ưu thuật toán.</span>';
        markSectionComplete('sec-7');
      } else {
        fb.innerHTML = '<span class="text-rose-600 font-bold">Chưa đúng! Hãy nhớ lại vai trò của Toán học trong khoa học máy tính.</span>';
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
      if (val === '6') {
        fb.innerHTML = '<span class="text-emerald-600 font-bold">Chính xác! 6 công đoạn: Khảo sát -> Phân tích -> Thiết kế -> Lập trình -> Kiểm thử -> Bảo trì.</span>';
        markSectionComplete('sec-7');
      } else {
        fb.innerHTML = '<span class="text-rose-600 font-bold">Chưa đúng! Gợi ý: Đếm lại 6 bước trong chu trình SDLC ở Mục 3.</span>';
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
    output_path = os.path.join(output_dir, "bai-34-nghe-phat-trien-phan-mem.html")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Da tao thanh cong file HTML tai: {output_path}")

if __name__ == "__main__":
    generate_html()
