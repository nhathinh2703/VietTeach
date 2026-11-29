# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 2: Phần mềm máy tính (Tin học 7 KNTT)
Bao gồm đầy đủ 8 mục sư phạm theo quy chuẩn VietTeach:
1. Yêu cầu cần đạt
2. Khởi động tương tác
3. Khám phá kiến thức cốt lõi (Tabs trực quan)
4. Phòng thực hành ảo: Simulator Kiến trúc Phân tầng Hệ thống & Trình diễn Luồng tương tác
5. Bộ giải mã và phân loại đuôi mở rộng tệp tin (File Extension Matcher & Inspector)
6. Đánh giá trắc nghiệm 3 định dạng chuẩn GDPT 2018 có chấm điểm tức thì
7. Tóm tắt cốt lõi & Vận dụng thực tế
8. Hướng dẫn giải toàn bộ 16 bài tập SBT (2.1 - 2.16) có nút toggle ẩn/hiện đáp án
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

def generate_lop07_bai02_html():
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-07")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "bai-02-phan-mem-may-tinh.html")

    html_content = '''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Môn Tin học 7 - Bài 2: Phần mềm máy tính | VietTeach</title>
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
    .layer-card { transition: all 0.3s ease; }
    .layer-highlight { border-color: #0d9488 !important; background-color: #f0fdfa !important; transform: scale(1.02); }
    .file-badge { cursor: pointer; transition: all 0.2s ease; }
    .file-badge:hover { transform: translateY(-2px); }
    .classified-badge { animation: fadeIn 0.3s ease-in-out; }
    @keyframes fadeIn { from { opacity: 0; transform: scale(0.9); } to { opacity: 1; transform: scale(1); } }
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
          Tin học 7 • Chủ đề 1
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
        <i class="ph-fill ph-cpu"></i> Chủ đề 1: Máy tính và cộng đồng
      </div>
      <h1 class="text-2xl md:text-4xl font-extrabold tracking-tight leading-tight">
        Bài 2: Phần mềm máy tính
      </h1>
      <p class="text-emerald-100/90 text-sm md:text-base mt-2 max-w-3xl leading-relaxed">
        Giải mã bí mật đằng sau màn hình máy tính: Phân biệt Hệ điều hành và Phần mềm ứng dụng, 
        làm rõ mối quan hệ phụ thuộc kiến trúc 4 tầng, và làm chủ ý nghĩa của các phần mở rộng tệp tin thông dụng.
      </p>

      <!-- Metadata & Download Buttons -->
      <div class="mt-6 pt-6 border-t border-emerald-700/50 flex flex-wrap items-center justify-between gap-4">
        <div class="flex flex-wrap items-center gap-4 text-xs text-emerald-200">
          <span class="flex items-center gap-1.5"><i class="ph-bold ph-clock"></i> Thời lượng: 02 tiết (90 phút)</span>
          <span class="flex items-center gap-1.5"><i class="ph-bold ph-book-open"></i> Sách Kết nối tri thức (Trang 10–13)</span>
          <span class="flex items-center gap-1.5"><i class="ph-bold ph-check-circle"></i> Chuẩn GDPT 2018</span>
        </div>
        <div class="flex items-center gap-2">
          <a href="bai-02-phan-mem-may-tinh.docx" download class="inline-flex items-center gap-1.5 px-3 py-1.5 bg-white/10 hover:bg-white/20 text-white rounded-lg text-xs font-bold border border-white/20 transition backdrop-blur shadow-sm">
            <i class="ph-bold ph-file-doc text-blue-300"></i> Tải Giáo án Word (CV 5512)
          </a>
          <a href="bai-02-phan-mem-may-tinh.pptx" download class="inline-flex items-center gap-1.5 px-3 py-1.5 bg-amber-500 hover:bg-amber-600 text-slate-950 rounded-lg text-xs font-bold transition shadow-sm">
            <i class="ph-bold ph-presentation text-slate-950"></i> Tải Slide PowerPoint 16:9
          </a>
        </div>
      </div>
    </div>
  </section>

  <!-- MAIN CONTAINER -->
  <main class="max-w-5xl mx-auto px-4 py-8 space-y-12 flex-1">

    <!-- 1. YÊU CẦU CẦN ĐẠT -->
    <section class="bg-white rounded-2xl p-6 border border-slate-200 shadow-sm">
      <div class="flex items-center gap-3 mb-4">
        <div class="w-9 h-9 rounded-xl bg-emerald-100 text-emerald-800 flex items-center justify-center font-bold text-lg">
          <i class="ph-fill ph-target"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">1. Mục tiêu bài học (Yêu cầu cần đạt)</h2>
          <p class="text-xs text-slate-500">Chuẩn năng lực và phẩm chất môn Tin học 7 theo chương trình GDPT 2018</p>
        </div>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div class="p-4 rounded-xl bg-emerald-50/50 border border-emerald-100">
          <div class="flex items-center gap-2 text-emerald-800 font-bold text-sm mb-2">
            <i class="ph-bold ph-book"></i> Về kiến thức
          </div>
          <ul class="text-xs text-slate-700 space-y-1.5 leading-relaxed">
            <li>• Giải thích được vai trò và các chức năng cơ bản của <strong>Hệ điều hành</strong>.</li>
            <li>• Phân biệt rõ ràng giữa <strong>Hệ điều hành</strong> và <strong>Phần mềm ứng dụng</strong>.</li>
            <li>• Giải thích được <strong>mối quan hệ phụ thuộc</strong> giữa phần mềm ứng dụng và hệ điều hành.</li>
            <li>• Nêu được ý nghĩa của <strong>phần mở rộng tệp</strong> và nhận biết các loại tệp phổ biến.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-blue-50/50 border border-blue-100">
          <div class="flex items-center gap-2 text-blue-800 font-bold text-sm mb-2">
            <i class="ph-bold ph-lightning"></i> Về năng lực
          </div>
          <ul class="text-xs text-slate-700 space-y-1.5 leading-relaxed">
            <li>• <strong>NLa:</strong> Kể tên các HĐH phổ biến (Windows, Linux, macOS, Android, iOS); nhận diện loại tệp qua đuôi mở rộng.</li>
            <li>• <strong>NLc:</strong> Thao tác bật/tắt hiển thị đuôi tệp trong File Explorer; biết cách mở tệp bằng ứng dụng phù hợp (Open with).</li>
            <li>• Khám phá các tiện ích có sẵn của Windows: Paint, Voice Recorder, Media Player, Task Manager.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-amber-50/50 border border-amber-100">
          <div class="flex items-center gap-2 text-amber-800 font-bold text-sm mb-2">
            <i class="ph-bold ph-shield-check"></i> Về phẩm chất
          </div>
          <ul class="text-xs text-slate-700 space-y-1.5 leading-relaxed">
            <li>• <strong>Trách nhiệm:</strong> Ý thức cao về an toàn phần mềm, không tự ý chạy các tệp thực thi lạ (.exe, .msi, .bat).</li>
            <li>• Tôn trọng bản quyền tác giả phần mềm; ưu tiên sử dụng các phần mềm mã nguồn mở hợp pháp.</li>
            <li>• Chăm chỉ, chủ động tìm tòi khám phá cơ chế vận hành máy tính.</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- 2. KHỞI ĐỘNG TƯƠNG TÁC -->
    <section class="bg-white rounded-2xl p-6 border border-slate-200 shadow-sm">
      <div class="flex items-center gap-3 mb-4">
        <div class="w-9 h-9 rounded-xl bg-amber-100 text-amber-800 flex items-center justify-center font-bold text-lg">
          <i class="ph-fill ph-rocket-launch"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">2. Khởi động: Bí mật sau nút nguồn máy tính</h2>
          <p class="text-xs text-slate-500">Cùng suy ngẫm về những gì diễn ra từ lúc bật máy đến khi mở một ứng dụng</p>
        </div>
      </div>

      <div class="bg-gradient-to-r from-amber-50 via-orange-50 to-amber-50 border border-amber-200/80 rounded-xl p-5">
        <p class="text-sm text-slate-700 leading-relaxed">
          <span class="font-bold text-amber-900">🎬 Tình huống thực tế:</span> Khi em bấm nút nguồn trên thân máy tính để bàn hoặc laptop, 
          màn hình chưa thể vào ngay phần mềm Word hay Paint. Ta phải đợi vài chục giây để máy tính kiểm tra phần cứng, 
          hiển thị logo, con trỏ xoay tròn, nạp các chương trình nền và xuất hiện màn hình làm việc Desktop. 
          Lúc đó, ta mới nháy đúp chuột vào biểu tượng Word để bắt đầu gõ văn bản.
        </p>
        <div class="mt-4 p-4 bg-white rounded-lg border border-amber-200">
          <h4 class="text-xs font-bold text-amber-900 uppercase tracking-wide mb-2">Câu hỏi khởi động:</h4>
          <p class="text-sm font-medium text-slate-800 mb-3">
            Theo em, chương trình nào đã chịu trách nhiệm điều khiển máy tính trong suốt giai đoạn chờ đó? 
            Nếu không có chương trình này, phần mềm Word hay Paint có thể tự khởi động được không?
          </p>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs">
            <button onclick="checkWarmupAnswer('A')" class="p-2.5 rounded-lg border border-slate-200 hover:border-emerald-500 hover:bg-emerald-50 text-left transition flex items-start gap-2">
              <span class="font-bold text-slate-600">A.</span> 
              <span>Word tự khởi động máy tính và tự điều khiển bàn phím, màn hình.</span>
            </button>
            <button onclick="checkWarmupAnswer('B')" class="p-2.5 rounded-lg border border-slate-200 hover:border-emerald-500 hover:bg-emerald-50 text-left transition flex items-start gap-2">
              <span class="font-bold text-slate-600">B.</span> 
              <span class="font-medium text-emerald-900">Hệ điều hành (ví dụ Windows) khởi động trước, quản lý phần cứng và tạo môi trường cho Word, Paint chạy.</span>
            </button>
            <button onclick="checkWarmupAnswer('C')" class="p-2.5 rounded-lg border border-slate-200 hover:border-emerald-500 hover:bg-emerald-50 text-left transition flex items-start gap-2">
              <span class="font-bold text-slate-600">C.</span> 
              <span>Máy tính tự hoạt động nhờ điện năng thuần túy, không cần bất kỳ phần mềm nào.</span>
            </button>
            <button onclick="checkWarmupAnswer('D')" class="p-2.5 rounded-lg border border-slate-200 hover:border-emerald-500 hover:bg-emerald-50 text-left transition flex items-start gap-2">
              <span class="font-bold text-slate-600">D.</span> 
              <span>Trình duyệt Google Chrome chịu trách nhiệm điều khiển toàn bộ bộ nhớ và ổ cứng.</span>
            </button>
          </div>
          <div id="warmupFeedback" class="mt-3 hidden p-3 rounded-lg text-xs leading-relaxed"></div>
        </div>
      </div>
    </section>

    <!-- 3. KHÁM PHÁ KIẾN THỨC CỐT LÕI (TABS) -->
    <section class="bg-white rounded-2xl p-6 border border-slate-200 shadow-sm">
      <div class="flex items-center gap-3 mb-4">
        <div class="w-9 h-9 rounded-xl bg-teal-100 text-teal-800 flex items-center justify-center font-bold text-lg">
          <i class="ph-fill ph-compass"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">3. Khám phá kiến thức cốt lõi</h2>
          <p class="text-xs text-slate-500">Tìm hiểu 4 nội dung trọng tâm của Bài 2 qua hệ thống thẻ trực quan</p>
        </div>
      </div>

      <!-- Navigation Tabs -->
      <div class="flex flex-wrap gap-2 border-b border-slate-200 pb-3 mb-6">
        <button onclick="switchTheoryTab('os')" id="tabBtn-os" class="px-4 py-2 rounded-xl text-xs font-bold transition flex items-center gap-1.5 tab-active">
          <i class="ph-bold ph-cpu"></i> 1. Hệ điều hành (OS)
        </button>
        <button onclick="switchTheoryTab('app')" id="tabBtn-app" class="px-4 py-2 rounded-xl text-xs font-bold bg-slate-100 text-slate-700 hover:bg-slate-200 transition flex items-center gap-1.5">
          <i class="ph-bold ph-squares-four"></i> 2. Phần mềm ứng dụng
        </button>
        <button onclick="switchTheoryTab('rel')" id="tabBtn-rel" class="px-4 py-2 rounded-xl text-xs font-bold bg-slate-100 text-slate-700 hover:bg-slate-200 transition flex items-center gap-1.5">
          <i class="ph-bold ph-stack"></i> 3. Mối quan hệ phân tầng
        </button>
        <button onclick="switchTheoryTab('ext')" id="tabBtn-ext" class="px-4 py-2 rounded-xl text-xs font-bold bg-slate-100 text-slate-700 hover:bg-slate-200 transition flex items-center gap-1.5">
          <i class="ph-bold ph-file-text"></i> 4. Phần mở rộng tệp
        </button>
      </div>

      <!-- Tab Content 1: Hệ điều hành -->
      <div id="theoryTab-os" class="space-y-4">
        <div class="p-4 rounded-xl bg-emerald-50 border border-emerald-200">
          <h3 class="text-sm font-bold text-emerald-900 mb-1 flex items-center gap-2">
            <i class="ph-bold ph-info"></i> Hệ điều hành (Operating System - OS) là gì?
          </h3>
          <p class="text-xs text-slate-700 leading-relaxed">
            <strong>Hệ điều hành</strong> là phần mềm hệ thống quan trọng nhất trên máy tính, trực tiếp điều khiển toàn bộ tài nguyên phần cứng, 
            tổ chức quản lý dữ liệu và cung cấp môi trường làm việc để các phần mềm ứng dụng vận hành.
          </p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="p-4 rounded-xl border border-slate-200 bg-white">
            <h4 class="text-xs font-bold text-slate-900 uppercase tracking-wide mb-3 flex items-center gap-1.5 text-emerald-800">
              <i class="ph-fill ph-gear-six"></i> 5 Chức năng cốt lõi của Hệ điều hành
            </h4>
            <ul class="text-xs text-slate-700 space-y-2 leading-relaxed">
              <li class="flex items-start gap-2">
                <span class="w-5 h-5 rounded bg-emerald-100 text-emerald-800 font-bold flex items-center justify-center text-[10px] shrink-0">1</span>
                <div><strong>Quản lý phần cứng:</strong> Điều khiển và phân phối CPU, bộ nhớ RAM, ổ đĩa và các thiết bị vào - ra (chuột, phím, màn hình, máy in).</div>
              </li>
              <li class="flex items-start gap-2">
                <span class="w-5 h-5 rounded bg-emerald-100 text-emerald-800 font-bold flex items-center justify-center text-[10px] shrink-0">2</span>
                <div><strong>Quản lý tệp tin và thư mục:</strong> Tổ chức lưu trữ, đọc/ghi tệp tin trên ổ cứng hoặc thẻ nhớ một cách khoa học, an toàn.</div>
              </li>
              <li class="flex items-start gap-2">
                <span class="w-5 h-5 rounded bg-emerald-100 text-emerald-800 font-bold flex items-center justify-center text-[10px] shrink-0">3</span>
                <div><strong>Giao diện người dùng:</strong> Cung cấp giao diện đồ họa trực quan (GUI: Desktop, Icon, Cửa sổ, Con trỏ chuột) để con người tương tác dễ dàng.</div>
              </li>
              <li class="flex items-start gap-2">
                <span class="w-5 h-5 rounded bg-emerald-100 text-emerald-800 font-bold flex items-center justify-center text-[10px] shrink-0">4</span>
                <div><strong>Môi trường thực thi ứng dụng:</strong> Nạp phần mềm ứng dụng vào RAM, cấp quyền thực thi và giám sát đa nhiệm nhiều ứng dụng cùng lúc.</div>
              </li>
              <li class="flex items-start gap-2">
                <span class="w-5 h-5 rounded bg-emerald-100 text-emerald-800 font-bold flex items-center justify-center text-[10px] shrink-0">5</span>
                <div><strong>Quản trị hệ thống:</strong> Quản lý đồng hồ thời gian thực RTC (SBT 2.14), thiết lập mạng, bảo mật, quản lý tài khoản người dùng.</div>
              </li>
            </ul>
          </div>

          <div class="p-4 rounded-xl border border-slate-200 bg-white">
            <h4 class="text-xs font-bold text-slate-900 uppercase tracking-wide mb-3 flex items-center gap-1.5 text-blue-800">
              <i class="ph-fill ph-devices"></i> Các Hệ điều hành thông dụng hiện nay
            </h4>
            <div class="space-y-3">
              <div class="p-2.5 rounded-lg bg-slate-50 border border-slate-200">
                <div class="font-bold text-xs text-slate-800 mb-1 flex items-center justify-between">
                  <span>💻 Dành cho Máy tính bàn & Laptop:</span>
                  <span class="text-[10px] text-emerald-700 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">PC / Laptop</span>
                </div>
                <ul class="text-xs text-slate-600 space-y-1">
                  <li>• <strong>Windows:</strong> HĐH phổ biến nhất thế giới do Microsoft phát triển (Windows 10, Windows 11).</li>
                  <li>• <strong>macOS:</strong> HĐH độc quyền của Apple dành riêng cho dòng máy tính Mac / MacBook.</li>
                  <li>• <strong>Linux:</strong> HĐH mã nguồn mở tự do, bảo mật cao (Ubuntu, Fedora, Mint), rất phổ biến trên máy chủ server.</li>
                </ul>
              </div>

              <div class="p-2.5 rounded-lg bg-slate-50 border border-slate-200">
                <div class="font-bold text-xs text-slate-800 mb-1 flex items-center justify-between">
                  <span>📱 Dành cho Thiết bị di động:</span>
                  <span class="text-[10px] text-blue-700 bg-blue-50 px-2 py-0.5 rounded border border-blue-200">Mobile / Tablet</span>
                </div>
                <ul class="text-xs text-slate-600 space-y-1">
                  <li>• <strong>Android:</strong> HĐH di động mã nguồn mở của Google, dùng trên điện thoại Samsung, Xiaomi, Oppo...</li>
                  <li>• <strong>iOS:</strong> HĐH di động tối ưu mượt mà độc quyền của Apple dành cho iPhone và iPad (iPadOS).</li>
                </ul>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Tab Content 2: Phần mềm ứng dụng -->
      <div id="theoryTab-app" class="space-y-4 hidden">
        <div class="p-4 rounded-xl bg-blue-50 border border-blue-200">
          <h3 class="text-sm font-bold text-blue-900 mb-1 flex items-center gap-2">
            <i class="ph-bold ph-app-window"></i> Phần mềm ứng dụng (Application Software) là gì?
          </h3>
          <p class="text-xs text-slate-700 leading-relaxed">
            <strong>Phần mềm ứng dụng</strong> là những chương trình được cài đặt trên nền hệ điều hành nhằm hỗ trợ con người giải quyết các công việc chuyên biệt 
            như soạn thảo văn bản, tính toán, vẽ tranh, giải trí, học tập và liên lạc.
          </p>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-xs text-left border border-slate-200 rounded-xl overflow-hidden">
            <thead class="bg-emerald-900 text-white">
              <tr>
                <th class="p-3">Nhóm ứng dụng</th>
                <th class="p-3">Phần mềm tiêu biểu</th>
                <th class="p-3">Chức năng & Nhiệm vụ chuyên biệt</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-200">
              <tr class="hover:bg-slate-50">
                <td class="p-3 font-semibold text-slate-800">Soạn thảo văn bản</td>
                <td class="p-3 text-blue-700 font-medium">MS Word, Google Docs, LibreOffice Writer</td>
                <td class="p-3 text-slate-600">Gõ bài tập làm văn, làm báo cáo, thay đổi phông chữ (SBT 2.3), tìm kiếm từ trong văn bản (SBT 2.2).</td>
              </tr>
              <tr class="hover:bg-slate-50 bg-slate-50/50">
                <td class="p-3 font-semibold text-slate-800">Trình chiếu & Thuyết trình</td>
                <td class="p-3 text-blue-700 font-medium">MS PowerPoint, Canva, Google Slides</td>
                <td class="p-3 text-slate-600">Thiết kế slide trình bày bài học, bài thuyết trình báo cáo dự án (SBT 2.5).</td>
              </tr>
              <tr class="hover:bg-slate-50">
                <td class="p-3 font-semibold text-slate-800">Bảng tính điện tử</td>
                <td class="p-3 text-blue-700 font-medium">MS Excel, Google Sheets</td>
                <td class="p-3 text-slate-600">Lập bảng số liệu, tính điểm trung bình (SBT 2.16), vẽ biểu đồ thống kê.</td>
              </tr>
              <tr class="hover:bg-slate-50 bg-slate-50/50">
                <td class="p-3 font-semibold text-slate-800">Xử lý đồ họa & ảnh</td>
                <td class="p-3 text-blue-700 font-medium">Microsoft Paint, Photoshop, GIMP</td>
                <td class="p-3 text-slate-600">Vẽ tranh, cắt ghép ảnh, chỉnh sửa ảnh (Paint có sẵn khi cài Windows - SBT 2.1, 2.11).</td>
              </tr>
              <tr class="hover:bg-slate-50">
                <td class="p-3 font-semibold text-slate-800">Ghi âm & Đa phương tiện</td>
                <td class="p-3 text-blue-700 font-medium">Voice Recorder, Windows Media Player</td>
                <td class="p-3 text-slate-600">Ghi âm giọng nói (SBT 2.12); nghe nhạc .mp3, xem video .mp4 (SBT 2.13).</td>
              </tr>
              <tr class="hover:bg-slate-50 bg-slate-50/50">
                <td class="p-3 font-semibold text-slate-800">Lập trình & Học tập</td>
                <td class="p-3 text-blue-700 font-medium">Scratch, Python, XMind, GeoGebra</td>
                <td class="p-3 text-slate-600">Học lập trình kéo thả, vẽ hình học động, vẽ sơ đồ tư duy (SBT 2.4).</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Tab Content 3: Mối quan hệ phân tầng -->
      <div id="theoryTab-rel" class="space-y-4 hidden">
        <div class="p-4 rounded-xl bg-amber-50 border border-amber-200">
          <h3 class="text-sm font-bold text-amber-900 mb-1 flex items-center gap-2">
            <i class="ph-bold ph-stack"></i> Mô hình Phân tầng Kiến trúc Máy tính & Tính Phụ thuộc
          </h3>
          <p class="text-xs text-slate-700 leading-relaxed">
            Hệ thống máy tính hoạt động theo mô hình 4 tầng phân cấp rõ rệt. Mỗi tầng chỉ giao tiếp với tầng ngay trên và ngay dưới nó.
          </p>
        </div>

        <div class="p-5 bg-slate-900 text-white rounded-xl space-y-3">
          <div class="p-3 rounded-lg bg-emerald-600 text-center font-bold text-xs flex items-center justify-between">
            <span>👤 TẦNG 1: NGƯỜI DÙNG (USER)</span>
            <span class="text-[11px] font-normal text-emerald-100">Ra lệnh qua chuột, bàn phím, màn hình</span>
          </div>
          <div class="text-center text-slate-400 text-xs">↕ Tương tác trực tiếp</div>
          <div class="p-3 rounded-lg bg-blue-600 text-center font-bold text-xs flex items-center justify-between">
            <span>📦 TẦNG 2: PHẦN MỀM ỨNG DỤNG (MS Word, Paint, Chrome, Scratch...)</span>
            <span class="text-[11px] font-normal text-blue-100">Yêu cầu nạp tệp, in ấn, lưu trữ</span>
          </div>
          <div class="text-center text-slate-400 text-xs">↕ Phụ thuộc & Giao tiếp qua API</div>
          <div class="p-3 rounded-lg bg-teal-600 text-center font-bold text-xs flex items-center justify-between">
            <span>⚙️ TẦNG 3: HỆ ĐIỀU HÀNH (Windows, Linux, macOS, Android...)</span>
            <span class="text-[11px] font-normal text-teal-100">Điều phối CPU, RAM, ổ cứng, bảo mật</span>
          </div>
          <div class="text-center text-slate-400 text-xs">↕ Điều khiển tín hiệu vật lý</div>
          <div class="p-3 rounded-lg bg-slate-700 text-center font-bold text-xs flex items-center justify-between">
            <span>🖥️ TẦNG 4: PHẦN CỨNG MÁY TÍNH (CPU, RAM, Ổ cứng SSD, Chuột, Bàn phím, Màn hình)</span>
            <span class="text-[11px] font-normal text-slate-300">Thực thi xung điện & bit 0, 1</span>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-white border border-slate-200">
          <h4 class="text-xs font-bold text-slate-900 uppercase tracking-wide mb-2">Quy luật phụ thuộc cốt lõi (SBT 2.15):</h4>
          <p class="text-xs text-slate-700 leading-relaxed">
            👉 <strong>Phần mềm ứng dụng PHỤ THUỘC vào hệ điều hành:</strong> Nếu không có HĐH, phần mềm ứng dụng không thể khởi động, không thể đọc/ghi tệp, và không thể hiển thị kết quả lên màn hình.<br>
            👉 <strong>Hệ điều hành ĐỘC LẬP hơn:</strong> Khi vừa bật máy xong, chưa có ứng dụng nào mở (Word, Paint chưa chạy), HĐH vẫn vận hành hoàn toàn ổn định và sẵn sàng tiếp nhận yêu cầu.
          </p>
        </div>
      </div>

      <!-- Tab Content 4: Phần mở rộng tệp -->
      <div id="theoryTab-ext" class="space-y-4 hidden">
        <div class="p-4 rounded-xl bg-purple-50 border border-purple-200">
          <h3 class="text-sm font-bold text-purple-900 mb-1 flex items-center gap-2">
            <i class="ph-bold ph-file-text"></i> Cấu trúc Tên tệp & Vai trò của Phần mở rộng (File Extension)
          </h3>
          <p class="text-xs text-slate-700 leading-relaxed">
            Mỗi tệp tin trong máy tính được đặt theo quy tắc: <code class="bg-purple-100 text-purple-900 px-1.5 py-0.5 rounded font-mono font-bold">&lt;Tên tệp&gt;.&lt;Phần mở rộng&gt;</code> 
            (phân cách bởi dấu chấm <code class="font-bold">.</code>).
          </p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="p-4 rounded-xl border border-slate-200 bg-white space-y-2 text-xs">
            <div class="font-bold text-slate-900 uppercase tracking-wide mb-1 text-purple-900">1. Phần tên (File Name)</div>
            <p class="text-slate-600 leading-relaxed">
              Do người dùng đặt khi tạo hoặc lưu tệp. Phần tên mang tính gợi nhớ nội dung chứa trong tệp (ví dụ: <code class="text-emerald-700 font-semibold">CaDao</code>, <code class="text-emerald-700 font-semibold">BaiKiemTraTin7</code>).
            </p>
            <div class="font-bold text-slate-900 uppercase tracking-wide mt-3 mb-1 text-purple-900">2. Phần mở rộng (Extension)</div>
            <p class="text-slate-600 leading-relaxed">
              Thường gồm từ 2 đến 4 ký tự sau dấu chấm cuối cùng (ví dụ: <code class="text-purple-700 font-bold">.docx</code>, <code class="text-purple-700 font-bold">.mp3</code>). 
              Phần này do phần mềm tự động gán vào khi lưu tệp.
            </p>
          </div>

          <div class="p-4 rounded-xl border border-slate-200 bg-white space-y-2 text-xs">
            <div class="font-bold text-slate-900 uppercase tracking-wide mb-1 text-emerald-900">Tại sao Hệ điều hành cần Phần mở rộng?</div>
            <ul class="text-slate-600 space-y-1.5 leading-relaxed">
              <li>• <strong>Xác định loại tệp:</strong> Giúp HĐH biết đây là văn bản, ảnh, âm thanh, video hay chương trình.</li>
              <li>• <strong>Tự động chỉ định phần mềm mở:</strong> Khi nháy đúp chuột vào <code class="font-mono">BaiTap.docx</code>, HĐH tự động gọi Microsoft Word để mở.</li>
              <li>• <strong>Cảnh báo an toàn:</strong> Giúp người dùng nhận diện các tệp chương trình máy tính có thể tự thực thi (<code class="text-red-600 font-bold">.exe, .msi, .bat</code>) để phòng tránh virus.</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- 4. PHÒNG THỰC HÀNH ẢO: SIMULATOR KIẾN TRÚC PHÂN TẦNG -->
    <section class="bg-white rounded-2xl p-6 border border-slate-200 shadow-sm">
      <div class="flex items-center gap-3 mb-4">
        <div class="w-9 h-9 rounded-xl bg-indigo-100 text-indigo-800 flex items-center justify-center font-bold text-lg">
          <i class="ph-fill ph-circuit-board"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">4. Phòng thực hành ảo: Simulator Tương tác Phân tầng Máy tính</h2>
          <p class="text-xs text-slate-500">Mô phỏng trực quan dòng dữ liệu và vai trò điều phối của Hệ điều hành trong các tác vụ đời thực</p>
        </div>
      </div>

      <div class="bg-slate-900 text-white rounded-xl p-5">
        <div class="flex flex-wrap items-center justify-between gap-3 pb-4 border-b border-slate-800">
          <div>
            <span class="text-xs uppercase tracking-wider text-emerald-400 font-bold">Thao tác mô phỏng</span>
            <h3 class="text-sm font-bold text-white">Chọn một kịch bản tác vụ bên dưới để xem luồng tương tác:</h3>
          </div>
          <div class="flex flex-wrap gap-2 text-xs">
            <button onclick="runLayerSimulation('openWord')" class="px-3 py-1.5 rounded-lg bg-teal-600 hover:bg-teal-500 text-white font-medium transition flex items-center gap-1.5">
              <i class="ph-bold ph-play"></i> Mở tệp CaDao.docx
            </button>
            <button onclick="runLayerSimulation('printDoc')" class="px-3 py-1.5 rounded-lg bg-blue-600 hover:bg-blue-500 text-white font-medium transition flex items-center gap-1.5">
              <i class="ph-bold ph-printer"></i> In văn bản ra máy in
            </button>
            <button onclick="runLayerSimulation('changeTime')" class="px-3 py-1.5 rounded-lg bg-amber-600 hover:bg-amber-500 text-white font-medium transition flex items-center gap-1.5">
              <i class="ph-bold ph-clock"></i> Đổi ngày giờ hệ thống
            </button>
            <button onclick="runLayerSimulation('noOS')" class="px-3 py-1.5 rounded-lg bg-rose-600 hover:bg-rose-500 text-white font-medium transition flex items-center gap-1.5">
              <i class="ph-bold ph-skull"></i> Không có Hệ điều hành?
            </button>
          </div>
        </div>

        <!-- 4 Interactive Layers Visual Stack -->
        <div class="mt-6 grid grid-cols-1 gap-3 max-w-3xl mx-auto">
          <!-- Layer 1: User -->
          <div id="sim-layer-1" class="layer-card p-3 rounded-xl bg-slate-800/90 border border-slate-700 flex items-center justify-between">
            <div class="flex items-center gap-3">
              <div class="w-8 h-8 rounded-lg bg-emerald-500/20 text-emerald-400 flex items-center justify-center font-bold">
                <i class="ph-bold ph-user"></i>
              </div>
              <div>
                <div class="text-xs font-bold text-white">Tầng 1: NGƯỜI DÙNG (USER)</div>
                <div class="text-[11px] text-slate-400" id="sim-text-1">Trạng thái: Đang ngồi trước máy tính</div>
              </div>
            </div>
            <span class="text-xs px-2 py-0.5 rounded bg-slate-700 text-slate-300 font-mono" id="sim-badge-1">Ready</span>
          </div>

          <!-- Flow Arrow 1-2 -->
          <div class="text-center text-slate-500 text-xs py-0.5" id="sim-arrow-1">↓</div>

          <!-- Layer 2: Apps -->
          <div id="sim-layer-2" class="layer-card p-3 rounded-xl bg-slate-800/90 border border-slate-700 flex items-center justify-between">
            <div class="flex items-center gap-3">
              <div class="w-8 h-8 rounded-lg bg-blue-500/20 text-blue-400 flex items-center justify-center font-bold">
                <i class="ph-bold ph-app-window"></i>
              </div>
              <div>
                <div class="text-xs font-bold text-white">Tầng 2: PHẦN MỀM ỨNG DỤNG (MS Word, Excel, Paint, Media Player...)</div>
                <div class="text-[11px] text-slate-400" id="sim-text-2">Trạng thái: Chờ lệnh nạp</div>
              </div>
            </div>
            <span class="text-xs px-2 py-0.5 rounded bg-slate-700 text-slate-300 font-mono" id="sim-badge-2">Idle</span>
          </div>

          <!-- Flow Arrow 2-3 -->
          <div class="text-center text-slate-500 text-xs py-0.5" id="sim-arrow-2">↓</div>

          <!-- Layer 3: OS -->
          <div id="sim-layer-3" class="layer-card p-3 rounded-xl bg-slate-800/90 border border-slate-700 flex items-center justify-between">
            <div class="flex items-center gap-3">
              <div class="w-8 h-8 rounded-lg bg-teal-500/20 text-teal-400 flex items-center justify-center font-bold">
                <i class="ph-bold ph-gear-six"></i>
              </div>
              <div>
                <div class="text-xs font-bold text-white">Tầng 3: HỆ ĐIỀU HÀNH (Windows 11 / Linux / macOS)</div>
                <div class="text-[11px] text-slate-400" id="sim-text-3">Trạng thái: Thường trực quản lý tài nguyên và tệp tin</div>
              </div>
            </div>
            <span class="text-xs px-2 py-0.5 rounded bg-emerald-900/60 text-emerald-300 border border-emerald-500/30 font-mono" id="sim-badge-3">Running</span>
          </div>

          <!-- Flow Arrow 3-4 -->
          <div class="text-center text-slate-500 text-xs py-0.5" id="sim-arrow-3">↓</div>

          <!-- Layer 4: Hardware -->
          <div id="sim-layer-4" class="layer-card p-3 rounded-xl bg-slate-800/90 border border-slate-700 flex items-center justify-between">
            <div class="flex items-center gap-3">
              <div class="w-8 h-8 rounded-lg bg-amber-500/20 text-amber-400 flex items-center justify-center font-bold">
                <i class="ph-bold ph-cpu"></i>
              </div>
              <div>
                <div class="text-xs font-bold text-white">Tầng 4: PHẦN CỨNG (CPU, RAM, Ổ cứng SSD, Màn hình, Máy in, RTC)</div>
                <div class="text-[11px] text-slate-400" id="sim-text-4">Trạng thái: Nguồn điện ổn định, sẵn sàng nhận tín hiệu</div>
              </div>
            </div>
            <span class="text-xs px-2 py-0.5 rounded bg-slate-700 text-slate-300 font-mono" id="sim-badge-4">Active</span>
          </div>
        </div>

        <!-- Simulation Narrative Box -->
        <div id="simConsole" class="mt-5 p-3.5 rounded-lg bg-black/60 border border-slate-700 font-mono text-xs text-slate-300 space-y-1">
          <div class="text-emerald-400 font-bold">[VietTeach OS Kernel Monitor] Sẵn sàng mô phỏng... Nhấp chọn một tác vụ phía trên!</div>
        </div>
      </div>
    </section>

    <!-- 5. BÀI TẬP PHÂN LOẠI ĐUÔI MỞ RỘNG TỆP TIN TƯƠNG TÁC -->
    <section class="bg-white rounded-2xl p-6 border border-slate-200 shadow-sm">
      <div class="flex items-center gap-3 mb-4">
        <div class="w-9 h-9 rounded-xl bg-purple-100 text-purple-800 flex items-center justify-center font-bold text-lg">
          <i class="ph-fill ph-tag"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">5. Bài tập tương tác: Bộ giải mã phần mở rộng tệp tin (SBT 2.8 – 2.10)</h2>
          <p class="text-xs text-slate-500">Nhấp chọn tệp tin bên dưới rồi nhấp vào nhóm loại tệp tương ứng để phân loại</p>
        </div>
      </div>

      <!-- File Items to Classify -->
      <div class="mb-5 p-4 rounded-xl bg-slate-50 border border-slate-200">
        <div class="text-xs font-bold text-slate-700 uppercase tracking-wide mb-3 flex items-center justify-between">
          <span>Danh sách tệp tin cần phân loại:</span>
          <span id="classifyScoreBadge" class="text-emerald-700 font-bold">Đã phân loại: 0/8 tệp</span>
        </div>
        <div class="flex flex-wrap gap-2" id="filePool">
          <div onclick="selectFileToClassify(this, 'CaDao_VietNam.docx', 'doc')" class="file-badge px-3 py-1.5 rounded-lg bg-white border border-slate-300 text-xs font-medium text-slate-800 shadow-sm hover:border-emerald-500 flex items-center gap-1.5">
            <i class="ph-fill ph-file-doc text-blue-600"></i> CaDao_VietNam.docx
          </div>
          <div onclick="selectFileToClassify(this, 'MuaThu_HaNoi.mp3', 'audio')" class="file-badge px-3 py-1.5 rounded-lg bg-white border border-slate-300 text-xs font-medium text-slate-800 shadow-sm hover:border-emerald-500 flex items-center gap-1.5">
            <i class="ph-fill ph-file-audio text-amber-600"></i> MuaThu_HaNoi.mp3
          </div>
          <div onclick="selectFileToClassify(this, 'AnhKyNiem_Lop7A.png', 'image')" class="file-badge px-3 py-1.5 rounded-lg bg-white border border-slate-300 text-xs font-medium text-slate-800 shadow-sm hover:border-emerald-500 flex items-center gap-1.5">
            <i class="ph-fill ph-file-image text-emerald-600"></i> AnhKyNiem_Lop7A.png
          </div>
          <div onclick="selectFileToClassify(this, 'BaiGiang_TinHoc7.mp4', 'video')" class="file-badge px-3 py-1.5 rounded-lg bg-white border border-slate-300 text-xs font-medium text-slate-800 shadow-sm hover:border-emerald-500 flex items-center gap-1.5">
            <i class="ph-fill ph-file-video text-rose-600"></i> BaiGiang_TinHoc7.mp4
          </div>
          <div onclick="selectFileToClassify(this, 'CaiDat_Unikey.exe', 'exec')" class="file-badge px-3 py-1.5 rounded-lg bg-white border border-slate-300 text-xs font-medium text-slate-800 shadow-sm hover:border-emerald-500 flex items-center gap-1.5">
            <i class="ph-fill ph-file-code text-purple-600"></i> CaiDat_Unikey.exe
          </div>
          <div onclick="selectFileToClassify(this, 'BangDiem_HocKy1.xlsx', 'doc')" class="file-badge px-3 py-1.5 rounded-lg bg-white border border-slate-300 text-xs font-medium text-slate-800 shadow-sm hover:border-emerald-500 flex items-center gap-1.5">
            <i class="ph-fill ph-file-xls text-green-600"></i> BangDiem_HocKy1.xlsx
          </div>
          <div onclick="selectFileToClassify(this, 'GhiAm_TiengAnh.m4a', 'audio')" class="file-badge px-3 py-1.5 rounded-lg bg-white border border-slate-300 text-xs font-medium text-slate-800 shadow-sm hover:border-emerald-500 flex items-center gap-1.5">
            <i class="ph-fill ph-microphone text-orange-600"></i> GhiAm_TiengAnh.m4a
          </div>
          <div onclick="selectFileToClassify(this, 'Setup_WinRAR.msi', 'exec')" class="file-badge px-3 py-1.5 rounded-lg bg-white border border-slate-300 text-xs font-medium text-slate-800 shadow-sm hover:border-emerald-500 flex items-center gap-1.5">
            <i class="ph-fill ph-file-archive text-indigo-600"></i> Setup_WinRAR.msi
          </div>
        </div>
      </div>

      <!-- Classification Target Boxes -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-3">
        <!-- Box 1: Văn bản -->
        <div onclick="dropFileToCategory('doc')" class="p-3 rounded-xl border-2 border-dashed border-blue-300 bg-blue-50/40 hover:bg-blue-50 transition min-h-[140px] flex flex-col cursor-pointer">
          <div class="text-xs font-bold text-blue-900 mb-2 flex items-center gap-1.5">
            <i class="ph-fill ph-file-text"></i> Văn bản & Bảng tính
          </div>
          <div id="box-doc" class="space-y-1.5 flex-1"></div>
        </div>

        <!-- Box 2: Âm thanh -->
        <div onclick="dropFileToCategory('audio')" class="p-3 rounded-xl border-2 border-dashed border-amber-300 bg-amber-50/40 hover:bg-amber-50 transition min-h-[140px] flex flex-col cursor-pointer">
          <div class="text-xs font-bold text-amber-900 mb-2 flex items-center gap-1.5">
            <i class="ph-fill ph-music-notes"></i> Âm thanh (.mp3, .m4a)
          </div>
          <div id="box-audio" class="space-y-1.5 flex-1"></div>
        </div>

        <!-- Box 3: Hình ảnh -->
        <div onclick="dropFileToCategory('image')" class="p-3 rounded-xl border-2 border-dashed border-emerald-300 bg-emerald-50/40 hover:bg-emerald-50 transition min-h-[140px] flex flex-col cursor-pointer">
          <div class="text-xs font-bold text-emerald-900 mb-2 flex items-center gap-1.5">
            <i class="ph-fill ph-image"></i> Hình ảnh (.png, .jpg)
          </div>
          <div id="box-image" class="space-y-1.5 flex-1"></div>
        </div>

        <!-- Box 4: Video -->
        <div onclick="dropFileToCategory('video')" class="p-3 rounded-xl border-2 border-dashed border-rose-300 bg-rose-50/40 hover:bg-rose-50 transition min-h-[140px] flex flex-col cursor-pointer">
          <div class="text-xs font-bold text-rose-900 mb-2 flex items-center gap-1.5">
            <i class="ph-fill ph-film-strip"></i> Video (.mp4, .avi)
          </div>
          <div id="box-video" class="space-y-1.5 flex-1"></div>
        </div>

        <!-- Box 5: Chương trình thực thi -->
        <div onclick="dropFileToCategory('exec')" class="p-3 rounded-xl border-2 border-dashed border-purple-300 bg-purple-50/40 hover:bg-purple-50 transition min-h-[140px] flex flex-col cursor-pointer">
          <div class="text-xs font-bold text-purple-900 mb-2 flex items-center gap-1.5">
            <i class="ph-fill ph-gear"></i> Chương trình (.exe, .msi)
          </div>
          <div id="box-exec" class="space-y-1.5 flex-1"></div>
        </div>
      </div>
      <div id="classifyFeedback" class="mt-3 hidden p-3 rounded-lg text-xs"></div>
    </section>

    <!-- 6. ĐÁNH GIÁ TRẮC NGHIỆM 3 ĐỊNH DẠNG CHUẨN GDPT 2018 -->
    <section class="bg-white rounded-2xl p-6 border border-slate-200 shadow-sm">
      <div class="flex items-center gap-3 mb-4">
        <div class="w-9 h-9 rounded-xl bg-emerald-100 text-emerald-800 flex items-center justify-center font-bold text-lg">
          <i class="ph-fill ph-exam"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">6. Đánh giá trắc nghiệm 3 định dạng chuẩn GDPT 2018</h2>
          <p class="text-xs text-slate-500">Kiểm tra toàn diện năng lực nhận biết, thông hiểu và vận dụng kèm chấm điểm tức thì</p>
        </div>
      </div>

      <!-- Form Quizzes -->
      <form id="quizForm" onsubmit="event.preventDefault(); gradeAllQuizzes();" class="space-y-6">

        <!-- DẠNG 1: Nhiều lựa chọn -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-emerald-900 uppercase tracking-wider border-b border-emerald-100 pb-2">
            Phần I: Câu hỏi trắc nghiệm nhiều phương án lựa chọn (Chọn 1 đáp án đúng nhất)
          </div>

          <!-- Q1 -->
          <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50">
            <p class="text-xs font-bold text-slate-800 mb-2">
              Câu 1 (SBT 2.2): Việc nào sau đây KHÔNG THUỘC chức năng của hệ điều hành?
            </p>
            <div class="space-y-1.5 text-xs text-slate-700">
              <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q1" value="A" class="text-emerald-600"> <span>A. Quản lí tệp CaDao.docx lưu trên ổ đĩa cứng.</span>
              </label>
              <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q1" value="B" class="text-emerald-600"> <span>B. Tìm kiếm từ "quê hương" trong tệp CaDao.docx.</span>
              </label>
              <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q1" value="C" class="text-emerald-600"> <span>C. Quản lí các thiết bị vào – ra.</span>
              </label>
              <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q1" value="D" class="text-emerald-600"> <span>D. Quản lí các phần mềm ứng dụng khi chúng đang chạy.</span>
              </label>
            </div>
          </div>

          <!-- Q2 -->
          <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50">
            <p class="text-xs font-bold text-slate-800 mb-2">
              Câu 2 (SBT 2.7): Nhóm nào sau đây CHỨA phần mềm KHÔNG PHẢI là hệ điều hành?
            </p>
            <div class="space-y-1.5 text-xs text-slate-700">
              <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q2" value="A" class="text-emerald-600"> <span>A. Windows, Linux, macOS.</span>
              </label>
              <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q2" value="B" class="text-emerald-600"> <span>B. Android, iOS, Windows.</span>
              </label>
              <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q2" value="C" class="text-emerald-600"> <span>C. Windows, Google Chrome, Linux.</span>
              </label>
              <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q2" value="D" class="text-emerald-600"> <span>D. iOS, macOS, Windows.</span>
              </label>
            </div>
          </div>
        </div>

        <!-- DẠNG 2: Đúng / Sai -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-emerald-900 uppercase tracking-wider border-b border-emerald-100 pb-2">
            Phần II: Câu trắc nghiệm Đúng / Sai (Xét tính đúng hoặc sai của từng nhận định)
          </div>

          <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50">
            <p class="text-xs font-bold text-slate-800 mb-3">
              Câu 3: Khi nói về mối quan hệ giữa Hệ điều hành, Phần mềm ứng dụng và Phần mở rộng tệp tin:
            </p>
            <div class="space-y-2 text-xs">
              <div class="p-2.5 rounded-lg bg-white border border-slate-200 flex items-center justify-between">
                <span class="max-w-xl">a) Phần mềm ứng dụng phụ thuộc vào hệ điều hành; cần môi trường HĐH cung cấp để hoạt động.</span>
                <div class="flex items-center gap-3 shrink-0">
                  <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="q3_a" value="D"> Đúng</label>
                  <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="q3_a" value="S"> Sai</label>
                </div>
              </div>
              <div class="p-2.5 rounded-lg bg-white border border-slate-200 flex items-center justify-between">
                <span class="max-w-xl">b) Để thay đổi ngày giờ máy tính, ta sử dụng tính năng của phần mềm soạn thảo Word.</span>
                <div class="flex items-center gap-3 shrink-0">
                  <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="q3_b" value="D"> Đúng</label>
                  <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="q3_b" value="S"> Sai</label>
                </div>
              </div>
              <div class="p-2.5 rounded-lg bg-white border border-slate-200 flex items-center justify-between">
                <span class="max-w-xl">c) Các tệp có phần mở rộng .com, .exe, .msi là các tệp chương trình máy tính có thể tự thực thi.</span>
                <div class="flex items-center gap-3 shrink-0">
                  <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="q3_c" value="D"> Đúng</label>
                  <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="q3_c" value="S"> Sai</label>
                </div>
              </div>
              <div class="p-2.5 rounded-lg bg-white border border-slate-200 flex items-center justify-between">
                <span class="max-w-xl">d) Ta có thể tùy tiện đổi phần mở rộng của tệp ảnh .png thành .docx mà nội dung ảnh vẫn mở đọc được như văn bản.</span>
                <div class="flex items-center gap-3 shrink-0">
                  <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="q3_d" value="D"> Đúng</label>
                  <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="q3_d" value="S"> Sai</label>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- DẠNG 3: Trả lời ngắn / Tự luận ngắn -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-emerald-900 uppercase tracking-wider border-b border-emerald-100 pb-2">
            Phần III: Câu hỏi trả lời ngắn
          </div>

          <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50">
            <p class="text-xs font-bold text-slate-800 mb-2">
              Câu 4 (SBT 2.11): Hãy điền tên phần mềm xử lý hình ảnh đơn giản có sẵn khi cài đặt hệ điều hành Windows:
            </p>
            <div class="flex items-center gap-2 max-w-sm">
              <input type="text" id="q4_input" placeholder="Ví dụ: Paint..." class="w-full text-xs p-2 rounded-lg border border-slate-300 focus:outline-none focus:border-emerald-600 font-medium">
            </div>
          </div>
        </div>

        <!-- Submit Button & Feedback -->
        <div class="pt-4 border-t border-slate-200 flex flex-wrap items-center justify-between gap-3">
          <button type="submit" class="px-5 py-2.5 bg-emerald-700 hover:bg-emerald-800 text-white rounded-xl text-xs font-bold transition shadow-sm flex items-center gap-2">
            <i class="ph-bold ph-check"></i> Nộp bài & Xem điểm chi tiết
          </button>
          <button type="button" onclick="document.getElementById('quizForm').reset(); document.getElementById('quizResult').classList.add('hidden');" class="px-4 py-2 rounded-xl text-xs font-medium text-slate-600 hover:bg-slate-100 transition">
            Làm lại
          </button>
        </div>
        <div id="quizResult" class="hidden p-4 rounded-xl text-xs leading-relaxed"></div>
      </form>
    </section>

    <!-- 7. TÓM TẮT CỐT LÕI & VẬN DỤNG THỰC TẾ -->
    <section class="bg-white rounded-2xl p-6 border border-slate-200 shadow-sm">
      <div class="flex items-center gap-3 mb-4">
        <div class="w-9 h-9 rounded-xl bg-amber-100 text-amber-800 flex items-center justify-center font-bold text-lg">
          <i class="ph-fill ph-lightbulb"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">7. Tóm tắt ghi nhớ & Vận dụng thực tế</h2>
          <p class="text-xs text-slate-500">Khắc sâu kiến thức trọng tâm và bài tập vận dụng trên máy tính</p>
        </div>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <!-- Tóm tắt ghi nhớ -->
        <div class="p-4 rounded-xl bg-gradient-to-br from-emerald-50 to-teal-50 border border-emerald-200">
          <h3 class="text-xs font-bold text-emerald-950 uppercase tracking-wide mb-3 flex items-center gap-1.5">
            <i class="ph-fill ph-check-circle text-emerald-700"></i> 4 Điều cần ghi nhớ sâu sắc
          </h3>
          <ul class="text-xs text-slate-700 space-y-2 leading-relaxed">
            <li>• <strong>Hệ điều hành</strong> là phần mềm hệ thống điều khiển phần cứng và tạo môi trường chạy ứng dụng.</li>
            <li>• <strong>Phần mềm ứng dụng</strong> phục vụ công việc chuyên biệt và bắt buộc phụ thuộc vào hệ điều hành.</li>
            <li>• Mô hình 4 tầng: <em>Người dùng ↔ Phần mềm ứng dụng ↔ Hệ điều hành ↔ Phần cứng</em>.</li>
            <li>• <strong>Phần mở rộng tệp</strong> (<code class="font-mono">.docx, .mp3, .png, .exe</code>) quyết định định dạng và phần mềm mở tệp.</li>
          </ul>
        </div>

        <!-- Nhiệm vụ vận dụng -->
        <div class="p-4 rounded-xl bg-gradient-to-br from-blue-50 to-slate-50 border border-blue-200">
          <h3 class="text-xs font-bold text-blue-950 uppercase tracking-wide mb-3 flex items-center gap-1.5">
            <i class="ph-fill ph-wrench text-blue-700"></i> Bài tập vận dụng tại nhà / phòng máy
          </h3>
          <ol class="text-xs text-slate-700 space-y-2 leading-relaxed list-decimal list-inside">
            <li>Mở File Explorer trên Windows, vào tab <strong>View</strong> → Tích chọn ô <strong>File name extensions</strong> để quan sát đuôi mở rộng của các tệp trong thư mục Documents.</li>
            <li>Bấm tổ hợp phím <kbd class="px-1.5 py-0.5 bg-slate-200 rounded font-mono text-[10px]">Ctrl + Shift + Esc</kbd> để mở <strong>Task Manager</strong>, quan sát CPU và Memory (RAM) do Hệ điều hành quản lý.</li>
            <li>Lập bảng thống kê 5 phần mềm ứng dụng em hay dùng nhất kèm phần mở rộng tệp do chúng tạo ra.</li>
          </ol>
        </div>
      </div>
    </section>

    <!-- 8. LUYỆN GIẢI TOÀN BỘ 16 BÀI TẬP SBT (2.1 - 2.16) -->
    <section class="bg-white rounded-2xl p-6 border border-slate-200 shadow-sm">
      <div class="flex items-center justify-between gap-3 mb-6 pb-4 border-b border-slate-200">
        <div class="flex items-center gap-3">
          <div class="w-9 h-9 rounded-xl bg-rose-100 text-rose-800 flex items-center justify-center font-bold text-lg">
            <i class="ph-fill ph-books"></i>
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">8. Luyện giải Sách Bài Tập (SBT Tin học 7 - Bài 2)</h2>
            <p class="text-xs text-slate-500">Đầy đủ 16 bài tập (Trang 6 – 8 SBT) có lời giải chính thức của Tác giả kèm phân tích sư phạm</p>
          </div>
        </div>
        <button onclick="toggleAllSbtAnswers()" id="toggleAllSbtBtn" class="px-3 py-1.5 rounded-lg border border-slate-300 hover:bg-slate-100 text-slate-700 text-xs font-semibold transition">
          Mở tất cả đáp án
        </button>
      </div>

      <!-- SBT Exercises List -->
      <div class="space-y-4" id="sbtContainer">

        <!-- 2.1 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 2.1 (Trang 6 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Việc nào sau đây thuộc chức năng của hệ điều hành?</p>
              <div class="text-xs text-slate-600 space-y-0.5 mt-1">
                <div>A. Khởi động phần mềm đồ họa.</div>
                <div>B. Vẽ tranh bằng phần mềm đồ họa.</div>
                <div>C. Xóa chi tiết không đẹp trong bức tranh.</div>
                <div>D. Cắt bớt phần bên phải của bức tranh.</div>
              </div>
            </div>
            <button onclick="toggleSbtAnswer('sbt2_1')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt2_1" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ: A</div>
            <p><strong>Phân tích sư phạm:</strong> Hệ điều hành chịu trách nhiệm nạp chương trình đồ họa từ ổ cứng vào RAM và cấp CPU để KHỞI ĐỘNG phần mềm. Các thao tác B, C, D (vẽ tranh, xóa chi tiết, cắt ảnh) là chức năng nghiệp vụ của phần mềm đồ họa (phần mềm ứng dụng).</p>
          </div>
        </div>

        <!-- 2.2 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 2.2 (Trang 6 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Việc nào sau đây KHÔNG THUỘC chức năng của hệ điều hành?</p>
              <div class="text-xs text-slate-600 space-y-0.5 mt-1">
                <div>A. Quản lí tệp CaDao.docx lưu trên đĩa.</div>
                <div>B. Tìm kiếm từ "quê hương" trong tệp CaDao.docx.</div>
                <div>C. Quản lí các thiết bị vào – ra.</div>
                <div>D. Quản lí phần mềm ứng dụng khi chúng đang chạy.</div>
              </div>
            </div>
            <button onclick="toggleSbtAnswer('sbt2_2')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt2_2" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ: B</div>
            <p><strong>Phân tích sư phạm:</strong> Tìm kiếm một từ trong tệp văn bản là tính năng chuyên biệt của phần mềm soạn thảo văn bản (Word). Còn A, C, D đều là chức năng nền tảng của Hệ điều hành.</p>
          </div>
        </div>

        <!-- 2.3 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 2.3 (Trang 6 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Việc nào sau đây là chức năng của phần mềm ứng dụng?</p>
              <div class="text-xs text-slate-600 space-y-0.5 mt-1">
                <div>A. Sao chép tệp CaDao.docx từ đĩa cứng sang thanh nhớ USB.</div>
                <div>B. Đổi tên tệp CaDao.docx thành TruyenKieu.docx.</div>
                <div>C. Xóa tệp CaDao.docx khỏi đĩa cứng.</div>
                <div>D. Thay đổi phông chữ từ Times New Roman sang phông Arial của văn bản trong tệp CaDao.docx.</div>
              </div>
            </div>
            <button onclick="toggleSbtAnswer('sbt2_3')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt2_3" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ: D</div>
            <p><strong>Phân tích sư phạm:</strong> Thay đổi phông chữ là định dạng văn bản do phần mềm soạn thảo (ứng dụng) thực hiện. Sao chép, đổi tên, xóa tệp là thao tác quản lý tệp trên ổ đĩa do Hệ điều hành làm.</p>
          </div>
        </div>

        <!-- 2.4 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 2.4 (Trang 6 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Việc nào sau đây KHÔNG PHẢI là chức năng của phần mềm sơ đồ tư duy?</p>
              <div class="text-xs text-slate-600 space-y-0.5 mt-1">
                <div>A. Khởi động phần mềm sơ đồ tư duy.</div>
                <div>B. Tạo một sơ đồ tư duy mới.</div>
                <div>C. Thay đổi màu sắc của các nhánh sơ đồ.</div>
                <div>D. Thay đổi phông chữ trong các ô của sơ đồ.</div>
              </div>
            </div>
            <button onclick="toggleSbtAnswer('sbt2_4')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt2_4" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ: A</div>
            <p><strong>Phân tích sư phạm:</strong> Khởi động một phần mềm là chức năng của Hệ điều hành (tiếp nhận cú nháy chuột, nạp file chương trình vào RAM và giao quyền CPU). Phần mềm không thể tự khởi động chính nó.</p>
          </div>
        </div>

        <!-- 2.5 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 2.5 (Trang 6 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Việc nào sau đây KHÔNG THUỘC chức năng của hệ điều hành?</p>
              <div class="text-xs text-slate-600 space-y-0.5 mt-1">
                <div>A. Cung cấp môi trường giao tiếp giữa người sử dụng và máy tính.</div>
                <div>B. Soạn thảo nội dung trình chiếu.</div>
                <div>C. Điều khiển các thiết bị vào – ra.</div>
                <div>D. Quản lí phần mềm ứng dụng.</div>
              </div>
            </div>
            <button onclick="toggleSbtAnswer('sbt2_5')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt2_5" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ: B</div>
            <p><strong>Phân tích sư phạm:</strong> Soạn thảo nội dung trình chiếu là chức năng của phần mềm ứng dụng trình chiếu (MS PowerPoint). A, C, D là các chức năng cốt lõi của Hệ điều hành.</p>
          </div>
        </div>

        <!-- 2.6 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 2.6 (Trang 7 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Nhóm nào sau đây chứa các phần mềm đều là hệ điều hành?</p>
              <div class="text-xs text-slate-600 space-y-0.5 mt-1">
                <div>A. MS Word, MS Excel, Paint.</div>
                <div>B. Windows, Linux, Scratch.</div>
                <div>C. Scratch, MS Word, MS PowerPoint.</div>
                <div>D. Windows, Linux, iOS.</div>
              </div>
            </div>
            <button onclick="toggleSbtAnswer('sbt2_6')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt2_6" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ: D</div>
            <p><strong>Phân tích sư phạm:</strong> Windows và Linux là HĐH cho máy tính, iOS là HĐH cho iPhone của Apple. Nhóm A và C chỉ gồm phần mềm ứng dụng; nhóm B có Scratch là phần mềm ứng dụng học lập trình.</p>
          </div>
        </div>

        <!-- 2.7 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 2.7 (Trang 7 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Nhóm nào sau đây CHỨA phần mềm KHÔNG PHẢI là hệ điều hành?</p>
              <div class="text-xs text-slate-600 space-y-0.5 mt-1">
                <div>A. Windows, Linux, macOS.</div>
                <div>B. Android, iOS, Windows.</div>
                <div>C. Windows, Google Chrome, Linux.</div>
                <div>D. iOS, macOS, Windows.</div>
              </div>
            </div>
            <button onclick="toggleSbtAnswer('sbt2_7')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt2_7" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ: C</div>
            <p><strong>Phân tích sư phạm:</strong> Trong nhóm C, Google Chrome là trình duyệt web (phần mềm ứng dụng), không phải hệ điều hành.</p>
          </div>
        </div>

        <!-- 2.8 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 2.8 (Trang 7 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Nhóm phần mở rộng nào sau đây là của tệp chương trình máy tính?</p>
              <div class="text-xs text-slate-600 space-y-0.5 mt-1">
                <div>A. .docx, .doc, .txt.</div>
                <div>B. .mp3, .wma, .wav.</div>
                <div>C. .jpg, .png, .gif.</div>
                <div>D. .com, .exe, .msi.</div>
              </div>
            </div>
            <button onclick="toggleSbtAnswer('sbt2_8')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt2_8" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ: D</div>
            <p><strong>Phân tích sư phạm:</strong> .com, .exe, .msi là các phần mở rộng của tệp chương trình thực thi. Khi người dùng nháy đúp chuột, HĐH sẽ nạp trực tiếp mã lệnh máy vào CPU để chạy.</p>
          </div>
        </div>

        <!-- 2.9 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 2.9 (Trang 7 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Phần mở rộng nào sau đây là của tệp âm thanh?</p>
              <div class="text-xs text-slate-600 space-y-0.5 mt-1">
                <div>A. .sb3.</div>
                <div>B. .mp3.</div>
                <div>C. .avi.</div>
                <div>D. .exe.</div>
              </div>
            </div>
            <button onclick="toggleSbtAnswer('sbt2_9')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt2_9" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ: B</div>
            <p><strong>Phân tích sư phạm:</strong> .mp3 là định dạng nén âm thanh nổi tiếng toàn cầu. (.sb3 là dự án Scratch 3.0; .avi là video; .exe là chương trình).</p>
          </div>
        </div>

        <!-- 2.10 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 2.10 (Trang 7 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Hãy ghép mỗi phần mở rộng ở cột bên trái với loại tệp tương ứng ở cột bên phải:</p>
              <div class="text-xs text-slate-600 space-y-0.5 mt-1">
                <div>1. .mp3, .wma, .wav &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; a) Tệp video</div>
                <div>2. .jpg, .png, .gif &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; b) Tệp âm thanh</div>
                <div>3. .mp4, .avi, .flv &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; c) Tệp hình ảnh</div>
              </div>
            </div>
            <button onclick="toggleSbtAnswer('sbt2_10')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt2_10" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ: 1 - b, 2 - c, 3 - a</div>
            <p><strong>Giải thích:</strong><br>
            • 1 ghép b: .mp3, .wma, .wav là định dạng âm thanh.<br>
            • 2 ghép c: .jpg, .png, .gif là định dạng hình ảnh.<br>
            • 3 ghép a: .mp4, .avi, .flv là định dạng video.</p>
          </div>
        </div>

        <!-- 2.11 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 2.11 (Trang 7 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Khi cài đặt hệ điều hành Windows, có một phần mềm xử lý hình ảnh đơn giản cũng được cài đặt theo. Em hãy cho biết tên của phần mềm đó và các phần mở rộng mà phần mềm đó có thể xử lý.</p>
            </div>
            <button onclick="toggleSbtAnswer('sbt2_11')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt2_11" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ:</div>
            <p>• <strong>Tên phần mềm:</strong> Microsoft Paint (hoặc Paint).<br>
            • <strong>Các phần mở rộng xử lý được:</strong> .bmp, .jpg, .jpeg, .png, .gif, .tif, .tiff (các định dạng ảnh thông dụng).</p>
          </div>
        </div>

        <!-- 2.12 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 2.12 (Trang 7 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Em hãy chỉ ra một phần mềm ghi âm giọng nói đơn giản có sẵn trên hệ điều hành Windows và cho biết phần mở rộng của tệp âm thanh do phần mềm đó tạo ra.</p>
            </div>
            <button onclick="toggleSbtAnswer('sbt2_12')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt2_12" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ:</div>
            <p>• <strong>Tên phần mềm:</strong> Voice Recorder (trên Windows 10) hoặc Sound Recorder (trên Windows 7 / Windows 11).<br>
            • <strong>Phần mở rộng tệp tạo ra:</strong> .m4a (hoặc .wma trên các phiên bản trước).</p>
          </div>
        </div>

        <!-- 2.13 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 2.13 (Trang 7 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Em hãy nêu các chức năng của phần mềm Windows Media Player và kể ra một số phần mở rộng của các tệp mà phần mềm đó có thể mở được.</p>
            </div>
            <button onclick="toggleSbtAnswer('sbt2_13')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt2_13" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ:</div>
            <p>• <strong>Chức năng chính:</strong> Nghe nhạc, xem video, xem hình ảnh, tạo danh sách bài hát (playlist) và sao chép/ghi đĩa CD/DVD.<br>
            • <strong>Các phần mở rộng mở được:</strong> .mp3, .wma, .wav, .mid (âm thanh); .mp4, .wmv, .avi, .mpg (video); .jpg, .png (hình ảnh).</p>
          </div>
        </div>

        <!-- 2.14 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 2.14 (Trang 8 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Để thay đổi ngày giờ của máy tính thì cần sử dụng chức năng của hệ điều hành hay của phần mềm ứng dụng? Tại sao?</p>
            </div>
            <button onclick="toggleSbtAnswer('sbt2_14')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt2_14" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & HƯỚNG DẪN SƯ PHẠM:</div>
            <p>• <strong>Khẳng định:</strong> Cần sử dụng chức năng của <strong>HỆ ĐIỀU HÀNH</strong>!<br>
            • <strong>Tại sao:</strong> Đồng hồ ngày giờ là tài nguyên dùng chung của toàn bộ máy tính. Mọi phần mềm, nhật ký tệp tin (thời điểm tạo, sửa đổi) đều lấy mốc từ đồng hồ này. Chỉ có Hệ điều hành mới có quyền can thiệp vào chip thời gian thực RTC (Real-Time Clock) trên bo mạch chủ để chỉnh giờ hoặc đồng bộ thời gian từ máy chủ Internet NTP.</p>
          </div>
        </div>

        <!-- 2.15 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 2.15 (Trang 8 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Khẳng định nào sau đây là ĐÚNG về mối quan hệ giữa hệ điều hành và phần mềm ứng dụng?</p>
              <div class="text-xs text-slate-600 space-y-0.5 mt-1">
                <div>A. Hệ điều hành phụ thuộc vào phần mềm ứng dụng.</div>
                <div>B. Phần mềm ứng dụng phụ thuộc vào hệ điều hành.</div>
                <div>C. Hệ điều hành và phần mềm ứng dụng không phụ thuộc vào nhau.</div>
                <div>D. Cả hai cùng phụ thuộc vào một phần mềm thứ ba.</div>
              </div>
            </div>
            <button onclick="toggleSbtAnswer('sbt2_15')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt2_15" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ: B</div>
            <p><strong>Phân tích sư phạm:</strong> Phần mềm ứng dụng được viết để chạy trên một hệ điều hành cụ thể, cần môi trường do HĐH cung cấp để truy cập CPU, RAM và thiết bị ngoại vi. Ngược lại, HĐH vẫn chạy độc lập khi không có ứng dụng nào mở.</p>
          </div>
        </div>

        <!-- 2.16 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 2.16 (Trang 8 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Việc nào sau đây là chức năng của hệ điều hành?</p>
              <div class="text-xs text-slate-600 space-y-0.5 mt-1">
                <div>A. Chỉnh sửa một bức ảnh bị mờ.</div>
                <div>B. Sửa ngày giờ của máy tính.</div>
                <div>C. Soạn thảo một bức thư gửi cho bạn.</div>
                <div>D. Tính tổng các cột điểm trong bảng tính.</div>
              </div>
            </div>
            <button onclick="toggleSbtAnswer('sbt2_16')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt2_16" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ: B</div>
            <p><strong>Phân tích sư phạm:</strong> Sửa ngày giờ máy tính là chức năng quản trị hệ thống của Hệ điều hành. (A là của phần mềm xử lý ảnh; C là của phần mềm soạn thảo văn bản; D là của phần mềm bảng tính Excel).</p>
          </div>
        </div>

      </div>
    </section>

  </main>

  <!-- FOOTER -->
  <footer class="bg-slate-900 text-slate-400 py-8 px-4 border-t border-slate-800 mt-12">
    <div class="max-w-5xl mx-auto flex flex-col md:flex-row items-center justify-between gap-4 text-xs">
      <div class="flex items-center gap-2">
        <span class="font-bold text-white text-sm">VietTeach</span>
        <span>•</span>
        <span>Hệ sinh thái Giáo án số Chuẩn GDPT 2018</span>
      </div>
      <div>
        Tin học 7 (KNTT) • Bài 2: Phần mềm máy tính
      </div>
      <div class="text-slate-500">
        © 2026 VietTeach Platform. Bản quyền giáo trình chuẩn hóa.
      </div>
    </div>
  </footer>

  <!-- SCRIPT LOGIC -->
  <script>
    // Reading Progress Bar
    window.addEventListener('scroll', () => {
      const winScroll = document.documentElement.scrollTop;
      const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
      const scrolled = (winScroll / height) * 100;
      document.getElementById('readProgressBar').style.width = scrolled + '%';
    });

    // Audio Narration TTS
    let isSpeaking = false;
    function toggleAudioNarration() {
      const btn = document.getElementById('audioBtn');
      if (!('speechSynthesis' in window)) {
        alert('Trình duyệt của bạn không hỗ trợ Text-to-Speech!');
        return;
      }
      if (isSpeaking) {
        window.speechSynthesis.cancel();
        isSpeaking = false;
        btn.innerHTML = '<i class="ph-bold ph-speaker-high text-base"></i>';
        btn.classList.remove('text-emerald-700', 'bg-emerald-50');
      } else {
        const text = 'Bài hai: Phần mềm máy tính. Hệ điều hành là phần mềm hệ thống điều khiển phần cứng và tạo môi trường chạy ứng dụng. Phần mềm ứng dụng phụ thuộc vào hệ điều hành để hoạt động.';
        const utter = new SpeechSynthesisUtterance(text);
        utter.lang = 'vi-VN';
        utter.onend = () => {
          isSpeaking = false;
          btn.innerHTML = '<i class="ph-bold ph-speaker-high text-base"></i>';
          btn.classList.remove('text-emerald-700', 'bg-emerald-50');
        };
        window.speechSynthesis.speak(utter);
        isSpeaking = true;
        btn.innerHTML = '<i class="ph-bold ph-stop text-base"></i>';
        btn.classList.add('text-emerald-700', 'bg-emerald-50');
      }
    }

    // Full Screen Toggle
    function toggleFullScreen() {
      if (!document.fullscreenElement) {
        document.documentElement.requestFullscreen();
      } else {
        if (document.exitFullscreen) {
          document.exitFullscreen();
        }
      }
    }

    // Warmup Question Check
    function checkWarmupAnswer(choice) {
      const fb = document.getElementById('warmupFeedback');
      fb.classList.remove('hidden', 'bg-emerald-50', 'text-emerald-900', 'border-emerald-200', 'bg-rose-50', 'text-rose-900', 'border-rose-200');
      fb.classList.add('border');
      if (choice === 'B') {
        fb.classList.add('bg-emerald-50', 'text-emerald-900', 'border-emerald-200');
        fb.innerHTML = '<strong>🎉 Chính xác tuyệt đối!</strong> Đúng như vậy, Hệ điều hành (ví dụ Windows) là phần mềm hệ thống bắt buộc phải khởi động trước. Nó kiểm tra và điều khiển phần cứng, sau đó tạo ra màn hình Desktop làm môi trường để chúng ta chạy các phần mềm ứng dụng như Word, Paint.';
      } else {
        fb.classList.add('bg-rose-50', 'text-rose-900', 'border-rose-200');
        fb.innerHTML = '<strong>Chưa chính xác!</strong> Hãy suy ngẫm: Word hay Paint chỉ là phần mềm ứng dụng chuyên biệt, chúng không thể tự khởi động máy tính được. Câu trả lời đúng là <strong>phương án B</strong> (Hệ điều hành khởi động trước).';
      }
    }

    // Theory Tabs Switcher
    function switchTheoryTab(tabKey) {
      const tabs = ['os', 'app', 'rel', 'ext'];
      tabs.forEach(t => {
        document.getElementById('theoryTab-' + t).classList.add('hidden');
        const btn = document.getElementById('tabBtn-' + t);
        btn.classList.remove('tab-active');
        btn.classList.add('bg-slate-100', 'text-slate-700');
      });
      document.getElementById('theoryTab-' + tabKey).classList.remove('hidden');
      const activeBtn = document.getElementById('tabBtn-' + tabKey);
      activeBtn.classList.add('tab-active');
      activeBtn.classList.remove('bg-slate-100', 'text-slate-700');
    }

    // Simulation Interactive Engine
    function resetSimVisuals() {
      for (let i = 1; i <= 4; i++) {
        const el = document.getElementById('sim-layer-' + i);
        el.classList.remove('layer-highlight');
      }
    }

    function runLayerSimulation(action) {
      resetSimVisuals();
      const consoleBox = document.getElementById('simConsole');
      
      if (action === 'openWord') {
        document.getElementById('sim-layer-1').classList.add('layer-highlight');
        document.getElementById('sim-text-1').innerText = 'Người dùng: Nháy đúp vào tệp CaDao.docx trên Desktop';
        document.getElementById('sim-badge-1').innerText = 'Action';

        setTimeout(() => {
          document.getElementById('sim-layer-3').classList.add('layer-highlight');
          document.getElementById('sim-text-3').innerText = 'Hệ điều hành: Nhận diện đuôi .docx -> Tìm thấy liên kết với Microsoft Word';
          document.getElementById('sim-badge-3').innerText = 'Resolving';
        }, 500);

        setTimeout(() => {
          document.getElementById('sim-layer-4').classList.add('layer-highlight');
          document.getElementById('sim-text-4').innerText = 'Phần cứng: Ổ đĩa SSD đọc dữ liệu tệp; RAM được cấp phát 150MB; CPU nạp mã';
          document.getElementById('sim-badge-4').innerText = 'Loading';
        }, 1100);

        setTimeout(() => {
          document.getElementById('sim-layer-2').classList.add('layer-highlight');
          document.getElementById('sim-text-2').innerText = 'MS Word: Khởi động thành công, mở cửa sổ soạn thảo CaDao.docx lên màn hình!';
          document.getElementById('sim-badge-2').innerText = 'Opened';

          consoleBox.innerHTML = `
            <div class="text-teal-400 font-bold">[TÁC VỤ HOÀN TẤT] Mở tệp CaDao.docx thành công!</div>
            <div>1. Người dùng kích hoạt sự kiện nháy đúp.</div>
            <div>2. HĐH tra cứu bảng file extension: đuôi .docx liên kết với winword.exe.</div>
            <div>3. HĐH cấp RAM & CPU thời gian thực, đọc dữ liệu từ ổ đĩa SSD.</div>
            <div>4. Cửa sổ MS Word hiển thị văn bản cho người dùng soạn thảo.</div>
          `;
        }, 1800);
      } 
      else if (action === 'printDoc') {
        document.getElementById('sim-layer-2').classList.add('layer-highlight');
        document.getElementById('sim-text-2').innerText = 'MS Word: Người dùng bấm File -> Print -> Gửi lệnh in';
        document.getElementById('sim-badge-2').innerText = 'Print Request';

        setTimeout(() => {
          document.getElementById('sim-layer-3').classList.add('layer-highlight');
          document.getElementById('sim-text-3').innerText = 'Hệ điều hành: Nhận lệnh in -> Đưa vào Print Spooler (hàng đợi in) -> Gọi Driver máy in';
          document.getElementById('sim-badge-3').innerText = 'Spooling';
        }, 600);

        setTimeout(() => {
          document.getElementById('sim-layer-4').classList.add('layer-highlight');
          document.getElementById('sim-text-4').innerText = 'Phần cứng: Cổng USB truyền dòng bit nhị phân sang Máy in Canon thực tế!';
          document.getElementById('sim-badge-4').innerText = 'Printing';

          consoleBox.innerHTML = `
            <div class="text-blue-400 font-bold">[TÁC VỤ HOÀN TẤT] Lệnh in hoàn tất qua Hệ điều hành!</div>
            <div>• Phần mềm ứng dụng (Word) KHÔNG THỂ tự giao tiếp trực tiếp với sợi dây cáp máy in.</div>
            <div>• Word phải gửi yêu cầu xuống Hệ điều hành. HĐH dùng phần mềm điều khiển (Driver) để điều phối dòng dữ liệu ra cổng USB.</div>
          `;
        }, 1400);
      }
      else if (action === 'changeTime') {
        document.getElementById('sim-layer-1').classList.add('layer-highlight');
        document.getElementById('sim-text-1').innerText = 'Người dùng: Mở Settings -> Date & Time để chỉnh lại giờ';
        document.getElementById('sim-badge-1').innerText = 'Config';

        setTimeout(() => {
          document.getElementById('sim-layer-3').classList.add('layer-highlight');
          document.getElementById('sim-text-3').innerText = 'Hệ điều hành: Xác thực quyền Admin -> Chuẩn bị cập nhật đồng hồ hệ thống';
          document.getElementById('sim-badge-3').innerText = 'Admin Auth';
        }, 500);

        setTimeout(() => {
          document.getElementById('sim-layer-4').classList.add('layer-highlight');
          document.getElementById('sim-text-4').innerText = 'Phần cứng: Ghi giá trị giờ mới vào chip RTC (Real-Time Clock) trên Mainboard!';
          document.getElementById('sim-badge-4').innerText = 'RTC Sync';

          consoleBox.innerHTML = `
            <div class="text-amber-400 font-bold">[TÁC VỤ HOÀN TẤT] Sửa ngày giờ máy tính (SBT 2.14, 2.16)!</div>
            <div>• Đây là chức năng ĐỘC QUYỀN của Hệ điều hành.</div>
            <div>• Thời gian là tài nguyên dùng chung toàn máy, được duy trì bởi chip phần cứng RTC và pin CMOS.</div>
            <div>• Phần mềm ứng dụng không có thẩm quyền sửa giờ hệ thống.</div>
          `;
        }, 1200);
      }
      else if (action === 'noOS') {
        document.getElementById('sim-layer-3').classList.add('layer-highlight');
        document.getElementById('sim-text-3').innerText = 'Hệ điều hành: [KHÔNG TÌM THẤY HỆ ĐIỀU HÀNH HOẶC BỊ HỎNG]';
        document.getElementById('sim-badge-3').innerText = 'MISSING (404)';
        document.getElementById('sim-layer-3').style.borderColor = '#ef4444';

        document.getElementById('sim-text-2').innerText = 'Phần mềm ứng dụng: HOÀN TOÀN BẤT ĐỘNG, không thể nạp vào RAM!';
        document.getElementById('sim-badge-2').innerText = 'Dead';

        document.getElementById('sim-text-4').innerText = 'Phần cứng: Màn hình đen báo lỗi "Operating System Not Found"';
        document.getElementById('sim-badge-4').innerText = 'Halted';

        consoleBox.innerHTML = `
          <div class="text-rose-400 font-bold">[CẢNH BÁO BẢN CHẤT KIẾN TRÚC] Không có Hệ điều hành:</div>
          <div>⚠️ Khi không có HĐH, máy tính chỉ là khối linh kiện điện tử vô tri.</div>
          <div>⚠️ Phần mềm ứng dụng (Word, Paint, Game) không có môi trường để nạp mã hay nhận quyền CPU.</div>
          <div>👉 KẾT LUẬN: Phần mềm ứng dụng BẮT BUỘC PHỤ THUỘC VÀO HỆ ĐIỀU HÀNH (SBT 2.15).</div>
        `;
      }
    }

    // Interactive File Classification Logic
    let selectedFileEl = null;
    let selectedFileName = '';
    let selectedFileCat = '';
    let classifiedCount = 0;

    function selectFileToClassify(el, filename, category) {
      if (selectedFileEl) {
        selectedFileEl.classList.remove('ring-2', 'ring-emerald-500', 'bg-emerald-50');
      }
      selectedFileEl = el;
      selectedFileName = filename;
      selectedFileCat = category;
      el.classList.add('ring-2', 'ring-emerald-500', 'bg-emerald-50');
    }

    function dropFileToCategory(targetCat) {
      if (!selectedFileEl) {
        alert('Vui lòng nhấp chọn một tệp tin trong danh sách phía trên trước!');
        return;
      }
      const fb = document.getElementById('classifyFeedback');
      fb.classList.remove('hidden', 'bg-emerald-50', 'text-emerald-900', 'border-emerald-200', 'bg-rose-50', 'text-rose-900', 'border-rose-200');
      fb.classList.add('border');

      if (selectedFileCat === targetCat) {
        const targetBox = document.getElementById('box-' + targetCat);
        const itemBadge = document.createElement('div');
        itemBadge.className = 'classified-badge px-2 py-1 rounded bg-white border border-slate-200 text-[11px] font-medium text-slate-800 shadow-xs flex items-center justify-between';
        itemBadge.innerHTML = `<span>${selectedFileName}</span> <i class="ph-bold ph-check text-emerald-600"></i>`;
        targetBox.appendChild(itemBadge);

        selectedFileEl.remove();
        selectedFileEl = null;
        classifiedCount++;
        document.getElementById('classifyScoreBadge').innerText = `Đã phân loại: ${classifiedCount}/8 tệp`;

        fb.classList.add('bg-emerald-50', 'text-emerald-900', 'border-emerald-200');
        fb.innerHTML = `<strong>🎉 Chính xác!</strong> Tệp <code>${selectedFileName}</code> đã được xếp vào đúng nhóm định dạng.`;

        if (classifiedCount === 8) {
          fb.innerHTML = `<strong>🏆 Xuất sắc!</strong> Em đã phân loại chính xác toàn bộ 8 tệp tin theo đúng chuẩn phần mở rộng của SBT Tin học 7!`;
        }
      } else {
        fb.classList.add('bg-rose-50', 'text-rose-900', 'border-rose-200');
        fb.innerHTML = `<strong>Chưa đúng nhóm!</strong> Tệp <code>${selectedFileName}</code> không thuộc nhóm này. Hãy quan sát kỹ phần đuôi mở rộng sau dấu chấm!`;
      }
    }

    // Grade All Quizzes Logic
    function gradeAllQuizzes() {
      let score = 0;
      let total = 10;
      let review = [];

      // Q1: B (SBT 2.2)
      const q1 = document.querySelector('input[name="q1"]:checked');
      if (q1 && q1.value === 'B') {
        score += 2.5;
        review.push('• Câu 1: Đúng (+2.5đ) - Tìm kiếm từ trong CaDao.docx là chức năng của Word, không phải HĐH.');
      } else {
        review.push('• Câu 1: Sai (0đ) - Đáp án đúng là B (Tìm kiếm từ trong tệp văn bản là việc của ứng dụng soạn thảo).');
      }

      // Q2: C (SBT 2.7)
      const q2 = document.querySelector('input[name="q2"]:checked');
      if (q2 && q2.value === 'C') {
        score += 2.5;
        review.push('• Câu 2: Đúng (+2.5đ) - Google Chrome là trình duyệt web (ứng dụng), không phải HĐH.');
      } else {
        review.push('• Câu 2: Sai (0đ) - Đáp án đúng là C (Nhóm chứa Google Chrome không phải HĐH).');
      }

      // Q3: Đúng/Sai (4 ý: a-D, b-S, c-D, d-S) -> 2.5 điểm (mỗi ý 0.625đ)
      let q3Score = 0;
      const q3a = document.querySelector('input[name="q3_a"]:checked');
      const q3b = document.querySelector('input[name="q3_b"]:checked');
      const q3c = document.querySelector('input[name="q3_c"]:checked');
      const q3d = document.querySelector('input[name="q3_d"]:checked');

      if (q3a && q3a.value === 'D') q3Score += 0.625;
      if (q3b && q3b.value === 'S') q3Score += 0.625;
      if (q3c && q3c.value === 'D') q3Score += 0.625;
      if (q3d && q3d.value === 'S') q3Score += 0.625;
      score += q3Score;
      review.push(`• Câu 3 (Đúng/Sai): Đạt ${q3Score.toFixed(2)}/2.5đ (Đáp án chuẩn: a-Đúng, b-Sai, c-Đúng, d-Sai).`);

      // Q4: Paint (SBT 2.11) -> 2.5 điểm
      const q4Input = document.getElementById('q4_input').value.trim().toLowerCase();
      if (q4Input.includes('paint')) {
        score += 2.5;
        review.push('• Câu 4: Đúng (+2.5đ) - Microsoft Paint là phần mềm xử lý ảnh có sẵn khi cài Windows.');
      } else {
        review.push('• Câu 4: Sai (0đ) - Đáp án đúng là Paint (hoặc Microsoft Paint).');
      }

      const resBox = document.getElementById('quizResult');
      resBox.classList.remove('hidden', 'bg-emerald-50', 'border-emerald-200', 'text-emerald-950', 'bg-amber-50', 'border-amber-200', 'text-amber-950');
      resBox.classList.add('border');

      if (score >= 8.0) {
        resBox.classList.add('bg-emerald-50', 'border-emerald-200', 'text-emerald-950');
        resBox.innerHTML = `
          <div class="text-sm font-bold text-emerald-900 mb-2 flex items-center gap-1.5">
            <i class="ph-fill ph-trophy text-amber-500 text-base"></i> KẾT QUẢ ĐẠT: ${score.toFixed(1)} / 10 ĐIỂM (XUẤT SẮC - MỨC TỐT)
          </div>
          <div class="space-y-1">${review.map(r => `<div>${r}</div>`).join('')}</div>
        `;
      } else {
        resBox.classList.add('bg-amber-50', 'border-amber-200', 'text-amber-950');
        resBox.innerHTML = `
          <div class="text-sm font-bold text-amber-900 mb-2 flex items-center gap-1.5">
            <i class="ph-fill ph-chart-line text-base"></i> KẾT QUẢ ĐẠT: ${score.toFixed(1)} / 10 ĐIỂM (ĐẠT YÊU CẦU)
          </div>
          <div class="space-y-1">${review.map(r => `<div>${r}</div>`).join('')}</div>
        `;
      }
    }

    // SBT Answer Toggles
    function toggleSbtAnswer(id) {
      const el = document.getElementById(id);
      if (el) {
        el.classList.toggle('hidden');
      }
    }

    let allSbtExpanded = false;
    function toggleAllSbtAnswers() {
      allSbtExpanded = !allSbtExpanded;
      for (let i = 1; i <= 16; i++) {
        const el = document.getElementById('sbt2_' + i);
        if (el) {
          if (allSbtExpanded) {
            el.classList.remove('hidden');
          } else {
            el.classList.add('hidden');
          }
        }
      }
      document.getElementById('toggleAllSbtBtn').innerText = allSbtExpanded ? 'Thu gọn tất cả' : 'Mở tất cả đáp án';
    }
  </script>
</body>
</html>
'''

    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"[OK] Da tao thanh cong trang Web tuong tac tai: {out_file}")

if __name__ == "__main__":
    generate_lop07_bai02_html()
