# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 3: Quản lí dữ liệu trong máy tính (Tin học 7 KNTT)
Bao gồm đầy đủ 8 mục sư phạm theo quy chuẩn VietTeach:
1. Yêu cầu cần đạt
2. Khởi động tương tác
3. Khám phá kiến thức cốt lõi (Tabs trực quan)
4. Phòng thực hành ảo: Simulator Cây thư mục ảo File Explorer Sandbox
5. Công cụ thực hành: Máy kiểm tra và đo lường độ mạnh Mật khẩu chuẩn an toàn số
6. Đánh giá trắc nghiệm 3 định dạng chuẩn GDPT 2018 có chấm điểm tức thì
7. Tóm tắt cốt lõi & Vận dụng thực tế
8. Hướng dẫn giải toàn bộ 10 bài tập SBT (3.1 - 3.10) có nút toggle ẩn/hiện đáp án
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

def generate_lop07_bai03_html():
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-07")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "bai-03-quan-li-du-lieu-trong-may-tinh.html")

    html_content = '''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Môn Tin học 7 - Bài 3: Quản lí dữ liệu trong máy tính | VietTeach</title>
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
    .folder-item { cursor: pointer; transition: all 0.2s ease; }
    .folder-item:hover { background-color: #f1f5f9; }
    .folder-selected { background-color: #e0f2fe !important; border-color: #0284c7 !important; }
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
        <i class="ph-fill ph-folder-notch-open"></i> Chủ đề 1: Máy tính và cộng đồng
      </div>
      <h1 class="text-2xl md:text-4xl font-extrabold tracking-tight leading-tight">
        Bài 3: Quản lí dữ liệu trong máy tính
      </h1>
      <p class="text-emerald-100/90 text-sm md:text-base mt-2 max-w-3xl leading-relaxed">
        Làm chủ cấu trúc cây thư mục khoa học, thao tác thành thạo tạo, sao chép, di chuyển, đổi tên, xóa tệp; 
        đồng thời xây dựng các thói quen vàng về an toàn dữ liệu: sao lưu dự phòng, mật khẩu mạnh và phòng chống virus.
      </p>

      <!-- Metadata & Download Buttons -->
      <div class="mt-6 pt-6 border-t border-emerald-700/50 flex flex-wrap items-center justify-between gap-4">
        <div class="flex flex-wrap items-center gap-4 text-xs text-emerald-200">
          <span class="flex items-center gap-1.5"><i class="ph-bold ph-clock"></i> Thời lượng: 02 tiết (90 phút)</span>
          <span class="flex items-center gap-1.5"><i class="ph-bold ph-book-open"></i> Sách Kết nối tri thức (Trang 13–17)</span>
          <span class="flex items-center gap-1.5"><i class="ph-bold ph-check-circle"></i> Chuẩn GDPT 2018</span>
        </div>
        <div class="flex items-center gap-2">
          <a href="bai-03-quan-li-du-lieu-trong-may-tinh.docx" download class="inline-flex items-center gap-1.5 px-3 py-1.5 bg-white/10 hover:bg-white/20 text-white rounded-lg text-xs font-bold border border-white/20 transition backdrop-blur shadow-sm">
            <i class="ph-bold ph-file-doc text-blue-300"></i> Tải Giáo án Word (CV 5512)
          </a>
          <a href="bai-03-quan-li-du-lieu-trong-may-tinh.pptx" download class="inline-flex items-center gap-1.5 px-3 py-1.5 bg-amber-500 hover:bg-amber-600 text-slate-950 rounded-lg text-xs font-bold transition shadow-sm">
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
            <li>• Thao tác thành thạo với tệp và thư mục: <strong>tạo, sao chép, di chuyển, đổi tên, xoá</strong>.</li>
            <li>• Hiểu cấu trúc phân cấp cây thư mục (thư mục mẹ, thư mục con).</li>
            <li>• Biết được <strong>tệp chương trình cũng là dữ liệu</strong>, hiểu lý do không tự ý xoá tệp hệ thống.</li>
            <li>• Nêu được ví dụ về các biện pháp bảo vệ dữ liệu: sao lưu, mật khẩu mạnh, phòng chống virus.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-blue-50/50 border border-blue-100">
          <div class="flex items-center gap-2 text-blue-800 font-bold text-sm mb-2">
            <i class="ph-bold ph-lightning"></i> Về năng lực
          </div>
          <ul class="text-xs text-slate-700 space-y-1.5 leading-relaxed">
            <li>• <strong>NLa:</strong> Sử dụng thành thạo File Explorer và các phím tắt nhanh (Ctrl+C, Ctrl+X, Ctrl+V, Delete, F2, Ctrl+Shift+N).</li>
            <li>• <strong>NLc:</strong> Thiết kế cây thư mục khoa học cho dữ liệu học tập cá nhân; biết sao lưu dự phòng lên USB hoặc đám mây.</li>
            <li>• Tự tạo mật khẩu mạnh đạt chuẩn 4 thành phần ký tự.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-amber-50/50 border border-amber-100">
          <div class="flex items-center gap-2 text-amber-800 font-bold text-sm mb-2">
            <i class="ph-bold ph-shield-check"></i> Về phẩm chất
          </div>
          <ul class="text-xs text-slate-700 space-y-1.5 leading-relaxed">
            <li>• <strong>Chăm chỉ:</strong> Rèn luyện thói quen tổ chức dữ liệu ngăn nắp, sao lưu định kỳ tài liệu quan trọng.</li>
            <li>• <strong>Trách nhiệm:</strong> Tôn trọng quyền riêng tư dữ liệu của người khác, không tự ý can thiệp vào máy tính chung.</li>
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
          <h2 class="text-lg font-bold text-slate-900">2. Khởi động: Sắp xếp hành lý số sau chuyến du lịch hè</h2>
          <p class="text-xs text-slate-500">Đặt tên và phân loại dữ liệu để tìm kiếm nhanh chóng</p>
        </div>
      </div>

      <div class="bg-gradient-to-r from-amber-50 via-orange-50 to-amber-50 border border-amber-200/80 rounded-xl p-5">
        <p class="text-sm text-slate-700 leading-relaxed">
          <span class="font-bold text-amber-900">📸 Tình huống SGK Trang 13:</span> Trong một chuyến du lịch cùng gia đình, em đã ghi chép lại nhật ký hành trình 
          và chụp hơn 200 bức ảnh kỷ niệm. Các hình ảnh và tệp ghi chép đó đều đang nằm lộn xộn trong thư mục Downloads của máy tính.
        </p>
        <div class="mt-4 p-4 bg-white rounded-lg border border-amber-200">
          <h4 class="text-xs font-bold text-amber-900 uppercase tracking-wide mb-2">Câu hỏi khởi động:</h4>
          <p class="text-sm font-medium text-slate-800 mb-3">
            Theo em, phương án nào dưới đây giúp em tổ chức, sắp xếp lại dữ liệu trên một cách khoa học nhất để dễ tìm kiếm sau này?
          </p>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs">
            <button onclick="checkWarmupAnswer('A')" class="p-2.5 rounded-lg border border-slate-200 hover:border-emerald-500 hover:bg-emerald-50 text-left transition flex items-start gap-2">
              <span class="font-bold text-slate-600">A.</span> 
              <span>Cứ để nguyên tất cả trong thư mục Downloads vì máy tính có bộ nhớ rất lớn.</span>
            </button>
            <button onclick="checkWarmupAnswer('B')" class="p-2.5 rounded-lg border border-slate-200 hover:border-emerald-500 hover:bg-emerald-50 text-left transition flex items-start gap-2">
              <span class="font-bold text-slate-600">B.</span> 
              <span class="font-medium text-emerald-900">Tạo cây thư mục phân cấp: DuLich > DiemDen (BinhMinh, BanNgay, HoangHon) và phân loại ảnh vào đó.</span>
            </button>
            <button onclick="checkWarmupAnswer('C')" class="p-2.5 rounded-lg border border-slate-200 hover:border-emerald-500 hover:bg-emerald-50 text-left transition flex items-start gap-2">
              <span class="font-bold text-slate-600">C.</span> 
              <span>Đổi toàn bộ đuôi ảnh thành .docx để gộp chung vào một tệp Word.</span>
            </button>
            <button onclick="checkWarmupAnswer('D')" class="p-2.5 rounded-lg border border-slate-200 hover:border-emerald-500 hover:bg-emerald-50 text-left transition flex items-start gap-2">
              <span class="font-bold text-slate-600">D.</span> 
              <span>Nén toàn bộ ổ đĩa C: lại thành một tệp duy nhất để giấu đi.</span>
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
          <p class="text-xs text-slate-500">Tìm hiểu 4 nội dung trọng tâm của Bài 3 qua hệ thống thẻ trực quan</p>
        </div>
      </div>

      <!-- Navigation Tabs -->
      <div class="flex flex-wrap gap-2 border-b border-slate-200 pb-3 mb-6">
        <button onclick="switchTheoryTab('tree')" id="tabBtn-tree" class="px-4 py-2 rounded-xl text-xs font-bold transition flex items-center gap-1.5 tab-active">
          <i class="ph-bold ph-tree-structure"></i> 1. Cây thư mục & Tên tệp
        </button>
        <button onclick="switchTheoryTab('backup')" id="tabBtn-backup" class="px-4 py-2 rounded-xl text-xs font-bold bg-slate-100 text-slate-700 hover:bg-slate-200 transition flex items-center gap-1.5">
          <i class="ph-bold ph-cloud-arrow-up"></i> 2. Sao lưu dữ liệu
        </button>
        <button onclick="switchTheoryTab('security')" id="tabBtn-security" class="px-4 py-2 rounded-xl text-xs font-bold bg-slate-100 text-slate-700 hover:bg-slate-200 transition flex items-center gap-1.5">
          <i class="ph-bold ph-shield-check"></i> 3. Mật khẩu & Antivirus
        </button>
        <button onclick="switchTheoryTab('explorer')" id="tabBtn-explorer" class="px-4 py-2 rounded-xl text-xs font-bold bg-slate-100 text-slate-700 hover:bg-slate-200 transition flex items-center gap-1.5">
          <i class="ph-bold ph-folder-open"></i> 4. Thao tác File Explorer
        </button>
      </div>

      <!-- Tab Content 1: Cây thư mục & Tên tệp -->
      <div id="theoryTab-tree" class="space-y-4">
        <div class="p-4 rounded-xl bg-emerald-50 border border-emerald-200">
          <h3 class="text-sm font-bold text-emerald-900 mb-1 flex items-center gap-2">
            <i class="ph-bold ph-info"></i> Cấu trúc cây thư mục (Directory Tree) trong máy tính
          </h3>
          <p class="text-xs text-slate-700 leading-relaxed">
            Dữ liệu trong máy tính được tổ chức theo cấu trúc phân cấp hình cây. Bắt đầu từ <strong>thư mục gốc</strong> (các ổ đĩa C:\\, D:\\...), 
            phân nhánh thành các <strong>thư mục mẹ</strong> và <strong>thư mục con</strong>, bên trong chứa các tệp dữ liệu.
          </p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="p-4 rounded-xl border border-slate-200 bg-white">
            <h4 class="text-xs font-bold text-slate-900 uppercase tracking-wide mb-3 flex items-center gap-1.5 text-emerald-800">
              <i class="ph-fill ph-check-square"></i> Quy tắc quản lý thư mục của Hệ điều hành
            </h4>
            <ul class="text-xs text-slate-700 space-y-2 leading-relaxed">
              <li class="flex items-start gap-2">
                <span class="w-5 h-5 rounded bg-emerald-100 text-emerald-800 font-bold flex items-center justify-center text-[10px] shrink-0">1</span>
                <div><strong>Thư mục mẹ & Thư mục con:</strong> Thư mục chứa các thư mục khác gọi là thư mục mẹ; thư mục bên trong gọi là thư mục con.</div>
              </li>
              <li class="flex items-start gap-2">
                <span class="w-5 h-5 rounded bg-emerald-100 text-emerald-800 font-bold flex items-center justify-center text-[10px] shrink-0">2</span>
                <div><strong>Đa dạng loại tệp:</strong> Một thư mục có thể chứa cùng lúc nhiều loại tệp khác nhau (.docx, .xlsx, .jpg, .mp3...).</div>
              </li>
              <li class="flex items-start gap-2">
                <span class="w-5 h-5 rounded bg-rose-100 text-rose-800 font-bold flex items-center justify-center text-[10px] shrink-0">3</span>
                <div><strong>Quy tắc trùng tên (SBT 3.6g):</strong> Trong <em>CÙNG MỘT thư mục mẹ</em>, KHÔNG THỂ tạo hai thư mục con trùng tên.</div>
              </li>
              <li class="flex items-start gap-2">
                <span class="w-5 h-5 rounded bg-emerald-100 text-emerald-800 font-bold flex items-center justify-center text-[10px] shrink-0">4</span>
                <div><strong>Tên gợi nhớ:</strong> Đặt tên ngắn gọn, rõ nghĩa, phản ánh nội dung bên trong giúp tìm kiếm tức thì.</div>
              </li>
            </ul>
          </div>

          <div class="p-4 rounded-xl border border-slate-200 bg-white">
            <h4 class="text-xs font-bold text-slate-900 uppercase tracking-wide mb-3 flex items-center gap-1.5 text-amber-800">
              <i class="ph-fill ph-warning-octagon"></i> Tệp chương trình máy tính cũng là dữ liệu!
            </h4>
            <p class="text-xs text-slate-700 leading-relaxed mb-3">
              Các chương trình máy tính sau khi cài đặt cũng được lưu trữ dưới dạng các tệp tin trên ổ đĩa (thường có phần mở rộng: 
              <code class="font-bold text-red-600 bg-red-50 px-1 py-0.5 rounded">.exe</code>, 
              <code class="font-bold text-red-600 bg-red-50 px-1 py-0.5 rounded">.com</code>, 
              <code class="font-bold text-red-600 bg-red-50 px-1 py-0.5 rounded">.msi</code>, 
              <code class="font-bold text-red-600 bg-red-50 px-1 py-0.5 rounded">.bat</code>).
            </p>
            <div class="p-3 bg-amber-50 rounded-lg border border-amber-200 text-xs text-amber-900 leading-relaxed">
              <strong>⚠️ LƯU Ý SỐNG CÒN:</strong> Tuyệt đối không tự ý xóa hoặc di chuyển các tệp và thư mục hệ thống trong ổ đĩa C:\\ (như thư mục Windows, Program Files). Việc xóa nhầm có thể làm hỏng hệ điều hành và máy tính không khởi động được!
            </div>
          </div>
        </div>
      </div>

      <!-- Tab Content 2: Sao lưu dữ liệu -->
      <div id="theoryTab-backup" class="space-y-4 hidden">
        <div class="p-4 rounded-xl bg-blue-50 border border-blue-200">
          <h3 class="text-sm font-bold text-blue-900 mb-1 flex items-center gap-2">
            <i class="ph-bold ph-database"></i> Sao lưu dữ liệu (Data Backup) là gì?
          </h3>
          <p class="text-xs text-slate-700 leading-relaxed">
            <strong>Sao lưu dữ liệu</strong> là việc tạo ra bản sao của các tệp và thư mục quan trọng rồi lưu chúng lên một thiết bị lưu trữ khác, 
            nhằm khôi phục lại khi dữ liệu gốc bị mất, bị hỏng hoặc máy tính gặp sự cố.
          </p>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-xs text-left border border-slate-200 rounded-xl overflow-hidden">
            <thead class="bg-emerald-900 text-white">
              <tr>
                <th class="p-3">Thiết bị lưu trữ</th>
                <th class="p-3">Ưu điểm nổi bật</th>
                <th class="p-3">Nhược điểm & Rủi ro</th>
                <th class="p-3">Hình thức sao lưu</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-200">
              <tr class="hover:bg-slate-50">
                <td class="p-3 font-semibold text-slate-800">Thẻ nhớ, USB Flash</td>
                <td class="p-3 text-emerald-700 font-medium">Nhỏ gọn, tiện mang theo, dễ sử dụng, khá bền cơ học.</td>
                <td class="p-3 text-rose-700">Dễ bị rơi mất/thất lạc; dễ lây lan virus giữa các máy; dễ hỏng nếu rút đột ngột.</td>
                <td class="p-3 font-bold text-slate-600">Sao lưu cục bộ</td>
              </tr>
              <tr class="hover:bg-slate-50 bg-slate-50/50">
                <td class="p-3 font-semibold text-slate-800">Đĩa quang (CD / DVD)</td>
                <td class="p-3 text-emerald-700 font-medium">Chi phí thấp, khó bị virus chỉnh sửa sau khi ghi đĩa.</td>
                <td class="p-3 text-rose-700">Dung lượng nhỏ (700MB - 4.7GB), dễ xước hỏng bề mặt, ít máy còn ổ đọc.</td>
                <td class="p-3 font-bold text-slate-600">Sao lưu cục bộ</td>
              </tr>
              <tr class="hover:bg-slate-50">
                <td class="p-3 font-semibold text-slate-800">Ổ cứng ngoài (External HDD/SSD)</td>
                <td class="p-3 text-emerald-700 font-medium">Dung lượng rất lớn (1TB - 4TB), tốc độ truyền tải nhanh.</td>
                <td class="p-3 text-rose-700">Kích thước to và nặng hơn USB; có thể hỏng dữ liệu nếu bị rơi hoặc va đập mạnh.</td>
                <td class="p-3 font-bold text-slate-600">Sao lưu cục bộ</td>
              </tr>
              <tr class="hover:bg-slate-50 bg-slate-50/50">
                <td class="p-3 font-semibold text-slate-800">Lưu trữ đám mây (Google Drive, OneDrive)</td>
                <td class="p-3 text-emerald-700 font-medium">Truy cập mọi nơi có mạng, tự động đồng bộ, an toàn ngay cả khi máy tính hỏng.</td>
                <td class="p-3 text-rose-700">Cần có kết nối Internet; có thể bị tin tặc nếu mật khẩu tài khoản yếu.</td>
                <td class="p-3 font-bold text-blue-700">Sao lưu từ xa (Khuyên dùng)</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Tab Content 3: Mật khẩu & Antivirus -->
      <div id="theoryTab-security" class="space-y-4 hidden">
        <div class="p-4 rounded-xl bg-purple-50 border border-purple-200">
          <h3 class="text-sm font-bold text-purple-900 mb-1 flex items-center gap-2">
            <i class="ph-bold ph-lock-key"></i> Bộ đôi lá chắn: Mật khẩu mạnh và Phần mềm diệt Virus
          </h3>
          <p class="text-xs text-slate-700 leading-relaxed">
            Dữ liệu cá nhân cần được bảo vệ 2 tầng: Tầng xác thực truy cập (Mật khẩu) và Tầng phòng thủ mã độc (Antivirus).
          </p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="p-4 rounded-xl border border-slate-200 bg-white space-y-2 text-xs">
            <div class="font-bold text-purple-900 uppercase tracking-wide mb-2 flex items-center gap-1.5">
              <i class="ph-fill ph-key"></i> 4 Tiêu chuẩn Mật khẩu mạnh (SGK Trang 15)
            </div>
            <ul class="text-slate-600 space-y-1.5 leading-relaxed">
              <li>• <strong>Độ dài:</strong> Tối thiểu từ <strong>8 ký tự</strong> trở lên.</li>
              <li>• <strong>Đa dạng thành phần:</strong> Kết hợp đủ cả 4 loại: chữ in hoa (<code class="font-bold text-purple-800">A-Z</code>), chữ in thường (<code class="font-bold text-purple-800">a-z</code>), chữ số (<code class="font-bold text-purple-800">0-9</code>) và ký tự đặc biệt (<code class="font-bold text-purple-800">@, #, $, %, !...</code>).</li>
              <li>• <strong>Không dùng từ thông thường:</strong> Không đặt theo tên riêng, ngày sinh, số điện thoại hay chuỗi số <code class="text-red-600 font-mono">12345678</code>.</li>
              <li>• <em>Ví dụ mật khẩu mạnh:</em> <code class="bg-emerald-100 text-emerald-900 px-2 py-0.5 rounded font-mono font-bold">2n#M1nhKh0a.</code> hoặc <code class="bg-emerald-100 text-emerald-900 px-2 py-0.5 rounded font-mono font-bold">V1etT3ach@2026</code>.</li>
            </ul>
          </div>

          <div class="p-4 rounded-xl border border-slate-200 bg-white space-y-2 text-xs">
            <div class="font-bold text-emerald-900 uppercase tracking-wide mb-2 flex items-center gap-1.5">
              <i class="ph-fill ph-shield-chevron"></i> Phần mềm diệt Virus (Antivirus)
            </div>
            <ul class="text-slate-600 space-y-1.5 leading-relaxed">
              <li>• <strong>Vai trò:</strong> Tự động quét phát hiện, cô lập và tiêu diệt virus, sâu máy tính (worm), phần mềm gián điệp (spyware).</li>
              <li>• <strong>Tích hợp sẵn trên Windows:</strong> <em>Windows Defender (Microsoft Defender)</em> luôn thường trực bảo vệ máy tính.</li>
              <li>• <strong>Các phần mềm uy tín:</strong> Kaspersky, Bkav, AVG, Avira, Avast.</li>
              <li>• <strong>Quy tắc vàng:</strong> Luôn duy trì bật chế độ bảo vệ thời gian thực (Real-time protection) và cập nhật cơ sở dữ liệu mẫu nhận diện virus định kỳ.</li>
            </ul>
          </div>
        </div>
      </div>

      <!-- Tab Content 4: Thao tác File Explorer -->
      <div id="theoryTab-explorer" class="space-y-4 hidden">
        <div class="p-4 rounded-xl bg-amber-50 border border-amber-200">
          <h3 class="text-sm font-bold text-amber-900 mb-1 flex items-center gap-2">
            <i class="ph-bold ph-keyboard"></i> Các thao tác cốt lõi trên File Explorer & Phím tắt nhanh
          </h3>
          <p class="text-xs text-slate-700 leading-relaxed">
            File Explorer là công cụ quản lý tệp tin và thư mục chính thức của hệ điều hành Windows. Nắm vững phím tắt giúp em thao tác nhanh gấp 3 lần!
          </p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="p-4 rounded-xl border border-slate-200 bg-white space-y-2 text-xs">
            <div class="font-bold text-slate-900 uppercase tracking-wide mb-2">Bảng phím tắt thường dùng</div>
            <div class="space-y-1.5">
              <div class="flex items-center justify-between p-2 rounded bg-slate-50 border border-slate-200">
                <span>Mở nhanh File Explorer:</span>
                <kbd class="px-2 py-0.5 bg-white border border-slate-300 rounded font-mono font-bold text-slate-800">Win + E</kbd>
              </div>
              <div class="flex items-center justify-between p-2 rounded bg-slate-50 border border-slate-200">
                <span>Tạo thư mục mới (New Folder):</span>
                <kbd class="px-2 py-0.5 bg-white border border-slate-300 rounded font-mono font-bold text-slate-800">Ctrl + Shift + N</kbd>
              </div>
              <div class="flex items-center justify-between p-2 rounded bg-slate-50 border border-slate-200">
                <span>Đổi tên (Rename):</span>
                <kbd class="px-2 py-0.5 bg-white border border-slate-300 rounded font-mono font-bold text-slate-800">F2</kbd>
              </div>
              <div class="flex items-center justify-between p-2 rounded bg-slate-50 border border-slate-200">
                <span>Sao chép (Copy) & Dán (Paste):</span>
                <kbd class="px-2 py-0.5 bg-white border border-slate-300 rounded font-mono font-bold text-slate-800">Ctrl + C ➔ Ctrl + V</kbd>
              </div>
              <div class="flex items-center justify-between p-2 rounded bg-slate-50 border border-slate-200">
                <span>Di chuyển (Cut) & Dán (Paste):</span>
                <kbd class="px-2 py-0.5 bg-white border border-slate-300 rounded font-mono font-bold text-slate-800">Ctrl + X ➔ Ctrl + V</kbd>
              </div>
            </div>
          </div>

          <div class="p-4 rounded-xl border border-slate-200 bg-white space-y-2 text-xs">
            <div class="font-bold text-slate-900 uppercase tracking-wide mb-2">Phân biệt bản chất: Copy vs Cut (SBT 3.6j, 3.6k)</div>
            <div class="p-3 rounded-lg bg-emerald-50 border border-emerald-200 leading-relaxed mb-2">
              <strong class="text-emerald-900">📋 SAO CHÉP (COPY):</strong> Tạo thêm một bản sao độc lập ở thư mục đích. <strong>TỆP GỐC TẠI VỊ TRÍ CŨ VẪN ĐƯỢC GIỮ NGUYÊN!</strong>
            </div>
            <div class="p-3 rounded-lg bg-amber-50 border border-amber-200 leading-relaxed">
              <strong class="text-amber-900">✂️ DI CHUYỂN (CUT):</strong> Đưa tệp sang thư mục đích. <strong>TỆP GỐC TẠI VỊ TRÍ CŨ SẼ BỊ XOÁ ĐI!</strong>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 4. PHÒNG THỰC HÀNH ẢO: SIMULATOR FILE EXPLORER SANDBOX -->
    <section class="bg-white rounded-2xl p-6 border border-slate-200 shadow-sm">
      <div class="flex items-center gap-3 mb-4">
        <div class="w-9 h-9 rounded-xl bg-indigo-100 text-indigo-800 flex items-center justify-center font-bold text-lg">
          <i class="ph-fill ph-folder-notch-open"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">4. Phòng thực hành ảo: File Explorer Tree Sandbox (SBT 3.10)</h2>
          <p class="text-xs text-slate-500">Mô phỏng giao diện File Explorer thật để thực hành tạo lập, đổi tên, di chuyển và xóa thư mục</p>
        </div>
      </div>

      <!-- Virtual File Explorer Window -->
      <div class="border border-slate-300 rounded-xl overflow-hidden shadow-sm bg-white">
        <!-- Top Toolbar -->
        <div class="bg-slate-100 p-2.5 border-b border-slate-200 flex flex-wrap items-center justify-between gap-2 text-xs">
          <div class="flex items-center gap-1.5 font-bold text-slate-700">
            <i class="ph-fill ph-hard-drive text-emerald-700 text-base"></i>
            <span>Đường dẫn hiện tại:</span>
            <span class="bg-white px-2.5 py-1 rounded border border-slate-300 font-mono text-emerald-800" id="currentPathText">C:\\DuLich</span>
          </div>
          <!-- Action Buttons -->
          <div class="flex flex-wrap items-center gap-1.5">
            <button onclick="sandboxNewFolder()" class="px-2.5 py-1 rounded bg-white hover:bg-emerald-50 border border-slate-300 hover:border-emerald-500 text-slate-800 font-medium transition flex items-center gap-1">
              <i class="ph-bold ph-folder-plus text-emerald-600"></i> Tạo thư mục mới
            </button>
            <button onclick="sandboxRename()" class="px-2.5 py-1 rounded bg-white hover:bg-blue-50 border border-slate-300 hover:border-blue-500 text-slate-800 font-medium transition flex items-center gap-1">
              <i class="ph-bold ph-pencil-simple text-blue-600"></i> Đổi tên (F2)
            </button>
            <button onclick="sandboxCopy()" class="px-2.5 py-1 rounded bg-white hover:bg-slate-50 border border-slate-300 text-slate-800 font-medium transition flex items-center gap-1">
              <i class="ph-bold ph-copy text-teal-600"></i> Copy
            </button>
            <button onclick="sandboxCut()" class="px-2.5 py-1 rounded bg-white hover:bg-slate-50 border border-slate-300 text-slate-800 font-medium transition flex items-center gap-1">
              <i class="ph-bold ph-scissors text-amber-600"></i> Cut
            </button>
            <button onclick="sandboxPaste()" class="px-2.5 py-1 rounded bg-white hover:bg-slate-50 border border-slate-300 text-slate-800 font-medium transition flex items-center gap-1">
              <i class="ph-bold ph-clipboard text-indigo-600"></i> Paste
            </button>
            <button onclick="sandboxDelete()" class="px-2.5 py-1 rounded bg-white hover:bg-rose-50 border border-slate-300 hover:border-rose-500 text-rose-700 font-medium transition flex items-center gap-1">
              <i class="ph-bold ph-trash text-rose-600"></i> Xóa
            </button>
            <button onclick="sandboxResetTree()" class="px-2.5 py-1 rounded bg-slate-200 hover:bg-slate-300 text-slate-700 font-semibold transition" title="Khôi phục cây ban đầu">
              <i class="ph-bold ph-arrow-counter-clockwise"></i> Đặt lại
            </button>
          </div>
        </div>

        <!-- Explorer Body: Left Sidebar (Tree) + Right View (Contents) -->
        <div class="grid grid-cols-1 md:grid-cols-3 min-h-[220px]">
          <!-- Left Navigation Pane -->
          <div class="p-3 border-r border-slate-200 bg-slate-50/50 text-xs space-y-1 font-medium text-slate-700">
            <div class="font-bold text-slate-900 uppercase text-[10px] tracking-wider mb-2">Cây thư mục ổ đĩa C:</div>
            <div onclick="selectSandboxNode('C:/DuLich')" class="folder-item p-1.5 rounded flex items-center gap-1.5" id="nav-C-DuLich">
              <i class="ph-fill ph-folder text-amber-500"></i> DuLich
            </div>
            <div class="pl-4 space-y-1">
              <div onclick="selectSandboxNode('C:/DuLich/GiaDinh')" class="folder-item p-1.5 rounded flex items-center gap-1.5" id="nav-C-DuLich-GiaDinh">
                <i class="ph-fill ph-folder text-amber-500"></i> GiaDinh
              </div>
              <div onclick="selectSandboxNode('C:/DuLich/DiemDen')" class="folder-item p-1.5 rounded flex items-center gap-1.5" id="nav-C-DuLich-DiemDen">
                <i class="ph-fill ph-folder text-amber-500"></i> DiemDen
              </div>
            </div>
            <div onclick="selectSandboxNode('C:/HocTap')" class="folder-item p-1.5 rounded flex items-center gap-1.5" id="nav-C-HocTap">
              <i class="ph-fill ph-folder text-amber-500"></i> HocTap
            </div>
          </div>

          <!-- Right Content Grid -->
          <div class="p-4 md:col-span-2 bg-white text-xs">
            <div class="text-[11px] text-slate-400 mb-3 flex items-center justify-between">
              <span>Nội dung trong thư mục: nhấp chọn mục để thực hiện thao tác</span>
              <span id="clipboardStatusText" class="font-mono text-emerald-700 font-semibold">Clipboard: Rỗng</span>
            </div>
            <div class="grid grid-cols-2 sm:grid-cols-3 gap-3" id="sandboxItemGrid">
              <!-- Rendered dynamically by script -->
            </div>
          </div>
        </div>

        <!-- Sandbox Status Message -->
        <div id="sandboxFeedback" class="p-2.5 bg-slate-900 text-slate-300 font-mono text-xs border-t border-slate-200 flex items-center gap-2">
          <i class="ph-bold ph-terminal text-emerald-400"></i>
          <span id="sandboxMsgText">Sẵn sàng thực hành! Nhấp chọn thư mục hoặc thử các nút chức năng phía trên.</span>
        </div>
      </div>
    </section>

    <!-- 5. CÔNG CỤ THỰC HÀNH: MÁY KIỂM TRA ĐỘ MẠNH MẬT KHẨU -->
    <section class="bg-white rounded-2xl p-6 border border-slate-200 shadow-sm">
      <div class="flex items-center gap-3 mb-4">
        <div class="w-9 h-9 rounded-xl bg-purple-100 text-purple-800 flex items-center justify-center font-bold text-lg">
          <i class="ph-fill ph-shield-check"></i>
        </div>
        <div>
          <h2 class="text-lg font-bold text-slate-900">5. Công cụ tương tác: Máy đo độ mạnh Mật khẩu chuẩn SGK (Trang 15)</h2>
          <p class="text-xs text-slate-500">Gõ thử mật khẩu để hệ thống phân tích mức độ an toàn theo 4 tiêu chuẩn vàng</p>
        </div>
      </div>

      <div class="p-5 rounded-xl bg-purple-50/50 border border-purple-200 max-w-2xl mx-auto space-y-4">
        <div>
          <label class="block text-xs font-bold text-purple-950 uppercase tracking-wide mb-1.5">
            Nhập mật khẩu kiểm tra thử:
          </label>
          <div class="relative">
            <input type="text" id="pwdInput" oninput="analyzePasswordStrength()" placeholder="Ví dụ: 2n#M1nhKh0a. hoặc matkhau..." class="w-full text-sm p-3 rounded-xl border border-purple-300 bg-white focus:outline-none focus:border-purple-600 font-mono font-medium pr-24">
            <button onclick="setSamplePassword('2n#M1nhKh0a.')" class="absolute right-2 top-2 px-2.5 py-1.5 rounded-lg bg-purple-100 hover:bg-purple-200 text-purple-900 text-xs font-semibold transition">
              Mẫu mạnh
            </button>
          </div>
        </div>

        <!-- Strength Meter Bar -->
        <div>
          <div class="flex items-center justify-between text-xs font-bold mb-1">
            <span>Mức độ bảo vệ:</span>
            <span id="pwdStrengthLabel" class="text-slate-500">Chưa nhập</span>
          </div>
          <div class="w-full bg-slate-200 rounded-full h-2.5 overflow-hidden">
            <div id="pwdStrengthBar" class="h-2.5 rounded-full transition-all duration-300" style="width: 0%; background-color: #94a3b8;"></div>
          </div>
        </div>

        <!-- 5 Checkpoints -->
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs pt-2">
          <div class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200" id="chk-len">
            <i class="ph-bold ph-x-circle text-rose-500 text-sm"></i>
            <span>Dài từ 8 ký tự trở lên</span>
          </div>
          <div class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200" id="chk-upper">
            <i class="ph-bold ph-x-circle text-rose-500 text-sm"></i>
            <span>Có chữ cái in hoa (A-Z)</span>
          </div>
          <div class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200" id="chk-lower">
            <i class="ph-bold ph-x-circle text-rose-500 text-sm"></i>
            <span>Có chữ cái in thường (a-z)</span>
          </div>
          <div class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200" id="chk-num">
            <i class="ph-bold ph-x-circle text-rose-500 text-sm"></i>
            <span>Có chữ số (0-9)</span>
          </div>
          <div class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 sm:col-span-2" id="chk-spec">
            <i class="ph-bold ph-x-circle text-rose-500 text-sm"></i>
            <span>Có ký tự đặc biệt (@, #, $, %, ^, &, *, !...)</span>
          </div>
        </div>
      </div>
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
              Câu 1 (SBT 3.2): Phương án nào sau đây KHÔNG PHẢI là lợi ích của việc tổ chức lưu trữ tệp trên máy tính một cách hợp lí?
            </p>
            <div class="space-y-1.5 text-xs text-slate-700">
              <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q1" value="A" class="text-emerald-600"> <span>A. Giúp em làm việc chuyên nghiệp hơn.</span>
              </label>
              <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q1" value="B" class="text-emerald-600"> <span>B. Giúp em tìm kiếm tài liệu nhanh hơn khi dữ liệu ngày càng nhiều.</span>
              </label>
              <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q1" value="C" class="text-emerald-600"> <span>C. Làm cho phần cứng máy tính chạy nhanh hơn vượt bậc.</span>
              </label>
              <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q1" value="D" class="text-emerald-600"> <span>D. Giúp em dễ dàng quản lí công việc, không bị nhầm lẫn.</span>
              </label>
            </div>
          </div>

          <!-- Q2 -->
          <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50">
            <p class="text-xs font-bold text-slate-800 mb-2">
              Câu 2 (SGK Trang 16): Trong các mật khẩu sau đây, mật khẩu nào là MẬT KHẨU MẠNH NHẤT?
            </p>
            <div class="space-y-1.5 text-xs text-slate-700">
              <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q2" value="A" class="text-emerald-600"> <span>A. 12345678</span>
              </label>
              <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q2" value="B" class="text-emerald-600"> <span>B. AnMinhKhoa</span>
              </label>
              <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q2" value="C" class="text-emerald-600"> <span>C. matkhau</span>
              </label>
              <label class="flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 hover:bg-slate-50 cursor-pointer">
                <input type="radio" name="q2" value="D" class="text-emerald-600"> <span>D. 2n#M1nhKh0a.</span>
              </label>
            </div>
          </div>
        </div>

        <!-- DẠNG 2: Đúng / Sai -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-emerald-900 uppercase tracking-wider border-b border-emerald-100 pb-2">
            Phần II: Câu trắc nghiệm Đúng / Sai (Xét tính đúng hoặc sai của từng nhận định - SBT 3.6)
          </div>

          <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50">
            <p class="text-xs font-bold text-slate-800 mb-3">
              Câu 3: Đánh giá tính đúng/sai của các nhận định về quản lý tệp và thư mục:
            </p>
            <div class="space-y-2 text-xs">
              <div class="p-2.5 rounded-lg bg-white border border-slate-200 flex items-center justify-between">
                <span class="max-w-xl">a) Trong một thư mục mẹ có thể tạo hai thư mục con trùng tên nhau.</span>
                <div class="flex items-center gap-3 shrink-0">
                  <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="q3_a" value="D"> Đúng</label>
                  <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="q3_a" value="S"> Sai</label>
                </div>
              </div>
              <div class="p-2.5 rounded-lg bg-white border border-slate-200 flex items-center justify-between">
                <span class="max-w-xl">b) Khi thực hiện sao chép (Copy) tệp sang vị trí khác, tệp gốc ban đầu vẫn được giữ nguyên.</span>
                <div class="flex items-center gap-3 shrink-0">
                  <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="q3_b" value="D"> Đúng</label>
                  <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="q3_b" value="S"> Sai</label>
                </div>
              </div>
              <div class="p-2.5 rounded-lg bg-white border border-slate-200 flex items-center justify-between">
                <span class="max-w-xl">c) Khi di chuyển (Cut) tệp sang vị trí khác, tệp gốc tại vị trí cũ sẽ bị xoá đi.</span>
                <div class="flex items-center gap-3 shrink-0">
                  <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="q3_c" value="D"> Đúng</label>
                  <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="q3_c" value="S"> Sai</label>
                </div>
              </div>
              <div class="p-2.5 rounded-lg bg-white border border-slate-200 flex items-center justify-between">
                <span class="max-w-xl">d) Các tệp chương trình máy tính (.exe, .msi, .bat) không phải là dữ liệu và không thể lưu trên đĩa.</span>
                <div class="flex items-center gap-3 shrink-0">
                  <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="q3_d" value="D"> Đúng</label>
                  <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="q3_d" value="S"> Sai</label>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- DẠNG 3: Điền từ / Trả lời ngắn -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-emerald-900 uppercase tracking-wider border-b border-emerald-100 pb-2">
            Phần III: Câu hỏi trả lời ngắn (SBT 3.7)
          </div>

          <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50">
            <p class="text-xs font-bold text-slate-800 mb-2">
              Câu 4: Sắp xếp thứ tự đúng các bước sao chép thư mục: a) Dán (Paste); b) Mở File Explorer; c) Chọn Copy (Nhập chuỗi dạng: b -> c -> a):
            </p>
            <div class="flex items-center gap-2 max-w-sm">
              <input type="text" id="q4_input" placeholder="Ví dụ: b -> c -> a" class="w-full text-xs p-2 rounded-lg border border-slate-300 focus:outline-none focus:border-emerald-600 font-medium font-mono">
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
          <p class="text-xs text-slate-500">Khắc sâu kiến thức trọng tâm và nhiệm vụ rèn luyện kỹ năng số</p>
        </div>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <!-- Tóm tắt ghi nhớ -->
        <div class="p-4 rounded-xl bg-gradient-to-br from-emerald-50 to-teal-50 border border-emerald-200">
          <h3 class="text-xs font-bold text-emerald-950 uppercase tracking-wide mb-3 flex items-center gap-1.5">
            <i class="ph-fill ph-check-circle text-emerald-700"></i> 4 Nguyên tắc vàng trong quản trị dữ liệu
          </h3>
          <ul class="text-xs text-slate-700 space-y-2 leading-relaxed">
            <li>• Cấu trúc cây thư mục phân cấp giúp quản lý dữ liệu ngăn nắp, tìm kiếm nhanh và làm việc chuyên nghiệp.</li>
            <li>• Phân biệt rõ: <strong>Copy (giữ nguyên tệp gốc)</strong> khác hoàn toàn với <strong>Cut (xóa tệp gốc)</strong>.</li>
            <li>• <strong>Mật khẩu mạnh:</strong> Dài trên 8 ký tự, đủ chữ hoa, thường, số và ký tự đặc biệt.</li>
            <li>• <strong>Sao lưu dữ liệu định kỳ:</strong> Sử dụng dịch vụ đám mây (Google Drive/OneDrive) để bảo vệ tệp trước mọi sự cố.</li>
          </ul>
        </div>

        <!-- Nhiệm vụ vận dụng -->
        <div class="p-4 rounded-xl bg-gradient-to-br from-blue-50 to-slate-50 border border-blue-200">
          <h3 class="text-xs font-bold text-blue-950 uppercase tracking-wide mb-3 flex items-center gap-1.5">
            <i class="ph-fill ph-folder-notch text-blue-700"></i> Bài tập vận dụng tại nhà / phòng máy
          </h3>
          <ol class="text-xs text-slate-700 space-y-2 leading-relaxed list-decimal list-inside">
            <li>Tạo cấu trúc cây thư mục <strong>HocTap_Lop7</strong> trên ổ đĩa D: hoặc thư mục cá nhân, chia thành 5 thư mục con: <em>Toan, NguVan, TinHoc, TiengAnh, KHTN</em>.</li>
            <li>Thực hành đổi mật khẩu tài khoản email học tập hoặc máy tính cá nhân sang một mật khẩu mạnh đạt chuẩn.</li>
            <li>Thử tải lên một tệp bài tập lên Google Drive để trải nghiệm tính năng sao lưu từ xa an toàn.</li>
          </ol>
        </div>
      </div>
    </section>

    <!-- 8. LUYỆN GIẢI TOÀN BỘ 10 BÀI TẬP SBT (3.1 - 3.10) -->
    <section class="bg-white rounded-2xl p-6 border border-slate-200 shadow-sm">
      <div class="flex items-center justify-between gap-3 mb-6 pb-4 border-b border-slate-200">
        <div class="flex items-center gap-3">
          <div class="w-9 h-9 rounded-xl bg-rose-100 text-rose-800 flex items-center justify-center font-bold text-lg">
            <i class="ph-fill ph-books"></i>
          </div>
          <div>
            <h2 class="text-lg font-bold text-slate-900">8. Luyện giải Sách Bài Tập (SBT Tin học 7 - Bài 3)</h2>
            <p class="text-xs text-slate-500">Đầy đủ 10 bài tập (Trang 9 – 11 SBT) có lời giải chính thức của Tác giả kèm phân tích sư phạm</p>
          </div>
        </div>
        <button onclick="toggleAllSbtAnswers()" id="toggleAllSbtBtn" class="px-3 py-1.5 rounded-lg border border-slate-300 hover:bg-slate-100 text-slate-700 text-xs font-semibold transition">
          Mở tất cả đáp án
        </button>
      </div>

      <!-- SBT Exercises List -->
      <div class="space-y-4" id="sbtContainer">

        <!-- 3.1 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 3.1 (Trang 9 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Các tệp chương trình thường có phần mở rộng là gì?</p>
              <div class="text-xs text-slate-600 space-y-0.5 mt-1">
                <div>A. .exe.</div>
                <div>B. .docx.</div>
                <div>C. .pptx.</div>
                <div>D. .txt.</div>
              </div>
            </div>
            <button onclick="toggleSbtAnswer('sbt3_1')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt3_1" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ: A</div>
            <p><strong>Phân tích sư phạm:</strong> .exe là phần mở rộng chuẩn của các tệp chương trình máy tính có thể tự thực thi. (B: Word, C: PowerPoint, D: Notepad là tệp dữ liệu ứng dụng).</p>
          </div>
        </div>

        <!-- 3.2 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 3.2 (Trang 9 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Phương án nào sau đây không phải là lợi ích của việc tổ chức lưu trữ tệp trên máy tính một cách hợp lí?</p>
              <div class="text-xs text-slate-600 space-y-0.5 mt-1">
                <div>A. Giúp em làm việc chuyên nghiệp hơn.</div>
                <div>B. Giúp em tìm được tài liệu nhanh hơn khi dữ liệu trên máy tính ngày càng nhiều.</div>
                <div>C. Máy tính sẽ chạy nhanh hơn.</div>
                <div>D. Giúp em dễ dàng quản lí công việc không bị nhầm lẫn.</div>
              </div>
            </div>
            <button onclick="toggleSbtAnswer('sbt3_2')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt3_2" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ: C</div>
            <p><strong>Phân tích sư phạm:</strong> Tổ chức lưu trữ tệp hợp lý là phương pháp sắp xếp thông tin giúp con người làm việc khoa học, không làm thay đổi tốc độ xử lý vật lý của phần cứng máy tính.</p>
          </div>
        </div>

        <!-- 3.3 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 3.3 (Trang 9 – 10 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Để bảo vệ dữ liệu em có thể sử dụng các cách nào sau đây?</p>
              <div class="text-xs text-slate-600 space-y-0.5 mt-1">
                <div>A. Sao lưu dữ liệu ở bộ nhớ ngoài hoặc lưu trữ đám mây.</div>
                <div>B. Cài đặt chương trình phòng chống virus.</div>
                <div>C. Đặt mật khẩu mạnh để truy cập vào máy tính hoặc tài khoản trên mạng.</div>
                <div>D. Cả A, B, C.</div>
              </div>
            </div>
            <button onclick="toggleSbtAnswer('sbt3_3')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt3_3" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ: D</div>
            <p><strong>Phân tích sư phạm:</strong> Cần kết hợp đồng bộ cả 3 biện pháp: sao lưu dự phòng, phòng chống virus và đặt mật khẩu mạnh để bảo vệ dữ liệu đa tầng.</p>
          </div>
        </div>

        <!-- 3.4 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 3.4 (Trang 10 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Việc nào sau đây là không đúng khi quản lí tệp và thư mục trên máy tính?</p>
              <div class="text-xs text-slate-600 space-y-0.5 mt-1">
                <div>A. Đặt tên tệp hợp lí, ngắn gọn gợi nhớ đến nội dung của tệp.</div>
                <div>B. Phân loại dữ liệu trước khi lưu trữ.</div>
                <div>C. Các tài liệu cùng loại đặt trong một thư mục.</div>
                <div>D. Tạo nhiều tệp và thư mục giống nhau trên nhiều ổ đĩa.</div>
              </div>
            </div>
            <button onclick="toggleSbtAnswer('sbt3_4')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt3_4" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ: D</div>
            <p><strong>Phân tích sư phạm:</strong> Việc tạo nhiều tệp/thư mục trùng lặp trên nhiều ổ đĩa gây lãng phí dung lượng và gây nhầm lẫn khi chỉnh sửa, cập nhật tài liệu.</p>
          </div>
        </div>

        <!-- 3.5 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 3.5 (Trang 10 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Việc nào sau đây không phải là cách mở File Explorer?</p>
              <div class="text-xs text-slate-600 space-y-0.5 mt-1">
                <div>A. Nháy đúp chuột vào biểu tượng This PC trên màn hình nền.</div>
                <div>B. Nháy chuột vào biểu tượng File Explorer trên thanh công việc.</div>
                <div>C. Nháy đúp chuột vào bất kì biểu tượng nào trên màn hình nền.</div>
                <div>D. Nháy đúp chuột vào thư mục bất kì trên màn hình nền.</div>
              </div>
            </div>
            <button onclick="toggleSbtAnswer('sbt3_5')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt3_5" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ: C</div>
            <p><strong>Phân tích sư phạm:</strong> Nháy đúp vào biểu tượng bất kỳ (ví dụ game, phần mềm) sẽ khởi chạy ứng dụng đó chứ không mở cửa sổ duyệt tệp File Explorer.</p>
          </div>
        </div>

        <!-- 3.6 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 3.6 (Trang 10 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Đánh dấu X vào ô Đúng/Sai tương ứng cho 11 phát biểu về tệp và thư mục:</p>
            </div>
            <button onclick="toggleSbtAnswer('sbt3_6')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt3_6" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ:</div>
            <p>• <strong>CÁC PHÁT BIỂU ĐÚNG:</strong> a, b, d, e, f, h, k.<br>
            • <strong>CÁC PHÁT BIỂU SAI:</strong> c, g, i, j.<br><br>
            <strong>Giải thích các câu sai:</strong><br>
            - c sai: Không thể xóa/đổi tên các tệp hệ thống đang hoạt động.<br>
            - g sai: Trong cùng một thư mục mẹ, không thể tạo 2 thư mục con cùng tên.<br>
            - i sai: Khi bật hiển thị đuôi mở rộng, người dùng hoàn toàn đổi được phần mở rộng.<br>
            - j sai: Sao chép thì tệp gốc vẫn giữ nguyên, chỉ có di chuyển thì tệp gốc mới bị xóa.</p>
          </div>
        </div>

        <!-- 3.7 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 3.7 (Trang 11 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Sắp xếp thứ tự đúng theo các bước để sao chép một thư mục sang thư mục khác:</p>
              <div class="text-xs text-slate-600 space-y-0.5 mt-1">
                <div>a) Mở thư mục muốn sao chép đến, nháy phải chuột chọn lệnh Paste (Ctrl + V).</div>
                <div>b) Mở chương trình File Explorer.</div>
                <div>c) Nháy nút phải chuột vào thư mục cần sao chép chọn lệnh Copy (Ctrl + C).</div>
              </div>
            </div>
            <button onclick="toggleSbtAnswer('sbt3_7')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt3_7" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ: b ➔ c ➔ a</div>
            <p><strong>Giải thích:</strong> Mở File Explorer trước (b) ➔ Nháy phải vào thư mục nguồn chọn Copy (c) ➔ Mở thư mục đích chọn Paste (a).</p>
          </div>
        </div>

        <!-- 3.8 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 3.8 (Trang 11 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Em hãy nêu các bước thực hiện để di chuyển một thư mục.</p>
            </div>
            <button onclick="toggleSbtAnswer('sbt3_8')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt3_8" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ:</div>
            <p>• <strong>Bước 1:</strong> Mở chương trình File Explorer bằng cách nháy chuột vào biểu tượng trên thanh công việc (hoặc phím Win + E).<br>
            • <strong>Bước 2:</strong> Nháy nút phải chuột vào thư mục muốn di chuyển, chọn lệnh <strong>Cut</strong> (hoặc nhấn phím <strong>Ctrl + X</strong>).<br>
            • <strong>Bước 3:</strong> Mở thư mục muốn di chuyển đến, nháy nút phải chuột vào chỗ trống ở khung bên phải cửa sổ File Explorer, chọn lệnh <strong>Paste</strong> (hoặc nhấn phím <strong>Ctrl + V</strong>).</p>
          </div>
        </div>

        <!-- 3.9 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 3.9 (Trang 11 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Điền các từ/cụm từ: Delete, New/Folder, Rename vào chỗ trống cho phù hợp.</p>
            </div>
            <button onclick="toggleSbtAnswer('sbt3_9')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt3_9" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ ĐÁP ÁN CHÍNH THỨC CỦA TÁC GIẢ:</div>
            <p>• a) Điền cụm từ: <strong>New/Folder</strong> (tạo thư mục mới)<br>
            • b) Điền từ: <strong>Delete</strong> (xoá thư mục)<br>
            • c) Điền từ: <strong>Rename</strong> (đổi tên thư mục)</p>
          </div>
        </div>

        <!-- 3.10 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-white hover:border-emerald-300 transition">
          <div class="flex items-start justify-between gap-3">
            <div class="space-y-1">
              <span class="text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">Bài 3.10 (Trang 11 SBT)</span>
              <p class="text-xs font-semibold text-slate-900 mt-1">Thực hành: Tạo lập, đổi tên, di chuyển và xóa cấu trúc thư mục 'DuLich' theo Hình 3.1 - 3.3.</p>
            </div>
            <button onclick="toggleSbtAnswer('sbt3_10')" class="px-2.5 py-1 rounded bg-slate-100 hover:bg-emerald-50 text-slate-700 hover:text-emerald-800 text-xs font-bold transition shrink-0">
              Xem đáp án
            </button>
          </div>
          <div id="sbt3_10" class="hidden mt-3 pt-3 border-t border-slate-100 text-xs text-slate-700 bg-emerald-50/60 p-3 rounded-lg leading-relaxed">
            <div class="font-bold text-emerald-900 mb-1">✅ HƯỚNG DẪN THỰC HÀNH CHÍNH THỨC TỪNG BƯỚC:</div>
            <p>• <strong>a) Tạo thư mục:</strong> Mở ổ đĩa C:\\ ➔ Nháy phải vào chỗ trống chọn New/Folder ➔ Nhập tên "DuLich" và "HocTap". Trong DuLich tạo tiếp các thư mục con theo cấu trúc.<br>
            • <strong>b) Di chuyển thư mục:</strong> Nháy phải vào "Ảnh chụp", chọn Cut ➔ Mở thư mục "Lưu trữ" ➔ Nháy phải chọn Paste.<br>
            • <strong>c) Sao chép thư mục:</strong> Nháy phải vào "Trò chơi", chọn Copy ➔ Mở "Phần mềm cài đặt" ➔ Nháy phải chọn Paste.<br>
            • <strong>d) Đổi tên thư mục:</strong> Nháy phải vào "Tài liệu học", chọn Rename (F2) ➔ Gõ "Khám phá" ➔ Nhấn Enter.<br>
            • <strong>e) Xoá thư mục:</strong> Nháy phải vào "Trò chơi" ở vị trí gốc ➔ Chọn Delete.</p>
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
        Tin học 7 (KNTT) • Bài 3: Quản lí dữ liệu trong máy tính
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
        const text = 'Bài ba: Quản lí dữ liệu trong máy tính. Dữ liệu trong máy tính được tổ chức theo cấu trúc cây thư mục. Luôn bảo vệ dữ liệu bằng sao lưu định kỳ, đặt mật khẩu mạnh và cài phần mềm diệt virus.';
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
        fb.innerHTML = '<strong>🎉 Chính xác tuyệt đối!</strong> Việc tạo cây thư mục phân cấp rõ ràng theo chủ đề và thời gian là giải pháp tối ưu giúp con người quản lý và tìm lại tài liệu nhanh nhất.';
      } else {
        fb.classList.add('bg-rose-50', 'text-rose-900', 'border-rose-200');
        fb.innerHTML = '<strong>Chưa chính xác!</strong> Hãy suy ngẫm: Để lẫn lộn hàng trăm tệp sẽ khiến việc tìm kiếm cực kỳ khó khăn. Phương án tối ưu là <strong>B</strong> (Tạo cây thư mục phân loại theo chủ đề).';
      }
    }

    // Theory Tabs Switcher
    function switchTheoryTab(tabKey) {
      const tabs = ['tree', 'backup', 'security', 'explorer'];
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

    // Virtual File Explorer Sandbox Data & Logic
    let currentPath = 'C:/DuLich';
    let selectedItem = null;
    let clipboard = { op: null, item: null };

    // Tree structure store
    const fileSystem = {
      'C:/DuLich': [
        { name: 'GiaDinh', type: 'folder' },
        { name: 'DiemDen', type: 'folder' },
        { name: 'KeHoachChuyenDi.docx', type: 'file' }
      ],
      'C:/DuLich/GiaDinh': [
        { name: 'AnhCaNha.jpg', type: 'file' }
      ],
      'C:/DuLich/DiemDen': [
        { name: 'BanNgay', type: 'folder' },
        { name: 'BinhMinh', type: 'folder' },
        { name: 'HoangHon', type: 'folder' },
        { name: 'PhaoHoa01.jpg', type: 'file' },
        { name: 'PhaoHoa02.jpg', type: 'file' }
      ],
      'C:/HocTap': [
        { name: 'TinHoc7.docx', type: 'file' },
        { name: 'BaiTapToan.xlsx', type: 'file' }
      ]
    };

    function renderSandboxView() {
      document.getElementById('currentPathText').innerText = currentPath.replace(/\\//g, '\\\\');
      const grid = document.getElementById('sandboxItemGrid');
      grid.innerHTML = '';

      const items = fileSystem[currentPath] || [];
      if (items.length === 0) {
        grid.innerHTML = '<div class="col-span-3 text-slate-400 italic text-center py-6">Thư mục trống</div>';
        return;
      }

      items.forEach(it => {
        const itemEl = document.createElement('div');
        itemEl.className = 'folder-item p-2.5 rounded-lg border border-slate-200 flex items-center gap-2 text-xs font-medium text-slate-800';
        if (selectedItem && selectedItem.name === it.name) {
          itemEl.classList.add('folder-selected');
        }
        
        const iconHtml = it.type === 'folder' 
          ? '<i class="ph-fill ph-folder text-amber-500 text-lg"></i>' 
          : '<i class="ph-fill ph-file-doc text-blue-500 text-lg"></i>';
        
        itemEl.innerHTML = `${iconHtml} <span class="truncate">${it.name}</span>`;
        itemEl.onclick = () => {
          selectedItem = it;
          renderSandboxView();
          setSandboxMsg(`Đã chọn: ${it.name} (${it.type === 'folder' ? 'Thư mục' : 'Tệp tin'})`);
        };
        grid.appendChild(itemEl);
      });
    }

    function selectSandboxNode(path) {
      currentPath = path;
      selectedItem = null;
      renderSandboxView();
      setSandboxMsg(`Đang xem thư mục: ${path}`);
    }

    function setSandboxMsg(msg) {
      document.getElementById('sandboxMsgText').innerText = msg;
    }

    function sandboxNewFolder() {
      const name = prompt('Nhập tên thư mục mới:', 'New Folder');
      if (!name) return;
      const items = fileSystem[currentPath] || [];
      if (items.some(x => x.name.toLowerCase() === name.toLowerCase())) {
        alert('⚠️ Lỗi: Trong cùng một thư mục mẹ không thể có hai thư mục trùng tên (SBT 3.6g)!');
        return;
      }
      items.push({ name: name, type: 'folder' });
      fileSystem[currentPath + '/' + name] = [];
      renderSandboxView();
      setSandboxMsg(`✅ Đã tạo thư mục mới: ${name}`);
    }

    function sandboxRename() {
      if (!selectedItem) {
        alert('Vui lòng nhấp chọn một tệp hoặc thư mục trước khi đổi tên!');
        return;
      }
      const newName = prompt('Nhập tên mới (F2):', selectedItem.name);
      if (!newName || newName === selectedItem.name) return;
      const oldName = selectedItem.name;
      selectedItem.name = newName;
      renderSandboxView();
      setSandboxMsg(`✅ Đã đổi tên: ${oldName} ➔ ${newName}`);
    }

    function sandboxCopy() {
      if (!selectedItem) {
        alert('Vui lòng nhấp chọn mục cần sao chép (Ctrl + C)!');
        return;
      }
      clipboard = { op: 'copy', item: { ...selectedItem }, srcPath: currentPath };
      document.getElementById('clipboardStatusText').innerText = `Clipboard: Copy "${selectedItem.name}"`;
      setSandboxMsg(`📋 Đã lưu vào bộ nhớ tạm: Copy "${selectedItem.name}" (Tệp gốc vẫn giữ nguyên)`);
    }

    function sandboxCut() {
      if (!selectedItem) {
        alert('Vui lòng nhấp chọn mục cần di chuyển (Ctrl + X)!');
        return;
      }
      clipboard = { op: 'cut', item: { ...selectedItem }, srcPath: currentPath };
      document.getElementById('clipboardStatusText').innerText = `Clipboard: Cut "${selectedItem.name}"`;
      setSandboxMsg(`✂️ Đã lưu vào bộ nhớ tạm: Cut "${selectedItem.name}" (Sẽ xóa tệp gốc sau khi dán)`);
    }

    function sandboxPaste() {
      if (!clipboard.item) {
        alert('Bộ nhớ tạm (Clipboard) đang rỗng! Vui lòng chọn Copy hoặc Cut trước.');
        return;
      }
      const items = fileSystem[currentPath] = fileSystem[currentPath] || [];
      if (items.some(x => x.name.toLowerCase() === clipboard.item.name.toLowerCase())) {
        alert('⚠️ Thư mục này đã có mục trùng tên!');
        return;
      }
      items.push({ ...clipboard.item });

      if (clipboard.op === 'cut') {
        // Remove from srcPath
        const srcItems = fileSystem[clipboard.srcPath] || [];
        fileSystem[clipboard.srcPath] = srcItems.filter(x => x.name !== clipboard.item.name);
        setSandboxMsg(`📥 Đã di chuyển thành công "${clipboard.item.name}" sang ${currentPath} (Tệp gốc đã bị xóa)`);
        clipboard = { op: null, item: null };
        document.getElementById('clipboardStatusText').innerText = 'Clipboard: Rỗng';
      } else {
        setSandboxMsg(`📥 Đã dán thành công bản sao "${clipboard.item.name}" vào ${currentPath}`);
      }
      renderSandboxView();
    }

    function sandboxDelete() {
      if (!selectedItem) {
        alert('Vui lòng nhấp chọn mục cần xóa (Delete)!');
        return;
      }
      if (confirm(`Bạn có chắc muốn xóa "${selectedItem.name}"?`)) {
        const name = selectedItem.name;
        fileSystem[currentPath] = fileSystem[currentPath].filter(x => x.name !== name);
        selectedItem = null;
        renderSandboxView();
        setSandboxMsg(`🗑️ Đã xóa: "${name}"`);
      }
    }

    function sandboxResetTree() {
      location.reload();
    }

    // Password Strength Analyzer Logic
    function setSamplePassword(pwd) {
      document.getElementById('pwdInput').value = pwd;
      analyzePasswordStrength();
    }

    function analyzePasswordStrength() {
      const pwd = document.getElementById('pwdInput').value;
      const chkLen = pwd.length >= 8;
      const chkUpper = /[A-Z]/.test(pwd);
      const chkLower = /[a-z]/.test(pwd);
      const chkNum = /[0-9]/.test(pwd);
      const chkSpec = /[@#$%^&*!_.,~]/.test(pwd);

      updateCheckUI('chk-len', chkLen);
      updateCheckUI('chk-upper', chkUpper);
      updateCheckUI('chk-lower', chkLower);
      updateCheckUI('chk-num', chkNum);
      updateCheckUI('chk-spec', chkSpec);

      let score = 0;
      if (chkLen) score += 20;
      if (chkUpper) score += 20;
      if (chkLower) score += 20;
      if (chkNum) score += 20;
      if (chkSpec) score += 20;

      const bar = document.getElementById('pwdStrengthBar');
      const label = document.getElementById('pwdStrengthLabel');
      bar.style.width = score + '%';

      if (score === 0) {
        bar.style.backgroundColor = '#94a3b8';
        label.innerText = 'Chưa nhập';
        label.className = 'text-slate-500 font-bold';
      } else if (score <= 40) {
        bar.style.backgroundColor = '#ef4444';
        label.innerText = 'RẤT YẾU (Dễ bị đánh cắp)';
        label.className = 'text-rose-600 font-bold';
      } else if (score <= 80) {
        bar.style.backgroundColor = '#f59e0b';
        label.innerText = 'TRUNG BÌNH (Cần thêm ký tự đặc biệt)';
        label.className = 'text-amber-600 font-bold';
      } else {
        bar.style.backgroundColor = '#10b981';
        label.innerText = 'MẠNH (Đạt chuẩn an toàn SGK)';
        label.className = 'text-emerald-600 font-bold';
      }
    }

    function updateCheckUI(id, pass) {
      const el = document.getElementById(id);
      if (pass) {
        el.className = 'flex items-center gap-2 p-2 rounded-lg bg-emerald-50 border border-emerald-300 text-emerald-900';
        el.querySelector('i').className = 'ph-bold ph-check-circle text-emerald-600 text-sm';
      } else {
        el.className = 'flex items-center gap-2 p-2 rounded-lg bg-white border border-slate-200 text-slate-600';
        el.querySelector('i').className = 'ph-bold ph-x-circle text-rose-500 text-sm';
      }
    }

    // Grade All Quizzes Logic
    function gradeAllQuizzes() {
      let score = 0;
      let review = [];

      // Q1: C (SBT 3.2)
      const q1 = document.querySelector('input[name="q1"]:checked');
      if (q1 && q1.value === 'C') {
        score += 2.5;
        review.push('• Câu 1: Đúng (+2.5đ) - Sắp xếp tệp không làm phần cứng máy tính chạy nhanh hơn.');
      } else {
        review.push('• Câu 1: Sai (0đ) - Đáp án đúng là C (Máy tính chạy nhanh hơn không phải lợi ích của tổ chức lưu trữ).');
      }

      // Q2: D (SGK Trang 16)
      const q2 = document.querySelector('input[name="q2"]:checked');
      if (q2 && q2.value === 'D') {
        score += 2.5;
        review.push('• Câu 2: Đúng (+2.5đ) - 2n#M1nhKh0a. đạt chuẩn mạnh nhất (đủ 4 thành phần ký tự).');
      } else {
        review.push('• Câu 2: Sai (0đ) - Đáp án đúng là D (2n#M1nhKh0a.).');
      }

      // Q3: Đúng/Sai (4 ý: a-S, b-D, c-D, d-S) -> 2.5 điểm (mỗi ý 0.625đ)
      let q3Score = 0;
      const q3a = document.querySelector('input[name="q3_a"]:checked');
      const q3b = document.querySelector('input[name="q3_b"]:checked');
      const q3c = document.querySelector('input[name="q3_c"]:checked');
      const q3d = document.querySelector('input[name="q3_d"]:checked');

      if (q3a && q3a.value === 'S') q3Score += 0.625;
      if (q3b && q3b.value === 'D') q3Score += 0.625;
      if (q3c && q3c.value === 'D') q3Score += 0.625;
      if (q3d && q3d.value === 'S') q3Score += 0.625;
      score += q3Score;
      review.push(`• Câu 3 (Đúng/Sai): Đạt ${q3Score.toFixed(2)}/2.5đ (Đáp án chuẩn: a-Sai, b-Đúng, c-Đúng, d-Sai).`);

      // Q4: b -> c -> a (SBT 3.7) -> 2.5 điểm
      const q4Input = document.getElementById('q4_input').value.trim().toLowerCase().replace(/\\s+/g, '');
      if (q4Input.includes('b->c->a') || q4Input.includes('b,c,a') || q4Input === 'bca') {
        score += 2.5;
        review.push('• Câu 4: Đúng (+2.5đ) - Quy trình sao chép chuẩn: Mở File Explorer (b) ➔ Copy (c) ➔ Paste (a).');
      } else {
        review.push('• Câu 4: Sai (0đ) - Đáp án đúng là: b -> c -> a.');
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
      for (let i = 1; i <= 10; i++) {
        const el = document.getElementById('sbt3_' + i);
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

    // Initial Sandbox Render
    window.addEventListener('DOMContentLoaded', () => {
      renderSandboxView();
    });
  </script>
</body>
</html>
'''

    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"[OK] Da tao thanh cong trang Web tuong tac tai: {out_file}")

if __name__ == "__main__":
    generate_lop07_bai03_html()
