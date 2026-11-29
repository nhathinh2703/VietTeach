# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 2: Thực hành sử dụng hệ điều hành (Tin học 11 KNTT)
Bao gồm đầy đủ 8 mục sư phạm theo quy chuẩn VietTeach:
1. Yêu cầu cần đạt chuẩn GDPT 2018
2. Khởi động tương tác (Điểm tương đồng giữa giao diện PC và Di động)
3. Khám phá kiến thức cốt lõi (Tabs trực quan: Giao diện GUI, Cấu trúc đĩa từ, Check Disk & Defragment, Tiện ích di động & Cảm biến)
4. Sandbox tương tác:
   - Lab 1: Disk Defragmenter & Cluster Visualizer (Mô phỏng đĩa từ và thuật toán hợp mảnh cluster thời gian thực)
   - Lab 2: Virtual Mobile Sensor & Biometric Unlock Playground (Thử nghiệm con quay, tiệm cận, ánh sáng và Face ID/Vân tay)
5. Hoạt động luyện tập (SGK Trang 14 & SBT)
6. Vận dụng thực tế & Bảo trì hệ thống (Disk Cleanup & 4 Phương thức sinh trắc học)
7. Đánh giá kiểm tra 3 định dạng trắc nghiệm (Chuẩn GDPT 2018) có chấm điểm tức thì
8. Hướng dẫn giải chi tiết toàn bộ bài tập SGK và SBT 2.1 đến 2.7 với nút toggle ẩn/hiện đáp án tác giả
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

def generate_lop11_bai02_html():
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-11")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "bai-02-thuc-hanh-su-dung-he-dieu-hanh.html")

    html_content = '''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Môn Tin học 11 - Bài 2: Thực hành sử dụng hệ điều hành | VietTeach</title>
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
        <a href="../../index.html#lop-11" class="p-2 text-slate-500 hover:text-emerald-700 hover:bg-slate-100 rounded-lg transition-colors flex items-center gap-1 text-sm font-medium">
          <i class="ph ph-arrow-left text-lg"></i>
          <span>Danh mục</span>
        </a>
        <div class="h-4 w-px bg-slate-300"></div>
        <span class="px-2 py-0.5 text-xs font-bold uppercase tracking-wider bg-emerald-100 text-emerald-800 rounded">Lớp 11 KNTT</span>
        <h1 class="text-sm md:text-base font-bold text-slate-800 truncate max-w-[200px] md:max-w-md">Bài 2: Thực hành sử dụng hệ điều hành</h1>
      </div>

      <div class="flex items-center gap-2">
        <button id="audioNarrationBtn" onclick="toggleAudioNarration()" class="px-3 py-1.5 rounded-lg text-xs font-semibold bg-emerald-50 text-emerald-700 hover:bg-emerald-100 border border-emerald-200 flex items-center gap-1.5 transition">
          <i id="audioNarrationIcon" class="ph ph-speaker-high text-base"></i>
          <span id="audioNarrationText">Đọc bài giảng</span>
        </button>
      </div>
    </div>
    <!-- READING PROGRESS BAR -->
    <div class="w-full bg-slate-100 h-1">
      <div id="readProgressBar" class="bg-emerald-600 h-1 w-0 transition-all duration-150"></div>
    </div>
  </header>

  <!-- MAIN WRAPPER -->
  <main class="flex-1 max-w-6xl w-full mx-auto px-4 py-8 space-y-12">

    <!-- HERO SECTION -->
    <section class="bg-gradient-to-br from-emerald-800 via-teal-900 to-slate-900 text-white rounded-2xl p-6 md:p-10 shadow-xl relative overflow-hidden">
      <div class="absolute -right-12 -bottom-12 w-64 h-64 bg-emerald-500/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="relative z-10 max-w-3xl space-y-4">
        <div class="flex flex-wrap items-center gap-2">
          <span class="px-3 py-1 rounded-full text-xs font-bold uppercase tracking-wide bg-amber-400 text-slate-950">Chủ đề 1: Máy tính và xã hội tri thức</span>
          <span class="px-3 py-1 rounded-full text-xs font-semibold bg-emerald-700/80 text-emerald-100 border border-emerald-500/30">Thời lượng: 2 tiết (90 phút)</span>
          <span class="px-3 py-1 rounded-full text-xs font-semibold bg-teal-700/80 text-teal-100 border border-teal-500/30">SGK Kết nối tri thức</span>
        </div>
        <h1 class="text-3xl md:text-5xl font-extrabold tracking-tight text-white leading-tight">
          BÀI 2: THỰC HÀNH SỬ DỤNG HỆ ĐIỀU HÀNH
        </h1>
        <p class="text-emerald-100/90 text-sm md:text-base leading-relaxed">
          Làm chủ giao diện đồ hoạ, cây thư mục và phím tắt trên Windows & Ubuntu; hiểu cấu trúc vật lí đĩa từ (Track, Sector, Cluster); thực hành kiểm tra lỗi đĩa (Check Disk), hợp mảnh (Defragment) và các tiện ích danh bạ, bấm giờ thể thao, cảm biến thông minh trên thiết bị di động.
        </p>
        <div class="pt-2 flex flex-wrap gap-4 text-xs font-medium text-emerald-200">
          <span class="flex items-center gap-1.5"><i class="ph ph-folder-notch-open text-amber-400 text-base"></i> Quản lí tệp & Phím tắt</span>
          <span class="flex items-center gap-1.5"><i class="ph ph-hard-drive text-emerald-300 text-base"></i> Check Disk & Hợp mảnh Defrag</span>
          <span class="flex items-center gap-1.5"><i class="ph ph-device-mobile text-teal-300 text-base"></i> Tiện ích & Cảm biến di động</span>
          <span class="flex items-center gap-1.5"><i class="ph ph-check-circle text-amber-300 text-base"></i> 7 Bài tập SBT (2.1 - 2.7)</span>
        </div>
      </div>
    </section>

    <!-- SECTION 1: YÊU CẦU CẦN ĐẠT CHUẨN GDPT 2018 -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">1</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Yêu cầu cần đạt chuẩn GDPT 2018</h2>
          <p class="text-xs text-slate-500">Mục tiêu phát triển năng lực và phẩm chất theo chuẩn chương trình Tin học 11</p>
        </div>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div class="p-5 rounded-xl bg-slate-50 border border-slate-200/80 space-y-3">
          <div class="flex items-center gap-2 text-emerald-700 font-bold text-sm">
            <i class="ph ph-book-open-text text-lg"></i>
            <span>Về kiến thức cốt lõi</span>
          </div>
          <ul class="text-xs md:text-sm text-slate-600 space-y-2 list-disc list-inside">
            <li>Sử dụng được một số chức năng cơ bản của HĐH cho PC (giao diện đồ hoạ, Taskbar, Start, File Explorer trên Windows và Ubuntu).</li>
            <li>Sử dụng tiện ích bảo trì PC: hiểu cấu trúc đĩa từ (Track, Sector, Cluster), kiểm tra đĩa (Check Disk), hợp mảnh (Defragment) và dọn đĩa (Disk Cleanup).</li>
            <li>Sử dụng tiện ích di động: quản lí danh bạ nhóm, đặt lịch hẹn giờ, bấm giờ 1% giây, quản lí gỡ ứng dụng.</li>
            <li>Nhận biết các cảm biến thông minh và các phương thức đăng nhập sinh trắc học trên điện thoại.</li>
          </ul>
        </div>

        <div class="p-5 rounded-xl bg-slate-50 border border-slate-200/80 space-y-3">
          <div class="flex items-center gap-2 text-teal-700 font-bold text-sm">
            <i class="ph ph-gear-six text-lg"></i>
            <span>Về năng lực tin học</span>
          </div>
          <ul class="text-xs md:text-sm text-slate-600 space-y-2 list-disc list-inside">
            <li><strong>NLa:</strong> Thao tác thành thạo chuột, phím tắt hệ thống, nén tệp ZIP và tạo biểu tượng lối tắt (Shortcut).</li>
            <li><strong>NLc:</strong> Phân tích nguyên nhân máy tính chạy chậm do phân mảnh dữ liệu và kích hoạt công cụ tối ưu thích hợp.</li>
            <li><strong>NLd:</strong> Tự tra cứu, khai thác các tiện ích và cảm biến thông minh trên điện thoại phục vụ cuộc sống.</li>
            <li>Tổ chức cây thư mục lưu trữ bài học khoa học, dễ tìm kiếm.</li>
          </ul>
        </div>

        <div class="p-5 rounded-xl bg-slate-50 border border-slate-200/80 space-y-3">
          <div class="flex items-center gap-2 text-amber-600 font-bold text-sm">
            <i class="ph ph-shield-check text-lg"></i>
            <span>Về phẩm chất & Ý thức</span>
          </div>
          <ul class="text-xs md:text-sm text-slate-600 space-y-2 list-disc list-inside">
            <li><strong>Chăm chỉ:</strong> Tích cực rèn luyện kĩ năng thao tác trên máy tính và xử lí các sự cố phần mềm đơn giản.</li>
            <li><strong>Trách nhiệm:</strong> Có ý thức giữ gìn thiết bị phòng máy; tắt máy đúng quy trình an toàn.</li>
            <li>Định kì bảo trì, dọn dẹp tệp rác và sao lưu dữ liệu học tập cá nhân thường xuyên.</li>
            <li>Tôn trọng quyền riêng tư dữ liệu danh bạ và bảo mật thiết bị cá nhân.</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- SECTION 2: KHỞI ĐỘNG TƯƠNG TÁC -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">2</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Khởi động tương tác: Điểm tương đồng giữa PC và Di động</h2>
          <p class="text-xs text-slate-500">Tình huống thảo luận mở đầu bài học (SGK Tin học 11 Trang 10)</p>
        </div>
      </div>

      <div class="bg-emerald-50/60 rounded-xl p-5 border border-emerald-100 space-y-4">
        <p class="text-sm text-slate-700 leading-relaxed">
          <strong>Câu hỏi gợi mở:</strong> Thiết bị di động (smartphone, máy tính bảng) thực chất cũng là một loại máy tính cá nhân thu nhỏ. Dù dùng ngón tay chạm thay cho chuột, giao diện của chúng có rất nhiều điểm tương đồng. Hãy bấm chọn một thành phần bên dưới để khám phá điểm đối xứng:
        </p>

        <div class="grid grid-cols-2 md:grid-cols-4 gap-3">
          <button onclick="showWarmupFeature(1)" class="p-3 rounded-xl border border-slate-200 bg-white hover:border-emerald-500 text-center transition study-card">
            <i class="ph ph-desktop text-2xl text-emerald-600 mb-1"></i>
            <div class="font-bold text-xs text-slate-800">Màn hình chính</div>
            <div class="text-[11px] text-slate-500">Desktop vs Home screen</div>
          </button>

          <button onclick="showWarmupFeature(2)" class="p-3 rounded-xl border border-slate-200 bg-white hover:border-emerald-500 text-center transition study-card">
            <i class="ph ph-squares-four text-2xl text-teal-600 mb-1"></i>
            <div class="font-bold text-xs text-slate-800">Biểu tượng (Icon)</div>
            <div class="text-[11px] text-slate-500">Ứng dụng & Dữ liệu</div>
          </button>

          <button onclick="showWarmupFeature(3)" class="p-3 rounded-xl border border-slate-200 bg-white hover:border-emerald-500 text-center transition study-card">
            <i class="ph ph-battery-charging text-2xl text-blue-600 mb-1"></i>
            <div class="font-bold text-xs text-slate-800">Thanh trạng thái</div>
            <div class="text-[11px] text-slate-500">Status bar: Pin, Giờ, Mạng</div>
          </button>

          <button onclick="showWarmupFeature(4)" class="p-3 rounded-xl border border-slate-200 bg-white hover:border-emerald-500 text-center transition study-card">
            <i class="ph ph-rows text-2xl text-amber-600 mb-1"></i>
            <div class="font-bold text-xs text-slate-800">Thanh ứng dụng nhanh</div>
            <div class="text-[11px] text-slate-500">Taskbar vs Dock</div>
          </button>
        </div>

        <div id="warmupDetailBox" class="p-4 rounded-xl bg-white border border-emerald-200 text-xs md:text-sm text-slate-700 leading-relaxed shadow-sm">
          Bấm vào một biểu tượng ở trên để xem phân tích so sánh chi tiết.
        </div>
      </div>
    </section>

    <!-- SECTION 3: KHÁM PHÁ KIẾN THỨC CỐT LÕI (TABS) -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">3</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Khám phá kiến thức cốt lõi</h2>
          <p class="text-xs text-slate-500">Hệ thống hoá kiến thức lý thuyết trọng tâm bằng tab tương tác trực quan</p>
        </div>
      </div>

      <!-- TAB BUTTONS -->
      <div class="flex flex-wrap gap-2 border-b border-slate-200 pb-2">
        <button onclick="switchTheoryTab(1)" id="tabBtn1" class="px-4 py-2 rounded-lg text-xs md:text-sm font-semibold transition tab-active">
          1. Giao diện GUI & Quản lí tệp
        </button>
        <button onclick="switchTheoryTab(2)" id="tabBtn2" class="px-4 py-2 rounded-lg text-xs md:text-sm font-semibold text-slate-600 hover:bg-slate-100 transition">
          2. Cấu trúc đĩa từ & Phân mảnh
        </button>
        <button onclick="switchTheoryTab(3)" id="tabBtn3" class="px-4 py-2 rounded-lg text-xs md:text-sm font-semibold text-slate-600 hover:bg-slate-100 transition">
          3. Check Disk & Hợp mảnh Defrag
        </button>
        <button onclick="switchTheoryTab(4)" id="tabBtn4" class="px-4 py-2 rounded-lg text-xs md:text-sm font-semibold text-slate-600 hover:bg-slate-100 transition">
          4. Tiện ích di động & Cảm biến
        </button>
      </div>

      <!-- TAB CONTENT 1: GUI & TỆP -->
      <div id="tabContent1" class="space-y-5">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
            <h3 class="font-bold text-slate-800 text-sm md:text-base flex items-center gap-2 text-emerald-700">
              <i class="ph ph-windows-logo text-lg"></i>
              Giao diện đồ hoạ trên Windows
            </h3>
            <ul class="text-xs md:text-sm text-slate-600 space-y-2 list-disc list-inside">
              <li><strong>Thanh công việc (Taskbar):</strong> Nằm ở đáy màn hình, chứa nút Start, thanh Search, biểu tượng ghim và khay thông báo.</li>
              <li><strong>Thanh trạng thái (Status bar):</strong> Hiển thị ngày giờ, dung lượng pin, kết nối mạng Wi-Fi/Ethernet, mức loa và kiểu gõ bàn phím.</li>
              <li><strong>File Explorer (Win + E):</strong> Trình quản lí tệp theo cây thư mục phân cấp, hỗ trợ khung điều hướng Quick Access.</li>
              <li><strong>Biểu tượng tắt (Shortcut):</strong> Tệp liên kết trỏ đường dẫn (.lnk) có dấu hiệu nhận biết là <em>mũi tên nhỏ ở góc dưới bên trái icon</em>.</li>
            </ul>
          </div>

          <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
            <h3 class="font-bold text-slate-800 text-sm md:text-base flex items-center gap-2 text-teal-700">
              <i class="ph ph-keyboard text-lg"></i>
              Bộ phím tắt thao tác tệp kinh điển
            </h3>
            <div class="grid grid-cols-2 gap-2 text-xs font-mono">
              <div class="p-2 rounded bg-white border border-slate-200"><strong class="text-emerald-700">Ctrl + C:</strong> Sao chép (Copy)</div>
              <div class="p-2 rounded bg-white border border-slate-200"><strong class="text-emerald-700">Ctrl + V:</strong> Dán (Paste)</div>
              <div class="p-2 rounded bg-white border border-slate-200"><strong class="text-emerald-700">Ctrl + X:</strong> Cắt (Cut)</div>
              <div class="p-2 rounded bg-white border border-slate-200"><strong class="text-emerald-700">Ctrl + Shift + N:</strong> Thư mục mới</div>
              <div class="p-2 rounded bg-white border border-slate-200"><strong class="text-teal-700">F2:</strong> Đổi tên (Rename)</div>
              <div class="p-2 rounded bg-white border border-slate-200"><strong class="text-teal-700">Win + E:</strong> Mở File Explorer</div>
              <div class="p-2 rounded bg-white border border-slate-200"><strong class="text-teal-700">Win + D:</strong> Ẩn về Desktop</div>
              <div class="p-2 rounded bg-white border border-slate-200"><strong class="text-amber-700">Shift + Delete:</strong> Xoá vĩnh viễn</div>
            </div>
            <p class="text-[11px] text-slate-500 italic">Vận dụng phím tắt giúp tăng tốc độ làm việc gấp 3 lần so với chỉ dùng chuột.</p>
          </div>
        </div>
      </div>

      <!-- TAB CONTENT 2: CẤU TRÚC ĐĨA TỪ -->
      <div id="tabContent2" class="hidden space-y-5">
        <div class="p-4 rounded-xl bg-emerald-50/80 border border-emerald-200 text-xs md:text-sm text-slate-700 leading-relaxed">
          <strong>Cơ chế ghi đọc của đĩa từ HDD:</strong> Dữ liệu được ghi trên bề mặt đĩa kim loại phủ từ tính thông qua các đầu từ cơ học.
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <span class="text-xs font-bold text-emerald-700 uppercase tracking-wider">Khái niệm 1</span>
            <h4 class="font-bold text-slate-800 text-sm">Đường ghi (Track)</h4>
            <p class="text-xs text-slate-600">Các đường tròn đồng tâm trên mặt đĩa kim loại. Đầu đọc phải dịch chuyển cơ học ra vào giữa các track để tìm dữ liệu.</p>
          </div>

          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <span class="text-xs font-bold text-teal-700 uppercase tracking-wider">Khái niệm 2</span>
            <h4 class="font-bold text-slate-800 text-sm">Cung (Sector)</h4>
            <p class="text-xs text-slate-600">Đơn vị chia nhỏ trên mỗi đường ghi, có dung lượng chuẩn <strong>512 bytes</strong>. Đây là đơn vị vật lí nhỏ nhất có thể định vị.</p>
          </div>

          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <span class="text-xs font-bold text-blue-700 uppercase tracking-wider">Khái niệm 3</span>
            <h4 class="font-bold text-slate-800 text-sm">Liên cung (Cluster)</h4>
            <p class="text-xs text-slate-600">Đơn vị cấp phát bộ nhớ của hệ điều hành, thường gom <strong>8 cung liên tiếp (4096 bytes = 4 KB)</strong>. HĐH luôn cấp phát theo cluster.</p>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-amber-50 border border-amber-200 space-y-2">
          <h4 class="font-bold text-amber-900 text-sm flex items-center gap-2">
            <i class="ph ph-warning-circle text-base"></i>
            Hiện tượng phân mảnh đĩa cứng (Fragmentation) là gì?
          </h4>
          <p class="text-xs md:text-sm text-slate-700 leading-relaxed">
            Khi ta liên tục lưu, sửa và xoá tệp tin, các khoảng trống trên đĩa bị chia nhỏ rải rác. Khi lưu một tệp lớn, HĐH buộc phải chia tệp đó thành nhiều mảnh ghi vào các cluster không liền kề nằm ở nhiều track khác nhau. Khi đọc tệp, đầu từ phải dịch chuyển cơ học nhảy qua nhảy lại liên tục làm tốc độ máy tính chậm chạp rõ rệt.
          </p>
        </div>
      </div>

      <!-- TAB CONTENT 3: CHECK DISK & DEFRAG -->
      <div id="tabContent3" class="hidden space-y-5">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
            <div class="flex items-center gap-2 text-emerald-800 font-bold text-sm">
              <i class="ph ph-shield-check text-lg"></i>
              <span>Kiểm tra đĩa (Check Disk / Error checking)</span>
            </div>
            <p class="text-xs md:text-sm text-slate-600">
              Quét toàn bộ bề mặt đĩa để phát hiện các <strong>bad sector (cung hỏng vật lí)</strong> và lỗi liên kết tệp mồ côi. HĐH sẽ tự động sửa lỗi và đánh dấu cô lập các cung hỏng để không ghi dữ liệu vào đó nữa.
            </p>
            <div class="p-3 bg-white rounded-lg border border-slate-200 text-xs text-slate-700 font-medium">
              Vào File Explorer → Nháy phải ổ đĩa → Properties → Thẻ Tools → Bấm <strong>Check</strong>.
            </div>
          </div>

          <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
            <div class="flex items-center gap-2 text-teal-800 font-bold text-sm">
              <i class="ph ph-arrows-merge text-lg"></i>
              <span>Hợp mảnh đĩa cứng (Defragment & Optimize)</span>
            </div>
            <p class="text-xs md:text-sm text-slate-600">
              Sắp xếp lại các cluster rải rác của từng tệp nằm liền kề nhau trên cùng một track và dồn khoảng trống về cuối ổ đĩa, giúp đầu từ đọc tệp nhanh gấp nhiều lần.
            </p>
            <div class="p-3 bg-white rounded-lg border border-slate-200 text-xs text-slate-700 font-medium">
              Vào Properties → Thẻ Tools → Bấm <strong>Optimize</strong> (Chỉ cần thiết cho ổ đĩa từ HDD).
            </div>
          </div>
        </div>
      </div>

      <!-- TAB CONTENT 4: DI ĐỘNG & CẢM BIẾN -->
      <div id="tabContent4" class="hidden space-y-5">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <h4 class="font-bold text-slate-800 text-sm text-emerald-700">Quản lí danh bạ nhóm</h4>
            <p class="text-xs text-slate-600">Tạo nhóm bạn bè, gia đình để gửi tin nhắn hoặc gọi điện cho nhiều người cùng lúc chỉ với một chạm.</p>
          </div>

          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <h4 class="font-bold text-slate-800 text-sm text-teal-700">Đồng hồ bấm giờ thể thao 1% giây</h4>
            <p class="text-xs text-slate-600">Chức năng Lap ghi lại các mốc thời gian hoàn thành vòng chạy chính xác đến 0.01s mà không dừng bộ đếm.</p>
          </div>

          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <h4 class="font-bold text-slate-800 text-sm text-blue-700">7 Cảm biến thông minh (SBT 2.6)</h4>
            <p class="text-xs text-slate-600">Cảm ứng điện dung, gia tốc kế (xoay màn hình), con quay hồi chuyển (chơi game), cảm biến tiệm cận (tắt màn hình khi áp tai), cảm biến ánh sáng, GPS, vân tay.</p>
          </div>

          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <h4 class="font-bold text-slate-800 text-sm text-amber-700">Bảo mật sinh trắc học</h4>
            <p class="text-xs text-slate-600">So sánh 4 phương thức mở khoá: Mật khẩu kí tự (chắc chắn), Mã PIN (nhanh), Vân tay (dưới 0.3s) và Face ID (quét 3D hồng ngoại).</p>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 4: SANDBOX THỰC HÀNH ẢO (VIRTUAL LAB) -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">4</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Sandbox Thực hành ảo: Hợp mảnh đĩa & Cảm biến di động</h2>
          <p class="text-xs text-slate-500">Trực quan hoá thuật toán hợp mảnh cluster đĩa cứng và phòng thử nghiệm cảm biến</p>
        </div>
      </div>

      <!-- LAB 1: DEFRAG SIMULATOR -->
      <div class="bg-slate-900 text-slate-100 rounded-xl p-6 space-y-6">
        <div class="flex flex-wrap items-center justify-between gap-3 border-b border-slate-800 pb-4">
          <div>
            <h3 class="text-base font-bold text-emerald-400 flex items-center gap-2">
              <i class="ph ph-hard-drive text-xl"></i>
              Phòng thực hành 1: Trình giả lập Hợp mảnh đĩa cứng (Disk Defragmenter Visualizer)
            </h3>
            <p class="text-xs text-slate-400 mt-1">48 ô bên dưới đại diện cho 48 Clusters trên bề mặt ổ đĩa từ HDD:</p>
          </div>
          <div class="flex items-center gap-2">
            <button onclick="fragmentDisk()" class="px-3 py-1.5 rounded-lg bg-amber-600 hover:bg-amber-500 text-white font-bold text-xs flex items-center gap-1 transition">
              <i class="ph ph-shuffle text-sm"></i>
              <span>Mô phỏng phân mảnh</span>
            </button>
            <button onclick="defragmentDisk()" id="defragBtn" class="px-3 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white font-bold text-xs flex items-center gap-1 transition">
              <i class="ph ph-arrows-merge text-sm"></i>
              <span>Hợp mảnh ngay</span>
            </button>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-12 gap-6 items-center">
          <!-- 48 CLUSTERS GRID -->
          <div class="md:col-span-8 bg-slate-950 p-4 rounded-xl border border-slate-800 space-y-3">
            <div class="flex items-center justify-between text-xs font-mono text-slate-400">
              <span>BẢN ĐỒ CÁC LIÊN CUNG (48 CLUSTERS)</span>
              <span id="fragStatusBadge" class="px-2 py-0.5 rounded text-[11px] font-bold bg-amber-950 text-amber-400 border border-amber-500/30">Phân mảnh: 62%</span>
            </div>

            <div class="grid grid-cols-12 gap-1.5 p-2 bg-black rounded-lg" id="clusterGrid">
              <!-- Rendered via JS -->
            </div>

            <!-- LEGEND -->
            <div class="flex flex-wrap items-center gap-4 text-xs font-mono pt-1 text-slate-400">
              <span class="flex items-center gap-1.5"><span class="w-3 h-3 rounded bg-red-500 inline-block"></span> Tệp A (Word)</span>
              <span class="flex items-center gap-1.5"><span class="w-3 h-3 rounded bg-blue-500 inline-block"></span> Tệp B (Excel)</span>
              <span class="flex items-center gap-1.5"><span class="w-3 h-3 rounded bg-emerald-500 inline-block"></span> Tệp C (Video)</span>
              <span class="flex items-center gap-1.5"><span class="w-3 h-3 rounded bg-slate-700 inline-block"></span> Khoảng trống (Free)</span>
            </div>
          </div>

          <!-- STATS MONITOR -->
          <div class="md:col-span-4 bg-slate-950 p-4 rounded-xl border border-slate-800 space-y-3 text-xs font-mono">
            <div class="border-b border-slate-800 pb-2 text-slate-400 font-bold uppercase">HIỆU NĂNG ĐẦU TỪ CƠ HỌC</div>
            <div class="space-y-2">
              <div class="flex justify-between">
                <span class="text-slate-400">Thời gian truy xuất (Seek time):</span>
                <span id="seekTimeVal" class="text-amber-400 font-bold">14.8 ms (Chậm)</span>
              </div>
              <div class="flex justify-between">
                <span class="text-slate-400">Số lần đầu từ nhảy track:</span>
                <span id="headJumpsVal" class="text-amber-400 font-bold">18 lần</span>
              </div>
              <div class="flex justify-between">
                <span class="text-slate-400">Trạng thái tệp A, B, C:</span>
                <span id="fileContinuityVal" class="text-amber-300">Bị xé nhỏ 4 đoạn</span>
              </div>
            </div>
            <p class="text-[11px] text-slate-400 pt-2 border-t border-slate-800 leading-relaxed">
              Bấm <strong>Hợp mảnh ngay</strong> để theo dõi quá trình gom các cluster cùng màu về cạnh nhau.
            </p>
          </div>
        </div>
      </div>

      <!-- LAB 2: MOBILE SENSOR SIMULATOR -->
      <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-4">
        <h3 class="text-sm md:text-base font-bold text-slate-800 flex items-center gap-2">
          <i class="ph ph-device-mobile text-teal-600 text-lg"></i>
          Phòng thực hành 2: Giả lập 4 Cảm biến & Cơ chế Mở khoá Di động
        </h3>

        <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
          <!-- SENSOR 1: PROXIMITY -->
          <div class="p-4 rounded-xl bg-white border border-slate-200 space-y-3 text-xs">
            <div class="font-bold text-slate-800 flex items-center justify-between">
              <span>Cảm biến tiệm cận</span>
              <i class="ph ph-ear text-base text-emerald-600"></i>
            </div>
            <p class="text-slate-500">Mô phỏng khi áp điện thoại lên tai nghe gọi:</p>
            <button onclick="toggleProximity()" id="proxBtn" class="w-full py-2 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 font-semibold transition">
              Áp tai vào điện thoại
            </button>
            <div id="proxScreen" class="h-12 rounded-lg bg-emerald-600 text-white flex items-center justify-center font-bold text-[11px] transition-all">
              Màn hình BẬT
            </div>
          </div>

          <!-- SENSOR 2: AMBIENT LIGHT -->
          <div class="p-4 rounded-xl bg-white border border-slate-200 space-y-3 text-xs">
            <div class="font-bold text-slate-800 flex items-center justify-between">
              <span>Cảm biến ánh sáng</span>
              <i class="ph ph-sun text-base text-amber-500"></i>
            </div>
            <p class="text-slate-500">Kéo độ sáng môi trường xung quanh:</p>
            <input type="range" min="10" max="100" value="80" id="lightRange" oninput="updateLightSensor(this.value)" class="w-full accent-amber-500">
            <div id="screenBrightnessBox" class="h-12 rounded-lg bg-amber-100 border border-amber-300 text-amber-900 flex items-center justify-center font-bold text-[11px]">
              Độ sáng màn hình: 80%
            </div>
          </div>

          <!-- SENSOR 3: ACCELEROMETER -->
          <div class="p-4 rounded-xl bg-white border border-slate-200 space-y-3 text-xs">
            <div class="font-bold text-slate-800 flex items-center justify-between">
              <span>Gia tốc kế (Xoay máy)</span>
              <i class="ph ph-arrows-clockwise text-base text-blue-600"></i>
            </div>
            <p class="text-slate-500">Mô phỏng đổi góc cầm thiết bị:</p>
            <button onclick="rotateScreen()" class="w-full py-2 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 font-semibold transition">
              Xoay thiết bị 90 độ
            </button>
            <div id="rotateScreenBox" class="h-12 rounded-lg bg-blue-50 border border-blue-200 text-blue-800 flex items-center justify-center font-bold text-[11px]">
              Chế độ Dọc (Portrait)
            </div>
          </div>

          <!-- SENSOR 4: BIOMETRIC UNLOCK -->
          <div class="p-4 rounded-xl bg-white border border-slate-200 space-y-3 text-xs">
            <div class="font-bold text-slate-800 flex items-center justify-between">
              <span>Xác thực Face ID / Vân tay</span>
              <i class="ph ph-fingerprint text-base text-teal-600"></i>
            </div>
            <p class="text-slate-500">Thử nghiệm mở khoá sinh trắc:</p>
            <button onclick="testBiometric()" class="w-full py-2 rounded-lg bg-teal-600 hover:bg-teal-500 text-white font-semibold transition">
              Quét sinh trắc học
            </button>
            <div id="bioResultBox" class="h-12 rounded-lg bg-slate-100 text-slate-600 flex items-center justify-center font-bold text-[11px]">
              Đang khoá máy
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 5: HOẠT ĐỘNG LUYỆN TẬP (SGK TRANG 14) -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">5</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Hoạt động luyện tập: Thao tác thực tế (SGK Trang 14)</h2>
          <p class="text-xs text-slate-500">Quy trình thực hiện bài tập Luyện tập 1 & 2 trong Sách giáo khoa</p>
        </div>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-800 text-sm md:text-base flex items-center gap-2 text-emerald-700">
            <i class="ph ph-users-three text-lg"></i>
            Luyện tập 1: Quản lí nhóm danh bạ trên điện thoại
          </h3>
          <p class="text-xs md:text-sm text-slate-600 leading-relaxed">
            Mỗi liên hệ có thể thuộc nhiều nhóm khác nhau (nhóm Học tập, nhóm Bạn thân, nhóm Gia đình).
          </p>
          <div class="space-y-1.5 text-xs text-slate-700 bg-white p-3 rounded-lg border border-slate-200">
            <p><strong>Bước 1:</strong> Mở ứng dụng Danh bạ (Contacts) → Chọn tab Nhóm (Groups).</p>
            <p><strong>Bước 2:</strong> Nhấn nút '+' Tạo nhóm mới, đặt tên nhóm là <code>Nhom_Tin11</code>.</p>
            <p><strong>Bước 3:</strong> Chọn các số điện thoại từ danh bạ có sẵn và nhấn Lưu (Save).</p>
            <p><strong>Thử nghiệm:</strong> Soạn tin nhắn gửi đồng thời cho toàn bộ thành viên trong nhóm.</p>
          </div>
        </div>

        <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-800 text-sm md:text-base flex items-center gap-2 text-teal-700">
            <i class="ph ph-timer text-lg"></i>
            Luyện tập 2: Đồng hồ đếm giờ thể thao chính xác 1% giây
          </h3>
          <p class="text-xs md:text-sm text-slate-600 leading-relaxed">
            Đo chính xác đến 0.01 giây (1 phần trăm giây) phục vụ các hoạt động thể thao học đường.
          </p>
          <div class="space-y-1.5 text-xs text-slate-700 bg-white p-3 rounded-lg border border-slate-200">
            <p><strong>Bước 1:</strong> Mở ứng dụng Đồng hồ (Clock) → Chuyển sang thẻ Bấm giờ (Stopwatch).</p>
            <p><strong>Bước 2:</strong> Nhấn Bắt đầu (Start) khi bạn xuất phát chạy.</p>
            <p><strong>Bước 3:</strong> Nhấn nút Vòng (Lap) tại các mốc 100m, 200m để ghi lại từng chặng.</p>
            <p><strong>Bước 4:</strong> Nhấn Dừng (Stop) và đối chiếu kết quả thành tích các bạn trong tổ.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 6: VẬN DỤNG THỰC TẾ & BẢO TRÌ HỆ THỐNG -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">6</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Vận dụng thực tế & Bảo trì hệ thống</h2>
          <p class="text-xs text-slate-500">Khám phá tiện ích dọn rác bộ nhớ và bảo mật thiết bị thông minh (SGK Trang 14)</p>
        </div>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-800 text-sm md:text-base flex items-center gap-2 text-emerald-700">
            <i class="ph ph-trash text-lg"></i>
            Vận dụng 1: Tiện ích dọn đĩa (Disk Cleanup)
          </h3>
          <p class="text-xs md:text-sm text-slate-600 leading-relaxed">
            Trong thẻ General của cửa sổ Properties ổ đĩa C:, tiện ích Disk Cleanup giúp giải phóng hàng GB bộ nhớ:
          </p>
          <ul class="text-xs text-slate-700 space-y-1.5 list-disc list-inside">
            <li><strong>Temporary Files:</strong> Tệp tạm sinh ra khi cài đặt phần mềm hoặc lướt web.</li>
            <li><strong>Recycle Bin:</strong> Xoá sạch toàn bộ các tệp đã đưa vào thùng rác.</li>
            <li><strong>Thumbnails:</strong> Bộ nhớ đệm lưu hình thu nhỏ của các tệp ảnh và video.</li>
            <li><strong>Windows Update Cleanup:</strong> Bản sao lưu các bản cập nhật cũ đã hoàn thành.</li>
          </ul>
        </div>

        <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-800 text-sm md:text-base flex items-center gap-2 text-teal-700">
            <i class="ph ph-lock-key text-lg"></i>
            Vận dụng 2: So sánh 4 phương thức mở khoá thiết bị
          </h3>
          <div class="space-y-2 text-xs text-slate-700">
            <p><strong>1. Mật khẩu chữ & số:</strong> An toàn cao nhất nhưng mất thời gian gõ, dễ nhìn trộm.</p>
            <p><strong>2. Mã PIN:</strong> Dãy 4 - 6 số tiện lợi, phổ biến làm phương án dự phòng.</p>
            <p><strong>3. Cảm biến vân tay:</strong> Cực nhanh dưới 0.3s, độ tin cậy sinh trắc cao; khó nhận khi ngón tay ướt.</p>
            <p><strong>4. Nhận diện khuôn mặt (Face ID):</strong> Nhìn vào máy mở ngay; camera 3D chiếu hồng ngoại chống giả mạo rất tốt.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 7: ĐÁNH GIÁ 3 ĐỊNH DẠNG TRẮC NGHIỆM -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-8">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">7</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Kiểm tra đánh giá 3 định dạng trắc nghiệm (Chuẩn GDPT 2018)</h2>
          <p class="text-xs text-slate-500">Đầy đủ 3 dạng: Nhiều lựa chọn, Đúng/Sai chuẩn BGDĐT và Ghép nối - Điền khuyết</p>
        </div>
      </div>

      <!-- FORMAT 1: MULTIPLE CHOICE -->
      <div class="space-y-4">
        <div class="flex items-center gap-2 text-sm font-bold text-emerald-800 bg-emerald-50 px-3 py-1.5 rounded-lg w-fit">
          <i class="ph ph-list-numbers text-base"></i>
          <span>Phần 1: Câu trắc nghiệm nhiều lựa chọn (4 câu)</span>
        </div>

        <!-- MC 1 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50 space-y-3">
          <p class="text-sm font-semibold text-slate-800">
            <strong>Câu 1:</strong> Đơn vị cấp phát bộ nhớ của hệ điều hành trên đĩa từ gồm 8 cung (sector) liên tiếp được gọi là gì?
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs md:text-sm">
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc1" value="A" class="text-emerald-600 focus:ring-emerald-500">
              <span>A. Đường ghi (Track)</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc1" value="B" class="text-emerald-600 focus:ring-emerald-500">
              <span>B. Liên cung (Cluster)</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc1" value="C" class="text-emerald-600 focus:ring-emerald-500">
              <span>C. Băng từ (Tape)</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc1" value="D" class="text-emerald-600 focus:ring-emerald-500">
              <span>D. Byte</span>
            </label>
          </div>
        </div>

        <!-- MC 2 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50 space-y-3">
          <p class="text-sm font-semibold text-slate-800">
            <strong>Câu 2:</strong> Dấu hiệu đặc trưng để nhận biết một biểu tượng tắt (Shortcut) trên hệ điều hành Windows là gì?
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs md:text-sm">
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc2" value="A" class="text-emerald-600 focus:ring-emerald-500">
              <span>A. Tên biểu tượng luôn có màu đỏ nhấp nháy.</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc2" value="B" class="text-emerald-600 focus:ring-emerald-500">
              <span>B. Luôn có mũi tên nhỏ ở góc dưới bên trái của biểu tượng.</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc2" value="C" class="text-emerald-600 focus:ring-emerald-500">
              <span>C. Biểu tượng có kích thước lớn gấp đôi các biểu tượng thông thường.</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc2" value="D" class="text-emerald-600 focus:ring-emerald-500">
              <span>D. Không thể nháy đúp chuột để mở đối tượng.</span>
            </label>
          </div>
        </div>

        <!-- MC 3 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50 space-y-3">
          <p class="text-sm font-semibold text-slate-800">
            <strong>Câu 3:</strong> Tổ hợp phím tắt nào được dùng để tạo nhanh một thư mục mới (New Folder) trong File Explorer của Windows?
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs md:text-sm">
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc3" value="A" class="text-emerald-600 focus:ring-emerald-500">
              <span>A. Ctrl + N</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc3" value="B" class="text-emerald-600 focus:ring-emerald-500">
              <span>B. Ctrl + Shift + N</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc3" value="C" class="text-emerald-600 focus:ring-emerald-500">
              <span>C. Alt + Shift + N</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc3" value="D" class="text-emerald-600 focus:ring-emerald-500">
              <span>D. Windows + F</span>
            </label>
          </div>
        </div>

        <!-- MC 4 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50 space-y-3">
          <p class="text-sm font-semibold text-slate-800">
            <strong>Câu 4:</strong> Cảm biến nào trên điện thoại di động có tác dụng tự động tắt màn hình khi người dùng áp máy lên tai để nghe cuộc gọi?
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs md:text-sm">
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc4" value="A" class="text-emerald-600 focus:ring-emerald-500">
              <span>A. Cảm biến gia tốc</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc4" value="B" class="text-emerald-600 focus:ring-emerald-500">
              <span>B. Cảm biến tiệm cận (Proximity sensor)</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc4" value="C" class="text-emerald-600 focus:ring-emerald-500">
              <span>C. Cảm biến từ trường (La bàn)</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc4" value="D" class="text-emerald-600 focus:ring-emerald-500">
              <span>D. Cảm biến vân tay</span>
            </label>
          </div>
        </div>
      </div>

      <!-- FORMAT 2: TRUE / FALSE -->
      <div class="space-y-4">
        <div class="flex items-center gap-2 text-sm font-bold text-teal-800 bg-teal-50 px-3 py-1.5 rounded-lg w-fit">
          <i class="ph ph-check-square-offset text-base"></i>
          <span>Phần 2: Câu trắc nghiệm Đúng/Sai (Chuẩn thang điểm BGDĐT)</span>
        </div>

        <!-- TF 1 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50 space-y-3">
          <p class="text-sm font-semibold text-slate-800">
            <strong>Câu 1:</strong> Xét các nhận định sau về hiện tượng phân mảnh và tiện ích hợp mảnh đĩa cứng:
          </p>
          <div class="space-y-2 text-xs md:text-sm">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>a) Hiện tượng phân mảnh làm các cluster của một tệp bị ghi rải rác trên nhiều đường ghi khác nhau.</span>
              <div class="flex gap-4">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf1_a" value="T"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf1_a" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>b) Tiện ích hợp mảnh (Defragment) có tác dụng gom các cluster liên tục giúp đầu từ đọc tệp nhanh hơn.</span>
              <div class="flex gap-4">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf1_b" value="T"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf1_b" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>c) Việc hợp mảnh đĩa cứng cần được thực hiện liên tục hàng giờ trên các ổ đĩa thể rắn (SSD).</span>
              <div class="flex gap-4">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf1_c" value="T"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf1_c" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>d) Tiện ích kiểm tra đĩa (Check Disk) có thể phát hiện và loại bỏ các bad sector khỏi danh sách sử dụng.</span>
              <div class="flex gap-4">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf1_d" value="T"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf1_d" value="F"> Sai</label>
              </div>
            </div>
          </div>
        </div>

        <!-- TF 2 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50 space-y-3">
          <p class="text-sm font-semibold text-slate-800">
            <strong>Câu 2:</strong> Xét các nhận định sau về các tiện ích tệp và di động:
          </p>
          <div class="space-y-2 text-xs md:text-sm">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>a) File Explorer của Windows có khả năng tìm kiếm toàn văn nội dung bên trong tệp tài liệu.</span>
              <div class="flex gap-4">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf2_a" value="T"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf2_a" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>b) Nén tệp văn bản (DOCX, TXT) thường có tỉ lệ giảm dung lượng cao hơn nhiều so với nén ảnh JPEG.</span>
              <div class="flex gap-4">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf2_b" value="T"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf2_b" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>c) Xoá biểu tượng tắt (Shortcut) ngoài màn hình Desktop sẽ làm xoá luôn tệp dữ liệu gốc bên trong ổ C:.</span>
              <div class="flex gap-4">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf2_c" value="T"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf2_c" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>d) Đồng hồ bấm giờ thể thao trên điện thoại có khả năng ghi các mốc thời gian chính xác đến 1% giây.</span>
              <div class="flex gap-4">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf2_d" value="T"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf2_d" value="F"> Sai</label>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- FORMAT 3: MATCHING & FILL IN THE BLANK -->
      <div class="space-y-4">
        <div class="flex items-center gap-2 text-sm font-bold text-amber-800 bg-amber-50 px-3 py-1.5 rounded-lg w-fit">
          <i class="ph ph-intersect text-base"></i>
          <span>Phần 3: Ghép nối tiện ích & Điền khuyết thuật ngữ</span>
        </div>

        <!-- MATCHING -->
        <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50 space-y-3">
          <p class="text-sm font-semibold text-slate-800">
            <strong>Bài tập ghép cặp:</strong> Bấm chọn 1 tiện ích ở cột Trái, sau đó bấm chọn 1 nhiệm vụ tương ứng ở cột Phải để nối cặp:
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs md:text-sm">
            <div class="space-y-2" id="matchLeftCols">
              <button onclick="handleMatchLeft(0)" id="mLeft0" class="w-full p-2.5 rounded-lg border-2 border-slate-200 bg-white text-left font-semibold hover:border-emerald-500 transition">1. Defragment and Optimize</button>
              <button onclick="handleMatchLeft(1)" id="mLeft1" class="w-full p-2.5 rounded-lg border-2 border-slate-200 bg-white text-left font-semibold hover:border-emerald-500 transition">2. Check Disk (Error checking)</button>
              <button onclick="handleMatchLeft(2)" id="mLeft2" class="w-full p-2.5 rounded-lg border-2 border-slate-200 bg-white text-left font-semibold hover:border-emerald-500 transition">3. Disk Cleanup</button>
              <button onclick="handleMatchLeft(3)" id="mLeft3" class="w-full p-2.5 rounded-lg border-2 border-slate-200 bg-white text-left font-semibold hover:border-emerald-500 transition">4. Tiện ích Nén tệp (ZIP)</button>
            </div>
            <div class="space-y-2" id="matchRightCols">
              <button onclick="handleMatchRight(1)" id="mRight1" class="w-full p-2.5 rounded-lg border-2 border-slate-200 bg-white text-left hover:border-emerald-500 transition">B. Quét phát hiện bad sector và sửa lỗi liên kết tệp tin</button>
              <button onclick="handleMatchRight(3)" id="mRight3" class="w-full p-2.5 rounded-lg border-2 border-slate-200 bg-white text-left hover:border-emerald-500 transition">D. Giảm dung lượng tệp tin và rút ngắn thời gian gửi qua mạng Internet</button>
              <button onclick="handleMatchRight(0)" id="mRight0" class="w-full p-2.5 rounded-lg border-2 border-slate-200 bg-white text-left hover:border-emerald-500 transition">A. Sắp xếp lại các cluster rải rác của tệp nằm liền kề nhau</button>
              <button onclick="handleMatchRight(2)" id="mRight2" class="w-full p-2.5 rounded-lg border-2 border-slate-200 bg-white text-left hover:border-emerald-500 transition">C. Quét và giải phóng an toàn các tệp tạm, thùng rác trên ổ C:</button>
            </div>
          </div>
          <div id="matchNotice" class="text-xs text-emerald-700 font-semibold h-4"></div>
        </div>

        <!-- FILL BLANKS -->
        <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50 space-y-3">
          <p class="text-sm font-semibold text-slate-800">
            <strong>Điền thuật ngữ vào chỗ trống:</strong> Nhập từ thích hợp vào các ô trống bên dưới:
          </p>
          <div class="p-4 rounded-xl bg-white border border-slate-200 text-xs md:text-sm leading-relaxed text-slate-700 space-y-3">
            <p>
              1. Một cung (sector) trên bề mặt đĩa từ HDD có dung lượng chuẩn là <input type="text" id="blank1" class="blank-input" placeholder="(nhập số byte)"> bytes.
            </p>
            <p>
              2. Biểu tượng lối tắt trên màn hình nền của Windows được gọi là biểu tượng <input type="text" id="blank2" class="blank-input" placeholder="(nhập từ)"> (Shortcut).
            </p>
            <p>
              3. Phím tắt <input type="text" id="blank3" class="blank-input" placeholder="(nhập phím)"> được dùng để đổi tên nhanh cho tệp hoặc thư mục đang chọn.
            </p>
          </div>
        </div>
      </div>

      <!-- SUBMIT BUTTON & SCORE RESULT -->
      <div class="pt-4 flex flex-col sm:flex-row items-center justify-between gap-4 border-t border-slate-200">
        <button onclick="gradeAllQuizzes()" class="px-6 py-3 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-sm flex items-center gap-2 shadow-lg shadow-emerald-600/20 transition study-card">
          <i class="ph ph-check-fat text-lg"></i>
          <span>Chấm điểm & Xem giải thích chi tiết</span>
        </button>

        <div id="quizScoreBox" class="hidden px-5 py-3 rounded-xl bg-slate-100 border border-slate-300 font-bold text-sm text-slate-800">
          <!-- Score output -->
        </div>
      </div>
    </section>

    <!-- SECTION 8: HƯỚNG DẪN GIẢI TOÀN BỘ CÂU HỎI SGK / SBT (COLLAPSIBLE TOGGLES) -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">8</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Đáp án tác giả & Hướng dẫn giải chi tiết toàn bộ bài tập SGK & SBT (2.1 - 2.7)</h2>
          <p class="text-xs text-slate-500">Chuẩn tài liệu Sách bài tập (SBT Trang 7 - 9, Đáp án Trang 42 - 45) có nút bấm toggle ẩn/hiện</p>
        </div>
      </div>

      <div class="space-y-4">
        <!-- ITEM 1 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt2_1')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Bài 2.1 (SBT Trang 7 - Đáp án Trang 42) - Tạo cây thư mục phân cấp
            </span>
            <i id="icon_sbt2_1" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt2_1" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đề bài:</strong> Hãy tạo cây thư mục trên máy tính cá nhân bắt đầu từ thư mục 'Tài liệu', bên trong có các thư mục con 'Các bài học' (gồm Toán, Tin học, Vật lí...) và 'Nhạc và video'. Sau đó tạo một số tệp và thực hiện sao chép, đổi tên, xoá tệp.</p>
            <p><strong>Đáp án tác giả chuẩn:</strong> Mỗi hệ điều hành có thể có giao diện riêng để tạo cây thư mục. Trên Windows:</p>
            <ul class="list-disc list-inside space-y-1 text-slate-600">
              <li>Mở File Explorer (Win + E), vào ổ đĩa D: hoặc thư mục Documents.</li>
              <li>Nhấn tổ hợp phím <code>Ctrl + Shift + N</code> để tạo thư mục mới, đặt tên là <code>Tai_lieu</code>.</li>
              <li>Mở <code>Tai_lieu</code>, tạo tiếp 2 thư mục con: <code>Cac_bai_hoc</code> và <code>Nhac_va_video</code>.</li>
              <li>Trong <code>Cac_bai_hoc</code>, tạo các thư mục: <code>Toan</code>, <code>Tin_hoc</code>, <code>Vat_li</code>.</li>
              <li>Nhấn phím <code>F2</code> để đổi tên tệp/thư mục; nhấn phím <code>Delete</code> để xoá vào thùng rác.</li>
            </ul>
          </div>
        </div>

        <!-- ITEM 2 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt2_2')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Bài 2.2 (SBT Trang 7 - Đáp án Trang 42) - Tìm kiếm toàn văn trong File Explorer
            </span>
            <i id="icon_sbt2_2" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt2_2" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đề bài:</strong> Tiện ích tìm kiếm tệp theo từ khoá trong File Explorer.</p>
            <p><strong>Đáp án tác giả chuẩn:</strong> Hệ điều hành Windows có tính năng tìm kiếm tệp rất hữu ích:</p>
            <ul class="list-disc list-inside space-y-1 text-slate-600">
              <li>Chọn thư mục cần tìm trong File Explorer rồi nhập từ khoá vào ô Search ở góc trên bên phải cửa sổ và nhấn Enter.</li>
              <li>Nếu muốn tìm trên toàn bộ các ổ đĩa của máy tính, chọn thư mục gốc là <strong>This PC</strong>.</li>
              <li><strong>Đặc biệt (Full-text search):</strong> Không chỉ tìm các tệp có từ khoá ở tên tệp, File Explorer còn quét và hiển thị cả các tệp có từ khoá nằm bên trong nội dung văn bản (đối với tệp Word, Text, PDF).</li>
            </ul>
          </div>
        </div>

        <!-- ITEM 3 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt2_3')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Bài 2.3 (SBT Trang 7 - Đáp án Trang 43) - Tiện ích tìm kiếm chung trên Taskbar
            </span>
            <i id="icon_sbt2_3" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt2_3" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đề bài:</strong> Tiện ích tìm kiếm chung nằm trên thanh công việc (Taskbar).</p>
            <p><strong>Đáp án tác giả chuẩn:</strong> Để tìm ứng dụng, tệp hoặc nội dung trên Internet, nháy vào biểu tượng kính lúp trên thanh công việc (hoặc bấm <code>Win + S</code>), nhập từ khoá rồi nhấn Enter.</p>
            <p>Giao diện cho phép chọn phạm vi tìm kiếm: <strong>All</strong> (mặc định là tất cả), <strong>Apps</strong> (chỉ tìm phần mềm), <strong>Documents</strong> (chỉ tìm tệp tài liệu), <strong>Web</strong> (tìm trên mạng), <strong>Settings</strong> (tìm mục cài đặt hệ thống). Tại danh sách kết quả, có thể nháy chuột để chạy ứng dụng, mở vị trí tệp hoặc ghim vào thanh Taskbar/menu Start.</p>
          </div>
        </div>

        <!-- ITEM 4 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt2_4')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Bài 2.4 (SBT Trang 8 - Đáp án Trang 43) - Tiện ích nén tệp (ZIP)
            </span>
            <i id="icon_sbt2_4" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt2_4" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đề bài:</strong> Tiện ích nén tệp và tỉ lệ nén tệp.</p>
            <p><strong>Đáp án tác giả chuẩn:</strong></p>
            <ul class="list-disc list-inside space-y-1 text-slate-600">
              <li><strong>Bản chất:</strong> Nén tệp giúp giảm dung lượng lưu trữ trên đĩa và giảm thời gian truyền tải qua mạng.</li>
              <li><strong>Tỉ lệ nén:</strong> Tuỳ theo bản chất tệp. Tệp ảnh JPEG chỉ nén được khoảng 10 - 15%; trong khi tệp văn bản (DOCX, TXT) có thể nén giảm tới 70 - 80% dung lượng.</li>
              <li><strong>Thao tác:</strong> Chọn các tệp/thư mục → Nháy chuột phải → Chọn 'Nén thành tệp ZIP' (hoặc Send to → Compressed folder).</li>
              <li><strong>Lưu ý:</strong> Không nên dùng tiếng Việt có dấu khi đặt tên tệp nén để tránh lỗi giải nén trên các hệ điều hành khác.</li>
            </ul>
          </div>
        </div>

        <!-- ITEM 5 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt2_5')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Bài 2.5 (SBT Trang 8 - Đáp án Trang 44) - Đường dẫn và biểu tượng tắt (Shortcut)
            </span>
            <i id="icon_sbt2_5" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt2_5" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đề bài:</strong> Đường dẫn tệp, thư mục và cách tạo biểu tượng tắt (Shortcut).</p>
            <p><strong>Đáp án tác giả chuẩn:</strong></p>
            <ul class="list-disc list-inside space-y-1 text-slate-600">
              <li><strong>Đường dẫn đầy đủ:</strong> Bắt đầu từ tên ổ đĩa, qua các thư mục phân cấp đến tệp đích (Ví dụ: <code>C:\\tailieu\\baihoc\\tinhoc\\baitap.docx</code>).</li>
              <li><strong>Biểu tượng tắt (Shortcut):</strong> Là tệp liên kết đặc biệt chứa đường dẫn trỏ đến tệp/thư mục gốc nhằm giúp người dùng mở nhanh đối tượng mà không cần đi tìm sâu trong ổ đĩa.</li>
              <li><strong>Dấu hiệu nhận biết:</strong> Biểu tượng Shortcut trên Windows luôn có một <strong>mũi tên nhỏ ở góc dưới bên trái</strong> của icon.</li>
              <li><strong>Cách tạo:</strong> Nháy chuột phải vào đối tượng → Chọn 'Send to → Desktop (create shortcut)'. Xoá biểu tượng shortcut chỉ xoá đường dẫn tắt, không làm mất tệp gốc.</li>
            </ul>
          </div>
        </div>

        <!-- ITEM 6 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt2_6')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Bài 2.6* (SBT Trang 9 - Đáp án Trang 44 - 45) - 7 Cảm biến thông minh trên di động
            </span>
            <i id="icon_sbt2_6" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt2_6" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đáp án tác giả chuẩn & Chuyên sâu:</strong></p>
            <ol class="list-decimal list-inside space-y-1 text-slate-600">
              <li><strong>Màn hình cảm ứng:</strong> Cảm ứng điện dung nhận diện chạm, vuốt để điều khiển cửa sổ.</li>
              <li><strong>Cảm biến gia tốc:</strong> Xác định chuyển động trong không gian 3D, tự xoay màn hình ngang/dọc và đếm bước chân.</li>
              <li><strong>Con quay hồi chuyển:</strong> Đo sự thay đổi hướng quay, dùng chơi game đua xe nghiêng máy hoặc ứng dụng VR.</li>
              <li><strong>Cảm biến tiệm cận:</strong> Nhận biết tai người áp sát để tự tắt màn hình khi gọi điện, giúp tiết kiệm pin và tránh chạm nhầm má.</li>
              <li><strong>Cảm biến ánh sáng:</strong> Tự động điều chỉnh độ sáng màn hình theo môi trường xung quanh.</li>
              <li><strong>Cảm biến định vị GPS:</strong> Bắt tín hiệu vệ tinh xác định toạ độ 3D trên bản đồ số.</li>
              <li><strong>Cảm biến vân tay:</strong> Xác thực sinh trắc học mở khoá máy cực nhanh và an toàn.</li>
            </ol>
          </div>
        </div>

        <!-- ITEM 7 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt2_7')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Bài 2.7* (SBT Trang 9 - Đáp án Trang 45) - Bộ phím tắt hệ thống trên Windows
            </span>
            <i id="icon_sbt2_7" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt2_7" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đáp án tác giả chuẩn:</strong> Các tổ hợp phím tắt thao tác với tệp và thư mục:</p>
            <ul class="list-disc list-inside space-y-1 text-slate-600">
              <li><code>Ctrl + C</code>: Sao chép (Copy) các tệp/thư mục đang chọn.</li>
              <li><code>Ctrl + X</code>: Cắt (Cut) các tệp/thư mục đang chọn.</li>
              <li><code>Ctrl + V</code>: Dán (Paste) các tệp/thư mục đã copy hoặc cut vào thư mục hiện hành.</li>
              <li><code>Ctrl + Shift + N</code>: Phím tắt tạo nhanh một thư mục mới (New Folder).</li>
              <li><code>F2</code>: Đổi tên (Rename) nhanh đối tượng đang chọn.</li>
              <li><code>Delete</code>: Xoá tệp vào thùng rác Recycle Bin; <code>Shift + Delete</code>: Xoá vĩnh viễn tệp.</li>
              <li><code>Ctrl + Z</code>: Hoàn tác thao tác vừa làm; <code>Windows + E</code>: Mở nhanh File Explorer.</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

  </main>

  <!-- FOOTER -->
  <footer class="bg-slate-900 text-slate-400 py-8 border-t border-slate-800 mt-12">
    <div class="max-w-6xl mx-auto px-4 flex flex-col md:flex-row items-center justify-between gap-4 text-xs">
      <div class="flex items-center gap-2">
        <span class="font-bold text-white text-sm">VietTeach</span>
        <span>— Nền tảng Giáo án & Học liệu số Chuẩn GDPT 2018</span>
      </div>
      <div>
        <span>Tin học 11 (KNTT) • Bài 2: Thực hành sử dụng hệ điều hành</span>
      </div>
    </div>
  </footer>

  <!-- JAVASCRIPT LOGIC -->
  <script>
    // 1. Reading Progress Bar
    window.addEventListener('scroll', () => {
      const winScroll = document.documentElement.scrollTop || document.body.scrollTop;
      const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
      const scrolled = (winScroll / height) * 100;
      const bar = document.getElementById('readProgressBar');
      if (bar) bar.style.width = scrolled + '%';
    });

    // 2. Audio Narration (Web Speech API)
    let isNarrating = false;
    let speechUtterance = null;

    function toggleAudioNarration() {
      const btn = document.getElementById('audioNarrationBtn');
      const textSpan = document.getElementById('audioNarrationText');
      const icon = document.getElementById('audioNarrationIcon');

      if (!('speechSynthesis' in window)) {
        alert('Trình duyệt của bạn không hỗ trợ Web Speech API.');
        return;
      }

      if (isNarrating) {
        window.speechSynthesis.cancel();
        isNarrating = false;
        textSpan.innerText = 'Đọc bài giảng';
        icon.className = 'ph ph-speaker-high text-base';
        btn.classList.remove('bg-amber-100', 'text-amber-800', 'border-amber-300');
        btn.classList.add('bg-emerald-50', 'text-emerald-700', 'border-emerald-200');
      } else {
        const narrativeText = "Bài hai: Thực hành sử dụng hệ điều hành. Môn Tin học lớp mười một, bộ sách Kết nối tri thức với cuộc sống. Sau bài học này, các em sẽ sử dụng thành thạo các chức năng cơ bản của hệ điều hành máy tính cá nhân như giao diện đồ hoạ, quản lí tệp và thư mục bằng File Explorer; hiểu rõ cấu trúc đĩa từ gồm đường ghi, cung, liên cung; thực hiện kiểm tra lỗi đĩa và hợp mảnh chống phân mảnh dữ liệu; đồng thời khai thác hiệu quả các tiện ích danh bạ nhóm, đồng hồ bấm giờ thể thao và các cảm biến thông minh trên thiết bị di động. Chúc các em có một buổi thực hành thật hào hứng và hiệu quả!";
        speechUtterance = new SpeechSynthesisUtterance(narrativeText);
        speechUtterance.lang = 'vi-VN';
        speechUtterance.rate = 1.0;

        speechUtterance.onend = () => {
          isNarrating = false;
          textSpan.innerText = 'Đọc bài giảng';
          icon.className = 'ph ph-speaker-high text-base';
          btn.classList.remove('bg-amber-100', 'text-amber-800', 'border-amber-300');
          btn.classList.add('bg-emerald-50', 'text-emerald-700', 'border-emerald-200');
        };

        window.speechSynthesis.speak(speechUtterance);
        isNarrating = true;
        textSpan.innerText = 'Đang đọc... (Dừng)';
        icon.className = 'ph ph-speaker-slash text-base';
        btn.classList.remove('bg-emerald-50', 'text-emerald-700', 'border-emerald-200');
        btn.classList.add('bg-amber-100', 'text-amber-800', 'border-amber-300');
      }
    }

    // 3. Warm-up details
    function showWarmupFeature(idx) {
      const box = document.getElementById('warmupDetailBox');
      if (idx === 1) {
        box.innerHTML = `<strong>1. Màn hình chính (Desktop vs Home Screen):</strong><br>
        Trên máy tính cá nhân, màn hình Desktop là không gian làm việc bao quát; trên điện thoại, Home screen chứa các trang ứng dụng có thể vuốt qua lại. Cả hai đều cho phép người dùng tuỳ biến hình nền, sắp xếp icon và đặt các tiện ích con (Widget).`;
      } else if (idx === 2) {
        box.innerHTML = `<strong>2. Biểu tượng đối tượng (Icons):</strong><br>
        Cả hai hệ điều hành đều biểu diễn phần mềm, tệp tin và cài đặt thông qua các hình ảnh đồ hoạ trực quan (Icon) có nhãn tên bên dưới, giúp người dùng nhận biết ngay lập tức chức năng của ứng dụng.`;
      } else if (idx === 3) {
        box.innerHTML = `<strong>3. Thanh trạng thái (Status bar):</strong><br>
        Nằm ở cạnh màn hình (góc dưới phải trên Windows, đỉnh màn hình trên điện thoại), luôn liên tục cập nhật đồng hồ thời gian, thời lượng pin còn lại, cường độ sóng mạng Wi-Fi/4G và các thông báo quan trọng.`;
      } else {
        box.innerHTML = `<strong>4. Thanh truy cập nhanh (Taskbar vs Dock):</strong><br>
        Windows có thanh công việc Taskbar ở đáy màn hình; smartphone (iOS, Android) có thanh Dock cố định ở cuối trang chủ. Cả hai đều dùng để ghim các ứng dụng được người dùng mở thường xuyên nhất (trình duyệt, gọi điện, tin nhắn, File Explorer).`;
      }
    }

    // 4. Theory tab switcher
    function switchTheoryTab(idx) {
      for (let i = 1; i <= 4; i++) {
        const btn = document.getElementById('tabBtn' + i);
        const content = document.getElementById('tabContent' + i);
        if (i === idx) {
          btn.className = 'px-4 py-2 rounded-lg text-xs md:text-sm font-semibold transition tab-active';
          content.classList.remove('hidden');
        } else {
          btn.className = 'px-4 py-2 rounded-lg text-xs md:text-sm font-semibold text-slate-600 hover:bg-slate-100 transition';
          content.classList.add('hidden');
        }
      }
    }

    // 5. Defragment Simulator
    // 48 clusters: 0 = Free, 1 = File A (Red), 2 = File B (Blue), 3 = File C (Green)
    let diskClusters = [];

    function fragmentDisk() {
      // Scatter clusters
      diskClusters = [
        1, 0, 2, 1, 0, 3, 2, 0, 1, 3, 0, 2,
        0, 1, 3, 0, 2, 1, 0, 3, 2, 0, 1, 0,
        2, 0, 3, 1, 0, 2, 3, 0, 1, 0, 2, 3,
        0, 1, 0, 2, 0, 3, 0, 1, 2, 3, 0, 0
      ];
      renderClusters();
      document.getElementById('fragStatusBadge').className = 'px-2 py-0.5 rounded text-[11px] font-bold bg-amber-950 text-amber-400 border border-amber-500/30';
      document.getElementById('fragStatusBadge').innerText = 'Phân mảnh: 62%';
      document.getElementById('seekTimeVal').innerText = '14.8 ms (Rất chậm)';
      document.getElementById('headJumpsVal').innerText = '18 lần dịch chuyển';
      document.getElementById('fileContinuityVal').innerText = 'Bị xé nhỏ 12 đoạn rải rác';
    }

    function defragmentDisk() {
      // Sort contiguous
      // File A: 10 blocks, File B: 10 blocks, File C: 10 blocks, Free: 18 blocks
      diskClusters = [
        1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2,
        2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3,
        3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
      ];
      renderClusters();
      document.getElementById('fragStatusBadge').className = 'px-2 py-0.5 rounded text-[11px] font-bold bg-emerald-950 text-emerald-400 border border-emerald-500/30';
      document.getElementById('fragStatusBadge').innerText = 'Phân mảnh: 0% (Tối ưu)';
      document.getElementById('seekTimeVal').innerText = '2.4 ms (Cực nhanh)';
      document.getElementById('headJumpsVal').innerText = '0 lần nhảy track thừa';
      document.getElementById('fileContinuityVal').innerText = 'Liên tục 100% hoàn hảo';
    }

    function renderClusters() {
      const grid = document.getElementById('clusterGrid');
      grid.innerHTML = '';
      diskClusters.forEach((type, idx) => {
        let colorClass = 'bg-slate-700';
        if (type === 1) colorClass = 'bg-red-500';
        else if (type === 2) colorClass = 'bg-blue-500';
        else if (type === 3) colorClass = 'bg-emerald-500';

        grid.innerHTML += `<div class="h-6 rounded ${colorClass} transition-all duration-300 flex items-center justify-center text-[9px] font-mono text-white/80">${idx + 1}</div>`;
      });
    }
    fragmentDisk();

    // 6. Mobile Sensors Simulator
    let isProximityActive = false;
    function toggleProximity() {
      isProximityActive = !isProximityActive;
      const screen = document.getElementById('proxScreen');
      const btn = document.getElementById('proxBtn');
      if (isProximityActive) {
        screen.className = 'h-12 rounded-lg bg-slate-900 text-slate-500 flex items-center justify-center font-bold text-[11px] transition-all';
        screen.innerText = 'Màn hình TẮT (Tiết kiệm pin & Chống chạm)';
        btn.innerText = 'Bỏ tai ra xa';
      } else {
        screen.className = 'h-12 rounded-lg bg-emerald-600 text-white flex items-center justify-center font-bold text-[11px] transition-all';
        screen.innerText = 'Màn hình BẬT';
        btn.innerText = 'Áp tai vào điện thoại';
      }
    }

    function updateLightSensor(val) {
      const box = document.getElementById('screenBrightnessBox');
      box.innerText = `Độ sáng màn hình: ${val}%`;
      box.style.opacity = Math.max(0.3, val / 100);
    }

    let isLandscape = false;
    function rotateScreen() {
      isLandscape = !isLandscape;
      const box = document.getElementById('rotateScreenBox');
      if (isLandscape) {
        box.innerText = 'Chế độ Ngang (Landscape 16:9)';
        box.className = 'h-12 rounded-lg bg-blue-600 text-white flex items-center justify-center font-bold text-[11px]';
      } else {
        box.innerText = 'Chế độ Dọc (Portrait)';
        box.className = 'h-12 rounded-lg bg-blue-50 border border-blue-200 text-blue-800 flex items-center justify-center font-bold text-[11px]';
      }
    }

    function testBiometric() {
      const box = document.getElementById('bioResultBox');
      box.className = 'h-12 rounded-lg bg-amber-100 text-amber-900 flex items-center justify-center font-bold text-[11px]';
      box.innerText = 'Đang quét tia 3D / Đọc vân tay...';

      setTimeout(() => {
        box.className = 'h-12 rounded-lg bg-emerald-100 border border-emerald-300 text-emerald-800 flex items-center justify-center font-bold text-[11px]';
        box.innerText = '✓ Xác thực thành công: Đã mở khoá (0.24s)';
      }, 500);
    }

    // 7. Matching Quiz Logic
    let selectedLeft = null;
    let pairedMatches = {};
    const correctPairs = { 0: 0, 1: 1, 2: 2, 3: 3 };

    function handleMatchLeft(id) {
      if (pairedMatches[id] !== undefined) return;
      selectedLeft = id;
      for (let i = 0; i < 4; i++) {
        const el = document.getElementById('mLeft' + i);
        if (pairedMatches[i] !== undefined) {
          el.className = 'w-full p-2.5 rounded-lg border-2 match-paired text-left font-semibold';
        } else if (i === id) {
          el.className = 'w-full p-2.5 rounded-lg border-2 match-selected text-left font-semibold';
        } else {
          el.className = 'w-full p-2.5 rounded-lg border-2 border-slate-200 bg-white text-left font-semibold hover:border-emerald-500 transition';
        }
      }
      document.getElementById('matchNotice').innerText = 'Hãy chọn nhiệm vụ tương ứng ở cột phải...';
    }

    function handleMatchRight(id) {
      if (selectedLeft === null) return;
      if (Object.values(pairedMatches).includes(id)) return;

      if (correctPairs[selectedLeft] === id) {
        pairedMatches[selectedLeft] = id;
        document.getElementById('mLeft' + selectedLeft).className = 'w-full p-2.5 rounded-lg border-2 match-paired text-left font-semibold';
        document.getElementById('mRight' + id).className = 'w-full p-2.5 rounded-lg border-2 match-paired text-left';
        document.getElementById('matchNotice').innerText = 'Chính xác! Cặp ghép hoàn toàn đúng.';
        selectedLeft = null;
      } else {
        document.getElementById('matchNotice').innerText = 'Chưa đúng, vui lòng thử ghép lại!';
      }
    }

    // 8. Collapsible Toggles
    function toggleSbtAnswer(id) {
      const content = document.getElementById('ans_' + id);
      const icon = document.getElementById('icon_' + id);
      if (content.classList.contains('hidden')) {
        content.classList.remove('hidden');
        icon.classList.add('rotate-180');
      } else {
        content.classList.add('hidden');
        icon.classList.remove('rotate-180');
      }
    }

    // 9. Full Quiz Grading
    function gradeAllQuizzes() {
      let score = 0;
      let review = [];

      // Part 1: Multiple Choice (4 questions = 4 points)
      const mcAnswers = { mc1: 'B', mc2: 'B', mc3: 'B', mc4: 'B' };
      for (let key in mcAnswers) {
        const rad = document.querySelector(`input[name="${key}"]:checked`);
        if (rad && rad.value === mcAnswers[key]) {
          score += 1.0;
        } else {
          review.push(`Phần 1 - ${key.toUpperCase()}: Đáp án đúng là ${mcAnswers[key]}`);
        }
      }

      // Part 2: True/False (2 questions, BGDDT grading formula)
      const tf1 = { tf1_a: 'T', tf1_b: 'T', tf1_c: 'F', tf1_d: 'T' };
      let tf1Correct = 0;
      for (let key in tf1) {
        const rad = document.querySelector(`input[name="${key}"]:checked`);
        if (rad && rad.value === tf1[key]) tf1Correct++;
      }
      if (tf1Correct === 1) score += 0.1;
      else if (tf1Correct === 2) score += 0.25;
      else if (tf1Correct === 3) score += 0.5;
      else if (tf1Correct === 4) score += 1.0;

      const tf2 = { tf2_a: 'T', tf2_b: 'T', tf2_c: 'F', tf2_d: 'T' };
      let tf2Correct = 0;
      for (let key in tf2) {
        const rad = document.querySelector(`input[name="${key}"]:checked`);
        if (rad && rad.value === tf2[key]) tf2Correct++;
      }
      if (tf2Correct === 1) score += 0.1;
      else if (tf2Correct === 2) score += 0.25;
      else if (tf2Correct === 3) score += 0.5;
      else if (tf2Correct === 4) score += 1.0;

      // Part 3: Matching (4 pairs = 2.0 points)
      let matchCount = Object.keys(pairedMatches).length;
      score += (matchCount * 0.5);

      // Part 3: Blanks (3 blanks = 2.0 points)
      const b1 = document.getElementById('blank1');
      const b2 = document.getElementById('blank2');
      const b3 = document.getElementById('blank3');

      let b1Val = b1.value.trim().toLowerCase();
      let b2Val = b2.value.trim().toLowerCase();
      let b3Val = b3.value.trim().toLowerCase();

      if (b1Val === '512') {
        b1.className = 'blank-input blank-correct';
        score += 0.65;
      } else {
        b1.className = 'blank-input blank-wrong';
      }

      if (b2Val === 'tắt' || b2Val === 'lối tắt' || b2Val === 'shortcut') {
        b2.className = 'blank-input blank-correct';
        score += 0.65;
      } else {
        b2.className = 'blank-input blank-wrong';
      }

      if (b3Val === 'f2') {
        b3.className = 'blank-input blank-correct';
        score += 0.7;
      } else {
        b3.className = 'blank-input blank-wrong';
      }

      const scoreBox = document.getElementById('quizScoreBox');
      scoreBox.classList.remove('hidden');
      score = Math.min(10, Math.round(score * 10) / 10);

      let msg = '';
      if (score >= 8.5) msg = 'Xuất sắc! Em đã nắm rất vững kĩ năng thực hành hệ điều hành.';
      else if (score >= 6.5) msg = 'Khá tốt! Em hãy xem lại các câu chưa đạt để hoàn thiện hơn.';
      else msg = 'Em cần đọc kĩ lại bài giảng và xem hướng dẫn giải chi tiết ở Mục 8 bên dưới.';

      scoreBox.innerHTML = `
        <div class="flex items-center gap-3">
          <div class="text-2xl font-extrabold ${score >= 8.0 ? 'text-emerald-700' : 'text-amber-700'}">${score.toFixed(1)} / 10 Điểm</div>
          <div class="text-xs text-slate-600">${msg}</div>
        </div>
      `;
      scoreBox.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }
  </script>
</body>
</html>
'''

    with open(out_file, 'w', encoding='utf-8') as f:
        f.write(html_content)

    print(f"[OK] Đã tạo thành công Web tương tác HTML tại: {out_file}")

if __name__ == "__main__":
    generate_lop11_bai02_html()
