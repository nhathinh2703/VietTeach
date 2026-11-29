# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 8: Mạng máy tính trong cuộc sống hiện đại
Bao gồm đầy đủ 8 mục sư phạm theo quy chuẩn VietTeach, bộ phân loại công nghệ tương tác,
trình mô phỏng IP Camera thông minh (IoT Simulator), trắc nghiệm 3 dạng chuẩn BGD,
và Mục 8 chứa toàn bộ 10 bài tập SBT kèm lời giải chính thức và phân tích sư phạm chuyên sâu.
"""

import os

def generate_html():
    html_content = '''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Môn Tin học 10 - Bài 8: Mạng máy tính trong cuộc sống hiện đại | VietTeach</title>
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
          Tin học 10 • Chủ đề 2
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
      <div id="readProgressBar" class="bg-emerald-600 h-1 transition-all duration-150" style="width: 0%"></div>
    </div>
  </header>

  <!-- HERO SECTION -->
  <section class="bg-gradient-to-br from-emerald-900 via-teal-800 to-slate-900 text-white py-12 px-4 shadow-inner">
    <div class="max-w-5xl mx-auto">
      <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/20 text-emerald-300 border border-emerald-400/30 text-xs font-bold uppercase tracking-wider mb-3">
        <i class="ph-fill ph-broadcast"></i> Chủ đề 2: Mạng máy tính và Internet
      </div>
      <h1 class="text-2xl md:text-4xl font-extrabold tracking-tight leading-tight">
        Bài 8: Mạng máy tính trong cuộc sống hiện đại
      </h1>
      <p class="text-emerald-100/90 text-sm md:text-base mt-2 max-w-3xl leading-relaxed">
        Khám phá bản chất của mạng LAN, WAN và mạng toàn cầu Internet; làm chủ hai đột phá công nghệ định hình kỷ nguyên số: 
        <strong class="text-white">Điện toán đám mây (Cloud Computing)</strong> và <strong class="text-white">Internet vạn vật (IoT)</strong>.
      </p>

      <!-- Meta Info & Download Action -->
      <div class="flex flex-wrap items-center justify-between gap-4 mt-6 pt-6 border-t border-emerald-700/60 text-xs">
        <div class="flex items-center gap-4 text-emerald-200">
          <span class="flex items-center gap-1.5"><i class="ph ph-clock"></i> 2 tiết (90 phút)</span>
          <span class="flex items-center gap-1.5"><i class="ph ph-book-open"></i> KNTT Lớp 10</span>
          <span class="flex items-center gap-1.5"><i class="ph ph-check-circle"></i> Chuẩn CV 5512</span>
        </div>
        <div class="flex items-center gap-2">
          <a href="bai-08-mang-may-tinh-trong-cuoc-song-hien-dai.docx" download class="inline-flex items-center gap-1.5 bg-white/10 hover:bg-white/20 text-white font-semibold px-3 py-1.5 rounded-lg border border-white/20 transition">
            <i class="ph-bold ph-file-doc text-sm text-emerald-300"></i> Tải Giáo án Word
          </a>
          <a href="bai-08-mang-may-tinh-trong-cuoc-song-hien-dai.pptx" download class="inline-flex items-center gap-1.5 bg-amber-500 hover:bg-amber-600 text-slate-900 font-bold px-3 py-1.5 rounded-lg shadow-sm transition">
            <i class="ph-bold ph-file-ppt text-sm"></i> Tải PowerPoint 16:9
          </a>
        </div>
      </div>
    </div>
  </section>

  <!-- QUICK NAVIGATION PILLS -->
  <nav class="sticky top-14 z-40 bg-white border-b border-slate-200 shadow-sm overflow-x-auto py-2.5 px-4">
    <div class="max-w-5xl mx-auto flex items-center gap-2 text-xs font-semibold whitespace-nowrap">
      <a href="#section-1" class="px-3 py-1.5 rounded-lg text-slate-600 hover:bg-slate-100 hover:text-emerald-700 transition">1. Mục tiêu</a>
      <a href="#section-2" class="px-3 py-1.5 rounded-lg text-slate-600 hover:bg-slate-100 hover:text-emerald-700 transition">2. Khởi động</a>
      <a href="#section-3" class="px-3 py-1.5 rounded-lg text-slate-600 hover:bg-slate-100 hover:text-emerald-700 transition">3. Khám phá</a>
      <a href="#section-4" class="px-3 py-1.5 rounded-lg text-slate-600 hover:bg-slate-100 hover:text-emerald-700 transition">4. Thực hành & IoT Simulator</a>
      <a href="#section-5" class="px-3 py-1.5 rounded-lg text-slate-600 hover:bg-slate-100 hover:text-emerald-700 transition">5. Trắc nghiệm GDPT</a>
      <a href="#section-6" class="px-3 py-1.5 rounded-lg text-slate-600 hover:bg-slate-100 hover:text-emerald-700 transition">6. Vận dụng</a>
      <a href="#section-7" class="px-3 py-1.5 rounded-lg text-slate-600 hover:bg-slate-100 hover:text-emerald-700 transition">7. Ghi nhớ</a>
      <a href="#section-8" class="px-3 py-1.5 rounded-lg bg-emerald-50 text-emerald-800 border border-emerald-300 font-bold hover:bg-emerald-100 transition flex items-center gap-1">
        <i class="ph-fill ph-star text-amber-500"></i> 8. Bài tập SBT (10 bài)
      </a>
    </div>
  </nav>

  <!-- MAIN LESSON BODY -->
  <main class="max-w-5xl mx-auto px-4 py-8 flex-1 space-y-12">

    <!-- MỤC 1: MỤC TIÊU CẦN ĐẠT -->
    <section id="section-1" class="scroll-mt-28">
      <div class="flex items-center gap-2.5 mb-4">
        <span class="w-8 h-8 rounded-lg bg-emerald-100 text-emerald-800 flex items-center justify-center font-bold text-sm">1</span>
        <h2 class="text-xl font-bold text-slate-900">Mục tiêu bài học (Yêu cầu cần đạt)</h2>
      </div>
      <div class="grid md:grid-cols-3 gap-4">
        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm study-card">
          <div class="w-8 h-8 rounded-lg bg-teal-50 text-teal-700 flex items-center justify-center mb-3">
            <i class="ph-bold ph-brain text-lg"></i>
          </div>
          <h3 class="font-bold text-slate-900 text-sm mb-2">Về Kiến thức</h3>
          <ul class="text-xs text-slate-600 space-y-2 leading-relaxed">
            <li>• Phân biệt mạng cục bộ (LAN) và mạng diện rộng (WAN) theo quy mô, kết nối và sở hữu.</li>
            <li>• Hiểu bản chất Internet là mạng WAN toàn cầu phi tập trung, không có chủ sở hữu duy nhất.</li>
            <li>• Nắm vững khái niệm, ưu điểm của Điện toán đám mây và các mô hình dịch vụ SaaS, PaaS, IaaS.</li>
            <li>• Nắm vững khái niệm IoT và cấu trúc 3 lớp của thiết bị thông minh.</li>
          </ul>
        </div>
        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm study-card">
          <div class="w-8 h-8 rounded-lg bg-blue-50 text-blue-700 flex items-center justify-center mb-3">
            <i class="ph-bold ph-gear-six text-lg"></i>
          </div>
          <h3 class="font-bold text-slate-900 text-sm mb-2">Về Năng lực</h3>
          <ul class="text-xs text-slate-600 space-y-2 leading-relaxed">
            <li>• <strong>NLa:</strong> Nhận diện đúng thành phần mạng, sử dụng an toàn dịch vụ lưu trữ đám mây.</li>
            <li>• <strong>NLc:</strong> Đánh giá giải pháp công nghệ số (chuyển đổi từ camera analog sang IP Camera).</li>
            <li>• <strong>NLe:</strong> Khai thác hiệu quả ứng dụng cộng tác đám mây (Google Drive, Docs, Zalo) khi làm việc nhóm.</li>
          </ul>
        </div>
        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm study-card">
          <div class="w-8 h-8 rounded-lg bg-amber-50 text-amber-700 flex items-center justify-center mb-3">
            <i class="ph-bold ph-shield-check text-lg"></i>
          </div>
          <h3 class="font-bold text-slate-900 text-sm mb-2">Về Phẩm chất</h3>
          <ul class="text-xs text-slate-600 space-y-2 leading-relaxed">
            <li>• <strong>Chăm chỉ:</strong> Tích cực nghiên cứu tài liệu, giải quyết bài toán tình huống thực tế.</li>
            <li>• <strong>Trách nhiệm:</strong> Ý thức bảo vệ dữ liệu cá nhân, mật khẩu tài khoản khi dùng mạng công cộng.</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- MỤC 2: KHỞI ĐỘNG -->
    <section id="section-2" class="scroll-mt-28">
      <div class="flex items-center gap-2.5 mb-4">
        <span class="w-8 h-8 rounded-lg bg-emerald-100 text-emerald-800 flex items-center justify-center font-bold text-sm">2</span>
        <h2 class="text-xl font-bold text-slate-900">Khởi động: Một buổi sáng số hóa trong thời đại kết nối</h2>
      </div>
      <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <div class="p-4 rounded-xl bg-slate-50 border-l-4 border-emerald-600 text-sm leading-relaxed text-slate-700">
          <p class="font-semibold text-slate-900 mb-1 flex items-center gap-1.5">
            <i class="ph-fill ph-lightbulb text-amber-500"></i> Tình huống thực tế:
          </p>
          "Sáng sớm, bạn Nam thức dậy nhờ chuông báo thức điện thoại. Nam mở ứng dụng thời tiết để xem hôm nay có mưa không trước khi đi học, nhắn tin vào nhóm Zalo lớp để hỏi bài, và bố Nam mở điện thoại xem camera trước cổng thấy bác bưu tá vừa để gói hàng vào thùng thư."
        </div>
        <div>
          <p class="font-bold text-sm text-slate-900 mb-3">
            ❓ Câu hỏi suy ngẫm: Những hành động quen thuộc trên đang vận hành dựa trên những công nghệ mạng và dịch vụ số nào?
          </p>
          <div class="grid sm:grid-cols-2 gap-2 text-xs">
            <button onclick="checkWarmup(1)" class="warmup-btn text-left p-3 rounded-xl border border-slate-200 hover:border-emerald-500 hover:bg-emerald-50/50 transition">
              A. Chỉ sử dụng sóng phát thanh truyền hình và mạng nhắn tin viễn thông SMS thông thường.
            </button>
            <button onclick="checkWarmup(2)" class="warmup-btn text-left p-3 rounded-xl border border-slate-200 hover:border-emerald-500 hover:bg-emerald-50/50 transition">
              B. Mạng cục bộ Wi-Fi (LAN), Mạng Internet (WAN), Điện toán đám mây (Cloud) và Thiết bị thông minh (IoT).
            </button>
            <button onclick="checkWarmup(3)" class="warmup-btn text-left p-3 rounded-xl border border-slate-200 hover:border-emerald-500 hover:bg-emerald-50/50 transition">
              C. Toàn bộ dữ liệu chỉ lưu trữ cục bộ trong ổ đĩa cứng của máy tính để bàn ở nhà Nam.
            </button>
            <button onclick="checkWarmup(4)" class="warmup-btn text-left p-3 rounded-xl border border-slate-200 hover:border-emerald-500 hover:bg-emerald-50/50 transition">
              D. Chỉ cần một sợi dây cáp mạng nối trực tiếp giữa hai chiếc điện thoại với nhau.
            </button>
          </div>
          <div id="warmupFeedback" class="hidden mt-3 p-3 rounded-xl text-xs font-medium"></div>
        </div>
      </div>
    </section>

    <!-- MỤC 3: KHÁM PHÁ KIẾN THỨC -->
    <section id="section-3" class="scroll-mt-28 space-y-6">
      <div class="flex items-center gap-2.5 mb-2">
        <span class="w-8 h-8 rounded-lg bg-emerald-100 text-emerald-800 flex items-center justify-center font-bold text-sm">3</span>
        <h2 class="text-xl font-bold text-slate-900">Khám phá tri thức cốt lõi</h2>
      </div>

      <!-- 3.1 Mạng LAN và WAN -->
      <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <h3 class="text-base font-bold text-emerald-800 flex items-center gap-2">
          <i class="ph-bold ph-arrows-split"></i> 3.1. Phân biệt Mạng cục bộ (LAN) và Mạng diện rộng (WAN)
        </h3>
        <p class="text-xs text-slate-600 leading-relaxed">
          Mạng máy tính là một tập hợp các máy tính hoặc thiết bị xử lý thông tin được liên kết với nhau bằng cáp mạng hoặc sóng không dây để trao đổi dữ liệu.
        </p>

        <!-- Comparison Table -->
        <div class="overflow-x-auto">
          <table class="w-full text-left border-collapse text-xs">
            <thead>
              <tr class="bg-slate-100 text-slate-800 border-b border-slate-200 font-bold">
                <th class="p-3">Tiêu chí so sánh</th>
                <th class="p-3 text-emerald-800 bg-emerald-50/60">Mạng cục bộ (LAN)</th>
                <th class="p-3 text-blue-800 bg-blue-50/60">Mạng diện rộng (WAN)</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-100">
              <tr>
                <td class="p-3 font-semibold text-slate-700">Quy mô địa lý</td>
                <td class="p-3 text-slate-600 bg-emerald-50/30">Nhỏ hẹp: trong một phòng, một tầng, một tòa nhà, gia đình hoặc trường học.</td>
                <td class="p-3 text-slate-600 bg-blue-50/30">Rộng lớn: liên quận huyện, tỉnh thành, xuyên quốc gia hoặc toàn cầu.</td>
              </tr>
              <tr>
                <td class="p-3 font-semibold text-slate-700">Phương thức kết nối</td>
                <td class="p-3 text-slate-600 bg-emerald-50/30">Cáp xoắn đôi (UTP), cáp quang nội bộ hoặc sóng vô tuyến không dây (WLAN/Wi-Fi).</td>
                <td class="p-3 text-slate-600 bg-blue-50/30">Nhiều mạng LAN liên kết với nhau qua các hệ thống viễn thông trung gian (cáp quang biển, vệ tinh).</td>
              </tr>
              <tr>
                <td class="p-3 font-semibold text-slate-700">Quyền sở hữu</td>
                <td class="p-3 text-slate-600 bg-emerald-50/30">Thuộc quyền quản lý của một cá nhân, trường học, cơ quan hoặc tổ chức cụ thể.</td>
                <td class="p-3 text-slate-600 bg-blue-50/30">Chia sẻ hạ tầng nhiều nhà mạng viễn thông; không thuộc sở hữu độc quyền của một cá nhân.</td>
              </tr>
              <tr>
                <td class="p-3 font-semibold text-slate-700">Tốc độ & Băng thông</td>
                <td class="p-3 text-slate-600 bg-emerald-50/30">Rất cao (100 Mbps - 10 Gbps), độ trễ cực thấp, đường truyền rất ổn định.</td>
                <td class="p-3 text-slate-600 bg-blue-50/30">Tốc độ và độ ổn định phụ thuộc vào các trạm viễn thông trung gian; độ trễ cao hơn LAN.</td>
              </tr>
            </tbody>
          </table>
        </div>

        <!-- Callout: Case study 8.2 -->
        <div class="p-4 rounded-xl bg-teal-50 border border-teal-200 text-xs text-teal-900 leading-relaxed">
          <strong class="font-bold flex items-center gap-1 mb-1"><i class="ph-fill ph-info"></i> Tình huống 2 phòng máy thực hành (SBT 8.2):</strong>
          Nếu kết nối 2 phòng máy cạnh nhau qua một Switch/HUB dùng dây cáp nội bộ -> Tạo thành một <strong>mạng LAN lớn hơn</strong>.<br>
          Nếu mỗi phòng kết nối độc lập ra Internet và truyền nhận dữ liệu cho nhau qua Internet -> Tạo thành một <strong>mạng WAN</strong>.
        </div>
      </div>

      <!-- 3.2 Bản chất Internet -->
      <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <h3 class="text-base font-bold text-emerald-800 flex items-center gap-2">
          <i class="ph-bold ph-globe"></i> 3.2. Bản chất Mạng toàn cầu Internet & Quản trị mạng mở
        </h3>
        <div class="grid md:grid-cols-2 gap-4 text-xs leading-relaxed">
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <h4 class="font-bold text-slate-900 text-sm flex items-center gap-1.5 text-emerald-700">
              <i class="ph-bold ph-shield-check"></i> Không có chủ sở hữu duy nhất
            </h4>
            <p class="text-slate-600">
              Internet là một mạng diện rộng (WAN) có quy mô toàn cầu. Không có bất kỳ quốc gia nào (kể cả Mỹ) hay tổ chức nào làm chủ sở hữu Internet.
            </p>
            <p class="text-slate-600">
              Mọi tổ chức và cá nhân trên khắp hành tinh tham gia vào Internet hoàn toàn trên tinh thần <strong>tự nguyện</strong>, cùng tuân thủ bộ quy tắc truyền thông mở (giao thức TCP/IP).
            </p>
          </div>
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <h4 class="font-bold text-slate-900 text-sm flex items-center gap-1.5 text-blue-700">
              <i class="ph-bold ph-plugs-connected"></i> Điều phối kỹ thuật & Kết nối qua ISP
            </h4>
            <p class="text-slate-600">
              Internet có các tổ chức điều phối chính sách và tiêu chuẩn kỹ thuật phi lợi nhuận như:
              <strong>ICANN</strong> (phân bổ tên miền và địa chỉ IP) và <strong>IETF</strong> (chuẩn hóa các giao thức).
            </p>
            <p class="text-slate-600">
              Để kết nối vào Internet, người dùng và doanh nghiệp ký hợp đồng thuê bao đường truyền với các <strong>Nhà cung cấp dịch vụ Internet (ISP)</strong> như VNPT, Viettel, FPT.
            </p>
          </div>
        </div>
      </div>

      <!-- 3.3 Điện toán đám mây -->
      <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <h3 class="text-base font-bold text-emerald-800 flex items-center gap-2">
          <i class="ph-bold ph-cloud"></i> 3.3. Điện toán đám mây (Cloud Computing) - Mô hình thuê bao tiện ích
        </h3>
        <p class="text-xs text-slate-600 leading-relaxed">
          <strong>Điện toán đám mây</strong> là mô hình cung cấp các tài nguyên máy tính (phần mềm, kho lưu trữ, năng lực tính toán) qua Internet dưới hình thức thuê bao dịch vụ. Người dùng chỉ cần thiết bị kết nối mạng là có thể sử dụng từ xa mà không cần tự mua máy chủ hay cài đặt phức tạp.
        </p>

        <!-- 3 Layers of Cloud -->
        <div class="grid sm:grid-cols-3 gap-3 text-xs">
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 study-card">
            <span class="bg-emerald-100 text-emerald-800 font-bold px-2 py-0.5 rounded text-[10px] inline-block mb-2">Tầng 1</span>
            <h4 class="font-bold text-slate-900 mb-1">SaaS (Phần mềm dịch vụ)</h4>
            <p class="text-slate-600 mb-2">Người dùng sử dụng trực tiếp ứng dụng trên máy chủ đám mây qua trình duyệt hoặc app.</p>
            <p class="text-[11px] font-mono text-emerald-700 bg-emerald-50/80 p-2 rounded">Gmail, Google Docs, Office 365, Canva, Zalo call</p>
          </div>
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 study-card">
            <span class="bg-blue-100 text-blue-800 font-bold px-2 py-0.5 rounded text-[10px] inline-block mb-2">Tầng 2</span>
            <h4 class="font-bold text-slate-900 mb-1">PaaS (Nền tảng dịch vụ)</h4>
            <p class="text-slate-600 mb-2">Cung cấp môi trường máy chủ và bộ công cụ để lập trình viên triển khai phần mềm.</p>
            <p class="text-[11px] font-mono text-blue-700 bg-blue-50/80 p-2 rounded">Google App Engine, Firebase, Microsoft Azure App</p>
          </div>
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 study-card">
            <span class="bg-amber-100 text-amber-800 font-bold px-2 py-0.5 rounded text-[10px] inline-block mb-2">Tầng 3</span>
            <h4 class="font-bold text-slate-900 mb-1">IaaS (Hạ tầng dịch vụ)</h4>
            <p class="text-slate-600 mb-2">Cho thuê máy chủ ảo (VPS), ổ đĩa lưu trữ lớn và mạng kết nối thô.</p>
            <p class="text-[11px] font-mono text-amber-700 bg-amber-50/80 p-2 rounded">Amazon AWS EC2, Google Cloud Compute, Azure VMs</p>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-amber-50 border border-amber-200 text-xs text-amber-900 leading-relaxed">
          <strong class="font-bold flex items-center gap-1 mb-1"><i class="ph-fill ph-lightbulb"></i> Bài học mở rộng (SBT 8.4 & 8.5):</strong>
          • <strong>Web-mail (Gmail)</strong> là dịch vụ đám mây vì ta thuê bao phần mềm và dung lượng lưu trữ trên máy chủ Google.<br>
          • <strong>Gọi điện miễn phí qua Zalo, Messenger, Viber</strong> là dịch vụ đám mây vì dữ liệu thoại/video chạy qua máy chủ đám mây của nhà cung cấp theo mô hình miễn phí (Freemium). Ngược lại, đọc báo mạng chỉ là xem dữ liệu web; SMS nhắn tin viễn thông không dùng đám mây.
        </div>
      </div>

      <!-- 3.4 Internet vạn vật (IoT) -->
      <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <h3 class="text-base font-bold text-emerald-800 flex items-center gap-2">
          <i class="ph-bold ph-cpu"></i> 3.4. Internet vạn vật (Internet of Things - IoT)
        </h3>
        <p class="text-xs text-slate-600 leading-relaxed">
          <strong>Internet vạn vật (IoT)</strong> là mạng kết nối máy tính và các thiết bị thông minh nhằm <strong>tự động thu thập và xử lý dữ liệu diện rộng</strong>.
        </p>

        <!-- 3 Layers Diagram -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
          <h4 class="font-bold text-xs text-slate-800 mb-3 text-center uppercase tracking-wider">Cấu trúc 3 thành phần của một hệ sinh thái IoT</h4>
          <div class="grid md:grid-cols-3 gap-3 text-center text-xs">
            <div class="bg-white p-4 rounded-xl border border-slate-200 shadow-sm">
              <div class="w-10 h-10 mx-auto rounded-full bg-emerald-100 text-emerald-700 flex items-center justify-center text-lg mb-2">
                <i class="ph-bold ph-eye"></i>
              </div>
              <h5 class="font-bold text-slate-900">1. Cảm biến thông minh</h5>
              <p class="text-slate-500 mt-1 text-[11px]">Thu nhận hình ảnh, âm thanh, nhiệt độ, độ ẩm, chấn động địa chấn...</p>
            </div>
            <div class="bg-white p-4 rounded-xl border border-slate-200 shadow-sm">
              <div class="w-10 h-10 mx-auto rounded-full bg-blue-100 text-blue-700 flex items-center justify-center text-lg mb-2">
                <i class="ph-bold ph-circuit-board"></i>
              </div>
              <h5 class="font-bold text-slate-900">2. Vi xử lý & AI</h5>
              <p class="text-slate-500 mt-1 text-[11px]">Số hóa tín hiệu, phân tích hình ảnh, phát hiện chuyển động có ý nghĩa...</p>
            </div>
            <div class="bg-white p-4 rounded-xl border border-slate-200 shadow-sm">
              <div class="w-10 h-10 mx-auto rounded-full bg-amber-100 text-amber-700 flex items-center justify-center text-lg mb-2">
                <i class="ph-bold ph-broadcast"></i>
              </div>
              <h5 class="font-bold text-slate-900">3. Kết nối mạng & Hành động</h5>
              <p class="text-slate-500 mt-1 text-[11px]">Gửi cảnh báo tức thì về smartphone, điều khiển từ xa, đồng bộ đám mây...</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- MỤC 4: THỰC HÀNH & TRÌNH MÔ PHỎNG TƯƠNG TÁC -->
    <section id="section-4" class="scroll-mt-28 space-y-6">
      <div class="flex items-center gap-2.5 mb-2">
        <span class="w-8 h-8 rounded-lg bg-emerald-100 text-emerald-800 flex items-center justify-center font-bold text-sm">4</span>
        <h2 class="text-xl font-bold text-slate-900">Thực hành mô phỏng & Thí nghiệm số</h2>
      </div>

      <!-- Lab 1: Interactive Classifier -->
      <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <div class="flex items-center justify-between">
          <h3 class="text-sm font-bold text-slate-900 flex items-center gap-2">
            <i class="ph-bold ph-squares-four text-emerald-600"></i> Lab 1: Phân loại công nghệ (Kéo / Chọn vào đúng nhóm)
          </h3>
          <span id="classifierScore" class="text-xs font-bold text-emerald-700 bg-emerald-50 px-2.5 py-1 rounded-full border border-emerald-200">
            Chưa chấm điểm
          </span>
        </div>
        <p class="text-xs text-slate-600">
          Hãy chọn danh mục công nghệ thích hợp cho từng đối tượng bên dưới:
        </p>

        <div class="grid sm:grid-cols-2 gap-3 text-xs" id="classifierContainer">
          <!-- Item 1 -->
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 flex items-center justify-between gap-2">
            <span class="font-medium text-slate-800">1. Mạng Wi-Fi trong phòng học của lớp</span>
            <select id="clf-1" class="border border-slate-300 rounded-lg p-1 text-xs bg-white focus:ring-1 focus:ring-emerald-500">
              <option value="">-- Chọn nhóm --</option>
              <option value="LAN">Mạng LAN</option>
              <option value="WAN">Mạng WAN</option>
              <option value="Cloud">Điện toán đám mây</option>
              <option value="IoT">Internet vạn vật (IoT)</option>
            </select>
          </div>
          <!-- Item 2 -->
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 flex items-center justify-between gap-2">
            <span class="font-medium text-slate-800">2. Hộp thư điện tử Gmail của Google</span>
            <select id="clf-2" class="border border-slate-300 rounded-lg p-1 text-xs bg-white focus:ring-1 focus:ring-emerald-500">
              <option value="">-- Chọn nhóm --</option>
              <option value="LAN">Mạng LAN</option>
              <option value="WAN">Mạng WAN</option>
              <option value="Cloud">Điện toán đám mây</option>
              <option value="IoT">Internet vạn vật (IoT)</option>
            </select>
          </div>
          <!-- Item 3 -->
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 flex items-center justify-between gap-2">
            <span class="font-medium text-slate-800">3. Camera an ninh Wi-Fi tự báo động kẻ đột nhập</span>
            <select id="clf-3" class="border border-slate-300 rounded-lg p-1 text-xs bg-white focus:ring-1 focus:ring-emerald-500">
              <option value="">-- Chọn nhóm --</option>
              <option value="LAN">Mạng LAN</option>
              <option value="WAN">Mạng WAN</option>
              <option value="Cloud">Điện toán đám mây</option>
              <option value="IoT">Internet vạn vật (IoT)</option>
            </select>
          </div>
          <!-- Item 4 -->
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 flex items-center justify-between gap-2">
            <span class="font-medium text-slate-800">4. Mạng viễn thông kết nối các chi nhánh ngân hàng</span>
            <select id="clf-4" class="border border-slate-300 rounded-lg p-1 text-xs bg-white focus:ring-1 focus:ring-emerald-500">
              <option value="">-- Chọn nhóm --</option>
              <option value="LAN">Mạng LAN</option>
              <option value="WAN">Mạng WAN</option>
              <option value="Cloud">Điện toán đám mây</option>
              <option value="IoT">Internet vạn vật (IoT)</option>
            </select>
          </div>
          <!-- Item 5 -->
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 flex items-center justify-between gap-2">
            <span class="font-medium text-slate-800">5. Ứng dụng đặt xe Grab / Xanh SM</span>
            <select id="clf-5" class="border border-slate-300 rounded-lg p-1 text-xs bg-white focus:ring-1 focus:ring-emerald-500">
              <option value="">-- Chọn nhóm --</option>
              <option value="LAN">Mạng LAN</option>
              <option value="WAN">Mạng WAN</option>
              <option value="Cloud">Điện toán đám mây</option>
              <option value="IoT">Internet vạn vật (IoT)</option>
            </select>
          </div>
          <!-- Item 6 -->
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 flex items-center justify-between gap-2">
            <span class="font-medium text-slate-800">6. Cảm biến địa chấn cảnh báo sớm sóng thần</span>
            <select id="clf-6" class="border border-slate-300 rounded-lg p-1 text-xs bg-white focus:ring-1 focus:ring-emerald-500">
              <option value="">-- Chọn nhóm --</option>
              <option value="LAN">Mạng LAN</option>
              <option value="WAN">Mạng WAN</option>
              <option value="Cloud">Điện toán đám mây</option>
              <option value="IoT">Internet vạn vật (IoT)</option>
            </select>
          </div>
        </div>

        <div class="flex items-center gap-3 pt-2">
          <button onclick="checkClassifier()" class="bg-emerald-600 hover:bg-emerald-700 text-white font-bold px-4 py-2 rounded-xl text-xs shadow-sm transition flex items-center gap-1.5">
            <i class="ph-bold ph-check"></i> Kiểm tra kết quả
          </button>
          <button onclick="resetClassifier()" class="bg-slate-100 hover:bg-slate-200 text-slate-700 font-semibold px-4 py-2 rounded-xl text-xs transition">
            Làm lại
          </button>
        </div>
      </div>

      <!-- Lab 2: Interactive IP Camera IoT Simulator -->
      <div class="bg-slate-900 text-white p-6 rounded-2xl shadow-xl space-y-5">
        <div class="flex items-center justify-between border-b border-slate-800 pb-3">
          <div class="flex items-center gap-2">
            <span class="w-3 h-3 rounded-full bg-emerald-400 animate-pulse"></span>
            <h3 class="text-sm font-bold text-white tracking-wide">
              Lab 2: Trình giả lập cơ chế hoạt động của IP Camera thông minh (IoT Simulator)
            </h3>
          </div>
          <span class="text-[11px] font-mono text-emerald-400 bg-emerald-950 px-2 py-0.5 rounded border border-emerald-800">
            SBT 8.7 Case Study
          </span>
        </div>

        <div class="grid md:grid-cols-2 gap-5">
          <!-- Camera Feed & Lens Simulator -->
          <div class="space-y-3">
            <div class="relative bg-slate-950 rounded-xl border border-slate-800 h-52 flex flex-col items-center justify-center p-4 overflow-hidden">
              <div id="camScanEffect" class="absolute inset-0 bg-gradient-to-b from-transparent via-emerald-500/10 to-transparent pointer-events-none opacity-50"></div>
              
              <!-- Camera Status Icon -->
              <div id="camIcon" class="w-16 h-16 rounded-full bg-slate-800 text-slate-400 flex items-center justify-center text-3xl mb-2 transition-all duration-300">
                <i class="ph-bold ph-webcam"></i>
              </div>
              <p id="camStatusText" class="text-xs font-mono text-slate-400 text-center">
                CHẾ ĐỘ TĨNH: Không có chuyển động.<br>Cảm biến ngủ tiết kiệm bộ nhớ (0 KB/s).
              </p>

              <!-- Live Badge -->
              <span class="absolute top-3 left-3 bg-red-600/90 text-white text-[10px] font-bold px-2 py-0.5 rounded-full flex items-center gap-1 font-mono">
                <i class="ph-fill ph-circle text-[8px] animate-ping"></i> LIVE 1080P
              </span>
              <span id="camStorageUsage" class="absolute top-3 right-3 text-[10px] font-mono text-slate-400">
                Thẻ nhớ: 2/5 clips
              </span>
            </div>

            <!-- Action Trigger -->
            <button onclick="triggerMotion()" id="motionBtn" class="w-full bg-gradient-to-r from-amber-500 to-amber-600 hover:from-amber-600 hover:to-amber-700 text-slate-950 font-bold py-2.5 px-4 rounded-xl text-xs shadow-md transition flex items-center justify-center gap-2">
              <i class="ph-bold ph-person-simple-walk text-base"></i> Mô phỏng: Có người lạ bước qua ống kính!
            </button>
          </div>

          <!-- Phone Notification & Event Log -->
          <div class="bg-slate-950 p-4 rounded-xl border border-slate-800 flex flex-col justify-between">
            <div>
              <div class="flex items-center justify-between text-xs font-mono text-slate-400 mb-2 border-b border-slate-800 pb-2">
                <span>Smartphone Chủ nhà (App IoT)</span>
                <span class="text-emerald-400">Online Wi-Fi/4G</span>
              </div>

              <!-- Push Notification Box -->
              <div id="phoneAlertBox" class="hidden mb-3 p-3 rounded-lg bg-red-950/80 border border-red-700 text-red-200 text-xs animate-bounce">
                <div class="flex items-center gap-2 font-bold text-red-400">
                  <i class="ph-bold ph-bell-ringing"></i> CẢNH BÁO XÂM NHẬP (Push Alert)
                </div>
                <p class="mt-1 text-[11px] leading-tight">
                  Phát hiện chuyển động lúc <span id="alertTime"></span>! Video ngắn 15s đã được lưu vào thẻ nhớ và đồng bộ đám mây.
                </p>
              </div>

              <!-- Recorded Clips List -->
              <div class="space-y-1.5">
                <p class="text-[11px] font-semibold text-slate-400">Danh sách clip sự kiện đã ghi:</p>
                <div id="clipList" class="space-y-1 font-mono text-[11px] max-h-28 overflow-y-auto pr-1">
                  <div class="text-slate-500 p-1.5 rounded bg-slate-900">Clip_001_07h30.mp4 (Bác đưa thư)</div>
                  <div class="text-slate-500 p-1.5 rounded bg-slate-900">Clip_002_08h15.mp4 (Nam đi học)</div>
                </div>
              </div>
            </div>

            <p class="text-[10px] text-slate-500 mt-3 pt-2 border-t border-slate-800 leading-tight">
              💡 <em>Ưu điểm IoT:</em> Khác với camera analog ghi liên tục 24/7 gây lãng phí bộ nhớ, IP Camera chỉ ghi clip khi phát hiện sự kiện động và cảnh báo đẩy ngay lập tức.
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- MỤC 5: TRẮC NGHIỆM CHUẨN GDPT 2018 (3 DẠNG) -->
    <section id="section-5" class="scroll-mt-28 space-y-6">
      <div class="flex items-center justify-between mb-2">
        <div class="flex items-center gap-2.5">
          <span class="w-8 h-8 rounded-lg bg-emerald-100 text-emerald-800 flex items-center justify-center font-bold text-sm">5</span>
          <h2 class="text-xl font-bold text-slate-900">Hệ thống Trắc nghiệm khách quan (Chuẩn GDPT 2018)</h2>
        </div>
        <span id="quizScoreBadge" class="text-xs font-bold px-3 py-1 bg-slate-100 text-slate-700 rounded-full border border-slate-200">
          Chưa làm bài
        </span>
      </div>

      <!-- DẠNG 1: TRẮC NGHIỆM NHIỀU LỰA CHỌN -->
      <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-5">
        <h3 class="text-sm font-bold text-emerald-800 uppercase tracking-wider border-b border-slate-100 pb-2">
          Phần 1: Trắc nghiệm nhiều lựa chọn (4 phương án chọn 1)
        </h3>

        <!-- Câu 1 -->
        <div class="space-y-2 text-xs">
          <p class="font-bold text-slate-900 text-sm">
            Câu 1: Phát biểu nào sau đây là CHÍNH XÁC NHẤT về phạm vi địa lý của mạng cục bộ (LAN)?
          </p>
          <div class="grid sm:grid-cols-2 gap-2">
            <button onclick="answerQ1('A')" class="q1-btn p-3 rounded-xl border border-slate-200 text-left hover:bg-slate-50 transition">
              A. Bắt buộc các máy tính phải đặt trong cùng một phòng.
            </button>
            <button onclick="answerQ1('B')" class="q1-btn p-3 rounded-xl border border-slate-200 text-left hover:bg-slate-50 transition">
              B. Kết nối các máy tính trong một quy mô địa lý nhỏ (phòng, nhà, cơ quan, trường học).
            </button>
            <button onclick="answerQ1('C')" class="q1-btn p-3 rounded-xl border border-slate-200 text-left hover:bg-slate-50 transition">
              C. Chỉ có thể kết nối bằng dây cáp tín hiệu, không thể dùng sóng không dây.
            </button>
            <button onclick="answerQ1('D')" class="q1-btn p-3 rounded-xl border border-slate-200 text-left hover:bg-slate-50 transition">
              D. Phải có quy mô kết nối xuyên các thành phố hoặc quốc gia.
            </button>
          </div>
          <div id="q1Feedback" class="hidden p-3 rounded-xl font-medium mt-1"></div>
        </div>

        <!-- Câu 2 -->
        <div class="space-y-2 text-xs pt-3 border-t border-slate-100">
          <p class="font-bold text-slate-900 text-sm">
            Câu 2: Phát biểu nào sau đây là ĐÚNG về quyền quản lý và chủ sở hữu mạng Internet?
          </p>
          <div class="grid sm:grid-cols-2 gap-2">
            <button onclick="answerQ2('A')" class="q2-btn p-3 rounded-xl border border-slate-200 text-left hover:bg-slate-50 transition">
              A. Internet thuộc quyền sở hữu của Chính phủ Mỹ vì có tiền thân từ ARPANET.
            </button>
            <button onclick="answerQ2('B')" class="q2-btn p-3 rounded-xl border border-slate-200 text-left hover:bg-slate-50 transition">
              B. Internet do Liên Hợp Quốc quản lý và trực tiếp cấp phép cho từng cá nhân.
            </button>
            <button onclick="answerQ2('C')" class="q2-btn p-3 rounded-xl border border-slate-200 text-left hover:bg-slate-50 transition">
              C. Internet không có chủ sở hữu duy nhất; vận hành qua các tổ chức điều phối mở (ICANN, IETF) và kết nối qua các ISP.
            </button>
            <button onclick="answerQ2('D')" class="q2-btn p-3 rounded-xl border border-slate-200 text-left hover:bg-slate-50 transition">
              D. Internet phát triển tự phát hoàn toàn không theo bất kỳ quy chuẩn giao thức kỹ thuật nào.
            </button>
          </div>
          <div id="q2Feedback" class="hidden p-3 rounded-xl font-medium mt-1"></div>
        </div>
      </div>

      <!-- DẠNG 2: TRẮC NGHIỆM ĐÚNG / SAI -->
      <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <h3 class="text-sm font-bold text-emerald-800 uppercase tracking-wider border-b border-slate-100 pb-2">
          Phần 2: Trắc nghiệm Đúng / Sai (Mỗi ý chọn Đúng hoặc Sai)
        </h3>
        <p class="text-xs text-slate-600">
          Xét các nhận định sau về <strong>Điện toán đám mây</strong> và <strong>Internet vạn vật (IoT)</strong>:
        </p>

        <div class="space-y-3 text-xs">
          <!-- Statement a -->
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
            <span class="text-slate-800">a) Dịch vụ Web-mail (như Gmail) là một dịch vụ điện toán đám mây thuộc mô hình SaaS.</span>
            <div class="flex items-center gap-2">
              <button onclick="setTF(1, true)" id="tf-1-t" class="px-3 py-1 rounded border border-slate-300 font-semibold hover:bg-emerald-100 transition">Đúng</button>
              <button onclick="setTF(1, false)" id="tf-1-f" class="px-3 py-1 rounded border border-slate-300 font-semibold hover:bg-red-100 transition">Sai</button>
            </div>
          </div>
          <!-- Statement b -->
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
            <span class="text-slate-800">b) Nhắn tin ngắn SMS trên điện thoại là một hình thức sử dụng dịch vụ đám mây.</span>
            <div class="flex items-center gap-2">
              <button onclick="setTF(2, true)" id="tf-2-t" class="px-3 py-1 rounded border border-slate-300 font-semibold hover:bg-emerald-100 transition">Đúng</button>
              <button onclick="setTF(2, false)" id="tf-2-f" class="px-3 py-1 rounded border border-slate-300 font-semibold hover:bg-red-100 transition">Sai</button>
            </div>
          </div>
          <!-- Statement c -->
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
            <span class="text-slate-800">c) Một mạng IoT nhất thiết phải kết nối qua Internet công cộng trên phạm vi toàn cầu.</span>
            <div class="flex items-center gap-2">
              <button onclick="setTF(3, true)" id="tf-3-t" class="px-3 py-1 rounded border border-slate-300 font-semibold hover:bg-emerald-100 transition">Đúng</button>
              <button onclick="setTF(3, false)" id="tf-3-f" class="px-3 py-1 rounded border border-slate-300 font-semibold hover:bg-red-100 transition">Sai</button>
            </div>
          </div>
          <!-- Statement d -->
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
            <span class="text-slate-800">d) IP Camera an ninh gia đình có khả năng phân tích cảnh chuyển động chính là một thiết bị IoT.</span>
            <div class="flex items-center gap-2">
              <button onclick="setTF(4, true)" id="tf-4-t" class="px-3 py-1 rounded border border-slate-300 font-semibold hover:bg-emerald-100 transition">Đúng</button>
              <button onclick="setTF(4, false)" id="tf-4-f" class="px-3 py-1 rounded border border-slate-300 font-semibold hover:bg-red-100 transition">Sai</button>
            </div>
          </div>
        </div>

        <button onclick="checkTFResults()" class="mt-2 bg-emerald-600 hover:bg-emerald-700 text-white font-bold px-4 py-2 rounded-xl text-xs transition">
          Kiểm tra câu Đúng/Sai
        </button>
        <div id="tfFeedback" class="hidden p-3 rounded-xl text-xs font-medium"></div>
      </div>

      <!-- DẠNG 3: TRẢ LỜI NGẮN / ĐIỀN KHUYẾT -->
      <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <h3 class="text-sm font-bold text-emerald-800 uppercase tracking-wider border-b border-slate-100 pb-2">
          Phần 3: Trả lời ngắn / Điền thuật ngữ cốt lõi
        </h3>
        <div class="space-y-3 text-xs">
          <div>
            <p class="text-slate-800 font-medium mb-1.5">
              Câu 1: Viết tắt bằng tiếng Anh của tổ chức hoặc doanh nghiệp đóng vai trò là "Nhà cung cấp dịch vụ Internet" (gồm 3 chữ cái):
            </p>
            <div class="flex items-center gap-2">
              <input type="text" id="shortAns1" placeholder="Nhập từ viết tắt (vd: ABC)" class="border border-slate-300 rounded-lg p-2 text-xs font-mono w-48 uppercase">
              <button onclick="checkShortAns1()" class="bg-slate-100 hover:bg-slate-200 text-slate-800 font-bold px-3 py-2 rounded-lg text-xs">Kiểm tra</button>
            </div>
            <div id="shortFeedback1" class="hidden mt-1 text-xs font-medium"></div>
          </div>

          <div class="pt-3 border-t border-slate-100">
            <p class="text-slate-800 font-medium mb-1.5">
              Câu 2: Thuật ngữ viết tắt 3 chữ cái chỉ mạng lưới liên kết máy tính và các thiết bị thông minh nhằm tự động thu thập và xử lý dữ liệu:
            </p>
            <div class="flex items-center gap-2">
              <input type="text" id="shortAns2" placeholder="Nhập từ viết tắt (vd: ABC)" class="border border-slate-300 rounded-lg p-2 text-xs font-mono w-48 uppercase">
              <button onclick="checkShortAns2()" class="bg-slate-100 hover:bg-slate-200 text-slate-800 font-bold px-3 py-2 rounded-lg text-xs">Kiểm tra</button>
            </div>
            <div id="shortFeedback2" class="hidden mt-1 text-xs font-medium"></div>
          </div>
        </div>
      </div>
    </section>

    <!-- MỤC 6: VẬN DỤNG & DỰ ÁN MỞ RỘNG -->
    <section id="section-6" class="scroll-mt-28 space-y-4">
      <div class="flex items-center gap-2.5 mb-2">
        <span class="w-8 h-8 rounded-lg bg-emerald-100 text-emerald-800 flex items-center justify-center font-bold text-sm">6</span>
        <h2 class="text-xl font-bold text-slate-900">Vận dụng thực tế & Dự án nghiên cứu</h2>
      </div>

      <div class="grid md:grid-cols-2 gap-4 text-xs">
        <!-- Project 1 -->
        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm space-y-2 study-card">
          <div class="w-8 h-8 rounded-lg bg-red-50 text-red-700 flex items-center justify-center text-base mb-1">
            <i class="ph-bold ph-wave-sine"></i>
          </div>
          <h3 class="font-bold text-slate-900 text-sm">Hệ thống cảnh báo sớm sóng thần & động đất (SBT 8.8)</h3>
          <p class="text-slate-600 leading-relaxed">
            Hàng ngàn cảm biến địa chấn đặt dưới đáy biển Thái Bình Dương liên tục đo độ rung của vỏ Trái Đất. Khi phát hiện chấn động nguy hiểm, dữ liệu được gửi về máy chủ đám mây siêu tốc để tự động kích hoạt còi báo động bờ biển và gửi tin nhắn cảnh báo đến hàng triệu người dân trước từ 30 giây đến vài phút.
          </p>
        </div>

        <!-- Project 2 -->
        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm space-y-2 study-card">
          <div class="w-8 h-8 rounded-lg bg-emerald-50 text-emerald-700 flex items-center justify-center text-base mb-1">
            <i class="ph-bold ph-first-aid"></i>
          </div>
          <h3 class="font-bold text-slate-900 text-sm">Mạng máy tính trong phòng chống dịch bệnh (SBT 8.10)</h3>
          <p class="text-slate-600 leading-relaxed">
            Mạng máy tính và ứng dụng di động đã cứu sống hàng triệu người thông qua: Hệ thống khai báo y tế điện tử (PC-Covid, VNeID), bản đồ dịch tễ thời gian thực (Covid Map), truy vết tiếp xúc gần qua sóng Bluetooth (Bluezone), và nền tảng hội chẩn y tế từ xa (Telehealth) kết nối chuyên gia đầu ngành.
          </p>
        </div>
      </div>
    </section>

    <!-- MỤC 7: GHI NHỚ CỐT LÕI -->
    <section id="section-7" class="scroll-mt-28">
      <div class="flex items-center gap-2.5 mb-4">
        <span class="w-8 h-8 rounded-lg bg-emerald-100 text-emerald-800 flex items-center justify-center font-bold text-sm">7</span>
        <h2 class="text-xl font-bold text-slate-900">Ghi nhớ cốt lõi (Key Takeaways)</h2>
      </div>
      <div class="bg-gradient-to-r from-emerald-50 to-teal-50 border border-emerald-200 p-6 rounded-2xl">
        <div class="grid sm:grid-cols-2 gap-4 text-xs">
          <div class="flex items-start gap-3">
            <span class="w-6 h-6 rounded-full bg-emerald-600 text-white font-bold flex items-center justify-center text-xs shrink-0">1</span>
            <div>
              <h4 class="font-bold text-slate-900">Quy mô mạng LAN vs WAN</h4>
              <p class="text-slate-600 mt-0.5">LAN có quy mô nhỏ hẹp (phòng, nhà, trường học); WAN kết nối các mạng LAN trên diện rộng; Internet là WAN quy mô toàn cầu.</p>
            </div>
          </div>
          <div class="flex items-start gap-3">
            <span class="w-6 h-6 rounded-full bg-emerald-600 text-white font-bold flex items-center justify-center text-xs shrink-0">2</span>
            <div>
              <h4 class="font-bold text-slate-900">Tính phi tập trung của Internet</h4>
              <p class="text-slate-600 mt-0.5">Internet không có chủ sở hữu duy nhất; hoạt động dựa trên các chuẩn giao thức mở (TCP/IP) và kết nối qua các nhà mạng ISP.</p>
            </div>
          </div>
          <div class="flex items-start gap-3">
            <span class="w-6 h-6 rounded-full bg-emerald-600 text-white font-bold flex items-center justify-center text-xs shrink-0">3</span>
            <div>
              <h4 class="font-bold text-slate-900">Điện toán đám mây (Cloud)</h4>
              <p class="text-slate-600 mt-0.5">Mô hình thuê bao phần mềm và tài nguyên máy tính qua Internet; giúp giảm chi phí và truy cập dữ liệu mọi lúc mọi nơi.</p>
            </div>
          </div>
          <div class="flex items-start gap-3">
            <span class="w-6 h-6 rounded-full bg-emerald-600 text-white font-bold flex items-center justify-center text-xs shrink-0">4</span>
            <div>
              <h4 class="font-bold text-slate-900">Internet vạn vật (IoT)</h4>
              <p class="text-slate-600 mt-0.5">Mạng lưới các thiết bị thông minh tích hợp cảm biến nhằm tự động thu thập và xử lý dữ liệu phục vụ cuộc sống tiện nghi.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- MỤC 8: TOÀN BỘ 10 BÀI TẬP SÁCH BÀI TẬP (SBT 8.1 - 8.10) -->
    <section id="section-8" class="scroll-mt-28 space-y-6">
      <div class="flex items-center justify-between border-b border-slate-200 pb-3">
        <div class="flex items-center gap-2.5">
          <span class="w-8 h-8 rounded-lg bg-emerald-600 text-white flex items-center justify-center font-bold text-sm">8</span>
          <div>
            <h2 class="text-xl font-bold text-slate-900">Hệ thống Bài tập Sách bài tập (SBT Tin học 10 KNTT)</h2>
            <p class="text-xs text-slate-500">Trang 18, 19, 20 • Kèm lời giải chính thức của tác giả (Trang 83, 84) và phân tích sư phạm chuyên sâu</p>
          </div>
        </div>
        <span class="bg-amber-100 text-amber-800 text-xs font-bold px-3 py-1 rounded-full border border-amber-300">
          Đầy đủ 10/10 bài
        </span>
      </div>

      <div class="space-y-4">

        <!-- BÀI 8.1 -->
        <div class="bg-white rounded-2xl border border-slate-200 shadow-sm p-5 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-sm text-emerald-800">Bài 8.1 (SBT Trang 18) - Định nghĩa Mạng LAN</span>
            <button onclick="toggleSbtAnswer('8-1')" class="text-xs font-bold text-emerald-700 bg-emerald-50 hover:bg-emerald-100 border border-emerald-200 px-3 py-1 rounded-lg transition flex items-center gap-1">
              <i class="ph-bold ph-eye"></i> Xem lời giải
            </button>
          </div>
          <div class="text-xs text-slate-700 leading-relaxed">
            <p class="font-semibold mb-2">Phát biểu nào dưới đây là đúng?</p>
            <p>A. Mạng LAN là mạng mà các máy tính được kết nối trực tiếp với nhau qua cáp truyền tín hiệu.</p>
            <p>B. Mạng LAN là mạng kết nối các máy tính trong một quy mô địa lí nhỏ.</p>
            <p>C. Các máy tính trong mạng LAN cần được đặt trong một phòng.</p>
            <p>D. Mạng LAN là mạng mà các máy tính được kết nối qua cùng một bộ thu phát wifi.</p>
          </div>
          <div id="sbt-ans-8-1" class="hidden pt-3 border-t border-slate-100 text-xs space-y-2 bg-slate-50 p-4 rounded-xl">
            <p class="font-bold text-emerald-700 text-sm">👉 ĐÁP ÁN ĐÚNG: B</p>
            <p class="text-slate-700 leading-relaxed"><strong>Phân tích chi tiết của tác giả:</strong></p>
            <ul class="text-slate-600 space-y-1 list-disc pl-4 leading-relaxed">
              <li><strong>B đúng:</strong> Mạng LAN là mạng kết nối các máy tính trong một quy mô địa lý nhỏ, có thể kết nối có dây hoặc không dây (WLAN).</li>
              <li><strong>A sai:</strong> Mạng LAN có thể kết nối không dây qua sóng Wi-Fi, không nhất thiết phải dùng cáp truyền tín hiệu.</li>
              <li><strong>C sai:</strong> Các máy tính trong mạng LAN không nhất thiết phải ở trong một phòng; mạng LAN của trường học có thể kết nối các máy tính ở nhiều phòng và nhiều tòa nhà khác nhau.</li>
              <li><strong>D sai:</strong> Máy tính có thể kết nối vào mạng LAN bằng cáp tín hiệu cắm vào Switch, không nhất thiết kết nối không dây qua cùng một bộ phát Wi-Fi.</li>
            </ul>
          </div>
        </div>

        <!-- BÀI 8.2 -->
        <div class="bg-white rounded-2xl border border-slate-200 shadow-sm p-5 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-sm text-emerald-800">Bài 8.2 (SBT Trang 18) - Ghép nối hai phòng máy thực hành</span>
            <button onclick="toggleSbtAnswer('8-2')" class="text-xs font-bold text-emerald-700 bg-emerald-50 hover:bg-emerald-100 border border-emerald-200 px-3 py-1 rounded-lg transition flex items-center gap-1">
              <i class="ph-bold ph-eye"></i> Xem lời giải
            </button>
          </div>
          <div class="text-xs text-slate-700 leading-relaxed">
            <p class="font-semibold mb-1">Trường em có hai phòng máy thực hành cạnh nhau, các máy tính trong mỗi phòng kết nối với nhau qua một mạng LAN.</p>
            <p>Nếu kết nối hai phòng lại với nhau, trường hợp nào tạo ra một mạng LAN? trường hợp nào tạo ra một mạng WAN?</p>
          </div>
          <div id="sbt-ans-8-2" class="hidden pt-3 border-t border-slate-100 text-xs space-y-2 bg-slate-50 p-4 rounded-xl">
            <p class="font-bold text-emerald-700 text-sm">👉 HƯỚNG DẪN GIẢI CHÍNH THỨC CỦA TÁC GIẢ:</p>
            <div class="text-slate-700 space-y-2 leading-relaxed">
              <p>• <strong>Trường hợp tạo ra một mạng LAN:</strong> Nếu nối HUB, switch, wifi của hai phòng qua một HUB hay switch khác thì mạng LAN của hai phòng nhập thành một mạng LAN lớn hơn.</p>
              <p>• <strong>Trường hợp tạo ra một mạng WAN:</strong> Nếu mỗi mạng LAN đều kết nối ra Internet một cách độc lập và kết nối giữa hai mạng thông qua Internet thì ta có mạng WAN.</p>
            </div>
          </div>
        </div>

        <!-- BÀI 8.3 -->
        <div class="bg-white rounded-2xl border border-slate-200 shadow-sm p-5 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-sm text-emerald-800">Bài 8.3 (SBT Trang 18) - Bản chất quyền sở hữu Internet</span>
            <button onclick="toggleSbtAnswer('8-3')" class="text-xs font-bold text-emerald-700 bg-emerald-50 hover:bg-emerald-100 border border-emerald-200 px-3 py-1 rounded-lg transition flex items-center gap-1">
              <i class="ph-bold ph-eye"></i> Xem lời giải
            </button>
          </div>
          <div class="text-xs text-slate-700 leading-relaxed">
            <p class="font-semibold mb-2">Phương án nào dưới đây là đúng?</p>
            <p>A. Mỹ là quốc gia sáng tạo ra Internet nên cũng là chủ sở hữu Internet. Các quốc gia khác muốn tham gia vào Internet đều phải được phép của Chính phủ Mỹ.</p>
            <p>B. Internet do Liên hợp quốc quản lí. Các quốc gia đều có quyền sử dụng Internet. Ai cũng có thể tự kết nối vào mạng Internet.</p>
            <p>C. Internet không có chủ nhưng có một tổ chức điều phối kĩ thuật và chính sách. Các tổ chức hay cá nhân tự nguyện tham gia vào Internet. Để được kết nối, họ sử dụng dịch vụ kết nối của các nhà cung cấp dịch vụ Internet.</p>
            <p>D. Internet được hình thành một cách tự phát, các tổ chức hay cá nhân tự thoả thuận với nhau hoặc thuê qua một nhà cung cấp dịch vụ đường truyền để kết nối với nhau.</p>
          </div>
          <div id="sbt-ans-8-3" class="hidden pt-3 border-t border-slate-100 text-xs space-y-2 bg-slate-50 p-4 rounded-xl">
            <p class="font-bold text-emerald-700 text-sm">👉 ĐÁP ÁN ĐÚNG: C</p>
            <p class="text-slate-700 leading-relaxed">
              <strong>Phân tích bản chất sư phạm:</strong> Internet hoàn toàn không thuộc sở hữu của bất kỳ quốc gia nào. Các tổ chức quốc tế phi lợi nhuận (như ICANN, IETF) đóng vai trò điều phối tiêu chuẩn mở. Các thành viên tự nguyện tham gia và kết nối qua các nhà mạng ISP địa phương.
            </p>
          </div>
        </div>

        <!-- BÀI 8.4 -->
        <div class="bg-white rounded-2xl border border-slate-200 shadow-sm p-5 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-sm text-emerald-800">Bài 8.4 (SBT Trang 19) - Nhận diện Dịch vụ đám mây</span>
            <button onclick="toggleSbtAnswer('8-4')" class="text-xs font-bold text-emerald-700 bg-emerald-50 hover:bg-emerald-100 border border-emerald-200 px-3 py-1 rounded-lg transition flex items-center gap-1">
              <i class="ph-bold ph-eye"></i> Xem lời giải
            </button>
          </div>
          <div class="text-xs text-slate-700 leading-relaxed">
            <p class="font-semibold mb-2">Phát biểu nào đúng?</p>
            <p>A. Bất cứ dịch vụ trực tuyến nào (dịch vụ tương tác qua Internet) đều là dịch vụ đám mây.</p>
            <p>B. Báo điện tử đăng tin tức hàng ngày là dịch vụ đám mây.</p>
            <p>C. Nhắn tin ngắn trên điện thoại (SMS) là sử dụng dịch vụ đám mây.</p>
            <p>D. Web-mail (thư điện tử trên giao diện web) là dịch vụ đám mây.</p>
          </div>
          <div id="sbt-ans-8-4" class="hidden pt-3 border-t border-slate-100 text-xs space-y-2 bg-slate-50 p-4 rounded-xl">
            <p class="font-bold text-emerald-700 text-sm">👉 ĐÁP ÁN ĐÚNG: D</p>
            <p class="text-slate-700 leading-relaxed"><strong>Phân tích chi tiết của tác giả:</strong></p>
            <ul class="text-slate-600 space-y-1 list-disc pl-4 leading-relaxed">
              <li><strong>D đúng:</strong> Web-mail là dịch vụ đám mây, người sử dụng phải thuê bao dịch vụ thư điện tử (dịch vụ phần mềm SaaS).</li>
              <li><strong>A, B sai:</strong> Dịch vụ cung cấp dữ liệu không cần qua thuê bao như xem báo điện tử không phải là dịch vụ đám mây.</li>
              <li><strong>C sai:</strong> Nhắn tin ngắn trên điện thoại (SMS) chạy trên mạng viễn thông tế bào, không cần chạy trên Internet.</li>
            </ul>
          </div>
        </div>

        <!-- BÀI 8.5 -->
        <div class="bg-white rounded-2xl border border-slate-200 shadow-sm p-5 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-sm text-emerald-800">Bài 8.5 (SBT Trang 19) - Gọi điện miễn phí qua Zalo, Messenger, Viber</span>
            <button onclick="toggleSbtAnswer('8-5')" class="text-xs font-bold text-emerald-700 bg-emerald-50 hover:bg-emerald-100 border border-emerald-200 px-3 py-1 rounded-lg transition flex items-center gap-1">
              <i class="ph-bold ph-eye"></i> Xem lời giải
            </button>
          </div>
          <div class="text-xs text-slate-700 leading-relaxed">
            <p class="font-semibold">Gọi điện thoại miễn phí qua Zalo, Messenger trên Facebook hay Viber có phải là dịch vụ đám mây không? Tại sao?</p>
          </div>
          <div id="sbt-ans-8-5" class="hidden pt-3 border-t border-slate-100 text-xs space-y-2 bg-slate-50 p-4 rounded-xl">
            <p class="font-bold text-emerald-700 text-sm">👉 LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ:</p>
            <p class="text-slate-700 leading-relaxed">
              Gọi điện thoại qua Zalo, Messenger trên Facebook hay Viber <strong>là dịch vụ đám mây</strong>.<br>
              Trong trường hợp này, người dùng đã phải thuê bao phần mềm và chạy từ một máy chủ cung cấp dịch vụ trên Internet, dù không phải trả tiền (mô hình dịch vụ Freemium).
            </p>
          </div>
        </div>

        <!-- BÀI 8.6 -->
        <div class="bg-white rounded-2xl border border-slate-200 shadow-sm p-5 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-sm text-emerald-800">Bài 8.6 (SBT Trang 19) - Khái niệm chuẩn về IoT</span>
            <button onclick="toggleSbtAnswer('8-6')" class="text-xs font-bold text-emerald-700 bg-emerald-50 hover:bg-emerald-100 border border-emerald-200 px-3 py-1 rounded-lg transition flex items-center gap-1">
              <i class="ph-bold ph-eye"></i> Xem lời giải
            </button>
          </div>
          <div class="text-xs text-slate-700 leading-relaxed">
            <p class="font-semibold mb-2">Phát biểu nào đúng?</p>
            <p>A. IoT là mạng kết nối các thiết bị thông minh thông qua mạng Internet nhằm thu thập dữ liệu trên phạm vi toàn cầu.</p>
            <p>B. IoT là mạng của các thiết bị thông minh nhằm thu thập và xử lí dữ liệu tự động.</p>
            <p>C. IoT là mạng của các thiết bị tiếp nhận tín hiệu.</p>
            <p>D. IoT là mạng của các máy tính, nhằm trao đổi dữ liệu với nhau.</p>
          </div>
          <div id="sbt-ans-8-6" class="hidden pt-3 border-t border-slate-100 text-xs space-y-2 bg-slate-50 p-4 rounded-xl">
            <p class="font-bold text-emerald-700 text-sm">👉 ĐÁP ÁN ĐÚNG: B</p>
            <p class="text-slate-700 leading-relaxed"><strong>Phân tích chi tiết của tác giả:</strong></p>
            <ul class="text-slate-600 space-y-1 list-disc pl-4 leading-relaxed">
              <li><strong>B đúng:</strong> IoT là mạng của các thiết bị thông minh nhằm thu thập và xử lý dữ liệu tự động.</li>
              <li><strong>A sai:</strong> Không phải một mạng IoT nào cũng kết nối qua mạng Internet nhằm thu thập dữ liệu trên phạm vi toàn cầu (có các mạng IoT nội bộ cục bộ).</li>
              <li><strong>C sai:</strong> Nếu chỉ tiếp nhận tín hiệu mà không có số hoá và truyền dữ liệu cho nhau trong một ứng dụng nào đó thì không phải là mạng IoT.</li>
              <li><strong>D sai:</strong> Định nghĩa này chỉ là mạng máy tính mà không phải là mạng IoT.</li>
            </ul>
          </div>
        </div>

        <!-- BÀI 8.7 -->
        <div class="bg-white rounded-2xl border border-slate-200 shadow-sm p-5 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-sm text-emerald-800">Bài 8.7 (SBT Trang 19-20) - Nghiên cứu ca: IP Camera Thông Minh</span>
            <button onclick="toggleSbtAnswer('8-7')" class="text-xs font-bold text-emerald-700 bg-emerald-50 hover:bg-emerald-100 border border-emerald-200 px-3 py-1 rounded-lg transition flex items-center gap-1">
              <i class="ph-bold ph-eye"></i> Xem lời giải
            </button>
          </div>
          <div class="text-xs text-slate-700 leading-relaxed space-y-1.5">
            <p>Camera an ninh trước đây thường hiển thị hình ảnh trực tiếp lên màn hình giám sát và ghi hình liên tục vào đĩa cứng máy tính để lúc cần có thể xem lại.</p>
            <p>Ngày nay các gia đình thường dùng IP camera có gắn thẻ nhớ và có kết nối với Internet. Chúng hoạt động như sau:</p>
            <p>• Camera có bộ xử lí, luôn phân tích hình ảnh nhận được, chỉ khi nào thấy ảnh động mới ghi hình và lưu thành từng clip ngắn khoảng vài phút. Nếu thẻ đã đầy thì camera tự động xoá clip cũ nhất để lấy chỗ cho clip mới.</p>
            <p>• Người sử dụng cài đặt trên điện thoại thông minh một app giám sát.</p>
            <p>• Trong chế độ trực tuyến (online), có thể đặt chế độ cảnh báo online, khi nào có ảnh động thì camera gửi cảnh báo về điện thoại di động. Khi thấy có cảnh báo, nếu muốn xem, người sử dụng chọn chế độ xem, video được gửi tới điện thoại.</p>
            <p>• Trong chế độ ngoại tuyến (offline), lúc mở app, người sử dụng sẽ thấy danh sách các clip theo trình tự thời gian, có thể mở để xem.</p>
            <p class="font-bold text-slate-900 pt-1">Hỏi: Hệ thống camera an ninh này có phải là hệ thống IoT không? Vì sao? Em hãy nêu lợi ích của nó so với giải pháp trước đây (dùng máy tính tại chỗ ghi hình vào ổ cứng và mở máy tính để xem lại video).</p>
          </div>
          <div id="sbt-ans-8-7" class="hidden pt-3 border-t border-slate-100 text-xs space-y-2 bg-slate-50 p-4 rounded-xl">
            <p class="font-bold text-emerald-700 text-sm">👉 LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ:</p>
            <div class="text-slate-700 space-y-2 leading-relaxed">
              <p>• <strong>Khẳng định:</strong> Hệ thống camera gia đình tương tác với các thiết bị giám sát như máy tính, điện thoại di động qua mạng <strong>chính là một hệ thống IoT</strong>.</p>
              <p>• <strong>Bản chất thiết bị:</strong> Thuật ngữ IP camera chỉ các camera giao tiếp trên nền tảng Internet. IP camera là thiết bị thông minh, không chỉ ghi hình mà nó phân tích ảnh, nếu thấy ảnh thu được thay đổi nhiều, chứng tỏ cảnh động (có ý nghĩa) thì mới ghi lại dữ liệu, giúp giảm được khối lượng lưu trữ.</p>
              <p>• <strong>Lợi ích vượt trội so với giải pháp cũ:</strong></p>
              <ul class="list-disc pl-5 space-y-1 text-slate-600">
                <li>Do kết nối được qua Internet mà người dùng có thể quan sát và điều khiển camera ở khắp mọi nơi, không phải sử dụng máy tính tại chỗ.</li>
                <li>Chi phí cho hệ thống thấp vì không cần máy tính độc lập với ổ cứng lớn, không cần sử dụng dây cáp nối với máy tính.</li>
                <li>Việc lắp đặt và cấu hình hệ thống vô cùng đơn giản, linh hoạt.</li>
              </ul>
            </div>
          </div>
        </div>

        <!-- BÀI 8.8 -->
        <div class="bg-white rounded-2xl border border-slate-200 shadow-sm p-5 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-sm text-emerald-800">Bài 8.8 (*) (SBT Trang 20) - Mô tả ứng dụng IoT thực tế</span>
            <button onclick="toggleSbtAnswer('8-8')" class="text-xs font-bold text-emerald-700 bg-emerald-50 hover:bg-emerald-100 border border-emerald-200 px-3 py-1 rounded-lg transition flex items-center gap-1">
              <i class="ph-bold ph-eye"></i> Xem lời giải
            </button>
          </div>
          <div class="text-xs text-slate-700 leading-relaxed">
            <p class="font-semibold">(*) Em có biết một ứng dụng IoT nào không? Nếu có hãy mô tả ứng dụng đó.</p>
          </div>
          <div id="sbt-ans-8-8" class="hidden pt-3 border-t border-slate-100 text-xs space-y-2 bg-slate-50 p-4 rounded-xl">
            <p class="font-bold text-emerald-700 text-sm">👉 LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ:</p>
            <div class="text-slate-700 space-y-2 leading-relaxed">
              <p>• <strong>Hệ thống cảnh báo động đất, sóng thần (Nhật Bản, Indonesia):</strong> Hệ thống gồm các cảm biến đo các chấn động của vỏ Trái Đất. Các dữ liệu được thu thập tự động chuyển về trung tâm xử lí để dự báo. Trong trường hợp có nguy cơ, hệ thống có thể gửi tín hiệu báo động đến các máy phát hoặc gửi tin nhắn đến điện thoại của người dân trong vùng có nguy cơ.</p>
              <p>• <strong>Cảnh báo nguy cơ lây nhiễm dịch bệnh (Bluezone tại Việt Nam):</strong> Hệ thống hoạt động theo kiểu IoT kết nối giữa các điện thoại thông minh qua Bluetooth. Nếu điện thoại phát hiện có tiếp xúc gần với một đối tượng có nguy cơ lây nhiễm là F0, hay F1 thì người đó được cảnh báo và tự động được gán F1 hay F2, giúp cơ quan y tế truy vết.</p>
              <p>• <strong>Ô tô tự lái:</strong> Có các cảm biến để nhận biết biển báo, chướng ngại vật, có hệ thống định vị GPS để định vị trên bản đồ số, tất cả các dữ liệu này được xử lí để lái tự động.</p>
            </div>
          </div>
        </div>

        <!-- BÀI 8.9 -->
        <div class="bg-white rounded-2xl border border-slate-200 shadow-sm p-5 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-sm text-emerald-800">Bài 8.9 (*) (SBT Trang 20) - Kể tên dịch vụ Điện toán đám mây</span>
            <button onclick="toggleSbtAnswer('8-9')" class="text-xs font-bold text-emerald-700 bg-emerald-50 hover:bg-emerald-100 border border-emerald-200 px-3 py-1 rounded-lg transition flex items-center gap-1">
              <i class="ph-bold ph-eye"></i> Xem lời giải
            </button>
          </div>
          <div class="text-xs text-slate-700 leading-relaxed">
            <p class="font-semibold">(*) Em hãy kể tên một số dịch vụ điện toán đám mây mà em biết.</p>
          </div>
          <div id="sbt-ans-8-9" class="hidden pt-3 border-t border-slate-100 text-xs space-y-2 bg-slate-50 p-4 rounded-xl">
            <p class="font-bold text-emerald-700 text-sm">👉 LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ:</p>
            <div class="text-slate-700 space-y-2 leading-relaxed">
              <p>• <strong>Ứng dụng đặt xe taxi:</strong> Uber, Grab, Emddi, Mailinh, Be, Xanh SM...</p>
              <p>• <strong>Ứng dụng bán hàng qua mạng (E-commerce):</strong> Thuê dịch vụ giới thiệu hàng, kết nối với khách hàng, tiếp nhận yêu cầu, giao hàng và thanh toán như: Shopee, Sendo, Tiki, Lazada...</p>
              <p>• <strong>Ứng dụng lưu trữ và văn phòng số:</strong> Google Drive, Google Docs, Microsoft OneDrive, Office 365, Dropbox...</p>
            </div>
          </div>
        </div>

        <!-- BÀI 8.10 -->
        <div class="bg-white rounded-2xl border border-slate-200 shadow-sm p-5 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-sm text-emerald-800">Bài 8.10 (*) (SBT Trang 20) - Ứng dụng mạng trong phòng chống dịch bệnh</span>
            <button onclick="toggleSbtAnswer('8-10')" class="text-xs font-bold text-emerald-700 bg-emerald-50 hover:bg-emerald-100 border border-emerald-200 px-3 py-1 rounded-lg transition flex items-center gap-1">
              <i class="ph-bold ph-eye"></i> Xem lời giải
            </button>
          </div>
          <div class="text-xs text-slate-700 leading-relaxed">
            <p class="font-semibold">(*) Em hãy kể một số ứng dụng sử dụng mạng máy tính trong lĩnh vực phòng chống dịch bệnh.</p>
          </div>
          <div id="sbt-ans-8-10" class="hidden pt-3 border-t border-slate-100 text-xs space-y-2 bg-slate-50 p-4 rounded-xl">
            <p class="font-bold text-emerald-700 text-sm">👉 LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ:</p>
            <div class="text-slate-700 space-y-2 leading-relaxed">
              <p>• Các <strong>website</strong> đăng tải các thông tin về phòng chống dịch bệnh (Bộ Y tế, WHO...).</p>
              <p>• Các <strong>app để khai báo y tế trực tuyến:</strong> Trong thời kì chống dịch Covid-19 có các app NCOVI, SSKĐT (Sổ sức khoẻ điện tử), PC-Covid, VNeID...</p>
              <p>• Các <strong>app truy vết qua Bluetooth</strong> như Bluezone.</p>
              <p>• Hệ thống bản đồ dịch tễ và các ứng dụng hội chẩn khám chữa bệnh từ xa (Telehealth).</p>
            </div>
          </div>
        </div>

      </div>
    </section>

  </main>

  <!-- FOOTER -->
  <footer class="bg-white border-t border-slate-200 py-8 px-4 mt-12 text-xs text-slate-500">
    <div class="max-w-5xl mx-auto flex flex-col sm:flex-row items-center justify-between gap-4">
      <div class="flex items-center gap-3">
        <a href="bai-07-thuc-hanh-su-dung-thiet-bi-so-thong-dung.html" class="inline-flex items-center gap-1 text-emerald-700 hover:underline font-semibold">
          <i class="ph-bold ph-arrow-left"></i> Bài 7: Thực hành thiết bị số
        </a>
        <span class="text-slate-300">|</span>
        <a href="bai-09-an-toan-tren-khong-gian-mang.html" class="inline-flex items-center gap-1 text-emerald-700 hover:underline font-semibold">
          Bài 9: An toàn không gian mạng <i class="ph-bold ph-arrow-right"></i>
        </a>
      </div>
      <div>
        <span>Dự án Sư phạm Chuyển đổi số <strong>VietTeach</strong> • Tin học 10 GDPT 2018</span>
      </div>
    </div>
  </footer>

  <!-- JAVASCRIPT LOGIC -->
  <script>
    // 1. Reading Progress Bar
    window.addEventListener('scroll', () => {
      const docHeight = document.documentElement.scrollHeight - window.innerHeight;
      const scrolled = (window.scrollY / docHeight) * 100;
      document.getElementById('readProgressBar').style.width = scrolled + '%';
    });

    // 2. Fullscreen Toggle
    function toggleFullScreen() {
      if (!document.fullscreenElement) {
        document.documentElement.requestFullscreen();
      } else if (document.exitFullscreen) {
        document.exitFullscreen();
      }
    }

    // 3. Audio Narration Toggle
    let isSpeaking = false;
    function toggleAudioNarration() {
      const btn = document.getElementById('audioBtn');
      if (!('speechSynthesis' in window)) {
        alert('Trình duyệt của bạn không hỗ trợ đọc văn bản tự động.');
        return;
      }
      if (isSpeaking) {
        window.speechSynthesis.cancel();
        isSpeaking = false;
        btn.classList.remove('text-emerald-600', 'bg-emerald-50');
      } else {
        const text = "Bài 8: Mạng máy tính trong cuộc sống hiện đại. Môn Tin học 10. Mạng cục bộ LAN có quy mô nhỏ. Mạng diện rộng WAN kết nối trên diện rộng. Internet là mạng toàn cầu không có chủ sở hữu duy nhất. Điện toán đám mây cho phép thuê bao phần mềm và lưu trữ qua mạng. Internet vạn vật IoT kết nối các thiết bị thông minh nhằm tự động thu thập và xử lý dữ liệu.";
        const utter = new SpeechSynthesisUtterance(text);
        utter.lang = 'vi-VN';
        utter.onend = () => {
          isSpeaking = false;
          btn.classList.remove('text-emerald-600', 'bg-emerald-50');
        };
        window.speechSynthesis.speak(utter);
        isSpeaking = true;
        btn.classList.add('text-emerald-600', 'bg-emerald-50');
      }
    }

    // 4. Warm-up Quiz Check
    function checkWarmup(choice) {
      const fb = document.getElementById('warmupFeedback');
      fb.classList.remove('hidden', 'bg-red-50', 'text-red-800', 'border-red-200', 'bg-emerald-50', 'text-emerald-800', 'border-emerald-200');
      fb.classList.add('border');
      if (choice === 2) {
        fb.classList.add('bg-emerald-50', 'text-emerald-800', 'border-emerald-200');
        fb.innerHTML = '🎉 <strong>Chính xác!</strong> Các hoạt động của Nam kết hợp Wi-Fi gia đình (LAN), Internet (WAN), ứng dụng Zalo/thời tiết (Cloud) và camera an ninh thông minh (IoT).';
      } else {
        fb.classList.add('bg-red-50', 'text-red-800', 'border-red-200');
        fb.innerHTML = '❌ <strong>Chưa chính xác!</strong> Hãy quan sát: Camera gửi thông báo qua mạng là IoT, Zalo chạy trên đám mây, và Wi-Fi là LAN. Hãy thử chọn lại phương án B nhé!';
      }
    }

    // 5. Classifier Lab 1 Check
    const classifierAnswers = {
      'clf-1': 'LAN',
      'clf-2': 'Cloud',
      'clf-3': 'IoT',
      'clf-4': 'WAN',
      'clf-5': 'Cloud',
      'clf-6': 'IoT'
    };

    function checkClassifier() {
      let correct = 0;
      const total = 6;
      for (let i = 1; i <= total; i++) {
        const sel = document.getElementById(`clf-${i}`);
        if (sel.value === classifierAnswers[`clf-${i}`]) {
          correct++;
          sel.classList.remove('border-red-400', 'bg-red-50');
          sel.classList.add('border-emerald-500', 'bg-emerald-50');
        } else {
          sel.classList.remove('border-emerald-500', 'bg-emerald-50');
          sel.classList.add('border-red-400', 'bg-red-50');
        }
      }
      const badge = document.getElementById('classifierScore');
      badge.textContent = `Đạt: ${correct}/${total} câu đúng`;
      if (correct === total) {
        badge.className = 'text-xs font-bold text-emerald-700 bg-emerald-100 px-2.5 py-1 rounded-full border border-emerald-300';
      } else {
        badge.className = 'text-xs font-bold text-amber-700 bg-amber-100 px-2.5 py-1 rounded-full border border-amber-300';
      }
    }

    function resetClassifier() {
      for (let i = 1; i <= 6; i++) {
        const sel = document.getElementById(`clf-${i}`);
        sel.value = '';
        sel.classList.remove('border-emerald-500', 'bg-emerald-50', 'border-red-400', 'bg-red-50');
      }
      document.getElementById('classifierScore').textContent = 'Chưa chấm điểm';
      document.getElementById('classifierScore').className = 'text-xs font-bold text-emerald-700 bg-emerald-50 px-2.5 py-1 rounded-full border border-emerald-200';
    }

    // 6. IP Camera IoT Simulator (Lab 2)
    let clipCount = 2;
    function triggerMotion() {
      const camIcon = document.getElementById('camIcon');
      const camStatusText = document.getElementById('camStatusText');
      const alertBox = document.getElementById('phoneAlertBox');
      const alertTime = document.getElementById('alertTime');
      const clipList = document.getElementById('clipList');
      const storageUsage = document.getElementById('camStorageUsage');

      // Change Cam UI to Alarm
      camIcon.classList.remove('bg-slate-800', 'text-slate-400');
      camIcon.classList.add('bg-red-600', 'text-white', 'animate-pulse');
      camStatusText.innerHTML = '<span class="text-red-400 font-bold">CẢNH ĐỘNG PHÁT HIỆN!</span><br>AI đang ghi hình clip 15s & truyền lên Cloud...';

      // Show alert on phone
      const now = new Date();
      const timeStr = now.toLocaleTimeString('vi-VN');
      alertTime.textContent = timeStr;
      alertBox.classList.remove('hidden');

      // Add Clip to log (auto rotate max 4 clips)
      clipCount++;
      const newClip = document.createElement('div');
      newClip.className = 'text-emerald-400 font-semibold p-1.5 rounded bg-slate-900 border border-emerald-800/50';
      newClip.textContent = `Clip_00${clipCount}_${timeStr.replace(/:/g, 'h')}.mp4 (Phát hiện người)`;
      clipList.insertBefore(newClip, clipList.firstChild);

      if (clipList.children.length > 4) {
        clipList.removeChild(clipList.lastChild);
        storageUsage.textContent = 'Thẻ nhớ: 4/4 clips (Đã tự xoá clip cũ nhất)';
      } else {
        storageUsage.textContent = `Thẻ nhớ: ${clipList.children.length}/4 clips`;
      }

      // Revert after 4 seconds
      setTimeout(() => {
        camIcon.classList.remove('bg-red-600', 'text-white', 'animate-pulse');
        camIcon.classList.add('bg-slate-800', 'text-slate-400');
        camStatusText.innerHTML = 'CHẾ ĐỘ TĨNH: Không có chuyển động.<br>Cảm biến ngủ tiết kiệm bộ nhớ (0 KB/s).';
      }, 4000);
    }

    // 7. Multiple Choice Quizzes
    function answerQ1(ans) {
      const fb = document.getElementById('q1Feedback');
      fb.classList.remove('hidden', 'bg-red-50', 'text-red-800', 'border-red-200', 'bg-emerald-50', 'text-emerald-800', 'border-emerald-200');
      fb.classList.add('border');
      if (ans === 'B') {
        fb.classList.add('bg-emerald-50', 'text-emerald-800', 'border-emerald-200');
        fb.innerHTML = '🎉 <strong>Chính xác!</strong> Mạng LAN kết nối các máy tính trong một quy mô địa lý nhỏ (có thể có dây hoặc không dây, ở nhiều phòng khác nhau).';
      } else {
        fb.classList.add('bg-red-50', 'text-red-800', 'border-red-200');
        fb.innerHTML = '❌ <strong>Chưa đúng!</strong> Mạng LAN không nhất thiết phải trong 1 phòng và có thể kết nối không dây. Phương án đúng là <strong>B</strong>.';
      }
    }

    function answerQ2(ans) {
      const fb = document.getElementById('q2Feedback');
      fb.classList.remove('hidden', 'bg-red-50', 'text-red-800', 'border-red-200', 'bg-emerald-50', 'text-emerald-800', 'border-emerald-200');
      fb.classList.add('border');
      if (ans === 'C') {
        fb.classList.add('bg-emerald-50', 'text-emerald-800', 'border-emerald-200');
        fb.innerHTML = '🎉 <strong>Chính xác!</strong> Internet không có chủ sở hữu duy nhất, vận hành phi tập trung qua các tổ chức điều phối mở và kết nối qua các ISP.';
      } else {
        fb.classList.add('bg-red-50', 'text-red-800', 'border-red-200');
        fb.innerHTML = '❌ <strong>Chưa đúng!</strong> Cả Mỹ và Liên Hợp Quốc đều không sở hữu Internet. Phương án chính xác là <strong>C</strong>.';
      }
    }

    // 8. True/False Quiz
    const userTF = {};
    const correctTF = { 1: true, 2: false, 3: false, 4: true };

    function setTF(qNum, val) {
      userTF[qNum] = val;
      const btnT = document.getElementById(`tf-${qNum}-t`);
      const btnF = document.getElementById(`tf-${qNum}-f`);
      if (val) {
        btnT.classList.add('bg-emerald-600', 'text-white');
        btnF.classList.remove('bg-red-600', 'text-white');
      } else {
        btnF.classList.add('bg-red-600', 'text-white');
        btnT.classList.remove('bg-emerald-600', 'text-white');
      }
    }

    function checkTFResults() {
      let score = 0;
      for (let i = 1; i <= 4; i++) {
        if (userTF[i] === correctTF[i]) score++;
      }
      const fb = document.getElementById('tfFeedback');
      fb.classList.remove('hidden', 'bg-red-50', 'text-red-800', 'border-red-200', 'bg-emerald-50', 'text-emerald-800', 'border-emerald-200');
      fb.classList.add('border');
      if (score === 4) {
        fb.classList.add('bg-emerald-50', 'text-emerald-800', 'border-emerald-200');
        fb.innerHTML = `🎉 <strong>Tuyệt vời!</strong> Bạn đạt 4/4 điểm. Đáp án: a-Đúng, b-Sai (SMS không dùng đám mây), c-Sai (IoT có thể là mạng nội bộ gia đình), d-Đúng.`;
      } else {
        fb.classList.add('bg-amber-50', 'text-amber-800', 'border-amber-200');
        fb.innerHTML = `⚠️ <strong>Bạn đúng ${score}/4 ý!</strong><br>• Ý b Sai vì SMS viễn thông không dùng máy chủ đám mây.<br>• Ý c Sai vì IoT có thể hoạt động trong mạng cục bộ.<br>Đáp án chuẩn: a-Đúng, b-Sai, c-Sai, d-Đúng.`;
      }
    }

    // 9. Short Answer Check
    function checkShortAns1() {
      const val = document.getElementById('shortAns1').value.trim().toUpperCase();
      const fb = document.getElementById('shortFeedback1');
      fb.classList.remove('hidden');
      if (val === 'ISP') {
        fb.className = 'text-emerald-700 font-bold';
        fb.textContent = '🎉 Chính xác! ISP (Internet Service Provider) là Nhà cung cấp dịch vụ Internet.';
      } else {
        fb.className = 'text-red-600 font-bold';
        fb.textContent = '❌ Chưa đúng! Gợi ý: 3 chữ cái tiếng Anh bắt đầu bằng chữ I (Internet Service Provider).';
      }
    }

    function checkShortAns2() {
      const val = document.getElementById('shortAns2').value.trim().toUpperCase();
      const fb = document.getElementById('shortFeedback2');
      fb.classList.remove('hidden');
      if (val === 'IOT') {
        fb.className = 'text-emerald-700 font-bold';
        fb.textContent = '🎉 Chính xác! IoT (Internet of Things) là Internet vạn vật.';
      } else {
        fb.className = 'text-red-600 font-bold';
        fb.textContent = '❌ Chưa đúng! Gợi ý: Thuật ngữ viết tắt gồm 3 chữ cái tiếng Anh: Internet of Things.';
      }
    }

    // 10. Toggle SBT Answers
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
    output_path = os.path.join(output_dir, "bai-08-mang-may-tinh-trong-cuoc-song-hien-dai.html")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Da tao thanh cong file HTML tai: {output_path}")

if __name__ == "__main__":
    generate_html()
