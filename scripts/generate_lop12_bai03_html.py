# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 3: Một số thiết bị mạng thông dụng (Tin học 12 KNTT)
Bao gồm đầy đủ 8 mục sư phạm theo quy chuẩn VietTeach:
1. Yêu cầu cần đạt chuẩn GDPT 2018
2. Khởi động tương tác (Tình huống truyền dữ liệu vật lý và các thiết bị kết nối)
3. Khám phá kiến thức cốt lõi (Tabs trực quan: Hub vs Switch, Wireless Access Point, Router & Modem, Thực hành cáp RJ45 và Wi-Fi)
4. Sandbox tương tác:
   - Lab 1: Interactive Network Packet Transmission & Collision Domain Simulator (Mô phỏng xung đột tín hiệu Hub vs chuyển mạch Switch MAC thời gian thực)
   - Lab 2: Smart LAN & Wi-Fi Heatmap Architect (Mô phỏng lắp ghép kiến trúc mạng: Gia đình 2-3 tầng, Phòng máy trường học, Xe khách đường dài)
5. Hoạt động luyện tập (SGK Trang 20: Thiết bị mạng gia đình, Kết nối laptop qua mạng di động)
6. Vận dụng thực tế (Sơ đồ mạng trường học & Phân tích cơ chế Wi-Fi xe khách đường dài)
7. Đánh giá kiểm tra 3 định dạng trắc nghiệm (Chuẩn GDPT 2018) có chấm điểm tức thì
8. Hướng dẫn giải chi tiết toàn bộ bài tập SGK và SGV (sbt3_1 đến sbt3_7) với nút toggle ẩn/hiện đáp án tác giả
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

def generate_lop12_bai03_html():
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-12")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "bai-03-mot-so-thiet-bi-mang-thong-dung.html")

    html_content = '''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Môn Tin học 12 - Bài 3: Một số thiết bị mạng thông dụng | VietTeach</title>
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
    .tab-active { background-color: #0F5132 !important; color: #ffffff !important; }
    .blank-input {
      border-bottom: 2px solid #0F5132;
      background-color: #f0fdf4;
      padding: 2px 8px;
      font-weight: 700;
      color: #0F5132;
      border-radius: 4px;
      outline: none;
      text-align: center;
      min-width: 130px;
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
    .packet-pulse {
      animation: pulse-ring 1.5s infinite;
    }
    @keyframes pulse-ring {
      0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(220, 38, 38, 0.7); }
      70% { transform: scale(1); box-shadow: 0 0 0 10px rgba(220, 38, 38, 0); }
      100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(220, 38, 38, 0); }
    }
  </style>
</head>
<body class="bg-slate-50 text-slate-800 antialiased selection:bg-emerald-100 selection:text-emerald-900 min-h-screen flex flex-col">

  <!-- READING PROGRESS BAR -->
  <div class="fixed top-0 left-0 w-full h-1.5 bg-slate-200 z-50">
    <div id="readProgressBar" class="h-full bg-gradient-to-r from-emerald-600 via-teal-500 to-amber-500 w-0 transition-all duration-150"></div>
  </div>

  <!-- STICKY TOPBAR -->
  <header class="sticky top-0 z-40 bg-white/95 backdrop-blur-md border-b border-slate-200 shadow-sm">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
      <div class="flex items-center space-x-3">
        <a href="../../index.html" class="flex items-center space-x-2 text-emerald-800 hover:text-emerald-950 transition-colors">
          <div class="w-9 h-9 rounded-lg bg-emerald-800 text-white flex items-center justify-center font-bold text-lg shadow-sm">VT</div>
          <span class="font-extrabold text-lg tracking-tight hidden sm:inline">VietTeach</span>
        </a>
        <span class="text-slate-300">/</span>
        <a href="../../index.html#lop-12" class="text-xs font-semibold px-2 py-0.5 rounded-full bg-emerald-100 text-emerald-800">Lớp 12</a>
        <span class="text-slate-300">/</span>
        <span class="text-xs font-medium text-slate-600 truncate max-w-[200px] sm:max-w-md">Bài 3: Thiết bị mạng thông dụng</span>
      </div>

      <div class="flex items-center space-x-2 sm:space-x-4">
        <!-- Audio Narration Button -->
        <button id="audioNarrateBtn" onclick="toggleAudioNarration()" class="flex items-center space-x-1.5 px-3 py-1.5 text-xs font-semibold rounded-lg bg-emerald-50 text-emerald-800 border border-emerald-200 hover:bg-emerald-100 transition-all shadow-sm">
          <i id="audioIcon" class="ph ph-speaker-high text-base"></i>
          <span id="audioText" class="hidden md:inline">Đọc bài giảng</span>
        </button>

        <a href="bai-03-mot-so-thiet-bi-mang-thong-dung.docx" download class="hidden sm:flex items-center space-x-1 px-3 py-1.5 text-xs font-medium rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 transition-colors border border-slate-200">
          <i class="ph ph-file-doc text-base text-blue-600"></i>
          <span>Tải Word</span>
        </a>
        <a href="bai-03-mot-so-thiet-bi-mang-thong-dung.pptx" download class="hidden sm:flex items-center space-x-1 px-3 py-1.5 text-xs font-medium rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 transition-colors border border-slate-200">
          <i class="ph ph-presentation text-base text-amber-600"></i>
          <span>Tải Slide</span>
        </a>
      </div>
    </div>
  </header>

  <!-- MAIN CONTENT CONTAINER -->
  <main class="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-12">

    <!-- HERO HEADER -->
    <div class="rounded-2xl bg-gradient-to-br from-emerald-900 via-emerald-800 to-teal-950 text-white p-6 sm:p-10 shadow-xl relative overflow-hidden">
      <div class="absolute -right-10 -bottom-10 opacity-10 text-9xl pointer-events-none">
        <i class="ph ph-network"></i>
      </div>
      <div class="max-w-3xl space-y-4 relative z-10">
        <div class="flex flex-wrap items-center gap-2">
          <span class="px-3 py-1 rounded-full text-xs font-bold tracking-wider uppercase bg-amber-500 text-slate-950 shadow-sm">Chủ đề 2: Mạng máy tính & Internet</span>
          <span class="px-3 py-1 rounded-full text-xs font-medium bg-emerald-700/80 text-emerald-100 border border-emerald-600/50">Thời lượng: 2 tiết (90 phút)</span>
          <span class="px-3 py-1 rounded-full text-xs font-medium bg-emerald-700/80 text-emerald-100 border border-emerald-600/50">KNTT GDPT 2018</span>
        </div>
        <h1 class="text-2xl sm:text-4xl font-extrabold tracking-tight leading-tight">
          Bài 3: Một Số Thiết Bị Mạng Thông Dụng
        </h1>
        <p class="text-emerald-100 text-sm sm:text-base leading-relaxed">
          Khám phá nguyên lý hoạt động, cơ chế truyền gói tin và chức năng cốt lõi của 5 thiết bị mạng quan trọng: Hub, Switch, Wireless Access Point (WAP), Router và Modem; thực hành cắm cáp RJ45 và thiết lập kết nối Wi-Fi an toàn.
        </p>
        <div class="pt-2 flex flex-wrap gap-3 text-xs">
          <div class="flex items-center space-x-1.5 text-emerald-200 bg-emerald-950/50 px-3 py-1.5 rounded-lg border border-emerald-700/40">
            <i class="ph ph-check-circle text-amber-400 text-sm"></i>
            <span>So sánh miền xung đột Hub vs Switch</span>
          </div>
          <div class="flex items-center space-x-1.5 text-emerald-200 bg-emerald-950/50 px-3 py-1.5 rounded-lg border border-emerald-700/40">
            <i class="ph ph-check-circle text-amber-400 text-sm"></i>
            <span>Định tuyến IP Router & Điều chế Modem</span>
          </div>
          <div class="flex items-center space-x-1.5 text-emerald-200 bg-emerald-950/50 px-3 py-1.5 rounded-lg border border-emerald-700/40">
            <i class="ph ph-check-circle text-amber-400 text-sm"></i>
            <span>Mô phỏng xung đột mạng thời gian thực</span>
          </div>
        </div>
      </div>
    </div>

    <!-- QUICK NAV PILLS -->
    <nav class="flex items-center space-x-2 overflow-x-auto pb-2 border-b border-slate-200 text-xs font-semibold text-slate-600 scrollbar-none">
      <a href="#muc-tieu" class="px-3 py-1.5 rounded-lg bg-white border border-slate-200 hover:border-emerald-600 hover:text-emerald-800 transition-colors whitespace-nowrap">1. Mục tiêu</a>
      <a href="#khoi-dong" class="px-3 py-1.5 rounded-lg bg-white border border-slate-200 hover:border-emerald-600 hover:text-emerald-800 transition-colors whitespace-nowrap">2. Khởi động</a>
      <a href="#kham-pha" class="px-3 py-1.5 rounded-lg bg-white border border-slate-200 hover:border-emerald-600 hover:text-emerald-800 transition-colors whitespace-nowrap">3. Khám phá kiến thức</a>
      <a href="#sandbox" class="px-3 py-1.5 rounded-lg bg-white border border-slate-200 hover:border-emerald-600 hover:text-emerald-800 transition-colors whitespace-nowrap text-emerald-800 font-bold bg-emerald-50 border-emerald-300">4. Phòng Lab mô phỏng</a>
      <a href="#luyen-tap" class="px-3 py-1.5 rounded-lg bg-white border border-slate-200 hover:border-emerald-600 hover:text-emerald-800 transition-colors whitespace-nowrap">5. Luyện tập</a>
      <a href="#van-dung" class="px-3 py-1.5 rounded-lg bg-white border border-slate-200 hover:border-emerald-600 hover:text-emerald-800 transition-colors whitespace-nowrap">6. Vận dụng</a>
      <a href="#trac-nghiem" class="px-3 py-1.5 rounded-lg bg-white border border-slate-200 hover:border-emerald-600 hover:text-emerald-800 transition-colors whitespace-nowrap">7. Đánh giá trắc nghiệm</a>
      <a href="#huong-dan-giai" class="px-3 py-1.5 rounded-lg bg-white border border-slate-200 hover:border-emerald-600 hover:text-emerald-800 transition-colors whitespace-nowrap text-amber-700 bg-amber-50 border-amber-200">8. Lời giải SGK & SGV</a>
    </nav>

    <!-- SECTION 1: MỤC TIÊU BÀI HỌC (YÊU CẦU CẦN ĐẠT) -->
    <section id="muc-tieu" class="space-y-4 scroll-mt-20">
      <div class="flex items-center space-x-2 text-emerald-800">
        <i class="ph ph-target text-2xl"></i>
        <h2 class="text-xl font-bold tracking-tight">1. Yêu Cầu Cần Đạt (Mục Tiêu Bài Học Chuẩn GDPT 2018)</h2>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
        <!-- Về Kiến thức -->
        <div class="study-card bg-white p-6 rounded-xl border border-slate-200 shadow-sm space-y-3">
          <div class="w-10 h-10 rounded-lg bg-emerald-100 text-emerald-800 flex items-center justify-center font-bold text-lg">
            <i class="ph ph-book-open-text"></i>
          </div>
          <h3 class="text-base font-bold text-slate-900">Về Kiến Thức</h3>
          <ul class="text-xs text-slate-600 space-y-2 list-disc list-inside leading-relaxed">
            <li>Nêu được chức năng chính của 5 thiết bị mạng thông dụng: <strong>Hub, Switch, WAP, Router, Modem</strong>.</li>
            <li>Phân biệt cơ chế truyền broadcast của Hub và chuyển mạch điểm-điểm theo MAC của Switch.</li>
            <li>Hiểu vai trò của WAP trong việc mở rộng mạng LAN có dây sang sóng vô tuyến không dây (Wi-Fi).</li>
            <li>Nắm vững nguyên lý định tuyến IP của Router và điều chế tín hiệu của Modem.</li>
          </ul>
        </div>

        <!-- Về Năng lực -->
        <div class="study-card bg-white p-6 rounded-xl border border-slate-200 shadow-sm space-y-3">
          <div class="w-10 h-10 rounded-lg bg-blue-100 text-blue-800 flex items-center justify-center font-bold text-lg">
            <i class="ph ph-gear"></i>
          </div>
          <h3 class="text-base font-bold text-slate-900">Về Năng Lực</h3>
          <ul class="text-xs text-slate-600 space-y-2 list-disc list-inside leading-relaxed">
            <li><strong>NLa:</strong> Thao tác cắm cáp mạng RJ45 chuẩn xác; quét sóng, nhập mật khẩu kết nối Wi-Fi trên Windows/Android/iOS.</li>
            <li><strong>NLc:</strong> Đề xuất giải pháp và thiết kế sơ đồ mạng tối ưu cho gia đình nhiều tầng hoặc phòng thực hành trường học.</li>
            <li><strong>Năng lực tự học:</strong> Quan sát, nhận diện các cổng LAN/WAN trên thiết bị thực tế tại nhà và trường học.</li>
          </ul>
        </div>

        <!-- Về Phẩm chất -->
        <div class="study-card bg-white p-6 rounded-xl border border-slate-200 shadow-sm space-y-3">
          <div class="w-10 h-10 rounded-lg bg-amber-100 text-amber-800 flex items-center justify-center font-bold text-lg">
            <i class="ph ph-shield-check"></i>
          </div>
          <h3 class="text-base font-bold text-slate-900">Về Phẩm Chất</h3>
          <ul class="text-xs text-slate-600 space-y-2 list-disc list-inside leading-relaxed">
            <li><strong>Chăm chỉ:</strong> Tỉ mỉ, cẩn trọng khi thực hành cắm giắc mạng vật lý, đảm bảo an toàn thiết bị.</li>
            <li><strong>Trách nhiệm:</strong> Có ý thức bảo vệ tài sản mạng dùng chung, bảo mật mật khẩu Wi-Fi nội bộ.</li>
            <li><strong>Hợp tác:</strong> Tích cực thảo luận nhóm để cùng nhau phân tích và gỡ rối sự cố kết nối mạng.</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- SECTION 2: KHỞI ĐỘNG TƯƠNG TÁC -->
    <section id="khoi-dong" class="space-y-4 scroll-mt-20">
      <div class="flex items-center space-x-2 text-emerald-800">
        <i class="ph ph-lightning text-2xl text-amber-500"></i>
        <h2 class="text-xl font-bold tracking-tight">2. Khởi Động: Dữ Liệu Di Chuyển Như Thế Nào Trên Mạng?</h2>
      </div>

      <div class="bg-white p-6 sm:p-8 rounded-2xl border border-slate-200 shadow-sm space-y-6">
        <div class="flex flex-col lg:flex-row gap-6 items-start">
          <div class="flex-1 space-y-4">
            <p class="text-sm text-slate-700 leading-relaxed">
              Dữ liệu số (văn bản, âm thanh, video) trên đường truyền mạng được mang bởi các tín hiệu vật lý: <strong>dao động điện thế</strong> trong mạng cục bộ cáp đồng (LAN), <strong>sóng vô tuyến điện</strong> trong không gian (Wi-Fi, 4G/5G), hoặc <strong>xung ánh sáng</strong> phản xạ toàn phần trong sợi cáp quang xuyên lục địa.
            </p>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
              <span class="text-xs font-bold uppercase tracking-wider text-emerald-800 flex items-center space-x-1">
                <i class="ph ph-question text-base text-amber-600"></i>
                <span>Tình huống thảo luận mở đầu (SGK Trang 14):</span>
              </span>
              <p class="text-xs text-slate-700 leading-relaxed font-medium">
                "Ngoài máy tính, điện thoại (thiết bị đầu cuối) và dây cáp, vì sao bắt buộc phải có các thiết bị kết nối như Hub, Switch, Wireless Access Point, Router và Modem? Thiết bị nào giúp dữ liệu không bị va chạm, và thiết bị nào giúp ta kết nối đến các máy chủ ở nửa bên kia bán cầu Trái Đất?"
              </p>
            </div>
          </div>

          <div class="w-full lg:w-96 p-4 rounded-xl bg-emerald-50/60 border border-emerald-200 space-y-3">
            <span class="text-xs font-bold text-emerald-950 flex items-center space-x-1">
              <i class="ph ph-lightbulb text-amber-600 text-base"></i>
              <span>Góc nhìn tác giả SGV:</span>
            </span>
            <p class="text-xs text-emerald-900 leading-relaxed">
              Trên mạng phân định rõ 2 nhóm: <strong>Thiết bị đầu cuối</strong> (lưu trữ và xử lý thông tin) và <strong>Thiết bị kết nối</strong> (chuyển tiếp dữ liệu). Thiết bị kết nối không quan tâm ý nghĩa nội dung của dữ liệu, chúng chỉ đảm bảo gói tin được truyền đi đúng cổng, đúng hướng, nhanh chóng và không bị xung đột.
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 3: KHÁM PHÁ KIẾN THỨC CỐT LÕI (TABS) -->
    <section id="kham-pha" class="space-y-6 scroll-mt-20">
      <div class="flex items-center space-x-2 text-emerald-800">
        <i class="ph ph-compass text-2xl"></i>
        <h2 class="text-xl font-bold tracking-tight">3. Khám Phá Kiến Thức Cốt Lõi: 5 Thiết Bị Mạng Quan Trọng</h2>
      </div>

      <!-- TABS CONTROLLER -->
      <div class="flex flex-wrap gap-2 p-1.5 bg-slate-200/70 rounded-xl max-w-fit">
        <button onclick="switchTab('tab-hub-switch')" id="btn-tab-hub-switch" class="tab-btn tab-active px-4 py-2 rounded-lg text-xs font-bold transition-all shadow-sm">
          1. Hub & Switch (Miền xung đột)
        </button>
        <button onclick="switchTab('tab-wap')" id="btn-tab-wap" class="tab-btn px-4 py-2 rounded-lg text-xs font-bold text-slate-700 hover:text-slate-950 transition-all">
          2. Wireless Access Point (WAP)
        </button>
        <button onclick="switchTab('tab-router-modem')" id="btn-tab-router-modem" class="tab-btn px-4 py-2 rounded-lg text-xs font-bold text-slate-700 hover:text-slate-950 transition-all">
          3. Router & Modem
        </button>
        <button onclick="switchTab('tab-thuc-hanh')" id="btn-tab-thuc-hanh" class="tab-btn px-4 py-2 rounded-lg text-xs font-bold text-slate-700 hover:text-slate-950 transition-all">
          4. Thực hành kết nối cáp & Wi-Fi
        </button>
      </div>

      <!-- TAB 1: HUB VÀ SWITCH -->
      <div id="tab-hub-switch" class="tab-pane space-y-6">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <!-- Hub Card -->
          <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
            <div class="flex items-center justify-between">
              <span class="px-2.5 py-1 rounded-md text-xs font-bold bg-amber-100 text-amber-900 border border-amber-200">Bộ chia tín hiệu</span>
              <span class="text-xs font-semibold text-slate-400">Hình thức: Giống switch</span>
            </div>
            <h3 class="text-lg font-bold text-slate-900">Hub (Bộ Tập Trung Tín Hiệu)</h3>
            <p class="text-xs text-slate-600 leading-relaxed">
              Khi một máy tính gửi dữ liệu qua một cổng của Hub, tín hiệu điện sẽ được <strong>khuếch đại và phát tán (broadcast) ra tất cả các cổng còn lại</strong>.
            </p>
            <div class="p-3.5 rounded-xl bg-rose-50 border border-rose-200 space-y-1.5">
              <div class="text-xs font-bold text-rose-800 flex items-center space-x-1">
                <i class="ph ph-warning-octagon text-base"></i>
                <span>Nguy cơ xung đột tín hiệu (Collision Domain):</span>
              </div>
              <p class="text-xs text-rose-900 leading-relaxed">
                Toàn bộ các cổng của Hub nằm chung trong <strong>1 miền xung đột duy nhất</strong>. Nếu 2 máy tính đồng thời gửi tín hiệu, xung điện sẽ va chạm nhau làm hỏng gói tin. Các máy phải chờ một khoảng thời gian ngẫu nhiên rồi phát lại, gây suy giảm tốc độ mạng nghiêm trọng khi có đông máy.
              </p>
            </div>
            <div class="text-xs text-slate-600">
              <span class="font-semibold text-slate-800">Phù hợp:</span> Mạng gia đình cực nhỏ (2 - 3 máy) vì chi phí sản xuất rẻ hơn.
            </div>
          </div>

          <!-- Switch Card -->
          <div class="bg-white p-6 rounded-2xl border border-emerald-300 shadow-sm space-y-4 relative overflow-hidden">
            <div class="absolute top-0 right-0 w-24 h-24 bg-emerald-100 rounded-bl-full -z-0 opacity-40"></div>
            <div class="flex items-center justify-between relative z-10">
              <span class="px-2.5 py-1 rounded-md text-xs font-bold bg-emerald-100 text-emerald-900 border border-emerald-300">Bộ chuyển mạch</span>
              <span class="text-xs font-bold text-emerald-700">Chuẩn mực LAN hiện đại</span>
            </div>
            <h3 class="text-lg font-bold text-slate-900 relative z-10">Switch (Bộ Chuyển Mạch Thông Minh)</h3>
            <p class="text-xs text-slate-600 leading-relaxed relative z-10">
              Switch đọc <strong>địa chỉ MAC đích</strong> trong khung dữ liệu (Frame), tra cứu bảng định vị cổng (MAC Table) và <strong>chỉ thiết lập kênh truyền tạm thời giữa 2 cổng kết nối</strong> (máy gửi và máy nhận), sau đó tự động giải phóng kênh truyền.
            </p>
            <div class="p-3.5 rounded-xl bg-emerald-50 border border-emerald-200 space-y-1.5 relative z-10">
              <div class="text-xs font-bold text-emerald-800 flex items-center space-x-1">
                <i class="ph ph-check-circle text-base"></i>
                <span>Triệt tiêu xung đột (Isolated Collision Domains):</span>
              </div>
              <p class="text-xs text-emerald-900 leading-relaxed">
                Mỗi cổng của switch là một <strong>miền xung đột độc lập</strong>. Tín hiệu giữa máy A và máy B truyền hoàn toàn tách biệt, không can nhiễu đến cuộc truyền giữa máy C và máy D ở các cổng khác.
              </p>
            </div>
            <div class="text-xs text-slate-600 relative z-10">
              <span class="font-semibold text-slate-800">Phù hợp:</span> Mạng trường học, công ty, trung tâm dữ liệu với hàng chục, hàng trăm máy tính; phối hợp mạng phân tầng (Hình 3.2 SGK).
            </div>
          </div>
        </div>

        <!-- Callout so sánh chi tiết -->
        <div class="p-5 bg-white rounded-xl border border-slate-200 shadow-sm">
          <h4 class="text-xs font-bold text-slate-800 uppercase tracking-wider mb-3 flex items-center space-x-1.5">
            <i class="ph ph-table text-emerald-700 text-base"></i>
            <span>Bảng So Sánh Kỹ Thuật Hub vs Switch (SGV Trang 33 - 34)</span>
          </h4>
          <div class="overflow-x-auto">
            <table class="w-full text-xs text-left border-collapse">
              <thead>
                <tr class="bg-slate-100 border-b border-slate-200 text-slate-700">
                  <th class="p-2.5 font-bold">Đặc tính kỹ thuật</th>
                  <th class="p-2.5 font-bold text-amber-800">Bộ chia tín hiệu (Hub)</th>
                  <th class="p-2.5 font-bold text-emerald-800">Bộ chuyển mạch (Switch)</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100 text-slate-600">
                <tr>
                  <td class="p-2.5 font-semibold text-slate-800">Cơ chế chuyển tiếp</td>
                  <td class="p-2.5">Phát tán (broadcast) đến tất cả các cổng</td>
                  <td class="p-2.5 font-medium text-emerald-800">Chuyển tiếp chính xác theo địa chỉ MAC cổng đích</td>
                </tr>
                <tr>
                  <td class="p-2.5 font-semibold text-slate-800">Miền xung đột (Collision Domain)</td>
                  <td class="p-2.5 text-rose-700 font-semibold">1 miền xung đột duy nhất cho tất cả các cổng</td>
                  <td class="p-2.5 text-emerald-700 font-semibold">Mỗi cổng là 1 miền xung đột độc lập</td>
                </tr>
                <tr>
                  <td class="p-2.5 font-semibold text-slate-800">Băng thông chia sẻ</td>
                  <td class="p-2.5">Chia sẻ băng thông (100 Mbps chia đều cho N máy)</td>
                  <td class="p-2.5 font-medium text-emerald-800">Băng thông chuyên dụng cho từng cổng (Full Duplex)</td>
                </tr>
                <tr>
                  <td class="p-2.5 font-semibold text-slate-800">Hiệu năng khi nhiều máy truyền</td>
                  <td class="p-2.5 text-rose-700">Rất kém, nghẽn mạng do xung đột liên tục</td>
                  <td class="p-2.5 text-emerald-700 font-semibold">Rất cao, nhiều cặp máy truyền nhận song song</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>

      <!-- TAB 2: WAP -->
      <div id="tab-wap" class="tab-pane hidden space-y-6">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6 items-start">
          <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
            <span class="px-2.5 py-1 rounded-md text-xs font-bold bg-teal-100 text-teal-900 border border-teal-200">Điểm truy cập không dây</span>
            <h3 class="text-lg font-bold text-slate-900">Wireless Access Point (WAP / AP)</h3>
            <p class="text-xs text-slate-600 leading-relaxed">
              <strong>Wi-Fi</strong> (viết tắt của <em>Wireless Fidelity</em>) là bộ tiêu chuẩn kỹ thuật truyền dữ liệu bằng sóng vô tuyến điện trong mạng cục bộ (thuộc nhóm chuẩn <strong>IEEE 802.11</strong>).
            </p>
            <p class="text-xs text-slate-600 leading-relaxed">
              <strong>WAP</strong> là thiết bị (trạm) thu phát sóng Wi-Fi, đóng vai trò làm đầu mối kết nối tất cả các thiết bị đầu cuối không dây (smartphone, laptop, máy tính bảng) vào mạng LAN có dây.
            </p>
            <div class="p-4 rounded-xl bg-teal-50 border border-teal-200 space-y-2">
              <span class="text-xs font-bold text-teal-900">Bản chất kỹ thuật:</span>
              <p class="text-xs text-teal-800 leading-relaxed">
                Có thể coi WAP như một <strong>"Switch không dây"</strong>. Thay vì dùng các sợi cáp mạng UTP cắm vào từng cổng, WAP phát sóng điện từ trong không gian để các thiết bị hỗ trợ Wi-Fi kết nối trực tiếp, giúp mở rộng phạm vi địa lý của mạng LAN mà không tốn công kéo cáp.
              </p>
            </div>
          </div>

          <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
            <h4 class="text-sm font-bold text-slate-900 flex items-center space-x-2">
              <i class="ph ph-broadcast text-emerald-700 text-lg"></i>
              <span>Phân loại và Đặc điểm thiết kế của WAP</span>
            </h4>
            <div class="space-y-3 text-xs text-slate-600">
              <div class="p-3 rounded-lg bg-slate-50 border border-slate-200">
                <span class="font-bold text-slate-800 block mb-1">• WAP có anten ngoài:</span>
                Thường có 2 - 8 râu anten xoay được, định hướng sóng tốt, thường thấy trên các thiết bị đặt trên bàn hoặc gắn góc tường.
              </div>
              <div class="p-3 rounded-lg bg-slate-50 border border-slate-200">
                <span class="font-bold text-slate-800 block mb-1">• WAP có anten ngầm tích hợp (Hình 3.3 SGK):</span>
                Thiết kế hình đĩa tròn hoặc hộp vuông thẩm mỹ gắn ốp trần phòng học, hội trường hoặc hành lang khách sạn. Anten thiết kế phát sóng 360 độ tỏa đều xuống bên dưới.
              </div>
              <div class="p-3 rounded-lg bg-amber-50 border border-amber-200 text-amber-900">
                <span class="font-bold block mb-1">• Giới hạn chịu tải đồng thời:</span>
                Mỗi bộ phát WAP dân dụng thường chỉ hỗ trợ ổn định <strong>20 - 30 kết nối đồng thời</strong>. Trong môi trường hội trường hoặc phòng máy 50 người, cần sử dụng WAP chuyên dụng (High Density AP) hoặc hệ thống Mesh Wi-Fi để tránh nghẽn sóng.
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- TAB 3: ROUTER VÀ MODEM -->
      <div id="tab-router-modem" class="tab-pane hidden space-y-6">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <!-- Router Card -->
          <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
            <span class="px-2.5 py-1 rounded-md text-xs font-bold bg-indigo-100 text-indigo-900 border border-indigo-200">Bộ định tuyến</span>
            <h3 class="text-lg font-bold text-slate-900">Router (Bộ Định Tuyến Gói Tin)</h3>
            <p class="text-xs text-slate-600 leading-relaxed">
              Router là thiết bị mạng hoạt động ở tầng mạng (Network Layer), có nhiệm vụ <strong>kết nối các mạng LAN khác nhau qua mạng viễn thông diện rộng (WAN / Internet)</strong>.
            </p>
            <div class="space-y-2 text-xs text-slate-700">
              <div class="p-2.5 rounded-lg bg-slate-50 border border-slate-200">
                <strong>Cổng LAN & Cổng WAN:</strong> Mỗi router có các cổng LAN kết nối vào mạng nội bộ và cổng WAN kết nối ra nhà cung cấp dịch vụ Internet (ISP).
              </div>
              <div class="p-2.5 rounded-lg bg-slate-50 border border-slate-200">
                <strong>Ý nghĩa "Định tuyến" (Routing):</strong> Nghĩa là <em>chọn đường đi</em>. Khi nhận được gói tin, router đọc địa chỉ IP đích và tra cứu bảng định tuyến để quyết định chuyển tiếp qua cổng WAN nào tối ưu nhất qua hàng loạt router trung gian (Hình 3.4 SGK).
              </div>
            </div>
            <p class="text-xs text-slate-500 italic">
              * Không thể dùng Hub hay Switch để nối hai mạng LAN cách nhau hàng nghìn km vì Hub/Switch chỉ nhận diện địa chỉ MAC cục bộ, không thể định tuyến qua Internet.
            </p>
          </div>

          <!-- Modem Card -->
          <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
            <span class="px-2.5 py-1 rounded-md text-xs font-bold bg-purple-100 text-purple-900 border border-purple-200">Bộ điều chế / giải điều chế</span>
            <h3 class="text-lg font-bold text-slate-900">Modem (Bộ Chuyển Đổi Tín Hiệu)</h3>
            <p class="text-xs text-slate-600 leading-relaxed">
              Tín hiệu trong máy tính là <strong>tín hiệu số (Digital: 0 và 1)</strong>, trong khi đường truyền viễn thông đường dài bên ngoài sử dụng <strong>tín hiệu tương tự (Analog) hoặc xung quang</strong>.
            </p>
            <div class="p-3.5 rounded-xl bg-purple-50 border border-purple-200 space-y-2 text-xs text-purple-900">
              <span class="font-bold">Nguồn gốc tên gọi Modem:</span>
              <p class="leading-relaxed">
                <strong>MOdulation</strong> (Điều chế: Chuyển đổi tín hiệu số máy tính -> tín hiệu tương tự/quang để phát lên đường truyền) + <strong>DEModulation</strong> (Giải điều chế: Chuyển ngược lại tín hiệu từ đường truyền về tín hiệu số cho máy tính).
              </p>
            </div>
            <div class="space-y-1 text-xs text-slate-600">
              <span class="font-bold text-slate-800">Các loại Modem phổ biến:</span>
              <ul class="list-disc list-inside space-y-0.5">
                <li><strong>Modem cáp thoại (Dial-up / ADSL):</strong> Dùng dây điện thoại đồng cũ.</li>
                <li><strong>Modem quang (GPON/AON):</strong> Chuyển đổi số sang xung ánh sáng cáp quang.</li>
                <li><strong>Modem GSM (3G/4G/5G):</strong> Có khe cắm SIM kết nối qua trạm phát sóng di động BTS.</li>
              </ul>
            </div>
          </div>
        </div>

        <!-- Thiết bị All in one -->
        <div class="p-5 bg-gradient-to-r from-emerald-50 to-teal-50 rounded-xl border border-emerald-200 text-xs text-emerald-950 space-y-2">
          <div class="font-bold text-sm flex items-center space-x-1.5 text-emerald-900">
            <i class="ph ph-cpu text-lg"></i>
            <span>Thiết bị tích hợp đa năng trong gia đình: Modem Router Wi-Fi "All-in-One"</span>
          </div>
          <p class="leading-relaxed">
            Trước đây, Modem và Router là hai thiết bị phần cứng tách rời nhau (Hình 3.6 SGK). Ngày nay, các nhà mạng (Viettel, VNPT, FPT) đều cung cấp thiết bị tích hợp đa năng bao gồm: <strong>Modem quang + Router định tuyến + Switch 4 cổng LAN + Bộ phát Wi-Fi (WAP)</strong> gói gọn trong 1 thiết bị duy nhất với 2 hoặc 4 râu anten.
          </p>
        </div>
      </div>

      <!-- TAB 4: THỰC HÀNH CÁP RJ45 VÀ WI-FI -->
      <div id="tab-thuc-hanh" class="tab-pane hidden space-y-6">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <!-- Cáp RJ45 -->
          <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
            <div class="flex items-center space-x-2 text-emerald-800">
              <i class="ph ph-plugs text-xl"></i>
              <h3 class="text-base font-bold text-slate-900">Nhiệm vụ 1: Kết nối bằng cáp tín hiệu UTP RJ45</h3>
            </div>
            <p class="text-xs text-slate-600 leading-relaxed">
              Mạng LAN có dây sử dụng cáp mạng UTP gồm <strong>4 đôi dây xoắn</strong> và đầu cắm chuẩn <strong>RJ45</strong> (Hình 3.8 SGK).
            </p>
            <div class="space-y-2 text-xs text-slate-700">
              <div class="flex items-start space-x-2">
                <span class="w-5 h-5 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center font-bold text-xs shrink-0">1</span>
                <span>Quan sát cổng RJ45 trên máy tính để bàn (PC) hoặc laptop và cổng LAN trên Switch/Router.</span>
              </div>
              <div class="flex items-start space-x-2">
                <span class="w-5 h-5 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center font-bold text-xs shrink-0">2</span>
                <span>Hướng lẫy nhựa của giắc cắm vào đúng rãnh của cổng, đẩy nhẹ đến khi nghe tiếng <strong>"tách"</strong> báo hiệu đã vào ngàm khóa an toàn.</span>
              </div>
              <div class="flex items-start space-x-2">
                <span class="w-5 h-5 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center font-bold text-xs shrink-0">3</span>
                <span>Kiểm tra đèn LED trạng thái tại cổng mạng: Đèn sáng xanh/vàng nhấp nháy báo hiệu kết nối vật lý và đường truyền logic đã sẵn sàng.</span>
              </div>
            </div>
          </div>

          <!-- Kết nối Wi-Fi -->
          <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
            <div class="flex items-center space-x-2 text-emerald-800">
              <i class="ph ph-wifi-high text-xl"></i>
              <h3 class="text-base font-bold text-slate-900">Nhiệm vụ 2: Kết nối không dây qua sóng Wi-Fi</h3>
            </div>
            <p class="text-xs text-slate-600 leading-relaxed">
              Quy trình kết nối trên các hệ điều hành Windows, Android và iOS tương tự nhau gồm 2 bước cơ bản:
            </p>
            <div class="space-y-2 text-xs text-slate-700">
              <div class="flex items-start space-x-2">
                <span class="w-5 h-5 rounded-full bg-teal-100 text-teal-800 flex items-center justify-center font-bold text-xs shrink-0">1</span>
                <div>
                  <strong>Bước 1. Dò quét SSID:</strong> Bật Wi-Fi, chọn biểu tượng sóng mạng trên thanh Taskbar (Windows) hoặc Trung tâm điều khiển (Android, iOS) để mở danh sách các trạm phát gần đó.
                </div>
              </div>
              <div class="flex items-start space-x-2">
                <span class="w-5 h-5 rounded-full bg-teal-100 text-teal-800 flex items-center justify-center font-bold text-xs shrink-0">2</span>
                <div>
                  <strong>Bước 2. Xác thực và kết nối:</strong> Nhấp chọn tên mạng (SSID), nếu mạng có biểu tượng ổ khóa bảo mật -> nhập đúng mật khẩu Wi-Fi (Security Key) rồi nhấn <em>Connect / Kết nối</em>.
                </div>
              </div>
              <div class="p-3 rounded-lg bg-slate-50 border border-slate-200 text-slate-600 mt-2">
                <span class="font-bold text-slate-800">Tính năng tiện ích:</span> Đánh dấu vào ô <em>"Connect automatically"</em> (Windows) hoặc bật thanh trượt <em>"Tự động kết nối lại"</em> (Android/iOS) để thiết bị tự động gia nhập mạng trong các lần sau mà không cần hỏi lại.
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 4: VIRTUAL SANDBOXES -->
    <section id="sandbox" class="space-y-8 scroll-mt-20">
      <div class="flex items-center justify-between">
        <div class="flex items-center space-x-2 text-emerald-800">
          <i class="ph ph-flask text-2xl text-amber-500"></i>
          <h2 class="text-xl font-bold tracking-tight">4. Phòng Thí Nghiệm Mạng Tương Tác (Virtual Sandboxes)</h2>
        </div>
        <span class="text-xs font-bold px-3 py-1 bg-emerald-100 text-emerald-900 rounded-full border border-emerald-300 hidden sm:inline">Phát triển bởi VietTeach Labs</span>
      </div>

      <!-- LAB 1: PACKET COLLISION SIMULATOR -->
      <div class="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
        <div class="bg-slate-900 text-white p-4 sm:p-5 flex flex-wrap items-center justify-between gap-4">
          <div class="flex items-center space-x-2">
            <span class="w-3 h-3 rounded-full bg-rose-500 inline-block"></span>
            <span class="w-3 h-3 rounded-full bg-amber-500 inline-block"></span>
            <span class="w-3 h-3 rounded-full bg-emerald-500 inline-block"></span>
            <span class="font-bold text-sm tracking-wide ml-2 text-slate-200">LAB 1: Mô Phỏng Đường Truyền Gói Tin & Xung Đột Tín Hiệu (Hub vs Switch)</span>
          </div>
          <div class="flex items-center space-x-2 text-xs">
            <span class="text-slate-400">Thiết bị trung tâm:</span>
            <select id="deviceSelector" onchange="changeDeviceMode()" class="bg-slate-800 text-amber-400 font-bold border border-slate-700 rounded-lg px-3 py-1 outline-none">
              <option value="hub">BỘ CHIA TÍN HIỆU (HUB)</option>
              <option value="switch" selected>BỘ CHUYỂN MẠCH (SWITCH)</option>
            </select>
          </div>
        </div>

        <div class="p-6 space-y-6">
          <div class="text-xs text-slate-600 leading-relaxed">
            Thử nghiệm trực tiếp sự khác biệt giữa cơ chế chuyển tiếp của Hub và Switch. Nhấn nút <strong>"Gửi đồng thời 2 luồng"</strong> để quan sát hiện tượng va chạm sóng tín hiệu (Collision) trong Hub khiến toàn bộ gói tin bị phá hủy, so với khả năng chuyển tiếp mượt mà đồng thời của Switch!
          </div>

          <!-- Canvas / Diagram Area -->
          <div class="relative bg-slate-950 rounded-xl p-6 min-h-[300px] flex flex-col justify-between items-center overflow-hidden border border-slate-800">
            <!-- Top PCs -->
            <div class="w-full flex justify-around relative z-10">
              <div id="pc1" class="w-24 p-2.5 rounded-xl bg-slate-800 border-2 border-slate-600 text-center text-white transition-all shadow-md">
                <i class="ph ph-desktop text-2xl text-emerald-400"></i>
                <div class="text-xs font-bold mt-1">PC 1 (Port 1)</div>
                <div class="text-[10px] text-slate-400">MAC: 00:1A</div>
              </div>
              <div id="pc2" class="w-24 p-2.5 rounded-xl bg-slate-800 border-2 border-slate-600 text-center text-white transition-all shadow-md">
                <i class="ph ph-desktop text-2xl text-blue-400"></i>
                <div class="text-xs font-bold mt-1">PC 2 (Port 2)</div>
                <div class="text-[10px] text-slate-400">MAC: 00:2B</div>
              </div>
            </div>

            <!-- Central Device -->
            <div class="my-6 relative z-10 flex flex-col items-center">
              <div id="centralBox" class="px-6 py-4 rounded-2xl bg-emerald-900 border-2 border-emerald-500 text-center text-white shadow-xl transition-all min-w-[200px]">
                <div class="flex items-center justify-center space-x-1.5 text-amber-400 font-extrabold text-sm" id="centralDeviceName">
                  <i class="ph ph-swap text-lg"></i>
                  <span>SWITCH (Bộ Chuyển Mạch)</span>
                </div>
                <div class="text-[11px] text-emerald-200 mt-1" id="centralStatus">Trạng thái: Sẵn sàng</div>
              </div>
              <!-- Collision alert burst -->
              <div id="collisionAlert" class="hidden absolute -top-8 px-4 py-1.5 rounded-full bg-rose-600 text-white font-extrabold text-xs shadow-lg packet-pulse flex items-center space-x-1.5 border border-rose-400">
                <i class="ph ph-warning-octagon text-lg"></i>
                <span>💥 XUNG ĐỘT TÍN HIỆU (COLLISION DETECTED)!</span>
              </div>
            </div>

            <!-- Bottom PCs -->
            <div class="w-full flex justify-around relative z-10">
              <div id="pc3" class="w-24 p-2.5 rounded-xl bg-slate-800 border-2 border-slate-600 text-center text-white transition-all shadow-md">
                <i class="ph ph-desktop text-2xl text-emerald-400"></i>
                <div class="text-xs font-bold mt-1">PC 3 (Port 3)</div>
                <div class="text-[10px] text-slate-400">MAC: 00:3C</div>
              </div>
              <div id="pc4" class="w-24 p-2.5 rounded-xl bg-slate-800 border-2 border-slate-600 text-center text-white transition-all shadow-md">
                <i class="ph ph-desktop text-2xl text-blue-400"></i>
                <div class="text-xs font-bold mt-1">PC 4 (Port 4)</div>
                <div class="text-[10px] text-slate-400">MAC: 00:4D</div>
              </div>
            </div>
          </div>

          <!-- Controls and Terminal Log -->
          <div class="grid grid-cols-1 lg:grid-cols-3 gap-4">
            <div class="flex flex-col gap-2">
              <button onclick="simulateSinglePacket()" class="w-full py-2.5 px-4 rounded-xl bg-emerald-700 hover:bg-emerald-800 text-white font-bold text-xs transition-colors flex items-center justify-center space-x-2 shadow-sm">
                <i class="ph ph-paper-plane-tilt text-base"></i>
                <span>Gửi 1 luồng đơn (PC1 ➜ PC3)</span>
              </button>
              <button onclick="simulateDualStreams()" class="w-full py-2.5 px-4 rounded-xl bg-amber-600 hover:bg-amber-700 text-white font-bold text-xs transition-colors flex items-center justify-center space-x-2 shadow-sm">
                <i class="ph ph-arrows-clockwise text-base"></i>
                <span>Gửi đồng thời 2 luồng (PC1➜3 & PC2➜4)</span>
              </button>
              <button onclick="resetSimulation()" class="w-full py-2 px-4 rounded-xl bg-slate-200 hover:bg-slate-300 text-slate-700 font-semibold text-xs transition-colors flex items-center justify-center space-x-1.5">
                <i class="ph ph-arrow-counter-clockwise text-base"></i>
                <span>Làm mới mô phỏng</span>
              </button>
            </div>

            <!-- Terminal Output Log -->
            <div class="lg:col-span-2 bg-slate-900 rounded-xl p-4 font-mono text-xs text-slate-300 h-36 overflow-y-auto space-y-1 border border-slate-800" id="packetLog">
              <div class="text-slate-500">// Hệ thống nhật ký đường truyền mạng VietTeach Simulator initialized...</div>
              <div class="text-emerald-400">> Thiết bị hiện tại: SWITCH. Các cổng: 1, 2, 3, 4 hoạt động ở chế độ Full Duplex.</div>
            </div>
          </div>
        </div>
      </div>

      <!-- LAB 2: SMART LAN ARCHITECT -->
      <div class="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
        <div class="bg-gradient-to-r from-teal-900 to-emerald-950 text-white p-4 sm:p-5 flex items-center justify-between">
          <div class="flex items-center space-x-2">
            <i class="ph ph-buildings text-xl text-amber-400"></i>
            <span class="font-bold text-sm tracking-wide">LAB 2: Kiến Trúc Sư Mạng LAN & Thiết Kế Hạ Tầng (Gia Đình - Trường Học - Xe Khách)</span>
          </div>
          <span class="text-xs bg-teal-800/80 px-3 py-1 rounded-full text-teal-200 border border-teal-700/60 hidden sm:inline">Phân tích băng thông & chịu tải</span>
        </div>

        <div class="p-6 space-y-6">
          <div class="flex flex-wrap gap-2">
            <button onclick="loadScenario('home')" id="btn-scen-home" class="scen-btn px-4 py-2 rounded-xl text-xs font-bold bg-emerald-800 text-white shadow-sm transition-all">
              Kịch bản 1: Mạng gia đình 2 - 3 tầng
            </button>
            <button onclick="loadScenario('school')" id="btn-scen-school" class="scen-btn px-4 py-2 rounded-xl text-xs font-bold bg-slate-100 text-slate-700 hover:bg-slate-200 transition-all">
              Kịch bản 2: Phòng máy trường học (45 PC)
            </button>
            <button onclick="loadScenario('bus')" id="btn-scen-bus" class="scen-btn px-4 py-2 rounded-xl text-xs font-bold bg-slate-100 text-slate-700 hover:bg-slate-200 transition-all">
              Kịch bản 3: Wi-Fi xe khách đường dài
            </button>
          </div>

          <!-- Scenario Details Box -->
          <div id="scenarioContent" class="grid grid-cols-1 lg:grid-cols-3 gap-6">
            <!-- Left Diagram & Blueprint -->
            <div class="lg:col-span-2 p-5 rounded-2xl bg-slate-50 border border-slate-200 space-y-4">
              <h4 class="text-sm font-bold text-slate-900 flex items-center space-x-2" id="scenTitle">
                <i class="ph ph-house text-emerald-700 text-lg"></i>
                <span>Sơ đồ kiến trúc mạng: Nhà ở gia đình 2 - 3 tầng</span>
              </h4>
              <div id="scenDiagram" class="p-4 rounded-xl bg-white border border-slate-200 font-mono text-xs text-slate-800 leading-relaxed whitespace-pre-wrap">
Đường cáp quang ISP 
  └── [Modem Router Wi-Fi All-in-One] (Đặt tại Tầng 1)
        ├── Cổng LAN 1 ────── Smart TV / Android Box Tầng 1
        ├── Wi-Fi Tầng 1 ──── Điện thoại, Laptop phòng khách
        └── Cổng LAN 2 (Kéo cáp UTP xuyên tầng)
              └── [WAP Phụ / Mesh Wi-Fi Node] (Đặt tại Tầng 2 & 3)
                    ├── Wi-Fi Tầng 2, 3 ── Điện thoại, Tablet phòng ngủ
                    └── Cổng LAN WAP ───── Máy tính để bàn PC học tập
              </div>
              <div class="text-xs text-slate-600 leading-relaxed" id="scenDesc">
                <strong>Nguyên lý thiết kế:</strong> Tường bê tông và sàn nhà gây suy hao sóng Wi-Fi cực mạnh. Vì vậy, giải pháp tối ưu là dùng cáp mạng kéo từ Router chính tầng 1 lên các WAP phụ (hoặc các cục Mesh có dây Ethernet backhaul) tại các tầng trên để sóng Wi-Fi phủ đều khắp nhà với tốc độ cao nhất.
              </div>
            </div>

            <!-- Right Metrics Panel -->
            <div class="p-5 rounded-2xl bg-emerald-50/60 border border-emerald-200 space-y-4">
              <h4 class="text-xs font-bold text-emerald-950 uppercase tracking-wider flex items-center space-x-1">
                <i class="ph ph-chart-line text-base text-amber-600"></i>
                <span>Thông số kỹ thuật ước tính</span>
              </h4>
              <div class="space-y-3 text-xs" id="scenMetrics">
                <div class="flex justify-between items-center pb-2 border-b border-emerald-200/60">
                  <span class="text-slate-600">Băng thông Internet:</span>
                  <span class="font-bold text-emerald-900">150 - 300 Mbps</span>
                </div>
                <div class="flex justify-between items-center pb-2 border-b border-emerald-200/60">
                  <span class="text-slate-600">Độ trễ trung bình:</span>
                  <span class="font-bold text-emerald-900">&lt; 5 ms</span>
                </div>
                <div class="flex justify-between items-center pb-2 border-b border-emerald-200/60">
                  <span class="text-slate-600">Số thiết bị đồng thời:</span>
                  <span class="font-bold text-emerald-900">10 - 25 thiết bị</span>
                </div>
                <div class="flex justify-between items-center pb-2 border-b border-emerald-200/60">
                  <span class="text-slate-600">Nguy cơ nghẽn mạng:</span>
                  <span class="font-bold text-emerald-700">Rất thấp (&lt; 2%)</span>
                </div>
                <div class="p-2.5 rounded-lg bg-white/80 border border-emerald-300 text-emerald-950 text-[11px] leading-relaxed">
                  <strong>Khuyến nghị VietTeach:</strong> Không nên dùng bộ kích sóng Wi-Fi (Repeater không dây thu phát lại) vì sẽ giảm 50% băng thông và tăng độ trễ; luôn ưu tiên đi dây cáp mạng đến WAP phụ.
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 5: LUYỆN TẬP -->
    <section id="luyen-tap" class="space-y-6 scroll-mt-20">
      <div class="flex items-center space-x-2 text-emerald-800">
        <i class="ph ph-pencil-simple-line text-2xl"></i>
        <h2 class="text-xl font-bold tracking-tight">5. Luyện Tập: Tình Huống Thực Tế</h2>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <!-- Luyện tập 1 -->
        <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
          <div class="flex items-center space-x-2 text-emerald-800">
            <span class="w-6 h-6 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center font-bold text-xs">1</span>
            <h3 class="text-sm font-bold text-slate-900">Mạng gia đình nên dùng loại thiết bị nào? (SGK Trang 20)</h3>
          </div>
          <p class="text-xs text-slate-600 leading-relaxed">
            Muốn kết nối các máy tính và thiết bị di động trong phạm vi gia đình thành một mạng kết nối ra ngoài Internet, gia đình em nên trang bị loại thiết bị nào?
          </p>
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 text-xs text-slate-700 space-y-2">
            <div class="font-bold text-emerald-800 flex items-center space-x-1">
              <i class="ph ph-check text-base"></i>
              <span>Gợi ý giải pháp chuẩn:</span>
            </div>
            <p class="leading-relaxed">
              Trang bị <strong>Router Wi-Fi (thường là Modem Router Wi-Fi All-in-One)</strong>. Thiết bị này đảm nhiệm cùng lúc 4 nhiệm vụ: giải điều chế cáp quang, định tuyến IP ra Internet, phát sóng Wi-Fi cho điện thoại/laptop và cung cấp cổng cắm dây cáp LAN cho Smart TV và PC. Nếu nhà nhiều tầng, lắp thêm các điểm truy cập WAP hoặc hệ thống Mesh Wi-Fi kết nối cáp về Router chính.
            </p>
          </div>
        </div>

        <!-- Luyện tập 2 -->
        <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
          <div class="flex items-center space-x-2 text-emerald-800">
            <span class="w-6 h-6 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center font-bold text-xs">2</span>
            <h3 class="text-sm font-bold text-slate-900">Kết nối laptop với Internet qua mạng di động (SGK Trang 20)</h3>
          </div>
          <p class="text-xs text-slate-600 leading-relaxed">
            Máy tính xách tay thường có sẵn bộ thu phát Wi-Fi nhưng không có khe cắm SIM. Khi ở khu vực không có Wi-Fi cố định, làm thế nào để kết nối laptop với Internet qua mạng điện thoại di động?
          </p>
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 text-xs text-slate-700 space-y-2">
            <div class="font-bold text-emerald-800 flex items-center space-x-1">
              <i class="ph ph-check text-base"></i>
              <span>3 Phương thức thực hiện:</span>
            </div>
            <ul class="list-disc list-inside space-y-1 text-slate-600">
              <li><strong>Cách 1 (Tối ưu nhất):</strong> Bật tính năng <em>"Điểm phát sóng cá nhân" (Personal Hotspot)</em> trên smartphone để phát Wi-Fi cho laptop.</li>
              <li><strong>Cách 2:</strong> Dùng bộ phát Wi-Fi di động dùng SIM (Modem Router GSM 4G/5G).</li>
              <li><strong>Cách 3:</strong> Cắm dây cáp sạc nối điện thoại với laptop và bật chế độ <em>"Chia sẻ mạng qua USB" (USB Tethering)</em>.</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 6: VẬN DỤNG -->
    <section id="van-dung" class="space-y-6 scroll-mt-20">
      <div class="flex items-center space-x-2 text-emerald-800">
        <i class="ph ph-rocket-launch text-2xl text-amber-500"></i>
        <h2 class="text-xl font-bold tracking-tight">6. Vận Dụng Thực Tế</h2>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <!-- Vận dụng 1 -->
        <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
          <div class="flex items-center space-x-2 text-emerald-800">
            <i class="ph ph-tree-structure text-lg"></i>
            <h3 class="text-sm font-bold text-slate-900">Nhiệm vụ 1: Khảo sát sơ đồ mạng trường học (SGK Trang 20)</h3>
          </div>
          <p class="text-xs text-slate-600 leading-relaxed">
            Khảo sát thực tế hệ thống mạng tại trường em và vẽ lại sơ đồ cấu trúc kết nối giữa các thiết bị: Modem, Router, Switch và WAP.
          </p>
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2 font-mono text-[11px] text-slate-700">
            <div class="font-bold font-sans text-xs text-slate-900">Sơ đồ mạng phân tầng chuẩn trường THPT:</div>
Cáp quang Internet (ISP) 
  ──> [Modem Quang GPON] 
  ──> [Router Cân Bằng Tải Chính (Phòng Server)] 
  ──> [Core Switch Trung Tâm (Gigabit)]
        ├──> [Switch Phòng Máy 1] ──> 40 máy PC (Cáp RJ45)
        ├──> [Switch Phòng Máy 2] ──> 40 máy PC (Cáp RJ45)
        ├──> [Switch Văn Phòng Ban Giám Hiệu] ──> Máy in, PC kế toán
        └──> [Hệ thống WAP Gắn Trần] ──> Wi-Fi Giáo viên & Học sinh
          </div>
        </div>

        <!-- Vận dụng 2 -->
        <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
          <div class="flex items-center space-x-2 text-emerald-800">
            <i class="ph ph-bus text-lg"></i>
            <h3 class="text-sm font-bold text-slate-900">Nhiệm vụ 2: Wi-Fi trên xe khách đường dài (SGK Trang 20)</h3>
          </div>
          <p class="text-xs text-slate-600 leading-relaxed">
            Trên các xe khách giường nằm, xe buýt du lịch ngày nay hành khách có thể truy cập Internet qua Wi-Fi. Điều này được thực hiện như thế nào?
          </p>
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2 text-xs text-slate-700">
            <div class="font-bold text-emerald-800 flex items-center space-x-1">
              <i class="ph ph-info text-base"></i>
              <span>Cơ chế kỹ thuật:</span>
            </div>
            <p class="leading-relaxed">
              Trên xe khách được lắp đặt một <strong>Modem Router GSM 4G/5G chuyên dụng</strong> có gắn thẻ SIM dung lượng cao. Thiết bị này lấy nguồn điện trực tiếp từ bình ắc-quy 12V/24V của xe, liên tục thu nhận sóng di động từ các trạm viễn thông BTS dọc theo quốc lộ, giải điều chế và phát lại sóng Wi-Fi bên trong khoang xe để hành khách tự do kết nối.
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 7: ĐÁNH GIÁ TRẮC NGHIỆM 3 ĐỊNH DẠNG -->
    <section id="trac-nghiem" class="space-y-6 scroll-mt-20">
      <div class="flex items-center justify-between">
        <div class="flex items-center space-x-2 text-emerald-800">
          <i class="ph ph-exam text-2xl text-amber-500"></i>
          <h2 class="text-xl font-bold tracking-tight">7. Đánh Giá Trắc Nghiệm (Chuẩn 3 Định Dạng GDPT 2018)</h2>
        </div>
        <span class="text-xs font-semibold px-3 py-1 bg-amber-100 text-amber-900 rounded-full border border-amber-200">Chấm điểm tự động</span>
      </div>

      <!-- ĐỊNH DẠNG 1: TRẮC NGHIỆM NHIỀU LỰA CHỌN -->
      <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-6">
        <div class="flex items-center justify-between border-b border-slate-100 pb-3">
          <h3 class="text-sm font-bold text-slate-900 uppercase tracking-wide flex items-center space-x-2">
            <span class="w-6 h-6 rounded bg-emerald-800 text-white flex items-center justify-center text-xs">P1</span>
            <span>Phần I: Câu hỏi trắc nghiệm nhiều lựa chọn (4 câu)</span>
          </h3>
          <span class="text-xs text-slate-500 font-medium">Chọn 1 đáp án đúng duy nhất</span>
        </div>

        <div class="space-y-6 text-xs text-slate-700">
          <!-- Câu 1 -->
          <div class="space-y-2.5">
            <p class="font-bold text-slate-900">Câu 1. Thiết bị nào sau đây khi nhận được gói tin sẽ phát tán dữ liệu ra tất cả các cổng còn lại?</p>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
              <label class="flex items-center space-x-2 p-2.5 rounded-lg border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q1" value="A" class="text-emerald-700 focus:ring-emerald-600">
                <span>A. Bộ chuyển mạch (Switch).</span>
              </label>
              <label class="flex items-center space-x-2 p-2.5 rounded-lg border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q1" value="B" class="text-emerald-700 focus:ring-emerald-600">
                <span>B. Bộ chia tín hiệu (Hub).</span>
              </label>
              <label class="flex items-center space-x-2 p-2.5 rounded-lg border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q1" value="C" class="text-emerald-700 focus:ring-emerald-600">
                <span>C. Bộ định tuyến (Router).</span>
              </label>
              <label class="flex items-center space-x-2 p-2.5 rounded-lg border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q1" value="D" class="text-emerald-700 focus:ring-emerald-600">
                <span>D. Điểm truy cập không dây (WAP).</span>
              </label>
            </div>
          </div>

          <!-- Câu 2 -->
          <div class="space-y-2.5">
            <p class="font-bold text-slate-900">Câu 2. Để kết nối hai mạng LAN ở hai vị trí địa lý cách xa nhau qua mạng Internet, thiết bị bắt buộc phải có là:</p>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
              <label class="flex items-center space-x-2 p-2.5 rounded-lg border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q2" value="A" class="text-emerald-700 focus:ring-emerald-600">
                <span>A. Cáp mạng UTP bấm đầu RJ45 dài 100m.</span>
              </label>
              <label class="flex items-center space-x-2 p-2.5 rounded-lg border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q2" value="B" class="text-emerald-700 focus:ring-emerald-600">
                <span>B. Bộ chia tín hiệu (Hub).</span>
              </label>
              <label class="flex items-center space-x-2 p-2.5 rounded-lg border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q2" value="C" class="text-emerald-700 focus:ring-emerald-600">
                <span>C. Bộ định tuyến (Router).</span>
              </label>
              <label class="flex items-center space-x-2 p-2.5 rounded-lg border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q2" value="D" class="text-emerald-700 focus:ring-emerald-600">
                <span>D. Bộ chuyển mạch (Switch 24 cổng).</span>
              </label>
            </div>
          </div>

          <!-- Câu 3 -->
          <div class="space-y-2.5">
            <p class="font-bold text-slate-900">Câu 3. Từ "Modem" là từ viết tắt ghép lại từ hai chức năng kỹ thuật nào?</p>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
              <label class="flex items-center space-x-2 p-2.5 rounded-lg border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q3" value="A" class="text-emerald-700 focus:ring-emerald-600">
                <span>A. Modern Device (Thiết bị hiện đại).</span>
              </label>
              <label class="flex items-center space-x-2 p-2.5 rounded-lg border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q3" value="B" class="text-emerald-700 focus:ring-emerald-600">
                <span>B. MOdulation và DEModulation (Điều chế và giải điều chế).</span>
              </label>
              <label class="flex items-center space-x-2 p-2.5 rounded-lg border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q3" value="C" class="text-emerald-700 focus:ring-emerald-600">
                <span>C. Mobile Demand (Nhu cầu di động).</span>
              </label>
              <label class="flex items-center space-x-2 p-2.5 rounded-lg border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q3" value="D" class="text-emerald-700 focus:ring-emerald-600">
                <span>D. Model Media (Mô hình truyền thông).</span>
              </label>
            </div>
          </div>

          <!-- Câu 4 -->
          <div class="space-y-2.5">
            <p class="font-bold text-slate-900">Câu 4. Trong phòng thực hành máy tính trường học (khoảng 45 máy), tại sao luôn ưu tiên sử dụng cáp mạng có dây nối Switch thay vì Wi-Fi?</p>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
              <label class="flex items-center space-x-2 p-2.5 rounded-lg border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q4" value="A" class="text-emerald-700 focus:ring-emerald-600">
                <span>A. Vì mạng Wi-Fi không hỗ trợ máy tính để bàn (PC).</span>
              </label>
              <label class="flex items-center space-x-2 p-2.5 rounded-lg border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q4" value="B" class="text-emerald-700 focus:ring-emerald-600">
                <span>B. Vì mạng cáp có độ ổn định và băng thông cao, không bị nghẽn do giới hạn truy cập đồng thời của trạm phát Wi-Fi.</span>
              </label>
              <label class="flex items-center space-x-2 p-2.5 rounded-lg border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q4" value="C" class="text-emerald-700 focus:ring-emerald-600">
                <span>C. Vì sóng Wi-Fi có hại cho sức khỏe của học sinh khi ngồi học lâu.</span>
              </label>
              <label class="flex items-center space-x-2 p-2.5 rounded-lg border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q4" value="D" class="text-emerald-700 focus:ring-emerald-600">
                <span>D. Vì dây cáp mạng có giá thành đắt hơn nhiều nên cho chất lượng vượt trội.</span>
              </label>
            </div>
          </div>
        </div>

        <div class="pt-3 flex items-center justify-between">
          <button onclick="gradeQuizFormat1()" class="px-5 py-2 rounded-xl bg-emerald-800 hover:bg-emerald-900 text-white font-bold text-xs transition-colors shadow-sm">
            Chấm điểm phần I
          </button>
          <div id="resultFormat1" class="text-xs font-bold"></div>
        </div>
      </div>

      <!-- ĐỊNH DẠNG 2: TRẮC NGHIỆM ĐÚNG/SAI -->
      <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-6">
        <div class="flex items-center justify-between border-b border-slate-100 pb-3">
          <h3 class="text-sm font-bold text-slate-900 uppercase tracking-wide flex items-center space-x-2">
            <span class="w-6 h-6 rounded bg-teal-800 text-white flex items-center justify-center text-xs">P2</span>
            <span>Phần II: Câu trắc nghiệm Đúng / Sai (2 câu, mỗi câu 4 ý)</span>
          </h3>
          <span class="text-xs text-slate-500 font-medium">Chọn Đúng hoặc Sai cho từng mệnh đề</span>
        </div>

        <!-- Câu 5: Hub và Switch -->
        <div class="space-y-3 text-xs">
          <p class="font-bold text-slate-900 text-sm">Câu 1. Cho các nhận định sau đây về bộ chia tín hiệu (Hub) và bộ chuyển mạch (Switch):</p>
          <div class="space-y-2">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-50 border border-slate-200">
              <span class="text-slate-700 flex-1 pr-4">a) Hub và Switch đều là các thiết bị kết nối hoạt động trong phạm vi mạng cục bộ (LAN).</span>
              <div class="flex items-center space-x-3 shrink-0">
                <label class="cursor-pointer"><input type="radio" name="tf1_a" value="T"> <span class="font-semibold text-emerald-800">Đúng</span></label>
                <label class="cursor-pointer"><input type="radio" name="tf1_a" value="F"> <span class="font-semibold text-rose-800">Sai</span></label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-50 border border-slate-200">
              <span class="text-slate-700 flex-1 pr-4">b) Khi một máy tính truyền dữ liệu qua Switch, tín hiệu sẽ bị phát tán ra toàn bộ tất cả các cổng còn lại.</span>
              <div class="flex items-center space-x-3 shrink-0">
                <label class="cursor-pointer"><input type="radio" name="tf1_b" value="T"> <span class="font-semibold text-emerald-800">Đúng</span></label>
                <label class="cursor-pointer"><input type="radio" name="tf1_b" value="F"> <span class="font-semibold text-rose-800">Sai</span></label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-50 border border-slate-200">
              <span class="text-slate-700 flex-1 pr-4">c) Switch đọc địa chỉ MAC của khung tin để chuyển dữ liệu đến đúng cổng của thiết bị nhận.</span>
              <div class="flex items-center space-x-3 shrink-0">
                <label class="cursor-pointer"><input type="radio" name="tf1_c" value="T"> <span class="font-semibold text-emerald-800">Đúng</span></label>
                <label class="cursor-pointer"><input type="radio" name="tf1_c" value="F"> <span class="font-semibold text-rose-800">Sai</span></label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-50 border border-slate-200">
              <span class="text-slate-700 flex-1 pr-4">d) Sử dụng Hub trong mạng có hàng trăm máy tính giúp tăng hiệu năng mạng cao hơn so với Switch.</span>
              <div class="flex items-center space-x-3 shrink-0">
                <label class="cursor-pointer"><input type="radio" name="tf1_d" value="T"> <span class="font-semibold text-emerald-800">Đúng</span></label>
                <label class="cursor-pointer"><input type="radio" name="tf1_d" value="F"> <span class="font-semibold text-rose-800">Sai</span></label>
              </div>
            </div>
          </div>
        </div>

        <!-- Câu 6: Router và Modem -->
        <div class="space-y-3 text-xs pt-4 border-t border-slate-100">
          <p class="font-bold text-slate-900 text-sm">Câu 2. Cho các nhận định sau đây về chức năng của Router, Modem và WAP:</p>
          <div class="space-y-2">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-50 border border-slate-200">
              <span class="text-slate-700 flex-1 pr-4">a) WAP đóng vai trò như một bộ chuyển mạch không dây giúp các thiết bị di động kết nối vào mạng LAN.</span>
              <div class="flex items-center space-x-3 shrink-0">
                <label class="cursor-pointer"><input type="radio" name="tf2_a" value="T"> <span class="font-semibold text-emerald-800">Đúng</span></label>
                <label class="cursor-pointer"><input type="radio" name="tf2_a" value="F"> <span class="font-semibold text-rose-800">Sai</span></label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-50 border border-slate-200">
              <span class="text-slate-700 flex-1 pr-4">b) Router sử dụng địa chỉ IP logic và bảng định tuyến để tìm đường đi tối ưu chuyển tiếp gói tin qua Internet.</span>
              <div class="flex items-center space-x-3 shrink-0">
                <label class="cursor-pointer"><input type="radio" name="tf2_a" value="T"> <span class="font-semibold text-emerald-800">Đúng</span></label>
                <label class="cursor-pointer"><input type="radio" name="tf2_b" value="F"> <span class="font-semibold text-rose-800">Sai</span></label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-50 border border-slate-200">
              <span class="text-slate-700 flex-1 pr-4">c) Modem chỉ có chức năng lưu trữ dữ liệu người dùng chứ không tham gia chuyển đổi tín hiệu.</span>
              <div class="flex items-center space-x-3 shrink-0">
                <label class="cursor-pointer"><input type="radio" name="tf2_c" value="T"> <span class="font-semibold text-emerald-800">Đúng</span></label>
                <label class="cursor-pointer"><input type="radio" name="tf2_c" value="F"> <span class="font-semibold text-rose-800">Sai</span></label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-50 border border-slate-200">
              <span class="text-slate-700 flex-1 pr-4">d) Trên xe khách đường dài, người ta sử dụng Modem GSM (gắn SIM 4G/5G) kết hợp bộ phát Wi-Fi để cấp Internet cho hành khách.</span>
              <div class="flex items-center space-x-3 shrink-0">
                <label class="cursor-pointer"><input type="radio" name="tf2_d" value="T"> <span class="font-semibold text-emerald-800">Đúng</span></label>
                <label class="cursor-pointer"><input type="radio" name="tf2_d" value="F"> <span class="font-semibold text-rose-800">Sai</span></label>
              </div>
            </div>
          </div>
        </div>

        <div class="pt-3 flex items-center justify-between">
          <button onclick="gradeQuizFormat2()" class="px-5 py-2 rounded-xl bg-teal-800 hover:bg-teal-900 text-white font-bold text-xs transition-colors shadow-sm">
            Chấm điểm phần II
          </button>
          <div id="resultFormat2" class="text-xs font-bold"></div>
        </div>
      </div>

      <!-- ĐỊNH DẠNG 3: ĐIỀN TỪ / TRẢ LỜI NGẮN -->
      <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-6">
        <div class="flex items-center justify-between border-b border-slate-100 pb-3">
          <h3 class="text-sm font-bold text-slate-900 uppercase tracking-wide flex items-center space-x-2">
            <span class="w-6 h-6 rounded bg-amber-600 text-white flex items-center justify-center text-xs">P3</span>
            <span>Phần III: Câu hỏi điền khuyết / trả lời ngắn (4 câu)</span>
          </h3>
          <span class="text-xs text-slate-500 font-medium">Nhập từ khóa chuẩn xác</span>
        </div>

        <div class="space-y-4 text-xs text-slate-700 leading-relaxed">
          <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200">
            <strong>Câu 1:</strong> Hiện tượng hai hay nhiều máy tính trên mạng đồng thời gửi tín hiệu lên đường truyền chung gây va chạm và làm hỏng gói tin được gọi là hiện tượng 
            <input type="text" id="blank1" class="blank-input" placeholder="nhập từ..."> tín hiệu (tiếng Anh là collision).
          </div>

          <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200">
            <strong>Câu 2:</strong> Đầu cắm chuẩn được sử dụng phổ biến nhất trên dây cáp mạng xoắn đôi UTP để cắm vào cổng mạng máy tính là giắc cắm chuẩn 
            <input type="text" id="blank2" class="blank-input" placeholder="nhập chuẩn...">.
          </div>

          <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200">
            <strong>Câu 3:</strong> Thiết bị mạng có chức năng chuyển đổi qua lại giữa tín hiệu số (digital) của máy tính và tín hiệu tương tự (analog)/quang của đường truyền viễn thông được gọi là 
            <input type="text" id="blank3" class="blank-input" placeholder="tên thiết bị...">.
          </div>

          <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200">
            <strong>Câu 4:</strong> Bộ định tuyến Router sử dụng loại địa chỉ 
            <input type="text" id="blank4" class="blank-input" placeholder="loại địa chỉ..."> để xác định đường đi chuyển tiếp gói tin từ mạng LAN này đến mạng LAN khác qua Internet.
          </div>
        </div>

        <div class="pt-3 flex items-center justify-between">
          <button onclick="gradeQuizFormat3()" class="px-5 py-2 rounded-xl bg-amber-600 hover:bg-amber-700 text-white font-bold text-xs transition-colors shadow-sm">
            Chấm điểm phần III
          </button>
          <div id="resultFormat3" class="text-xs font-bold"></div>
        </div>
      </div>
    </section>

    <!-- SECTION 8: HƯỚNG DẪN GIẢI CHI TIẾT CÂU HỎI SGK VÀ SGV -->
    <section id="huong-dan-giai" class="space-y-6 scroll-mt-20">
      <div class="flex flex-wrap items-center justify-between gap-3 border-b border-slate-200 pb-3">
        <div class="flex items-center space-x-2 text-emerald-900">
          <i class="ph ph-books text-2xl text-amber-600"></i>
          <div>
            <h2 class="text-xl font-bold tracking-tight">8. Hướng Dẫn Giải Chi Tiết Toàn Bộ Câu Hỏi SGK & SGV</h2>
            <p class="text-xs text-slate-500 font-medium">Bản quyền sư phạm chuẩn tác giả KNTT Tin học 12 (Trang 14 - 20 & SGV Trang 32 - 36)</p>
          </div>
        </div>
        <div class="flex items-center space-x-2">
          <button onclick="toggleAllSbt(true)" class="px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-semibold transition-colors">
            Mở tất cả
          </button>
          <button onclick="toggleAllSbt(false)" class="px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-semibold transition-colors">
            Thu gọn
          </button>
        </div>
      </div>

      <div class="space-y-4 text-xs">
        <!-- SBT 3.1 -->
        <div class="bg-white rounded-xl border border-slate-200 shadow-sm overflow-hidden">
          <div onclick="toggleSbtAnswer('sbt3_1')" class="p-4 bg-slate-50 hover:bg-slate-100 cursor-pointer flex items-center justify-between transition-colors">
            <span class="font-bold text-slate-900 flex items-center space-x-2">
              <span class="w-6 h-6 rounded bg-emerald-800 text-white flex items-center justify-center text-xs">HĐ 1</span>
              <span>Hoạt động 1 (SGK Trang 14): Hub hay Switch? Thiết bị nào dễ gây ra xung đột tín hiệu hơn?</span>
            </span>
            <i id="icon-sbt3_1" class="ph ph-caret-down text-base text-slate-500 transition-transform"></i>
          </div>
          <div id="ans-sbt3_1" class="hidden p-5 border-t border-slate-100 bg-white text-slate-700 space-y-2 leading-relaxed">
            <div class="font-bold text-emerald-800">Lời giải chi tiết từ Ban tác giả SGV:</div>
            <p><strong>1. Thiết bị dễ gây xung đột hơn: HUB.</strong> Khi 1 máy gửi dữ liệu qua cổng của hub, tín hiệu sẽ bị phát tán ra toàn bộ tất cả các cổng còn lại (broadcast). Nếu hai hay nhiều máy đồng thời gửi tín hiệu, các dao động điện sẽ va chạm nhau trên đường truyền chung gây xung đột (collision) làm hỏng gói tin, buộc các máy phải dừng lại và gửi lại từ đầu, làm nghẽn mạng.</p>
            <p><strong>2. Switch không gây xung đột:</strong> Switch đọc địa chỉ MAC đích của khung dữ liệu và chỉ thiết lập kênh truyền riêng biệt tạm thời giữa cổng nguồn và cổng đích. Mỗi cổng của switch là một miền xung đột riêng biệt, các cặp cổng khác nhau truyền đồng thời hoàn toàn độc lập.</p>
            <p><strong>3. Khi nào dùng Hub:</strong> Khi mạng chỉ có rất ít máy (mạng gia đình 2 - 3 máy tính), nhu cầu lưu lượng mạng thấp và muốn tiết kiệm chi phí tối đa (hub rẻ hơn switch).</p>
            <p><strong>4. Khi nào dùng Switch:</strong> Khi mạng có từ vài chục đến hàng trăm máy (trường học, doanh nghiệp), yêu cầu tốc độ cao và truyền dữ liệu liên tục; thậm chí dùng mạng phân tầng nhiều switch kết nối với nhau.</p>
          </div>
        </div>

        <!-- SBT 3.2 -->
        <div class="bg-white rounded-xl border border-slate-200 shadow-sm overflow-hidden">
          <div onclick="toggleSbtAnswer('sbt3_2')" class="p-4 bg-slate-50 hover:bg-slate-100 cursor-pointer flex items-center justify-between transition-colors">
            <span class="font-bold text-slate-900 flex items-center space-x-2">
              <span class="w-6 h-6 rounded bg-teal-800 text-white flex items-center justify-center text-xs">HĐ 2</span>
              <span>Hoạt động 2 (SGK Trang 15): Điểm truy cập không dây (Wireless Access Point - WAP) là gì?</span>
            </span>
            <i id="icon-sbt3_2" class="ph ph-caret-down text-base text-slate-500 transition-transform"></i>
          </div>
          <div id="ans-sbt3_2" class="hidden p-5 border-t border-slate-100 bg-white text-slate-700 space-y-2 leading-relaxed">
            <div class="font-bold text-emerald-800">Ý nghĩa và vai trò của WAP:</div>
            <p><strong>Định nghĩa:</strong> WAP (Wireless Access Point - Điểm truy cập không dây) là thiết bị thu phát sóng Wi-Fi (chuẩn IEEE 802.11) đóng vai trò làm đầu mối kết nối các thiết bị đầu cuối không dây (smartphone, laptop, máy tính bảng) vào mạng LAN có dây.</p>
            <p><strong>Ý nghĩa thực tế:</strong> Nhờ có WAP, người dùng có thể di chuyển tự do trong vùng phủ sóng mà vẫn duy trì kết nối mạng ổn định, không phải kéo dây cáp rườm rà tới từng chỗ ngồi, tiết kiệm chi phí lắp đặt hạ tầng mạng.</p>
          </div>
        </div>

        <!-- SBT 3.3 -->
        <div class="bg-white rounded-xl border border-slate-200 shadow-sm overflow-hidden">
          <div onclick="toggleSbtAnswer('sbt3_3')" class="p-4 bg-slate-50 hover:bg-slate-100 cursor-pointer flex items-center justify-between transition-colors">
            <span class="font-bold text-slate-900 flex items-center space-x-2">
              <span class="w-6 h-6 rounded bg-indigo-800 text-white flex items-center justify-center text-xs">HĐ 3</span>
              <span>Hoạt động 3 (SGK Trang 16): Có thể nối hai LAN khác nhau qua Internet bằng Hub/Switch được không?</span>
            </span>
            <i id="icon-sbt3_3" class="ph ph-caret-down text-base text-slate-500 transition-transform"></i>
          </div>
          <div id="ans-sbt3_3" class="hidden p-5 border-t border-slate-100 bg-white text-slate-700 space-y-2 leading-relaxed">
            <div class="font-bold text-emerald-800">Lời giải chi tiết:</div>
            <p><strong>KHÔNG THỂ!</strong> Hub và Switch chỉ hoạt động trong phạm vi một mạng cục bộ (LAN) dựa vào cáp mạng vật lý trực tiếp và địa chỉ MAC. Địa chỉ MAC không có tính phân cấp và không thể định tuyến qua không gian hàng nghìn kilomet trên mạng viễn thông toàn cầu.</p>
            <p>Để kết nối liên mạng giữa các LAN qua Internet, bắt buộc phải sử dụng <strong>BỘ ĐỊNH TUYẾN (ROUTER)</strong>. Router hoạt động ở tầng mạng, sử dụng địa chỉ logic IP và các thuật toán chọn đường (routing algorithm) để dẫn đường gói tin đi qua hàng loạt router trung chuyển cho đến khi tới đúng LAN nhận.</p>
          </div>
        </div>

        <!-- SBT 3.4 -->
        <div class="bg-white rounded-xl border border-slate-200 shadow-sm overflow-hidden">
          <div onclick="toggleSbtAnswer('sbt3_4')" class="p-4 bg-slate-50 hover:bg-slate-100 cursor-pointer flex items-center justify-between transition-colors">
            <span class="font-bold text-slate-900 flex items-center space-x-2">
              <span class="w-6 h-6 rounded bg-purple-800 text-white flex items-center justify-center text-xs">HĐ 4</span>
              <span>Hoạt động 4 (SGK Trang 17): Máy tính có sử dụng trực tiếp tín hiệu đường truyền điện thoại được không?</span>
            </span>
            <i id="icon-sbt3_4" class="ph ph-caret-down text-base text-slate-500 transition-transform"></i>
          </div>
          <div id="ans-sbt3_4" class="hidden p-5 border-t border-slate-100 bg-white text-slate-700 space-y-2 leading-relaxed">
            <div class="font-bold text-emerald-800">Lời giải chi tiết:</div>
            <p><strong>KHÔNG THỂ!</strong> Máy tính chỉ hiểu và xử lý <strong>tín hiệu số (digital)</strong> bao gồm các mức điện áp đại diện cho các giá trị nhị phân logic 0 hoặc 1. Trong khi đó, đường truyền dây điện thoại truyền <strong>tín hiệu tương tự (analog)</strong> là các dao động sóng điện áp liên tục thể hiện âm thanh; còn cáp quang truyền các xung ánh sáng.</p>
            <p>Do đó, bắt buộc phải có <strong>MODEM (Modulator/Demodulator)</strong> đặt ở giữa: Đầu gửi thực hiện điều chế (Modulation) chuyển đổi số sang tương tự; Đầu nhận thực hiện giải điều chế (Demodulation) chuyển tương tự về dạng số ban đầu cho máy tính.</p>
          </div>
        </div>

        <!-- SBT 3.5 -->
        <div class="bg-white rounded-xl border border-slate-200 shadow-sm overflow-hidden">
          <div onclick="toggleSbtAnswer('sbt3_5')" class="p-4 bg-slate-50 hover:bg-slate-100 cursor-pointer flex items-center justify-between transition-colors">
            <span class="font-bold text-slate-900 flex items-center space-x-2">
              <span class="w-6 h-6 rounded bg-amber-600 text-white flex items-center justify-center text-xs">CH 1-3</span>
              <span>Câu hỏi củng cố 1, 2, 3 (SGK Trang 18): So sánh Hub, Switch, WAP; Ý nghĩa định tuyến; Các loại modem</span>
            </span>
            <i id="icon-sbt3_5" class="ph ph-caret-down text-base text-slate-500 transition-transform"></i>
          </div>
          <div id="ans-sbt3_5" class="hidden p-5 border-t border-slate-100 bg-white text-slate-700 space-y-2 leading-relaxed">
            <div class="font-bold text-emerald-800">Lời giải chi tiết 3 câu hỏi trang 18:</div>
            <p><strong>Câu 1 (So sánh Hub, Switch, WAP):</strong></p>
            <ul class="list-disc list-inside space-y-1 pl-2">
              <li><em>Giống nhau:</em> Đều là thiết bị kết nối mạng cục bộ LAN, giúp trung chuyển dữ liệu giữa các máy tính.</li>
              <li><em>Khác nhau:</em> Hub gửi phát tán dữ liệu ra mọi cổng gây xung đột; Switch đọc địa chỉ MAC chuyển mạch đúng cổng đích triệt tiêu xung đột; WAP thu phát dữ liệu bằng sóng vô tuyến Wi-Fi giúp thiết bị di động kết nối không cần dây cáp.</li>
            </ul>
            <p><strong>Câu 2 (Cách thức hoạt động Router & Ý nghĩa từ "định tuyến"):</strong></p>
            <p>Router nằm ở ranh giới giữa LAN và Internet. Khi nhận gói tin, router đọc IP đích, tra cứu bảng định tuyến (routing table) để chọn cổng WAN gửi tiếp. "Định tuyến" (routing) nghĩa đen là "chọn đường đi", tức là tìm và chọn ra lộ trình tối ưu nhất để gói tin đi qua nhiều trạm trung gian đến đích.</p>
            <p><strong>Câu 3 (Chức năng Modem và các loại modem):</strong></p>
            <p>Chuyển đổi qua lại giữa tín hiệu số và tương tự/quang. Các loại: Modem quay số (Dial-up), Modem ADSL, Modem quang (Fiber Optic Modem), Modem GSM (SIM 3G/4G/5G).</p>
          </div>
        </div>

        <!-- SBT 3.6 -->
        <div class="bg-white rounded-xl border border-slate-200 shadow-sm overflow-hidden">
          <div onclick="toggleSbtAnswer('sbt3_6')" class="p-4 bg-slate-50 hover:bg-slate-100 cursor-pointer flex items-center justify-between transition-colors">
            <span class="font-bold text-slate-900 flex items-center space-x-2">
              <span class="w-6 h-6 rounded bg-rose-700 text-white flex items-center justify-center text-xs">CH P.MÁY</span>
              <span>Câu hỏi củng cố (SGK Trang 20): Vì sao phòng máy thực hành dùng cáp mạng dù không dây tiện hơn?</span>
            </span>
            <i id="icon-sbt3_6" class="ph ph-caret-down text-base text-slate-500 transition-transform"></i>
          </div>
          <div id="ans-sbt3_6" class="hidden p-5 border-t border-slate-100 bg-white text-slate-700 space-y-2 leading-relaxed">
            <div class="font-bold text-emerald-800">3 Lý do then chốt từ SGV Tin học 12:</div>
            <p><strong>1. Độ ổn định và băng thông:</strong> Cáp mạng UTP nối switch cung cấp tốc độ cao (1 Gbps ổn định) cho từng máy, không bị ảnh hưởng bởi can nhiễu sóng vô tuyến hay vật cản tường bê tông.</p>
            <p><strong>2. Giới hạn truy cập đồng thời của Wi-Fi:</strong> Mỗi thiết bị WAP thông thường chỉ chịu tải tốt từ 20 - 30 kết nối đồng thời. Trong phòng thực hành có 40 - 50 máy tính cùng tải dữ liệu nặng hoặc thi trực tuyến, sóng Wi-Fi sẽ bị nghẽn mạng nghiêm trọng (packet loss, độ trễ cao).</p>
            <p><strong>3. Trang bị phần cứng máy để bàn (PC):</strong> Hầu hết máy tính để bàn PC trong trường học trang bị sẵn cổng mạng LAN RJ45 onboard. Để dùng Wi-Fi phải mua thêm card cắm PCI hoặc USB Wi-Fi cho từng máy, gây tốn kém chi phí bảo trì và dễ bị học sinh tháo rút thất lạc.</p>
          </div>
        </div>

        <!-- SBT 3.7 -->
        <div class="bg-white rounded-xl border border-slate-200 shadow-sm overflow-hidden">
          <div onclick="toggleSbtAnswer('sbt3_7')" class="p-4 bg-slate-50 hover:bg-slate-100 cursor-pointer flex items-center justify-between transition-colors">
            <span class="font-bold text-slate-900 flex items-center space-x-2">
              <span class="w-6 h-6 rounded bg-emerald-900 text-white flex items-center justify-center text-xs">LT & VD</span>
              <span>Luyện tập & Vận dụng (SGK Trang 20): Mạng gia đình, Laptop dùng 4G, Sơ đồ trường & Wi-Fi xe khách</span>
            </span>
            <i id="icon-sbt3_7" class="ph ph-caret-down text-base text-slate-500 transition-transform"></i>
          </div>
          <div id="ans-sbt3_7" class="hidden p-5 border-t border-slate-100 bg-white text-slate-700 space-y-2 leading-relaxed">
            <div class="font-bold text-emerald-800">Giải pháp toàn diện:</div>
            <p><strong>Luyện tập 1:</strong> Dùng Modem Router Wi-Fi All-in-One. Nếu nhà nhiều tầng, kéo cáp UTP lên các tầng kết nối các WAP phụ hoặc hệ thống Mesh Wi-Fi.</p>
            <p><strong>Luyện tập 2:</strong> 3 cách: Bật Personal Hotspot trên smartphone; Dùng bộ phát Wi-Fi 4G di động có cắm SIM; Cắm dây sạc USB và bật USB Tethering.</p>
            <p><strong>Vận dụng 1:</strong> Đường cáp quang ISP -> Modem quang -> Router cân bằng tải chính -> Core Switch -> Switch phòng máy -> Máy trạm PC và WAP gắn trần.</p>
            <p><strong>Vận dụng 2:</strong> Trên xe khách lắp đặt Modem Router GSM 4G/5G chuyên dụng cắm nguồn ắc-quy xe, nhận sóng từ trạm BTS ven đường và phát lại sóng Wi-Fi cục bộ trong xe.</p>
          </div>
        </div>
      </div>
    </section>

  </main>

  <!-- FOOTER -->
  <footer class="bg-slate-900 text-slate-400 py-8 border-t border-slate-800 text-xs mt-12">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col sm:flex-row items-center justify-between gap-4">
      <div class="flex items-center space-x-2">
        <div class="w-7 h-7 rounded bg-emerald-800 text-white flex items-center justify-center font-bold text-sm">VT</div>
        <span class="font-semibold text-slate-200">VietTeach - Hệ Sinh Thái Học Liệu Số Tin Học GDPT 2018</span>
      </div>
      <div class="flex items-center space-x-4 text-slate-400">
        <a href="../../index.html" class="hover:text-emerald-400 transition-colors">Trang chủ</a>
        <a href="#muc-tieu" class="hover:text-emerald-400 transition-colors">Đầu trang</a>
        <span class="text-slate-600">|</span>
        <span>Biên soạn chuẩn SGK & SGV Kết nối tri thức</span>
      </div>
    </div>
  </footer>

  <!-- JAVASCRIPT LOGIC -->
  <script>
    // READING PROGRESS BAR
    window.addEventListener('scroll', () => {
      const winScroll = document.body.scrollTop || document.documentElement.scrollTop;
      const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
      const scrolled = (winScroll / height) * 100;
      document.getElementById('readProgressBar').style.width = scrolled + '%';
    });

    // WEB SPEECH API AUDIO NARRATION
    let isNarrating = false;
    let synth = window.speechSynthesis;
    let currentUtterance = null;

    function toggleAudioNarration() {
      if (!('speechSynthesis' in window)) {
        alert('Trình duyệt của bạn không hỗ trợ tính năng đọc tự động Web Speech API.');
        return;
      }
      const icon = document.getElementById('audioIcon');
      const text = document.getElementById('audioText');
      const btn = document.getElementById('audioNarrateBtn');

      if (isNarrating) {
        synth.cancel();
        isNarrating = false;
        icon.className = 'ph ph-speaker-high text-base';
        text.innerText = 'Đọc bài giảng';
        btn.classList.remove('bg-emerald-600', 'text-white');
        btn.classList.add('bg-emerald-50', 'text-emerald-800');
      } else {
        const textToRead = "Chào mừng các em đến với Bài 3: Một số thiết bị mạng thông dụng trong chương trình Tin học 12. Bài học này sẽ giúp các em nắm vững chức năng của bộ chia tín hiệu Hub, bộ chuyển mạch Switch, điểm truy cập không dây WAP, bộ định tuyến Router và bộ điều chế Modem. Chúc các em có một buổi học bổ ích và thú vị.";
        currentUtterance = new SpeechSynthesisUtterance(textToRead);
        currentUtterance.lang = 'vi-VN';
        currentUtterance.rate = 0.95;
        currentUtterance.onend = () => {
          isNarrating = false;
          icon.className = 'ph ph-speaker-high text-base';
          text.innerText = 'Đọc bài giảng';
          btn.classList.remove('bg-emerald-600', 'text-white');
          btn.classList.add('bg-emerald-50', 'text-emerald-800');
        };
        synth.speak(currentUtterance);
        isNarrating = true;
        icon.className = 'ph ph-speaker-slash text-base';
        text.innerText = 'Dừng đọc';
        btn.classList.remove('bg-emerald-50', 'text-emerald-800');
        btn.classList.add('bg-emerald-600', 'text-white');
      }
    }

    // TABS LOGIC
    function switchTab(tabId) {
      document.querySelectorAll('.tab-pane').forEach(el => el.classList.add('hidden'));
      document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('tab-active');
        btn.classList.add('text-slate-700');
      });
      document.getElementById(tabId).classList.remove('hidden');
      const activeBtn = document.getElementById('btn-' + tabId);
      activeBtn.classList.add('tab-active');
      activeBtn.classList.remove('text-slate-700');
    }

    // SIMULATOR LAB 1 LOGIC
    let currentMode = 'switch';
    function changeDeviceMode() {
      currentMode = document.getElementById('deviceSelector').value;
      const centralTitle = document.getElementById('centralDeviceName');
      const centralBox = document.getElementById('centralBox');
      const log = document.getElementById('packetLog');

      if (currentMode === 'hub') {
        centralTitle.innerHTML = '<i class="ph ph-broadcast text-lg"></i><span>HUB (Bộ Chia Tín Hiệu)</span>';
        centralBox.className = 'px-6 py-4 rounded-2xl bg-amber-900 border-2 border-amber-500 text-center text-white shadow-xl transition-all min-w-[200px]';
        log.innerHTML += '<div class="text-amber-400">> Đã chuyển sang chế độ HUB. Toàn bộ 4 cổng dùng chung 1 miền xung đột (Shared Collision Domain).</div>';
      } else {
        centralTitle.innerHTML = '<i class="ph ph-swap text-lg"></i><span>SWITCH (Bộ Chuyển Mạch)</span>';
        centralBox.className = 'px-6 py-4 rounded-2xl bg-emerald-900 border-2 border-emerald-500 text-center text-white shadow-xl transition-all min-w-[200px]';
        log.innerHTML += '<div class="text-emerald-400">> Đã chuyển sang chế độ SWITCH. Mỗi cổng là 1 miền xung đột độc lập, tra bảng MAC.</div>';
      }
      resetSimulation();
      log.scrollTop = log.scrollHeight;
    }

    function simulateSinglePacket() {
      const log = document.getElementById('packetLog');
      const alertBox = document.getElementById('collisionAlert');
      alertBox.classList.add('hidden');
      resetHighlights();

      document.getElementById('pc1').classList.add('border-emerald-400', 'bg-emerald-950');
      log.innerHTML += '<div class="text-slate-300">[12:00:01] PC 1 (00:1A) phát gói tin dữ liệu tới đích PC 3 (00:3C)...</div>';

      setTimeout(() => {
        if (currentMode === 'hub') {
          // Hub broadcasts to all ports
          document.getElementById('pc2').classList.add('border-amber-400');
          document.getElementById('pc3').classList.add('border-emerald-400', 'bg-emerald-950');
          document.getElementById('pc4').classList.add('border-amber-400');
          log.innerHTML += '<div class="text-amber-300">[12:00:02] HUB broadcast: Tín hiệu bị sao chép và phát tán tới TẤT CẢ các cổng (Port 2, 3, 4).</div>';
          log.innerHTML += '<div class="text-emerald-400">[12:00:03] PC 3 nhận gói tin. PC 2 và PC 4 huỷ gói vì không khớp địa chỉ.</div>';
        } else {
          // Switch unicasts to PC 3
          document.getElementById('pc3').classList.add('border-emerald-400', 'bg-emerald-950');
          log.innerHTML += '<div class="text-emerald-300">[12:00:02] SWITCH tra bảng MAC: Đích 00:3C nằm tại Port 3 -> Thiết lập kênh truyền riêng Port 1 ➜ Port 3.</div>';
          log.innerHTML += '<div class="text-emerald-400">[12:00:03] Gói tin đến PC 3 an toàn. Port 2 và Port 4 hoàn toàn thông thoáng!</div>';
        }
        log.scrollTop = log.scrollHeight;
      }, 500);
    }

    function simulateDualStreams() {
      const log = document.getElementById('packetLog');
      const alertBox = document.getElementById('collisionAlert');
      resetHighlights();

      document.getElementById('pc1').classList.add('border-emerald-400', 'bg-emerald-950');
      document.getElementById('pc2').classList.add('border-blue-400', 'bg-blue-950');
      log.innerHTML += '<div class="text-slate-300">[12:00:01] Đồng thời: PC 1 gửi tới PC 3 VÀ PC 2 gửi tới PC 4!</div>';

      setTimeout(() => {
        if (currentMode === 'hub') {
          alertBox.classList.remove('hidden');
          document.getElementById('centralBox').classList.add('border-rose-500', 'bg-rose-950');
          log.innerHTML += '<div class="text-rose-400 font-bold">[12:00:02] 💥 COLLISION! Hai luồng điện áp va chạm trên đường truyền chung của HUB!</div>';
          log.innerHTML += '<div class="text-rose-300">[12:00:03] Gói tin bị hỏng (corrupted). Cả PC 1 và PC 2 phát hiện xung đột, dừng phát và kích hoạt thuật toán Backoff chờ phát lại!</div>';
        } else {
          alertBox.classList.add('hidden');
          document.getElementById('pc3').classList.add('border-emerald-400', 'bg-emerald-950');
          document.getElementById('pc4').classList.add('border-blue-400', 'bg-blue-950');
          log.innerHTML += '<div class="text-emerald-300">[12:00:02] SWITCH chuyển mạch song song: (Port 1 ➜ Port 3) và (Port 2 ➜ Port 4).</div>';
          log.innerHTML += '<div class="text-emerald-400 font-bold">[12:00:03] ✅ ZERO COLLISION! Cả hai luồng truyền hoàn thành cùng lúc với 100% băng thông!</div>';
        }
        log.scrollTop = log.scrollHeight;
      }, 600);
    }

    function resetSimulation() {
      resetHighlights();
      document.getElementById('collisionAlert').classList.add('hidden');
      const centralBox = document.getElementById('centralBox');
      if (currentMode === 'hub') {
        centralBox.className = 'px-6 py-4 rounded-2xl bg-amber-900 border-2 border-amber-500 text-center text-white shadow-xl transition-all min-w-[200px]';
      } else {
        centralBox.className = 'px-6 py-4 rounded-2xl bg-emerald-900 border-2 border-emerald-500 text-center text-white shadow-xl transition-all min-w-[200px]';
      }
    }

    function resetHighlights() {
      ['pc1', 'pc2', 'pc3', 'pc4'].forEach(id => {
        const el = document.getElementById(id);
        el.className = 'w-24 p-2.5 rounded-xl bg-slate-800 border-2 border-slate-600 text-center text-white transition-all shadow-md';
      });
    }

    // SIMULATOR LAB 2 LOGIC
    const scenarioData = {
      home: {
        title: 'Sơ đồ kiến trúc mạng: Nhà ở gia đình 2 - 3 tầng',
        diagram: `Đường cáp quang ISP 
  └── [Modem Router Wi-Fi All-in-One] (Đặt tại Tầng 1)
        ├── Cổng LAN 1 ────── Smart TV / Android Box Tầng 1
        ├── Wi-Fi Tầng 1 ──── Điện thoại, Laptop phòng khách
        └── Cổng LAN 2 (Kéo cáp UTP xuyên tầng)
              └── [WAP Phụ / Mesh Wi-Fi Node] (Đặt tại Tầng 2 & 3)
                    ├── Wi-Fi Tầng 2, 3 ── Điện thoại, Tablet phòng ngủ
                    └── Cổng LAN WAP ───── Máy tính để bàn PC học tập`,
        desc: '<strong>Nguyên lý thiết kế:</strong> Tường bê tông và sàn nhà gây suy hao sóng Wi-Fi cực mạnh. Vì vậy, giải pháp tối ưu là dùng cáp mạng kéo từ Router chính tầng 1 lên các WAP phụ (hoặc các cục Mesh có dây Ethernet backhaul) tại các tầng trên để sóng Wi-Fi phủ đều khắp nhà với tốc độ cao nhất.',
        bw: '150 - 300 Mbps',
        ping: '< 5 ms',
        users: '10 - 25 thiết bị',
        risk: 'Rất thấp (< 2%)',
        tip: '<strong>Khuyến nghị VietTeach:</strong> Không nên dùng bộ kích sóng Wi-Fi (Repeater không dây thu phát lại) vì sẽ giảm 50% băng thông và tăng độ trễ; luôn ưu tiên đi dây cáp mạng đến WAP phụ.'
      },
      school: {
        title: 'Sơ đồ kiến trúc mạng: Phòng máy trường học (45 Máy trạm PC)',
        diagram: `Cáp quang Doanh nghiệp (ISP)
  └── [Modem Quang Chuyên Dụng]
        └── [Router Cân Bằng Tải Chính] (Tủ mạng Server)
              └── [Core Switch Gigabit 24 Cổng]
                    ├── [Switch Nhánh 1 (24 Cổng)] ──> 22 Máy PC Dãy A (Cáp Cat6 RJ45)
                    ├── [Switch Nhánh 2 (24 Cổng)] ──> 23 Máy PC Dãy B (Cáp Cat6 RJ45)
                    └── [High-Density WAP Gắn Trần] ──> Wi-Fi Giáo viên (Isolated VLAN)`,
        desc: '<strong>Nguyên lý thiết kế:</strong> Khi 45 máy tính cùng lúc thi trực tuyến hoặc tải bài giảng, lưu lượng mạng cực lớn. Cáp mạng Cat6 có dây cắm switch đảm bảo tốc độ 1000 Mbps không rung giật. Tách riêng mạng Wi-Fi giáo viên vào VLAN riêng để đảm bảo an toàn.',
        bw: '500 - 1000 Mbps (1 Gbps)',
        ping: '< 2 ms',
        users: '45 PC cố định + 10 di động',
        risk: 'Gần như bằng 0 (0.1%)',
        tip: '<strong>Khuyến nghị VietTeach:</strong> Không bao giờ triển khai Wi-Fi cho 45 máy phòng thực hành vì trạm WAP sẽ quá tải số phiên đồng thời, gây trễ hàng loạt khi nộp bài thi.'
      },
      bus: {
        title: 'Sơ đồ kiến trúc mạng: Xe khách giường nằm đường dài',
        diagram: `Trạm phát sóng di động BTS (Dọc Quốc lộ)
  │ (Sóng vô tuyến 4G / 5G LTE)
  └── [Ăng-ten Ngoài Mui Xe]
        └── [Modem Router GSM 4G/5G Công Nghiệp] (Nguồn 12V/24V Ắc-quy xe)
              ├── Bộ Phát Wi-Fi Nội Bộ (2.4 GHz) ──> 30 - 40 Hành khách lướt web
              └── Cổng LAN RJ45 ──────────────────> Camera giám sát hành trình`,
        desc: '<strong>Nguyên lý thiết kế:</strong> Thiết bị Modem GSM chuyên dụng có khả năng chịu rung lắc, nhiệt độ cao và biến thiên điện áp trên xe. Thiết bị tự động chuyển vùng (handover) giữa các trạm BTS khi xe chạy tốc độ cao trên đường cao tốc.',
        bw: '30 - 80 Mbps (Phụ thuộc sóng di động)',
        ping: '20 - 45 ms',
        users: '30 - 45 hành khách',
        risk: 'Trung bình (Khi vào vùng đèo núi)',
        tip: '<strong>Khuyến nghị VietTeach:</strong> Thiết bị cần cài đặt giới hạn băng thông (QoS) trên mỗi hành khách để tránh trường hợp 1 người tải video làm nghẽn toàn bộ xe.'
      }
    };

    function loadScenario(type) {
      const data = scenarioData[type];
      document.getElementById('scenTitle').innerHTML = '<i class="ph ph-network text-emerald-700 text-lg"></i><span>' + data.title + '</span>';
      document.getElementById('scenDiagram').innerText = data.diagram;
      document.getElementById('scenDesc').innerHTML = data.desc;

      const m = document.getElementById('scenMetrics');
      m.innerHTML = `
        <div class="flex justify-between items-center pb-2 border-b border-emerald-200/60">
          <span class="text-slate-600">Băng thông Internet:</span>
          <span class="font-bold text-emerald-900">\${data.bw}</span>
        </div>
        <div class="flex justify-between items-center pb-2 border-b border-emerald-200/60">
          <span class="text-slate-600">Độ trễ trung bình:</span>
          <span class="font-bold text-emerald-900">\${data.ping}</span>
        </div>
        <div class="flex justify-between items-center pb-2 border-b border-emerald-200/60">
          <span class="text-slate-600">Số thiết bị đồng thời:</span>
          <span class="font-bold text-emerald-900">\${data.users}</span>
        </div>
        <div class="flex justify-between items-center pb-2 border-b border-emerald-200/60">
          <span class="text-slate-600">Nguy cơ nghẽn mạng:</span>
          <span class="font-bold text-emerald-700">\${data.risk}</span>
        </div>
        <div class="p-2.5 rounded-lg bg-white/80 border border-emerald-300 text-emerald-950 text-[11px] leading-relaxed">
          \${data.tip}
        </div>
      `;

      document.querySelectorAll('.scen-btn').forEach(btn => {
        btn.className = 'scen-btn px-4 py-2 rounded-xl text-xs font-bold bg-slate-100 text-slate-700 hover:bg-slate-200 transition-all';
      });
      document.getElementById('btn-scen-' + type).className = 'scen-btn px-4 py-2 rounded-xl text-xs font-bold bg-emerald-800 text-white shadow-sm transition-all';
    }

    // QUIZ GRADING LOGIC
    function gradeQuizFormat1() {
      const answers = { q1: 'B', q2: 'C', q3: 'B', q4: 'B' };
      let score = 0;
      for (let k in answers) {
        const selected = document.querySelector(`input[name="\${k}"]:checked`);
        if (selected && selected.value === answers[k]) score++;
      }
      const res = document.getElementById('resultFormat1');
      if (score === 4) {
        res.innerHTML = '<span class="text-emerald-700">Xuất sắc! Đạt 4/4 điểm (100%)</span>';
      } else {
        res.innerHTML = `<span class="text-amber-700">Đạt \${score}/4 điểm. Hãy xem lại phần lý thuyết Hub và Switch!</span>`;
      }
    }

    function gradeQuizFormat2() {
      const correctAnswers = {
        tf1_a: 'T', tf1_b: 'F', tf1_c: 'T', tf1_d: 'F',
        tf2_a: 'T', tf2_b: 'T', tf2_c: 'F', tf2_d: 'T'
      };
      let score = 0;
      for (let k in correctAnswers) {
        const selected = document.querySelector(`input[name="\${k}"]:checked`);
        if (selected && selected.value === correctAnswers[k]) score++;
      }
      const res = document.getElementById('resultFormat2');
      if (score === 8) {
        res.innerHTML = '<span class="text-teal-700">Tuyệt vời! Đúng 8/8 mệnh đề (100%)</span>';
      } else {
        res.innerHTML = `<span class="text-amber-700">Đạt \${score}/8 mệnh đề đúng. Chú ý các câu về cơ chế của Hub và Modem!</span>`;
      }
    }

    function gradeQuizFormat3() {
      const keyWords = {
        blank1: ['xung đột', 'xung dot'],
        blank2: ['rj45', 'rj-45'],
        blank3: ['modem'],
        blank4: ['ip', 'địa chỉ ip', 'dia chi ip']
      };
      let score = 0;
      for (let k in keyWords) {
        const inp = document.getElementById(k);
        const val = inp.value.trim().toLowerCase();
        if (keyWords[k].includes(val)) {
          inp.classList.remove('blank-wrong');
          inp.classList.add('blank-correct');
          score++;
        } else {
          inp.classList.remove('blank-correct');
          inp.classList.add('blank-wrong');
        }
      }
      const res = document.getElementById('resultFormat3');
      if (score === 4) {
        res.innerHTML = '<span class="text-emerald-700">Chính xác hoàn toàn! Đạt 4/4 điểm (100%)</span>';
      } else {
        res.innerHTML = `<span class="text-amber-700">Đạt \${score}/4 câu đúng. Xem lại từ khóa (xung đột, RJ45, Modem, IP)!</span>`;
      }
    }

    // TOGGLE SBT ANSWERS
    function toggleSbtAnswer(id) {
      const ans = document.getElementById('ans-' + id);
      const icon = document.getElementById('icon-' + id);
      if (ans.classList.contains('hidden')) {
        ans.classList.remove('hidden');
        icon.classList.add('rotate-180');
      } else {
        ans.classList.add('hidden');
        icon.classList.remove('rotate-180');
      }
    }

    function toggleAllSbt(show) {
      ['sbt3_1', 'sbt3_2', 'sbt3_3', 'sbt3_4', 'sbt3_5', 'sbt3_6', 'sbt3_7'].forEach(id => {
        const ans = document.getElementById('ans-' + id);
        const icon = document.getElementById('icon-' + id);
        if (show) {
          ans.classList.remove('hidden');
          icon.classList.add('rotate-180');
        } else {
          ans.classList.add('hidden');
          icon.classList.remove('rotate-180');
        }
      });
    }
  </script>
</body>
</html>'''

    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"[OK] Đã tạo thành công file HTML tương tác: {out_file}")

if __name__ == "__main__":
    generate_lop12_bai03_html()
