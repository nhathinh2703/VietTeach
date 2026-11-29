# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 1: Hệ điều hành (Tin học 11 KNTT)
Bao gồm đầy đủ 8 mục sư phạm theo quy chuẩn VietTeach:
1. Yêu cầu cần đạt chuẩn GDPT 2018
2. Khởi động tương tác (Tình huống máy tính thức giấc và nạp HĐH)
3. Khám phá kiến thức cốt lõi (Tabs trực quan & Bảng so sánh CLI vs GUI, PC vs Di động)
4. Sandbox tương tác: Mô phỏng Kiến trúc 3 tầng (Phần cứng - HĐH - Ứng dụng) & Trình giả lập CLI DOS vs GUI Windows
5. Hoạt động luyện tập (SGK Trang 9)
6. Vận dụng thực tế (Smart TV OS & Lịch sử UNIX -> LINUX)
7. Đánh giá kiểm tra 3 định dạng trắc nghiệm (Chuẩn GDPT 2018) có chấm điểm tức thì
8. Hướng dẫn giải chi tiết toàn bộ bài tập Sách Bài Tập (SBT 1.1 đến 1.8) có nút toggle ẩn/hiện đáp án
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

def generate_lop11_bai01_html():
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-11")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "bai-01-he-dieu-hanh.html")

    html_content = '''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Môn Tin học 11 - Bài 1: Hệ điều hành | VietTeach</title>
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
        <a href="../../index.html" class="flex items-center gap-1.5 text-xs font-semibold text-slate-600 hover:text-emerald-700 transition">
          <i class="ph-bold ph-arrow-left text-sm"></i>
          <span>Danh mục bài học</span>
        </a>
        <span class="text-slate-300">|</span>
        <span class="text-xs font-medium text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">
          Tin học 11 • Chủ đề 1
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
  <section class="bg-gradient-to-br from-emerald-950 via-teal-900 to-slate-900 text-white py-10 px-4 shadow-inner">
    <div class="max-w-5xl mx-auto space-y-4">
      <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/20 border border-emerald-400/30 text-emerald-300 text-xs font-medium">
        <i class="ph-bold ph-cpu"></i>
        <span>Chương trình GDPT 2018 • Định hướng Tin học ứng dụng (KNTT)</span>
      </div>
      <h1 class="text-2xl md:text-4xl font-extrabold tracking-tight">
        Bài 1: Hệ Điều Hành
      </h1>
      <p class="text-emerald-100/90 text-sm md:text-base max-w-3xl leading-relaxed">
        Khám phá lịch sử phát triển kì diệu của hệ điều hành máy tính cá nhân, sự đột phá từ giao diện dòng lệnh sang đồ hoạ, đặc thù hệ điều hành thiết bị di động và mối quan hệ phân tầng cốt lõi giữa phần cứng, hệ điều hành và phần mềm ứng dụng.
      </p>
      <div class="flex flex-wrap items-center gap-3 pt-2 text-xs text-emerald-200">
        <span class="flex items-center gap-1"><i class="ph-bold ph-clock"></i> Thời lượng: 2 tiết (90 phút)</span>
        <span class="flex items-center gap-1"><i class="ph-bold ph-book-open"></i> SGK Tin học 11: Trang 5 – 9</span>
        <span class="flex items-center gap-1"><i class="ph-bold ph-terminal-window"></i> Mô phỏng Kiến trúc 3 tầng & Trình giả lập CLI / GUI</span>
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
        <i class="ph-bold ph-cpu"></i> 4. Phòng thực hành ảo OS
      </a>
      <a href="#sec-luyentap" class="px-3 py-1.5 rounded-lg text-slate-700 hover:bg-slate-100 transition">5. Luyện tập SGK</a>
      <a href="#sec-vandung" class="px-3 py-1.5 rounded-lg text-slate-700 hover:bg-slate-100 transition">6. Vận dụng thực tế</a>
      <a href="#sec-danhgia" class="px-3 py-1.5 rounded-lg text-slate-700 hover:bg-slate-100 transition">7. Đánh giá 3 dạng</a>
      <a href="#sec-sbt" class="px-3 py-1.5 rounded-lg text-emerald-800 font-bold bg-emerald-50 hover:bg-emerald-100 transition flex items-center gap-1">
        <i class="ph-bold ph-check-circle"></i> 8. Giải bài tập SBT 1.1 - 1.8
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
          <p class="text-xs text-slate-500">Chuẩn chương trình Giáo dục phổ thông 2018 - Môn Tin học 11</p>
        </div>
      </div>
      <div class="grid md:grid-cols-3 gap-4 text-xs">
        <div class="p-4 rounded-xl bg-emerald-50/70 border border-emerald-200/60 space-y-2">
          <span class="font-bold text-emerald-900 text-sm flex items-center gap-1.5">
            <i class="ph-bold ph-check-circle"></i> Về kiến thức
          </span>
          <ul class="space-y-1.5 text-slate-700 list-disc list-inside">
            <li>Trình bày được sơ lược lịch sử phát triển của các hệ điều hành PC thông dụng (từ CLI sang GUI, Plug & Play, Windows, Linux).</li>
            <li>Chỉ ra được các đặc điểm cơ bản và đặc thù của hệ điều hành dành cho thiết bị di động (cảm ứng, cảm biến, mạng không dây, tiết kiệm pin).</li>
            <li>Trình bày khái quát mối quan hệ giữa ba thành phần: phần cứng, hệ điều hành và phần mềm ứng dụng.</li>
          </ul>
        </div>
        <div class="p-4 rounded-xl bg-teal-50/70 border border-teal-200/60 space-y-2">
          <span class="font-bold text-teal-900 text-sm flex items-center gap-1.5">
            <i class="ph-bold ph-wrench"></i> Về năng lực
          </span>
          <ul class="space-y-1.5 text-slate-700 list-disc list-inside">
            <li><strong>NLa:</strong> Hiểu rõ cơ chế quản lí tài nguyên và tương tác hiệu quả với máy tính thông qua môi trường hệ điều hành.</li>
            <li><strong>NLc:</strong> Phân tích được lí do thiết bị đa năng cần có HĐH trong khi thiết bị chuyên dụng đơn giản chỉ cần vi điều khiển nhúng ROM.</li>
            <li><strong>NLd:</strong> Tự học, nghiên cứu các tính năng hiện đại như đa nhiệm (multi-tasking), bộ nhớ ảo (virtual memory).</li>
          </ul>
        </div>
        <div class="p-4 rounded-xl bg-amber-50/70 border border-amber-200/60 space-y-2">
          <span class="font-bold text-amber-900 text-sm flex items-center gap-1.5">
            <i class="ph-bold ph-heart"></i> Về phẩm chất
          </span>
          <ul class="space-y-1.5 text-slate-700 list-disc list-inside">
            <li><strong>Chăm chỉ:</strong> Tích cực tìm hiểu lịch sử công nghệ và chủ động khai thác các công cụ quản trị hệ thống.</li>
            <li><strong>Trách nhiệm:</strong> Tôn trọng bản quyền hệ điều hành thương mại và ủng hộ ứng dụng các giải pháp mã nguồn mở an toàn.</li>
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
          <h2 class="text-lg font-bold text-slate-900">2. Hoạt động khởi động: Bí mật khoảnh khắc máy tính thức giấc</h2>
          <p class="text-xs text-slate-500">Tình huống dẫn dắt mở đầu bài học (SGK Trang 5)</p>
        </div>
      </div>

      <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
        <p class="text-slate-700 leading-relaxed">
          Khi chưa có hệ điều hành, con người phải can thiệp trực tiếp vào từng bước hoạt động vật lí của máy tính (nạp chương trình qua băng đục lỗ, chỉnh công tắc điện tử). Sự ra đời của hệ điều hành đã giải phóng con người, giúp tăng hiệu quả khai thác máy tính lên hàng triệu lần.
        </p>
        <p class="text-slate-700 leading-relaxed font-medium text-emerald-950">
          ❓ Câu hỏi suy ngẫm: Khi vừa bấm nút nguồn (Power), máy tính mất vài chục giây khởi động trước khi vào màn hình Desktop. Trong thời gian chờ đó, máy tính đang làm gì? Và nếu không có hệ điều hành, chiếc máy tính có thể chạy được Word hay trình duyệt web không?
        </p>
      </div>

      <div class="p-4 bg-emerald-50 rounded-xl border border-emerald-200 text-xs">
        <p class="font-bold text-emerald-950 mb-2">Thử thách trắc nghiệm khởi động:</p>
        <div class="grid md:grid-cols-2 gap-2">
          <button onclick="checkWarmupAnswer(false)" class="warmup-btn text-left p-3 rounded-lg bg-white border border-slate-200 hover:border-emerald-500 transition">
            A. Máy tính vẫn chạy được Word và Chrome bình thường vì chúng là phần mềm độc lập hoàn toàn với phần cứng.
          </button>
          <button onclick="checkWarmupAnswer(true)" class="warmup-btn text-left p-3 rounded-lg bg-white border border-slate-200 hover:border-emerald-500 transition">
            B. Máy tính thực hiện kiểm tra phần cứng (POST) rồi nạp hệ điều hành từ ổ đĩa vào RAM. Nếu không có hệ điều hành, máy tính không thể chạy bất kì ứng dụng nào.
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
          <h2 class="text-lg font-bold text-slate-900">3. Khám phá kiến thức cốt lõi (SGK Trang 5 – 9)</h2>
          <p class="text-xs text-slate-500">3 nội dung bài học trọng tâm chuẩn chương trình GDPT 2018</p>
        </div>
      </div>

      <!-- TAB BUTTONS -->
      <div class="flex flex-wrap gap-2 border-b border-slate-200 pb-3 text-xs font-semibold">
        <button onclick="switchTab('tab-muc1', this)" class="tab-btn tab-active px-4 py-2 rounded-xl border border-teal-600 bg-teal-700 text-white transition">
          1. Lịch sử HĐH PC & 5 Nhóm Chức Năng
        </button>
        <button onclick="switchTab('tab-muc2', this)" class="tab-btn px-4 py-2 rounded-xl border border-slate-200 bg-slate-100 text-slate-700 hover:bg-slate-200 transition">
          2. Hệ điều hành thiết bị di động
        </button>
        <button onclick="switchTab('tab-muc3', this)" class="tab-btn px-4 py-2 rounded-xl border border-slate-200 bg-slate-100 text-slate-700 hover:bg-slate-200 transition">
          3. Mối quan hệ Phần cứng - HĐH - Ứng dụng
        </button>
      </div>

      <!-- TAB 1: LỊCH SỬ HĐH PC -->
      <div id="tab-muc1" class="tab-content space-y-5 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-900 text-sm flex items-center gap-2">
            <i class="ph-bold ph-cpu text-teal-600"></i>
            Hoạt động 1: 5 Nhóm chức năng chính của Hệ điều hành
          </h3>
          <div class="grid sm:grid-cols-2 md:grid-cols-3 gap-3 pt-2">
            <div class="p-3 bg-white rounded-lg border border-slate-200 shadow-sm space-y-1">
              <span class="font-bold text-teal-800 flex items-center gap-1"><i class="ph-bold ph-hard-drives"></i> 1. Quản lí thiết bị</span>
              <p class="text-slate-600 text-[11px]">Điều phối, kiểm soát CPU, RAM, ổ đĩa, bàn phím, chuột, máy in, màn hình và card đồ hoạ.</p>
            </div>
            <div class="p-3 bg-white rounded-lg border border-slate-200 shadow-sm space-y-1">
              <span class="font-bold text-teal-800 flex items-center gap-1"><i class="ph-bold ph-folder"></i> 2. Quản lí lưu trữ</span>
              <p class="text-slate-600 text-[11px]">Tổ chức và quản lí dữ liệu dưới dạng cấu trúc cây thư mục và tệp tin trên bộ nhớ ngoài an toàn.</p>
            </div>
            <div class="p-3 bg-white rounded-lg border border-slate-200 shadow-sm space-y-1">
              <span class="font-bold text-teal-800 flex items-center gap-1"><i class="ph-bold ph-brackets-curly"></i> 3. Điều phối tài nguyên</span>
              <p class="text-slate-600 text-[11px]">Cung cấp môi trường chạy ứng dụng, phân chia thời gian xử lí của CPU và ngăn chặn xung đột tiến trình.</p>
            </div>
            <div class="p-3 bg-white rounded-lg border border-slate-200 shadow-sm space-y-1">
              <span class="font-bold text-teal-800 flex items-center gap-1"><i class="ph-bold ph-user-circle"></i> 4. Môi trường giao tiếp</span>
              <p class="text-slate-600 text-[11px]">Tạo cầu nối trực quan giữa người dùng với máy tính qua màn hình đồ hoạ, con trỏ chuột, bàn phím.</p>
            </div>
            <div class="p-3 bg-white rounded-lg border border-slate-200 shadow-sm space-y-1 sm:col-span-2 md:col-span-1">
              <span class="font-bold text-teal-800 flex items-center gap-1"><i class="ph-bold ph-gear"></i> 5. Tiện ích hệ thống</span>
              <p class="text-slate-600 text-[11px]">Cung cấp các công cụ tối ưu đĩa, chống phân mảnh, kiểm tra mạng, thiết lập an toàn và bảo mật.</p>
            </div>
          </div>
        </div>

        <!-- BẢNG SO SÁNH CLI VS GUI -->
        <div class="space-y-3">
          <h4 class="font-bold text-slate-900 text-sm flex items-center gap-2">
            <i class="ph-bold ph-arrows-left-right text-teal-600"></i>
            Bước tiến lịch sử: So sánh Giao diện Dòng lệnh (CLI) và Giao diện Đồ hoạ (GUI)
          </h4>
          <div class="overflow-x-auto rounded-xl border border-slate-200">
            <table class="w-full text-left text-xs">
              <thead class="bg-teal-900 text-white">
                <tr>
                  <th class="p-3">Đặc tính so sánh</th>
                  <th class="p-3">Giao diện dòng lệnh (CLI - Command Line)</th>
                  <th class="p-3">Giao diện đồ hoạ (GUI - Graphical UI)</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-200 bg-white">
                <tr>
                  <td class="p-3 font-semibold text-slate-900">Đại diện tiêu biểu</td>
                  <td class="p-3 text-slate-700">MS-DOS (Microsoft), UNIX Shell.</td>
                  <td class="p-3 text-emerald-800 font-medium">Windows (95, XP, 10, 11), macOS, Ubuntu Desktop.</td>
                </tr>
                <tr class="bg-slate-50/50">
                  <td class="p-3 font-semibold text-slate-900">Phương thức tương tác</td>
                  <td class="p-3 text-slate-700">Gõ chính xác cú pháp câu lệnh qua bàn phím (ví dụ: <code>dir</code>, <code>erase C:\dulieu\danhsach.txt</code>).</td>
                  <td class="p-3 text-slate-700">Thao tác chuột, chạm cảm ứng trên Cửa sổ (Window), Biểu tượng (Icon), Menu, Kéo thả trực quan.</td>
                </tr>
                <tr>
                  <td class="p-3 font-semibold text-slate-900">Tính thân thiện</td>
                  <td class="p-3 text-rose-700 font-medium">Thấp: đòi hỏi người dùng phải ghi nhớ cú pháp chính xác, khó tiếp cận người dùng phổ thông.</td>
                  <td class="p-3 text-emerald-800 font-bold">Rất cao: trực quan, dễ nhớ, dễ dùng, hỗ trợ nhận dạng giọng nói tự nhiên.</td>
                </tr>
                <tr class="bg-slate-50/50">
                  <td class="p-3 font-semibold text-slate-900">Khả năng đa nhiệm</td>
                  <td class="p-3 text-slate-700">Đơn nhiệm: mỗi thời điểm chỉ thực hiện một tác vụ duy nhất trên màn hình đơn sắc.</td>
                  <td class="p-3 text-slate-700">Đa nhiệm mạnh mẽ: mở và theo dõi nhiều cửa sổ ứng dụng đồng thời cùng lúc.</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-teal-50 border border-teal-200 text-xs text-teal-950 space-y-1.5">
          <p class="font-bold flex items-center gap-1.5 text-teal-900">
            <i class="ph-bold ph-plug"></i> Cơ chế Plug and Play ("Cắm và chạy"):
          </p>
          <p>
            Trước đây, việc kết nối thêm một thiết bị ngoại vi đòi hỏi phải cài đĩa driver và cấu hình cổng phức tạp. Cơ chế <strong>Plug and Play</strong> giúp hệ điều hành tự động phát hiện, nhận dạng thiết bị ngay khi cắm vào máy tính và tự động kích hoạt chương trình điều khiển tương ứng mà người dùng không cần thao tác kĩ thuật.
          </p>
        </div>
      </div>

      <!-- TAB 2: HĐH THIẾT BỊ DI ĐỘNG -->
      <div id="tab-muc2" class="tab-content hidden space-y-5 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-900 text-sm flex items-center gap-2">
            <i class="ph-bold ph-device-mobile text-teal-600"></i>
            Hoạt động 2: Đặc thù của Hệ điều hành thiết bị di động
          </h3>
          <p class="text-slate-700 leading-relaxed">
            Điện thoại thông minh (smartphone) và máy tính bảng (tablet) thực chất là các máy tính cá nhân thu nhỏ. Do tính chất di động cầm tay, hệ điều hành di động được tối ưu chuyên biệt theo 4 đặc trưng lớn:
          </p>
          <div class="grid sm:grid-cols-2 gap-3 pt-1">
            <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-1">
              <span class="font-bold text-emerald-800 flex items-center gap-1"><i class="ph-bold ph-hand-tap"></i> 1. Giao diện cảm ứng đa điểm</span>
              <p class="text-slate-600 text-xs">Màn hình cảm ứng trực quan, bàn phím ảo, nhận diện cử chỉ ngón tay (chạm, vuốt, véo phóng to/thu nhỏ) và nhận diện khuôn mặt 3D.</p>
            </div>
            <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-1">
              <span class="font-bold text-emerald-800 flex items-center gap-1"><i class="ph-bold ph-battery-charging"></i> 2. Quản lí tiết kiệm pin</span>
              <p class="text-slate-600 text-xs">Tối ưu hoá nghiêm ngặt điện năng tiêu thụ, tự động ngủ đông ứng dụng nền để kéo dài thời gian sử dụng pin suốt cả ngày.</p>
            </div>
            <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-1">
              <span class="font-bold text-emerald-800 flex items-center gap-1"><i class="ph-bold ph-wifi-high"></i> 3. Kết nối không dây thường trực</span>
              <p class="text-slate-600 text-xs">Liên tục duy trì kết nối mạng di động 4G, 5G, Wi-Fi, định vị vệ tinh GPS, sóng Bluetooth và giao tiếp trường gần NFC.</p>
            </div>
            <div class="p-3 bg-white rounded-lg border border-slate-200 space-y-1">
              <span class="font-bold text-emerald-800 flex items-center gap-1"><i class="ph-bold ph-camera"></i> 4. Tích hợp đa dạng cảm biến</span>
              <p class="text-slate-600 text-xs">Cảm biến gia tốc (tự xoay màn hình), con quay hồi chuyển, la bàn số, cảm biến tiệm cận và máy ảnh chất lượng cao tích hợp AI.</p>
            </div>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <h4 class="font-bold text-slate-900 text-xs md:text-sm flex items-center gap-2">
            <i class="ph-bold ph-trophy text-amber-500"></i> Hai hệ điều hành di động thống trị thế giới:
          </h4>
          <div class="grid md:grid-cols-2 gap-3 text-xs">
            <div class="p-3 bg-white rounded-lg border border-emerald-200">
              <p class="font-bold text-emerald-900 mb-1">🤖 Google Android</p>
              <p class="text-slate-600">Phát triển dựa trên nhân Linux; là hệ điều hành mã nguồn mở phổ biến nhất hành tinh, cho phép các nhà sản xuất thiết bị (Samsung, Xiaomi, Oppo...) tuỳ biến giao diện linh hoạt.</p>
            </div>
            <div class="p-3 bg-white rounded-lg border border-slate-300">
              <p class="font-bold text-slate-900 mb-1">🍎 Apple iOS</p>
              <p class="text-slate-600">Hệ điều hành độc quyền của Apple dành riêng cho iPhone; kiểm soát chặt chẽ phần cứng - phần mềm, mang lại độ mượt mà cao, bảo mật vượt trội và hệ sinh thái khép kín tiện lợi.</p>
            </div>
          </div>
        </div>
      </div>

      <!-- TAB 3: QUAN HỆ PHẦN CỨNG - HĐH - ỨNG DỤNG -->
      <div id="tab-muc3" class="tab-content hidden space-y-5 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-900 text-sm flex items-center gap-2">
            <i class="ph-bold ph-tree-structure text-teal-600"></i>
            Hoạt động 3: Sơ đồ phân tầng hệ thống (Hình 1.4 SGK Trang 9)
          </h3>
          <p class="text-slate-700 leading-relaxed">
            Hệ điều hành đóng vai trò là <strong>môi trường trung gian</strong> đứng giữa phần mềm ứng dụng và phần cứng máy tính:
          </p>
          <div class="p-4 bg-white rounded-xl border border-slate-200 shadow-sm max-w-md mx-auto space-y-2 text-center text-xs">
            <div class="p-2.5 rounded-lg bg-indigo-50 border border-indigo-200 font-bold text-indigo-900 flex items-center justify-center gap-1.5">
              <i class="ph-bold ph-user"></i> Người dùng (User)
            </div>
            <div class="text-slate-400 font-bold">⬇ ⬆ (Tương tác trực tiếp)</div>
            <div class="p-2.5 rounded-lg bg-teal-50 border border-teal-200 font-bold text-teal-900 flex items-center justify-center gap-1.5">
              <i class="ph-bold ph-app-window"></i> Phần mềm ứng dụng (Word, Excel, Chrome, Games...)
            </div>
            <div class="text-slate-400 font-bold">⬇ ⬆ (Gọi dịch vụ System Calls)</div>
            <div class="p-2.5 rounded-lg bg-emerald-600 text-white font-bold shadow flex items-center justify-center gap-1.5">
              <i class="ph-bold ph-cpu"></i> HỆ ĐIỀU HÀNH (Windows, Linux, macOS, Android)
            </div>
            <div class="text-slate-400 font-bold">⬇ ⬆ (Điều khiển trực tiếp tài nguyên vật lí)</div>
            <div class="p-2.5 rounded-lg bg-slate-800 text-white font-bold flex items-center justify-center gap-1.5">
              <i class="ph-bold ph-motherboard"></i> Phần cứng máy tính (CPU, RAM, Ổ đĩa, Bàn phím, Màn hình)
            </div>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-amber-50 border border-amber-200 text-xs text-amber-950 space-y-1.5">
          <p class="font-bold text-amber-900">Vì sao lò vi sóng không cần HĐH nhưng máy tính thì bắt buộc?</p>
          <p>
            • <strong>Thiết bị chuyên dụng</strong> (lò vi sóng, nồi cơm điện): Chỉ làm một nhiệm vụ cố định, chương trình được nạp sẵn vào vi mạch nhớ ROM, bật lên là chạy thẳng trên mạch phần cứng.<br>
            • <strong>Thiết bị đa năng</strong> (máy tính, smartphone): Người dùng liên tục nạp, cài đặt và chạy đồng thời nhiều chương trình khác nhau. Cần có hệ điều hành đứng ra phân phối CPU, cấp phát RAM và ngăn không cho các ứng dụng tranh chấp tài nguyên gây sập máy.
          </p>
        </div>
      </div>
    </section>

    <!-- 4. PHÒNG THỰC HÀNH ẢO OS -->
    <section id="sec-sandbox" class="study-card bg-white border border-teal-200 rounded-2xl p-6 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-teal-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-teal-100 text-teal-800 flex items-center justify-center text-xl">
            <i class="ph-bold ph-terminal-window"></i>
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">4. Phòng thực hành ảo: Mô phỏng Kiến trúc 3 tầng & Trình giả lập CLI / GUI</h2>
            <p class="text-xs text-slate-500">Khám phá cách thức HĐH điều phối phần cứng và trải nghiệm giao diện DOS xưa</p>
          </div>
        </div>
        <span class="px-2.5 py-1 rounded-full bg-teal-50 text-teal-700 text-xs font-bold border border-teal-200">
          Sandbox Tương tác
        </span>
      </div>

      <!-- SIMULATOR 1: ARCHITECTURE INTERACTION -->
      <div class="p-5 rounded-xl bg-slate-900 text-white space-y-4 text-xs md:text-sm">
        <div class="flex items-center justify-between">
          <span class="font-bold text-teal-400 flex items-center gap-2">
            <i class="ph-bold ph-play-circle text-base"></i>
            Thử nghiệm 1: Kích hoạt ứng dụng & Quan sát luồng điều phối của Hệ điều hành
          </span>
          <span id="osSimStatus" class="text-xs text-slate-400">Trạng thái: Máy tính sẵn sàng</span>
        </div>

        <div class="grid grid-cols-2 sm:grid-cols-4 gap-2">
          <button onclick="simulateAppAction('word')" class="p-2.5 rounded-lg bg-blue-600/80 hover:bg-blue-600 text-white font-medium transition text-center">
            📝 Mở MS Word
          </button>
          <button onclick="simulateAppAction('music')" class="p-2.5 rounded-lg bg-purple-600/80 hover:bg-purple-600 text-white font-medium transition text-center">
            🎵 Nghe nhạc MP3
          </button>
          <button onclick="simulateAppAction('save')" class="p-2.5 rounded-lg bg-emerald-600/80 hover:bg-emerald-600 text-white font-medium transition text-center">
            💾 Lưu tệp vào ổ đĩa
          </button>
          <button onclick="simulateAppAction('reset')" class="p-2.5 rounded-lg bg-slate-700 hover:bg-slate-600 text-white font-medium transition text-center">
            🔄 Đặt lại hệ thống
          </button>
        </div>

        <!-- SIMULATOR FLOW BOX -->
        <div id="simLog" class="p-4 rounded-lg bg-slate-950 border border-slate-800 font-mono text-xs text-emerald-400 space-y-1 min-h-[90px]">
          <p class="text-slate-500">> Nhấn một nút bên trên để theo dõi cách HĐH phân bổ CPU, RAM và thiết bị ngoại vi...</p>
        </div>
      </div>

      <!-- SIMULATOR 2: CLI DOS VS GUI -->
      <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
        <h3 class="font-bold text-slate-900 flex items-center gap-2">
          <i class="ph-bold ph-terminal text-teal-700"></i>
          Thử nghiệm 2: Trải nghiệm Giao diện dòng lệnh DOS (CLI) so với Giao diện đồ họa (GUI)
        </h3>
        <p class="text-slate-600 text-xs">
          Hãy gõ một trong các lệnh sau vào ô Terminal bên dưới: <code>dir</code> (xem danh sách tệp), <code>mkdir tailieu</code> (tạo thư mục), <code>erase danhsach.txt</code> (xoá tệp tin):
        </p>

        <div class="bg-black text-green-400 p-4 rounded-xl font-mono text-xs space-y-2 border border-slate-800 shadow-inner">
          <div id="dosOutput" class="space-y-1">
            <p>Microsoft(R) MS-DOS(R) Version 6.22</p>
            <p>(C)Copyright Microsoft Corp 1981-1994.</p>
            <p>C:\DULIEU></p>
          </div>
          <div class="flex items-center gap-2 pt-1 border-t border-slate-800">
            <span class="text-green-500 font-bold">C:\DULIEU></span>
            <input type="text" id="dosInput" placeholder="Gõ dir rồi nhấn Enter..." class="bg-transparent text-green-300 outline-none flex-1 font-mono text-xs" onkeydown="handleDosCommand(event)">
            <button onclick="runDosCommand()" class="px-2 py-0.5 bg-green-900/60 hover:bg-green-800 text-green-300 rounded text-[11px]">
              Chạy lệnh
            </button>
          </div>
        </div>
      </div>
    </section>

    <!-- 5. LUYỆN TẬP SGK -->
    <section id="sec-luyentap" class="study-card bg-white border border-slate-200 rounded-2xl p-6 shadow-sm space-y-5">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-800 flex items-center justify-center text-xl">
          <i class="ph-bold ph-pencil-simple-line"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">5. Hoạt động luyện tập (SGK Trang 9)</h2>
          <p class="text-xs text-slate-500">Củng cố hiểu biết về tính thân thiện và môi trường giao tiếp của hệ điều hành</p>
        </div>
      </div>

      <div class="grid md:grid-cols-2 gap-4 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <span class="font-bold text-teal-900 text-xs flex items-center gap-1.5">
            <i class="ph-bold ph-question"></i> Câu 1: Em hiểu thế nào về tính thân thiện của hệ điều hành?
          </span>
          <p class="text-slate-600 text-xs leading-relaxed">
            <strong>Gợi ý trả lời:</strong> Tính thân thiện thể hiện ở việc hệ thống dễ hiểu, dễ dùng đối với người dùng phổ thông: giao diện đồ hoạ (GUI) trực quan với các biểu tượng gợi nhớ, hỗ trợ thao tác chuột và cảm ứng thay cho việc nhớ lệnh, thông báo lỗi bằng ngôn ngữ tự nhiên rõ ràng, tự động nhận diện thiết bị Plug & Play và hỗ trợ giao tiếp bằng giọng nói.
          </p>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <span class="font-bold text-teal-900 text-xs flex items-center gap-1.5">
            <i class="ph-bold ph-question"></i> Câu 2: Môi trường giao tiếp trên hệ điều hành Windows thể hiện ra sao?
          </span>
          <p class="text-slate-600 text-xs leading-relaxed">
            <strong>Gợi ý trả lời:</strong> Trên Windows, môi trường giao tiếp thể hiện trực quan qua: Bàn làm việc (Desktop), thanh tác vụ (Taskbar), bảng chọn Start, công cụ quản lí tệp File Explorer, bảng điều khiển Settings, các cửa sổ có thể co giãn di chuyển và hệ thống thông báo trạng thái tức thời.
          </p>
        </div>
      </div>
    </section>

    <!-- 6. VẬN DỤNG THỰC TẾ -->
    <section id="sec-vandung" class="study-card bg-white border border-slate-200 rounded-2xl p-6 shadow-sm space-y-5">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-amber-100 text-amber-800 flex items-center justify-center text-xl">
          <i class="ph-bold ph-rocket-launch"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">6. Hoạt động vận dụng thực tế (SGK Trang 9)</h2>
          <p class="text-xs text-slate-500">Khảo sát hệ điều hành Smart TV gia đình và nguồn gốc lịch sử UNIX -> LINUX</p>
        </div>
      </div>

      <div class="grid md:grid-cols-2 gap-4 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <span class="font-bold text-amber-900 text-xs flex items-center gap-1.5">
            <i class="ph-bold ph-television"></i> Nhiệm vụ 1: Thiết bị điện gia dụng có HĐH
          </span>
          <p class="text-slate-600 text-xs leading-relaxed">
            Ngoài máy tính và điện thoại, <strong>ti vi thông minh (Smart TV)</strong> là thiết bị gia dụng phổ biến nhất có hệ điều hành riêng:
            <br>• <strong>Samsung:</strong> Chạy hệ điều hành <em>Tizen OS</em> mượt mà.
            <br>• <strong>LG:</strong> Chạy hệ điều hành <em>webOS</em> với chuột bay tiện lợi.
            <br>• <strong>Sony, TCL:</strong> Chạy hệ điều hành <em>Google TV / Android TV</em> với kho ứng dụng khổng lồ.
          </p>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <span class="font-bold text-amber-900 text-xs flex items-center gap-1.5">
            <i class="ph-bold ph-code"></i> Nhiệm vụ 2: Mối liên hệ lịch sử giữa UNIX và LINUX
          </span>
          <p class="text-slate-600 text-xs leading-relaxed">
            <strong>UNIX</strong> ra đời năm 1969 tại phòng thí nghiệm Bell Labs, là hệ điều hành đa nhiệm, đa người dùng kinh điển nhưng thương mại đắt tiền. Năm 1991, chàng sinh viên <strong>Linus Torvalds</strong> (Phần Lan) đã viết lại nhân <strong>Linux</strong> hoàn toàn miễn phí dựa trên triết lí UNIX, mở ra phong trào phần mềm nguồn mở làm thay đổi toàn bộ thế giới công nghệ thông tin.
          </p>
        </div>
      </div>
    </section>

    <!-- 7. ĐÁNH GIÁ 3 ĐỊNH DẠNG TRẮC NGHIỆM -->
    <section id="sec-danhgia" class="study-card bg-white border border-slate-200 rounded-2xl p-6 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-indigo-100 text-indigo-800 flex items-center justify-center text-xl">
            <i class="ph-bold ph-exam"></i>
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">7. Đánh giá kiểm tra 3 định dạng trắc nghiệm (Chuẩn GDPT 2018)</h2>
            <p class="text-xs text-slate-500">Trắc nghiệm nhiều lựa chọn • Đúng/Sai thang điểm Bộ GD&ĐT • Ghép nối & Điền khuyết</p>
          </div>
        </div>
        <button onclick="gradeAllQuizzes()" class="px-4 py-2 bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold rounded-xl shadow-sm transition flex items-center gap-1.5">
          <i class="ph-bold ph-check-circle"></i> Chấm điểm toàn bài
        </button>
      </div>

      <!-- PHẦN 1: NHIỀU LỰA CHỌN -->
      <div class="space-y-4">
        <div class="flex items-center justify-between text-xs font-bold text-slate-700 bg-slate-100 p-2.5 rounded-lg">
          <span>PHẦN 1: CÂU HỎI TRẮC NGHIỆM NHIỀU LỰA CHỌN (0.25 ĐIỂM/CÂU)</span>
          <span id="score-p1" class="text-emerald-700 font-bold">Chưa chấm</span>
        </div>

        <!-- CÂU 1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 text-xs space-y-2">
          <p class="font-bold text-slate-900">Câu 1: Chức năng nào sau đây KHÔNG PHẢI là chức năng của hệ điều hành?</p>
          <div class="space-y-1.5">
            <label class="flex items-center gap-2 p-2 rounded bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="p1_q1" value="A"> A. Quản lí và điều phối thiết bị phần cứng.
            </label>
            <label class="flex items-center gap-2 p-2 rounded bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="p1_q1" value="B"> B. Soạn thảo văn bản và tính toán bảng tính.
            </label>
            <label class="flex items-center gap-2 p-2 rounded bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="p1_q1" value="C"> C. Cung cấp môi trường để ứng dụng chạy trên máy tính.
            </label>
            <label class="flex items-center gap-2 p-2 rounded bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="p1_q1" value="D"> D. Quản lí lưu trữ tệp tin và cây thư mục.
            </label>
          </div>
          <div id="fb_p1_q1" class="hidden font-medium mt-1"></div>
        </div>

        <!-- CÂU 2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 text-xs space-y-2">
          <p class="font-bold text-slate-900">Câu 2: Cơ chế "Plug and Play" (Cắm và chạy) trên hệ điều hành có ý nghĩa gì?</p>
          <div class="space-y-1.5">
            <label class="flex items-center gap-2 p-2 rounded bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="p1_q2" value="A"> A. Cắm máy tính vào nguồn điện là tự động chơi game.
            </label>
            <label class="flex items-center gap-2 p-2 rounded bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="p1_q2" value="B"> B. Tự động nhận diện thiết bị ngoại vi và nạp driver phù hợp mà người dùng không cần cài đặt phức tạp.
            </label>
            <label class="flex items-center gap-2 p-2 rounded bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="p1_q2" value="C"> C. Tự động kết nối máy tính với các mạng Wi-Fi lân cận mà không cần mật khẩu.
            </label>
            <label class="flex items-center gap-2 p-2 rounded bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="p1_q2" value="D"> D. Tắt máy tính ngay lập tức khi rút dây nguồn.
            </label>
          </div>
          <div id="fb_p1_q2" class="hidden font-medium mt-1"></div>
        </div>
      </div>

      <!-- PHẦN 2: ĐÚNG / SAI CHUẨN BGDĐT -->
      <div class="space-y-4">
        <div class="flex items-center justify-between text-xs font-bold text-slate-700 bg-slate-100 p-2.5 rounded-lg">
          <span>PHẦN 2: CÂU HỎI TRẮC NGHIỆM ĐÚNG / SAI (THANG ĐIỂM CHUẨN 0.1 - 0.25 - 0.5 - 1.0 ĐIỂM)</span>
          <span id="score-p2" class="text-emerald-700 font-bold">Chưa chấm</span>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 text-xs space-y-3">
          <p class="font-bold text-slate-900 leading-relaxed">
            Câu lệnh: Khi tìm hiểu về kiến trúc và lịch sử của hệ điều hành, các bạn học sinh đưa ra các nhận định sau:
          </p>
          <div class="space-y-2">
            <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
              <span class="flex-1 pr-2">a) Hệ điều hành Linux là phần mềm mã nguồn mở được phát triển dựa trên nền tảng của hệ điều hành UNIX.</span>
              <div class="flex items-center gap-3">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="p2_q1_a" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="p2_q1_a" value="S"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
              <span class="flex-1 pr-2">b) Tất cả các thiết bị điều khiển bằng chương trình như lò vi sóng, nồi cơm điện đều bắt buộc phải cài hệ điều hành Windows hoặc Android.</span>
              <div class="flex items-center gap-3">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="p2_q1_b" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="p2_q1_b" value="S"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
              <span class="flex-1 pr-2">c) Hệ điều hành di động như Android hay iOS đặc biệt chú trọng tới quản lí tiết kiệm năng lượng pin và kết nối mạng không dây thường trực.</span>
              <div class="flex items-center gap-3">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="p2_q1_c" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="p2_q1_c" value="S"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2 rounded bg-white border border-slate-200">
              <span class="flex-1 pr-2">d) Người sử dụng có thể tự do tắt dừng hệ điều hành bất cứ lúc nào trong khi máy tính vẫn tiếp tục chạy các phần mềm ứng dụng Word hay Excel bình thường.</span>
              <div class="flex items-center gap-3">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="p2_q1_d" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="p2_q1_d" value="S"> Sai</label>
              </div>
            </div>
          </div>
          <div id="fb_p2_q1" class="hidden font-medium mt-1"></div>
        </div>
      </div>

      <!-- PHẦN 3: GHÉP NỐI & ĐIỀN KHUYẾT -->
      <div class="space-y-4">
        <div class="flex items-center justify-between text-xs font-bold text-slate-700 bg-slate-100 p-2.5 rounded-lg">
          <span>PHẦN 3: GHÉP NỐI THUẬT NGỮ & ĐIỀN TỪ KHÓA CỐT LÕI</span>
          <span id="score-p3" class="text-emerald-700 font-bold">Chưa chấm</span>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 text-xs space-y-3">
          <p class="font-bold text-slate-900">3.1. Thử thách nối cột: Ghép mỗi thuật ngữ (Cột A) với định nghĩa tương ứng (Cột B):</p>
          <div class="grid grid-cols-2 gap-3">
            <div class="space-y-2">
              <div class="match-left p-2.5 rounded-lg bg-white border border-slate-200 hover:border-teal-500 cursor-pointer font-medium" data-id="1">1. Đa nhiệm (Multi-tasking)</div>
              <div class="match-left p-2.5 rounded-lg bg-white border border-slate-200 hover:border-teal-500 cursor-pointer font-medium" data-id="2">2. Bộ nhớ ảo (Virtual Memory)</div>
              <div class="match-left p-2.5 rounded-lg bg-white border border-slate-200 hover:border-teal-500 cursor-pointer font-medium" data-id="3">3. Giao diện đồ hoạ (GUI)</div>
            </div>
            <div class="space-y-2">
              <div class="match-right p-2.5 rounded-lg bg-white border border-slate-200 hover:border-teal-500 cursor-pointer" data-id="2">B. Dùng ổ cứng làm vùng nhớ đệm hỗ trợ cho bộ nhớ RAM</div>
              <div class="match-right p-2.5 rounded-lg bg-white border border-slate-200 hover:border-teal-500 cursor-pointer" data-id="3">C. Tương tác trực quan qua cửa sổ, biểu tượng, chuột</div>
              <div class="match-right p-2.5 rounded-lg bg-white border border-slate-200 hover:border-teal-500 cursor-pointer" data-id="1">A. Chạy nhiều ứng dụng song song đồng thời cùng lúc</div>
            </div>
          </div>
          <div id="match-feedback" class="hidden p-2 rounded text-xs font-bold"></div>
        </div>

        <!-- ĐIỀN KHUYẾT -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 text-xs space-y-3">
          <p class="font-bold text-slate-900">3.2. Điền từ thích hợp vào chỗ trống:</p>
          <div class="p-3 bg-white rounded-lg border border-slate-200 leading-relaxed text-slate-700">
            Hệ điều hành là môi trường <input type="text" class="blank-input" data-ans="trung gian" placeholder="[từ khóa 1]"> giúp các phần mềm ứng dụng khai thác hiệu quả tài nguyên <input type="text" class="blank-input" data-ans="phần cứng" placeholder="[từ khóa 2]"> của máy tính.
          </div>
          <button onclick="checkFillBlanks()" class="px-3 py-1.5 bg-teal-700 hover:bg-teal-800 text-white rounded-lg font-semibold text-xs">
            Kiểm tra điền từ
          </button>
          <div id="fill-feedback" class="hidden font-bold"></div>
        </div>
      </div>
    </section>

    <!-- 8. HƯỚNG DẪN GIẢI BÀI TẬP SBT 1.1 - 1.8 -->
    <section id="sec-sbt" class="study-card bg-white border border-slate-200 rounded-2xl p-6 shadow-sm space-y-4">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-800 flex items-center justify-center text-xl">
            <i class="ph-bold ph-book-bookmark"></i>
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">8. Hướng dẫn giải toàn bộ bài tập & câu hỏi Sách Bài Tập (SBT 1.1 - 1.8)</h2>
            <p class="text-xs text-slate-500">Lời giải tác giả chuẩn xác từ Sách Bài Tập Tin học 11 (KNTT) - Trang 40 - 42</p>
          </div>
        </div>
        <span class="text-xs font-semibold px-2.5 py-1 rounded-full bg-emerald-50 text-emerald-700 border border-emerald-200">
          SBT Trang 5 – 7
        </span>
      </div>

      <div class="space-y-3 text-xs md:text-sm">

        <!-- BÀI 1.1 -->
        <div class="border border-slate-200 rounded-xl p-4 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-teal-900">Bài 1.1 (SBT Trang 5): Các công việc được làm trong thời gian khởi động máy tính</span>
            <button onclick="toggleSbtAnswer('sbt1_1')" class="px-2.5 py-1 rounded bg-teal-50 hover:bg-teal-100 text-teal-800 text-xs font-semibold border border-teal-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-slate-600 text-xs">
            Khi bật máy tính, người dùng cần phải chờ một lát để khởi động máy trước khi thực hiện công việc của mình. Những việc nào được làm trong thời gian khởi động máy?
          </p>
          <div id="sbt1_1" class="hidden p-3 bg-white rounded-lg border border-teal-200 text-xs text-slate-700 space-y-1">
            <p><strong>Đáp án chuẩn tác giả (SBT Trang 40):</strong></p>
            <p>Khi khởi động máy tính, các phần mềm được ghi trong ROM (chương trình BIOS/UEFI) sẽ chạy để kiểm tra phần cứng (quá trình POST - Power-On Self-Test), sau đó tìm nạp hệ điều hành từ ổ đĩa ngoài vào bộ nhớ trong (RAM) và khởi động hệ điều hành. Sau đó, máy tính mới sẵn sàng làm việc với các chương trình ứng dụng.</p>
          </div>
        </div>

        <!-- BÀI 1.2 -->
        <div class="border border-slate-200 rounded-xl p-4 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-teal-900">Bài 1.2 (SBT Trang 6): Nhận diện việc KHÔNG phải là chức năng của HĐH</span>
            <button onclick="toggleSbtAnswer('sbt1_2')" class="px-2.5 py-1 rounded bg-teal-50 hover:bg-teal-100 text-teal-800 text-xs font-semibold border border-teal-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-slate-600 text-xs">
            Loại công việc nào sau đây KHÔNG phải là chức năng của hệ điều hành? (A. Quản lí tệp và thư mục; B. Diệt virus; C. Điều phối thiết bị; D. Duyệt web).
          </p>
          <div id="sbt1_2" class="hidden p-3 bg-white rounded-lg border border-teal-200 text-xs text-slate-700 space-y-1">
            <p><strong>Đáp án chuẩn tác giả (SBT Trang 40):</strong></p>
            <p><strong>B và D.</strong> Diệt virus và duyệt web không phải là chức năng của hệ điều hành. Chúng là các phần mềm ứng dụng (Application Software).</p>
          </div>
        </div>

        <!-- BÀI 1.3 -->
        <div class="border border-slate-200 rounded-xl p-4 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-teal-900">Bài 1.3 (SBT Trang 6): Phân biệt phần mềm ứng dụng và HĐH</span>
            <button onclick="toggleSbtAnswer('sbt1_3')" class="px-2.5 py-1 rounded bg-teal-50 hover:bg-teal-100 text-teal-800 text-xs font-semibold border border-teal-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-slate-600 text-xs">
            Công việc nào sau đây KHÔNG phải là chức năng của hệ điều hành? (A. Cung cấp môi trường chạy ứng dụng; B. Soạn thảo văn bản; C. Sao chép, xoá tệp; D. Quản lí thiết bị).
          </p>
          <div id="sbt1_3" class="hidden p-3 bg-white rounded-lg border border-teal-200 text-xs text-slate-700 space-y-1">
            <p><strong>Đáp án chuẩn tác giả (SBT Trang 40):</strong></p>
            <p><strong>B.</strong> Soạn thảo văn bản không phải là chức năng của hệ điều hành mà là chức năng của phần mềm ứng dụng chuyên biệt (ví dụ Word, Docs).</p>
          </div>
        </div>

        <!-- BÀI 1.4 -->
        <div class="border border-slate-200 rounded-xl p-4 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-teal-900">Bài 1.4 (SBT Trang 6): Phát biểu đúng về hệ điều hành</span>
            <button onclick="toggleSbtAnswer('sbt1_4')" class="px-2.5 py-1 rounded bg-teal-50 hover:bg-teal-100 text-teal-800 text-xs font-semibold border border-teal-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-slate-600 text-xs">
            Phát biểu nào sau đây đúng về vị trí và vai trò hoạt động của hệ điều hành?
          </p>
          <div id="sbt1_4" class="hidden p-3 bg-white rounded-lg border border-teal-200 text-xs text-slate-700 space-y-1">
            <p><strong>Đáp án chuẩn tác giả (SBT Trang 40):</strong></p>
            <p><strong>A.</strong> Hệ điều hành là phần mềm quản lí máy tính để thực hiện một cách có hiệu quả các phần mềm ứng dụng.</p>
            <p><em>Phân tích vì sao B, C, D sai:</em></p>
            <p>- B sai vì không phải thiết bị nào điều khiển bằng chương trình cũng cần HĐH (lò vi sóng, nồi cơm điện chỉ cần vi điều khiển nhúng ROM).</p>
            <p>- C sai vì HĐH còn có ở máy chủ, siêu máy tính, Smart TV, ô tô tự lái...</p>
            <p>- D sai vì HĐH là nền tảng chạy các ứng dụng nên nó luôn chạy liên tục, chỉ dừng khi tắt nguồn máy tính.</p>
          </div>
        </div>

        <!-- BÀI 1.5 -->
        <div class="border border-slate-200 rounded-xl p-4 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-teal-900">Bài 1.5 (SBT Trang 6): Đặc điểm của HĐH máy tính cá nhân và HĐH thiết bị di động</span>
            <button onclick="toggleSbtAnswer('sbt1_5')" class="px-2.5 py-1 rounded bg-teal-50 hover:bg-teal-100 text-teal-800 text-xs font-semibold border border-teal-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-slate-600 text-xs">
            Nêu đặc điểm của hệ điều hành cho máy tính cá nhân và đặc điểm của hệ điều hành cho thiết bị di động.
          </p>
          <div id="sbt1_5" class="hidden p-3 bg-white rounded-lg border border-teal-200 text-xs text-slate-700 space-y-1">
            <p><strong>Đáp án chuẩn tác giả (SBT Trang 40):</strong></p>
            <p>• <strong>Hệ điều hành máy tính cá nhân:</strong> Thân thiện, dễ dùng đối với người dùng (giao diện đồ hoạ GUI, chuột, bàn phím, Plug & Play).</p>
            <p>• <strong>Hệ điều hành thiết bị di động:</strong> Thực chất cũng là máy tính cá nhân nhưng rất nhỏ gọn và di chuyển thường xuyên nên chú trọng khả năng kết nối mạng không dây (4G/5G, Wi-Fi, GPS) và sử dụng nhiều phương thức giao tiếp tiện lợi dựa trên cảm biến và màn hình cảm ứng.</p>
          </div>
        </div>

        <!-- BÀI 1.6 -->
        <div class="border border-slate-200 rounded-xl p-4 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-teal-900">Bài 1.6 (SBT Trang 6): Chức năng tương tác người dùng trên Windows</span>
            <button onclick="toggleSbtAnswer('sbt1_6')" class="px-2.5 py-1 rounded bg-teal-50 hover:bg-teal-100 text-teal-800 text-xs font-semibold border border-teal-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-slate-600 text-xs">
            Các chức năng tạo môi trường tương tác với người dùng được thể hiện cụ thể như thế nào trên hệ điều hành Windows?
          </p>
          <div id="sbt1_6" class="hidden p-3 bg-white rounded-lg border border-teal-200 text-xs text-slate-700 space-y-1">
            <p><strong>Đáp án chuẩn tác giả (SBT Trang 40):</strong></p>
            <p>Trong hệ điều hành Windows, các chức năng tương tác người dùng thể hiện qua:</p>
            <p>- Tổ chức lưu trữ thông tin (tệp và thư mục) trực quan thông qua công cụ <strong>File Explorer</strong>.</p>
            <p>- Cấu hình máy và kết nối thông qua các phương tiện quản trị <strong>Control Panel</strong> hay <strong>Settings</strong>.</p>
            <p>- Thực hiện các ứng dụng bằng cách kích hoạt các biểu tượng (icon) của các ứng dụng.</p>
          </div>
        </div>

        <!-- BÀI 1.7 -->
        <div class="border border-slate-200 rounded-xl p-4 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-teal-900">Bài 1.7 (SBT Trang 6): Hệ điều hành trên ti vi thông minh</span>
            <button onclick="toggleSbtAnswer('sbt1_7')" class="px-2.5 py-1 rounded bg-teal-50 hover:bg-teal-100 text-teal-800 text-xs font-semibold border border-teal-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-slate-600 text-xs">
            Các chức năng tạo môi trường để chạy ứng dụng và cung cấp môi trường tương tác với người dùng thể hiện thế nào trên ti vi thông minh?
          </p>
          <div id="sbt1_7" class="hidden p-3 bg-white rounded-lg border border-teal-200 text-xs text-slate-700 space-y-1">
            <p><strong>Đáp án chuẩn tác giả (SBT Trang 40 - 41):</strong></p>
            <p>Nhiều ti vi thông minh có hệ điều hành, ví dụ Tizen của Samsung, webOS của LG, Android của Sony... Các hệ điều hành này đều cho phép kết nối được với Internet và kết nối với các thiết bị khác qua bluetooth. Việc giao tiếp với người sử dụng thông qua điều khiển từ xa (remote control) hoặc điều khiển bằng giọng nói.</p>
            <p>Ti vi thông minh cho phép cài đặt các ứng dụng trực tuyến như YouTube, FPT Play, Netflix... Người dùng mở cửa sổ ứng dụng và dùng điều khiển chọn ứng dụng cần xem.</p>
          </div>
        </div>

        <!-- BÀI 1.8* -->
        <div class="border border-slate-200 rounded-xl p-4 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-teal-900">Bài 1.8* (SBT Trang 6): 5 Tính năng then chốt của HĐH hiện đại</span>
            <button onclick="toggleSbtAnswer('sbt1_8')" class="px-2.5 py-1 rounded bg-teal-50 hover:bg-teal-100 text-teal-800 text-xs font-semibold border border-teal-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-slate-600 text-xs">
            Tìm hiểu các tính năng: Đa chương trình (multi-program), Phân chia thời gian (time-sharing), Đa nhiệm (multi-task), Đa người dùng (multi-user), Bộ nhớ ảo (virtual-memory).
          </p>
          <div id="sbt1_8" class="hidden p-3 bg-white rounded-lg border border-teal-200 text-xs text-slate-700 space-y-1">
            <p><strong>Đáp án chuẩn tác giả (SBT Trang 41 - 42):</strong></p>
            <p>• <strong>Đa chương trình:</strong> Cho phép nhiều chương trình được nạp vào bộ nhớ đồng thời và xử lí theo thứ tự ưu tiên nhất định. Giúp giảm thời gian chờ của CPU.</p>
            <p>• <strong>Phân chia thời gian:</strong> Thời gian làm việc của máy tính được chia nhỏ luân phiên đối với tất cả các chương trình.</p>
            <p>• <strong>Đa nhiệm:</strong> Kiểu làm việc trong chế độ phân chia thời gian, cho phép một người vừa soạn thảo văn bản, vừa nghe nhạc, vừa tải tệp Internet mà không cảm thấy trễ.</p>
            <p>• <strong>Đa người dùng:</strong> Cho phép nhiều người cùng chạy đồng thời các ứng dụng trên một máy chủ (ví dụ Linux, Windows Server).</p>
            <p>• <strong>Bộ nhớ ảo:</strong> Cơ chế sử dụng một phần bộ nhớ ngoài (ổ cứng) làm vùng đệm bổ sung cho bộ nhớ trong (RAM), giúp máy chạy được những ứng dụng lớn hơn cả dung lượng RAM thực tế.</p>
          </div>
        </div>

      </div>
    </section>

  </main>

  <!-- FOOTER -->
  <footer class="bg-slate-900 text-slate-400 py-6 border-t border-slate-800 text-center text-xs">
    <div class="max-w-5xl mx-auto px-4 space-y-2">
      <p class="text-slate-300 font-semibold">VietTeach • Nền tảng học liệu Tin học chuẩn chương trình GDPT 2018</p>
      <p class="text-slate-500">Phát triển bởi đội ngũ VietTeach • Bản quyền nội dung Sách Giáo Khoa thuộc NXB Giáo Dục Việt Nam</p>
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

    // 2. Fullscreen Toggle
    function toggleFullScreen() {
      if (!document.fullscreenElement) {
        document.documentElement.requestFullscreen().catch(() => {});
      } else {
        if (document.exitFullscreen) document.exitFullscreen();
      }
    }

    // 3. Audio Narration (Web Speech API)
    let isSpeaking = false;
    function toggleAudioNarration() {
      const btn = document.getElementById('audioBtn');
      if (!('speechSynthesis' in window)) {
        alert('Trình duyệt của bạn không hỗ trợ tính năng đọc tự động Web Speech API.');
        return;
      }
      if (isSpeaking) {
        window.speechSynthesis.cancel();
        isSpeaking = false;
        if (btn) btn.classList.remove('text-emerald-700', 'bg-emerald-100');
      } else {
        const textToRead = "Chào mừng bạn đến với Bài 1: Hệ điều hành, môn Tin học lớp 11. Hệ điều hành là phần mềm quản lí hoạt động của máy tính nhằm tăng hiệu quả sử dụng. Hôm nay chúng ta sẽ tìm hiểu lịch sử phát triển của hệ điều hành máy tính cá nhân, hệ điều hành thiết bị di động và mối quan hệ giữa phần cứng, hệ điều hành và phần mềm ứng dụng.";
        const utter = new SpeechSynthesisUtterance(textToRead);
        utter.lang = 'vi-VN';
        utter.rate = 1.0;
        utter.onend = () => {
          isSpeaking = false;
          if (btn) btn.classList.remove('text-emerald-700', 'bg-emerald-100');
        };
        window.speechSynthesis.speak(utter);
        isSpeaking = true;
        if (btn) btn.classList.add('text-emerald-700', 'bg-emerald-100');
      }
    }

    // 4. Warmup Check
    function checkWarmupAnswer(isCorrect) {
      const fb = document.getElementById('warmupFeedback');
      fb.classList.remove('hidden');
      if (isCorrect) {
        fb.className = "mt-3 p-3 rounded-lg font-medium bg-emerald-100 text-emerald-900 border border-emerald-300";
        fb.innerHTML = "🎉 <strong>Chính xác!</strong> Khi khởi động, máy tính chạy chương trình kiểm tra phần cứng trong ROM rồi nạp hệ điều hành vào RAM. Hệ điều hành là cầu nối thiết yếu để phần mềm ứng dụng chạy được.";
      } else {
        fb.className = "mt-3 p-3 rounded-lg font-medium bg-rose-100 text-rose-900 border border-rose-300";
        fb.innerHTML = "❌ <strong>Chưa chính xác!</strong> Phần mềm ứng dụng không thể làm việc trực tiếp với phần cứng máy tính nếu không có hệ điều hành làm môi trường trung gian.";
      }
    }

    // 5. Tab Switching
    function switchTab(tabId, btn) {
      document.querySelectorAll('.tab-content').forEach(el => el.classList.add('hidden'));
      document.querySelectorAll('.tab-btn').forEach(b => {
        b.classList.remove('tab-active', 'bg-teal-700', 'text-white');
        b.classList.add('bg-slate-100', 'text-slate-700');
      });
      const target = document.getElementById(tabId);
      if (target) target.classList.remove('hidden');
      btn.classList.add('tab-active', 'bg-teal-700', 'text-white');
      btn.classList.remove('bg-slate-100', 'text-slate-700');
    }

    // 6. Sandbox Simulation Actions
    function simulateAppAction(action) {
      const log = document.getElementById('simLog');
      const status = document.getElementById('osSimStatus');
      if (action === 'word') {
        status.textContent = "Đang chạy: MS Word";
        log.innerHTML = `
          <p class="text-blue-400">> [Yêu cầu người dùng]: Nhấp đúp chuột mở Microsoft Word.</p>
          <p class="text-slate-300">> [Hệ điều hành]: Gọi System Call, cấp phát 250MB RAM, gán 1 tiến trình (PID: 4120) cho CPU.</p>
          <p class="text-emerald-400">> [Phần cứng]: CPU nạp mã nhị phân từ SSD vào RAM, GPU vẽ giao diện cửa sổ Word lên màn hình.</p>
          <p class="text-emerald-300">✔ Khởi chạy MS Word thành công!</p>
        `;
      } else if (action === 'music') {
        status.textContent = "Đang chạy: Đa nhiệm (Word + Nhạc)";
        log.innerHTML = `
          <p class="text-purple-400">> [Yêu cầu người dùng]: Mở ứng dụng phát nhạc MP3 trong khi Word vẫn đang chạy.</p>
          <p class="text-slate-300">> [Hệ điều hành]: Kích hoạt chế độ Phân chia thời gian (Time-sharing) và Đa nhiệm (Multi-tasking).</p>
          <p class="text-emerald-400">> [Phần cứng]: CPU luân phiên xử lí luồng âm thanh và bàn phím, Card âm thanh xuất tín hiệu ra Loa/Tai nghe.</p>
          <p class="text-emerald-300">✔ Bạn đang trải nghiệm tính năng Đa nhiệm tuyệt vời của HĐH!</p>
        `;
      } else if (action === 'save') {
        status.textContent = "Đang ghi tệp dữ liệu";
        log.innerHTML = `
          <p class="text-yellow-400">> [Phần mềm Word]: Gửi yêu cầu lưu tệp 'Baitap.docx' xuống Hệ điều hành.</p>
          <p class="text-slate-300">> [Hệ điều hành - Quản lí tệp]: Định vị bảng phân bổ tệp (FAT/NTFS), tìm các sector trống trên ổ cứng SSD.</p>
          <p class="text-emerald-400">> [Phần cứng]: Bộ điều khiển ổ đĩa ghi dãy bit vào bộ nhớ ngoài an toàn.</p>
          <p class="text-emerald-300">✔ Tệp tin đã được lưu vào cây thư mục mà ứng dụng không cần biết cấu tạo vật lí của ổ cứng!</p>
        `;
      } else {
        status.textContent = "Trạng thái: Máy tính sẵn sàng";
        log.innerHTML = `<p class="text-slate-500">> Hệ thống đã được đặt lại về trạng thái chờ...</p>`;
      }
    }

    // 7. DOS CLI Simulator
    function handleDosCommand(e) {
      if (e.key === 'Enter') runDosCommand();
    }
    function runDosCommand() {
      const inp = document.getElementById('dosInput');
      const out = document.getElementById('dosOutput');
      const val = inp.value.trim().toLowerCase();
      inp.value = '';
      if (!val) return;

      const cmdP = document.createElement('p');
      cmdP.textContent = `C:\\DULIEU> ${val}`;
      out.appendChild(cmdP);

      const respP = document.createElement('p');
      if (val === 'dir') {
        respP.innerHTML = `
 Volume in drive C has no label.<br>
 Volume Serial Number is 8951-8910<br>
 Directory of C:\\DULIEU<br>
04/16/2026  05:04 PM    &lt;DIR&gt;          .<br>
04/16/2026  05:04 PM    &lt;DIR&gt;          ..<br>
04/16/2026  05:08 PM            24,512 DANHSACH.TXT<br>
04/16/2026  05:10 PM           142,336 BAITAP.DOC<br>
               2 File(s)        166,848 bytes<br>
               2 Dir(s)  13,962,616,832 bytes free
        `;
      } else if (val.startsWith('mkdir')) {
        respP.textContent = "Directory created successfully.";
      } else if (val.startsWith('erase') || val.startsWith('del')) {
        respP.textContent = "File deleted successfully.";
      } else if (val === 'cls') {
        out.innerHTML = '<p>C:\\DULIEU></p>';
        return;
      } else {
        respP.textContent = `Bad command or file name: '${val}'. Hãy thử lệnh 'dir'`;
      }
      out.appendChild(respP);
    }

    // 8. SBT Toggle Answer
    function toggleSbtAnswer(id) {
      const el = document.getElementById(id);
      if (el) el.classList.toggle('hidden');
    }

    // 9. Matching Interaction (Phần 3.1)
    let selectedMatchLeft = null;
    let matchedPairs = 0;
    document.querySelectorAll('.match-left').forEach(el => {
      el.addEventListener('click', () => {
        if (el.classList.contains('match-paired')) return;
        document.querySelectorAll('.match-left').forEach(l => l.classList.remove('match-selected'));
        el.classList.add('match-selected');
        selectedMatchLeft = el.getAttribute('data-id');
      });
    });

    document.querySelectorAll('.match-right').forEach(el => {
      el.addEventListener('click', () => {
        if (el.classList.contains('match-paired') || !selectedMatchLeft) return;
        const rightId = el.getAttribute('data-id');
        const leftEl = document.querySelector(`.match-left[data-id="${selectedMatchLeft}"]`);
        const fb = document.getElementById('match-feedback');

        if (selectedMatchLeft === rightId) {
          leftEl.classList.remove('match-selected');
          leftEl.classList.add('match-paired');
          leftEl.innerHTML += ' ✔';
          el.classList.add('match-paired');
          el.innerHTML = '✔ ' + el.innerHTML;
          matchedPairs++;
          selectedMatchLeft = null;
          if (matchedPairs === 3) {
            fb.classList.remove('hidden');
            fb.className = "p-2 rounded text-xs font-bold bg-emerald-100 text-emerald-900 border border-emerald-300 mt-2";
            fb.textContent = "🎉 Xuất sắc! Bạn đã ghép nối chính xác cả 3 khái niệm!";
          }
        } else {
          fb.classList.remove('hidden');
          fb.className = "p-2 rounded text-xs font-bold bg-rose-100 text-rose-900 border border-rose-300 mt-2";
          fb.textContent = "❌ Chưa chính xác, hãy thử nối lại nhé!";
          setTimeout(() => fb.classList.add('hidden'), 2000);
        }
      });
    });

    // 10. Fill in blanks (Phần 3.2)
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
        fb.className = "text-xs font-bold text-emerald-700 mt-2";
        fb.textContent = "🎉 Tuyệt vời! Bạn đã điền chính xác hai từ khóa cốt lõi!";
      } else {
        fb.className = "text-xs font-bold text-rose-600 mt-2";
        fb.textContent = "❌ Có từ chưa đúng, hãy xem lại sơ đồ 3 tầng kiến trúc nhé!";
      }
    }

    // 11. Grade All Quizzes (Tổng hợp chấm điểm 3 định dạng)
    function gradeAllQuizzes() {
      // P1 Grade
      let p1_score = 0;
      const q1 = document.querySelector('input[name="p1_q1"]:checked');
      const fb1 = document.getElementById('fb_p1_q1');
      fb1.classList.remove('hidden');
      if (q1 && q1.value === 'B') {
        p1_score += 0.25;
        fb1.className = "text-[11px] font-bold text-emerald-700";
        fb1.textContent = "✔ Đúng! Soạn thảo văn bản là chức năng của phần mềm ứng dụng.";
      } else {
        fb1.className = "text-[11px] font-bold text-rose-600";
        fb1.textContent = "✖ Sai! Đáp án đúng là B (Soạn thảo văn bản).";
      }

      const q2 = document.querySelector('input[name="p1_q2"]:checked');
      const fb2 = document.getElementById('fb_p1_q2');
      fb2.classList.remove('hidden');
      if (q2 && q2.value === 'B') {
        p1_score += 0.25;
        fb2.className = "text-[11px] font-bold text-emerald-700";
        fb2.textContent = "✔ Đúng! Plug and Play giúp tự động nhận diện thiết bị và nạp driver.";
      } else {
        fb2.className = "text-[11px] font-bold text-rose-600";
        fb2.textContent = "✖ Sai! Đáp án đúng là B.";
      }
      document.getElementById('score-p1').textContent = `${p1_score}/0.5 Điểm`;

      // P2 Grade (Thang điểm Bộ GD&ĐT: 1 ý=0.1, 2 ý=0.25, 3 ý=0.5, 4 ý=1.0)
      const p2_answers = {
        p2_q1_a: 'D',
        p2_q1_b: 'S',
        p2_q1_c: 'D',
        p2_q1_d: 'S'
      };
      let p2_correct = 0;
      for (const [k, v] of Object.entries(p2_answers)) {
        const sel = document.querySelector(`input[name="${k}"]:checked`);
        if (sel && sel.value === v) p2_correct++;
      }
      let p2_score = 0;
      if (p2_correct === 1) p2_score = 0.1;
      else if (p2_correct === 2) p2_score = 0.25;
      else if (p2_correct === 3) p2_score = 0.5;
      else if (p2_correct === 4) p2_score = 1.0;

      const fbP2 = document.getElementById('fb_p2_q1');
      fbP2.classList.remove('hidden');
      fbP2.className = "text-xs font-bold p-2.5 rounded-lg bg-emerald-50 text-emerald-900 border border-emerald-200";
      fbP2.innerHTML = `Bạn trả lời đúng <strong>${p2_correct}/4 ý</strong>. Điểm phần 2: <strong>${p2_score} / 1.0 điểm</strong> (a-Đúng, b-Sai, c-Đúng, d-Sai).`;
      document.getElementById('score-p2').textContent = `${p2_score}/1.0 Điểm`;

      // P3 Grade
      let p3_score = 0;
      if (matchedPairs === 3) p3_score += 0.5;
      const inputs = document.querySelectorAll('.blank-input');
      let fillOk = true;
      inputs.forEach(inp => {
        if (inp.value.trim().toLowerCase() !== inp.getAttribute('data-ans').trim().toLowerCase()) fillOk = false;
      });
      if (fillOk) p3_score += 0.5;
      document.getElementById('score-p3').textContent = `${p3_score}/1.0 Điểm`;

      const total = (p1_score + p2_score + p3_score).toFixed(2);
      alert(`🎉 CHÚC MỪNG BẠN ĐÃ HOÀN THÀNH BÀI KIỂM TRA!\n\n• Điểm Phần 1 (Nhiều lựa chọn): ${p1_score}/0.5\n• Điểm Phần 2 (Đúng / Sai GDPT 2018): ${p2_score}/1.0\n• Điểm Phần 3 (Ghép nối & Điền từ): ${p3_score}/1.0\n\n➔ TỔNG ĐIỂM ĐẠT ĐƯỢC: ${total} / 2.5 ĐIỂM`);
    }
  </script>
</body>
</html>
'''
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"[OK] Đã tạo thành công file HTML chuẩn GDPT 2018 tại: {out_file}")

if __name__ == "__main__":
    generate_lop11_bai01_html()
