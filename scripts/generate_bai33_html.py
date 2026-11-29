# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 33: Nghề thiết kế đồ hoạ máy tính
Bao gồm đầy đủ 8 mục sư phạm, studio explorer, bài tập ghép cặp, điền khuyết,
trắc nghiệm 3 dạng chuẩn BGD, và Mục 8 chứa toàn bộ 5 bài tập SBT kèm hướng dẫn chi tiết.
"""

import os

def generate_html():
    html_content = '''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Môn Tin học 10 - Bài 33: Nghề thiết kế đồ hoạ máy tính | VietTeach</title>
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
            Bài 33: Nghề thiết kế đồ hoạ máy tính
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
        <i class="ph-duotone ph-paint-brush-broad text-[220px]"></i>
      </div>
      <div class="relative z-10 max-w-2xl space-y-3">
        <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/20 border border-emerald-400/30 text-emerald-300 text-xs font-semibold">
          <i class="ph-fill ph-compass"></i>
          <span>Chủ đề 6: Hướng nghiệp với Tin học</span>
        </div>
        <h2 class="text-2xl md:text-3xl font-extrabold tracking-tight">
          Nghệ thuật Thị giác & Sáng tạo Công nghệ số
        </h2>
        <p class="text-emerald-100/90 text-sm md:text-base leading-relaxed">
          Khám phá không gian nghề nghiệp của chuyên gia thiết kế đồ họa (Graphic Designer, UI/UX Designer, 3D Animator),
          hệ sinh thái công cụ mã nguồn mở và lộ trình tuyển sinh đại học tại Việt Nam.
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
            <p class="text-xs text-slate-500">Chuẩn năng lực định hướng nghề nghiệp theo GDPT 2018</p>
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
            <li>Khái niệm và các lĩnh vực ứng dụng của thiết kế đồ họa máy tính (SBT 33.1).</li>
            <li>Top 5 phần mềm đồ họa miễn phí chất lượng cao: Inkscape, GIMP, Blender, Krita, Canva (SBT 33.2).</li>
            <li>3 tố chất cốt lõi của người làm nghề đồ họa (SBT 33.3).</li>
            <li>Thông tin tuyển sinh: khối thi năng khiếu (H, V) và các trường đại học đào tạo (SBT 33.4, 33.5).</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-teal-50/60 border border-teal-100 space-y-2">
          <div class="flex items-center gap-2 text-teal-800 font-bold text-sm">
            <i class="ph-fill ph-cpu text-base"></i>
            <span>Về năng lực</span>
          </div>
          <ul class="text-xs text-slate-700 space-y-1.5 list-disc list-inside">
            <li>Tự đánh giá mức độ phù hợp của bản thân với ngành sáng tạo thị giác.</li>
            <li>Khai thác và sử dụng các phần mềm đồ họa mã nguồn mở để học tập.</li>
            <li>Tra cứu thông tin thị trường lao động và đề án tuyển sinh đại học.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-amber-50/60 border border-amber-100 space-y-2">
          <div class="flex items-center gap-2 text-amber-800 font-bold text-sm">
            <i class="ph-fill ph-shield-check text-base"></i>
            <span>Về phẩm chất</span>
          </div>
          <ul class="text-xs text-slate-700 space-y-1.5 list-disc list-inside">
            <li>Ý thức tôn trọng bản quyền tác giả và quyền sở hữu trí tuệ tác phẩm số.</li>
            <li>Rèn luyện tư duy thẩm mỹ, tính kiên nhẫn và tinh thần sáng tạo không ngừng.</li>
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
            <h3 class="text-lg font-bold text-slate-900">Khởi động: Sức mạnh của thông điệp thị giác</h3>
            <p class="text-xs text-slate-500">Khám phá vai trò của hình ảnh trong cuộc sống số hiện đại</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-2')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
        <p class="text-sm text-slate-700 leading-relaxed">
          <strong class="text-slate-900 font-semibold">Tình huống thực tế:</strong> Một bức tranh có giá trị bằng cả ngàn lời nói! Khi bạn nhìn vào logo quả táo cắn dở của Apple, biểu tượng chữ "M" màu vàng của McDonald's hay giao diện trực quan của ứng dụng Grab, bạn lập tức nhận ra thương hiệu mà không cần đọc một dòng chữ nào.
        </p>
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 pt-2 text-xs">
          <div class="p-3 bg-white rounded-xl border border-slate-200 space-y-1">
            <span class="font-bold text-emerald-700">Logo & Nhận diện</span>
            <p class="text-slate-500">Tạo dựng cá tính độc nhất cho doanh nghiệp trong tâm trí khách hàng.</p>
          </div>
          <div class="p-3 bg-white rounded-xl border border-slate-200 space-y-1">
            <span class="font-bold text-emerald-700">UI/UX App & Web</span>
            <p class="text-slate-500">Giúp hàng triệu người dùng thao tác dễ dàng chỉ qua vài cái chạm tay.</p>
          </div>
          <div class="p-3 bg-white rounded-xl border border-slate-200 space-y-1">
            <span class="font-bold text-emerald-700">Kỹ xảo & Hoạt hình 3D</span>
            <p class="text-slate-500">Biến những ý tưởng giả tưởng kỳ diệu trên phim ảnh thành hiện thực.</p>
          </div>
        </div>
      </div>

      <!-- Quick Interactive Question -->
      <div class="p-4 rounded-xl bg-emerald-50/50 border border-emerald-100 space-y-3">
        <span class="text-xs font-bold text-emerald-800 uppercase tracking-wider">Câu hỏi tương tác nhanh:</span>
        <p class="text-sm font-semibold text-slate-800">Trong nghề thiết kế đồ hoạ máy tính (SBT 33.5), yếu tố nào sau đây đóng vai trò mang tính quyết định tạo nên một tác phẩm xuất sắc?</p>
        <div class="space-y-2">
          <button onclick="checkWarmupAnswer(this, false)" class="w-full text-left p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-xs text-slate-700 transition">
            A. Một máy tính cấu hình cực mạnh và phần mềm đắt tiền nhất.
          </button>
          <button onclick="checkWarmupAnswer(this, true)" class="w-full text-left p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-xs text-slate-700 transition">
            B. Năng khiếu thẩm mỹ, tư duy sáng tạo và khả năng cảm thụ cái đẹp của người thiết kế.
          </button>
          <button onclick="checkWarmupAnswer(this, false)" class="w-full text-left p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-xs text-slate-700 transition">
            C. Số lượng phím tắt phần mềm mà người đó thuộc lòng.
          </button>
        </div>
        <div id="warmup-feedback" class="hidden text-xs p-3 rounded-lg font-medium"></div>
      </div>
    </section>

    <!-- MỤC 3: KHÁM PHÁ NGHỀ NGHIỆP -->
    <section id="sec-3" class="study-card bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">
            3
          </div>
          <div>
            <h3 class="text-lg font-bold text-slate-900">Khám phá nghề nghiệp: Bản đồ ngành Thiết kế đồ họa</h3>
            <p class="text-xs text-slate-500">Các vị trí công việc và hệ sinh thái ngành công nghiệp sáng tạo</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-3')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <!-- Vị trí 1 -->
        <div class="border border-slate-200 rounded-xl p-5 bg-gradient-to-br from-white to-slate-50 space-y-3">
          <div class="flex items-center gap-2 text-emerald-700 font-bold text-sm">
            <i class="ph-fill ph-tag text-base"></i>
            <span>1. Thiết kế Nhận diện thương hiệu & Bao bì</span>
          </div>
          <p class="text-xs text-slate-600 leading-relaxed">
            Sáng tạo logo, danh thiếp, phong bì thư, tài liệu quảng bá, nhãn mác sản phẩm và hệ thống hướng dẫn quy chuẩn thương hiệu (Brand Guidelines). Đòi hỏi khả năng thấu hiểu tâm lý khách hàng và ý nghĩa màu sắc.
          </p>
        </div>

        <!-- Vị trí 2 -->
        <div class="border border-slate-200 rounded-xl p-5 bg-gradient-to-br from-white to-slate-50 space-y-3">
          <div class="flex items-center gap-2 text-emerald-700 font-bold text-sm">
            <i class="ph-fill ph-device-mobile text-base"></i>
            <span>2. Thiết kế Giao diện & Trải nghiệm (UI/UX Design)</span>
          </div>
          <p class="text-xs text-slate-600 leading-relaxed">
            Thiết kế bố cục màn hình, nút bấm, biểu tượng và luồng tương tác trên trang web hoặc ứng dụng di động. Đây là một trong những ngành nghề có mức thu nhập và nhu cầu tuyển dụng cao nhất trong ngành IT hiện nay.
          </p>
        </div>

        <!-- Vị trí 3 -->
        <div class="border border-slate-200 rounded-xl p-5 bg-gradient-to-br from-white to-slate-50 space-y-3">
          <div class="flex items-center gap-2 text-emerald-700 font-bold text-sm">
            <i class="ph-fill ph-video text-base"></i>
            <span>3. Đồ họa chuyển động (Motion Graphics) & Hoạt hình 3D</span>
          </div>
          <p class="text-xs text-slate-600 leading-relaxed">
            Tạo hiệu ứng hình ảnh chuyển động cho video ca nhạc, trailer quảng cáo, kỹ xảo điện ảnh và nhân vật hoạt hình 3D. Sử dụng các công cụ mạnh mẽ như Blender, After Effects và Maya.
          </p>
        </div>

        <!-- Vị trí 4 -->
        <div class="border border-slate-200 rounded-xl p-5 bg-gradient-to-br from-white to-slate-50 space-y-3">
          <div class="flex items-center gap-2 text-emerald-700 font-bold text-sm">
            <i class="ph-fill ph-game-controller text-base"></i>
            <span>4. Thiết kế Game (Game Concept Art & Assets)</span>
          </div>
          <p class="text-xs text-slate-600 leading-relaxed">
            Vẽ bối cảnh, vũ khí, trang phục, nhân vật và giao diện trò chơi điện tử từ 2D đến 3D. Đòi hỏi trí tưởng tượng phong phú và kỹ năng vẽ kỹ thuật số (Digital Painting) điêu luyện.
          </p>
        </div>
      </div>
    </section>

    <!-- MỤC 4: STUDIO EXPLORER: TOP CÔNG CỤ ĐỒ HỌA MIỄN PHÍ -->
    <section id="sec-4" class="study-card bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center justify-between border-b border-slate-100 pb-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-lg">
            4
          </div>
          <div>
            <h3 class="text-lg font-bold text-slate-900">Khám phá Công cụ: Top 5 Phần mềm Đồ họa Miễn phí</h3>
            <p class="text-xs text-slate-500">Các công cụ mã nguồn mở xuất sắc học sinh có thể tự học ngay tại nhà (SBT 33.2)</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-4')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <!-- Interactive Software Tabs -->
      <div class="border border-slate-200 rounded-2xl overflow-hidden bg-white">
        <div class="flex overflow-x-auto border-b border-slate-200 bg-slate-50 p-2 gap-2">
          <button onclick="selectSoftwareTab('inkscape')" id="tab-btn-inkscape" class="px-3.5 py-1.5 rounded-xl font-bold text-xs bg-emerald-600 text-white transition">
            1. Inkscape (Vector)
          </button>
          <button onclick="selectSoftwareTab('gimp')" id="tab-btn-gimp" class="px-3.5 py-1.5 rounded-xl font-bold text-xs text-slate-600 hover:bg-slate-200 transition">
            2. GIMP (Bitmap)
          </button>
          <button onclick="selectSoftwareTab('blender')" id="tab-btn-blender" class="px-3.5 py-1.5 rounded-xl font-bold text-xs text-slate-600 hover:bg-slate-200 transition">
            3. Blender (3D & VFX)
          </button>
          <button onclick="selectSoftwareTab('krita')" id="tab-btn-krita" class="px-3.5 py-1.5 rounded-xl font-bold text-xs text-slate-600 hover:bg-slate-200 transition">
            4. Krita (Digital Art)
          </button>
          <button onclick="selectSoftwareTab('canva')" id="tab-btn-canva" class="px-3.5 py-1.5 rounded-xl font-bold text-xs text-slate-600 hover:bg-slate-200 transition">
            5. Canva (Online Design)
          </button>
        </div>

        <div id="software-content" class="p-6 space-y-3">
          <div class="flex items-center justify-between">
            <h4 id="soft-title" class="text-base font-bold text-slate-900">Inkscape - Thiết kế đồ hoạ Vector chuyên nghiệp</h4>
            <span id="soft-license" class="px-2.5 py-0.5 rounded-full bg-emerald-100 text-emerald-800 text-[10px] font-bold">Mã nguồn mở (GPL)</span>
          </div>
          <p id="soft-desc" class="text-xs text-slate-600 leading-relaxed">
            Phần mềm thiết kế đồ họa vector hoàn toàn miễn phí, thay thế xứng đáng cho Adobe Illustrator hay CorelDRAW. Hỗ trợ chuẩn định dạng SVG, xử lý các phép toán tập hợp đối tượng (Union, Difference, Intersection) và căn chỉnh hình học chính xác cao.
          </p>
          <div class="p-3 bg-slate-50 rounded-xl border border-slate-200 grid grid-cols-2 gap-3 text-xs">
            <div><strong>Định dạng chính:</strong> <span id="soft-format" class="text-emerald-700 font-mono">.SVG, .PDF, .EPS, .PNG</span></div>
            <div><strong>Ứng dụng tiêu biểu:</strong> <span id="soft-app" class="text-slate-700">Thiết kế logo, biểu tượng icon, poster vector</span></div>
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
            <h3 class="text-lg font-bold text-slate-900">Tương tác: Ghép nối Tác vụ với Công cụ tối ưu</h3>
            <p class="text-xs text-slate-500">Lựa chọn công cụ phù hợp với từng nhiệm vụ thiết kế đồ họa</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-5')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="space-y-4">
        <p class="text-xs text-slate-600">Chọn 1 ô ở <strong>Cột Tác vụ thiết kế</strong> rồi chọn 1 ô ở <strong>Cột Phần mềm chuyên dụng</strong> để ghép cặp:</p>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <!-- Cột Trái -->
          <div class="space-y-2">
            <h4 class="text-xs font-bold text-emerald-800 uppercase tracking-wider">Cột A: Tác vụ thiết kế</h4>
            <div id="match-req-1" onclick="selectMatch('req', 1)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs cursor-pointer transition">
              1. Thiết kế logo vector không bị vỡ hạt khi phóng to
            </div>
            <div id="match-req-2" onclick="selectMatch('req', 2)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs cursor-pointer transition">
              2. Dựng mô hình 3D và làm phim hoạt hình
            </div>
            <div id="match-req-3" onclick="selectMatch('req', 3)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs cursor-pointer transition">
              3. Vẽ minh họa truyện tranh, digital painting chuyên sâu
            </div>
            <div id="match-req-4" onclick="selectMatch('req', 4)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs cursor-pointer transition">
              4. Cắt ghép, chỉnh màu ảnh bitmap chụp từ máy ảnh
            </div>
          </div>

          <!-- Cột Phải -->
          <div class="space-y-2">
            <h4 class="text-xs font-bold text-emerald-800 uppercase tracking-wider">Cột B: Phần mềm tối ưu</h4>
            <div id="match-code-2" onclick="selectMatch('code', 2)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs font-bold text-slate-800 cursor-pointer transition">
              Blender (Bộ công cụ 3D & Animation)
            </div>
            <div id="match-code-4" onclick="selectMatch('code', 4)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs font-bold text-slate-800 cursor-pointer transition">
              GIMP (Chỉnh sửa ảnh Bitmap)
            </div>
            <div id="match-code-1" onclick="selectMatch('code', 1)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs font-bold text-slate-800 cursor-pointer transition">
              Inkscape (Đồ họa Vector)
            </div>
            <div id="match-code-3" onclick="selectMatch('code', 3)" class="p-3 rounded-xl border border-slate-200 hover:border-emerald-500 bg-white text-xs font-bold text-slate-800 cursor-pointer transition">
              Krita (Digital Painting & Concept Art)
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
            <h3 class="text-lg font-bold text-slate-900">Thử thách: Khám phá Khối thi & Tố chất nghề nghiệp</h3>
            <p class="text-xs text-slate-500">Hoàn thành các thông tin tuyển sinh ngành thiết kế đồ họa (SBT 33.3, 33.5)</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-6')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="p-5 rounded-2xl bg-slate-900 text-slate-200 space-y-4 text-xs">
        <p class="text-slate-400"># Điền từ thích hợp vào các ô trống dưới đây:</p>
        
        <div class="space-y-3 leading-loose font-mono">
          <div>
            1. Khối thi năng khiếu vẽ mỹ thuật kết hợp môn Toán và Vật lí là khối 
            <input type="text" id="blank-1" class="w-16 px-2 py-0.5 bg-slate-800 border border-slate-700 rounded text-emerald-400 text-center font-bold" placeholder="mã khối">
            (gồm Toán, Vật lí, Vẽ mỹ thuật).
          </div>
          <div class="pt-2 border-t border-slate-800">
            2. Khối thi kết hợp Ngữ văn với hai bài thi vẽ năng khiếu là khối 
            <input type="text" id="blank-2" class="w-16 px-2 py-0.5 bg-slate-800 border border-slate-700 rounded text-emerald-400 text-center font-bold" placeholder="mã khối">
            (gồm Ngữ văn, Năng khiếu vẽ 1, Năng khiếu vẽ 2).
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
          Câu 1 (SBT 33.2): Trong các phần mềm sau đây, phần mềm nào là công cụ thiết kế đồ hoạ vector mã nguồn mở hoàn toàn miễn phí?
        </p>
        <div class="space-y-2 text-xs">
          <label class="flex items-center gap-2.5 p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer transition">
            <input type="radio" name="q1" value="A" class="text-emerald-600">
            <span>A. Adobe Illustrator.</span>
          </label>
          <label class="flex items-center gap-2.5 p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer transition">
            <input type="radio" name="q1" value="B" class="text-emerald-600">
            <span>B. Inkscape.</span>
          </label>
          <label class="flex items-center gap-2.5 p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer transition">
            <input type="radio" name="q1" value="C" class="text-emerald-600">
            <span>C. CorelDRAW.</span>
          </label>
          <label class="flex items-center gap-2.5 p-3 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer transition">
            <input type="radio" name="q1" value="D" class="text-emerald-600">
            <span>D. AutoCAD.</span>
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
          Câu 2: Xét các nhận định sau về nghề thiết kế đồ họa máy tính:
        </p>
        <div class="space-y-3 text-xs">
          <div class="p-3 bg-white rounded-xl border border-slate-200 flex items-center justify-between">
            <span class="max-w-md">a) Người làm thiết kế đồ họa chỉ cần cài phần mềm tốt là có thể tạo ra sản phẩm đẹp mà không cần năng khiếu thẩm mỹ.</span>
            <div class="flex gap-2">
              <button onclick="setTfAnswer(this, false, true)" class="px-3 py-1 rounded border border-slate-200 hover:bg-emerald-50 text-slate-700 text-xs font-semibold">Đúng</button>
              <button onclick="setTfAnswer(this, false, false)" class="px-3 py-1 rounded border border-slate-200 hover:bg-rose-50 text-slate-700 text-xs font-semibold">Sai</button>
            </div>
          </div>
          <div class="p-3 bg-white rounded-xl border border-slate-200 flex items-center justify-between">
            <span class="max-w-md">b) Thiết kế giao diện và trải nghiệm người dùng (UI/UX) là một mảng chuyên ngành quan trọng của thiết kế đồ họa máy tính.</span>
            <div class="flex gap-2">
              <button onclick="setTfAnswer(this, true, true)" class="px-3 py-1 rounded border border-slate-200 hover:bg-emerald-50 text-slate-700 text-xs font-semibold">Đúng</button>
              <button onclick="setTfAnswer(this, true, false)" class="px-3 py-1 rounded border border-slate-200 hover:bg-rose-50 text-slate-700 text-xs font-semibold">Sai</button>
            </div>
          </div>
          <div class="p-3 bg-white rounded-xl border border-slate-200 flex items-center justify-between">
            <span class="max-w-md">c) Người thiết kế đồ họa được quyền sử dụng tự do mọi hình ảnh tìm kiếm trên Google mà không cần quan tâm đến bản quyền tác giả.</span>
            <div class="flex gap-2">
              <button onclick="setTfAnswer(this, false, true)" class="px-3 py-1 rounded border border-slate-200 hover:bg-emerald-50 text-slate-700 text-xs font-semibold">Đúng</button>
              <button onclick="setTfAnswer(this, false, false)" class="px-3 py-1 rounded border border-slate-200 hover:bg-rose-50 text-slate-700 text-xs font-semibold">Sai</button>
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
          Câu 3 (SBT 33.3): Theo nội dung bài học trong Sách bài tập Tin học 10, có bao nhiêu tố chất cốt lõi quan trọng nhất đối với người làm nghề đồ họa máy tính?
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
            <p class="text-xs text-slate-500">Toàn bộ 5 bài tập SBT Bài 33 (Trang 68 & 146) kèm gợi ý và hướng dẫn chi tiết</p>
          </div>
        </div>
        <button onclick="markSectionComplete('sec-8')" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-emerald-50 text-slate-600 hover:text-emerald-700 transition flex items-center gap-1.5">
          <i class="ph-bold ph-check"></i> Đánh dấu hoàn thành
        </button>
      </div>

      <div class="space-y-4">

        <!-- SBT 33.1 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">33.1</span>
              <span class="font-bold text-sm text-slate-900">Các lĩnh vực công việc cần đến thiết kế đồ hoạ</span>
            </div>
            <button onclick="toggleSbtAnswer(1)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn trả lời
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Em hãy kể những lĩnh vực cần đến thiết kế đồ hoạ trong xã hội hiện đại.</p>
            <div id="sbt-ans-1" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Đáp án chuẩn từ tác giả SBT (Trang 146):</span>
              <ul class="text-slate-600 list-disc list-inside space-y-1">
                <li>Quảng cáo sản phẩm, nhận diện thương hiệu doanh nghiệp (logo, bao bì, poster).</li>
                <li>Thiết kế website và giao diện người dùng phần mềm (UI/UX).</li>
                <li>In ấn, xuất bản sách báo, tạp chí.</li>
                <li>Làm phim hoạt hình 2D/3D và kỹ xảo điện ảnh.</li>
                <li>Thiết kế đồ họa trò chơi điện tử (Game design).</li>
                <li>Làm ảnh nghệ thuật và truyền thông thị giác số.</li>
              </ul>
            </div>
          </div>
        </div>

        <!-- SBT 33.2 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">33.2</span>
              <span class="font-bold text-sm text-slate-900">Top 5 phần mềm thiết kế đồ hoạ miễn phí chất lượng</span>
            </div>
            <button onclick="toggleSbtAnswer(2)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn trả lời
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Trong các phần mềm thiết kế đồ hoạ có nhiều phần mềm thương mại phải trả phí, nhưng cũng có nhiều phần mềm miễn phí, chất lượng rất tốt. Hãy tìm hiểu và đưa ra tên 5 phần mềm đồ hoạ miễn phí được đánh giá tốt.</p>
            <div id="sbt-ans-2" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Đáp án chuẩn từ tác giả SBT (Trang 146):</span>
              <p class="text-slate-600">5 phần mềm thiết kế đồ họa miễn phí được cộng đồng toàn cầu đánh giá rất cao:</p>
              <ul class="text-slate-600 list-disc list-inside space-y-1">
                <li><strong>Inkscape:</strong> Phần mềm đồ hoạ vector mã nguồn mở chuyên nghiệp.</li>
                <li><strong>GIMP:</strong> Công cụ xử lý và biên tập ảnh bitmap đa năng.</li>
                <li><strong>Blender:</strong> Bộ công cụ đồ họa, tạo mô hình 3D và hoạt hình mã nguồn mở hàng đầu thế giới.</li>
                <li><strong>Krita:</strong> Phần mềm vẽ tranh số (digital painting) và vẽ minh họa chuyên sâu.</li>
                <li><strong>Canva / Gravit Designer / Paint.net:</strong> Nền tảng thiết kế trực tuyến tiện lợi cho ấn phẩm truyền thông.</li>
              </ul>
            </div>
          </div>
        </div>

        <!-- SBT 33.3 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">33.3</span>
              <span class="font-bold text-sm text-slate-900">3 tố chất quan trọng nhất của người làm đồ hoạ máy tính</span>
            </div>
            <button onclick="toggleSbtAnswer(3)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn trả lời
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Em hãy chỉ ra 3 tố chất quan trọng nhất đối với người làm đồ hoạ máy tính.</p>
            <div id="sbt-ans-3" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Đáp án chuẩn từ tác giả SBT (Trang 146):</span>
              <ol class="text-slate-600 list-decimal list-inside space-y-1">
                <li><strong>Có năng khiếu vẽ và cảm thụ thẩm mỹ:</strong> Khả năng phác thảo ý tưởng, mắt nhìn bố cục và phối hợp màu sắc hài hòa.</li>
                <li><strong>Có kĩ năng sử dụng tốt phần mềm đồ hoạ:</strong> Làm chủ công nghệ và các công cụ kỹ thuật số.</li>
                <li><strong>Sáng tạo:</strong> Tư duy đột phá, luôn tìm tòi phong cách mới và giải pháp thị giác độc đáo.</li>
              </ol>
            </div>
          </div>
        </div>

        <!-- SBT 33.4 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">33.4</span>
              <span class="font-bold text-sm text-slate-900">Các cơ sở đào tạo đại học chuyên ngành thiết kế đồ hoạ</span>
            </div>
            <button onclick="toggleSbtAnswer(4)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn trả lời
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Em hãy tìm hiểu về các trường đại học, cao đẳng có dạy chuyên ngành thiết kế đồ hoạ ở khu vực miền Bắc, miền Trung hoặc miền Nam tương ứng với nơi em sinh sống.</p>
            <div id="sbt-ans-4" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Đáp án chuẩn từ tác giả SBT (Trang 146):</span>
              <ul class="text-slate-600 list-disc list-inside space-y-1">
                <li><strong>Miền Bắc:</strong> ĐH Mỹ thuật Việt Nam, ĐH Kiến trúc Hà Nội, ĐH Mỹ thuật Công nghiệp, ĐH FPT, ĐH Sư phạm Nghệ thuật Trung ương, ĐH Công nghệ Thông tin và Truyền thông (ĐH Thái Nguyên), Học viện Công nghệ BCVT.</li>
                <li><strong>Miền Trung:</strong> ĐH Kiến trúc Đà Nẵng, ĐH Nghệ thuật (ĐH Huế), ĐH Bách khoa (ĐH Đà Nẵng), ĐH Duy Tân.</li>
                <li><strong>Miền Nam:</strong> ĐH Kiến trúc TP.HCM, ĐH Mỹ thuật TP.HCM, ĐH Sư phạm Kỹ thuật TP.HCM, ĐH Công nghệ TP.HCM (HUTECH), ĐH Tôn Đức Thắng, ĐH RMIT Việt Nam.</li>
              </ul>
            </div>
          </div>
        </div>

        <!-- SBT 33.5 -->
        <div class="border border-slate-200 rounded-xl overflow-hidden bg-slate-50/50">
          <div class="p-4 flex items-center justify-between bg-white border-b border-slate-200">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 font-bold text-xs flex items-center justify-center">33.5</span>
              <span class="font-bold text-sm text-slate-900">Các khối thi tuyển sinh năng khiếu vẽ mỹ thuật</span>
            </div>
            <button onclick="toggleSbtAnswer(5)" class="px-3 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-semibold flex items-center gap-1 transition">
              <i class="ph-bold ph-eye"></i> Xem hướng dẫn trả lời
            </button>
          </div>
          <div class="p-4 text-xs text-slate-700 space-y-2">
            <p><strong>Đề bài:</strong> Phân tích vai trò của phần mềm và năng khiếu vẽ trong ngành đồ họa. Liệt kê các khối thi đại học có yêu cầu môn thi năng khiếu vẽ mỹ thuật.</p>
            <div id="sbt-ans-5" class="hidden mt-3 p-4 bg-white rounded-xl border border-emerald-200 space-y-2">
              <span class="text-[11px] font-bold uppercase text-emerald-800 tracking-wider">Đáp án chuẩn từ tác giả SBT (Trang 146):</span>
              <p class="text-slate-600">Phần mềm đồ hoạ chỉ đóng vai trò công cụ thực hiện. Năng khiếu thẩm mỹ và tư duy sáng tạo mới đóng vai trò quyết định để tạo nên những sản phẩm xuất sắc.</p>
              <p class="text-slate-600 font-semibold pt-1">Các khối thi tuyển sinh năng khiếu mỹ thuật:</p>
              <ul class="text-slate-600 list-disc list-inside space-y-1">
                <li><strong>Khối V:</strong> V00 (Toán, Lí, Vẽ mỹ thuật), V01 (Toán, Văn, Vẽ mỹ thuật), V02 (Vẽ mỹ thuật, Toán, Tiếng Anh), V03, V05, V06.</li>
                <li><strong>Khối H:</strong> H00 (Toán, Văn, Vẽ năng khiếu), H01 (Toán, Văn, Vẽ mỹ thuật), H02 (Toán, Vẽ hình hoạ, Vẽ trang trí màu), H03, H04 (Toán, Anh, Vẽ), H05, H06, H07, H08.</li>
              </ul>
            </div>
          </div>
        </div>

      </div>
    </section>

    <!-- LESSON NAVIGATION -->
    <div class="flex items-center justify-between pt-6 border-t border-slate-200">
      <a href="bai-32-on-tap-lap-trinh-python.html" class="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-xs font-semibold text-slate-700 transition">
        <i class="ph-bold ph-arrow-left"></i>
        <span>Bài 32: Ôn tập Python</span>
      </a>
      <a href="bai-34-nghe-phat-trien-phan-mem.html" class="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-xs font-semibold text-white shadow-md shadow-emerald-600/20 transition">
        <span>Bài 34: Nghề phát triển phần mềm</span>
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
        fb.innerHTML = '<strong>Chính xác!</strong> Phần mềm chỉ là phương tiện kỹ thuật; tư duy thẩm mỹ và sự sáng tạo mới là linh hồn tạo nên sản phẩm đồ họa xuất sắc.';
        markSectionComplete('sec-2');
      } else {
        fb.classList.add('bg-rose-100', 'text-rose-800');
        fb.innerHTML = '<strong>Chưa chính xác!</strong> Phần mềm hay máy tính dù mạnh đến đâu cũng không thể thay thế được mắt nhìn thẩm mỹ và khả năng sáng tạo của con người.';
      }
    }

    // Software Explorer Data
    const softData = {
      inkscape: {
        title: 'Inkscape - Thiết kế đồ hoạ Vector chuyên nghiệp',
        license: 'Mã nguồn mở (GPL)',
        desc: 'Phần mềm thiết kế đồ họa vector hoàn toàn miễn phí, thay thế xứng đáng cho Adobe Illustrator hay CorelDRAW. Hỗ trợ chuẩn định dạng SVG, xử lý các phép toán tập hợp đối tượng (Union, Difference, Intersection) và căn chỉnh hình học chính xác cao.',
        format: '.SVG, .PDF, .EPS, .PNG',
        app: 'Thiết kế logo, biểu tượng icon, poster vector'
      },
      gimp: {
        title: 'GIMP - Xử lý và chỉnh sửa ảnh Bitmap đa năng',
        license: 'Mã nguồn mở (GPL)',
        desc: 'Phần mềm biên tập hình ảnh raster mạnh mẽ tương tự Adobe Photoshop. Hỗ trợ đầy đủ các tính năng nâng cao như hệ thống layer, mặt nạ mask, bộ lọc màu, tách nền và phục chế ảnh nghệ thuật.',
        format: '.XCF, .JPG, .PNG, .TIFF',
        app: 'Chỉnh sửa ảnh chụp, phục chế ảnh cũ, làm ảnh nghệ thuật'
      },
      blender: {
        title: 'Blender - Bộ công cụ 3D & Kỹ xảo hoạt hình toàn năng',
        license: 'Mã nguồn mở (GPL)',
        desc: 'Bộ công cụ đồ họa 3D mã nguồn mở mạnh mẽ nhất thế giới hiện nay, bao gồm toàn bộ quy trình: dựng hình (modeling), gắn xương (rigging), diễn hoạt (animation), mô phỏng vật lý và dựng kỹ xảo điện ảnh VFX.',
        format: '.BLEND, .OBJ, .FBX, .MP4',
        app: 'Làm phim hoạt hình 3D, kỹ xảo điện ảnh, tạo mô hình game'
      },
      krita: {
        title: 'Krita - Hội họa kỹ thuật số & Vẽ minh họa truyện tranh',
        license: 'Mã nguồn mở (GPL)',
        desc: 'Phần mềm chuyên biệt dành cho các họa sĩ số và vẽ truyện tranh. Cung cấp bộ cọ vẽ (brush engine) tự nhiên cực kỳ phong phú, hỗ trợ bảng vẽ cảm ứng áp lực và tính năng tạo khung hoạt hình 2D từng khung hình.',
        format: '.KRA, .PSD, .PNG, .GIF',
        app: 'Vẽ minh họa sách, vẽ truyện tranh manga, digital concept art'
      },
      canva: {
        title: 'Canva - Nền tảng thiết kế đồ họa trực tuyến',
        license: 'Freemium (Có bản miễn phí rất tốt)',
        desc: 'Nền tảng trực tuyến giúp người dùng không chuyên tạo ra các ấn phẩm truyền thông đẹp mắt trong tích tắc nhờ hàng triệu mẫu giao diện thiết kế sẵn, biểu tượng và hình ảnh bản quyền.',
        format: 'Trực tuyến trên trình duyệt web, xuất .PNG, .PDF, .MP4',
        app: 'Thiết kế slide bài thuyết trình, thiệp chúc mừng, banner mạng xã hội'
      }
    };

    function selectSoftwareTab(id) {
      document.querySelectorAll('[id^="tab-btn-"]').forEach(btn => {
        btn.classList.remove('bg-emerald-600', 'text-white');
        btn.classList.add('text-slate-600', 'hover:bg-slate-200');
      });
      const activeBtn = document.getElementById(`tab-btn-${id}`);
      activeBtn.classList.remove('text-slate-600', 'hover:bg-slate-200');
      activeBtn.classList.add('bg-emerald-600', 'text-white');

      const data = softData[id];
      document.getElementById('soft-title').innerText = data.title;
      document.getElementById('soft-license').innerText = data.license;
      document.getElementById('soft-desc').innerText = data.desc;
      document.getElementById('soft-format').innerText = data.format;
      document.getElementById('soft-app').innerText = data.app;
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
          status.innerHTML = `<strong>Chính xác!</strong> Đã ghép đúng tác vụ số ${selectedReq}.`;
          document.getElementById(`match-req-${selectedReq}`).classList.add('opacity-40', 'pointer-events-none');
          document.getElementById(`match-code-${selectedCode}`).classList.add('opacity-40', 'pointer-events-none');
          correctMatches++;
          if (correctMatches === 4) {
            status.innerHTML = `<strong>Xuất sắc!</strong> Bạn đã nắm vững các công cụ thiết kế đồ họa tương ứng với từng tác vụ!`;
            markSectionComplete('sec-5');
          }
        } else {
          status.classList.add('bg-rose-100', 'text-rose-800');
          status.innerHTML = `<strong>Chưa đúng!</strong> Vui lòng chọn lại phần mềm phù hợp hơn.`;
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

      const isB1 = (b1 === 'V00' || b1 === 'V');
      const isB2 = (b2 === 'H00' || b2 === 'H');

      if (isB1 && isB2) {
        res.innerHTML = '<span class="text-emerald-400">Chính xác 100%! (Khối V00: Toán, Lí, Vẽ; Khối H00: Văn, Năng khiếu vẽ 1 & 2)</span>';
        markSectionComplete('sec-6');
      } else {
        res.innerHTML = '<span class="text-rose-400">Chưa chính xác! Gợi ý: hai khối năng khiếu mỹ thuật quen thuộc là khối V00 và H00.</span>';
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
        fb.innerHTML = '<span class="text-emerald-600 font-bold">Chính xác! Inkscape là phần mềm thiết kế đồ hoạ vector mã nguồn mở hoàn toàn miễn phí.</span>';
        markSectionComplete('sec-7');
      } else {
        fb.innerHTML = '<span class="text-rose-600 font-bold">Chưa đúng! Adobe Illustrator và CorelDRAW là phần mềm thương mại trả phí bản quyền.</span>';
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
      if (val === '3') {
        fb.innerHTML = '<span class="text-emerald-600 font-bold">Chính xác! 3 tố chất cốt lõi: 1) Có năng khiếu thẩm mỹ, 2) Kỹ năng sử dụng phần mềm, 3) Tính sáng tạo.</span>';
        markSectionComplete('sec-7');
      } else {
        fb.innerHTML = '<span class="text-rose-600 font-bold">Chưa đúng! Gợi ý: Đọc lại câu hỏi 33.3 trong Sách bài tập.</span>';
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
    output_path = os.path.join(output_dir, "bai-33-nghe-thiet-ke-do-hoa-may-tinh.html")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Da tao thanh cong file HTML tai: {output_path}")

if __name__ == "__main__":
    generate_html()
