# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 3: Phần mềm nguồn mở và phần mềm chạy trên Internet (Tin học 11 KNTT)
Bao gồm đầy đủ 8 mục sư phạm theo quy chuẩn VietTeach:
1. Yêu cầu cần đạt chuẩn GDPT 2018
2. Khởi động tương tác (Lợi ích chia sẻ mã nguồn trong lịch sử tin học)
3. Khám phá kiến thức cốt lõi (Tabs trực quan: Phân loại phần mềm, Giấy phép GNU GPL / Apache, Nguồn mở vs Thương mại, Phần mềm trên Internet)
4. Sandbox tương tác:
   - Lab 1: Interactive License Selector & GPL 3.0 Compliance Checker (Mô phỏng chọn giấy phép và kiểm tra tính tương thích pháp lí khi sửa đổi / phân phối)
   - Lab 2: Real-time Cloud Office Collaboration Simulator (Mô phỏng soạn thảo văn bản đồng thời nhiều người dùng thời gian thực trên Cloud / Web app)
5. Hoạt động luyện tập (SGK Trang 20: Thị trường phần mềm thương mại & Tình huống cây ATM)
6. Vận dụng thực tế (Phần mềm đồ họa mã nguồn mở Inkscape/GIMP vs Adobe & Tính nguồn mở của Python)
7. Đánh giá kiểm tra 3 định dạng trắc nghiệm (Chuẩn GDPT 2018) có chấm điểm tức thì
8. Hướng dẫn giải chi tiết toàn bộ bài tập SGK và SBT 3.1 đến 3.8 với nút toggle ẩn/hiện đáp án tác giả
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

def generate_lop11_bai03_html():
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-11")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "bai-03-phan-mem-nguon-mo-va-phan-mem-chay-tren-internet.html")

    html_content = '''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Môn Tin học 11 - Bài 3: Phần mềm nguồn mở và phần mềm chạy trên Internet | VietTeach</title>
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
        <h1 class="text-sm md:text-base font-bold text-slate-800 truncate max-w-[200px] md:max-w-md">Bài 3: Phần mềm nguồn mở và phần mềm chạy trên Internet</h1>
      </div>

      <!-- Action buttons -->
      <div class="flex items-center gap-2">
        <button id="audio-btn" onclick="toggleAudioNarration()" class="flex items-center gap-1.5 px-3 py-1.5 rounded-lg border border-slate-300 hover:border-emerald-600 hover:text-emerald-700 text-xs font-semibold text-slate-700 transition-colors">
          <i id="audio-icon" class="ph ph-speaker-high text-base text-emerald-600"></i>
          <span id="audio-text">Đọc bài giảng</span>
        </button>
        <a href="../../materials/lop-11/sgk_tin11_kntt.pdf" target="_blank" class="hidden sm:flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-emerald-50 text-emerald-700 hover:bg-emerald-100 text-xs font-semibold transition-colors">
          <i class="ph ph-book-open text-base"></i>
          <span>SGK PDF</span>
        </a>
      </div>
    </div>
    <!-- Reading Progress Bar -->
    <div class="w-full bg-slate-100 h-1">
      <div id="readProgressBar" class="h-1 bg-gradient-to-r from-emerald-600 to-teal-500 w-0 transition-all duration-150"></div>
    </div>
  </header>

  <!-- MAIN CONTAINER -->
  <main class="max-w-6xl mx-auto px-4 py-8 flex-1 space-y-10">

    <!-- HERO INTRO BANNER -->
    <section class="rounded-2xl p-6 md:p-8 text-white shadow-xl relative overflow-hidden" style="background: linear-gradient(135deg, #064e3b 0%, #0f766e 50%, #115e59 100%);">
      <div class="relative z-10 space-y-3">
        <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-400/20 border border-emerald-300/30 text-emerald-200 text-xs font-semibold">
          <i class="ph-bold ph-git-fork text-amber-300"></i> Chủ đề 1: Máy tính và xã hội tri thức • Tin học 11 KNTT
        </div>
        <h2 class="text-2xl md:text-4xl font-extrabold tracking-tight">Bài 3: Phần Mềm Nguồn Mở & Phần Mềm Chạy Trên Internet</h2>
        <p class="text-emerald-100 text-sm md:text-base max-w-3xl leading-relaxed">
          Khám phá ranh giới giữa phần mềm thương mại đóng mã và phần mềm tự do nguồn mở (FOSS); giải mã giấy phép GNU GPL v3 với nguyên tắc kế thừa Copyleft bền vững; tìm hiểu làn sóng điện toán đám mây với các phần mềm chạy trên Internet (SaaS) thúc đẩy làm việc nhóm cộng tác thời gian thực.
        </p>
        <div class="flex flex-wrap gap-2 pt-2">
          <span class="px-2.5 py-1 bg-white/10 rounded-md text-xs font-medium text-emerald-200">⏱️ Thời lượng: 2 tiết (90 phút)</span>
          <span class="px-2.5 py-1 bg-white/10 rounded-md text-xs font-medium text-emerald-200">⚖️ Giấy phép GNU GPL 3.0 & Apache</span>
          <span class="px-2.5 py-1 bg-white/10 rounded-md text-xs font-medium text-emerald-200">☁️ Cloud Web Apps (SaaS)</span>
          <span class="px-2.5 py-1 bg-white/10 rounded-md text-xs font-medium text-emerald-200">📚 8 Bài tập SBT 3.1 - 3.8</span>
        </div>
      </div>
    </section>

    <!-- MỤC 1: YÊU CẦU CẦN ĐẠT -->
    <section class="bg-white rounded-2xl p-6 border border-slate-200 shadow-sm space-y-4">
      <div class="flex items-center gap-2.5 border-b border-slate-100 pb-3">
        <div class="w-8 h-8 rounded-lg bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">1</div>
        <h3 class="text-lg font-bold text-slate-800">Yêu cầu cần đạt chuẩn GDPT 2018</h3>
      </div>
      <div class="grid md:grid-cols-3 gap-4 text-xs md:text-sm">
        <div class="p-4 rounded-xl bg-emerald-50/70 border border-emerald-200/60 space-y-2">
          <div class="font-bold text-emerald-800 flex items-center gap-1.5 text-sm">
            <i class="ph-bold ph-lightbulb text-base"></i> Về kiến thức
          </div>
          <ul class="space-y-1.5 text-slate-700 list-disc list-inside">
            <li>Biết sự khác nhau giữa phần mềm thương mại đóng mã và phần mềm nguồn mở.</li>
            <li>Hiểu vai trò của giấy phép nguồn mở (GNU GPL, Apache, MIT) trong hài hòa bản quyền.</li>
            <li>Phân tích vai trò và mối quan hệ bổ trợ giữa phần mềm thương mại và nguồn mở.</li>
            <li>Hiểu bản chất phần mềm chạy trên Internet và các ưu thế vượt trội.</li>
          </ul>
        </div>
        <div class="p-4 rounded-xl bg-teal-50/70 border border-teal-200/60 space-y-2">
          <div class="font-bold text-teal-800 flex items-center gap-1.5 text-sm">
            <i class="ph-bold ph-gear-six text-base"></i> Về năng lực
          </div>
          <ul class="space-y-1.5 text-slate-700 list-disc list-inside">
            <li>Tìm kiếm và sử dụng hợp pháp các phần mềm nguồn mở (Inkscape, GIMP, LibreOffice).</li>
            <li>Khai thác thành thạo công cụ cộng tác trực tuyến (Google Docs/Sheets, Canva).</li>
            <li>Tuân thủ pháp luật về sở hữu trí tuệ, tôn trọng bản quyền tác giả trong môi trường số.</li>
          </ul>
        </div>
        <div class="p-4 rounded-xl bg-amber-50/70 border border-amber-200/60 space-y-2">
          <div class="font-bold text-amber-800 flex items-center gap-1.5 text-sm">
            <i class="ph-bold ph-heart text-base"></i> Về phẩm chất
          </div>
          <ul class="space-y-1.5 text-slate-700 list-disc list-inside">
            <li>Chăm chỉ học tập, tự tìm kiếm các phần mềm hữu ích thay thế phần mềm có phí.</li>
            <li>Trách nhiệm xã hội, không sử dụng hoặc phân phối phần mềm bẻ khóa (crack) lậu.</li>
            <li>Tinh thần chia sẻ tri thức công nghệ và đóng góp cho cộng đồng.</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- MỤC 2: KHỞI ĐỘNG TƯƠNG TÁC -->
    <section class="bg-white rounded-2xl p-6 border border-slate-200 shadow-sm space-y-4">
      <div class="flex items-center gap-2.5 border-b border-slate-100 pb-3">
        <div class="w-8 h-8 rounded-lg bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">2</div>
        <h3 class="text-lg font-bold text-slate-800">Hoạt động Khởi động: Lợi ích của việc chia sẻ mã nguồn</h3>
      </div>
      <div class="bg-slate-50 p-4 rounded-xl border border-slate-200 space-y-3">
        <p class="text-sm text-slate-700 leading-relaxed">
          <strong>Tình huống SGK trang 15:</strong> Trong những ngày đầu của lịch sử máy tính, phần mềm thường được chia sẻ công khai không chỉ dưới dạng tệp mã máy (executable binary) mà kèm cả tệp <strong>mã nguồn (source code)</strong>. Theo em, việc chia sẻ mã nguồn mang lại những lợi ích to lớn gì cho cộng đồng các nhà phát triển?
        </p>
        <div class="grid sm:grid-cols-2 gap-3 pt-2">
          <div class="p-3 bg-white rounded-lg border border-slate-200 flex items-start gap-2.5 shadow-sm">
            <span class="w-6 h-6 rounded-full bg-emerald-100 text-emerald-700 font-bold flex items-center justify-center text-xs shrink-0">1</span>
            <span class="text-xs text-slate-700"><strong>Học hỏi giải thuật:</strong> Người nhận có thể đọc hiểu cách tổ chức dữ liệu và thiết kế giải thuật từ các chuyên gia hàng đầu.</span>
          </div>
          <div class="p-3 bg-white rounded-lg border border-slate-200 flex items-start gap-2.5 shadow-sm">
            <span class="w-6 h-6 rounded-full bg-emerald-100 text-emerald-700 font-bold flex items-center justify-center text-xs shrink-0">2</span>
            <span class="text-xs text-slate-700"><strong>Vá lỗi cực nhanh:</strong> Hàng triệu lập trình viên cùng rà soát, phát hiện lỗ hổng bảo mật và gửi bản sửa lỗi (patch) ngay lập tức.</span>
          </div>
          <div class="p-3 bg-white rounded-lg border border-slate-200 flex items-start gap-2.5 shadow-sm">
            <span class="w-6 h-6 rounded-full bg-emerald-100 text-emerald-700 font-bold flex items-center justify-center text-xs shrink-0">3</span>
            <span class="text-xs text-slate-700"><strong>Tùy biến linh hoạt:</strong> Tự do bổ sung tính năng mới phù hợp với mục đích và môi trường phần cứng đặc thù của riêng mình.</span>
          </div>
          <div class="p-3 bg-white rounded-lg border border-slate-200 flex items-start gap-2.5 shadow-sm">
            <span class="w-6 h-6 rounded-full bg-emerald-100 text-emerald-700 font-bold flex items-center justify-center text-xs shrink-0">4</span>
            <span class="text-xs text-slate-700"><strong>Tái sử dụng tài nguyên:</strong> Kế thừa các thư viện có sẵn để xây dựng phần mềm mới nhanh hơn, không phải 'phát minh lại bánh xe'.</span>
          </div>
        </div>
      </div>
    </section>

    <!-- MỤC 3: KHÁM PHÁ KIẾN THỨC CỐT LÕI (TABS) -->
    <section class="bg-white rounded-2xl p-6 border border-slate-200 shadow-sm space-y-5">
      <div class="flex items-center gap-2.5 border-b border-slate-100 pb-3">
        <div class="w-8 h-8 rounded-lg bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">3</div>
        <h3 class="text-lg font-bold text-slate-800">Khám phá kiến thức cốt lõi</h3>
      </div>

      <!-- Tab Buttons -->
      <div class="flex flex-wrap gap-2 border-b border-slate-200 pb-2">
        <button onclick="switchTab('tab1')" id="btn-tab1" class="tab-btn px-4 py-2 rounded-xl text-xs md:text-sm font-bold bg-slate-100 text-slate-700 hover:bg-slate-200 transition-all tab-active">
          1. Phân loại phần mềm (FOSS)
        </button>
        <button onclick="switchTab('tab2')" id="btn-tab2" class="tab-btn px-4 py-2 rounded-xl text-xs md:text-sm font-bold bg-slate-100 text-slate-700 hover:bg-slate-200 transition-all">
          2. Giấy phép nguồn mở (GNU GPL)
        </button>
        <button onclick="switchTab('tab3')" id="btn-tab3" class="tab-btn px-4 py-2 rounded-xl text-xs md:text-sm font-bold bg-slate-100 text-slate-700 hover:bg-slate-200 transition-all">
          3. Nguồn mở vs Thương mại
        </button>
        <button onclick="switchTab('tab4')" id="btn-tab4" class="tab-btn px-4 py-2 rounded-xl text-xs md:text-sm font-bold bg-slate-100 text-slate-700 hover:bg-slate-200 transition-all">
          4. Phần mềm chạy trên Internet
        </button>
      </div>

      <!-- Tab 1: Phân loại phần mềm -->
      <div id="tab1" class="tab-content space-y-4">
        <div class="p-4 bg-emerald-50/50 rounded-xl border border-emerald-100">
          <h4 class="font-bold text-emerald-900 text-sm md:text-base mb-2">Phân loại phần mềm theo cách chuyển giao sử dụng (SGK trang 15 - 16)</h4>
          <p class="text-xs md:text-sm text-slate-700 leading-relaxed mb-4">
            Để bảo vệ quyền tác giả và kiểm soát việc phân phối, các nhà phát triển lựa chọn các hình thức chuyển giao khác nhau:
          </p>

          <div class="grid md:grid-cols-3 gap-4">
            <div class="bg-white p-4 rounded-xl border border-slate-200 shadow-sm space-y-2">
              <span class="px-2 py-0.5 text-xs font-bold bg-rose-100 text-rose-800 rounded">Thương mại (Commercial)</span>
              <h5 class="font-bold text-slate-800 text-sm">Phần mềm nguồn đóng</h5>
              <p class="text-xs text-slate-600">Được viết ra để bán thu lợi nhuận. Hầu hết ở dạng <strong>mã máy</strong> (.exe, .dll) để chống sao chép và chống sửa đổi trái phép.</p>
              <div class="text-[11px] text-slate-500 bg-slate-50 p-2 rounded">
                <strong>Ví dụ:</strong> MS Windows, MS Office, Adobe Photoshop, AutoCAD, các phần mềm ngân hàng.
              </div>
            </div>

            <div class="bg-white p-4 rounded-xl border border-slate-200 shadow-sm space-y-2">
              <span class="px-2 py-0.5 text-xs font-bold bg-blue-100 text-blue-800 rounded">Tự do (Free Software)</span>
              <h5 class="font-bold text-slate-800 text-sm">Miễn phí sử dụng</h5>
              <p class="text-xs text-slate-600">Người dùng được tự do sử dụng không phải trả phí. Có thể ở dạng mã máy (không mở mã) hoặc có mã nguồn.</p>
              <div class="text-[11px] text-slate-500 bg-slate-50 p-2 rounded">
                <strong>Ví dụ:</strong> Adobe Acrobat Reader (bản đọc PDF mã máy miễn phí), phần mềm gõ Unikey.
              </div>
            </div>

            <div class="bg-white p-4 rounded-xl border border-slate-200 shadow-sm space-y-2">
              <span class="px-2 py-0.5 text-xs font-bold bg-emerald-100 text-emerald-800 rounded">Nguồn mở (Open Source)</span>
              <h5 class="font-bold text-slate-800 text-sm">Cung cấp cả mã nguồn</h5>
              <p class="text-xs text-slate-600">Bắt buộc cung cấp mã nguồn (Source Code), cho phép người dùng tự do đọc, sửa đổi, cải tiến và phân phối lại theo giấy phép.</p>
              <div class="text-[11px] text-slate-500 bg-slate-50 p-2 rounded">
                <strong>Ví dụ:</strong> Hệ điều hành Linux (Ubuntu), Android, LibreOffice, GIMP, Blender, Python, MySQL.
              </div>
            </div>
          </div>

          <div class="mt-4 p-3 bg-amber-50 rounded-lg border border-amber-200 text-xs text-amber-900">
            <strong>💡 Khái niệm FOSS (Free and Open Source Software):</strong> Thuật ngữ chung chỉ các phần mềm vừa miễn phí vừa mở mã nguồn, đảm bảo quyền tự chủ công nghệ tối đa cho người sử dụng.
          </div>
        </div>
      </div>

      <!-- Tab 2: Giấy phép nguồn mở -->
      <div id="tab2" class="tab-content hidden space-y-4">
        <div class="p-4 bg-teal-50/50 rounded-xl border border-teal-100">
          <h4 class="font-bold text-teal-900 text-sm md:text-base mb-2">Giấy phép phần mềm nguồn mở (Open Source License)</h4>
          <p class="text-xs md:text-sm text-slate-700 leading-relaxed mb-4">
            Mâu thuẫn giữa <strong>quyền tác giả (Copyright)</strong> và <strong>quyền sử dụng tự do của cộng đồng</strong> được giải quyết thông qua văn bản pháp lí gọi là <strong>Giấy phép (License)</strong>.
          </p>

          <div class="grid md:grid-cols-2 gap-4">
            <div class="bg-white p-4 rounded-xl border border-emerald-200 shadow-sm space-y-3">
              <div class="flex items-center justify-between">
                <span class="font-bold text-emerald-800 text-sm">Giấy phép GNU GPL (General Public License 3.0)</span>
                <span class="px-2 py-0.5 text-[10px] font-bold bg-emerald-100 text-emerald-800 rounded">Copyleft (Bắt buộc mở mã)</span>
              </div>
              <ul class="text-xs text-slate-700 space-y-2 list-disc list-inside">
                <li>Được tự do sao chép, phân phối (có thể thu phí chuyển giao nhưng phải kèm thông cáo bản quyền gốc).</li>
                <li><strong>Nguyên tắc kế thừa bất biến:</strong> Nếu sửa đổi và phân phối lại, <strong>BẮT BUỘC</strong> phải công bố mã nguồn phần sửa đổi và phải áp dụng chính giấy phép GNU GPL cho sản phẩm phát sinh.</li>
                <li><strong>Miễn trừ bảo hành:</strong> Tác giả gốc không chịu trách nhiệm pháp lí hay bồi thường khi phần mềm có lỗi.</li>
              </ul>
            </div>

            <div class="bg-white p-4 rounded-xl border border-blue-200 shadow-sm space-y-3">
              <div class="flex items-center justify-between">
                <span class="font-bold text-blue-800 text-sm">Giấy phép Apache 2.0 & MIT License</span>
                <span class="px-2 py-0.5 text-[10px] font-bold bg-blue-100 text-blue-800 rounded">Permissive (Linh hoạt)</span>
              </div>
              <ul class="text-xs text-slate-700 space-y-2 list-disc list-inside">
                <li>Cho phép tự do sao chép, sửa đổi và phân phối lại cả mã nguồn lẫn mã nhị phân.</li>
                <li><strong>Quyền đóng mã:</strong> Cho phép lập trình viên hoặc công ty có quyền <strong>ĐÓNG MÃ</strong> phần tính năng mới do mình viết thêm để thương mại hóa thành sản phẩm riêng.</li>
                <li>Chỉ cần giữ nguyên thông cáo bản quyền tác giả ban đầu và tuyên bố miễn trừ bảo hành.</li>
              </ul>
            </div>
          </div>
        </div>
      </div>

      <!-- Tab 3: So sánh Nguồn mở vs Thương mại -->
      <div id="tab3" class="tab-content hidden space-y-4">
        <div class="p-4 bg-slate-50 rounded-xl border border-slate-200">
          <h4 class="font-bold text-slate-900 text-sm md:text-base mb-3">So sánh 4 tiêu chí cốt lõi (Bảng 3.2 SGK Trang 19)</h4>
          <div class="overflow-x-auto">
            <table class="w-full text-xs md:text-sm text-left border-collapse">
              <thead>
                <tr class="bg-emerald-700 text-white">
                  <th class="p-2.5 rounded-tl-lg">Tiêu chí</th>
                  <th class="p-2.5">Phần mềm thương mại (Nguồn đóng)</th>
                  <th class="p-2.5 rounded-tr-lg">Phần mềm nguồn mở (OSS)</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-200 bg-white">
                <tr class="hover:bg-slate-50">
                  <td class="p-2.5 font-bold text-slate-800">1. Chi phí</td>
                  <td class="p-2.5 text-slate-600">Đắt đỏ; phải mua bản quyền cho từng thiết bị hoặc thuê bao hàng năm.</td>
                  <td class="p-2.5 text-emerald-700 font-semibold">Bản quyền 0 đồng; tiết kiệm tối đa ngân sách đầu tư phần mềm.</td>
                </tr>
                <tr class="hover:bg-slate-50">
                  <td class="p-2.5 font-bold text-slate-800">2. Hỗ trợ kĩ thuật</td>
                  <td class="p-2.5 text-emerald-700 font-semibold">Chính hãng, chuyên nghiệp 24/7, có cam kết SLA bồi thường sự cố.</td>
                  <td class="p-2.5 text-slate-600">Chủ yếu dựa vào diễn đàn cộng đồng tự nguyện; không có bảo hành pháp lí.</td>
                </tr>
                <tr class="hover:bg-slate-50">
                  <td class="p-2.5 font-bold text-slate-800">3. Tính minh bạch & An toàn</td>
                  <td class="p-2.5 text-slate-600">Mã đóng bí mật; người dùng không thể kiểm soát có mã độc hay backdoor ngầm.</td>
                  <td class="p-2.5 text-emerald-700 font-semibold">Công khai 100%; hàng triệu lập trình viên toàn cầu cùng rà soát và vá lỗi cực nhanh.</td>
                </tr>
                <tr class="hover:bg-slate-50">
                  <td class="p-2.5 font-bold text-slate-800">4. Sự phụ thuộc nhà cung cấp</td>
                  <td class="p-2.5 text-slate-600">Phụ thuộc hoàn toàn vào một hãng duy nhất; nếu hãng dừng thì khách hàng bế tắc.</td>
                  <td class="p-2.5 text-emerald-700 font-semibold">Độc lập tự do; nếu dự án dừng, cộng đồng hoàn toàn có thể tiếp tục phân nhánh (fork).</td>
                </tr>
              </tbody>
            </table>
          </div>
          <p class="text-xs text-slate-600 mt-3 italic">
            * Kết luận sư phạm: Nguồn mở không thể thay thế hoàn toàn phần mềm thương mại vì các doanh nghiệp tài chính, y tế, ngân hàng luôn cần dịch vụ bảo hành pháp lí chính hãng. Hai mô hình bổ trợ nhau cùng phát triển.
          </p>
        </div>
      </div>

      <!-- Tab 4: Phần mềm chạy trên Internet -->
      <div id="tab4" class="tab-content hidden space-y-4">
        <div class="p-4 bg-blue-50/50 rounded-xl border border-blue-100 space-y-3">
          <h4 class="font-bold text-blue-900 text-sm md:text-base">Phần mềm chạy trên Internet (Web-based application / Cloud SaaS)</h4>
          <p class="text-xs md:text-sm text-slate-700 leading-relaxed">
            Phần mềm được cài đặt và vận hành tập trung trên máy chủ (Server/Cloud) kết nối Internet. Người dùng truy cập sử dụng từ xa thông qua trình duyệt web trên bất kì thiết bị nào mà không cần cài đặt.
          </p>

          <div class="grid sm:grid-cols-2 md:grid-cols-4 gap-3 pt-1">
            <div class="bg-white p-3 rounded-xl border border-slate-200 text-center space-y-1">
              <i class="ph-bold ph-globe text-2xl text-blue-600"></i>
              <div class="font-bold text-xs text-slate-800">Dùng mọi lúc, mọi nơi</div>
              <p class="text-[11px] text-slate-500">Chỉ cần có thiết bị và kết nối Internet là làm việc được ngay.</p>
            </div>
            <div class="bg-white p-3 rounded-xl border border-slate-200 text-center space-y-1">
              <i class="ph-bold ph-hard-drive text-2xl text-emerald-600"></i>
              <div class="font-bold text-xs text-slate-800">Không tốn ổ cứng</div>
              <p class="text-[11px] text-slate-500">Toàn bộ mã và tài liệu được lưu trữ an toàn trên máy chủ đám mây.</p>
            </div>
            <div class="bg-white p-3 rounded-xl border border-slate-200 text-center space-y-1">
              <i class="ph-bold ph-arrows-clockwise text-2xl text-amber-600"></i>
              <div class="font-bold text-xs text-slate-800">Cập nhật tự động</div>
              <p class="text-[11px] text-slate-500">Người dùng luôn được trải nghiệm phiên bản mới nhất không cần cài đặt vá lỗi.</p>
            </div>
            <div class="bg-white p-3 rounded-xl border border-slate-200 text-center space-y-1">
              <i class="ph-bold ph-users-three text-2xl text-purple-600"></i>
              <div class="font-bold text-xs text-slate-800">Cộng tác thời gian thực</div>
              <p class="text-[11px] text-slate-500">Nhiều người cùng mở và chỉnh sửa đồng thời trên cùng một văn bản.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- MỤC 4: SANDBOX THỰC HÀNH ẢO TƯƠNG TÁC -->
    <section class="bg-white rounded-2xl p-6 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-2.5 border-b border-slate-100 pb-3">
        <div class="w-8 h-8 rounded-lg bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">4</div>
        <div>
          <h3 class="text-lg font-bold text-slate-800">Phòng thực hành ảo (Interactive Sandbox)</h3>
          <p class="text-xs text-slate-500">Trải nghiệm tương tác giả lập tính tương thích giấy phép mã nguồn mở và làm việc cộng tác trực tuyến</p>
        </div>
      </div>

      <!-- LAB 1: LICENSE CHECKER -->
      <div class="p-5 rounded-2xl bg-gradient-to-br from-slate-900 to-slate-800 text-white space-y-4 shadow-inner">
        <div class="flex items-center justify-between border-b border-slate-700 pb-3">
          <div class="flex items-center gap-2">
            <i class="ph-bold ph-scales text-xl text-amber-400"></i>
            <span class="font-bold text-sm md:text-base text-amber-400">Lab 1: Giả lập kiểm tra tuân thủ giấy phép GNU GPL 3.0 & Quyền phái sinh</span>
          </div>
          <span class="text-[10px] px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 font-bold">Simulator Pháp lý IT</span>
        </div>

        <p class="text-xs text-slate-300">
          Chọn loại giấy phép của mã nguồn gốc và hành động phân phối bạn dự định thực hiện đối với phần mềm sửa đổi. Hệ thống sẽ phân tích xem hành động đó có hợp pháp hay vi phạm bản quyền:
        </p>

        <div class="grid md:grid-cols-2 gap-4 text-xs">
          <div>
            <label class="block font-bold text-slate-300 mb-1">1. Giấy phép của mã nguồn ban đầu:</label>
            <select id="sel-base-lic" class="w-full bg-slate-800 border border-slate-700 text-white rounded-lg p-2.5 text-xs outline-none focus:border-amber-400">
              <option value="gpl">GNU General Public License 3.0 (GNU GPL v3)</option>
              <option value="mit">MIT License / Apache 2.0</option>
              <option value="prop">Thương mại độc quyền (Commercial Closed Source)</option>
            </select>
          </div>
          <div>
            <label class="block font-bold text-slate-300 mb-1">2. Bạn sửa đổi và muốn phân phối dưới dạng:</label>
            <select id="sel-action" class="w-full bg-slate-800 border border-slate-700 text-white rounded-lg p-2.5 text-xs outline-none focus:border-amber-400">
              <option value="close">Đóng mã nguồn lại để bán độc quyền thương mại</option>
              <option value="open_gpl">Công bố mã nguồn sửa đổi và áp dụng giấy phép GNU GPL v3</option>
              <option value="internal">Sử dụng nội bộ trong gia đình/doanh nghiệp không phân phối ra ngoài</option>
            </select>
          </div>
        </div>

        <button onclick="checkGplLicense()" class="w-full py-2.5 bg-amber-500 hover:bg-amber-400 text-slate-950 font-bold text-xs rounded-xl transition shadow flex items-center justify-center gap-1.5">
          <i class="ph-bold ph-magnifying-glass"></i> Kiểm tra tính hợp pháp & Bản quyền
        </button>

        <div id="license-result" class="hidden p-4 rounded-xl text-xs space-y-1.5 border"></div>
      </div>

      <!-- LAB 2: CLOUD COLLABORATION SIMULATOR -->
      <div class="p-5 rounded-2xl bg-slate-50 border border-slate-200 space-y-4">
        <div class="flex items-center justify-between border-b border-slate-200 pb-3">
          <div class="flex items-center gap-2">
            <i class="ph-bold ph-users-three text-xl text-teal-600"></i>
            <span class="font-bold text-sm md:text-base text-slate-800">Lab 2: Mô phỏng soạn thảo văn bản cộng tác trực tuyến thời gian thực (Google Docs Simulator)</span>
          </div>
          <span class="text-[10px] px-2 py-0.5 rounded bg-teal-100 text-teal-800 font-bold">Cloud Web App</span>
        </div>

        <p class="text-xs text-slate-600">
          Trải nghiệm cách 3 thành viên trong nhóm (Bạn - Xanh lục, Bạn An - Xanh lam, Bạn Bình - Tím) cùng truy cập và chỉnh sửa đồng thời một văn bản Kế hoạch học tập trên nền tảng đám mây:
        </p>

        <!-- Simulated Document Window -->
        <div class="bg-white rounded-xl border border-slate-300 shadow-sm overflow-hidden">
          <!-- Doc Toolbar -->
          <div class="bg-slate-100 px-4 py-2 border-b border-slate-200 flex flex-wrap items-center justify-between gap-2 text-xs">
            <div class="flex items-center gap-2">
              <i class="ph-bold ph-file-doc text-blue-600 text-base"></i>
              <span class="font-bold text-slate-800">Ke_hoach_hoc_tap_to_1.docx (Google Docs)</span>
              <span class="text-[10px] text-slate-400 ml-2">Đã lưu tự động vào Drive</span>
            </div>
            <!-- Online Avatars -->
            <div class="flex items-center -space-x-2">
              <div class="w-7 h-7 rounded-full bg-emerald-500 text-white font-bold flex items-center justify-center text-[10px] border-2 border-white shadow" title="Bạn (Đang online)">Bạn</div>
              <div class="w-7 h-7 rounded-full bg-blue-500 text-white font-bold flex items-center justify-center text-[10px] border-2 border-white shadow" title="Nguyễn Văn An (Đang gõ)">An</div>
              <div class="w-7 h-7 rounded-full bg-purple-500 text-white font-bold flex items-center justify-center text-[10px] border-2 border-white shadow" title="Trần Thị Bình (Đang đọc)">Bình</div>
            </div>
          </div>

          <!-- Document Content Area -->
          <div class="p-6 min-h-[160px] text-xs md:text-sm text-slate-800 space-y-3 font-serif">
            <h4 class="font-bold text-center text-base font-sans text-slate-900 uppercase">Kế hoạch ôn tập Tin học 11 - Nhóm 1</h4>
            <p id="doc-line-1" class="leading-relaxed">
              1. Mục tiêu: Hoàn thành ôn tập Chủ đề 1: Máy tính và xã hội tri thức trước ngày 25/11.
            </p>
            <div class="p-2 rounded bg-blue-50 border border-blue-200 text-xs font-sans flex items-center gap-2">
              <span class="px-1.5 py-0.5 rounded bg-blue-600 text-white font-bold text-[10px]">An đang soạn thảo:</span>
              <span id="an-typing-text" class="text-blue-900 italic">"Phân công: An làm Bài 1, Bình làm Bài 2, Cường làm Bài 3."</span>
              <span class="w-1.5 h-4 bg-blue-600 animate-pulse inline-block"></span>
            </div>
            <div id="user-typed-container" class="p-2 rounded bg-emerald-50 border border-emerald-200 text-xs font-sans flex items-center gap-2">
              <span class="px-1.5 py-0.5 rounded bg-emerald-600 text-white font-bold text-[10px]">Dòng của bạn:</span>
              <input type="text" id="user-doc-input" placeholder="Gõ thêm nội dung của bạn vào tài liệu chung..." class="flex-1 bg-transparent border-none outline-none text-slate-800 font-medium">
              <button onclick="commitUserText()" class="px-3 py-1 bg-emerald-600 hover:bg-emerald-700 text-white font-bold rounded text-xs">Cập nhật</button>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- MỤC 5: HOẠT ĐỘNG LUYỆN TẬP -->
    <section class="bg-white rounded-2xl p-6 border border-slate-200 shadow-sm space-y-4">
      <div class="flex items-center gap-2.5 border-b border-slate-100 pb-3">
        <div class="w-8 h-8 rounded-lg bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">5</div>
        <h3 class="text-lg font-bold text-slate-800">Hoạt động Luyện tập (SGK Trang 20)</h3>
      </div>
      <div class="grid md:grid-cols-2 gap-4">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-slate-800 text-xs md:text-sm flex items-center gap-1.5">
            <span class="w-5 h-5 rounded-full bg-emerald-100 text-emerald-700 flex items-center justify-center text-xs">1</span>
            Luyện tập 1: Thị trường phần mềm thương mại
          </div>
          <p class="text-xs text-slate-600 leading-relaxed">
            Vì sao nói phần mềm thương mại có thị trường riêng mà phần mềm nguồn mở không thể thay thế?
          </p>
          <div class="pt-2 text-xs text-slate-700 bg-white p-3 rounded-lg border border-slate-200">
            <strong>Gợi ý tác giả:</strong> Các doanh nghiệp tài chính, y tế cần bảo hành pháp lí chính hãng và hỗ trợ 24/7 (SLA). Ngoài ra, rất nhiều phần mềm 'đặt hàng' được lập trình may đo riêng cho từng cơ quan mà nguồn mở không có sẵn.
          </div>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-bold text-slate-800 text-xs md:text-sm flex items-center gap-1.5">
            <span class="w-5 h-5 rounded-full bg-emerald-100 text-emerald-700 flex items-center justify-center text-xs">2</span>
            Luyện tập 2: Tình huống máy rút tiền tự động (ATM)
          </div>
          <p class="text-xs text-slate-600 leading-relaxed">
            Phần mềm rút tiền tự động tại cây ATM có phải là phần mềm chạy trên Internet không? Tại sao?
          </p>
          <div class="pt-2 text-xs text-slate-700 bg-white p-3 rounded-lg border border-slate-200">
            <strong>Gợi ý tác giả:</strong> KHÔNG PHẢI. Cây ATM kết nối với máy chủ ngân hàng qua mạng diện rộng riêng biệt (mạng WAN / đường truyền riêng Leased Line bảo mật cao), hoàn toàn KHÔNG CHẠY TRÊN MẠNG INTERNET CÔNG CỘNG vì yêu cầu bảo mật tài chính tối mật.
          </div>
        </div>
      </div>
    </section>

    <!-- MỤC 6: HOẠT ĐỘNG VẬN DỤNG -->
    <section class="bg-white rounded-2xl p-6 border border-slate-200 shadow-sm space-y-4">
      <div class="flex items-center gap-2.5 border-b border-slate-100 pb-3">
        <div class="w-8 h-8 rounded-lg bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">6</div>
        <h3 class="text-lg font-bold text-slate-800">Hoạt động Vận dụng thực tế & Mở rộng (SGK Trang 20)</h3>
      </div>
      <div class="grid md:grid-cols-2 gap-4">
        <div class="p-4 rounded-xl bg-emerald-50/50 border border-emerald-100 space-y-2">
          <div class="font-bold text-emerald-900 text-xs md:text-sm flex items-center gap-1.5">
            <i class="ph-bold ph-palette text-emerald-700"></i> Vận dụng 1: Phần mềm đồ hoạ mã nguồn mở
          </div>
          <p class="text-xs text-slate-700 leading-relaxed">
            Tìm hiểu và đề xuất các phần mềm đồ họa mã nguồn mở miễn phí thay thế Adobe:
          </p>
          <ul class="text-xs text-slate-600 space-y-1 list-disc list-inside">
            <li><strong>Inkscape:</strong> Đồ họa vector chuyên nghiệp thay thế Adobe Illustrator và CorelDraw.</li>
            <li><strong>GIMP:</strong> Biên tập ảnh điểm (bitmap) thay thế Adobe Photoshop.</li>
            <li><strong>Blender:</strong> Tạo hình 3D, kĩ xảo và hoạt hình đỉnh cao thay 3ds Max, Maya.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-teal-50/50 border border-teal-100 space-y-2">
          <div class="font-bold text-teal-900 text-xs md:text-sm flex items-center gap-1.5">
            <i class="ph-bold ph-code text-teal-700"></i> Vận dụng 2: Tính nguồn mở của ngôn ngữ Python
          </div>
          <p class="text-xs text-slate-700 leading-relaxed">
            Ngôn ngữ lập trình Python có phải là phần mềm nguồn mở không?
          </p>
          <div class="text-xs text-slate-600 bg-white p-3 rounded-lg border border-teal-200">
            Python là <strong>nguồn mở 100%</strong> dưới sự quản lí của Python Software Foundation (PSF). Giấy phép PSF License cho phép người dùng tự do sử dụng, chỉnh sửa và nhúng vào cả các sản phẩm thương mại đóng mã mà không bị ép buộc mở mã.
          </div>
        </div>
      </div>
    </section>

    <!-- MỤC 7: ĐÁNH GIÁ KIỂM TRA 3 ĐỊNH DẠNG TRẮC NGHIỆM -->
    <section class="bg-white rounded-2xl p-6 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-2.5 border-b border-slate-100 pb-3">
        <div class="w-8 h-8 rounded-lg bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">7</div>
        <div>
          <h3 class="text-lg font-bold text-slate-800">Kiểm tra đánh giá năng lực (3 định dạng trắc nghiệm GDPT 2018)</h3>
          <p class="text-xs text-slate-500">Đầy đủ 3 định dạng trắc nghiệm theo quy chuẩn Bộ GD&ĐT có chấm điểm tức thì</p>
        </div>
      </div>

      <!-- DẠNG 1: NHIỀU LỰA CHỌN -->
      <div class="space-y-4">
        <div class="flex items-center justify-between">
          <span class="text-xs font-bold uppercase tracking-wider text-emerald-800 bg-emerald-100 px-2.5 py-1 rounded">Phần 1: Trắc nghiệm 4 lựa chọn (Chọn 1 đáp án đúng nhất)</span>
          <span id="d1-score" class="text-xs font-bold text-slate-500">Chưa chấm</span>
        </div>

        <!-- Câu 1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-semibold text-xs md:text-sm text-slate-800">
            <strong>Câu 1 (SBT 3.1):</strong> Phát biểu nào sau đây là SAI khi nói về phần mềm nguồn mở?
          </div>
          <div class="grid sm:grid-cols-2 gap-2 text-xs">
            <label class="p-2 rounded-lg bg-white border border-slate-200 hover:border-emerald-500 cursor-pointer flex items-center gap-2">
              <input type="radio" name="d1_q1" value="A" class="text-emerald-600">
              <span>A. Được tự do sử dụng mà không phải trả phí bản quyền</span>
            </label>
            <label class="p-2 rounded-lg bg-white border border-slate-200 hover:border-emerald-500 cursor-pointer flex items-center gap-2">
              <input type="radio" name="d1_q1" value="B" class="text-emerald-600">
              <span>B. Được sử dụng miễn phí nhưng phải xin phép tác giả trước khi dùng</span>
            </label>
            <label class="p-2 rounded-lg bg-white border border-slate-200 hover:border-emerald-500 cursor-pointer flex items-center gap-2">
              <input type="radio" name="d1_q1" value="C" class="text-emerald-600">
              <span>C. Bắt buộc phải cung cấp kèm theo mã nguồn</span>
            </label>
            <label class="p-2 rounded-lg bg-white border border-slate-200 hover:border-emerald-500 cursor-pointer flex items-center gap-2">
              <input type="radio" name="d1_q1" value="D" class="text-emerald-600">
              <span>D. Được phép sửa đổi, cải tiến và nâng cấp phần mềm</span>
            </label>
          </div>
          <div id="d1_q1_fb" class="text-xs font-medium mt-1 hidden"></div>
        </div>

        <!-- Câu 2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-semibold text-xs md:text-sm text-slate-800">
            <strong>Câu 2 (SBT 3.3):</strong> Điều kiện ràng buộc quan trọng nhất của giấy phép nguồn mở GNU GPL phiên bản 3.0 là gì?
          </div>
          <div class="grid sm:grid-cols-2 gap-2 text-xs">
            <label class="p-2 rounded-lg bg-white border border-slate-200 hover:border-emerald-500 cursor-pointer flex items-center gap-2">
              <input type="radio" name="d1_q2" value="A" class="text-emerald-600">
              <span>A. Không được phép sao chép hay phân phối lại cho người khác</span>
            </label>
            <label class="p-2 rounded-lg bg-white border border-slate-200 hover:border-emerald-500 cursor-pointer flex items-center gap-2">
              <input type="radio" name="d1_q2" value="B" class="text-emerald-600">
              <span>B. Bắt buộc tác giả phải bảo hành trọn đời sản phẩm</span>
            </label>
            <label class="p-2 rounded-lg bg-white border border-slate-200 hover:border-emerald-500 cursor-pointer flex items-center gap-2">
              <input type="radio" name="d1_q2" value="C" class="text-emerald-600">
              <span>C. Sản phẩm sửa đổi phân phối lại bắt buộc phải mở mã nguồn và dùng giấy phép GNU GPL</span>
            </label>
            <label class="p-2 rounded-lg bg-white border border-slate-200 hover:border-emerald-500 cursor-pointer flex items-center gap-2">
              <input type="radio" name="d1_q2" value="D" class="text-emerald-600">
              <span>D. Người dùng có quyền đóng mã sản phẩm sửa đổi để bán độc quyền</span>
            </label>
          </div>
          <div id="d1_q2_fb" class="text-xs font-medium mt-1 hidden"></div>
        </div>

        <!-- Câu 3 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="font-semibold text-xs md:text-sm text-slate-800">
            <strong>Câu 3 (SBT 3.7):</strong> Phát biểu nào sau đây KHÔNG PHẢI là ưu điểm của phần mềm chạy trên Internet?
          </div>
          <div class="grid sm:grid-cols-2 gap-2 text-xs">
            <label class="p-2 rounded-lg bg-white border border-slate-200 hover:border-emerald-500 cursor-pointer flex items-center gap-2">
              <input type="radio" name="d1_q3" value="A" class="text-emerald-600">
              <span>A. Sử dụng được ở mọi lúc, mọi nơi trên nhiều thiết bị khác nhau</span>
            </label>
            <label class="p-2 rounded-lg bg-white border border-slate-200 hover:border-emerald-500 cursor-pointer flex items-center gap-2">
              <input type="radio" name="d1_q3" value="B" class="text-emerald-600">
              <span>B. Hoạt động độc lập hoàn toàn, không phụ thuộc vào kết nối mạng Internet</span>
            </label>
            <label class="p-2 rounded-lg bg-white border border-slate-200 hover:border-emerald-500 cursor-pointer flex items-center gap-2">
              <input type="radio" name="d1_q3" value="C" class="text-emerald-600">
              <span>C. Tiết kiệm dung lượng bộ nhớ và ổ đĩa của máy tính cá nhân</span>
            </label>
            <label class="p-2 rounded-lg bg-white border border-slate-200 hover:border-emerald-500 cursor-pointer flex items-center gap-2">
              <input type="radio" name="d1_q3" value="D" class="text-emerald-600">
              <span>D. Cho phép nhiều người cùng tham gia cộng tác đồng thời trên một tài liệu</span>
            </label>
          </div>
          <div id="d1_q3_fb" class="text-xs font-medium mt-1 hidden"></div>
        </div>

        <button onclick="gradeD1()" class="px-4 py-2 bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-xs rounded-xl transition shadow">
          Nộp bài Phần 1
        </button>
      </div>

      <!-- DẠNG 2: ĐÚNG / SAI -->
      <div class="space-y-4 pt-4 border-t border-slate-200">
        <div class="flex items-center justify-between">
          <span class="text-xs font-bold uppercase tracking-wider text-teal-800 bg-teal-100 px-2.5 py-1 rounded">Phần 2: Trắc nghiệm Đúng / Sai (Quy chuẩn BGD&ĐT)</span>
          <span id="d2-score" class="text-xs font-bold text-slate-500">Chưa chấm</span>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <div class="font-semibold text-xs md:text-sm text-slate-800">
            <strong>Câu 1:</strong> Xét các nhận định sau đây về phần mềm nguồn mở và phần mềm chạy trên Internet:
          </div>

          <div class="space-y-2 text-xs">
            <!-- Ý a -->
            <div class="flex items-center justify-between p-2.5 bg-white rounded-lg border border-slate-200">
              <span class="text-slate-700 flex-1 pr-3">a) Phần mềm mã nguồn mở luôn luôn miễn phí và không ai được phép thu bất kì khoản phí nào khi phân phối.</span>
              <div class="flex items-center gap-3 shrink-0">
                <label class="flex items-center gap-1 cursor-pointer font-bold text-emerald-700"><input type="radio" name="d2_q1_a" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer font-bold text-rose-700"><input type="radio" name="d2_q1_a" value="S"> Sai</label>
              </div>
            </div>
            <!-- Ý b -->
            <div class="flex items-center justify-between p-2.5 bg-white rounded-lg border border-slate-200">
              <span class="text-slate-700 flex-1 pr-3">b) Giấy phép nguồn mở là công cụ pháp lí giải quyết mâu thuẫn giữa quyền tác giả và quyền tự do sử dụng.</span>
              <div class="flex items-center gap-3 shrink-0">
                <label class="flex items-center gap-1 cursor-pointer font-bold text-emerald-700"><input type="radio" name="d2_q1_b" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer font-bold text-rose-700"><input type="radio" name="d2_q1_b" value="S"> Sai</label>
              </div>
            </div>
            <!-- Ý c -->
            <div class="flex items-center justify-between p-2.5 bg-white rounded-lg border border-slate-200">
              <span class="text-slate-700 flex-1 pr-3">c) Hệ điều hành Android trên điện thoại là sản phẩm được phát triển dựa trên nhân Linux mã nguồn mở.</span>
              <div class="flex items-center gap-3 shrink-0">
                <label class="flex items-center gap-1 cursor-pointer font-bold text-emerald-700"><input type="radio" name="d2_q1_c" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer font-bold text-rose-700"><input type="radio" name="d2_q1_c" value="S"> Sai</label>
              </div>
            </div>
            <!-- Ý d -->
            <div class="flex items-center justify-between p-2.5 bg-white rounded-lg border border-slate-200">
              <span class="text-slate-700 flex-1 pr-3">d) Phần mềm rút tiền ATM chạy trên mạng Internet công cộng để kết nối với ngân hàng trung ương.</span>
              <div class="flex items-center gap-3 shrink-0">
                <label class="flex items-center gap-1 cursor-pointer font-bold text-emerald-700"><input type="radio" name="d2_q1_d" value="D"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer font-bold text-rose-700"><input type="radio" name="d2_q1_d" value="S"> Sai</label>
              </div>
            </div>
          </div>
          <div id="d2_q1_fb" class="text-xs font-medium mt-2 hidden"></div>
        </div>

        <button onclick="gradeD2()" class="px-4 py-2 bg-teal-600 hover:bg-teal-700 text-white font-bold text-xs rounded-xl transition shadow">
          Nộp bài Phần 2
        </button>
      </div>

      <!-- DẠNG 3: NỐI CỘT TƯƠNG ỨNG -->
      <div class="space-y-4 pt-4 border-t border-slate-200">
        <div class="flex items-center justify-between">
          <span class="text-xs font-bold uppercase tracking-wider text-amber-800 bg-amber-100 px-2.5 py-1 rounded">Phần 3: Ghép nối tương ứng thuật ngữ & Bản chất</span>
          <span id="match-score" class="text-xs font-bold text-slate-500">0/4 Cặp</span>
        </div>

        <p class="text-xs text-slate-600">Nhấp chọn 1 ô ở cột trái, sau đó nhấp vào ô tương ứng ở cột phải để ghép cặp:</p>

        <div class="grid md:grid-cols-2 gap-4 text-xs">
          <!-- Cột trái -->
          <div class="space-y-2">
            <div data-id="1" class="match-left p-3 rounded-xl bg-slate-100 border border-slate-300 font-bold cursor-pointer hover:bg-slate-200 transition">
              1. Giấy phép GNU GPL 3.0
            </div>
            <div data-id="2" class="match-left p-3 rounded-xl bg-slate-100 border border-slate-300 font-bold cursor-pointer hover:bg-slate-200 transition">
              2. Phần mềm thương mại đóng mã
            </div>
            <div data-id="3" class="match-left p-3 rounded-xl bg-slate-100 border border-slate-300 font-bold cursor-pointer hover:bg-slate-200 transition">
              3. Phần mềm chạy trên Internet
            </div>
            <div data-id="4" class="match-left p-3 rounded-xl bg-slate-100 border border-slate-300 font-bold cursor-pointer hover:bg-slate-200 transition">
              4. Giấy phép Apache / MIT
            </div>
          </div>

          <!-- Cột phải (đã xáo trộn) -->
          <div class="space-y-2">
            <div data-id="3" class="match-right p-3 rounded-xl bg-slate-100 border border-slate-300 cursor-pointer hover:bg-slate-200 transition">
              A. Không tốn dung lượng ổ đĩa, tự động cập nhật và hỗ trợ cộng tác thời gian thực
            </div>
            <div data-id="1" class="match-right p-3 rounded-xl bg-slate-100 border border-slate-300 cursor-pointer hover:bg-slate-200 transition">
              B. Bắt buộc kế thừa tính mở (Copyleft), sản phẩm sửa đổi phải công bố mã nguồn
            </div>
            <div data-id="4" class="match-right p-3 rounded-xl bg-slate-100 border border-slate-300 cursor-pointer hover:bg-slate-200 transition">
              C. Cho phép người sửa đổi có quyền đóng mã phần tính năng mới để thương mại hóa
            </div>
            <div data-id="2" class="match-right p-3 rounded-xl bg-slate-100 border border-slate-300 cursor-pointer hover:bg-slate-200 transition">
              D. Có dịch vụ hỗ trợ kĩ thuật chuyên nghiệp 24/7 và cam kết bồi thường sự cố (SLA)
            </div>
          </div>
        </div>
        <div id="match-feedback" class="text-xs font-bold hidden"></div>
      </div>
    </section>

    <!-- MỤC 8: HƯỚNG DẪN GIẢI CHI TIẾT TOÀN BỘ BÀI TẬP SGK VÀ SBT -->
    <section class="bg-white rounded-2xl p-6 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-2.5 border-b border-slate-100 pb-3">
        <div class="w-8 h-8 rounded-lg bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">8</div>
        <div>
          <h3 class="text-lg font-bold text-slate-800">Hướng dẫn giải chi tiết toàn bộ bài tập SGK & SBT (SBT 3.1 - 3.8)</h3>
          <p class="text-xs text-slate-500">Lời giải chi tiết chuẩn tác giả SGV có nút bật/tắt để học sinh tự đối chiếu sau khi làm bài</p>
        </div>
      </div>

      <!-- SBT Exercises List -->
      <div class="space-y-3">

        <!-- Bài 3.1 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-xs md:text-sm text-slate-800">Bài 3.1 (SBT Trang 10): Nhận định sai về phần mềm nguồn mở</span>
            <button onclick="toggleSbtAnswer('sbt3_1')" class="px-2.5 py-1 text-xs font-bold text-emerald-700 bg-emerald-50 hover:bg-emerald-100 rounded-lg border border-emerald-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-xs text-slate-600">Phát biểu nào sau đây là SAI về phần mềm nguồn mở? (A. Tự do dùng; B. Phải xin phép tác giả trước; C. Kèm mã nguồn; D. Được phép sửa đổi).</p>
          <div id="sbt3_1" class="hidden pt-2 text-xs text-emerald-900 bg-emerald-50 p-3 rounded-lg border border-emerald-200">
            <strong>Đáp án đúng: B.</strong> Phần mềm nguồn mở đã được cấp phép công khai cho toàn thể cộng đồng qua văn bản giấy phép (License). Bất kì ai cũng có quyền tải về sử dụng ngay mà không cần phải viết thư xin phép riêng lẻ từng tác giả.
          </div>
        </div>

        <!-- Bài 3.2 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-xs md:text-sm text-slate-800">Bài 3.2 (SBT Trang 10): Khái niệm giấy phép phần mềm và lí do tuân thủ</span>
            <button onclick="toggleSbtAnswer('sbt3_2')" class="px-2.5 py-1 text-xs font-bold text-emerald-700 bg-emerald-50 hover:bg-emerald-100 rounded-lg border border-emerald-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-xs text-slate-600">Em hiểu thế nào là giấy phép phần mềm? Vì sao cần phải tuân thủ giấy phép?</p>
          <div id="sbt3_2" class="hidden pt-2 text-xs text-emerald-900 bg-emerald-50 p-3 rounded-lg border border-emerald-200 space-y-1">
            <p><strong>Khái niệm:</strong> Giấy phép phần mềm là văn bản pháp lí quy định các quyền hạn, nghĩa vụ và giới hạn mà tác giả cho phép người dùng thực hiện đối với phần mềm và mã nguồn.</p>
            <p><strong>Lí do cần tuân thủ:</strong> (1) Tuân thủ luật Sở hữu trí tuệ; (2) Tôn trọng công sức của tác giả; (3) Tránh bị kiện tụng bồi thường; (4) Giữ gìn sự phát triển bền vững của cộng đồng công nghệ.</p>
          </div>
        </div>

        <!-- Bài 3.3 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-xs md:text-sm text-slate-800">Bài 3.3 (SBT Trang 10): Ràng buộc quan trọng nhất của GNU GPL</span>
            <button onclick="toggleSbtAnswer('sbt3_3')" class="px-2.5 py-1 text-xs font-bold text-emerald-700 bg-emerald-50 hover:bg-emerald-100 rounded-lg border border-emerald-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-xs text-slate-600">Điều kiện ràng buộc quan trọng nhất của giấy phép GNU GPL là gì?</p>
          <div id="sbt3_3" class="hidden pt-2 text-xs text-emerald-900 bg-emerald-50 p-3 rounded-lg border border-emerald-200">
            <strong>Đáp án chuẩn:</strong> Sản phẩm sửa đổi phát sinh phân phối lại <strong>BẮT BUỘC</strong> phải công bố mã nguồn phần sửa đổi và phải sử dụng chính giấy phép GNU GPL (nguyên tắc Copyleft kế thừa tính mở).
          </div>
        </div>

        <!-- Bài 3.4 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-xs md:text-sm text-slate-800">Bài 3.4 (SBT Trang 10): Bảng so sánh 4 tiêu chí giữa thương mại và nguồn mở</span>
            <button onclick="toggleSbtAnswer('sbt3_4')" class="px-2.5 py-1 text-xs font-bold text-emerald-700 bg-emerald-50 hover:bg-emerald-100 rounded-lg border border-emerald-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-xs text-slate-600">Lập bảng so sánh theo 4 tiêu chí: Chi phí, Hỗ trợ kĩ thuật, Tính minh bạch, Sự phụ thuộc nhà cung cấp.</p>
          <div id="sbt3_4" class="hidden pt-2 text-xs text-emerald-900 bg-emerald-50 p-3 rounded-lg border border-emerald-200 space-y-1">
            <p>1. <strong>Chi phí:</strong> Thương mại đắt đỏ; Nguồn mở miễn phí bản quyền (0 đồng).</p>
            <p>2. <strong>Hỗ trợ kĩ thuật:</strong> Thương mại chính hãng 24/7 có bảo hành SLA; Nguồn mở chủ yếu qua diễn đàn cộng đồng tự nguyện.</p>
            <p>3. <strong>Tính minh bạch:</strong> Thương mại đóng mã bí mật; Nguồn mở công khai cho phép rà soát mã độc.</p>
            <p>4. <strong>Sự phụ thuộc:</strong> Thương mại phụ thuộc vào một hãng độc quyền; Nguồn mở hoàn toàn độc lập, không bị kiểm soát.</p>
          </div>
        </div>

        <!-- Bài 3.5 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-xs md:text-sm text-slate-800">Bài 3.5 (SBT Trang 10): Dạng phổ biến nhất của phần mềm chạy trên Internet</span>
            <button onclick="toggleSbtAnswer('sbt3_5')" class="px-2.5 py-1 text-xs font-bold text-emerald-700 bg-emerald-50 hover:bg-emerald-100 rounded-lg border border-emerald-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-xs text-slate-600">Dạng phổ biến nhất của phần mềm chạy trên Internet hiện nay là gì?</p>
          <div id="sbt3_5" class="hidden pt-2 text-xs text-emerald-900 bg-emerald-50 p-3 rounded-lg border border-emerald-200">
            <strong>Đáp án chuẩn:</strong> Phần mềm chạy trên nền web (Web-based application / Software as a Service - SaaS). Người dùng chỉ cần mở trình duyệt web (Chrome, Edge, Firefox, Safari) là có thể sử dụng đầy đủ mọi tính năng.
          </div>
        </div>

        <!-- Bài 3.6 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-xs md:text-sm text-slate-800">Bài 3.6 (SBT Trang 10): Liệt kê 5 phần mềm chạy trên Internet phổ biến</span>
            <button onclick="toggleSbtAnswer('sbt3_6')" class="px-2.5 py-1 text-xs font-bold text-emerald-700 bg-emerald-50 hover:bg-emerald-100 rounded-lg border border-emerald-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-xs text-slate-600">Kể tên ít nhất 5 phần mềm chạy trên Internet mà em hay sử dụng trong học tập và đời sống.</p>
          <div id="sbt3_6" class="hidden pt-2 text-xs text-emerald-900 bg-emerald-50 p-3 rounded-lg border border-emerald-200 space-y-1">
            <p>1. <strong>Google Docs:</strong> Soạn thảo văn bản trực tuyến, tự động sao lưu trên Drive.</p>
            <p>2. <strong>Google Sheets:</strong> Bảng tính trực tuyến tính toán điểm số và quản lí nhóm.</p>
            <p>3. <strong>Canva:</strong> Thiết kế bài thuyết trình, poster, sơ đồ tư duy trực tuyến trên web.</p>
            <p>4. <strong>Zoom / Microsoft Teams:</strong> Phòng học trực tuyến từ xa qua mạng Internet.</p>
            <p>5. <strong>Quizizz / Kahoot:</strong> Nền tảng trò chơi học tập và kiểm tra trắc nghiệm tương tác.</p>
          </div>
        </div>

        <!-- Bài 3.7 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-xs md:text-sm text-slate-800">Bài 3.7 (SBT Trang 10): Nhận định KHÔNG PHẢI ưu điểm của phần mềm trên Internet</span>
            <button onclick="toggleSbtAnswer('sbt3_7')" class="px-2.5 py-1 text-xs font-bold text-emerald-700 bg-emerald-50 hover:bg-emerald-100 rounded-lg border border-emerald-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-xs text-slate-600">Phát biểu nào KHÔNG PHẢI là ưu điểm của phần mềm chạy trên Internet?</p>
          <div id="sbt3_7" class="hidden pt-2 text-xs text-emerald-900 bg-emerald-50 p-3 rounded-lg border border-emerald-200">
            <strong>Đáp án đúng: B.</strong> 'Không phụ thuộc vào điều kiện kĩ thuật mạng và tốc độ kết nối Internet' là SAI. Phần mềm trên Internet bắt buộc phải có mạng ổn định; nếu mất mạng thì người dùng không thể tải trang, lưu trữ hay đồng bộ tài liệu về đám mây.
          </div>
        </div>

        <!-- Bài 3.8 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-xs md:text-sm text-slate-800">Bài 3.8 (SBT Trang 10): Đề xuất 3 phần mềm chỉnh sửa video nguồn mở</span>
            <button onclick="toggleSbtAnswer('sbt3_8')" class="px-2.5 py-1 text-xs font-bold text-emerald-700 bg-emerald-50 hover:bg-emerald-100 rounded-lg border border-emerald-200 transition">
              Xem lời giải
            </button>
          </div>
          <p class="text-xs text-slate-600">Đề xuất 3 phần mềm chỉnh sửa video nguồn mở miễn phí thay thế VideoPad thương mại:</p>
          <div id="sbt3_8" class="hidden pt-2 text-xs text-emerald-900 bg-emerald-50 p-3 rounded-lg border border-emerald-200 space-y-1">
            <p>1. <strong>OpenShot Video Editor:</strong> Giao diện trực quan, dễ dùng cho học sinh, cắt ghép video, chèn âm thanh và xuất file chất lượng 4K hoàn toàn miễn phí.</p>
            <p>2. <strong>Shotcut:</strong> Dựng phim nguồn mở đa nền tảng (Windows, Mac, Linux), hỗ trợ bộ lọc màu sắc và khử rung video chuyên nghiệp.</p>
            <p>3. <strong>Kdenlive:</strong> Trình biên tập video đa rãnh mạnh mẽ của dự án KDE, có nhiều hiệu ứng chuyển cảnh và âm thanh cao cấp (hoặc Blender Video Sequencer).</p>
          </div>
        </div>

      </div>
    </section>

  </main>

  <!-- FOOTER -->
  <footer class="bg-white border-t border-slate-200 py-6 mt-12 text-center text-xs text-slate-500 space-y-1">
    <p class="font-semibold text-slate-700">VietTeach - Hệ sinh thái Học liệu & Bài giảng số GDPT 2018</p>
    <p>Chủ đề 1: Máy tính và xã hội tri thức • Tin học 11 (Bộ sách Kết nối tri thức với cuộc sống)</p>
  </footer>

  <!-- JAVASCRIPT LOGIC -->
  <script>
    // 1. Reading Progress Bar
    window.addEventListener('scroll', () => {
      const winScroll = document.body.scrollTop || document.documentElement.scrollTop;
      const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
      const scrolled = (winScroll / height) * 100;
      const bar = document.getElementById('readProgressBar');
      if (bar) bar.style.width = scrolled + '%';
    });

    // 2. Web Speech API Audio Narration
    let isSpeaking = false;
    let synth = window.speechSynthesis;
    let utterance = null;

    function toggleAudioNarration() {
      if (!synth) {
        alert("Trình duyệt của bạn không hỗ trợ Web Speech API.");
        return;
      }
      if (isSpeaking) {
        synth.cancel();
        isSpeaking = false;
        document.getElementById('audio-text').textContent = "Đọc bài giảng";
        document.getElementById('audio-icon').className = "ph ph-speaker-high text-base text-emerald-600";
      } else {
        const textToRead = "Bài 3. Phần mềm nguồn mở và phần mềm chạy trên Internet. Tin học 11 Kết nối tri thức. Mục 1. Phân loại phần mềm theo cách chuyển giao sử dụng. Phần mềm thương mại là phần mềm để bán, hầu hết là nguồn đóng để bảo vệ bản quyền. Phần mềm tự do cho phép người dùng tự do sử dụng không phải trả phí. Phần mềm nguồn mở cung cấp kèm mã nguồn, cho phép người dùng tự do sửa đổi và cải tiến. Mục 2. Giấy phép phần mềm nguồn mở. Giấy phép GNU GPL quy định sản phẩm sửa đổi phân phối lại bắt buộc phải mở mã nguồn. Giấy phép Apache và MIT cho phép đóng mã phần mới viết. Mục 3. Phần mềm thương mại và nguồn mở bổ trợ cho nhau. Mục 4. Phần mềm chạy trên Internet giúp làm việc mọi lúc mọi nơi và cộng tác nhóm thời gian thực.";
        utterance = new SpeechSynthesisUtterance(textToRead);
        utterance.lang = 'vi-VN';
        utterance.rate = 1.0;

        utterance.onend = function() {
          isSpeaking = false;
          document.getElementById('audio-text').textContent = "Đọc bài giảng";
          document.getElementById('audio-icon').className = "ph ph-speaker-high text-base text-emerald-600";
        };

        synth.speak(utterance);
        isSpeaking = true;
        document.getElementById('audio-text').textContent = "Dừng đọc";
        document.getElementById('audio-icon').className = "ph ph-stop text-base text-rose-600";
      }
    }

    // 3. Tab Switcher
    function switchTab(tabId) {
      document.querySelectorAll('.tab-content').forEach(el => el.classList.add('hidden'));
      document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('tab-active'));
      
      const target = document.getElementById(tabId);
      const btn = document.getElementById('btn-' + tabId);
      if (target) target.classList.remove('hidden');
      if (btn) btn.classList.add('tab-active');
    }

    // 4. Lab 1: License Checker Logic
    function checkGplLicense() {
      const base = document.getElementById('sel-base-lic').value;
      const action = document.getElementById('sel-action').value;
      const res = document.getElementById('license-result');
      res.classList.remove('hidden');

      if (base === 'gpl' && action === 'close') {
        res.className = "p-4 rounded-xl text-xs space-y-1 bg-rose-950/80 border border-rose-500 text-rose-200";
        res.innerHTML = `<strong>❌ VI PHẠM BẢN QUYỀN (LICENSE VIOLATION):</strong><br>
        Giấy phép GNU GPL v3 quy định nguyên tắc <em>Copyleft</em>: Bất kì sản phẩm nào phát triển dựa trên mã nguồn GPL đều <strong>BẮT BUỘC</strong> phải mở mã nguồn và phân phối theo giấy phép GPL. Hành vi đóng mã để bán độc quyền là vi phạm pháp luật sở hữu trí tuệ!`;
      } else if (base === 'gpl' && action === 'open_gpl') {
        res.className = "p-4 rounded-xl text-xs space-y-1 bg-emerald-950/80 border border-emerald-500 text-emerald-200";
        res.innerHTML = `<strong>✅ HỢP PHÁP VÀ ĐÚNG CHUẨN NGUỒN MỞ:</strong><br>
        Tuyệt vời! Bạn đã tuân thủ đúng điều khoản GNU GPL v3. Toàn bộ mã nguồn sửa đổi được công khai để cộng đồng tiếp tục kế thừa và phát triển bền vững.`;
      } else if (base === 'mit' && action === 'close') {
        res.className = "p-4 rounded-xl text-xs space-y-1 bg-blue-950/80 border border-blue-500 text-blue-200";
        res.innerHTML = `<strong>✅ HOÀN TOÀN HỢP PHÁP:</strong><br>
        Giấy phép MIT / Apache 2.0 rất linh hoạt, cho phép bạn được quyền <strong>ĐÓNG MÃ</strong> các tính năng bổ sung của riêng bạn để thương mại hóa thành sản phẩm riêng, chỉ cần giữ nguyên thông cáo bản quyền tác giả ban đầu.`;
      } else if (base === 'prop' && (action === 'open_gpl' || action === 'close')) {
        res.className = "p-4 rounded-xl text-xs space-y-1 bg-rose-950/80 border border-rose-500 text-rose-200";
        res.innerHTML = `<strong>❌ VI PHẠM BẢN QUYỀN NGHIÊM TRỌNG:</strong><br>
        Phần mềm thương mại đóng mã thuộc sở hữu độc quyền của nhà sản xuất. Bạn không được quyền dịch ngược, sao chép hay phân phối lại dưới bất kì hình thức nào nếu không có giấy phép chuyển nhượng bằng văn bản từ chủ sở hữu.`;
      } else {
        res.className = "p-4 rounded-xl text-xs space-y-1 bg-amber-950/80 border border-amber-500 text-amber-200";
        res.innerHTML = `<strong>ℹ️ SỬ DỤNG NỘI BỘ HỢP LỆ:</strong><br>
        Hầu hết các giấy phép đều cho phép chỉnh sửa và chạy thử nghiệm trong phạm vi nội bộ cá nhân hoặc tổ chức khi không phân phối rộng rãi ra công chúng.`;
      }
    }

    // 5. Lab 2: Cloud Doc Interaction
    function commitUserText() {
      const input = document.getElementById('user-doc-input');
      const val = input.value.trim();
      if (!val) return;

      const p = document.createElement('p');
      p.className = "text-xs font-sans text-emerald-800 bg-emerald-50/80 p-1.5 rounded border border-emerald-200";
      p.innerHTML = `<strong>Bạn:</strong> "${val}" <span class="text-[10px] text-slate-400 ml-1">(Vừa cập nhật thời gian thực)</span>`;
      
      const container = document.getElementById('user-typed-container');
      container.parentNode.insertBefore(p, container);
      input.value = "";
    }

    // 6. Chấm điểm Trắc nghiệm Dạng 1
    const d1_answers = {
      d1_q1: "B",
      d1_q2: "C",
      d1_q3: "B"
    };

    const d1_exps = {
      d1_q1: "Phần mềm nguồn mở đã được cấp phép công khai cho toàn thể cộng đồng; người dùng không cần phải xin phép riêng lẻ trước khi dùng.",
      d1_q2: "Nguyên tắc Copyleft bắt buộc sản phẩm sửa đổi phải công bố mã nguồn và dùng cùng giấy phép GNU GPL.",
      d1_q3: "Phần mềm chạy trên Internet bắt buộc phải có kết nối mạng ổn định để truyền nhận dữ liệu."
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
            fb.className = "text-xs mt-1 font-semibold text-emerald-700";
            fb.innerHTML = `✅ Chính xác! ${d1_exps[q]}`;
          }
        } else {
          if (fb) {
            fb.className = "text-xs mt-1 font-semibold text-rose-700";
            fb.innerHTML = `❌ Chưa đúng. Đáp án đúng là <strong>${correct}</strong>. ${d1_exps[q]}`;
          }
        }
      }
      document.getElementById('d1-score').textContent = `Kết quả: ${score}/${Object.keys(d1_answers).length} điểm`;
    }

    // 7. Chấm điểm Trắc nghiệm Dạng 2 (Đúng / Sai)
    const d2_answers = {
      d2_q1_a: "S",
      d2_q1_b: "D",
      d2_q1_c: "D",
      d2_q1_d: "S"
    };

    function gradeD2() {
      let correctCount = 0;
      for (const [id, correct] of Object.entries(d2_answers)) {
        const selected = document.querySelector(`input[name="${id}"]:checked`);
        if (selected && selected.value === correct) {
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
        fb.className = "p-3 rounded-xl text-xs font-bold " + (score === 1.0 ? "bg-emerald-100 text-emerald-800 border border-emerald-300" : "bg-amber-100 text-amber-800 border border-amber-300");
        fb.innerHTML = `Bạn trả lời đúng <strong>${correctCount}/4 ý</strong>. Điểm đạt được theo quy chuẩn BGD&ĐT: <strong>${score} điểm</strong>.<br>
        Giải thích: Ý a) Sai (người phân phối vẫn có quyền thu phí chuyển giao/dịch vụ bảo trì); Ý d) Sai (ATM chạy trên mạng WAN riêng của ngân hàng, không phải Internet công cộng).`;
      }
      document.getElementById('d2-score').textContent = `Điểm Phần 2: ${score} điểm`;
    }

    // 8. Matching Interaction (Phần 3)
    let selectedLeft = null;
    let pairedCount = 0;
    const totalPairs = 4;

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
          leftEl.innerHTML += ' <i class="ph-bold ph-check text-white ml-1"></i>';
          el.classList.add('match-paired');
          el.innerHTML = '<i class="ph-bold ph-check text-white mr-1.5"></i> ' + el.innerHTML;
          pairedCount++;
          document.getElementById('match-score').textContent = `${pairedCount}/${totalPairs} Cặp`;
          selectedLeft = null;

          if (pairedCount === totalPairs) {
            fb.classList.remove('hidden');
            fb.className = "p-3 rounded-xl text-xs font-bold bg-emerald-100 text-emerald-900 border border-emerald-300";
            fb.innerHTML = "🎉 Tuyệt vời! Bạn đã ghép nối chính xác 100% tất cả các cặp kiến thức!";
          }
        } else {
          fb.classList.remove('hidden');
          fb.className = "p-3 rounded-xl text-xs font-bold bg-rose-100 text-rose-900 border border-rose-300";
          fb.innerHTML = "❌ Chưa chính xác, hãy đọc kĩ lại bản chất của giấy phép và thử lại nhé!";
          setTimeout(() => fb.classList.add('hidden'), 2500);
        }
      });
    });

    // 9. Toggle SBT Answers
    function toggleSbtAnswer(id) {
      const el = document.getElementById(id);
      if (el) {
        el.classList.toggle('hidden');
      }
    }
  </script>
</body>
</html>'''

    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"[OK] Đã tạo thành công file HTML tương tác chuẩn GDPT 2018 tại: {out_file}")

if __name__ == "__main__":
    generate_lop11_bai03_html()
