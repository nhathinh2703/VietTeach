# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 3: Thực hành: Đánh giá chất lượng thông tin trong giải quyết vấn đề (Tin học 9 KNTT)
Bao gồm đầy đủ 8 mục sư phạm theo quy chuẩn VietTeach:
1. Yêu cầu cần đạt chuẩn GDPT 2018
2. Khởi động tương tác (Tình huống chọn trường và hướng phát triển sau THCS)
3. Khám phá kiến thức cốt lõi & Quy trình 4 bước thực hành (Mục đích, 5 yêu cầu, Google vs AI Chatbot, Nguồn .edu.vn, 4 tiêu chí)
4. Sandbox tương tác:
   - Lab 1: Interactive High School Admission & Information Quality Evaluator (Bảng chấm điểm 4 tiêu chí tự động xếp hạng NV1, NV2, NV3)
   - Lab 2: AI Prompting & Domain Trustworthiness Validator Sandbox (Mô phỏng đặt câu hỏi cho AI và kiểm tra độ tin cậy tên miền .edu.vn vs Mạng xã hội)
5. Hoạt động luyện tập tương tác: Bộ chọn tổ hợp môn học THPT GDPT 2018 (Phân tích khối thi & ngành nghề)
6. Vận dụng thực tế: Thiết kế slide thuyết trình báo cáo chọn trường chuẩn sư phạm
7. Đánh giá trắc nghiệm 3 định dạng chuẩn GDPT 2018 có chấm điểm tức thì
8. Hướng dẫn giải chi tiết toàn bộ bài tập SGK và SGV với nút toggle ẩn/hiện đáp án tác giả (sbt3_1 đến sbt3_6)
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

def generate_lop09_bai03_html():
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-09")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "bai-03-thuc-hanh-danh-gia-chat-luong-thong-tin.html")

    html_content = '''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Môn Tin học 9 - Bài 3: Thực hành: Đánh giá chất lượng thông tin trong giải quyết vấn đề | VietTeach</title>
  <!-- Tailwind CSS CDN -->
  <script src="https://cdn.tailwindcss.com"></script>
  <!-- Phosphor Icons CDN -->
  <script src="https://unpkg.com/@phosphor-icons/web"></script>
  <!-- Google Fonts Inter & Fira Code -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;500;600&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <style>
    body { font-family: 'Inter', sans-serif; }
    code, pre, .terminal-font { font-family: 'Fira Code', monospace; }
    .study-card { transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1); }
    .study-card:hover { transform: translateY(-2px); }
    .tab-active { background-color: #0f766e !important; color: #ffffff !important; }
    .match-selected {
      border-color: #0d9488 !important;
      background-color: #ccfbf1 !important;
      color: #0f766e !important;
      box-shadow: 0 2px 8px rgba(13, 148, 136, 0.2);
    }
    .match-paired {
      border-color: #0d9488 !important;
      background-color: #0f766e !important;
      color: #ffffff !important;
      cursor: default !important;
      opacity: 0.9;
    }
    .blank-input {
      border-bottom: 2px solid #0d9488;
      background-color: #f0fdfa;
      padding: 2px 8px;
      font-weight: 700;
      color: #0f766e;
      border-radius: 4px;
      outline: none;
      text-align: center;
      min-width: 120px;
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
<body class="bg-slate-50 text-slate-800 antialiased min-h-screen flex flex-col">

  <!-- TOP APP BAR -->
  <header class="sticky top-0 z-50 bg-white/95 backdrop-blur border-b border-slate-200">
    <div class="max-w-6xl mx-auto px-4 h-14 flex items-center justify-between">
      <div class="flex items-center gap-3">
        <a href="../../index.html#lop-09" class="p-2 text-slate-500 hover:text-emerald-700 hover:bg-slate-100 rounded-lg transition-colors flex items-center gap-1 text-sm font-medium">
          <i class="ph ph-arrow-left text-lg"></i>
          <span>Danh mục</span>
        </a>
        <div class="h-4 w-px bg-slate-300"></div>
        <span class="px-2 py-0.5 text-xs font-bold uppercase tracking-wider bg-emerald-100 text-emerald-800 rounded">Lớp 9 KNTT</span>
        <h1 class="text-sm md:text-base font-bold text-slate-800 truncate max-w-[200px] md:max-w-md">Bài 3: Thực hành: Đánh giá chất lượng thông tin trong giải quyết vấn đề</h1>
      </div>
      <div class="flex items-center gap-2">
        <button onclick="window.print()" class="p-2 text-slate-500 hover:text-emerald-700 hover:bg-slate-100 rounded-lg transition-colors" title="In tài liệu">
          <i class="ph ph-printer text-lg"></i>
        </button>
        <button onclick="toggleAudioNarration()" id="audioBtn" class="p-2 text-slate-500 hover:text-emerald-700 hover:bg-slate-100 rounded-lg transition-colors flex items-center gap-1 text-sm" title="Nghe đọc bài học">
          <i class="ph ph-speaker-high text-lg"></i>
          <span class="hidden sm:inline text-xs font-medium" id="audioBtnText">Đọc bài</span>
        </button>
        <button onclick="toggleFullScreen()" class="p-2 text-slate-500 hover:text-emerald-700 hover:bg-slate-100 rounded-lg transition-colors" title="Toàn màn hình">
          <i class="ph ph-arrows-out text-lg"></i>
        </button>
      </div>
    </div>
    <!-- Reading Progress Bar -->
    <div class="w-full bg-slate-100 h-1">
      <div id="readProgressBar" class="bg-gradient-to-r from-emerald-600 via-teal-600 to-amber-500 h-1 w-0 transition-all duration-150"></div>
    </div>
  </header>

  <!-- LESSON HERO -->
  <section class="bg-gradient-to-br from-emerald-900 via-teal-900 to-slate-900 text-white py-10 px-4 shadow-inner">
    <div class="max-w-5xl mx-auto space-y-4">
      <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/20 border border-emerald-400/30 text-emerald-300 text-xs font-medium">
        <i class="ph-bold ph-compass"></i>
        <span>Chủ đề 2: Tổ chức lưu trữ, tìm kiếm và trao đổi thông tin • SGK Trang 12 – 14</span>
      </div>
      <h1 class="text-2xl md:text-4xl font-extrabold tracking-tight">
        Bài 3: Thực Hành: Đánh Giá Chất Lượng Thông Tin Trong Giải Quyết Vấn Đề
      </h1>
      <p class="text-emerald-100/90 text-sm md:text-base max-w-3xl leading-relaxed">
        Thực hành quy trình thu thập thông tin đa nguồn (Google, AI Chatbot, Website .edu.vn), áp dụng bộ 4 tiêu chí cốt lõi (Tính mới, Tính chính xác, Tính đầy đủ, Tính sử dụng được) để thẩm định chất lượng thông tin tuyển sinh lớp 10 và đưa ra chiến lược sắp xếp 3 nguyện vọng ưu tiên tối ưu.
      </p>
      <div class="flex flex-wrap items-center gap-3 pt-2 text-xs text-emerald-200">
        <span class="flex items-center gap-1"><i class="ph-bold ph-clock"></i> Thời lượng: 2 tiết (90 phút)</span>
        <span class="flex items-center gap-1"><i class="ph-bold ph-chart-line-up"></i> Mô phỏng: High School Evaluator & AI Prompting Sandbox</span>
        <span class="flex items-center gap-1"><i class="ph-bold ph-check-circle"></i> Chuẩn CV 5512/BGDĐT & GDPT 2018</span>
      </div>
    </div>
  </section>

  <!-- QUICK NAVIGATION BAR -->
  <nav class="sticky top-15 z-40 bg-white/95 backdrop-blur border-b border-slate-200 shadow-sm py-2 px-4">
    <div class="max-w-6xl mx-auto flex items-center gap-2 overflow-x-auto text-xs font-medium no-scrollbar">
      <a href="#sec-yccd" class="px-3 py-1.5 rounded-full bg-slate-100 hover:bg-emerald-50 hover:text-emerald-700 transition shrink-0">1. YCCĐ Chuẩn</a>
      <a href="#sec-khoi-dong" class="px-3 py-1.5 rounded-full bg-slate-100 hover:bg-emerald-50 hover:text-emerald-700 transition shrink-0">2. Khởi động</a>
      <a href="#sec-kham-pha" class="px-3 py-1.5 rounded-full bg-slate-100 hover:bg-emerald-50 hover:text-emerald-700 transition shrink-0">3. Quy trình 4 bước</a>
      <a href="#sec-sandbox" class="px-3 py-1.5 rounded-full bg-emerald-100 text-emerald-800 hover:bg-emerald-200 transition shrink-0 font-bold">4. Sandbox thực hành</a>
      <a href="#sec-luyen-tap" class="px-3 py-1.5 rounded-full bg-slate-100 hover:bg-emerald-50 hover:text-emerald-700 transition shrink-0">5. Luyện tập tổ hợp môn</a>
      <a href="#sec-van-dung" class="px-3 py-1.5 rounded-full bg-slate-100 hover:bg-emerald-50 hover:text-emerald-700 transition shrink-0">6. Vận dụng slide</a>
      <a href="#sec-kiem-tra" class="px-3 py-1.5 rounded-full bg-slate-100 hover:bg-emerald-50 hover:text-emerald-700 transition shrink-0">7. Kiểm tra 3 dạng</a>
      <a href="#sec-sbt" class="px-3 py-1.5 rounded-full bg-amber-100 text-amber-900 hover:bg-amber-200 transition shrink-0 font-bold">8. Toàn bộ đáp án SGK/SGV</a>
    </div>
  </nav>

  <!-- MAIN CONTENT CONTAINER -->
  <main class="max-w-5xl mx-auto px-4 py-8 space-y-12 flex-1">

    <!-- 1. YÊU CẦU CẦN ĐẠT -->
    <section id="sec-yccd" class="study-card bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-3">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">
          <i class="ph-bold ph-target"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-800">1. Mục tiêu bài dạy (Yêu cầu cần đạt chuẩn GDPT 2018)</h2>
          <p class="text-xs text-slate-500">Phát triển phẩm chất - năng lực học sinh qua hoạt động thực hành chọn trường</p>
        </div>
      </div>
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-emerald-50/70 border border-emerald-200 space-y-2">
          <h3 class="font-bold text-emerald-900 flex items-center gap-1.5">
            <i class="ph-bold ph-book-open-text text-base"></i> Về kiến thức
          </h3>
          <ul class="space-y-1.5 text-slate-700 list-disc list-inside">
            <li>Tìm kiếm được thông tin trên Internet theo mục đích và 5 yêu cầu then chốt.</li>
            <li>Đánh giá thành thạo chất lượng thông tin theo 4 tiêu chí cốt lõi (Tính mới, Chính xác, Đầy đủ, Sử dụng được).</li>
            <li>Biết kết hợp máy tìm kiếm Google, AI Chatbot và thẩm định nguồn chính thống .edu.vn.</li>
          </ul>
        </div>
        <div class="p-4 rounded-xl bg-teal-50/70 border border-teal-200 space-y-2">
          <h3 class="font-bold text-teal-900 flex items-center gap-1.5">
            <i class="ph-bold ph-lightning text-base"></i> Về năng lực
          </h3>
          <ul class="space-y-1.5 text-slate-700 list-disc list-inside">
            <li><strong>NLc (Giải quyết vấn đề):</strong> Biết thu thập dữ liệu đa nguồn và đưa ra quyết định chọn trường khả thi.</li>
            <li><strong>NLb (Ứng xử số):</strong> Sàng lọc được tin rác, tin câu like giật gân, quảng cáo thương mại không kiểm chứng.</li>
            <li><strong>Tự chủ & Hợp tác:</strong> Phản biện nhóm và xác định hướng đi tương lai.</li>
          </ul>
        </div>
        <div class="p-4 rounded-xl bg-amber-50/70 border border-amber-200 space-y-2">
          <h3 class="font-bold text-amber-900 flex items-center gap-1.5">
            <i class="ph-bold ph-heart text-base"></i> Về phẩm chất
          </h3>
          <ul class="space-y-1.5 text-slate-700 list-disc list-inside">
            <li><strong>Chăm chỉ:</strong> Kiên trì đối chiếu chéo nhiều nguồn độc lập trước khi tin tưởng.</li>
            <li><strong>Trách nhiệm:</strong> Có trách nhiệm với quyết định học tập của bản thân và chia sẻ thông tin đã kiểm chứng cho bạn bè.</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- 2. KHỞI ĐỘNG TƯƠNG TÁC -->
    <section id="sec-khoi-dong" class="study-card bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-3">
        <div class="w-10 h-10 rounded-xl bg-teal-100 text-teal-700 flex items-center justify-center text-xl font-bold">
          <i class="ph-bold ph-rocket-launch"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-800">2. Hoạt động Khởi động: Tình huống chọn trường sau tốt nghiệp THCS</h2>
          <p class="text-xs text-slate-500">SGK Trang 12 • Kích hoạt tư duy phản biện và nhu cầu tìm kiếm thông tin chất lượng</p>
        </div>
      </div>

      <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-sm">
        <div class="flex items-start gap-3">
          <div class="w-9 h-9 rounded-full bg-emerald-600 text-white flex items-center justify-center font-bold text-sm shrink-0">
            TH
          </div>
          <div class="space-y-1">
            <span class="font-bold text-slate-800">Tình huống thực tế (SGK Trang 12):</span>
            <p class="text-slate-700 leading-relaxed">
              Để chuẩn bị cho việc tiếp tục học tập sau khi kết thúc cấp THCS, em cần tìm hiểu thông tin để giải quyết vấn đề <strong>lựa chọn môi trường học tập và xu hướng nghề nghiệp trong tương lai</strong>, phù hợp với năng lực và nguyện vọng của em.
            </p>
          </div>
        </div>

        <div class="p-3 bg-amber-50 rounded-lg border border-amber-200 text-amber-900 text-xs md:text-sm font-medium">
          ❓ <strong>Câu hỏi kích hoạt:</strong> Theo em, làm thế nào để tìm kiếm được thông tin giúp giải quyết vấn đề chọn trường và đánh giá được chất lượng thông tin mà em đã tìm được?
        </div>

        <!-- Interactive Warmup Quiz -->
        <div class="pt-2 space-y-2">
          <p class="text-xs font-semibold text-slate-600">Thử thách khởi động nhanh (Chọn phương án đúng nhất):</p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            <button onclick="checkWarmupAnswer(1)" id="btn-warm-1" class="p-3 rounded-lg border border-slate-200 text-left hover:border-emerald-500 hover:bg-emerald-50/50 transition">
              A. Chỉ cần xem video review trường học trên TikTok vì có nhiều hình ảnh đẹp và triệu lượt xem.
            </button>
            <button onclick="checkWarmupAnswer(2)" id="btn-warm-2" class="p-3 rounded-lg border border-slate-200 text-left hover:border-emerald-500 hover:bg-emerald-50/50 transition">
              B. Đăng kí theo số đông bạn bè trong lớp mà không cần tra cứu điểm chuẩn hay học phí.
            </button>
            <button onclick="checkWarmupAnswer(3)" id="btn-warm-3" class="p-3 rounded-lg border border-slate-200 text-left hover:border-emerald-500 hover:bg-emerald-50/50 transition font-semibold text-emerald-900">
              C. Xác định mục đích, tìm kiếm từ các nguồn chính thống (.edu.vn), dùng 4 tiêu chí để đánh giá và ra quyết định.
            </button>
            <button onclick="checkWarmupAnswer(4)" id="btn-warm-4" class="p-3 rounded-lg border border-slate-200 text-left hover:border-emerald-500 hover:bg-emerald-50/50 transition">
              D. Bỏ qua việc tìm kiếm trên mạng, chỉ dựa hoàn toàn vào lời khuyên từ 1 bài báo năm 2010.
            </button>
          </div>
          <div id="warmup-feedback" class="hidden p-3 rounded-lg text-xs leading-relaxed"></div>
        </div>
      </div>
    </section>

    <!-- 3. KHÁM PHÁ KIẾN THỨC & QUY TRÌNH 4 BƯỚC -->
    <section id="sec-kham-pha" class="study-card bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-3">
        <div class="w-10 h-10 rounded-xl bg-blue-100 text-blue-700 flex items-center justify-center text-xl font-bold">
          <i class="ph-bold ph-tree-structure"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-800">3. Quy trình 4 bước thực hành đánh giá chất lượng thông tin</h2>
          <p class="text-xs text-slate-500">Chuẩn hóa phương pháp khoa học từ thu thập dữ liệu đến ra quyết định tối ưu</p>
        </div>
      </div>

      <!-- Navigation Tabs -->
      <div class="flex items-center gap-2 border-b border-slate-200 pb-2 overflow-x-auto text-xs font-semibold">
        <button onclick="switchKhamPhaTab(1)" id="kp-tab-1" class="px-3 py-2 rounded-lg tab-active transition">Bước 1: Mục đích & 5 Yêu cầu</button>
        <button onclick="switchKhamPhaTab(2)" id="kp-tab-2" class="px-3 py-2 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 transition">Bước 2: Kĩ thuật tìm kiếm Google & AI</button>
        <button onclick="switchKhamPhaTab(3)" id="kp-tab-3" class="px-3 py-2 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 transition">Bước 3: Thẩm định nguồn .edu.vn</button>
        <button onclick="switchKhamPhaTab(4)" id="kp-tab-4" class="px-3 py-2 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 transition">Bước 4: 4 Tiêu chí & Xếp NV</button>
      </div>

      <!-- Tab 1: Muc dich & 5 Yeu cau -->
      <div id="kp-content-1" class="space-y-4">
        <div class="p-4 rounded-xl bg-emerald-50/50 border border-emerald-200 space-y-2">
          <h3 class="font-bold text-emerald-900 text-sm flex items-center gap-2">
            <i class="ph-bold ph-crosshair"></i> 1.1 Xác định mục đích tìm kiếm thông tin
          </h3>
          <p class="text-xs md:text-sm text-slate-700 leading-relaxed">
            Mục đích cốt lõi là tìm kiếm thông tin về các trường THPT tại địa phương để quyết định lựa chọn <strong>nguyện vọng đăng kí tuyển sinh lớp 10</strong> phù hợp với năng lực học tập và điều kiện gia đình. Sơ đồ phân luồng sau THCS (Hình 3.1 SGV) gồm: THPT Công lập, THPT Tư thục, Du học và Học nghề kết hợp văn hoá.
          </p>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-left text-xs border-collapse">
            <thead>
              <tr class="bg-emerald-900 text-white font-semibold">
                <th class="p-3 rounded-tl-lg">Yêu cầu thông tin then chốt</th>
                <th class="p-3">Nguồn tra cứu đáng tin cậy</th>
                <th class="p-3">Phương pháp tra cứu tối ưu</th>
                <th class="p-3 rounded-tr-lg">Lưu ý kiểm chứng</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-200 border border-slate-200">
              <tr class="hover:bg-slate-50">
                <td class="p-3 font-bold text-emerald-800">1. Điểm chuẩn & Chỉ tiêu 3 năm</td>
                <td class="p-3">Website Sở GD&ĐT (.edu.vn), Văn bản hướng dẫn</td>
                <td class="p-3">Từ khoá: "Điểm chuẩn lớp 10 [Tên Tỉnh] 2021 2022 2023"</td>
                <td class="p-3 text-slate-600">Xem bảng điểm chuẩn chính thức có dấu đỏ, tránh bảng tự chế.</td>
              </tr>
              <tr class="hover:bg-slate-50">
                <td class="p-3 font-bold text-emerald-800">2. Tỉ lệ đỗ tốt nghiệp & ĐH uy tín</td>
                <td class="p-3">Báo cáo 3 công khai (TT 36/2017), Website trường</td>
                <td class="p-3">Từ khoá: "Báo cáo công khai chất lượng giáo dục THPT [Tên Trường]"</td>
                <td class="p-3 text-slate-600">Kiểm tra tỉ lệ đỗ nguyện vọng 1 các trường đại học top đầu.</td>
              </tr>
              <tr class="hover:bg-slate-50">
                <td class="p-3 font-bold text-emerald-800">3. Nhóm môn học thế mạnh</td>
                <td class="p-3">Đề án tuyển sinh trường, Fanpage Đoàn trường</td>
                <td class="p-3">Từ khoá: "Tổ hợp môn lựa chọn lớp 10 THPT [Tên Trường]"</td>
                <td class="p-3 text-slate-600">Xác định trường chuyên sâu KHTN (Lý, Hoá, Sinh) hay KHXH.</td>
              </tr>
              <tr class="hover:bg-slate-50">
                <td class="p-3 font-bold text-emerald-800">4. Hoạt động ngoại khoá & CLB</td>
                <td class="p-3">Website trường, Kênh truyền thông học sinh</td>
                <td class="p-3">Từ khoá: "Hoạt động ngoại khoá CLB THPT [Tên Trường]"</td>
                <td class="p-3 text-slate-600">Đánh giá sự đa dạng CLB: STEM, Tin học, Tiếng Anh, Thể thao.</td>
              </tr>
              <tr class="hover:bg-slate-50">
                <td class="p-3 font-bold text-emerald-800">5. Khoảng cách & Giao thông</td>
                <td class="p-3">Bản đồ số (Google Maps), lộ trình xe buýt</td>
                <td class="p-3">Tra cứu lộ trình: "Từ [Địa chỉ nhà] đến [Tên Trường]"</td>
                <td class="p-3 text-slate-600">Tính toán thời gian di chuyển giờ cao điểm, độ an toàn.</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Tab 2: Google vs AI Chatbot -->
      <div id="kp-content-2" class="hidden space-y-4">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs md:text-sm">
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <h4 class="font-bold text-slate-800 flex items-center gap-1.5 text-emerald-800">
              <i class="ph-bold ph-magnifying-glass"></i> Máy tìm kiếm Google (Từ khoá chuẩn)
            </h4>
            <p class="text-slate-600">
              Sử dụng các từ khoá cụ thể, chứa đầy đủ danh từ riêng, năm học và địa danh.
            </p>
            <div class="p-2.5 bg-white rounded border border-slate-200 text-xs font-mono text-emerald-700">
              Olympic Tin học 2023 tỉnh Phú Thọ
            </div>
            <p class="text-slate-500 text-xs">
              👉 Minh chứng Hình 3.1 SGK: Kết quả tìm kiếm đưa ra bài viết "Phú Thọ: 9 HS được triệu tập tham dự Kỳ thi chọn đội tuyển Olympic quốc tế" trên báo GDVN, giúp xác minh trường nào có thành tích Tin học xuất sắc.
            </p>
          </div>

          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <h4 class="font-bold text-slate-800 flex items-center gap-1.5 text-teal-800">
              <i class="ph-bold ph-robot"></i> Công cụ AI Chatbot (Hội thoại thông minh)
            </h4>
            <p class="text-slate-600">
              Tương tác bằng ngôn ngữ tự nhiên để nhanh chóng khoanh vùng danh sách trường học lân cận.
            </p>
            <div class="p-2.5 bg-white rounded border border-slate-200 text-xs font-mono text-teal-700">
              Hãy cho biết tên các trường THPT gần Vĩnh Tường, Phú Thọ
            </div>
            <p class="text-slate-500 text-xs">
              👉 Minh chứng Hình 3.2 SGK: AI trả về bảng tóm tắt: THPT Lê Xoay, THPT Nguyễn Viết Xuân, THPT Đội Cấn... kèm thông tin công lập. <em>Cảnh báo: Luôn kiểm tra chéo nguồn vì AI có thể đưa ra thông tin cũ!</em>
            </p>
          </div>
        </div>
      </div>

      <!-- Tab 3: Tham dinh nguon .edu.vn & 3 cong khai -->
      <div id="kp-content-3" class="hidden space-y-4">
        <div class="p-4 rounded-xl bg-amber-50/70 border border-amber-200 space-y-3 text-xs md:text-sm">
          <h4 class="font-bold text-amber-900 flex items-center gap-2">
            <i class="ph-bold ph-shield-check text-base"></i> Thẩm quyền pháp lý của tên miền .edu.vn (Hình 3.3 SGK)
          </h4>
          <p class="text-slate-700 leading-relaxed">
            Các website của Sở Giáo dục & Đào tạo luôn có tên miền dạng <code>.edu.vn</code> (Ví dụ: <code>phutho.edu.vn</code>, <code>hanoi.edu.vn</code>). Mọi thông báo điểm chuẩn, chỉ tiêu tuyển sinh trên cổng thông tin này đều là văn bản hành chính có dấu đỏ có giá trị pháp lý cao nhất.
          </p>
          <div class="p-3 bg-white rounded-lg border border-amber-300 flex items-center gap-3">
            <div class="w-8 h-8 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center font-bold text-sm shrink-0">
              <i class="ph-bold ph-check"></i>
            </div>
            <div class="text-xs">
              <span class="font-bold text-slate-800">Quy chế 3 công khai (Thông tư 36/2017/TT-BGDĐT):</span>
              <p class="text-slate-600">Bắt buộc các trường THPT công khai: 1. Cam kết chất lượng & chất lượng thực tế; 2. Điều kiện cơ sở vật chất, đội ngũ giáo viên; 3. Thu chi tài chính (học phí).</p>
            </div>
          </div>
        </div>
      </div>

      <!-- Tab 4: 4 Tieu chi & Xep NV -->
      <div id="kp-content-4" class="hidden space-y-4">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs md:text-sm">
          <div class="p-4 rounded-xl bg-emerald-50 border border-emerald-200 space-y-2">
            <h4 class="font-bold text-emerald-900">4 Tiêu chí đánh giá chất lượng (SGK Trang 14)</h4>
            <ul class="space-y-1.5 text-slate-700">
              <li>• <strong>Tính mới:</strong> Kiểm tra ngày đăng bài hoặc năm học áp dụng số liệu, tránh dùng quy chế thi cũ.</li>
              <li>• <strong>Tính chính xác:</strong> Đối chiếu chéo từ nhiều nguồn, kiểm chứng tin tiêu cực trên mạng xã hội.</li>
              <li>• <strong>Tính đầy đủ:</strong> Nắm toàn cảnh: Điểm chuẩn, học phí, cự li, tổ hợp môn; tránh thiếu thông tin sống còn.</li>
              <li>• <strong>Tính sử dụng được:</strong> Thông tin phải phù hợp trực tiếp với hoàn cảnh và năng lực bản thân.</li>
            </ul>
          </div>
          <div class="p-4 rounded-xl bg-teal-50 border border-teal-200 space-y-2">
            <h4 class="font-bold text-teal-900">Chiến lược 3 nguyện vọng bậc thang an toàn</h4>
            <ul class="space-y-1.5 text-slate-700">
              <li>• <strong>Nguyện vọng 1 (Mơ ước):</strong> Điểm chuẩn sát hoặc cao hơn điểm thi thử 0.5 - 1.0 điểm.</li>
              <li>• <strong>Nguyện vọng 2 (An toàn):</strong> Điểm chuẩn thấp hơn điểm thi thử 1.5 - 2.5 điểm. Tỉ lệ đỗ 90%.</li>
              <li>• <strong>Nguyện vọng 3 (Dự phòng):</strong> Điểm chuẩn thấp hơn điểm thi thử 3.0 - 5.0 điểm. Chắc chắn đỗ!</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- 4. SANDBOX THỰC HÀNH TƯƠNG TÁC -->
    <section id="sec-sandbox" class="study-card bg-white p-6 rounded-2xl border-2 border-emerald-500 shadow-md space-y-8">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-3">
        <div class="w-10 h-10 rounded-xl bg-emerald-600 text-white flex items-center justify-center text-xl font-bold shadow-sm">
          <i class="ph-bold ph-flask"></i>
        </div>
        <div>
          <div class="flex items-center gap-2">
            <h2 class="text-lg font-bold text-slate-800">4. Phòng thí nghiệm ảo (Interactive Sandbox)</h2>
            <span class="px-2 py-0.5 text-[10px] font-bold uppercase tracking-wider bg-emerald-100 text-emerald-800 rounded-full">Độc quyền VietTeach</span>
          </div>
          <p class="text-xs text-slate-500">Mô phỏng thẩm định thông tin tuyển sinh và xếp thứ tự 3 nguyện vọng thời gian thực</p>
        </div>
      </div>

      <!-- LAB 1: ADMISSION EVALUATOR -->
      <div class="space-y-4">
        <div class="flex items-center justify-between">
          <h3 class="font-bold text-sm md:text-base text-slate-800 flex items-center gap-2">
            <i class="ph-bold ph-chart-bar text-emerald-600"></i> Lab 1: Interactive High School Admission & Quality Evaluator
          </h3>
          <span class="text-xs text-slate-500 italic">Thử nghiệm thay đổi điểm đánh giá để quan sát xếp hạng</span>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-4 text-xs md:text-sm">
          <!-- Student profile input -->
          <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-3 p-3 bg-white rounded-lg border border-slate-200">
            <div>
              <label class="block font-bold text-slate-700 text-xs mb-1">Điểm thi thử của em (Thang 50):</label>
              <input type="number" id="studentMockScore" value="37.5" min="20" max="50" step="0.5" class="w-full p-2 border border-slate-300 rounded font-bold text-emerald-800 focus:outline-none focus:border-emerald-600" oninput="runEvaluatorSim()">
            </div>
            <div>
              <label class="block font-bold text-slate-700 text-xs mb-1">Khu vực sinh sống:</label>
              <select id="studentLocation" class="w-full p-2 border border-slate-300 rounded text-slate-700" onchange="runEvaluatorSim()">
                <option value="vinhtuong">Huyện Vĩnh Tường, Phú Thọ</option>
                <option value="hanoi">Quận Cầu Giấy, Hà Nội</option>
                <option value="hcm">Quận 1, TP. Hồ Chí Minh</option>
              </select>
            </div>
            <div>
              <label class="block font-bold text-slate-700 text-xs mb-1">Ưu tiên hàng đầu:</label>
              <select id="studentPriority" class="w-full p-2 border border-slate-300 rounded text-slate-700" onchange="runEvaluatorSim()">
                <option value="quality">Chất lượng đào tạo & Đỗ ĐH</option>
                <option value="distance">Khoảng cách gần nhà (&lt; 5km)</option>
                <option value="stem">Thế mạnh STEM & Tin học</option>
              </select>
            </div>
          </div>

          <!-- 3 Schools Evaluation Table -->
          <div class="overflow-x-auto">
            <table class="w-full text-left text-xs border-collapse">
              <thead>
                <tr class="bg-slate-800 text-white font-semibold">
                  <th class="p-2.5">Trường THPT</th>
                  <th class="p-2.5">Điểm chuẩn 3 năm</th>
                  <th class="p-2.5">Cự li (km)</th>
                  <th class="p-2.5">Tính mới (1-5)</th>
                  <th class="p-2.5">Chính xác (1-5)</th>
                  <th class="p-2.5">Đầy đủ (1-5)</th>
                  <th class="p-2.5">Sử dụng được (1-5)</th>
                  <th class="p-2.5 text-center">Quality Score</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-200 bg-white">
                <tr>
                  <td class="p-2.5 font-bold text-emerald-900">1. THPT Lê Xoay (Trường điểm)</td>
                  <td class="p-2.5">38.5 • 38.0 • 39.0</td>
                  <td class="p-2.5">3.2 km</td>
                  <td class="p-2.5"><input type="number" id="s1_new" value="5" min="1" max="5" class="w-12 p-1 border rounded text-center" oninput="runEvaluatorSim()"></td>
                  <td class="p-2.5"><input type="number" id="s1_acc" value="5" min="1" max="5" class="w-12 p-1 border rounded text-center" oninput="runEvaluatorSim()"></td>
                  <td class="p-2.5"><input type="number" id="s1_ful" value="5" min="1" max="5" class="w-12 p-1 border rounded text-center" oninput="runEvaluatorSim()"></td>
                  <td class="p-2.5"><input type="number" id="s1_use" value="5" min="1" max="5" class="w-12 p-1 border rounded text-center" oninput="runEvaluatorSim()"></td>
                  <td class="p-2.5 text-center font-bold text-emerald-700" id="s1_score">100 / 100</td>
                </tr>
                <tr>
                  <td class="p-2.5 font-bold text-teal-900">2. THPT Nguyễn Viết Xuân (Chuẩn)</td>
                  <td class="p-2.5">34.0 • 34.5 • 35.0</td>
                  <td class="p-2.5">5.5 km</td>
                  <td class="p-2.5"><input type="number" id="s2_new" value="5" min="1" max="5" class="w-12 p-1 border rounded text-center" oninput="runEvaluatorSim()"></td>
                  <td class="p-2.5"><input type="number" id="s2_acc" value="5" min="1" max="5" class="w-12 p-1 border rounded text-center" oninput="runEvaluatorSim()"></td>
                  <td class="p-2.5"><input type="number" id="s2_ful" value="4" min="1" max="5" class="w-12 p-1 border rounded text-center" oninput="runEvaluatorSim()"></td>
                  <td class="p-2.5"><input type="number" id="s2_use" value="5" min="1" max="5" class="w-12 p-1 border rounded text-center" oninput="runEvaluatorSim()"></td>
                  <td class="p-2.5 text-center font-bold text-teal-700" id="s2_score">95 / 100</td>
                </tr>
                <tr>
                  <td class="p-2.5 font-bold text-amber-900">3. THPT Đội Cấn (Dự phòng)</td>
                  <td class="p-2.5">29.5 • 30.0 • 30.5</td>
                  <td class="p-2.5">4.0 km</td>
                  <td class="p-2.5"><input type="number" id="s3_new" value="4" min="1" max="5" class="w-12 p-1 border rounded text-center" oninput="runEvaluatorSim()"></td>
                  <td class="p-2.5"><input type="number" id="s3_acc" value="5" min="1" max="5" class="w-12 p-1 border rounded text-center" oninput="runEvaluatorSim()"></td>
                  <td class="p-2.5"><input type="number" id="s3_ful" value="4" min="1" max="5" class="w-12 p-1 border rounded text-center" oninput="runEvaluatorSim()"></td>
                  <td class="p-2.5"><input type="number" id="s3_use" value="4" min="1" max="5" class="w-12 p-1 border rounded text-center" oninput="runEvaluatorSim()"></td>
                  <td class="p-2.5 text-center font-bold text-amber-700" id="s3_score">85 / 100</td>
                </tr>
              </tbody>
            </table>
          </div>

          <!-- Real-time Recommendation Output -->
          <div id="evaluator-recommendation" class="p-4 bg-emerald-50 rounded-xl border border-emerald-300 space-y-2">
            <!-- Rendered by JS -->
          </div>
        </div>
      </div>

      <!-- LAB 2: AI PROMPTING & DOMAIN VALIDATOR -->
      <div class="space-y-4 pt-4 border-t border-slate-200">
        <div class="flex items-center justify-between">
          <h3 class="font-bold text-sm md:text-base text-slate-800 flex items-center gap-2">
            <i class="ph-bold ph-shield-check text-teal-600"></i> Lab 2: AI Prompting & Domain Trustworthiness Validator
          </h3>
          <span class="text-xs text-slate-500 italic">Kiểm tra khả năng phân tích tên miền & xử lý câu hỏi AI</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs md:text-sm">
          <!-- Left: AI Prompt Simulator -->
          <div class="p-4 rounded-xl bg-slate-900 text-white space-y-3">
            <div class="flex items-center justify-between border-b border-slate-700 pb-2">
              <span class="font-bold text-emerald-400 flex items-center gap-1.5">
                <i class="ph-bold ph-robot"></i> Mô phỏng AI Chatbot (Hình 3.2 SGK)
              </span>
              <span class="text-[10px] text-slate-400">GPT-4 / Gemini Engine</span>
            </div>
            <div class="space-y-2 text-xs">
              <div class="flex flex-wrap gap-1.5">
                <button onclick="setAiPrompt(1)" class="px-2 py-1 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 text-[11px]">Prompt 1: Các trường gần Vĩnh Tường</button>
                <button onclick="setAiPrompt(2)" class="px-2 py-1 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 text-[11px]">Prompt 2: Điểm chuẩn 3 năm gần nhất</button>
                <button onclick="setAiPrompt(3)" class="px-2 py-1 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 text-[11px]">Prompt 3: Tổ hợp môn thế mạnh</button>
              </div>
              <div class="flex gap-2">
                <input type="text" id="aiInputPrompt" value="Hãy cho biết tên các trường THPT gần Vĩnh Tường, Phú Thọ" class="flex-1 p-2 rounded bg-slate-800 text-slate-100 text-xs border border-slate-700 focus:outline-none focus:border-emerald-500">
                <button onclick="executeAiPrompt()" class="px-3 py-2 bg-emerald-600 hover:bg-emerald-500 font-bold rounded text-white text-xs transition">Gửi</button>
              </div>
              <div id="aiResponseBox" class="p-3 bg-slate-800/80 rounded border border-slate-700 max-h-48 overflow-y-auto text-[11px] leading-relaxed text-slate-300 space-y-1.5">
                <!-- Response rendered by JS -->
              </div>
            </div>
          </div>

          <!-- Right: Domain Trustworthiness Validator -->
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
            <div class="flex items-center justify-between border-b border-slate-200 pb-2">
              <span class="font-bold text-slate-800 flex items-center gap-1.5 text-teal-800">
                <i class="ph-bold ph-link-simple"></i> Thẩm định URL & Độ tin cậy nguồn tin
              </span>
              <span class="text-[10px] text-slate-500">Domain Authority Check</span>
            </div>
            <div class="space-y-2 text-xs">
              <label class="block font-medium text-slate-600">Chọn hoặc nhập URL để kiểm định chất lượng:</label>
              <select id="domainSelect" class="w-full p-2 border border-slate-300 rounded text-slate-700" onchange="testDomainValidator()">
                <option value="phutho.edu.vn">https://phutho.edu.vn (Cổng thông tin Sở GD&ĐT Phú Thọ)</option>
                <option value="thptlexoay.edu.vn">http://thptlexoay.edu.vn (Website chính thức trường THPT)</option>
                <option value="facebook.com">https://facebook.com/hoidongonthivao10 (Nhóm Facebook tự phát)</option>
                <option value="tiktok.com">https://tiktok.com/@chontruongcap3 (Kênh TikTok cá nhân)</option>
                <option value="baomoi24h.xyz">http://tuyensinh2024-hot.xyz (Trang tin rác giật gân câu view)</option>
              </select>
              <div id="domainAnalysisResult" class="p-3 bg-white rounded-lg border border-slate-200 space-y-1.5">
                <!-- JS updates -->
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 5. HOẠT ĐỘNG LUYỆN TẬP TỔ HỢP MÔN -->
    <section id="sec-luyen-tap" class="study-card bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-3">
        <div class="w-10 h-10 rounded-xl bg-indigo-100 text-indigo-700 flex items-center justify-center text-xl font-bold">
          <i class="ph-bold ph-graduation-cap"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-800">5. Luyện tập: Tra cứu môn học THPT GDPT 2018 & Chọn tổ hợp</h2>
          <p class="text-xs text-slate-500">SGK Trang 14 • Khám phá cấu trúc chương trình và lập dự kiến 4 môn lựa chọn</p>
        </div>
      </div>

      <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-4 text-xs md:text-sm">
        <div class="space-y-1">
          <h3 class="font-bold text-slate-800">Cấu trúc Chương trình giáo dục phổ thông 2018 cấp THPT:</h3>
          <p class="text-slate-600">Gồm 8 môn học/hoạt động giáo dục bắt buộc và chọn 4 môn từ 3 nhóm môn học.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
          <!-- Nhóm 1: KHTN -->
          <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-2">
            <span class="font-bold text-emerald-800 flex items-center gap-1">
              <i class="ph-bold ph-atom"></i> 1. Nhóm môn KHTN
            </span>
            <div class="space-y-1.5 text-xs text-slate-700">
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="checkbox" name="subject_choice" value="vatli" class="rounded text-emerald-600" onchange="updateCareerMatch()" checked>
                <span>Vật lí</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="checkbox" name="subject_choice" value="hoahoc" class="rounded text-emerald-600" onchange="updateCareerMatch()">
                <span>Hoá học</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="checkbox" name="subject_choice" value="sinhhoc" class="rounded text-emerald-600" onchange="updateCareerMatch()">
                <span>Sinh học</span>
              </label>
            </div>
          </div>

          <!-- Nhóm 2: KHXH -->
          <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-2">
            <span class="font-bold text-blue-800 flex items-center gap-1">
              <i class="ph-bold ph-globe"></i> 2. Nhóm môn KHXH
            </span>
            <div class="space-y-1.5 text-xs text-slate-700">
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="checkbox" name="subject_choice" value="diali" class="rounded text-blue-600" onchange="updateCareerMatch()">
                <span>Địa lí</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="checkbox" name="subject_choice" value="ktpl" class="rounded text-blue-600" onchange="updateCareerMatch()">
                <span>Giáo dục kinh tế & pháp luật</span>
              </label>
            </div>
          </div>

          <!-- Nhóm 3: Công nghệ & Nghệ thuật -->
          <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-2">
            <span class="font-bold text-amber-800 flex items-center gap-1">
              <i class="ph-bold ph-cpu"></i> 3. Công nghệ & Nghệ thuật
            </span>
            <div class="space-y-1.5 text-xs text-slate-700">
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="checkbox" name="subject_choice" value="tinhoc" class="rounded text-amber-600" onchange="updateCareerMatch()" checked>
                <span>Tin học (Khoa học máy tính)</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="checkbox" name="subject_choice" value="congnghe" class="rounded text-amber-600" onchange="updateCareerMatch()" checked>
                <span>Công nghệ (Định hướng Công nghiệp)</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="checkbox" name="subject_choice" value="amnhac" class="rounded text-amber-600" onchange="updateCareerMatch()">
                <span>Âm nhạc</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="checkbox" name="subject_choice" value="mithuat" class="rounded text-amber-600" onchange="updateCareerMatch()">
                <span>Mĩ thuật</span>
              </label>
            </div>
          </div>
        </div>

        <div id="careerMatchBox" class="p-3 bg-indigo-50 rounded-lg border border-indigo-200 text-xs leading-relaxed text-indigo-900">
          <!-- JS updates career recommendation -->
        </div>
      </div>
    </section>

    <!-- 6. VẬN DỤNG THỰC TẾ -->
    <section id="sec-van-dung" class="study-card bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-3">
        <div class="w-10 h-10 rounded-xl bg-purple-100 text-purple-700 flex items-center justify-center text-xl font-bold">
          <i class="ph-bold ph-presentation"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-800">6. Vận dụng: Xây dựng bài trình chiếu chọn trường THPT</h2>
          <p class="text-xs text-slate-500">SGK Trang 14 • Thiết kế cấu trúc bài thuyết trình logic có dẫn chứng nguồn tin</p>
        </div>
      </div>

      <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
        <p class="text-slate-700">
          <strong>Nhiệm vụ:</strong> Em hãy tạo một bài trình chiếu (PowerPoint / Canva) với chủ đề <em>"Chọn môi trường học tập sau khi kết thúc cấp THCS"</em>, với các nguồn thông tin mà em đã thu thập và kiểm chứng được.
        </p>

        <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-3 pt-2">
          <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-1">
            <span class="font-bold text-purple-800">Slide 1 – 2: Giới thiệu & Mục tiêu</span>
            <p class="text-slate-600 text-xs">Nêu rõ thông tin cá nhân, định hướng nghề nghiệp và các mong muốn phát triển bản thân trong 3 năm cấp 3.</p>
          </div>
          <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-1">
            <span class="font-bold text-purple-800">Slide 3 – 4: Thu thập & Ma trận so sánh</span>
            <p class="text-slate-600 text-xs">Trích dẫn link nguồn .edu.vn; bảng so sánh 3 trường theo 4 tiêu chí: Tính mới, Chính xác, Đầy đủ, Phù hợp.</p>
          </div>
          <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-1">
            <span class="font-bold text-purple-800">Slide 5 – 6: Quyết định 3 Nguyện vọng</span>
            <p class="text-slate-600 text-xs">Sắp xếp thứ tự NV1 (Mơ ước), NV2 (Vừa sức), NV3 (Dự phòng) kèm kế hoạch ôn thi và lời kết luận.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- 7. ĐÁNH GIÁ TRẮC NGHIỆM 3 ĐỊNH DẠNG -->
    <section id="sec-kiem-tra" class="study-card bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-3">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">
          <i class="ph-bold ph-exam"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-800">7. Kiểm tra đánh giá 3 định dạng chuẩn GDPT 2018</h2>
          <p class="text-xs text-slate-500">Hệ thống chấm điểm tức thì, giải thích chi tiết từng câu hỏi</p>
        </div>
      </div>

      <!-- DẠNG 1: TRẮC NGHIỆM 4 LỰA CHỌN -->
      <div class="space-y-4">
        <h3 class="font-bold text-sm text-slate-800 border-l-4 border-emerald-600 pl-3">
          Phần 1: Trắc nghiệm nhiều lựa chọn (Một đáp án đúng duy nhất)
        </h3>

        <!-- Câu 1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2 text-xs md:text-sm">
          <p class="font-semibold text-slate-800">
            Câu 1 (Nhận biết): Địa chỉ trang web nào sau đây có độ tin cậy và thẩm quyền cao nhất khi tra cứu thông tin tuyển sinh vào lớp 10 của một địa phương?
          </p>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs">
            <label class="p-2.5 rounded-lg border border-slate-200 bg-white hover:bg-emerald-50 cursor-pointer flex items-center gap-2">
              <input type="radio" name="q1" value="A"> A. facebook.com/reviewtruongthpt
            </label>
            <label class="p-2.5 rounded-lg border border-slate-200 bg-white hover:bg-emerald-50 cursor-pointer flex items-center gap-2">
              <input type="radio" name="q1" value="B"> B. phutho.edu.vn (Cổng thông tin Sở GD&ĐT)
            </label>
            <label class="p-2.5 rounded-lg border border-slate-200 bg-white hover:bg-emerald-50 cursor-pointer flex items-center gap-2">
              <input type="radio" name="q1" value="C"> C. tiktok.com/@chontruongcap3
            </label>
            <label class="p-2.5 rounded-lg border border-slate-200 bg-white hover:bg-emerald-50 cursor-pointer flex items-center gap-2">
              <input type="radio" name="q1" value="D"> D. diendantuyensinh247.xyz
            </label>
          </div>
        </div>

        <!-- Câu 2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2 text-xs md:text-sm">
          <p class="font-semibold text-slate-800">
            Câu 2 (Thông hiểu): Bạn Bình tìm kiếm thông tin về điểm chuẩn của trường THPT X nhưng bài viết bạn đọc lại lấy dữ liệu từ kỳ thi tuyển sinh năm 2012. Thông tin này vi phạm tiêu chí chất lượng nào?
          </p>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs">
            <label class="p-2.5 rounded-lg border border-slate-200 bg-white hover:bg-emerald-50 cursor-pointer flex items-center gap-2">
              <input type="radio" name="q2" value="A"> A. Tính chính xác
            </label>
            <label class="p-2.5 rounded-lg border border-slate-200 bg-white hover:bg-emerald-50 cursor-pointer flex items-center gap-2">
              <input type="radio" name="q2" value="B"> B. Tính mới (tính cập nhật)
            </label>
            <label class="p-2.5 rounded-lg border border-slate-200 bg-white hover:bg-emerald-50 cursor-pointer flex items-center gap-2">
              <input type="radio" name="q2" value="C"> C. Tính bảo mật
            </label>
            <label class="p-2.5 rounded-lg border border-slate-200 bg-white hover:bg-emerald-50 cursor-pointer flex items-center gap-2">
              <input type="radio" name="q2" value="D"> D. Tính thẩm quyền
            </label>
          </div>
        </div>

        <!-- Câu 3 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2 text-xs md:text-sm">
          <p class="font-semibold text-slate-800">
            Câu 3 (Vận dụng): Khi sử dụng công cụ hội thoại thông minh (AI Chatbot) để tìm kiếm các trường THPT gần nơi cư trú, học sinh cần làm gì để đảm bảo quyết định của mình là đúng đắn?
          </p>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs">
            <label class="p-2.5 rounded-lg border border-slate-200 bg-white hover:bg-emerald-50 cursor-pointer flex items-center gap-2">
              <input type="radio" name="q3" value="A"> A. Tin tưởng 100% vào danh sách AI trả về và nộp hồ sơ ngay.
            </label>
            <label class="p-2.5 rounded-lg border border-slate-200 bg-white hover:bg-emerald-50 cursor-pointer flex items-center gap-2">
              <input type="radio" name="q3" value="B"> B. Dùng kết quả của AI để khoanh vùng, sau đó kiểm tra và đối chiếu lại với website chính thức của Sở GD&ĐT và nhà trường.
            </label>
            <label class="p-2.5 rounded-lg border border-slate-200 bg-white hover:bg-emerald-50 cursor-pointer flex items-center gap-2">
              <input type="radio" name="q3" value="C"> C. Chỉ sử dụng AI vào ban đêm để có số liệu chính xác hơn.
            </label>
            <label class="p-2.5 rounded-lg border border-slate-200 bg-white hover:bg-emerald-50 cursor-pointer flex items-center gap-2">
              <input type="radio" name="q3" value="D"> D. Chia sẻ ngay danh sách lên mạng xã hội để nhờ cư dân mạng kiểm tra hộ.
            </label>
          </div>
        </div>
      </div>

      <!-- DẠNG 2: ĐÚNG / SAI 4 Ý -->
      <div class="space-y-4 pt-4 border-t border-slate-200">
        <h3 class="font-bold text-sm text-slate-800 border-l-4 border-teal-600 pl-3">
          Phần 2: Câu hỏi Đúng / Sai (Cấu trúc 4 ý theo chuẩn đề thi mới của Bộ GD&ĐT)
        </h3>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <p class="font-semibold text-slate-800">
            Câu lệnh: Trong tiết thực hành 'Đánh giá chất lượng thông tin trong giải quyết vấn đề', nhóm của bạn Lan thực hiện tìm kiếm và xử lý thông tin để chọn trường THPT. Mỗi nhận định sau đây là Đúng hay Sai?
          </p>

          <div class="space-y-2 text-xs">
            <div class="p-2.5 bg-white rounded-lg border border-slate-200 flex items-center justify-between gap-2">
              <span class="text-slate-700">a) Để đánh giá tính mới của thông tin tuyển sinh, học sinh chỉ cần nhìn vào hình ảnh trường học trên trang web xem có nhiều cây xanh hay không.</span>
              <div class="flex gap-2 shrink-0">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf_a" value="T"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf_a" value="F"> Sai</label>
              </div>
            </div>

            <div class="p-2.5 bg-white rounded-lg border border-slate-200 flex items-center justify-between gap-2">
              <span class="text-slate-700">b) Công cụ hội thoại thông minh (AI Chatbot) có thể giúp người dùng tương tác bằng ngôn ngữ tự nhiên để nhanh chóng khoanh vùng danh sách các trường THPT gần nơi cư trú.</span>
              <div class="flex gap-2 shrink-0">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf_b" value="T"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf_b" value="F"> Sai</label>
              </div>
            </div>

            <div class="p-2.5 bg-white rounded-lg border border-slate-200 flex items-center justify-between gap-2">
              <span class="text-slate-700">c) Việc thiếu thông tin về mức học phí hàng tháng của một trường THPT tư thục sẽ khiến thông tin bị vi phạm tính đầy đủ, có thể dẫn đến quá tải tài chính gia đình.</span>
              <div class="flex gap-2 shrink-0">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf_c" value="T"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf_c" value="F"> Sai</label>
              </div>
            </div>

            <div class="p-2.5 bg-white rounded-lg border border-slate-200 flex items-center justify-between gap-2">
              <span class="text-slate-700">d) Khi chọn 3 nguyện vọng vào lớp 10, học sinh nên chọn cả 3 trường có điểm chuẩn cao nhất tỉnh để thử thách bản thân mà không cần quan tâm đến tính khả thi.</span>
              <div class="flex gap-2 shrink-0">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf_d" value="T"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf_d" value="F"> Sai</label>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- DẠNG 3: ĐIỀN KHUYẾT THUẬT NGỮ -->
      <div class="space-y-4 pt-4 border-t border-slate-200">
        <h3 class="font-bold text-sm text-slate-800 border-l-4 border-amber-600 pl-3">
          Phần 3: Điền khuyết thuật ngữ chuyên môn
        </h3>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm leading-relaxed">
          <p class="text-slate-700">
            Hoàn thiện nguyên tắc thẩm định thông tin tuyển sinh:
            "Khi tìm kiếm thông tin tuyển sinh trên Internet, học sinh cần ưu tiên các website có tên miền 
            <input type="text" id="blank_1" placeholder="gõ đuôi tên miền" class="blank-input" autocomplete="off"> 
            của ngành giáo dục. Đồng thời cần áp dụng 4 tiêu chí: Tính mới, Tính chính xác, Tính đầy đủ và 
            <input type="text" id="blank_2" placeholder="tiêu chí thứ 4" class="blank-input" autocomplete="off"> 
            để đưa ra chiến lược sắp xếp 3 nguyện vọng theo mô hình 
            <input type="text" id="blank_3" placeholder="mô hình an toàn" class="blank-input" autocomplete="off"> an toàn."
          </p>
          <p class="text-[11px] text-slate-500 italic">
            * Gợi ý từ khoá: .edu.vn (hoặc edu.vn), tính sử dụng được (hoặc sử dụng được), bậc thang.
          </p>
        </div>
      </div>

      <!-- Submit & Feedback -->
      <div class="pt-2 flex flex-col sm:flex-row items-center gap-3">
        <button onclick="gradeAllQuizzes()" class="w-full sm:w-auto px-6 py-2.5 bg-emerald-600 hover:bg-emerald-700 font-bold text-white rounded-xl shadow-md hover:shadow transition flex items-center justify-center gap-2 text-sm">
          <i class="ph-bold ph-check-circle"></i>
          <span>Chấm điểm bài làm</span>
        </button>
        <button onclick="resetAllQuizzes()" class="w-full sm:w-auto px-4 py-2.5 bg-slate-200 hover:bg-slate-300 font-semibold text-slate-700 rounded-xl transition text-sm">
          Làm lại
        </button>
        <div id="quizResultSummary" class="hidden text-sm font-bold text-emerald-800"></div>
      </div>

      <div id="quizDetailedFeedback" class="hidden p-4 rounded-xl bg-slate-100 border border-slate-300 text-xs md:text-sm space-y-2 leading-relaxed">
        <!-- Detailed explanation -->
      </div>
    </section>

    <!-- 8. HƯỚNG DẪN GIẢI TOÀN BỘ BÀI TẬP SGK / SGV -->
    <section id="sec-sbt" class="study-card bg-white p-6 rounded-2xl border-2 border-amber-400 shadow-md space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-3">
        <div class="w-10 h-10 rounded-xl bg-amber-100 text-amber-800 flex items-center justify-center text-xl font-bold shadow-sm">
          <i class="ph-bold ph-book-open"></i>
        </div>
        <div>
          <div class="flex items-center gap-2">
            <h2 class="text-lg font-bold text-slate-800">8. Hướng dẫn giải toàn bộ bài tập & câu hỏi SGK/SGV</h2>
            <span class="px-2 py-0.5 text-[10px] font-bold uppercase tracking-wider bg-amber-100 text-amber-900 rounded-full">Có đáp án tác giả</span>
          </div>
          <p class="text-xs text-slate-500">Chi tiết lời giải, phân tích sư phạm chuyên sâu cho toàn bộ câu hỏi SGK & SGV</p>
        </div>
      </div>

      <div class="space-y-4">
        <!-- BÀI 1: Khởi động -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-slate-800 text-xs md:text-sm flex items-center gap-1.5 text-emerald-900">
              <i class="ph-bold ph-question"></i> Bài 1: Tình huống Khởi động (SGK Trang 12)
            </span>
            <button onclick="toggleSbtAnswer('sbt3_1')" id="btn-sbt3_1" class="px-3 py-1 bg-amber-500 hover:bg-amber-600 text-white font-bold rounded-lg text-xs transition flex items-center gap-1">
              <span>Xem lời giải</span> <i class="ph-bold ph-caret-down"></i>
            </button>
          </div>
          <p class="text-xs text-slate-700">
            <strong>Đề bài:</strong> Để chuẩn bị học tập sau THCS, em cần tìm hiểu thông tin để lựa chọn môi trường học tập và xu hướng nghề nghiệp. Theo em, làm thế nào để tìm kiếm và đánh giá chất lượng thông tin tìm được?
          </p>
          <div id="sbt3_1" class="hidden p-3 bg-amber-50/80 rounded-lg border border-amber-200 text-xs md:text-sm space-y-2 text-slate-800">
            <p><strong>👉 Hướng dẫn giải chi tiết của tác giả (SGV Trang 29):</strong></p>
            <ul class="list-disc list-inside space-y-1 text-slate-700">
              <li><strong>Cách tìm kiếm:</strong> Xác định mục đích rõ ràng; liệt kê 5 yêu cầu then chốt (điểm chuẩn, tỉ lệ đỗ ĐH, môn thế mạnh, học phí, khoảng cách); phối hợp máy tìm kiếm Google với từ khoá cụ thể, AI Chatbot để khoanh vùng và ưu tiên website tên miền <code>.edu.vn</code> của Sở GD&ĐT.</li>
              <li><strong>Cách đánh giá chất lượng:</strong> Áp dụng nghiêm ngặt bộ 4 tiêu chí cốt lõi:
                <ul class="pl-4 list-circle space-y-0.5">
                  <li><em>Tính mới:</em> Thông tin thuộc năm học gần nhất, không dùng quy chế cũ.</li>
                  <li><em>Tính chính xác:</em> Có dấu mộc hoặc xuất phát từ tên miền chính thống, đối chiếu chéo nhiều nguồn.</li>
                  <li><em>Tính đầy đủ:</em> Đầy đủ các khía cạnh cần thiết, không giấu các khoản phụ phí.</li>
                  <li><em>Tính sử dụng được:</em> Phù hợp trực tiếp với hoàn cảnh và năng lực của bản thân.</li>
                </ul>
              </li>
            </ul>
          </div>
        </div>

        <!-- BÀI 2: Nhiệm vụ 1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-slate-800 text-xs md:text-sm flex items-center gap-1.5 text-emerald-900">
              <i class="ph-bold ph-question"></i> Bài 2: Nhiệm vụ 1: Tìm kiếm theo mục đích, yêu cầu (SGK Trang 12 – 13)
            </span>
            <button onclick="toggleSbtAnswer('sbt3_2')" id="btn-sbt3_2" class="px-3 py-1 bg-amber-500 hover:bg-amber-600 text-white font-bold rounded-lg text-xs transition flex items-center gap-1">
              <span>Xem lời giải</span> <i class="ph-bold ph-caret-down"></i>
            </button>
          </div>
          <p class="text-xs text-slate-700">
            <strong>Đề bài:</strong> Thực hiện tìm kiếm thông tin về các trường THPT tại địa phương theo 5 yêu cầu hướng dẫn và lưu trữ tóm tắt vào một tệp.
          </p>
          <div id="sbt3_2" class="hidden p-3 bg-amber-50/80 rounded-lg border border-amber-200 text-xs md:text-sm space-y-2 text-slate-800">
            <p><strong>👉 Hướng dẫn giải chi tiết của tác giả (SGV Trang 29 – 30):</strong></p>
            <p class="text-slate-700">Bảng tổng hợp mẫu thông tin tìm kiếm tại khu vực Vĩnh Tường - Phú Thọ (theo SGK):</p>
            <ul class="list-disc list-inside space-y-1 text-slate-700">
              <li><strong>THPT Lê Xoay:</strong> Trường công lập trọng điểm, điểm chuẩn 3 năm 38 – 40 điểm; thế mạnh môn Toán, Tin học; tỉ lệ đỗ ĐH top đầu trên 95%; cự li 3.2 km. Nguồn: <code>phutho.edu.vn</code>.</li>
              <li><strong>THPT Nguyễn Viết Xuân:</strong> Trường công lập, điểm chuẩn 34 – 35 điểm; phong trào thể thao và ngoại khoá xuất sắc; tỉ lệ đỗ tốt nghiệp 99.5%; cự li 5.5 km. Nguồn: Cổng Sở GD&ĐT.</li>
              <li><strong>THPT Đội Cấn:</strong> Trường công lập, điểm chuẩn 29 – 31 điểm; cơ sở vật chất khang trang; nhiều CLB kĩ năng sống; cự li 4.0 km. Nguồn: Website nhà trường.</li>
            </ul>
          </div>
        </div>

        <!-- BÀI 3: Nhiệm vụ 2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-slate-800 text-xs md:text-sm flex items-center gap-1.5 text-emerald-900">
              <i class="ph-bold ph-question"></i> Bài 3: Nhiệm vụ 2: Quyết định dựa trên chất lượng thông tin (SGK Trang 14)
            </span>
            <button onclick="toggleSbtAnswer('sbt3_3')" id="btn-sbt3_3" class="px-3 py-1 bg-amber-500 hover:bg-amber-600 text-white font-bold rounded-lg text-xs transition flex items-center gap-1">
              <span>Xem lời giải</span> <i class="ph-bold ph-caret-down"></i>
            </button>
          </div>
          <p class="text-xs text-slate-700">
            <strong>Đề bài:</strong> Đánh giá chất lượng thông tin tìm được và đưa ra danh sách 3 trường theo thứ tự ưu tiên (Nguyện vọng 1, 2, 3) có tính khả thi cao nhất.
          </p>
          <div id="sbt3_3" class="hidden p-3 bg-amber-50/80 rounded-lg border border-amber-200 text-xs md:text-sm space-y-2 text-slate-800">
            <p><strong>👉 Hướng dẫn giải chi tiết của tác giả (SGV Trang 30):</strong></p>
            <p class="text-slate-700">Dành cho học sinh có điểm thi thử đạt 37.5 điểm (học lực Khá - Giỏi):</p>
            <ul class="list-disc list-inside space-y-1 text-slate-700">
              <li><strong>Nguyện vọng 1: THPT Lê Xoay</strong> (Điểm chuẩn TB: 38.5 điểm). Đây là trường mục tiêu phấn đấu, môi trường học thuật chất lượng cao, gần nhà (3.2 km).</li>
              <li><strong>Nguyện vọng 2: THPT Nguyễn Viết Xuân</strong> (Điểm chuẩn TB: 34.5 điểm). Trường an toàn vừa sức, chênh lệch an toàn 3 điểm so với điểm thi thử, cơ hội trúng tuyển 95%.</li>
              <li><strong>Nguyện vọng 3: THPT Đội Cấn</strong> (Điểm chuẩn TB: 30.0 điểm). Trường dự phòng chắc chắn đỗ, giảm thiểu tuyệt đối rủi ro đề thi khó hoặc biến động điểm chuẩn.</li>
            </ul>
          </div>
        </div>

        <!-- BÀI 4: Luyện tập -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-slate-800 text-xs md:text-sm flex items-center gap-1.5 text-emerald-900">
              <i class="ph-bold ph-question"></i> Bài 4: Hoạt động Luyện tập: Môn học THPT GDPT 2018 (SGK Trang 14)
            </span>
            <button onclick="toggleSbtAnswer('sbt3_4')" id="btn-sbt3_4" class="px-3 py-1 bg-amber-500 hover:bg-amber-600 text-white font-bold rounded-lg text-xs transition flex items-center gap-1">
              <span>Xem lời giải</span> <i class="ph-bold ph-caret-down"></i>
            </button>
          </div>
          <p class="text-xs text-slate-700">
            <strong>Đề bài:</strong> Tìm kiếm thông tin trên Internet về các môn học được dạy ở cấp THPT. Dựa vào thông tin tìm được, đưa ra dự kiến chọn các môn học mà em thích ở cấp THPT.
          </p>
          <div id="sbt3_4" class="hidden p-3 bg-amber-50/80 rounded-lg border border-amber-200 text-xs md:text-sm space-y-2 text-slate-800">
            <p><strong>👉 Hướng dẫn giải chi tiết của tác giả (SGV Trang 30):</strong></p>
            <ul class="list-disc list-inside space-y-1 text-slate-700">
              <li>Cấu trúc: 8 môn/hoạt động bắt buộc + chọn 4 môn từ 3 nhóm (KHTN, KHXH, Công nghệ & Nghệ thuật).</li>
              <li><strong>Ví dụ dự kiến chọn môn định hướng Công nghệ thông tin / Kỹ thuật:</strong>
                Chọn 4 môn: <em>Vật lí, Tin học, Công nghệ, Hoá học (hoặc Địa lí)</em>.
                <br><em>Giải thích:</em> Cung cấp tư duy thuật toán, kĩ năng phần cứng và kiến thức khoa học tự nhiên để xét tuyển các khối đại học A00 (Toán-Lý-Hoá), A01 (Toán-Lý-Anh).
              </li>
            </ul>
          </div>
        </div>

        <!-- BÀI 5: Vận dụng -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-slate-800 text-xs md:text-sm flex items-center gap-1.5 text-emerald-900">
              <i class="ph-bold ph-question"></i> Bài 5: Hoạt động Vận dụng: Slide chọn trường (SGK Trang 14)
            </span>
            <button onclick="toggleSbtAnswer('sbt3_5')" id="btn-sbt3_5" class="px-3 py-1 bg-amber-500 hover:bg-amber-600 text-white font-bold rounded-lg text-xs transition flex items-center gap-1">
              <span>Xem lời giải</span> <i class="ph-bold ph-caret-down"></i>
            </button>
          </div>
          <p class="text-xs text-slate-700">
            <strong>Đề bài:</strong> Tạo bài trình chiếu về chủ đề "Chọn môi trường học tập sau khi kết thúc cấp THCS", với các nguồn thông tin mà em thu thập được.
          </p>
          <div id="sbt3_5" class="hidden p-3 bg-amber-50/80 rounded-lg border border-amber-200 text-xs md:text-sm space-y-2 text-slate-800">
            <p><strong>👉 Cấu trúc bài trình chiếu chuẩn tác giả gợi ý (SGV Trang 30):</strong></p>
            <ul class="list-disc list-inside space-y-1 text-slate-700">
              <li>Slide 1: Trang bìa (Tiêu đề, người trình bày, lớp).</li>
              <li>Slide 2: Mục tiêu học tập & Định hướng nghề nghiệp tương lai.</li>
              <li>Slide 3: Kế hoạch tìm kiếm và các nguồn thẩm quyền đã kiểm chứng (.edu.vn).</li>
              <li>Slide 4: Bảng so sánh 3 trường theo 4 tiêu chí chất lượng thông tin.</li>
              <li>Slide 5: Quyết định 3 nguyện vọng ưu tiên và kế hoạch hành động.</li>
              <li>Slide 6: Lời cảm ơn và danh mục tài liệu tham khảo.</li>
            </ul>
          </div>
        </div>

        <!-- BÀI 6: SGV mở rộng -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-slate-800 text-xs md:text-sm flex items-center gap-1.5 text-emerald-900">
              <i class="ph-bold ph-question"></i> Bài 6: Kiến thức mở rộng từ SGV (SGV Trang 30)
            </span>
            <button onclick="toggleSbtAnswer('sbt3_6')" id="btn-sbt3_6" class="px-3 py-1 bg-amber-500 hover:bg-amber-600 text-white font-bold rounded-lg text-xs transition flex items-center gap-1">
              <span>Xem lời giải</span> <i class="ph-bold ph-caret-down"></i>
            </button>
          </div>
          <p class="text-xs text-slate-700">
            <strong>Nội dung:</strong> Báo cáo 3 công khai theo Thông tư số 36/2017/TT-BGDĐT và vai trò tham vấn chuyên gia trong giải quyết vấn đề chọn trường.
          </p>
          <div id="sbt3_6" class="hidden p-3 bg-amber-50/80 rounded-lg border border-amber-200 text-xs md:text-sm space-y-2 text-slate-800">
            <p><strong>👉 Phân tích sư phạm chuyên sâu của tác giả (SGV Trang 30):</strong></p>
            <p class="text-slate-700 leading-relaxed">
              Thông tư 36 quy định mọi cơ sở giáo dục bắt buộc phải công khai 3 nội dung: 
              1. Cam kết chất lượng và chất lượng thực tế; 2. Điều kiện cơ sở vật chất, giáo viên; 3. Thu chi tài chính. 
              Ngoài ra, việc tham vấn chuyên gia (thầy cô giáo dạy Tin học, giáo viên chủ nhiệm lớp 9) là vô cùng cần thiết vì thầy cô có kinh nghiệm theo dõi năng lực học tập qua nhiều năm, giúp học sinh có cái nhìn khách quan và chính xác nhất.
            </p>
          </div>
        </div>
      </div>
    </section>

  </main>

  <!-- FOOTER -->
  <footer class="bg-slate-900 text-slate-400 py-8 px-4 text-xs border-t border-slate-800 mt-12">
    <div class="max-w-6xl mx-auto flex flex-col md:flex-row items-center justify-between gap-4">
      <div class="flex items-center gap-3">
        <div class="w-8 h-8 rounded-lg bg-emerald-600 text-white flex items-center justify-center font-bold text-base">
          VT
        </div>
        <div>
          <p class="font-bold text-white text-sm">Hệ sinh thái Giáo dục Số VietTeach</p>
          <p class="text-slate-500">Bài giảng số Tin học 9 • Chuẩn Công văn 5512/BGDĐT & GDPT 2018</p>
        </div>
      </div>
      <div class="flex items-center gap-4 text-slate-400">
        <a href="../../index.html#lop-09" class="hover:text-emerald-400 transition">Trang chủ Danh mục</a>
        <span>•</span>
        <a href="#sec-yccd" class="hover:text-emerald-400 transition">Lên đầu trang</a>
      </div>
    </div>
  </footer>

  <!-- JAVASCRIPT LOGIC -->
  <script>
    // 1. Progress Bar on Scroll
    window.addEventListener('scroll', () => {
      const winScroll = document.documentElement.scrollTop;
      const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
      const scrolled = (winScroll / height) * 100;
      document.getElementById('readProgressBar').style.width = scrolled + '%';
    });

    // 2. Fullscreen Toggle
    function toggleFullScreen() {
      if (!document.fullscreenElement) {
        document.documentElement.requestFullscreen().catch(() => {});
      } else {
        if (document.exitFullscreen) document.exitFullscreen();
      }
    }

    // 3. Audio Narration (Web Speech API)
    let isNarrating = false;
    let speechSynth = window.speechSynthesis;
    let utterThis = null;

    function toggleAudioNarration() {
      const btnText = document.getElementById('audioBtnText');
      if (isNarrating) {
        speechSynth.cancel();
        isNarrating = false;
        if (btnText) btnText.innerText = 'Đọc bài';
      } else {
        const textToRead = "Bài 3. Thực hành: Đánh giá chất lượng thông tin trong giải quyết vấn đề. Mục tiêu: Tìm kiếm thông tin trên Internet theo mục đích và 5 yêu cầu then chốt. Vận dụng 4 tiêu chí: tính mới, tính chính xác, tính đầy đủ và tính sử dụng được để đánh giá chất lượng thông tin tuyển sinh lớp 10, lập danh sách 3 nguyện vọng ưu tiên an toàn và khả thi.";
        utterThis = new SpeechSynthesisUtterance(textToRead);
        utterThis.lang = 'vi-VN';
        utterThis.rate = 0.95;
        utterThis.onend = () => {
          isNarrating = false;
          if (btnText) btnText.innerText = 'Đọc bài';
        };
        speechSynth.speak(utterThis);
        isNarrating = true;
        if (btnText) btnText.innerText = 'Dừng đọc';
      }
    }

    // 4. Toggle SBT Solutions
    function toggleSbtAnswer(id) {
      const el = document.getElementById(id);
      const btn = document.getElementById('btn-' + id);
      if (!el) return;
      if (el.classList.contains('hidden')) {
        el.classList.remove('hidden');
        if (btn) btn.innerHTML = '<span>Thu gọn</span> <i class="ph-bold ph-caret-up"></i>';
      } else {
        el.classList.add('hidden');
        if (btn) btn.innerHTML = '<span>Xem lời giải</span> <i class="ph-bold ph-caret-down"></i>';
      }
    }

    // 5. Warmup Quiz Check
    function checkWarmupAnswer(choice) {
      const feedback = document.getElementById('warmup-feedback');
      feedback.classList.remove('hidden');
      if (choice === 3) {
        feedback.className = "p-3 rounded-lg text-xs leading-relaxed bg-emerald-100 text-emerald-900 border border-emerald-300";
        feedback.innerHTML = "🎉 <strong>CHÍNH XÁC!</strong> Người có tư duy giải quyết vấn đề số thông thái luôn xác định mục đích rõ ràng, tìm kiếm nguồn tin thẩm quyền (.edu.vn) và dùng 4 tiêu chí cốt lõi để đánh giá chất lượng trước khi ra quyết định.";
      } else {
        feedback.className = "p-3 rounded-lg text-xs leading-relaxed bg-amber-100 text-amber-900 border border-amber-300";
        feedback.innerHTML = "⚠️ <strong>CHƯA TỐI ƯU!</strong> Phương án bạn chọn có nguy cơ dẫn đến thông tin giả mạo, lỗi thời hoặc không phù hợp năng lực bản thân. Hãy chọn phương án C để tìm hiểu quy trình chuẩn khoa học!";
      }
    }

    // 6. Kham Pha Tabs Switch
    function switchKhamPhaTab(tabIndex) {
      for (let i = 1; i <= 4; i++) {
        const btn = document.getElementById('kp-tab-' + i);
        const content = document.getElementById('kp-content-' + i);
        if (btn && content) {
          if (i === tabIndex) {
            btn.className = "px-3 py-2 rounded-lg tab-active transition";
            content.classList.remove('hidden');
          } else {
            btn.className = "px-3 py-2 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 transition";
            content.classList.add('hidden');
          }
        }
      }
    }

    // 7. LAB 1: Evaluator Simulator Logic
    function runEvaluatorSim() {
      const mockScore = parseFloat(document.getElementById('studentMockScore').value) || 37;
      
      // Calculate scores for 3 schools
      const s1_new = parseInt(document.getElementById('s1_new').value) || 5;
      const s1_acc = parseInt(document.getElementById('s1_acc').value) || 5;
      const s1_ful = parseInt(document.getElementById('s1_ful').value) || 5;
      const s1_use = parseInt(document.getElementById('s1_use').value) || 5;
      const s1_total = (s1_new + s1_acc + s1_ful + s1_use) * 5;
      document.getElementById('s1_score').innerText = s1_total + " / 100";

      const s2_new = parseInt(document.getElementById('s2_new').value) || 5;
      const s2_acc = parseInt(document.getElementById('s2_acc').value) || 5;
      const s2_ful = parseInt(document.getElementById('s2_ful').value) || 4;
      const s2_use = parseInt(document.getElementById('s2_use').value) || 5;
      const s2_total = (s2_new + s2_acc + s2_ful + s2_use) * 5;
      document.getElementById('s2_score').innerText = s2_total + " / 100";

      const s3_new = parseInt(document.getElementById('s3_new').value) || 4;
      const s3_acc = parseInt(document.getElementById('s3_acc').value) || 5;
      const s3_ful = parseInt(document.getElementById('s3_ful').value) || 4;
      const s3_use = parseInt(document.getElementById('s3_use').value) || 4;
      const s3_total = (s3_new + s3_acc + s3_ful + s3_use) * 5;
      document.getElementById('s3_score').innerText = s3_total + " / 100";

      // Render recommendation
      const recBox = document.getElementById('evaluator-recommendation');
      let strategy = "";
      if (mockScore >= 38.0) {
        strategy = `
          <div class="flex items-start gap-2">
            <i class="ph-bold ph-seal-check text-emerald-700 text-lg mt-0.5"></i>
            <div>
              <p class="font-bold text-emerald-900 text-xs md:text-sm">Chiến lược đề xuất: Phương án Nỗ lực Cao (Điểm thi thử: ${mockScore} đ)</p>
              <p class="text-xs text-slate-700">
                • <strong>Nguyện vọng 1: THPT Lê Xoay (Điểm chuẩn TB: 38.5)</strong> - Hoàn toàn trong tầm với, thế mạnh Toán - Tin phù hợp nguyện vọng.<br>
                • <strong>Nguyện vọng 2: THPT Nguyễn Viết Xuân (Điểm chuẩn TB: 34.5)</strong> - An toàn tuyệt đối (chênh lệch +${(mockScore - 34.5).toFixed(1)} điểm).<br>
                • <strong>Nguyện vọng 3: THPT Đội Cấn (Điểm chuẩn TB: 30.0)</strong> - Dự phòng chắc chắn đỗ.
              </p>
            </div>
          </div>
        `;
      } else if (mockScore >= 34.0) {
        strategy = `
          <div class="flex items-start gap-2">
            <i class="ph-bold ph-shield-check text-teal-700 text-lg mt-0.5"></i>
            <div>
              <p class="font-bold text-teal-900 text-xs md:text-sm">Chiến lược đề xuất: Phương án Bậc thang Cân bằng (Điểm thi thử: ${mockScore} đ)</p>
              <p class="text-xs text-slate-700">
                • <strong>Nguyện vọng 1: THPT Lê Xoay (38.5)</strong> - Thử thách mơ ước, cần bứt phá ôn tập thêm.<br>
                • <strong>Nguyện vọng 2: THPT Nguyễn Viết Xuân (34.5)</strong> - Điểm tựa then chốt vừa sức, khả năng đỗ rất cao.<br>
                • <strong>Nguyện vọng 3: THPT Đội Cấn (30.0)</strong> - Vùng đệm an toàn tuyệt đối, tránh rủi ro biến động đề thi.
              </p>
            </div>
          </div>
        `;
      } else {
        strategy = `
          <div class="flex items-start gap-2">
            <i class="ph-bold ph-warning-circle text-amber-700 text-lg mt-0.5"></i>
            <div>
              <p class="font-bold text-amber-900 text-xs md:text-sm">Chiến lược đề xuất: Phương án Phòng ngừa Rủi ro (Điểm thi thử: ${mockScore} đ)</p>
              <p class="text-xs text-slate-700">
                • Khuyến nghị: Nên đặt <strong>THPT Nguyễn Viết Xuân (34.5)</strong> làm NV1 và <strong>THPT Đội Cấn (30.0)</strong> làm NV2 để đảm bảo chắc chắn trúng tuyển trường công lập!
              </p>
            </div>
          </div>
        `;
      }
      recBox.innerHTML = strategy;
    }

    // 8. LAB 2: AI Prompting & Domain Validator Logic
    function setAiPrompt(idx) {
      const input = document.getElementById('aiInputPrompt');
      if (idx === 1) input.value = "Hãy cho biết tên các trường THPT gần Vĩnh Tường, Phú Thọ";
      if (idx === 2) input.value = "Điểm chuẩn 3 năm gần nhất các trường THPT tại Vĩnh Tường";
      if (idx === 3) input.value = "Trường THPT nào tại Vĩnh Tường có thế mạnh về Tin học và STEM?";
      executeAiPrompt();
    }

    function executeAiPrompt() {
      const prompt = document.getElementById('aiInputPrompt').value;
      const resBox = document.getElementById('aiResponseBox');
      resBox.innerHTML = '<span class="text-emerald-400 font-mono animate-pulse">🤖 Đang xử lý Prompt và truy vấn dữ liệu...</span>';
      
      setTimeout(() => {
        if (prompt.includes("Vĩnh Tường") || prompt.includes("trường")) {
          resBox.innerHTML = `
            <div class="space-y-1">
              <p class="text-emerald-300 font-bold">🤖 Phản hồi từ AI Assistant (Dữ liệu mô phỏng):</p>
              <table class="w-full text-left text-[10px] border border-slate-700 my-1">
                <tr class="bg-slate-700 text-white"><th class="p-1">Tên trường</th><th class="p-1">Vị trí</th><th class="p-1">Loại hình</th></tr>
                <tr><td class="p-1 font-semibold text-emerald-400">THPT Lê Xoay</td><td class="p-1">TT. Vĩnh Tường</td><td class="p-1">Công lập trọng điểm</td></tr>
                <tr><td class="p-1 font-semibold text-teal-400">THPT Nguyễn Viết Xuân</td><td class="p-1">Xã Đại Đồng</td><td class="p-1">Công lập</td></tr>
                <tr><td class="p-1 font-semibold text-amber-400">THPT Đội Cấn</td><td class="p-1">Xã Tam Phúc</td><td class="p-1">Công lập</td></tr>
              </table>
              <p class="text-[10px] text-slate-400">💡 <em>Lời khuyên sư phạm: AI đã hỗ trợ bạn khoanh vùng 3 trường lân cận. Bước tiếp theo hãy tra cứu website <code>phutho.edu.vn</code> để kiểm chứng điểm chuẩn chính thức!</em></p>
            </div>
          `;
        } else {
          resBox.innerHTML = `
            <p class="text-emerald-300 font-bold">🤖 Phản hồi AI:</p>
            <p class="text-slate-300">Yêu cầu tìm kiếm của bạn đã được tiếp nhận. Đề xuất: Hãy kết hợp thêm từ khoá tên tỉnh, năm học 2023-2024 để kết quả đạt tính mới cao nhất.</p>
          `;
        }
      }, 400);
    }

    function testDomainValidator() {
      const val = document.getElementById('domainSelect').value;
      const res = document.getElementById('domainAnalysisResult');
      if (val === 'phutho.edu.vn') {
        res.innerHTML = `
          <div class="text-emerald-800">
            <span class="font-bold flex items-center gap-1"><i class="ph-bold ph-shield-check text-emerald-600"></i> ĐỘ TIN CẬY: TUYỆT ĐỐI (100/100)</span>
            <p class="text-[11px] text-slate-600">Cơ quan: Sở Giáo dục và Đào tạo tỉnh Phú Thọ. Tên miền cấp 2 đặc quyền giáo dục (.edu.vn). Toàn bộ văn bản tuyển sinh có giá trị pháp lý cao nhất.</p>
          </div>
        `;
      } else if (val === 'thptlexoay.edu.vn') {
        res.innerHTML = `
          <div class="text-teal-800">
            <span class="font-bold flex items-center gap-1"><i class="ph-bold ph-check-circle text-teal-600"></i> ĐỘ TIN CẬY: RẤT CAO (95/100)</span>
            <p class="text-[11px] text-slate-600">Cơ quan: Trường THPT Lê Xoay. Tên miền giáo dục chính thức. Cung cấp báo cáo 3 công khai, thông tin đội ngũ và tổ hợp môn tự chọn.</p>
          </div>
        `;
      } else if (val === 'facebook.com') {
        res.innerHTML = `
          <div class="text-amber-800">
            <span class="font-bold flex items-center gap-1"><i class="ph-bold ph-warning text-amber-600"></i> ĐỘ TIN CẬY: CẦN THẨM ĐỊNH (40/100)</span>
            <p class="text-[11px] text-slate-600">Mạng xã hội tự do. Thông tin mang tính chủ quan của cá nhân, dễ có tin đồn thất thiệt, điểm chuẩn tự chế chưa kiểm chứng.</p>
          </div>
        `;
      } else if (val === 'tiktok.com') {
        res.innerHTML = `
          <div class="text-rose-800">
            <span class="font-bold flex items-center gap-1"><i class="ph-bold ph-warning-octagon text-rose-600"></i> ĐỘ TIN CẬY: THẤP (30/100)</span>
            <p class="text-[11px] text-slate-600">Nền tảng video giải trí. Nhiều nội dung giật gân, câu like, phóng đại hoặc cắt ghép không đầy đủ về cơ sở vật chất và học phí.</p>
          </div>
        `;
      } else {
        res.innerHTML = `
          <div class="text-red-800">
            <span class="font-bold flex items-center gap-1"><i class="ph-bold ph-x-circle text-red-600"></i> CẢNH BÁO NGUY HIỂM: TIN RÁC (10/100)</span>
            <p class="text-[11px] text-slate-600">Tên miền lạ (.xyz), trang tin nặc danh chứa mã độc quảng cáo hoặc thông tin tuyển sinh sai lệch nhằm trục lợi.</p>
          </div>
        `;
      }
    }

    // 9. Career Match Simulator Logic
    function updateCareerMatch() {
      const checkboxes = document.querySelectorAll('input[name="subject_choice"]:checked');
      const selected = Array.from(checkboxes).map(cb => cb.value);
      const matchBox = document.getElementById('careerMatchBox');
      
      let count = selected.length;
      let countText = `Đã chọn: ${count} môn (Chuẩn GDPT 2018 quy định chọn đúng 4 môn). `;
      
      let advice = "";
      if (selected.includes("vatli") && selected.includes("tinhoc")) {
        advice = "💡 <strong>Tương thích rất mạnh:</strong> Nhóm ngành Công nghệ thông tin, Khoa học máy tính, Kỹ thuật điện tử, Robot & Trí tuệ nhân tạo (Tổ hợp A00, A01).";
      } else if (selected.includes("hoahoc") && selected.includes("sinhhoc")) {
        advice = "💡 <strong>Tương thích rất mạnh:</strong> Nhóm ngành Y khoa, Dược học, Công nghệ sinh học, Nông nghiệp công nghệ cao (Tổ hợp B00).";
      } else if (selected.includes("diali") && selected.includes("ktpl")) {
        advice = "💡 <strong>Tương thích rất mạnh:</strong> Nhóm ngành Kinh tế, Luật thương mại, Quản trị kinh doanh, Ngoại giao và Du lịch (Tổ hợp C00, D01).";
      } else {
        advice = "💡 <strong>Tổ hợp liên ngành:</strong> Giúp phát triển tư duy toàn diện, phù hợp xét tuyển đánh giá năng lực hoặc học bạ.";
      }
      matchBox.innerHTML = `<span>${countText}</span><br>${advice}`;
    }

    // 10. Grade All Quizzes
    function gradeAllQuizzes() {
      let score = 0;
      let maxScore = 9; // 3 MC + 4 TF + 2 Fill-in

      // Part 1
      const q1 = document.querySelector('input[name="q1"]:checked');
      const q2 = document.querySelector('input[name="q2"]:checked');
      const q3 = document.querySelector('input[name="q3"]:checked');

      let q1_correct = q1 && q1.value === 'B';
      let q2_correct = q2 && q2.value === 'B';
      let q3_correct = q3 && q3.value === 'B';
      if (q1_correct) score++;
      if (q2_correct) score++;
      if (q3_correct) score++;

      // Part 2
      const tfa = document.querySelector('input[name="tf_a"]:checked');
      const tfb = document.querySelector('input[name="tf_b"]:checked');
      const tfc = document.querySelector('input[name="tf_c"]:checked');
      const tfd = document.querySelector('input[name="tf_d"]:checked');

      let tfa_correct = tfa && tfa.value === 'F';
      let tfb_correct = tfb && tfb.value === 'T';
      let tfc_correct = tfc && tfc.value === 'T';
      let tfd_correct = tfd && tfd.value === 'F';
      if (tfa_correct) score++;
      if (tfb_correct) score++;
      if (tfc_correct) score++;
      if (tfd_correct) score++;

      // Part 3
      const b1 = (document.getElementById('blank_1').value || '').trim().toLowerCase();
      const b2 = (document.getElementById('blank_2').value || '').trim().toLowerCase();
      const b3 = (document.getElementById('blank_3').value || '').trim().toLowerCase();

      let b1_ok = b1.includes('edu.vn');
      let b2_ok = b2.includes('sử dụng') || b2.includes('su dung');
      let b3_ok = b3.includes('bậc thang') || b3.includes('bac thang');

      if (b1_ok) { score++; document.getElementById('blank_1').className = "blank-input blank-correct"; }
      else { document.getElementById('blank_1').className = "blank-input blank-wrong"; }

      if (b2_ok) { score++; document.getElementById('blank_2').className = "blank-input blank-correct"; }
      else { document.getElementById('blank_2').className = "blank-input blank-wrong"; }

      if (b3_ok) { score++; document.getElementById('blank_3').className = "blank-input blank-correct"; }
      else { document.getElementById('blank_3').className = "blank-input blank-wrong"; }

      // Display summary
      const sumBox = document.getElementById('quizResultSummary');
      sumBox.classList.remove('hidden');
      sumBox.innerText = `Điểm của bạn: ${score} / ${maxScore} (${((score/maxScore)*10).toFixed(1)}/10)`;

      const detailBox = document.getElementById('quizDetailedFeedback');
      detailBox.classList.remove('hidden');
      detailBox.innerHTML = `
        <h4 class="font-bold text-slate-800">Bảng giải thích đáp án chi tiết:</h4>
        <ul class="list-disc list-inside space-y-1 text-slate-700">
          <li><strong>Câu 1:</strong> Đáp án B (.edu.vn là tên miền giáo dục chính thức của Sở GD&ĐT).</li>
          <li><strong>Câu 2:</strong> Đáp án B (Dữ liệu từ năm 2012 đã lỗi thời hơn 10 năm, vi phạm tính mới).</li>
          <li><strong>Câu 3:</strong> Đáp án B (Dùng AI để khoanh vùng rồi kiểm chứng lại với website chính thức).</li>
          <li><strong>Đúng/Sai a:</strong> SAI (Tính mới phải kiểm tra ngày đăng bài và mốc năm học áp dụng).</li>
          <li><strong>Đúng/Sai b:</strong> ĐÚNG (AI Chatbot tương tác bằng ngôn ngữ tự nhiên giúp khoanh vùng trường học).</li>
          <li><strong>Đúng/Sai c:</strong> ĐÚNG (Thiếu học phí vi phạm tính đầy đủ, gây gánh nặng tài chính).</li>
          <li><strong>Đúng/Sai d:</strong> SAI (Cần chọn theo chiến lược bậc thang để đảm bảo tính khả thi cao nhất).</li>
          <li><strong>Điền khuyết:</strong> .edu.vn | tính sử dụng được | bậc thang.</li>
        </ul>
      `;
    }

    function resetAllQuizzes() {
      document.querySelectorAll('input[type="radio"]').forEach(r => r.checked = false);
      ['blank_1', 'blank_2', 'blank_3'].forEach(id => {
        const el = document.getElementById(id);
        el.value = '';
        el.className = 'blank-input';
      });
      document.getElementById('quizResultSummary').classList.add('hidden');
      document.getElementById('quizDetailedFeedback').classList.add('hidden');
    }

    // Init simulators on load
    window.addEventListener('DOMContentLoaded', () => {
      runEvaluatorSim();
      testDomainValidator();
      updateCareerMatch();
    });
  </script>
</body>
</html>
'''

    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Successfully generated HTML: {out_file} ({len(html_content):,} bytes)")

if __name__ == "__main__":
    generate_lop09_bai03_html()
