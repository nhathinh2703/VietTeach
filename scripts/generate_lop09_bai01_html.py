# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 1: Thế giới kĩ thuật số (Tin học 9 KNTT)
Bao gồm đầy đủ 8 mục sư phạm theo quy chuẩn VietTeach:
1. Yêu cầu cần đạt chuẩn GDPT 2018
2. Khởi động tương tác (Tình huống đối thoại An & Khoa)
3. Khám phá kiến thức cốt lõi (Tabs trực quan & Bảng so sánh chuyên sâu)
4. Sandbox tương tác: Bản đồ Thiết bị Kĩ thuật số quanh ta & Mô phỏng Sức mạnh Siêu máy tính
5. Công cụ thực hành: Thang đo Cân bằng số Digital Wellbeing
6. Đánh giá trắc nghiệm 3 định dạng chuẩn GDPT 2018 có chấm điểm tức thì
7. Tóm tắt cốt lõi & Vận dụng thực tế (Nghiên cứu Smartwatch)
8. Hướng dẫn giải chi tiết toàn bộ câu hỏi & bài tập SGK/SGV có nút toggle ẩn/hiện đáp án
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

def generate_lop09_bai01_html():
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-09")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "bai-01-the-gioi-ki-thuat-so.html")

    html_content = '''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Môn Tin học 9 - Bài 1: Thế giới kĩ thuật số | VietTeach</title>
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
    .tab-active { background-color: #0f766e !important; color: #ffffff !important; }
    .device-active { border-color: #0d9488 !important; background-color: #f0fdfa !important; }
    @keyframes pulseSoft { 0%, 100% { opacity: 1; } 50% { opacity: 0.6; } }
  </style>
</head>
<body class="bg-slate-50 text-slate-800 antialiased min-h-screen flex flex-col">

  <!-- TOP APP BAR -->
  <header class="sticky top-0 z-50 bg-white/95 backdrop-blur border-b border-slate-200">
    <div class="max-w-6xl mx-auto px-4 h-14 flex items-center justify-between">
      <div class="flex items-center gap-3">
        <a href="../../index.html" class="flex items-center gap-1.5 text-xs font-semibold text-slate-600 hover:text-emerald-700 transition">
          <i class="ph-bold ph-arrow-left text-sm"></i>
          <span>Danh mục bài học</span>
        </a>
        <span class="text-slate-300">|</span>
        <span class="text-xs font-medium text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">
          Tin học 9 • Chủ đề 1
        </span>
      </div>
      <div class="flex items-center gap-2">
        <button onclick="window.print()" class="p-1.5 text-slate-500 hover:text-emerald-700 hover:bg-slate-100 rounded-lg transition" title="In / Lưu PDF">
          <i class="ph-bold ph-printer text-base"></i>
        </button>
        <button onclick="toggleAudioNarration()" id="audioBtn" class="p-1.5 text-slate-500 hover:text-emerald-700 hover:bg-slate-100 rounded-lg transition" title="Đọc bài học">
          <i class="ph-bold ph-speaker-high text-base"></i>
        </button>
        <button onclick="toggleFullScreen()" class="p-1.5 text-slate-500 hover:text-emerald-700 hover:bg-slate-100 rounded-lg transition" title="Toàn màn hình">
          <i class="ph-bold ph-arrows-out text-base"></i>
        </button>
      </div>
    </div>
    <!-- Reading Progress Bar -->
    <div class="w-full bg-slate-100 h-1">
      <div id="readProgressBar" class="bg-gradient-to-r from-emerald-600 to-teal-500 h-1 w-0 transition-all duration-150"></div>
    </div>
  </header>

  <!-- LESSON HERO -->
  <section class="bg-gradient-to-br from-emerald-900 via-teal-900 to-slate-900 text-white py-10 px-4 shadow-inner">
    <div class="max-w-5xl mx-auto space-y-4">
      <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/20 border border-emerald-400/30 text-emerald-300 text-xs font-medium">
        <i class="ph-bold ph-cpu"></i>
        <span>Chương trình GDPT 2018 • Bộ sách Kết nối tri thức với cuộc sống</span>
      </div>
      <h1 class="text-2xl md:text-4xl font-extrabold tracking-tight">
        Bài 1: Thế Giới Kĩ Thuật Số
      </h1>
      <p class="text-emerald-100/90 text-sm md:text-base max-w-3xl leading-relaxed">
        Khám phá sự hiện diện của các thiết bị có gắn bộ xử lí thông tin trong mọi lĩnh vực đời sống, sức mạnh vượt trội của máy tính trong khoa học kĩ thuật và tác động sâu sắc của công nghệ thông tin lên giáo dục và xã hội.
      </p>
      <div class="flex flex-wrap items-center gap-3 pt-2 text-xs text-emerald-200">
        <span class="flex items-center gap-1"><i class="ph-bold ph-clock"></i> Thời lượng: 2 tiết (90 phút)</span>
        <span class="flex items-center gap-1"><i class="ph-bold ph-book-open"></i> SGK Tin học 9: Trang 5 – 8</span>
        <span class="flex items-center gap-1"><i class="ph-bold ph-sparkle"></i> Mô phỏng Bản đồ thiết bị & Siêu máy tính</span>
      </div>
    </div>
  </section>

  <!-- QUICK NAV TABS -->
  <nav class="sticky top-14 z-40 bg-white/95 backdrop-blur border-b border-slate-200 shadow-sm overflow-x-auto">
    <div class="max-w-5xl mx-auto px-4 flex items-center gap-1 py-2 text-xs font-semibold whitespace-nowrap">
      <a href="#sec-muctieu" class="px-3 py-1.5 rounded-lg text-slate-700 hover:bg-slate-100 transition">1. Mục tiêu</a>
      <a href="#sec-khoidong" class="px-3 py-1.5 rounded-lg text-slate-700 hover:bg-slate-100 transition">2. Khởi động</a>
      <a href="#sec-kienthuc" class="px-3 py-1.5 rounded-lg text-slate-700 hover:bg-slate-100 transition">3. Khám phá kiến thức</a>
      <a href="#sec-sandbox" class="px-3 py-1.5 rounded-lg bg-teal-50 text-teal-800 hover:bg-teal-100 transition flex items-center gap-1">
        <i class="ph-bold ph-map-trifold"></i> 4. Bản đồ thiết bị số
      </a>
      <a href="#sec-luyentap" class="px-3 py-1.5 rounded-lg text-slate-700 hover:bg-slate-100 transition">5. Luyện tập</a>
      <a href="#sec-vandung" class="px-3 py-1.5 rounded-lg text-slate-700 hover:bg-slate-100 transition">6. Vận dụng Smartwatch</a>
      <a href="#sec-danhgia" class="px-3 py-1.5 rounded-lg text-slate-700 hover:bg-slate-100 transition">7. Đánh giá 3 dạng</a>
      <a href="#sec-sbt" class="px-3 py-1.5 rounded-lg text-emerald-800 font-bold bg-emerald-50 hover:bg-emerald-100 transition flex items-center gap-1">
        <i class="ph-bold ph-check-circle"></i> 8. Giải bài tập SGK/SGV
      </a>
    </div>
  </nav>

  <!-- MAIN STUDY BODY -->
  <main class="max-w-5xl mx-auto px-4 py-8 space-y-10 flex-1 w-full">

    <!-- 1. MỤC TIÊU BÀI HỌC -->
    <section id="sec-muctieu" class="study-card bg-white border border-slate-200 rounded-2xl p-6 shadow-sm">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4 mb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-800 flex items-center justify-center text-xl">
          <i class="ph-bold ph-target"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">1. Mục tiêu bài học (Yêu cầu cần đạt)</h2>
          <p class="text-xs text-slate-500">Chuẩn năng lực và phẩm chất chương trình Tin học 9</p>
        </div>
      </div>
      <div class="grid md:grid-cols-3 gap-4 text-xs">
        <div class="p-4 rounded-xl bg-emerald-50/70 border border-emerald-200/60 space-y-2">
          <span class="font-bold text-emerald-900 text-sm flex items-center gap-1.5">
            <i class="ph-bold ph-check-circle"></i> Về kiến thức
          </span>
          <ul class="space-y-1.5 text-slate-700 list-disc list-inside">
            <li>Nhận biết được sự có mặt của các thiết bị có gắn bộ xử lí thông tin ở khắp mọi nơi và nêu được ví dụ minh họa cụ thể.</li>
            <li>Nêu được khả năng của máy tính (tính toán, lưu trữ, kết nối) và chỉ ra một số ứng dụng thực tế trong KHKT và đời sống.</li>
            <li>Giải thích được tác động của công nghệ thông tin lên giáo dục và xã hội qua các ví dụ cụ thể.</li>
          </ul>
        </div>
        <div class="p-4 rounded-xl bg-teal-50/70 border border-teal-200/60 space-y-2">
          <span class="font-bold text-teal-900 text-sm flex items-center gap-1.5">
            <i class="ph-bold ph-wrench"></i> Về năng lực
          </span>
          <ul class="space-y-1.5 text-slate-700 list-disc list-inside">
            <li><strong>NLa:</strong> Khai thác, sử dụng các thiết bị thông minh phục vụ học tập và đời sống số hàng ngày.</li>
            <li><strong>NLd:</strong> Tự học và khai thác tài nguyên học liệu số mở trên mạng Internet một cách hiệu quả.</li>
            <li><strong>NLe:</strong> Giao tiếp và hợp tác văn minh, an toàn trong không gian mạng kĩ thuật số.</li>
          </ul>
        </div>
        <div class="p-4 rounded-xl bg-amber-50/70 border border-amber-200/60 space-y-2">
          <span class="font-bold text-amber-900 text-sm flex items-center gap-1.5">
            <i class="ph-bold ph-heart"></i> Về phẩm chất
          </span>
          <ul class="space-y-1.5 text-slate-700 list-disc list-inside">
            <li><strong>Chăm chỉ:</strong> Tích cực tìm tòi, tra cứu tri thức từ các nguồn học liệu kĩ thuật số uy tín.</li>
            <li><strong>Trách nhiệm:</strong> Sử dụng công nghệ số đúng mực; tránh e ngại hoặc lạm dụng; có ý thức giữ gìn sức khỏe mắt và cột sống.</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- 2. KHỞI ĐỘNG -->
    <section id="sec-khoidong" class="study-card bg-white border border-slate-200 rounded-2xl p-6 shadow-sm space-y-4">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-amber-100 text-amber-800 flex items-center justify-center text-xl">
          <i class="ph-bold ph-lightbulb-filament"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">2. Hoạt động khởi động: Bí mật sau những đồ dùng thông minh</h2>
          <p class="text-xs text-slate-500">Tình huống thảo luận mở đầu (SGK Trang 5)</p>
        </div>
      </div>

      <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
        <div class="flex items-start gap-3">
          <span class="w-7 h-7 rounded-full bg-emerald-600 text-white font-bold flex items-center justify-center text-xs flex-shrink-0">An</span>
          <p class="text-slate-700 bg-white p-3 rounded-xl border border-slate-200 shadow-sm">
            "Bộ xử lí là thành phần quan trọng của máy tính, thường được gọi là 'bộ não' của máy tính. Nhưng liệu có phải chỉ máy tính mới có bộ xử lí không?"
          </p>
        </div>
        <div class="flex items-start gap-3">
          <span class="w-7 h-7 rounded-full bg-teal-600 text-white font-bold flex items-center justify-center text-xs flex-shrink-0">Khoa</span>
          <p class="text-slate-700 bg-teal-50/60 p-3 rounded-xl border border-teal-200 shadow-sm">
            "Bộ xử lí không chỉ xuất hiện trong máy tính để bàn hay máy tính xách tay mà nhiều thiết bị điện tử khác cũng cần bộ xử lí để hoạt động như ti vi kĩ thuật số hay robot lau nhà,..."
          </p>
        </div>
        <div class="flex items-start gap-3">
          <span class="w-7 h-7 rounded-full bg-emerald-600 text-white font-bold flex items-center justify-center text-xs flex-shrink-0">An</span>
          <p class="text-slate-700 bg-white p-3 rounded-xl border border-slate-200 shadow-sm">
            "Thế thì còn nhiều thiết bị nữa có gắn bộ xử lí ở xung quanh chúng ta!"
          </p>
        </div>
      </div>

      <div class="p-4 bg-emerald-50 rounded-xl border border-emerald-200 text-xs">
        <p class="font-bold text-emerald-950 mb-2">Thử thách khởi động: Theo em, điều gì giúp các thiết bị điện tử thông minh có thể "hiểu" và thực thi mệnh lệnh?</p>
        <div class="grid md:grid-cols-2 gap-2">
          <button onclick="checkWarmupAnswer(false)" class="warmup-btn text-left p-3 rounded-lg bg-white border border-slate-200 hover:border-emerald-500 transition">
            A. Các thiết bị nối dây điện đặc biệt dẫn thẳng tới vệ tinh vũ trụ.
          </button>
          <button onclick="checkWarmupAnswer(true)" class="warmup-btn text-left p-3 rounded-lg bg-white border border-slate-200 hover:border-emerald-500 transition">
            B. Thiết bị đã được tích hợp một bộ xử lí thông tin (vi xử lí) nhỏ gọn để tự động hóa xử lí dữ liệu nhị phân.
          </button>
        </div>
        <div id="warmupFeedback" class="hidden mt-3 p-3 rounded-lg font-medium"></div>
      </div>
    </section>

    <!-- 3. KHÁM PHÁ KIẾN THỨC CỐT LÕI -->
    <section id="sec-kienthuc" class="study-card bg-white border border-slate-200 rounded-2xl p-6 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-teal-100 text-teal-800 flex items-center justify-center text-xl">
          <i class="ph-bold ph-book-open"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">3. Khám phá kiến thức cốt lõi (SGK Trang 5 – 8)</h2>
          <p class="text-xs text-slate-500">3 đơn vị bài học trọng tâm chuẩn chương trình GDPT 2018</p>
        </div>
      </div>

      <!-- TAB BUTTONS -->
      <div class="flex flex-wrap gap-2 border-b border-slate-200 pb-3 text-xs font-semibold">
        <button onclick="switchTab('tab-muc1', this)" class="tab-btn tab-active px-4 py-2 rounded-xl border border-teal-600 bg-teal-700 text-white transition">
          1. Thế giới kĩ thuật số
        </button>
        <button onclick="switchTab('tab-muc2', this)" class="tab-btn px-4 py-2 rounded-xl border border-slate-200 bg-slate-100 text-slate-700 hover:bg-slate-200 transition">
          2. Khả năng & Ứng dụng máy tính
        </button>
        <button onclick="switchTab('tab-muc3', this)" class="tab-btn px-4 py-2 rounded-xl border border-slate-200 bg-slate-100 text-slate-700 hover:bg-slate-200 transition">
          3. Tác động của CNTT
        </button>
      </div>

      <!-- TAB 1: THẾ GIỚI KĨ THUẬT SỐ -->
      <div id="tab-muc1" class="tab-content space-y-5 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-900 text-sm flex items-center gap-2">
            <i class="ph-bold ph-cpu text-teal-600"></i>
            Hoạt động 1: Tìm hiểu ti vi kĩ thuật số (Hình 1.1 SGK Trang 5)
          </h3>
          <p class="text-slate-700 leading-relaxed">
            Hầu hết ti vi được sử dụng hiện nay là <strong>ti vi kĩ thuật số (Smart TV)</strong>. Khi em nhấn nút chuyển kênh trên remote từ xa, ti vi tiếp nhận thông tin (tín hiệu hồng ngoại/bluetooth), giải mã dãy bit, xử lí thông tin và chuyển kênh theo yêu cầu. Để làm được điều đó, ti vi bắt buộc phải được gắn một <strong>bộ xử lí thông tin (vi xử lí)</strong>.
          </p>
          <div class="grid md:grid-cols-3 gap-3 pt-2 text-xs">
            <div class="p-3 bg-white rounded-lg border border-slate-200">
              <span class="font-bold text-teal-800 block mb-1">1. Đầu vào (Input):</span>
              Tiếp nhận tín hiệu hồng ngoại hoặc sóng vô tuyến phát ra từ nút bấm remote hoặc giọng nói điều khiển.
            </div>
            <div class="p-3 bg-white rounded-lg border border-slate-200">
              <span class="font-bold text-teal-800 block mb-1">2. Xử lí (Process):</span>
              Vi xử lí bên trong ti vi giải mã tín hiệu thành dãy bit, tra cứu lệnh và gọi chương trình tương ứng.
            </div>
            <div class="p-3 bg-white rounded-lg border border-slate-200">
              <span class="font-bold text-teal-800 block mb-1">3. Đầu ra (Output):</span>
              Màn hình thay đổi hình ảnh kênh mới, loa phát âm thanh, giao diện hiển thị thông báo.
            </div>
          </div>
        </div>

        <!-- 4 thiết bị Hình 1.2 -->
        <div class="space-y-3">
          <h3 class="font-bold text-slate-900 text-sm flex items-center gap-2">
            <i class="ph-bold ph-squares-four text-teal-600"></i>
            Bốn thiết bị kĩ thuật số tiêu biểu (Hình 1.2 SGK Trang 6)
          </h3>
          <div class="grid md:grid-cols-2 gap-3 text-xs">
            <div class="p-4 rounded-xl bg-white border border-slate-200 hover:border-teal-400 transition space-y-2">
              <div class="flex items-center justify-between">
                <span class="font-bold text-teal-900 text-sm">a) Bảng điện tử</span>
                <span class="px-2 py-0.5 rounded bg-teal-100 text-teal-800 font-semibold text-[10px]">Giao thông & Dịch vụ</span>
              </div>
              <p class="text-slate-600">Xuất hiện tại nhà ga, sân bay, cổng bệnh viện, bảng chứng khoán. Tự động nhận dữ liệu số từ máy chủ để hiển thị giờ tàu bay, cửa ra máy bay theo thời gian thực.</p>
            </div>
            <div class="p-4 rounded-xl bg-white border border-slate-200 hover:border-teal-400 transition space-y-2">
              <div class="flex items-center justify-between">
                <span class="font-bold text-teal-900 text-sm">b) Máy chụp cắt lớp (CT Scanner)</span>
                <span class="px-2 py-0.5 rounded bg-emerald-100 text-emerald-800 font-semibold text-[10px]">Y tế công nghệ cao</span>
              </div>
              <p class="text-slate-600">Sử dụng chùm tia X quay quanh cơ thể và vi xử lí tốc độ cao để tính toán, tái tạo hàng nghìn lát cắt 3D chi tiết nội tạng bên trong cơ thể bệnh nhân.</p>
            </div>
            <div class="p-4 rounded-xl bg-white border border-slate-200 hover:border-teal-400 transition space-y-2">
              <div class="flex items-center justify-between">
                <span class="font-bold text-teal-900 text-sm">c) Robot lắp ráp tự động</span>
                <span class="px-2 py-0.5 rounded bg-blue-100 text-blue-800 font-semibold text-[10px]">Công nghiệp chế tạo</span>
              </div>
              <p class="text-slate-600">Cánh tay robot công nghiệp trong nhà máy sản xuất ô tô, vi mạch điện tử. Làm việc bền bỉ, chính xác đến từng phần mười milimet trong môi trường độc hại.</p>
            </div>
            <div class="p-4 rounded-xl bg-white border border-slate-200 hover:border-teal-400 transition space-y-2">
              <div class="flex items-center justify-between">
                <span class="font-bold text-teal-900 text-sm">d) Xe ô tô tự lái</span>
                <span class="px-2 py-0.5 rounded bg-purple-100 text-purple-800 font-semibold text-[10px]">Giao thông thông minh</span>
              </div>
              <p class="text-slate-600">Trang bị hệ thống camera AI, radar, lidar và máy tính trung tâm để tự nhận diện làn đường, biển báo, chướng ngại vật và điều khiển xe an toàn không cần tài xế.</p>
            </div>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-teal-50 border border-teal-200 text-teal-950">
          <p class="font-bold flex items-center gap-1.5 mb-1 text-sm">
            <i class="ph-bold ph-lightbulb"></i> Hộp kiến thức cốt lõi (SGK Trang 6)
          </p>
          <p class="leading-relaxed">
            Thiết bị được gắn bộ xử lí hiện diện xung quanh ta. Chúng giúp con người <strong>tự động hoá một phần hoạt động xử lí thông tin</strong> và xuất hiện trong hầu hết các lĩnh vực kinh tế, xã hội và đời sống,...
          </p>
        </div>
      </div>

      <!-- TAB 2: KHẢ NĂNG & ỨNG DỤNG MÁY TÍNH -->
      <div id="tab-muc2" class="tab-content hidden space-y-5 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-900 text-sm flex items-center gap-2">
            <i class="ph-bold ph-lightning text-teal-600"></i>
            Ba khả năng vượt trội của máy tính điện tử (SGK Trang 6)
          </h3>
          <div class="grid md:grid-cols-3 gap-3">
            <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-1.5">
              <span class="font-bold text-teal-800 flex items-center gap-1">
                <i class="ph-bold ph-gauge"></i> 1. Tính toán siêu tốc & chính xác
              </span>
              <p class="text-slate-600">Thực hiện hàng tỉ đến hàng triệu tỉ phép tính trong 1 giây (TeraFLOPS, PetaFLOPS) một cách bền bỉ 24/7 với độ chính xác cao.</p>
            </div>
            <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-1.5">
              <span class="font-bold text-teal-800 flex items-center gap-1">
                <i class="ph-bold ph-database"></i> 2. Lưu trữ dung lượng khổng lồ
              </span>
              <p class="text-slate-600">Lưu trữ hàng Terabyte đến Petabyte dữ liệu đa phương tiện (văn bản, hình ảnh, âm thanh, video 4K/8K, bản đồ gen người).</p>
            </div>
            <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-1.5">
              <span class="font-bold text-teal-800 flex items-center gap-1">
                <i class="ph-bold ph-globe"></i> 3. Kết nối mạng toàn cầu
              </span>
              <p class="text-slate-600">Kết nối Internet qua cáp quang biển, 5G/6G, vệ tinh tốc độ cao, truyền tải tri thức tức thì qua mọi lục địa.</p>
            </div>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-white border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-900 text-sm flex items-center gap-2">
            <i class="ph-bold ph-rocket text-teal-600"></i>
            Ứng dụng của máy tính trong Khoa học kĩ thuật & Đời sống (SGK Trang 7)
          </h3>
          <div class="grid md:grid-cols-2 gap-4">
            <div class="p-3 rounded-lg bg-teal-50/50 border border-teal-200 space-y-2">
              <span class="font-bold text-teal-900 block text-xs">Khoa học kĩ thuật & Vũ trụ:</span>
              <ul class="list-disc list-inside space-y-1 text-slate-700">
                <li><strong>Siêu máy tính (Supercomputer):</strong> Mô phỏng khí tượng, bão lụt, cấu trúc nguyên tử và phản ứng hạt nhân phức tạp.</li>
                <li><strong>Kính viễn vọng không gian Hubble (Hình 1.3):</strong> Cỗ máy xử lí dữ liệu hàng triệu USD gửi ảnh các thiên hà xa xôi về Trái Đất.</li>
                <li><strong>Máy tính hiệu năng cao (HPC):</strong> Mô phỏng khí động lực học của máy bay phản lực và tên lửa vũ trụ.</li>
              </ul>
            </div>
            <div class="p-3 rounded-lg bg-emerald-50/50 border border-emerald-200 space-y-2">
              <span class="font-bold text-emerald-900 block text-xs">Đời sống xã hội & Kinh tế:</span>
              <ul class="list-disc list-inside space-y-1 text-slate-700">
                <li><strong>Y tế:</strong> Quản lí bệnh án điện tử, robot hỗ trợ phẫu thuật, chẩn đoán bệnh từ xa (Telemedicine).</li>
                <li><strong>Giao thông thông minh:</strong> Ô tô tự lái (Hình 1.4), hệ thống thu phí tự động không dừng ETC, điều khiển đèn tín hiệu.</li>
                <li><strong>Thương mại & Làm việc:</strong> Thanh toán mã QR, mua sắm online, làm việc từ xa, học tập trực tuyến.</li>
              </ul>
            </div>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-teal-50 border border-teal-200 text-teal-950">
          <p class="font-bold flex items-center gap-1.5 mb-1 text-sm">
            <i class="ph-bold ph-lightbulb"></i> Hộp kiến thức cốt lõi (SGK Trang 7)
          </p>
          <p class="leading-relaxed">
            Máy tính có khả năng <strong>tính toán nhanh, bền bỉ, chính xác; lưu trữ dữ liệu với dung lượng lớn; kết nối toàn cầu với tốc độ cao</strong>. Máy tính được ứng dụng hiệu quả trong nhiều lĩnh vực của khoa học kĩ thuật và đời sống.
          </p>
        </div>
      </div>

      <!-- TAB 3: TÁC ĐỘNG CỦA CNTT -->
      <div id="tab-muc3" class="tab-content hidden space-y-5 text-xs md:text-sm">
        <div class="grid md:grid-cols-2 gap-4">
          <div class="p-4 rounded-xl bg-emerald-50/70 border border-emerald-200 space-y-3">
            <div class="flex items-center gap-2 text-emerald-900 font-bold text-sm">
              <i class="ph-bold ph-thumbs-up"></i> Tác động tích cực to lớn
            </div>
            <ul class="space-y-2 text-slate-700">
              <li class="flex items-start gap-1.5">
                <i class="ph-bold ph-check text-emerald-600 mt-0.5"></i>
                <span><strong>Giảm bớt sự phụ thuộc không gian/thời gian:</strong> Nhắn tin, họp trực tuyến, video call với người thân ở cách nửa vòng Trái Đất trong tích tắc.</span>
              </li>
              <li class="flex items-start gap-1.5">
                <i class="ph-bold ph-check text-emerald-600 mt-0.5"></i>
                <span><strong>Bình đẳng tiếp cận tri thức:</strong> Kho học liệu trực tuyến mở, bài giảng tương tác đa phương tiện, phần mềm mô phỏng miễn phí cho mọi học sinh.</span>
              </li>
              <li class="flex items-start gap-1.5">
                <i class="ph-bold ph-check text-emerald-600 mt-0.5"></i>
                <span><strong>Thúc đẩy học tập suốt đời:</strong> Tự học lập trình, ngoại ngữ, kĩ năng nghề nghiệp mọi lúc mọi nơi.</span>
              </li>
            </ul>
          </div>

          <div class="p-4 rounded-xl bg-rose-50/70 border border-rose-200 space-y-3">
            <div class="flex items-center gap-2 text-rose-900 font-bold text-sm">
              <i class="ph-bold ph-warning-octagon"></i> Tác động tiêu cực tiềm ẩn & Nguy cơ
            </div>
            <ul class="space-y-2 text-slate-700">
              <li class="flex items-start gap-1.5">
                <i class="ph-bold ph-x text-rose-600 mt-0.5"></i>
                <span><strong>Sức khỏe thể chất:</strong> Ngồi máy tính quá nhiều gây cận thị, loạn thị, thoái hóa đốt sống cổ, béo phì do lười vận động.</span>
              </li>
              <li class="flex items-start gap-1.5">
                <i class="ph-bold ph-x text-rose-600 mt-0.5"></i>
                <span><strong>Sức khỏe tinh thần:</strong> Nghiện mạng xã hội, trò chơi điện tử, suy giảm khả năng giao tiếp và cảm xúc thực tế.</span>
              </li>
              <li class="flex items-start gap-1.5">
                <i class="ph-bold ph-x text-rose-600 mt-0.5"></i>
                <span><strong>An toàn số:</strong> Nguy cơ tiếp cận thông tin sai lệch (tin giả), bị đánh cắp thông tin cá nhân hoặc lừa đảo qua mạng.</span>
              </li>
            </ul>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-teal-50 border border-teal-200 text-teal-950">
          <p class="font-bold flex items-center gap-1.5 mb-1 text-sm">
            <i class="ph-bold ph-lightbulb"></i> Hộp kiến thức cốt lõi (SGK Trang 8)
          </p>
          <p class="leading-relaxed">
            Công nghệ thông tin có <strong>tác động mạnh mẽ, đem lại những thay đổi tích cực trong xã hội, trong đó có giáo dục</strong>. Cần sử dụng công nghệ thông tin đúng cách để tránh những tác động tiêu cực đến cuộc sống.
          </p>
        </div>
      </div>
    </section>

    <!-- 4. SANDBOX TƯƠNG TÁC: BẢN ĐỒ THIẾT BỊ SỐ & SIÊU MÁY TÍNH -->
    <section id="sec-sandbox" class="study-card bg-white border border-slate-200 rounded-2xl p-6 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-indigo-100 text-indigo-800 flex items-center justify-center text-xl">
            <i class="ph-bold ph-game-controller"></i>
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">4. Phòng thực hành ảo: Bản đồ thiết bị số & Đo lường Siêu máy tính</h2>
            <p class="text-xs text-slate-500">Mô phỏng tương tác bóc tách vi xử lí và thử nghiệm sức mạnh tính toán</p>
          </div>
        </div>
        <span class="text-xs font-semibold px-2.5 py-1 rounded-full bg-indigo-50 text-indigo-700 border border-indigo-200">
          Interactive Sandbox
        </span>
      </div>

      <!-- SANDBOX 1: BẢN ĐỒ THIẾT BỊ SỐ QUANH TA -->
      <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-4">
        <div class="flex items-center justify-between">
          <h3 class="font-bold text-slate-900 text-xs md:text-sm flex items-center gap-2">
            <i class="ph-bold ph-map-pin text-indigo-600"></i>
            Thử nghiệm 1: Khám phá Vi xử lí trong từng không gian sống
          </h3>
          <span class="text-[11px] text-slate-500">Bấm chọn từng khu vực để xem cơ chế xử lí bit</span>
        </div>

        <div class="grid grid-cols-2 md:grid-cols-4 gap-2">
          <button onclick="exploreZone('home')" id="btn-zone-home" class="zone-btn p-3 rounded-xl bg-white border-2 border-indigo-500 bg-indigo-50/50 text-indigo-900 font-bold text-xs flex items-center justify-center gap-1.5 transition">
            <i class="ph-bold ph-house-line"></i> <span>Gia đình (Home)</span>
          </button>
          <button onclick="exploreZone('hospital')" id="btn-zone-hospital" class="zone-btn p-3 rounded-xl bg-white border border-slate-200 text-slate-700 font-semibold text-xs flex items-center justify-center gap-1.5 hover:bg-slate-100 transition">
            <i class="ph-bold ph-first-aid"></i> <span>Bệnh viện (Y tế)</span>
          </button>
          <button onclick="exploreZone('factory')" id="btn-zone-factory" class="zone-btn p-3 rounded-xl bg-white border border-slate-200 text-slate-700 font-semibold text-xs flex items-center justify-center gap-1.5 hover:bg-slate-100 transition">
            <i class="ph-bold ph-factory"></i> <span>Nhà máy (Công nghiệp)</span>
          </button>
          <button onclick="exploreZone('traffic')" id="btn-zone-traffic" class="zone-btn p-3 rounded-xl bg-white border border-slate-200 text-slate-700 font-semibold text-xs flex items-center justify-center gap-1.5 hover:bg-slate-100 transition">
            <i class="ph-bold ph-traffic-signal"></i> <span>Đô thị & Giao thông</span>
          </button>
        </div>

        <!-- ZONE DISPLAY CARD -->
        <div id="zoneDisplay" class="p-4 rounded-xl bg-white border border-indigo-200 shadow-sm space-y-3">
          <!-- Dynamic Content populated by JS -->
        </div>
      </div>

      <!-- SANDBOX 2: SO SÁNH SỨC MẠNH SIÊU MÁY TÍNH -->
      <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-4">
        <div class="flex items-center justify-between">
          <h3 class="font-bold text-slate-900 text-xs md:text-sm flex items-center gap-2">
            <i class="ph-bold ph-lightning text-amber-600"></i>
            Thử nghiệm 2: So sánh Tốc độ giải bài toán Khí tượng (100 triệu biến số)
          </h3>
          <span class="text-[11px] text-slate-500">Mô phỏng sức mạnh tính toán KHKT</span>
        </div>

        <div class="grid md:grid-cols-3 gap-3 text-xs">
          <div class="p-3 rounded-xl bg-white border border-slate-200 space-y-2">
            <div class="font-bold text-slate-800 flex items-center gap-1">
              <i class="ph-bold ph-laptop"></i> Máy tính cá nhân (PC 4 nhân)
            </div>
            <p class="text-slate-500 text-[11px]">Tốc độ: ~100 GigaFLOPS (100 tỉ phép tính/giây)</p>
            <div class="w-full bg-slate-100 rounded-full h-2">
              <div class="bg-slate-400 h-2 rounded-full" style="width: 5%"></div>
            </div>
            <p class="font-bold text-rose-600 text-xs pt-1">Thời gian: ~120 ngày liên tục</p>
          </div>
          <div class="p-3 rounded-xl bg-white border border-slate-200 space-y-2">
            <div class="font-bold text-teal-800 flex items-center gap-1">
              <i class="ph-bold ph-hard-drives"></i> Máy tính hiệu năng cao (HPC 64 nhân)
            </div>
            <p class="text-slate-500 text-[11px]">Tốc độ: ~10 TeraFLOPS (10 nghìn tỉ phép tính/giây)</p>
            <div class="w-full bg-slate-100 rounded-full h-2">
              <div class="bg-teal-500 h-2 rounded-full" style="width: 45%"></div>
            </div>
            <p class="font-bold text-teal-700 text-xs pt-1">Thời gian: ~18 giờ tính toán</p>
          </div>
          <div class="p-3 rounded-xl bg-emerald-50 border border-emerald-300 space-y-2">
            <div class="font-bold text-emerald-900 flex items-center gap-1">
              <i class="ph-bold ph-cpu"></i> Siêu máy tính (Exascale 8.7M nhân)
            </div>
            <p class="text-emerald-700 text-[11px]">Tốc độ: 1.1 ExaFLOPS (1.1 triệu tỉ tỉ phép tính/giây)</p>
            <div class="w-full bg-emerald-200 rounded-full h-2">
              <div class="bg-emerald-600 h-2 rounded-full" style="width: 100%"></div>
            </div>
            <p class="font-bold text-emerald-700 text-xs pt-1">Thời gian: Chỉ mất 1.8 giây!</p>
          </div>
        </div>
      </div>
    </section>

    <!-- 5. LUYỆN TẬP -->
    <section id="sec-luyentap" class="study-card bg-white border border-slate-200 rounded-2xl p-6 shadow-sm space-y-4">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-blue-100 text-blue-800 flex items-center justify-center text-xl">
          <i class="ph-bold ph-pencil-simple"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">5. Hoạt động luyện tập (SGK Trang 8)</h2>
          <p class="text-xs text-slate-500">2 bài tập rèn luyện tư duy phản biện và kĩ năng tự học số</p>
        </div>
      </div>

      <div class="grid md:grid-cols-2 gap-4 text-xs md:text-sm">
        <!-- Bài 1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-900 text-xs md:text-sm flex items-center gap-1.5">
            <i class="ph-bold ph-question text-blue-600"></i> Bài tập 1: Thử tưởng tượng
          </h3>
          <p class="text-slate-700">
            Hãy tưởng tượng, các hoạt động xung quanh em sẽ thay đổi như thế nào khi một ngày các bộ xử lí biến mất, các thiết bị được gắn bộ xử lí không hoạt động nữa?
          </p>
          <button onclick="toggleAnswer('lt1-hint')" class="px-3 py-1.5 rounded-lg bg-blue-100 text-blue-800 hover:bg-blue-200 font-semibold text-xs transition flex items-center gap-1">
            <i class="ph-bold ph-eye"></i> Xem gợi ý phân tích của SGV
          </button>
          <div id="lt1-hint" class="hidden p-3 bg-white rounded-lg border border-blue-200 text-xs text-slate-700 space-y-1.5">
            <p><strong>Theo SGV Tin học 9 Trang 21:</strong></p>
            <ul class="list-disc list-inside space-y-1">
              <li><strong>Giao thông:</strong> Đèn tín hiệu tắt gây kẹt xe hỗn loạn; máy bay, tàu hỏa dừng bay vì mất đài không lưu; xe ô tô hiện đại không thể nổ máy.</li>
              <li><strong>Tài chính:</strong> Cây ATM, máy quẹt thẻ, ngân hàng số ngừng trệ; việc mua bán quay lại sổ tay ghi nợ.</li>
              <li><strong>Y tế:</strong> Máy thở, máy đo nhịp tim, máy CT ngừng chạy, đe dọa trực tiếp mạng sống bệnh nhân.</li>
              <li><strong>Gia đình:</strong> Mất điện thoại, Internet, truyền hình, máy giặt, điều hòa, tủ lạnh thông minh.</li>
            </ul>
          </div>
        </div>

        <!-- Bài 2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-900 text-xs md:text-sm flex items-center gap-1.5">
            <i class="ph-bold ph-question text-blue-600"></i> Bài tập 2: Khai thác tri thức số
          </h3>
          <p class="text-slate-700">
            Em hãy kể một ví dụ về kiến thức, kĩ năng hoặc nội dung thú vị, có nhiều ý nghĩa mà em học được từ nguồn thông tin trên Internet.
          </p>
          <button onclick="toggleAnswer('lt2-hint')" class="px-3 py-1.5 rounded-lg bg-blue-100 text-blue-800 hover:bg-blue-200 font-semibold text-xs transition flex items-center gap-1">
            <i class="ph-bold ph-eye"></i> Xem ví dụ minh họa hay
          </button>
          <div id="lt2-hint" class="hidden p-3 bg-white rounded-lg border border-blue-200 text-xs text-slate-700 space-y-1.5">
            <p><strong>Gợi ý mẫu của học sinh giỏi Tin học 9:</strong></p>
            <ul class="list-disc list-inside space-y-1">
              <li><strong>Về học tập:</strong> Tự học lập trình trò chơi với khối lệnh Scratch và giải toán trên trang web giáo dục mở.</li>
              <li><strong>Về kĩ năng sống:</strong> Xem video hướng dẫn cách xử lí thoát hiểm khi xảy ra cháy nổ hoặc sơ cứu vết bỏng.</li>
              <li><strong>Về ngoại ngữ:</strong> Rèn luyện phát âm tiếng Anh chuẩn quốc tế qua các kênh video và ứng dụng tương tác miễn phí.</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- 6. VẬN DỤNG -->
    <section id="sec-vandung" class="study-card bg-white border border-slate-200 rounded-2xl p-6 shadow-sm space-y-4">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-purple-100 text-purple-800 flex items-center justify-center text-xl">
          <i class="ph-bold ph-watch"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">6. Hoạt động vận dụng: Nghiên cứu Đồng hồ thông minh (Smartwatch)</h2>
          <p class="text-xs text-slate-500">Bài tập vận dụng thực tiễn (SGK Trang 8)</p>
        </div>
      </div>

      <div class="p-4 rounded-xl bg-purple-50/50 border border-purple-200 space-y-4 text-xs md:text-sm">
        <p class="text-slate-700"><strong>Đề bài SGK Trang 8:</strong> Em hãy tìm hiểu và trả lời các câu hỏi sau:</p>
        <div class="grid md:grid-cols-2 gap-4">
          <div class="p-4 rounded-xl bg-white border border-purple-200 space-y-2">
            <h4 class="font-bold text-purple-900 text-xs">a) Đồng hồ thông minh có những chức năng nào khác với đồng hồ thông thường?</h4>
            <p class="text-slate-600 leading-relaxed">
              Ngoài xem giờ thông thường, đồng hồ thông minh có:
            </p>
            <ul class="list-disc list-inside text-slate-600 space-y-1">
              <li>Nghe gọi, nhận tin nhắn, thông báo mạng xã hội hai chiều độc lập hoặc qua Bluetooth.</li>
              <li>Theo dõi sức khỏe liên tục: đo nhịp tim, nồng độ oxy trong máu (SpO2), đếm số bước chân, đo chu kì giấc ngủ.</li>
              <li>Định vị toàn cầu GPS ghi lại lộ trình chạy bộ; phát hiện té ngã và tự động gọi cấp cứu SOS.</li>
            </ul>
          </div>

          <div class="p-4 rounded-xl bg-white border border-purple-200 space-y-2">
            <h4 class="font-bold text-purple-900 text-xs">b) Tại sao đồng hồ thông minh cần có bộ xử lí?</h4>
            <p class="text-slate-600 leading-relaxed">
              Đồng hồ thông minh bắt buộc phải có bộ vi xử lí vì:
            </p>
            <ul class="list-disc list-inside text-slate-600 space-y-1">
              <li>Phải liên tục tiếp nhận và giải mã tín hiệu điện/quang học từ các cảm biến quang học phía sau lưng máy.</li>
              <li>Vận hành một hệ điều hành chuyên biệt (như WatchOS, WearOS) để quản trị bộ nhớ và ứng dụng màn hình cảm ứng.</li>
              <li>Xử lí mã hóa và truyền tải dữ liệu không dây qua Bluetooth, Wi-Fi, 4G.</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- 7. ĐÁNH GIÁ 3 ĐỊNH DẠNG CHUẨN GDPT 2018 -->
    <section id="sec-danhgia" class="study-card bg-white border border-slate-200 rounded-2xl p-6 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-800 flex items-center justify-center text-xl">
            <i class="ph-bold ph-exam"></i>
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">7. Đánh giá kiểm tra 3 định dạng trắc nghiệm (Chuẩn GDPT 2018)</h2>
            <p class="text-xs text-slate-500">Chấm điểm tự động tức thì kèm giải thích chi tiết</p>
          </div>
        </div>
        <div id="quizScoreBadge" class="hidden px-3 py-1 rounded-full text-xs font-bold bg-emerald-100 text-emerald-800 border border-emerald-300">
          Điểm: 0/10
        </div>
      </div>

      <!-- DẠNG 1: TRẮC NGHIỆM 4 PHƯƠNG ÁN LỰA CHỌN -->
      <div class="space-y-4">
        <div class="flex items-center gap-2 text-xs font-bold text-slate-900 uppercase tracking-wide">
          <span class="w-5 h-5 rounded-full bg-slate-900 text-white flex items-center justify-center text-[10px]">I</span>
          <span>Dạng 1: Trắc nghiệm 4 lựa chọn (Chọn 1 đáp án đúng nhất)</span>
        </div>

        <!-- CÂU 1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2 text-xs md:text-sm">
          <p class="font-bold text-slate-800">Câu 1: Thiết bị nào sau đây KHÔNG PHẢI là thiết bị có gắn bộ xử lí thông tin kĩ thuật số?</p>
          <div class="grid md:grid-cols-2 gap-2 text-xs">
            <label class="flex items-center gap-2 p-2.5 rounded-lg bg-white border border-slate-200 hover:bg-slate-100 cursor-pointer">
              <input type="radio" name="q1" value="A" class="text-emerald-600"> A. Đồng hồ thông minh Smartwatch
            </label>
            <label class="flex items-center gap-2 p-2.5 rounded-lg bg-white border border-slate-200 hover:bg-slate-100 cursor-pointer">
              <input type="radio" name="q1" value="B" class="text-emerald-600"> B. Nồi cơm điện cơ học dùng rơ-le nhiệt truyền thống
            </label>
            <label class="flex items-center gap-2 p-2.5 rounded-lg bg-white border border-slate-200 hover:bg-slate-100 cursor-pointer">
              <input type="radio" name="q1" value="C" class="text-emerald-600"> C. Xe ô tô tự lái Autopilot
            </label>
            <label class="flex items-center gap-2 p-2.5 rounded-lg bg-white border border-slate-200 hover:bg-slate-100 cursor-pointer">
              <input type="radio" name="q1" value="D" class="text-emerald-600"> D. Máy chụp cắt lớp vi tính CT Scanner
            </label>
          </div>
          <div id="fb-q1" class="hidden mt-2 p-2 rounded text-xs"></div>
        </div>

        <!-- CÂU 2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2 text-xs md:text-sm">
          <p class="font-bold text-slate-800">Câu 2: Đâu là ưu thế vượt trội của máy tính điện tử so với khả năng tính toán của con người?</p>
          <div class="grid md:grid-cols-2 gap-2 text-xs">
            <label class="flex items-center gap-2 p-2.5 rounded-lg bg-white border border-slate-200 hover:bg-slate-100 cursor-pointer">
              <input type="radio" name="q2" value="A" class="text-emerald-600"> A. Khả năng cảm thụ cái đẹp hội họa
            </label>
            <label class="flex items-center gap-2 p-2.5 rounded-lg bg-white border border-slate-200 hover:bg-slate-100 cursor-pointer">
              <input type="radio" name="q2" value="B" class="text-emerald-600"> B. Tốc độ hàng tỉ phép tính mỗi giây, chính xác và bền bỉ
            </label>
            <label class="flex items-center gap-2 p-2.5 rounded-lg bg-white border border-slate-200 hover:bg-slate-100 cursor-pointer">
              <input type="radio" name="q2" value="C" class="text-emerald-600"> C. Tự sáng tạo kiến thức mà không cần nạp dữ liệu
            </label>
            <label class="flex items-center gap-2 p-2.5 rounded-lg bg-white border border-slate-200 hover:bg-slate-100 cursor-pointer">
              <input type="radio" name="q2" value="D" class="text-emerald-600"> D. Khả năng đồng cảm với tâm lý con người
            </label>
          </div>
          <div id="fb-q2" class="hidden mt-2 p-2 rounded text-xs"></div>
        </div>

        <!-- CÂU 3 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2 text-xs md:text-sm">
          <p class="font-bold text-slate-800">Câu 3: Siêu máy tính (Supercomputer) thường được ứng dụng chủ yếu trong bài toán nào?</p>
          <div class="grid md:grid-cols-2 gap-2 text-xs">
            <label class="flex items-center gap-2 p-2.5 rounded-lg bg-white border border-slate-200 hover:bg-slate-100 cursor-pointer">
              <input type="radio" name="q3" value="A" class="text-emerald-600"> A. Soạn thảo văn bản và in tài liệu học tập
            </label>
            <label class="flex items-center gap-2 p-2.5 rounded-lg bg-white border border-slate-200 hover:bg-slate-100 cursor-pointer">
              <input type="radio" name="q3" value="B" class="text-emerald-600"> B. Nghe nhạc cá nhân và lướt mạng xã hội
            </label>
            <label class="flex items-center gap-2 p-2.5 rounded-lg bg-white border border-slate-200 hover:bg-slate-100 cursor-pointer">
              <input type="radio" name="q3" value="C" class="text-emerald-600"> C. Mô phỏng khí động lực học tên lửa vũ trụ và dự báo khí hậu
            </label>
            <label class="flex items-center gap-2 p-2.5 rounded-lg bg-white border border-slate-200 hover:bg-slate-100 cursor-pointer">
              <input type="radio" name="q3" value="D" class="text-emerald-600"> D. Điều khiển đồng hồ hẹn giờ bơm nước gia đình
            </label>
          </div>
          <div id="fb-q3" class="hidden mt-2 p-2 rounded text-xs"></div>
        </div>
      </div>

      <!-- DẠNG 2: ĐÚNG / SAI 4 Ý -->
      <div class="space-y-4 pt-4 border-t border-slate-100">
        <div class="flex items-center gap-2 text-xs font-bold text-slate-900 uppercase tracking-wide">
          <span class="w-5 h-5 rounded-full bg-slate-900 text-white flex items-center justify-center text-[10px]">II</span>
          <span>Dạng 2: Câu hỏi Đúng / Sai (Đánh giá từng ý toàn diện)</span>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <p class="font-bold text-slate-800">
            Câu lệnh: Trong giờ thảo luận về "Thế giới kĩ thuật số", mỗi nhận định sau đây là Đúng hay Sai?
          </p>
          <div class="space-y-2">
            <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
              <span class="flex-1 text-slate-700">a) Bộ xử lí thông tin chỉ có trong máy tính bàn và laptop, không có trong đồ gia dụng.</span>
              <div class="flex items-center gap-4 text-xs font-semibold">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf_a" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf_a" value="S"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
              <span class="flex-1 text-slate-700">b) Nhờ dung lượng lưu trữ lớn, máy tính có thể lưu giữ toàn bộ dữ liệu bản đồ gen người và ảnh thiên văn.</span>
              <div class="flex items-center gap-4 text-xs font-semibold">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf_b" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf_b" value="S"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
              <span class="flex-1 text-slate-700">c) Học sinh THCS hoàn toàn có thể tự học ngoại ngữ và lập trình hiệu quả từ Internet.</span>
              <div class="flex items-center gap-4 text-xs font-semibold">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf_c" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf_c" value="S"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
              <span class="flex-1 text-slate-700">d) Đồng hồ thông minh cần bộ xử lí vì nó phải giải mã tín hiệu cảm biến sinh học và chạy hệ điều hành.</span>
              <div class="flex items-center gap-4 text-xs font-semibold">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf_d" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf_d" value="S"> Sai</label>
              </div>
            </div>
          </div>
          <div id="fb-tf" class="hidden mt-2 p-2 rounded text-xs"></div>
        </div>
      </div>

      <!-- DẠNG 3: TRẢ LỜI NGẮN -->
      <div class="space-y-4 pt-4 border-t border-slate-100">
        <div class="flex items-center gap-2 text-xs font-bold text-slate-900 uppercase tracking-wide">
          <span class="w-5 h-5 rounded-full bg-slate-900 text-white flex items-center justify-center text-[10px]">III</span>
          <span>Dạng 3: Câu hỏi Trả lời ngắn (Điền thuật ngữ chính xác)</span>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <p class="font-bold text-slate-800">
            Câu lệnh: Hãy điền thuật ngữ tiếng Việt ngắn gọn vào ô trống:
          </p>
          <div class="space-y-2">
            <div class="p-2 bg-white rounded border border-slate-200 flex flex-col md:flex-row md:items-center justify-between gap-2">
              <span class="text-slate-700">1. Thành phần quan trọng được ví như "bộ não" thực hiện tính toán và điều khiển trong máy tính là:</span>
              <input type="text" id="short1" placeholder="Nhập câu trả lời..." class="p-1.5 border border-slate-300 rounded text-xs w-48">
            </div>
            <div class="p-2 bg-white rounded border border-slate-200 flex flex-col md:flex-row md:items-center justify-between gap-2">
              <span class="text-slate-700">2. Kính viễn vọng không gian nổi tiếng được nhắc tới trong SGK Tin học 9 Hình 1.3 có tên là:</span>
              <input type="text" id="short2" placeholder="Nhập tên kính..." class="p-1.5 border border-slate-300 rounded text-xs w-48">
            </div>
          </div>
          <div id="fb-short" class="hidden mt-2 p-2 rounded text-xs"></div>
        </div>
      </div>

      <!-- NÚT NỘP BÀI -->
      <div class="text-center pt-2">
        <button onclick="gradeAllQuizzes()" class="px-6 py-2.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-xs shadow-md transition flex items-center justify-center gap-2 mx-auto">
          <i class="ph-bold ph-paper-plane-tilt text-base"></i>
          <span>Nộp bài & Chấm điểm tự động</span>
        </button>
      </div>
    </section>

    <!-- 8. HƯỚNG DẪN GIẢI TOÀN BỘ CÂU HỎI & BÀI TẬP SGK/SGV (COLLAPSIBLE) -->
    <section id="sec-sbt" class="study-card bg-white border border-slate-200 rounded-2xl p-6 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-800 flex items-center justify-center text-xl">
            <i class="ph-bold ph-book-bookmark"></i>
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">8. Hướng dẫn giải toàn bộ bài tập & câu hỏi SGK/SGV</h2>
            <p class="text-xs text-slate-500">Lời giải chi tiết chuẩn tác giả từ Sách Giáo Viên Tin học 9 (KNTT)</p>
          </div>
        </div>
        <span class="text-xs font-semibold px-2.5 py-1 rounded-full bg-emerald-50 text-emerald-700 border border-emerald-200">
          SGK Trang 5 – 8
        </span>
      </div>

      <div class="space-y-3 text-xs md:text-sm">

        <!-- BÀI 1.1: HĐ 1 SGK TRANG 5 -->
        <div class="border border-slate-200 rounded-xl p-4 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-teal-900">Hoạt động 1 (Trang 5): Tìm hiểu ti vi kĩ thuật số</span>
            <button onclick="toggleSbtAnswer('sbt1_1')" class="px-2.5 py-1 rounded bg-teal-50 hover:bg-teal-100 text-teal-800 text-xs font-semibold border border-teal-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-slate-600 text-xs">
            1. Thông tin đầu vào nào được ti vi tiếp nhận từ bộ điều khiển? 2. Ti vi thể hiện sự thay đổi ở đầu ra như thế nào? 3. Ti vi có thực hiện thao tác xử lí thông tin không?
          </p>
          <div id="sbt1_1" class="hidden p-3 bg-white rounded-lg border border-teal-200 text-xs text-slate-700 space-y-1">
            <p><strong>Đáp án chuẩn SGV Trang 19:</strong></p>
            <p>1. Thông tin đầu vào: Tín hiệu hồng ngoại hoặc sóng vô tuyến tương ứng với lệnh bấm nút trên điều khiển từ xa.</p>
            <p>2. Đầu ra: Ti vi hiển thị kênh mới, thay đổi âm lượng hoặc hiển thị menu tính năng trên màn hình.</p>
            <p>3. Có thực hiện xử lí thông tin: Bộ xử lí giải mã tín hiệu dãy bit đầu vào để chuyển đổi thành hành động cụ thể.</p>
          </div>
        </div>

        <!-- BÀI 1.2: GHÉP NỐI HÌNH 1.2 SGK TRANG 6 -->
        <div class="border border-slate-200 rounded-xl p-4 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-teal-900">Câu hỏi củng cố 1 (Trang 6): Ghép tên thiết bị với Hình 1.2</span>
            <button onclick="toggleSbtAnswer('sbt1_2')" class="px-2.5 py-1 rounded bg-teal-50 hover:bg-teal-100 text-teal-800 text-xs font-semibold border border-teal-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-slate-600 text-xs">
            1. Ghép mỗi cụm từ: ô tô lái tự động, máy chụp cắt lớp, bảng điện tử, robot lắp ráp với một thiết bị trong Hình 1.2. 2. Thiết bị thường xuất hiện ở đâu?
          </p>
          <div id="sbt1_2" class="hidden p-3 bg-white rounded-lg border border-teal-200 text-xs text-slate-700 space-y-1">
            <p><strong>Đáp án chuẩn SGV Trang 20:</strong></p>
            <p>a) Bảng điện tử: Thường xuất hiện ở nhà ga, sân bay, bến xe, nơi công cộng.</p>
            <p>b) Máy chụp cắt lớp: Thường xuất hiện trong các bệnh viện đa khoa, trung tâm y tế chuyên sâu.</p>
            <p>c) Robot lắp ráp: Xuất hiện trong các nhà máy sản xuất tự động hóa (ô tô, điện tử).</p>
            <p>d) Ô tô lái tự động: Xuất hiện trong giao thông đường bộ thông minh hiện đại.</p>
          </div>
        </div>

        <!-- BÀI 1.3: HĐ 2 SGK TRANG 6 -->
        <div class="border border-slate-200 rounded-xl p-4 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-teal-900">Hoạt động 2 (Trang 6): Máy tính thật là cần thiết</span>
            <button onclick="toggleSbtAnswer('sbt1_3')" class="px-2.5 py-1 rounded bg-teal-50 hover:bg-teal-100 text-teal-800 text-xs font-semibold border border-teal-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-slate-600 text-xs">
            Nêu một số khả năng của máy tính mà nhờ đó máy tính có thể hỗ trợ con người một cách đắc lực trong cuộc sống.
          </p>
          <div id="sbt1_3" class="hidden p-3 bg-white rounded-lg border border-teal-200 text-xs text-slate-700 space-y-1">
            <p><strong>Đáp án chuẩn SGV Trang 20:</strong></p>
            <p>- Tốc độ tính toán siêu nhanh hàng tỉ phép tính/giây với độ chính xác cao và bền bỉ liên tục 24/7.</p>
            <p>- Khả năng lưu trữ dữ liệu khổng lồ (văn bản, âm thanh, video chất lượng cao, dữ liệu khoa học).</p>
            <p>- Kết nối mạng toàn cầu Internet tốc độ cao, cho phép trao đổi dữ liệu xuyên biên giới trong tích tắc.</p>
          </div>
        </div>

        <!-- BÀI 1.4: HĐ 3 SGK TRANG 7 -->
        <div class="border border-slate-200 rounded-xl p-4 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-teal-900">Hoạt động 3 (Trang 7): Tác động của công nghệ thông tin</span>
            <button onclick="toggleSbtAnswer('sbt1_4')" class="px-2.5 py-1 rounded bg-teal-50 hover:bg-teal-100 text-teal-800 text-xs font-semibold border border-teal-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-slate-600 text-xs">
            Hãy kể một số ví dụ cho thấy tác động của công nghệ thông tin lên giáo dục và xã hội.
          </p>
          <div id="sbt1_4" class="hidden p-3 bg-white rounded-lg border border-teal-200 text-xs text-slate-700 space-y-1">
            <p><strong>Đáp án chuẩn SGV Trang 21:</strong></p>
            <p>- Trong xã hội: Giúp kết nối mọi người qua mạng xã hội, họp từ xa, thanh toán hóa đơn online, giảm khoảng cách không gian.</p>
            <p>- Trong giáo dục: Cung cấp kho học liệu số phong phú miễn phí, các nền tảng học trực tuyến, thí nghiệm ảo mô phỏng.</p>
          </div>
        </div>

        <!-- BÀI 1.5: CỦNG CỐ MỤC 3 TRANG 8 -->
        <div class="border border-slate-200 rounded-xl p-4 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-teal-900">Câu hỏi củng cố 2 (Trang 8): Ứng dụng CNTT thường dùng</span>
            <button onclick="toggleSbtAnswer('sbt1_5')" class="px-2.5 py-1 rounded bg-teal-50 hover:bg-teal-100 text-teal-800 text-xs font-semibold border border-teal-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-slate-600 text-xs">
            a) Kể về một ứng dụng của CNTT mà em thường xuyên sử dụng. b) Nêu những tác động tích cực và cách em sử dụng hằng ngày.
          </p>
          <div id="sbt1_5" class="hidden p-3 bg-white rounded-lg border border-teal-200 text-xs text-slate-700 space-y-1">
            <p><strong>Đáp án gợi ý SGV Trang 21:</strong></p>
            <p>a) Ứng dụng: Zalo (nhắn tin trao đổi học tập) hoặc Google Classroom / Teams (học trực tuyến).</p>
            <p>b) Tác động tích cực: Trao đổi bài vở với thầy cô và bạn bè nhanh chóng; nhận thông báo học tập kịp thời. Cách dùng có trách nhiệm: Chỉ dùng vào khung giờ học tập, không lạm dụng chat phiếm quá khuya.</p>
          </div>
        </div>

        <!-- BÀI 1.6: LUYỆN TẬP 1 TRANG 8 -->
        <div class="border border-slate-200 rounded-xl p-4 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-teal-900">Luyện tập 1 (Trang 8): Tưởng tượng khi bộ xử lí biến mất</span>
            <button onclick="toggleSbtAnswer('sbt1_6')" class="px-2.5 py-1 rounded bg-teal-50 hover:bg-teal-100 text-teal-800 text-xs font-semibold border border-teal-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-slate-600 text-xs">
            Hãy tưởng tượng các hoạt động xung quanh em sẽ thay đổi như thế nào khi một ngày các bộ xử lí biến mất?
          </p>
          <div id="sbt1_6" class="hidden p-3 bg-white rounded-lg border border-teal-200 text-xs text-slate-700 space-y-1">
            <p><strong>Đáp án chuẩn SGV Trang 21:</strong></p>
            <p>Đèn giao thông tắt, xe cộ ùn tắc nghiêm trọng; máy bay dừng bay vì mất kiểm soát tự động; ATM và ngân hàng ngừng hoạt động; các bệnh viện không thể chụp chiếu hay vận hành máy thở; gia đình mất kết nối Internet, điện thoại và các thiết bị gia dụng thông minh.</p>
          </div>
        </div>

        <!-- BÀI 1.7: LUYỆN TẬP 2 TRANG 8 -->
        <div class="border border-slate-200 rounded-xl p-4 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-teal-900">Luyện tập 2 (Trang 8): Kể một tri thức học được từ Internet</span>
            <button onclick="toggleSbtAnswer('sbt1_7')" class="px-2.5 py-1 rounded bg-teal-50 hover:bg-teal-100 text-teal-800 text-xs font-semibold border border-teal-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-slate-600 text-xs">
            Kể một ví dụ về kiến thức, kĩ năng hoặc nội dung thú vị, có ý nghĩa mà em học được từ nguồn thông tin trên Internet.
          </p>
          <div id="sbt1_7" class="hidden p-3 bg-white rounded-lg border border-teal-200 text-xs text-slate-700 space-y-1">
            <p><strong>Đáp án gợi ý SGV Trang 21:</strong></p>
            <p>Ví dụ: Tự học kĩ năng sơ cứu hồi sức tim phổi (CPR) khi đuối nước qua video của Hội Chữ thập đỏ, hoặc tự học lập trình các khối lệnh Scratch để tạo phim hoạt hình giáo dục môi trường.</p>
          </div>
        </div>

        <!-- BÀI 1.8: VẬN DỤNG A TRANG 8 -->
        <div class="border border-slate-200 rounded-xl p-4 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-teal-900">Vận dụng a (Trang 8): Chức năng của Smartwatch so với đồng hồ thường</span>
            <button onclick="toggleSbtAnswer('sbt1_8')" class="px-2.5 py-1 rounded bg-teal-50 hover:bg-teal-100 text-teal-800 text-xs font-semibold border border-teal-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-slate-600 text-xs">
            Đồng hồ thông minh có những chức năng nào khác với đồng hồ thông thường?
          </p>
          <div id="sbt1_8" class="hidden p-3 bg-white rounded-lg border border-teal-200 text-xs text-slate-700 space-y-1">
            <p><strong>Đáp án chuẩn SGV Trang 22:</strong></p>
            <p>Ngoài chức năng đo thời gian, đồng hồ thông minh có: nghe gọi hai chiều, kết nối Bluetooth/4G/wifi, đo nhịp tim, đo nồng độ oxy trong máu (SpO2), theo dõi giấc ngủ, đếm bước chân, hỗ trợ tập luyện thể thao, định vị toàn cầu GPS, phát hiện té ngã và cảnh báo SOS.</p>
          </div>
        </div>

        <!-- BÀI 1.9: VẬN DỤNG B TRANG 8 -->
        <div class="border border-slate-200 rounded-xl p-4 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-teal-900">Vận dụng b (Trang 8): Tại sao Smartwatch cần có bộ xử lí?</span>
            <button onclick="toggleSbtAnswer('sbt1_9')" class="px-2.5 py-1 rounded bg-teal-50 hover:bg-teal-100 text-teal-800 text-xs font-semibold border border-teal-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-slate-600 text-xs">
            Tại sao đồng hồ thông minh cần có bộ xử lí?
          </p>
          <div id="sbt1_9" class="hidden p-3 bg-white rounded-lg border border-teal-200 text-xs text-slate-700 space-y-1">
            <p><strong>Đáp án chuẩn SGV Trang 22:</strong></p>
            <p>Để thực hiện nhiều chức năng đa dạng và bảo vệ sức khoẻ con người, đồng hồ thông minh phải xử lí các tín hiệu sinh học phức tạp từ cảm biến quang học, vận hành hệ điều hành nhỏ gọn (như WatchOS, WearOS) và quản lý kết nối truyền thông không dây. Do đó, đồng hồ thông minh cần có bộ xử lí hoạt động như một chiếc máy tính thu nhỏ.</p>
          </div>
        </div>

      </div>
    </section>

  </main>

  <!-- FOOTER -->
  <footer class="bg-slate-900 text-slate-400 py-8 text-center text-xs border-t border-slate-800 mt-12">
    <div class="max-w-5xl mx-auto px-4 space-y-2">
      <p class="font-semibold text-slate-300">VietTeach • Nền tảng Học liệu Số và Bài giảng Tương tác môn Tin học</p>
      <p>Biên soạn chuẩn Chương trình Giáo dục Phổ thông 2018 (Bộ sách Kết nối tri thức với cuộc sống)</p>
      <p class="text-slate-500 text-[11px]">Bảo lưu mọi quyền © 2026 VietApps Ecosystem</p>
    </div>
  </footer>

  <!-- JAVASCRIPT LOGIC -->
  <script>
    // Reading Progress Bar
    window.addEventListener('scroll', () => {
      const winScroll = document.body.scrollTop || document.documentElement.scrollTop;
      const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
      const scrolled = (winScroll / height) * 100;
      document.getElementById('readProgressBar').style.width = scrolled + '%';
    });

    // Audio Narration TTS
    let isSpeaking = false;
    function toggleAudioNarration() {
      const btn = document.getElementById('audioBtn');
      if (!isSpeaking) {
        if ('speechSynthesis' in window) {
          window.speechSynthesis.cancel();
          const textToRead = "Bài một: Thế giới kĩ thuật số. Sau bài học này em sẽ nhận biết được sự có mặt của các thiết bị có gắn bộ xử lí thông tin ở khắp nơi và nêu được ví dụ minh hoạ; nêu được khả năng của máy tính và chỉ ra một số ứng dụng thực tế trong khoa học kĩ thuật và đời sống; giải thích được tác động của công nghệ thông tin lên giáo dục và xã hội thông qua các ví dụ cụ thể.";
          const utter = new SpeechSynthesisUtterance(textToRead);
          utter.lang = 'vi-VN';
          utter.rate = 0.95;
          utter.onend = () => {
            isSpeaking = false;
            btn.innerHTML = '<i class="ph-bold ph-speaker-high text-base"></i>';
            btn.classList.remove('text-emerald-600');
          };
          window.speechSynthesis.speak(utter);
          isSpeaking = true;
          btn.innerHTML = '<i class="ph-bold ph-speaker-slash text-base"></i>';
          btn.classList.add('text-emerald-600');
        } else {
          alert('Trình duyệt của bạn không hỗ trợ đọc giọng nói Web Speech API.');
        }
      } else {
        window.speechSynthesis.cancel();
        isSpeaking = false;
        btn.innerHTML = '<i class="ph-bold ph-speaker-high text-base"></i>';
        btn.classList.remove('text-emerald-600');
      }
    }

    // Full Screen Toggle
    function toggleFullScreen() {
      if (!document.fullscreenElement) {
        document.documentElement.requestFullscreen().catch(() => {});
      } else {
        if (document.exitFullscreen) {
          document.exitFullscreen();
        }
      }
    }

    // Warmup feedback
    function checkWarmupAnswer(isCorrect) {
      const fb = document.getElementById('warmupFeedback');
      fb.classList.remove('hidden');
      if (isCorrect) {
        fb.className = "mt-3 p-3 rounded-lg font-medium bg-emerald-100 text-emerald-900 border border-emerald-300";
        fb.innerHTML = "✅ <strong>Chính xác tuyệt đối!</strong> Các thiết bị điện tử hiện đại đều được tích hợp bộ vi xử lí (microprocessor) nhỏ gọn để tự động hóa xử lí dữ liệu nhị phân theo chương trình cài đặt sẵn.";
      } else {
        fb.className = "mt-3 p-3 rounded-lg font-medium bg-rose-100 text-rose-900 border border-rose-300";
        fb.innerHTML = "❌ <strong>Chưa chính xác!</strong> Hãy chọn phương án B. Thiết bị thông minh hoạt động nhờ bộ vi xử lí kĩ thuật số bên trong nó.";
      }
    }

    // Switch Tabs in Section 3
    function switchTab(tabId, btn) {
      document.querySelectorAll('.tab-content').forEach(el => el.classList.add('hidden'));
      document.getElementById(tabId).classList.remove('hidden');
      document.querySelectorAll('.tab-btn').forEach(b => {
        b.className = "tab-btn px-4 py-2 rounded-xl border border-slate-200 bg-slate-100 text-slate-700 hover:bg-slate-200 transition";
      });
      btn.className = "tab-btn tab-active px-4 py-2 rounded-xl border border-teal-600 bg-teal-700 text-white transition";
    }

    // Sandbox 1 Zone Explorer
    const zoneData = {
      home: {
        title: "Không gian Gia đình (Smart Home)",
        icon: "ph-house-line",
        devices: [
          { name: "Ti vi thông minh (Smart TV)", input: "Remote hồng ngoại / Giọng nói", proc: "Giải mã bit, chạy YouTube/Netflix", output: "Hình ảnh 4K, âm thanh vòm" },
          { name: "Tủ lạnh Inverter", input: "Cảm biến nhiệt độ, cảm biến đóng mở cửa", proc: "Tính toán công suất lốc nén tối ưu", output: "Tiết kiệm điện năng, giữ lạnh ổn định" },
          { name: "Robot hút bụi, lau nhà", input: "Cảm biến va chạm, cảm biến khoảng cách Lidar", proc: "Lập bản đồ phòng, thuật toán điều hướng", output: "Điều khiển 2 bánh xe và động cơ hút bụi" }
        ]
      },
      hospital: {
        title: "Không gian Bệnh viện (Y tế thông minh)",
        icon: "ph-first-aid",
        devices: [
          { name: "Máy chụp cắt lớp vi tính (CT Scanner)", input: "Chùm tia X xuyên qua cơ thể", proc: "Tái tạo ma trận hàng triệu điểm ảnh 3D", output: "Hình ảnh giải phẫu nội tạng siêu nét" },
          { name: "Máy theo dõi bệnh nhân (Patient Monitor)", input: "Điện cực gắn trên ngực, kẹp ngón tay", proc: "Lọc nhiễu điện sinh học, tính nhịp tim, SpO2", output: "Hiển thị sóng điện tim, còi báo khi nguy kịch" },
          { name: "Robot hỗ trợ phẫu thuật nội soi", input: "Cần điều khiển của bác sĩ ngoại khoa", proc: "Triệt tiêu độ rung tay, căn chỉnh góc cắt", output: "Đầu dao mổ vi phẫu chính xác tuyệt đối" }
        ]
      },
      factory: {
        title: "Không gian Nhà máy (Công nghiệp 4.0)",
        icon: "ph-factory",
        devices: [
          { name: "Cánh tay robot hàn, sơn tự động", input: "Cảm biến vị trí trục khuỷu, quang học", proc: "Tính toán quỹ đạo cánh tay cơ học", output: "Đường hàn kim loại chuẩn xác từng micromet" },
          { name: "Dây chuyền đóng chai tự động", input: "Cảm biến quang nhận diện vỏ chai", proc: "Đếm số lượng, định thời gian rót", output: "Đóng nắp chai tốc độ 10.000 chai/giờ" },
          { name: "Xe tự hành AGV vận chuyển hàng", input: "Vạch từ dưới sàn, cảm biến vật cản", proc: "Lập lộ trình di chuyển trong kho hàng", output: "Tự chở pallet hàng nặng tới vị trí xuất kho" }
        ]
      },
      traffic: {
        title: "Không gian Đô thị & Giao thông thông minh",
        icon: "ph-traffic-signal",
        devices: [
          { name: "Hệ thống đèn giao thông thông minh", input: "Camera đếm số lượng xe ở từng ngã rẽ", proc: "Thuật toán tối ưu thời gian đèn xanh", output: "Kéo dài đèn xanh cho hướng đang ùn tắc" },
          { name: "Trạm thu phí tự động không dừng (ETC)", input: "Đầu đọc sóng RFID nhận diện thẻ trên kính xe", proc: "Xác thực tài khoản, trừ tiền tự động", output: "Mở thanh chắn barie cho xe đi qua trong 1 giây" },
          { name: "Xe ô tô tự lái (Autopilot)", input: "8 camera AI, radar bước sóng milimet, GPS", proc: "Mạng nơ-ron nhận diện biển báo, người đi bộ", output: "Tự động đánh lái vô lăng, đạp phanh an toàn" }
        ]
      }
    };

    function exploreZone(zoneKey) {
      document.querySelectorAll('.zone-btn').forEach(b => {
        b.className = "zone-btn p-3 rounded-xl bg-white border border-slate-200 text-slate-700 font-semibold text-xs flex items-center justify-center gap-1.5 hover:bg-slate-100 transition";
      });
      const activeBtn = document.getElementById(`btn-zone-${zoneKey}`);
      if (activeBtn) {
        activeBtn.className = "zone-btn p-3 rounded-xl bg-white border-2 border-indigo-500 bg-indigo-50/50 text-indigo-900 font-bold text-xs flex items-center justify-center gap-1.5 transition";
      }

      const z = zoneData[zoneKey];
      const disp = document.getElementById('zoneDisplay');
      disp.innerHTML = `
        <div class="flex items-center gap-2 font-bold text-slate-900 text-xs md:text-sm border-b border-indigo-100 pb-2">
          <i class="ph-bold ${z.icon} text-indigo-600 text-base"></i>
          <span>${z.title}</span>
        </div>
        <div class="grid md:grid-cols-3 gap-3 pt-1">
          ${z.devices.map(d => `
            <div class="p-3 rounded-lg bg-slate-50 border border-slate-200 space-y-1.5 text-xs">
              <span class="font-bold text-indigo-950 block">${d.name}</span>
              <p class="text-slate-600"><strong class="text-teal-700">Đầu vào:</strong> ${d.input}</p>
              <p class="text-slate-600"><strong class="text-indigo-700">Vi xử lí:</strong> ${d.proc}</p>
              <p class="text-slate-600"><strong class="text-emerald-700">Đầu ra:</strong> ${d.output}</p>
            </div>
          `).join('')}
        </div>
      `;
    }

    // Toggle Answer Hints
    function toggleAnswer(elId) {
      const el = document.getElementById(elId);
      if (el) el.classList.toggle('hidden');
    }

    // Toggle SBT Answers
    function toggleSbtAnswer(elId) {
      const el = document.getElementById(elId);
      if (el) el.classList.toggle('hidden');
    }

    // Grade All Quizzes
    function gradeAllQuizzes() {
      let score = 0;
      let total = 9; // 3 Dạng 1 + 4 Dạng 2 + 2 Dạng 3

      // Dạng 1
      const q1 = document.querySelector('input[name="q1"]:checked')?.value;
      const fb1 = document.getElementById('fb-q1');
      fb1.classList.remove('hidden');
      if (q1 === 'B') {
        score++;
        fb1.className = "mt-2 p-2 rounded text-xs bg-emerald-100 text-emerald-900 font-medium";
        fb1.innerHTML = "✅ Đúng! Nồi cơm điện cơ dùng rơ-le lưỡng kim nhiệt thuần cơ học, không có bộ vi xử lí số.";
      } else {
        fb1.className = "mt-2 p-2 rounded text-xs bg-rose-100 text-rose-900 font-medium";
        fb1.innerHTML = "❌ Chưa đúng! Đáp án đúng là B (Nồi cơm điện cơ truyền thống).";
      }

      const q2 = document.querySelector('input[name="q2"]:checked')?.value;
      const fb2 = document.getElementById('fb-q2');
      fb2.classList.remove('hidden');
      if (q2 === 'B') {
        score++;
        fb2.className = "mt-2 p-2 rounded text-xs bg-emerald-100 text-emerald-900 font-medium";
        fb2.innerHTML = "✅ Đúng! Tốc độ hàng tỉ phép tính mỗi giây với độ chính xác và bền bỉ là ưu thế tuyệt đối của máy tính.";
      } else {
        fb2.className = "mt-2 p-2 rounded text-xs bg-rose-100 text-rose-900 font-medium";
        fb2.innerHTML = "❌ Chưa đúng! Đáp án đúng là B.";
      }

      const q3 = document.querySelector('input[name="q3"]:checked')?.value;
      const fb3 = document.getElementById('fb-q3');
      fb3.classList.remove('hidden');
      if (q3 === 'C') {
        score++;
        fb3.className = "mt-2 p-2 rounded text-xs bg-emerald-100 text-emerald-900 font-medium";
        fb3.innerHTML = "✅ Đúng! Siêu máy tính chuyên biệt mô phỏng các bài toán khoa học khí động lực và thời tiết toàn cầu.";
      } else {
        fb3.className = "mt-2 p-2 rounded text-xs bg-rose-100 text-rose-900 font-medium";
        fb3.innerHTML = "❌ Chưa đúng! Đáp án đúng là C.";
      }

      // Dạng 2: Đúng / Sai
      const tfa = document.querySelector('input[name="tf_a"]:checked')?.value;
      const tfb = document.querySelector('input[name="tf_b"]:checked')?.value;
      const tfc = document.querySelector('input[name="tf_c"]:checked')?.value;
      const tfd = document.querySelector('input[name="tf_d"]:checked')?.value;

      if (tfa === 'S') score++;
      if (tfb === 'D') score++;
      if (tfc === 'D') score++;
      if (tfd === 'D') score++;

      const fbtf = document.getElementById('fb-tf');
      fbtf.classList.remove('hidden');
      fbtf.className = "mt-2 p-2 rounded text-xs bg-teal-100 text-teal-950 font-medium";
      fbtf.innerHTML = "<strong>Đáp án đối chiếu Dạng 2:</strong> a - Sai, b - Đúng, c - Đúng, d - Đúng.";

      // Dạng 3: Trả lời ngắn
      const s1 = document.getElementById('short1').value.trim().toLowerCase();
      const s2 = document.getElementById('short2').value.trim().toLowerCase();
      let s1Ok = s1.includes('bộ xử lí') || s1.includes('vi xử lí') || s1.includes('cpu');
      let s2Ok = s2.includes('hubble') || s2.includes('húp-bơn');

      if (s1Ok) score++;
      if (s2Ok) score++;

      const fbShort = document.getElementById('fb-short');
      fbShort.classList.remove('hidden');
      fbShort.className = "mt-2 p-2 rounded text-xs bg-teal-100 text-teal-950 font-medium";
      fbShort.innerHTML = `<strong>Đáp án đối chiếu Dạng 3:</strong> Câu 1: Bộ xử lí (hoặc vi xử lí, CPU) ${s1Ok ? '✅' : '❌'}; Câu 2: Hubble ${s2Ok ? '✅' : '❌'}.`;

      // Hiển thị tổng điểm
      const badge = document.getElementById('quizScoreBadge');
      badge.classList.remove('hidden');
      const point10 = Math.round((score / total) * 10 * 10) / 10;
      badge.innerHTML = `Kết quả: ${score}/${total} câu (${point10}/10 điểm)`;
      if (point10 >= 8) {
        badge.className = "px-3 py-1 rounded-full text-xs font-bold bg-emerald-100 text-emerald-800 border border-emerald-300";
      } else {
        badge.className = "px-3 py-1 rounded-full text-xs font-bold bg-amber-100 text-amber-800 border border-amber-300";
      }
    }

    // Init first sandbox zone
    window.addEventListener('DOMContentLoaded', () => {
      exploreZone('home');
    });
  </script>
</body>
</html>'''

    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Interactive HTML successfully generated at: {out_file}")

if __name__ == "__main__":
    generate_lop09_bai01_html()
