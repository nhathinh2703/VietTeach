# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 1: Thiết bị vào – ra (Tin học 7 KNTT)
Bao gồm đầy đủ 8 mục sư phạm theo quy chuẩn VietTeach:
1. Yêu cầu cần đạt
2. Khởi động tương tác
3. Khám phá kiến thức cốt lõi (Tabs trực quan)
4. Phòng thực hành ảo: Simulator nối dây cổng kết nối PC Case & kiểm tra thứ tự cấp nguồn
5. Bài tập phân loại thiết bị tương tác (Device Classifier 4 nhóm)
6. Đánh giá trắc nghiệm 3 định dạng chuẩn GDPT 2018 có chấm điểm tức thì
7. Tóm tắt cốt lõi & Vận dụng thực tế
8. Hướng dẫn giải toàn bộ 15 bài tập SBT (1.1 - 1.15) có nút toggle ẩn/hiện đáp án
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

def generate_lop07_bai01_html():
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-07")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "bai-01-thiet-bi-vao-ra.html")

    html_content = '''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Môn Tin học 7 - Bài 1: Thiết bị vào – ra | VietTeach</title>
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
    .port-slot { transition: all 0.2s ease; }
    .port-slot:hover { border-color: #059669; }
    .wire-item { cursor: pointer; transition: all 0.2s ease; }
    .wire-item:hover { transform: scale(1.02); }
    .wire-selected { ring: 3px solid #059669; background-color: #ecfdf5 !important; }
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
        <i class="ph-fill ph-desktop"></i> Chủ đề 1: Máy tính và cộng đồng
      </div>
      <h1 class="text-2xl md:text-4xl font-extrabold tracking-tight leading-tight">
        Bài 1: Thiết bị vào – ra
      </h1>
      <p class="text-emerald-100/90 text-sm md:text-base mt-2 max-w-3xl leading-relaxed">
        Khám phá thế giới đa dạng của các thiết bị ngoại vi; phân biệt thiết bị vào, thiết bị ra và thiết bị thông minh; 
        làm chủ hệ thống cổng kết nối phía sau thân máy tính PC và rèn luyện các nguyên tắc vàng về an toàn thiết bị số.
      </p>

      <!-- Metadata & Download Buttons -->
      <div class="mt-6 pt-6 border-t border-emerald-700/50 flex flex-wrap items-center justify-between gap-4">
        <div class="flex flex-wrap items-center gap-4 text-xs text-emerald-200">
          <span class="flex items-center gap-1.5"><i class="ph-bold ph-clock"></i> Thời lượng: 02 tiết (90 phút)</span>
          <span class="flex items-center gap-1.5"><i class="ph-bold ph-book-open"></i> Sách Kết nối tri thức (Trang 5–9)</span>
          <span class="flex items-center gap-1.5"><i class="ph-bold ph-check-circle"></i> Chuẩn GDPT 2018</span>
        </div>
        <div class="flex items-center gap-2">
          <a href="bai-01-thiet-bi-vao-ra.docx" download class="inline-flex items-center gap-1.5 px-3 py-1.5 bg-white/10 hover:bg-white/20 text-white rounded-lg text-xs font-bold border border-white/20 transition backdrop-blur shadow-sm">
            <i class="ph-bold ph-file-doc text-blue-300"></i> Tải Giáo án Word (CV 5512)
          </a>
          <a href="bai-01-thiet-bi-vao-ra.pptx" download class="inline-flex items-center gap-1.5 px-3 py-1.5 bg-amber-500 hover:bg-amber-600 text-slate-950 rounded-lg text-xs font-bold transition shadow-sm">
            <i class="ph-bold ph-presentation text-slate-950"></i> Tải Slide PowerPoint 16:9
          </a>
        </div>
      </div>
    </div>
  </section>

  <!-- MAIN BODY -->
  <main class="max-w-5xl mx-auto px-4 py-8 flex-1 space-y-12">

    <!-- MỤC 1: YÊU CẦU CẦN ĐẠT -->
    <section class="space-y-4">
      <div class="flex items-center gap-2.5 text-emerald-900 border-b border-emerald-200 pb-2">
        <span class="w-7 h-7 rounded-lg bg-emerald-600 text-white flex items-center justify-center font-extrabold text-sm shadow">1</span>
        <h2 class="text-lg md:text-xl font-bold">Yêu cầu cần đạt (Mục tiêu bài học)</h2>
      </div>

      <div class="grid md:grid-cols-3 gap-4">
        <!-- Card 1: Kiến thức -->
        <div class="bg-emerald-50/70 border border-emerald-200 rounded-2xl p-4 space-y-2 study-card">
          <div class="flex items-center gap-2 text-emerald-800 font-bold text-sm">
            <i class="ph-bold ph-book-bookmark text-base"></i>
            <span>Về kiến thức</span>
          </div>
          <ul class="text-xs text-slate-700 space-y-1.5 list-disc list-inside leading-relaxed">
            <li>Nhận biết được các thiết bị vào – ra có nhiều loại, hình dạng khác nhau.</li>
            <li>Nắm rõ chức năng của thiết bị vào – ra trong thu nhận, lưu trữ, xử lí và truyền dữ liệu.</li>
            <li>Phân biệt thiết bị vào, thiết bị ra, thiết bị lưu trữ và thiết bị vừa vào vừa ra.</li>
            <li>Nêu được ví dụ về thao tác không đúng cách gây lỗi phần cứng hoặc mất an toàn dữ liệu.</li>
          </ul>
        </div>

        <!-- Card 2: Kĩ năng -->
        <div class="bg-blue-50/70 border border-blue-200 rounded-2xl p-4 space-y-2 study-card">
          <div class="flex items-center gap-2 text-blue-800 font-bold text-sm">
            <i class="ph-bold ph-wrench text-base"></i>
            <span>Về năng lực & Kĩ năng</span>
          </div>
          <ul class="text-xs text-slate-700 space-y-1.5 list-disc list-inside leading-relaxed">
            <li>Nhận diện đúng vị trí và chuẩn cắm các cổng kết nối phía sau thân máy tính PC.</li>
            <li>Ghép nối chính xác các đầu cắm: USB, HDMI, VGA, Audio 3.5mm, LAN và Dây nguồn.</li>
            <li>Thực hiện thành thạo quy trình cấp nguồn: cắm ngoại vi trước, cắm nguồn và bật máy sau.</li>
            <li>Ngắt kết nối an toàn thiết bị nhớ ngoài bằng lệnh <em>Safely Remove Hardware</em>.</li>
          </ul>
        </div>

        <!-- Card 3: Phẩm chất -->
        <div class="bg-amber-50/70 border border-amber-200 rounded-2xl p-4 space-y-2 study-card">
          <div class="flex items-center gap-2 text-amber-800 font-bold text-sm">
            <i class="ph-bold ph-shield-check text-base"></i>
            <span>Về phẩm chất & Ý thức</span>
          </div>
          <ul class="text-xs text-slate-700 space-y-1.5 list-disc list-inside leading-relaxed">
            <li>Ý thức giữ gìn vệ sinh nơi làm việc với máy tính gọn gàng, khô ráo, sạch sẽ.</li>
            <li>Cẩn thận, kỷ luật và tuân thủ nghiêm ngặt các quy tắc an toàn về điện.</li>
            <li>Tự giác bảo quản tài sản chung trong phòng thực hành máy tính của trường.</li>
            <li>Chủ động tìm hiểu các công nghệ số mới áp dụng trong học tập và đời sống.</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- MỤC 2: KHỞI ĐỘNG TƯƠNG TÁC -->
    <section class="space-y-4">
      <div class="flex items-center gap-2.5 text-emerald-900 border-b border-emerald-200 pb-2">
        <span class="w-7 h-7 rounded-lg bg-emerald-600 text-white flex items-center justify-center font-extrabold text-sm shadow">2</span>
        <h2 class="text-lg md:text-xl font-bold">Khởi động: Một buổi học trực tuyến qua video</h2>
      </div>

      <div class="bg-white border border-slate-200 rounded-2xl p-5 shadow-sm space-y-4">
        <div class="flex items-start gap-3">
          <div class="w-10 h-10 rounded-xl bg-amber-100 text-amber-700 flex items-center justify-center flex-shrink-0 text-xl font-bold">
            💡
          </div>
          <div class="space-y-1">
            <h3 class="text-sm font-bold text-slate-900">Tình huống thực tế cuộc gọi video</h3>
            <p class="text-xs text-slate-600 leading-relaxed">
              Bạn An và bạn Bình đang học nhóm trực tuyến qua máy tính. An nhìn thấy hình ảnh bạn Bình trên màn hình, 
              nghe thấy tiếng Bình nói qua tai nghe, đồng thời nói vào micro và truyền hình ảnh của mình sang máy bạn Bình qua camera.
            </p>
          </div>
        </div>

        <!-- Câu hỏi trắc nghiệm khởi động nhanh -->
        <div class="bg-slate-50 border border-slate-200 rounded-xl p-4 space-y-3">
          <p class="text-xs font-bold text-slate-800">
            ❓ Câu hỏi: Những bộ phận nào trên máy tính đóng vai trò tiếp nhận dữ liệu từ con người và xuất dữ liệu ra ngoài cho con người nghe/nhìn?
          </p>
          <div class="grid sm:grid-cols-2 gap-2 text-xs">
            <button onclick="checkWarmupAnswer(this, false)" class="warmup-btn text-left p-2.5 bg-white border border-slate-200 rounded-lg hover:border-slate-300 transition">
              A. Toàn bộ hình ảnh và âm thanh do thanh RAM tự động phát ra.
            </button>
            <button onclick="checkWarmupAnswer(this, true)" class="warmup-btn text-left p-2.5 bg-white border border-slate-200 rounded-lg hover:border-slate-300 transition font-medium">
              B. Camera & Micro (thu vào) cùng Màn hình & Loa/Tai nghe (phát ra ngoài).
            </button>
            <button onclick="checkWarmupAnswer(this, false)" class="warmup-btn text-left p-2.5 bg-white border border-slate-200 rounded-lg hover:border-slate-300 transition">
              C. Chỉ có ổ đĩa cứng bên trong thực hiện mà không cần thiết bị ngoại vi nào.
            </button>
            <button onclick="checkWarmupAnswer(this, false)" class="warmup-btn text-left p-2.5 bg-white border border-slate-200 rounded-lg hover:border-slate-300 transition">
              D. Do máy in và máy quét đảm nhận toàn bộ quá trình đàm thoại.
            </button>
          </div>
          <div id="warmupFeedback" class="hidden text-xs p-3 rounded-lg"></div>
        </div>
      </div>
    </section>

    <!-- MỤC 3: KHÁM PHÁ KIẾN THỨC CỐT LÕI -->
    <section class="space-y-4">
      <div class="flex items-center gap-2.5 text-emerald-900 border-b border-emerald-200 pb-2">
        <span class="w-7 h-7 rounded-lg bg-emerald-600 text-white flex items-center justify-center font-extrabold text-sm shadow">3</span>
        <h2 class="text-lg md:text-xl font-bold">Khám phá kiến thức: Thiết bị vào – ra & An toàn thiết bị</h2>
      </div>

      <!-- Tab Buttons -->
      <div class="flex flex-wrap gap-2 border-b border-slate-200 pb-2">
        <button onclick="switchLessonTab('tab-input', this)" class="lesson-tab tab-active px-3 py-1.5 rounded-lg text-xs font-bold transition">
          1. Thiết bị vào (Input)
        </button>
        <button onclick="switchLessonTab('tab-output', this)" class="lesson-tab bg-slate-100 text-slate-700 px-3 py-1.5 rounded-lg text-xs font-bold hover:bg-slate-200 transition">
          2. Thiết bị ra (Output)
        </button>
        <button onclick="switchLessonTab('tab-smart', this)" class="lesson-tab bg-slate-100 text-slate-700 px-3 py-1.5 rounded-lg text-xs font-bold hover:bg-slate-200 transition">
          3. Thiết bị đa năng & Thông minh
        </button>
        <button onclick="switchLessonTab('tab-safety', this)" class="lesson-tab bg-slate-100 text-slate-700 px-3 py-1.5 rounded-lg text-xs font-bold hover:bg-slate-200 transition">
          4. Cổng kết nối & An toàn thiết bị
        </button>
      </div>

      <!-- Tab 1: Thiết bị vào -->
      <div id="tab-input" class="tab-panel space-y-4">
        <div class="bg-white border border-slate-200 rounded-2xl p-5 shadow-sm space-y-3">
          <div class="flex items-center gap-2 text-emerald-800 font-bold text-sm">
            <i class="ph-bold ph-sign-in text-lg"></i>
            <span>Định nghĩa và Chức năng của Thiết bị vào (Input Devices)</span>
          </div>
          <p class="text-xs text-slate-700 leading-relaxed">
            <strong>Thiết bị vào</strong> được dùng để nhập thông tin từ môi trường thực tế bên ngoài vào máy tính. 
            Nó có nhiệm vụ thu nhận các dữ liệu (chữ viết, số, hình ảnh, âm thanh, cử chỉ, chuyển động) và 
            <strong>mã hóa chúng thành các dãy bit nhị phân (0 và 1)</strong> để bộ xử lý trung tâm (CPU) của máy tính có thể hiểu và xử lý được.
          </p>

          <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-3 pt-2">
            <div class="p-3 bg-slate-50 border border-slate-200 rounded-xl space-y-1">
              <div class="flex items-center gap-2 font-bold text-xs text-slate-900">
                <i class="ph-bold ph-keyboard text-emerald-600 text-base"></i> Bàn phím (Keyboard)
              </div>
              <p class="text-[11px] text-slate-600">Thiết bị nhập phổ biến nhất để gõ văn bản, nhập số liệu và các phím tắt điều khiển hệ thống.</p>
            </div>
            <div class="p-3 bg-slate-50 border border-slate-200 rounded-xl space-y-1">
              <div class="flex items-center gap-2 font-bold text-xs text-slate-900">
                <i class="ph-bold ph-mouse text-emerald-600 text-base"></i> Chuột & Touchpad
              </div>
              <p class="text-[11px] text-slate-600">Điều khiển con trỏ, nhấp chọn đối tượng, kéo thả trên giao diện đồ họa người dùng.</p>
            </div>
            <div class="p-3 bg-slate-50 border border-slate-200 rounded-xl space-y-1">
              <div class="flex items-center gap-2 font-bold text-xs text-slate-900">
                <i class="ph-bold ph-microphone text-emerald-600 text-base"></i> Micro thu âm
              </div>
              <p class="text-[11px] text-slate-600">Thu nhận sóng âm thanh giọng nói, tiếng động môi trường và số hóa thành tín hiệu âm thanh.</p>
            </div>
            <div class="p-3 bg-slate-50 border border-slate-200 rounded-xl space-y-1">
              <div class="flex items-center gap-2 font-bold text-xs text-slate-900">
                <i class="ph-bold ph-scan text-emerald-600 text-base"></i> Máy quét (Scanner)
              </div>
              <p class="text-[11px] text-slate-600">Chiếu cảm biến quang học quét bề mặt tài liệu giấy, tranh ảnh để chuyển thành tệp ảnh kỹ thuật số.</p>
            </div>
            <div class="p-3 bg-slate-50 border border-slate-200 rounded-xl space-y-1">
              <div class="flex items-center gap-2 font-bold text-xs text-slate-900">
                <i class="ph-bold ph-camera text-emerald-600 text-base"></i> Webcam / Camera
              </div>
              <p class="text-[11px] text-slate-600">Thu nhận hình ảnh và luồng video trực tiếp của người dùng truyền vào máy tính khi gọi video.</p>
            </div>
            <div class="p-3 bg-slate-50 border border-slate-200 rounded-xl space-y-1">
              <div class="flex items-center gap-2 font-bold text-xs text-slate-900">
                <i class="ph-bold ph-game-controller text-emerald-600 text-base"></i> Tay cầm game (Gamepad)
              </div>
              <p class="text-[11px] text-slate-600">Truyền lệnh điều khiển hướng di chuyển và nút hành động trong các trò chơi điện tử.</p>
            </div>
          </div>
        </div>
      </div>

      <!-- Tab 2: Thiết bị ra -->
      <div id="tab-output" class="tab-panel hidden space-y-4">
        <div class="bg-white border border-slate-200 rounded-2xl p-5 shadow-sm space-y-3">
          <div class="flex items-center gap-2 text-blue-800 font-bold text-sm">
            <i class="ph-bold ph-sign-out text-lg"></i>
            <span>Định nghĩa và Chức năng của Thiết bị ra (Output Devices)</span>
          </div>
          <p class="text-xs text-slate-700 leading-relaxed">
            <strong>Thiết bị ra</strong> có chức năng tiếp nhận dữ liệu số từ máy tính và giải mã, 
            <strong>chuyển đổi thành dạng thông tin mà con người có thể nhận biết và hiểu được</strong> như hình ảnh, văn bản in trên giấy, âm thanh tiếng nói hay vật thể không gian.
          </p>

          <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-3 pt-2">
            <div class="p-3 bg-slate-50 border border-slate-200 rounded-xl space-y-1">
              <div class="flex items-center gap-2 font-bold text-xs text-slate-900">
                <i class="ph-bold ph-monitor text-blue-600 text-base"></i> Màn hình (Monitor)
              </div>
              <p class="text-[11px] text-slate-600">Thiết bị xuất quan trọng nhất, hiển thị giao diện phần mềm, hình ảnh, video và văn bản.</p>
            </div>
            <div class="p-3 bg-slate-50 border border-slate-200 rounded-xl space-y-1">
              <div class="flex items-center gap-2 font-bold text-xs text-slate-900">
                <i class="ph-bold ph-printer text-blue-600 text-base"></i> Máy in (Printer)
              </div>
              <p class="text-[11px] text-slate-600">Xuất thông tin chữ viết, đồ họa từ tệp trong máy tính in ra bề mặt giấy hoặc vật liệu phẳng.</p>
            </div>
            <div class="p-3 bg-slate-50 border border-slate-200 rounded-xl space-y-1">
              <div class="flex items-center gap-2 font-bold text-xs text-slate-900">
                <i class="ph-bold ph-speaker-high text-blue-600 text-base"></i> Loa & Tai nghe
              </div>
              <p class="text-[11px] text-slate-600">Tiếp nhận tín hiệu âm thanh số từ Sound Card và làm màng loa rung phát ra sóng âm thanh.</p>
            </div>
            <div class="p-3 bg-slate-50 border border-slate-200 rounded-xl space-y-1">
              <div class="flex items-center gap-2 font-bold text-xs text-slate-900">
                <i class="ph-bold ph-projector-screen text-blue-600 text-base"></i> Máy chiếu (Projector)
              </div>
              <p class="text-[11px] text-slate-600">Phóng đại hình ảnh từ máy tính chiếu lên màn phông lớn trong lớp học, hội nghị, rạp phim.</p>
            </div>
            <div class="p-3 bg-slate-50 border border-slate-200 rounded-xl space-y-1">
              <div class="flex items-center gap-2 font-bold text-xs text-slate-900">
                <i class="ph-bold ph-cube text-blue-600 text-base"></i> Máy in 3D
              </div>
              <p class="text-[11px] text-slate-600">Đùn đắp vật liệu nhựa/kim loại từng lớp theo mô hình 3D trong máy tính tạo ra vật thể thực tế.</p>
            </div>
            <div class="p-3 bg-slate-50 border border-slate-200 rounded-xl space-y-1">
              <div class="flex items-center gap-2 font-bold text-xs text-slate-900">
                <i class="ph-bold ph-eyeglasses text-blue-600 text-base"></i> Kính thực tế ảo (VR)
              </div>
              <p class="text-[11px] text-slate-600">Hai màn hình quang học mini áp sát mắt tái tạo không gian giả lập 360 độ tương tác.</p>
            </div>
          </div>
        </div>
      </div>

      <!-- Tab 3: Thiết bị đa năng & Thông minh -->
      <div id="tab-smart" class="tab-panel hidden space-y-4">
        <div class="bg-white border border-slate-200 rounded-2xl p-5 shadow-sm space-y-4">
          <div class="flex items-center gap-2 text-amber-800 font-bold text-sm">
            <i class="ph-bold ph-cpu text-lg"></i>
            <span>Thiết bị đa năng (Vừa vào vừa ra) & Thiết bị thông minh tích hợp</span>
          </div>

          <div class="grid md:grid-cols-2 gap-4">
            <div class="bg-emerald-50/50 border border-emerald-200 rounded-xl p-4 space-y-2">
              <h4 class="text-xs font-bold text-emerald-900 flex items-center gap-1.5">
                <i class="ph-bold ph-arrows-clockwise text-emerald-600"></i> Màn hình cảm ứng (Touchscreen)
              </h4>
              <p class="text-xs text-slate-700 leading-relaxed">
                Đóng vai trò <strong>thiết bị ra</strong> khi hiển thị hình ảnh giao diện sắc nét; 
                đồng thời là <strong>thiết bị vào</strong> khi tiếp nhận thao tác chạm vuốt của ngón tay, bút cảm ứng hoặc gõ bàn phím ảo. 
                Xuất hiện phổ biến trên smartphone, máy tính bảng, cây ATM, máy bán hàng POS.
              </p>
            </div>

            <div class="bg-blue-50/50 border border-blue-200 rounded-xl p-4 space-y-2">
              <h4 class="text-xs font-bold text-blue-900 flex items-center gap-1.5">
                <i class="ph-bold ph-headphones text-blue-600"></i> Tai nghe có gắn Micro (Headset)
              </h4>
              <p class="text-xs text-slate-700 leading-relaxed">
                Tích hợp cả 2 bộ phận trong một thiết bị đeo đầu: 
                Củ tai nghe đóng vai trò <strong>thiết bị ra</strong> (phát âm thanh đàm thoại vào tai), 
                còn cần micro đóng vai trò <strong>thiết bị vào</strong> (thu giọng nói người dùng).
              </p>
            </div>

            <div class="bg-amber-50/50 border border-amber-200 rounded-xl p-4 space-y-2">
              <h4 class="text-xs font-bold text-amber-900 flex items-center gap-1.5">
                <i class="ph-bold ph-speaker-simple-high text-amber-600"></i> Loa thông minh (Smart Speaker)
              </h4>
              <p class="text-xs text-slate-700 leading-relaxed">
                Không chỉ phát âm thanh (thiết bị ra) mà còn tích hợp cụm micro siêu nhạy (thiết bị vào) và chip kết nối Wi-Fi. 
                Nó luôn ở trạng thái lắng nghe từ khóa kích hoạt (Wake-word) để trò chuyện với trợ lý ảo (Siri, Google Assistant, Maika).
              </p>
            </div>

            <div class="bg-purple-50/50 border border-purple-200 rounded-xl p-4 space-y-2">
              <h4 class="text-xs font-bold text-purple-900 flex items-center gap-1.5">
                <i class="ph-bold ph-camera-rotate text-purple-600"></i> Máy ảnh số & Kính thông minh
              </h4>
              <p class="text-xs text-slate-700 leading-relaxed">
                Máy ảnh số vừa có cảm biến thu ảnh (vào), màn hình LCD xem lại (ra) và chip xử lý độc lập. 
                Kính thông minh (Smart glasses) tích hợp micro/camera (vào) cùng lăng kính chiếu HUD trước mắt và loa truyền xương (ra).
              </p>
            </div>
          </div>

          <div class="p-3 bg-red-50 border border-red-200 rounded-xl text-xs text-red-900 flex items-start gap-2">
            <i class="ph-fill ph-warning-circle text-red-600 text-base flex-shrink-0 mt-0.5"></i>
            <div>
              <strong>Lưu ý học sinh thường nhầm lẫn:</strong> Ổ đĩa cứng (HDD/SSD), thẻ nhớ SD và USB flash drive là 
              <strong>THIẾT BỊ LƯU TRỮ (Storage Devices)</strong>, không phải là thiết bị vào/ra, vì chúng không làm nhiệm vụ 
              mã hóa/giải mã thông tin giao tiếp trực tiếp giữa con người và máy tính!
            </div>
          </div>
        </div>
      </div>

      <!-- Tab 4: An toàn thiết bị & Cổng kết nối -->
      <div id="tab-safety" class="tab-panel hidden space-y-4">
        <div class="bg-white border border-slate-200 rounded-2xl p-5 shadow-sm space-y-4">
          <div class="flex items-center gap-2 text-slate-900 font-bold text-sm">
            <i class="ph-bold ph-shield-check text-emerald-600 text-lg"></i>
            <span>Hệ thống Cổng kết nối Phía sau Thân máy (Hình 1.5 SGK) & Quy tắc an toàn</span>
          </div>

          <div class="overflow-x-auto">
            <table class="w-full text-left text-xs border border-slate-200 rounded-xl overflow-hidden">
              <thead class="bg-slate-100 text-slate-800 font-bold uppercase text-[11px]">
                <tr>
                  <th class="p-2.5 border-b border-slate-200">Ký hiệu cổng</th>
                  <th class="p-2.5 border-b border-slate-200">Tên cổng chuẩn</th>
                  <th class="p-2.5 border-b border-slate-200">Thiết bị cắm tương ứng</th>
                  <th class="p-2.5 border-b border-slate-200">Quy tắc cắm an toàn & Nhận diện</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100 text-slate-700">
                <tr class="hover:bg-slate-50">
                  <td class="p-2.5 font-bold text-emerald-700">Cổng 1, 2, 4, 5</td>
                  <td class="p-2.5 font-semibold">Cụm Jack Audio 3.5mm</td>
                  <td class="p-2.5">Tai nghe (e), Loa ngoài, Micro thoại</td>
                  <td class="p-2.5">Cổng Xanh lá (4) cắm tai nghe/loa; Cổng Hồng (5) cắm micro; Cắm nhầm cổng sẽ không có tiếng.</td>
                </tr>
                <tr class="hover:bg-slate-50">
                  <td class="p-2.5 font-bold text-emerald-700">Cổng 3</td>
                  <td class="p-2.5 font-semibold">Cổng màn hình VGA (15 chân)</td>
                  <td class="p-2.5">Dây nối màn hình máy tính (d)</td>
                  <td class="p-2.5">Đầu cắm hình thang màu xanh dương có 15 chân kim nhọn; cắm đúng chiều và siết nhẹ 2 vít vặn.</td>
                </tr>
                <tr class="hover:bg-slate-50">
                  <td class="p-2.5 font-bold text-emerald-700">Cổng 6</td>
                  <td class="p-2.5 font-semibold">Cổng mạng LAN (RJ45)</td>
                  <td class="p-2.5">Dây cáp mạng Internet (b)</td>
                  <td class="p-2.5">Đầu cáp mạng có lẫy nhựa đàn hồi; cắm vào nghe tiếng 'tách' là khớp; có đèn LED báo tín hiệu.</td>
                </tr>
                <tr class="hover:bg-slate-50">
                  <td class="p-2.5 font-bold text-emerald-700">Cổng 7</td>
                  <td class="p-2.5 font-semibold">Cổng USB (Universal Serial Bus)</td>
                  <td class="p-2.5">Bàn phím (a), Chuột (c), USB, Máy in</td>
                  <td class="p-2.5">Cổng chữ nhật dẹt phổ biến nhất; chỉ cắm được 1 chiều, nếu thấy cấn kẹt tuyệt đối không ép mạnh.</td>
                </tr>
                <tr class="hover:bg-slate-50">
                  <td class="p-2.5 font-bold text-emerald-700">Cổng 8</td>
                  <td class="p-2.5 font-semibold">Cổng cấp nguồn điện 220V</td>
                  <td class="p-2.5">Dây nguồn máy tính (f)</td>
                  <td class="p-2.5 font-bold text-amber-700">CẮM CUỐI CÙNG sau khi đã kết nối đầy đủ tất cả thiết bị ngoại vi vào thân máy!</td>
                </tr>
              </tbody>
            </table>
          </div>

          <!-- Bảng nên và không nên làm -->
          <div class="grid md:grid-cols-2 gap-3 pt-2">
            <div class="bg-emerald-50/70 border border-emerald-200 rounded-xl p-3.5 space-y-1.5">
              <div class="text-xs font-bold text-emerald-900 flex items-center gap-1.5">
                <i class="ph-bold ph-check-circle text-emerald-600"></i> VIỆC NÊN LÀM (Bảng 1.1 SGK)
              </div>
              <ul class="text-[11px] text-slate-700 space-y-1 list-disc list-inside">
                <li>Đọc kĩ hướng dẫn của nhà sản xuất trước khi kết nối thiết bị.</li>
                <li>Giữ bàn tay khô ráo, sạch sẽ khi sử dụng máy tính.</li>
                <li>Gõ phím dứt khoát nhưng nhẹ nhàng; di chuột trên lót phẳng.</li>
                <li>Sử dụng đúng nút lệnh Start -> Shut down để tắt máy.</li>
                <li>Rút điện nguồn trước khi lau dọn, vệ sinh máy tính.</li>
                <li>Đóng tài liệu và chọn 'Safely Remove' trước khi rút USB.</li>
              </ul>
            </div>

            <div class="bg-red-50/70 border border-red-200 rounded-xl p-3.5 space-y-1.5">
              <div class="text-xs font-bold text-red-900 flex items-center gap-1.5">
                <i class="ph-bold ph-x-circle text-red-600"></i> VIỆC KHÔNG NÊN LÀM (Bảng 1.1 SGK)
              </div>
              <ul class="text-[11px] text-slate-700 space-y-1 list-disc list-inside">
                <li>Thao tác tuỳ tiện, không theo hướng dẫn kỹ thuật.</li>
                <li>Để đồ ăn, cốc nước gần bàn phím, chuột, màn hình.</li>
                <li>Tác động lên màn hình bằng các vật cứng, sắc nhọn.</li>
                <li>Tắt máy tính bằng cách giật phích cắm điện đột ngột.</li>
                <li>Chạm tay vào phần kim loại hở của máy khi đang cắm điện.</li>
                <li>Nối máy tính với máy in khi một trong hai máy đang bật nguồn.</li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- MỤC 4: PHÒNG THÍ NGHIỆM TƯƠNG TÁC (VIRTUAL LAB: PC BACK PORTS SIMULATOR) -->
    <section class="space-y-4">
      <div class="flex items-center gap-2.5 text-emerald-900 border-b border-emerald-200 pb-2">
        <span class="w-7 h-7 rounded-lg bg-emerald-600 text-white flex items-center justify-center font-extrabold text-sm shadow">4</span>
        <h2 class="text-lg md:text-xl font-bold">Phòng thực hành ảo: Mô phỏng cắm dây cổng kết nối PC Case</h2>
      </div>

      <div class="bg-white border border-slate-200 rounded-2xl p-5 shadow-sm space-y-5">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
          <p class="text-xs text-slate-600">
            👉 <strong>Hướng dẫn thực hành:</strong> Click chọn một đầu dây thiết bị ở cột trái, sau đó click vào đúng cổng tương ứng ở mặt sau thùng máy bên phải.
          </p>
          <button onclick="resetLabSimulator()" class="inline-flex items-center gap-1 text-xs font-bold text-slate-600 hover:text-emerald-700 bg-slate-100 hover:bg-slate-200 px-3 py-1.5 rounded-lg transition">
            <i class="ph-bold ph-arrows-clockwise"></i> Làm lại từ đầu
          </button>
        </div>

        <div class="grid md:grid-cols-12 gap-5 items-start">
          <!-- Cột Trái: Danh sách đầu dây cần cắm -->
          <div class="md:col-span-5 space-y-2">
            <h4 class="text-xs font-bold text-slate-800 uppercase tracking-wider mb-2 flex items-center gap-1">
              <i class="ph-bold ph-plugs"></i> Các đầu nối thiết bị:
            </h4>

            <div onclick="selectWire('mouse_kb', this)" id="wire-mouse_kb" class="wire-item bg-slate-50 border border-slate-200 rounded-xl p-2.5 flex items-center justify-between">
              <div class="flex items-center gap-2 text-xs font-semibold text-slate-800">
                <span class="w-6 h-6 rounded-md bg-emerald-100 text-emerald-800 flex items-center justify-center text-xs font-bold">a/c</span>
                <span>Bàn phím & Chuột (Đầu USB)</span>
              </div>
              <span id="status-mouse_kb" class="text-[10px] text-slate-400 font-bold">Chưa cắm</span>
            </div>

            <div onclick="selectWire('screen_vga', this)" id="wire-screen_vga" class="wire-item bg-slate-50 border border-slate-200 rounded-xl p-2.5 flex items-center justify-between">
              <div class="flex items-center gap-2 text-xs font-semibold text-slate-800">
                <span class="w-6 h-6 rounded-md bg-blue-100 text-blue-800 flex items-center justify-center text-xs font-bold">d</span>
                <span>Dây màn hình (Đầu cắm VGA xanh)</span>
              </div>
              <span id="status-screen_vga" class="text-[10px] text-slate-400 font-bold">Chưa cắm</span>
            </div>

            <div onclick="selectWire('lan_cable', this)" id="wire-lan_cable" class="wire-item bg-slate-50 border border-slate-200 rounded-xl p-2.5 flex items-center justify-between">
              <div class="flex items-center gap-2 text-xs font-semibold text-slate-800">
                <span class="w-6 h-6 rounded-md bg-cyan-100 text-cyan-800 flex items-center justify-center text-xs font-bold">b</span>
                <span>Dây cáp mạng Internet (Đầu RJ45)</span>
              </div>
              <span id="status-lan_cable" class="text-[10px] text-slate-400 font-bold">Chưa cắm</span>
            </div>

            <div onclick="selectWire('audio_headphone', this)" id="wire-audio_headphone" class="wire-item bg-slate-50 border border-slate-200 rounded-xl p-2.5 flex items-center justify-between">
              <div class="flex items-center gap-2 text-xs font-semibold text-slate-800">
                <span class="w-6 h-6 rounded-md bg-green-100 text-green-800 flex items-center justify-center text-xs font-bold">e</span>
                <span>Tai nghe / Loa (Jack 3.5mm xanh lá)</span>
              </div>
              <span id="status-audio_headphone" class="text-[10px] text-slate-400 font-bold">Chưa cắm</span>
            </div>

            <div onclick="selectWire('audio_mic', this)" id="wire-audio_mic" class="wire-item bg-slate-50 border border-slate-200 rounded-xl p-2.5 flex items-center justify-between">
              <div class="flex items-center gap-2 text-xs font-semibold text-slate-800">
                <span class="w-6 h-6 rounded-md bg-pink-100 text-pink-800 flex items-center justify-center text-xs font-bold">mic</span>
                <span>Micro thoại (Jack 3.5mm màu hồng)</span>
              </div>
              <span id="status-audio_mic" class="text-[10px] text-slate-400 font-bold">Chưa cắm</span>
            </div>

            <div onclick="selectWire('power_cord', this)" id="wire-power_cord" class="wire-item bg-slate-50 border border-slate-200 rounded-xl p-2.5 flex items-center justify-between">
              <div class="flex items-center gap-2 text-xs font-semibold text-slate-800">
                <span class="w-6 h-6 rounded-md bg-amber-100 text-amber-800 flex items-center justify-center text-xs font-bold">f</span>
                <span>Dây nguồn điện 220V (3 chân IEC)</span>
              </div>
              <span id="status-power_cord" class="text-[10px] text-slate-400 font-bold">Chưa cắm</span>
            </div>
          </div>

          <!-- Cột Phải: Mặt sau Case máy tính (Interactive Slots) -->
          <div class="md:col-span-7 bg-slate-900 border-4 border-slate-800 rounded-2xl p-4 text-white space-y-3">
            <div class="flex items-center justify-between border-b border-slate-800 pb-2">
              <div class="flex items-center gap-2">
                <span class="w-3 h-3 rounded-full bg-red-500 inline-block"></span>
                <span class="w-3 h-3 rounded-full bg-yellow-500 inline-block"></span>
                <span class="w-3 h-3 rounded-full bg-green-500 inline-block"></span>
                <span class="text-xs font-mono text-slate-400 ml-2">PC BACK PANEL (MẶT SAU THÂN MÁY)</span>
              </div>
              <span id="labScoreBadge" class="text-xs font-bold bg-emerald-500/20 text-emerald-400 px-2 py-0.5 rounded border border-emerald-500/30">
                Đã cắm: 0/6
              </span>
            </div>

            <!-- Các cổng trên thân máy -->
            <div class="grid grid-cols-2 gap-3 py-2 text-xs">
              <!-- Cổng Audio Out -->
              <div onclick="plugIntoSlot('audio_headphone', this)" id="slot-audio_headphone" class="port-slot bg-slate-800/80 border border-slate-700 hover:border-emerald-400 p-3 rounded-xl cursor-pointer space-y-1">
                <div class="flex items-center justify-between">
                  <span class="font-bold text-green-400 flex items-center gap-1.5">
                    <span class="w-3 h-3 rounded-full bg-green-500 inline-block"></span> Cổng 4: Line Out (Xanh lá)
                  </span>
                  <span class="text-[10px] text-slate-400" id="slot-tag-audio_headphone">Trống</span>
                </div>
                <p class="text-[11px] text-slate-400">Xuất âm thanh ra tai nghe / loa ngoài</p>
              </div>

              <!-- Cổng Audio In / Mic -->
              <div onclick="plugIntoSlot('audio_mic', this)" id="slot-audio_mic" class="port-slot bg-slate-800/80 border border-slate-700 hover:border-emerald-400 p-3 rounded-xl cursor-pointer space-y-1">
                <div class="flex items-center justify-between">
                  <span class="font-bold text-pink-400 flex items-center gap-1.5">
                    <span class="w-3 h-3 rounded-full bg-pink-500 inline-block"></span> Cổng 5: Mic In (Hồng)
                  </span>
                  <span class="text-[10px] text-slate-400" id="slot-tag-audio_mic">Trống</span>
                </div>
                <p class="text-[11px] text-slate-400">Nhập âm thanh từ micro đàm thoại</p>
              </div>

              <!-- Cổng VGA -->
              <div onclick="plugIntoSlot('screen_vga', this)" id="slot-screen_vga" class="port-slot bg-slate-800/80 border border-slate-700 hover:border-emerald-400 p-3 rounded-xl cursor-pointer space-y-1">
                <div class="flex items-center justify-between">
                  <span class="font-bold text-blue-400 flex items-center gap-1.5">
                    <i class="ph-bold ph-monitor"></i> Cổng 3: VGA (15 chân)
                  </span>
                  <span class="text-[10px] text-slate-400" id="slot-tag-screen_vga">Trống</span>
                </div>
                <p class="text-[11px] text-slate-400">Xuất tín hiệu hình ảnh lên màn hình máy tính</p>
              </div>

              <!-- Cổng LAN -->
              <div onclick="plugIntoSlot('lan_cable', this)" id="slot-lan_cable" class="port-slot bg-slate-800/80 border border-slate-700 hover:border-emerald-400 p-3 rounded-xl cursor-pointer space-y-1">
                <div class="flex items-center justify-between">
                  <span class="font-bold text-cyan-400 flex items-center gap-1.5">
                    <i class="ph-bold ph-globe"></i> Cổng 6: Mạng LAN (RJ45)
                  </span>
                  <span class="text-[10px] text-slate-400" id="slot-tag-lan_cable">Trống</span>
                </div>
                <p class="text-[11px] text-slate-400">Kết nối mạng Internet dây nội bộ</p>
              </div>

              <!-- Cổng USB -->
              <div onclick="plugIntoSlot('mouse_kb', this)" id="slot-mouse_kb" class="port-slot bg-slate-800/80 border border-slate-700 hover:border-emerald-400 p-3 rounded-xl cursor-pointer space-y-1">
                <div class="flex items-center justify-between">
                  <span class="font-bold text-emerald-400 flex items-center gap-1.5">
                    <i class="ph-bold ph-usb"></i> Cổng 7: USB Đa năng
                  </span>
                  <span class="text-[10px] text-slate-400" id="slot-tag-mouse_kb">Trống</span>
                </div>
                <p class="text-[11px] text-slate-400">Cổng cắm bàn phím, chuột quang, USB lưu trữ</p>
              </div>

              <!-- Cổng Nguồn -->
              <div onclick="plugIntoSlot('power_cord', this)" id="slot-power_cord" class="port-slot bg-slate-800/80 border border-slate-700 hover:border-emerald-400 p-3 rounded-xl cursor-pointer space-y-1">
                <div class="flex items-center justify-between">
                  <span class="font-bold text-amber-400 flex items-center gap-1.5">
                    <i class="ph-bold ph-lightning"></i> Cổng 8: Cấp nguồn 220V
                  </span>
                  <span class="text-[10px] text-slate-400" id="slot-tag-power_cord">Trống</span>
                </div>
                <p class="text-[11px] text-slate-400">Cung cấp điện lưới xoay chiều cho bộ nguồn PC</p>
              </div>
            </div>

            <!-- Nút kiểm tra an toàn cấp nguồn -->
            <div class="pt-2 border-t border-slate-800 flex items-center justify-between">
              <span id="powerCheckMsg" class="text-xs text-slate-400">Hãy cắm đủ các dây trước khi cấp nguồn!</span>
              <button onclick="checkPowerSafetyRule()" class="px-3 py-1.5 bg-amber-500 hover:bg-amber-600 text-slate-950 font-bold rounded-lg text-xs transition shadow">
                ⚡ Kiểm tra quy tắc an toàn cấp điện
              </button>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- MỤC 5: BÀI TẬP PHÂN LOẠI THIẾT BỊ TƯƠNG TÁC (DEVICE CLASSIFIER) -->
    <section class="space-y-4">
      <div class="flex items-center gap-2.5 text-emerald-900 border-b border-emerald-200 pb-2">
        <span class="w-7 h-7 rounded-lg bg-emerald-600 text-white flex items-center justify-center font-extrabold text-sm shadow">5</span>
        <h2 class="text-lg md:text-xl font-bold">Thử tài phân loại: Xếp thiết bị vào 4 nhóm chuẩn</h2>
      </div>

      <div class="bg-white border border-slate-200 rounded-2xl p-5 shadow-sm space-y-4">
        <p class="text-xs text-slate-600">
          👉 <strong>Cách chơi:</strong> Nhấp vào một thiết bị ở danh sách hàng chờ, sau đó nhấp vào 1 trong 4 hộp phân loại bên dưới.
        </p>

        <!-- Hàng chờ thiết bị -->
        <div class="p-3 bg-slate-50 border border-slate-200 rounded-xl space-y-2">
          <span class="text-xs font-bold text-slate-700">Danh sách thiết bị chờ phân loại:</span>
          <div id="devicePool" class="flex flex-wrap gap-2 pt-1">
            <!-- Render by JS -->
          </div>
        </div>

        <!-- 4 Nhóm phân loại -->
        <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-3">
          <!-- Nhóm 1: Vào -->
          <div onclick="dropDeviceIntoCategory('input')" class="bg-emerald-50/70 border-2 border-dashed border-emerald-300 hover:border-emerald-500 p-3 rounded-xl cursor-pointer min-h-[140px] space-y-2 transition">
            <div class="text-xs font-bold text-emerald-900 flex items-center justify-between">
              <span>📥 THIẾT BỊ VÀO</span>
              <span id="count-input" class="text-[10px] bg-emerald-200 px-1.5 py-0.5 rounded-full">0</span>
            </div>
            <div id="box-input" class="space-y-1.5 flex flex-wrap gap-1"></div>
          </div>

          <!-- Nhóm 2: Ra -->
          <div onclick="dropDeviceIntoCategory('output')" class="bg-blue-50/70 border-2 border-dashed border-blue-300 hover:border-blue-500 p-3 rounded-xl cursor-pointer min-h-[140px] space-y-2 transition">
            <div class="text-xs font-bold text-blue-900 flex items-center justify-between">
              <span>📤 THIẾT BỊ RA</span>
              <span id="count-output" class="text-[10px] bg-blue-200 px-1.5 py-0.5 rounded-full">0</span>
            </div>
            <div id="box-output" class="space-y-1.5 flex flex-wrap gap-1"></div>
          </div>

          <!-- Nhóm 3: Vừa vào vừa ra -->
          <div onclick="dropDeviceIntoCategory('both')" class="bg-amber-50/70 border-2 border-dashed border-amber-300 hover:border-amber-500 p-3 rounded-xl cursor-pointer min-h-[140px] space-y-2 transition">
            <div class="text-xs font-bold text-amber-900 flex items-center justify-between">
              <span>🔄 VỪA VÀO VỪA RA</span>
              <span id="count-both" class="text-[10px] bg-amber-200 px-1.5 py-0.5 rounded-full">0</span>
            </div>
            <div id="box-both" class="space-y-1.5 flex flex-wrap gap-1"></div>
          </div>

          <!-- Nhóm 4: Lưu trữ (Không phải vào/ra) -->
          <div onclick="dropDeviceIntoCategory('storage')" class="bg-purple-50/70 border-2 border-dashed border-purple-300 hover:border-purple-500 p-3 rounded-xl cursor-pointer min-h-[140px] space-y-2 transition">
            <div class="text-xs font-bold text-purple-900 flex items-center justify-between">
              <span>💾 THIẾT BỊ LƯU TRỮ</span>
              <span id="count-storage" class="text-[10px] bg-purple-200 px-1.5 py-0.5 rounded-full">0</span>
            </div>
            <div id="box-storage" class="space-y-1.5 flex flex-wrap gap-1"></div>
          </div>
        </div>

        <div class="flex items-center justify-between pt-2">
          <button onclick="resetClassifier()" class="text-xs text-slate-500 hover:text-slate-800 font-semibold">
            ↺ Đặt lại phân loại
          </button>
          <button onclick="checkClassifierResults()" class="px-4 py-2 bg-emerald-600 hover:bg-emerald-700 text-white font-bold rounded-xl text-xs transition shadow">
            Kiểm tra kết quả phân loại
          </button>
        </div>
        <div id="classifierResultMsg" class="hidden text-xs p-3 rounded-xl"></div>
      </div>
    </section>

    <!-- MỤC 6: BÀI KIỂM TRA ĐÁNH GIÁ 3 ĐỊNH DẠNG GDPT 2018 -->
    <section class="space-y-4">
      <div class="flex items-center gap-2.5 text-emerald-900 border-b border-emerald-200 pb-2">
        <span class="w-7 h-7 rounded-lg bg-emerald-600 text-white flex items-center justify-center font-extrabold text-sm shadow">6</span>
        <h2 class="text-lg md:text-xl font-bold">Kiểm tra trắc nghiệm chuẩn 3 định dạng GDPT 2018</h2>
      </div>

      <div class="bg-white border border-slate-200 rounded-2xl p-5 shadow-sm space-y-6">
        <!-- PHẦN I: 4 LỰA CHỌN -->
        <div class="space-y-4">
          <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-emerald-800 bg-emerald-50 px-3 py-1.5 rounded-lg border border-emerald-200">
            <span>Phần I: Câu hỏi trắc nghiệm nhiều phương án lựa chọn (Thí sinh chọn 1 đáp án đúng duy nhất)</span>
          </div>

          <!-- Câu 1 -->
          <div class="p-4 border border-slate-200 rounded-xl space-y-3">
            <p class="text-xs font-bold text-slate-900">
              Câu 1: Thiết bị nào sau đây là thiết bị vào của máy tính?
            </p>
            <div class="grid sm:grid-cols-2 gap-2 text-xs">
              <label class="flex items-center gap-2 p-2 border border-slate-200 rounded-lg cursor-pointer hover:bg-slate-50">
                <input type="radio" name="q1" value="A" class="text-emerald-600"> A. Màn hình máy tính
              </label>
              <label class="flex items-center gap-2 p-2 border border-slate-200 rounded-lg cursor-pointer hover:bg-slate-50">
                <input type="radio" name="q1" value="B" class="text-emerald-600"> B. Máy quét ảnh (Scanner)
              </label>
              <label class="flex items-center gap-2 p-2 border border-slate-200 rounded-lg cursor-pointer hover:bg-slate-50">
                <input type="radio" name="q1" value="C" class="text-emerald-600"> C. Máy in văn bản
              </label>
              <label class="flex items-center gap-2 p-2 border border-slate-200 rounded-lg cursor-pointer hover:bg-slate-50">
                <input type="radio" name="q1" value="D" class="text-emerald-600"> D. Máy chiếu đa năng
              </label>
            </div>
          </div>

          <!-- Câu 2 -->
          <div class="p-4 border border-slate-200 rounded-xl space-y-3">
            <p class="text-xs font-bold text-slate-900">
              Câu 2: Thiết bị nào sau đây KHÔNG PHẢI là thiết bị vào hay thiết bị ra của máy tính?
            </p>
            <div class="grid sm:grid-cols-2 gap-2 text-xs">
              <label class="flex items-center gap-2 p-2 border border-slate-200 rounded-lg cursor-pointer hover:bg-slate-50">
                <input type="radio" name="q2" value="A" class="text-emerald-600"> A. Bàn phím máy tính
              </label>
              <label class="flex items-center gap-2 p-2 border border-slate-200 rounded-lg cursor-pointer hover:bg-slate-50">
                <input type="radio" name="q2" value="B" class="text-emerald-600"> B. Màn hình cảm ứng
              </label>
              <label class="flex items-center gap-2 p-2 border border-slate-200 rounded-lg cursor-pointer hover:bg-slate-50">
                <input type="radio" name="q2" value="C" class="text-emerald-600"> C. Ổ đĩa cứng (HDD / SSD)
              </label>
              <label class="flex items-center gap-2 p-2 border border-slate-200 rounded-lg cursor-pointer hover:bg-slate-50">
                <input type="radio" name="q2" value="D" class="text-emerald-600"> D. Loa nghe nhạc
              </label>
            </div>
          </div>

          <!-- Câu 3 -->
          <div class="p-4 border border-slate-200 rounded-xl space-y-3">
            <p class="text-xs font-bold text-slate-900">
              Câu 3: Theo nguyên tắc an toàn kết nối, việc cấp nguồn điện cho máy tính cần được thực hiện khi nào?
            </p>
            <div class="grid sm:grid-cols-2 gap-2 text-xs">
              <label class="flex items-center gap-2 p-2 border border-slate-200 rounded-lg cursor-pointer hover:bg-slate-50">
                <input type="radio" name="q3" value="A" class="text-emerald-600"> A. Trước khi kết nối các thiết bị ngoại vi khác.
              </label>
              <label class="flex items-center gap-2 p-2 border border-slate-200 rounded-lg cursor-pointer hover:bg-slate-50">
                <input type="radio" name="q3" value="B" class="text-emerald-600"> B. Sau khi các thiết bị ngoại vi đã được kết nối đầy đủ.
              </label>
              <label class="flex items-center gap-2 p-2 border border-slate-200 rounded-lg cursor-pointer hover:bg-slate-50">
                <input type="radio" name="q3" value="C" class="text-emerald-600"> C. Cùng lúc khi đang cắm dây màn hình và chuột.
              </label>
              <label class="flex items-center gap-2 p-2 border border-slate-200 rounded-lg cursor-pointer hover:bg-slate-50">
                <input type="radio" name="q3" value="D" class="text-emerald-600"> D. Thời điểm nào cũng được, không ảnh hưởng.
              </label>
            </div>
          </div>
        </div>

        <!-- PHẦN II: TRẮC NGHIỆM ĐÚNG / SAI -->
        <div class="space-y-4 pt-2">
          <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-blue-800 bg-blue-50 px-3 py-1.5 rounded-lg border border-blue-200">
            <span>Phần II: Câu trắc nghiệm Đúng / Sai (Mỗi ý chọn Đúng hoặc Sai)</span>
          </div>

          <div class="p-4 border border-slate-200 rounded-xl space-y-3 text-xs">
            <p class="font-bold text-slate-900">
              Câu 4: Xét các phát biểu sau đây về thiết bị vào – ra và quy tắc an toàn máy tính:
            </p>
            <div class="space-y-2">
              <div class="flex items-center justify-between p-2.5 bg-slate-50 rounded-lg">
                <span class="text-slate-800">a) Màn hình cảm ứng là thiết bị vừa có chức năng vào, vừa có chức năng ra.</span>
                <div class="flex items-center gap-3">
                  <label class="flex items-center gap-1 cursor-pointer font-bold text-emerald-700">
                    <input type="radio" name="q4_a" value="D"> Đúng
                  </label>
                  <label class="flex items-center gap-1 cursor-pointer font-bold text-red-700">
                    <input type="radio" name="q4_a" value="S"> Sai
                  </label>
                </div>
              </div>

              <div class="flex items-center justify-between p-2.5 bg-slate-50 rounded-lg">
                <span class="text-slate-800">b) Thẻ nhớ và ổ đĩa cứng là các thiết bị vào – ra vì vừa có thể chép file vào vừa đọc file ra.</span>
                <div class="flex items-center gap-3">
                  <label class="flex items-center gap-1 cursor-pointer font-bold text-emerald-700">
                    <input type="radio" name="q4_b" value="D"> Đúng
                  </label>
                  <label class="flex items-center gap-1 cursor-pointer font-bold text-red-700">
                    <input type="radio" name="q4_b" value="S"> Sai
                  </label>
                </div>
              </div>

              <div class="flex items-center justify-between p-2.5 bg-slate-50 rounded-lg">
                <span class="text-slate-800">c) Để rút thẻ nhớ USB an toàn, cần đóng tệp đang mở và chọn lệnh "Safely Remove Hardware".</span>
                <div class="flex items-center gap-3">
                  <label class="flex items-center gap-1 cursor-pointer font-bold text-emerald-700">
                    <input type="radio" name="q4_c" value="D"> Đúng
                  </label>
                  <label class="flex items-center gap-1 cursor-pointer font-bold text-red-700">
                    <input type="radio" name="q4_c" value="S"> Sai
                  </label>
                </div>
              </div>

              <div class="flex items-center justify-between p-2.5 bg-slate-50 rounded-lg">
                <span class="text-slate-800">d) Khi máy in in ra kí hiệu lạ do virus, ta cần đem máy in đi sửa vì virus đã lây nhiễm vào bo mạch máy in.</span>
                <div class="flex items-center gap-3">
                  <label class="flex items-center gap-1 cursor-pointer font-bold text-emerald-700">
                    <input type="radio" name="q4_d" value="D"> Đúng
                  </label>
                  <label class="flex items-center gap-1 cursor-pointer font-bold text-red-700">
                    <input type="radio" name="q4_d" value="S"> Sai
                  </label>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- PHẦN III: TRẢ LỜI NGẮN -->
        <div class="space-y-4 pt-2">
          <div class="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-amber-800 bg-amber-50 px-3 py-1.5 rounded-lg border border-amber-200">
            <span>Phần III: Câu trắc nghiệm trả lời ngắn (Nhập đáp án số hoặc chữ)</span>
          </div>

          <div class="p-4 border border-slate-200 rounded-xl space-y-3 text-xs">
            <p class="font-bold text-slate-900">
              Câu 5: Trong các thiết bị sau: (1) Chuột, (2) Màn hình, (3) Máy quét ảnh, (4) Loa, (5) Ổ cứng SSD, (6) Micro, (7) Máy in. 
              Có bao nhiêu thiết bị là THIẾT BỊ VÀO? (Nhập số nguyên vào ô trống)
            </p>
            <div class="flex items-center gap-3">
              <input type="text" id="q5_input" placeholder="Nhập số..." class="w-28 p-2 border border-slate-300 rounded-lg text-xs font-bold text-center focus:border-emerald-500 focus:outline-none">
              <span class="text-slate-500 text-[11px]">(Gợi ý: đếm chính xác số lượng thiết bị thu nhận dữ liệu)</span>
            </div>
          </div>
        </div>

        <!-- Submit & Result -->
        <div class="pt-3 border-t border-slate-200 flex items-center justify-between">
          <span id="quizScoreText" class="text-xs font-bold text-slate-700">Chưa nộp bài thi</span>
          <button onclick="submitExamGDPT2018()" class="px-5 py-2.5 bg-emerald-600 hover:bg-emerald-700 text-white font-bold rounded-xl text-xs transition shadow flex items-center gap-2">
            <i class="ph-bold ph-paper-plane-tilt"></i> Nộp bài & Xem lời giải chi tiết
          </button>
        </div>
        <div id="quizExplanationBox" class="hidden text-xs p-4 bg-slate-50 border border-slate-200 rounded-xl space-y-2"></div>
      </div>
    </section>

    <!-- MỤC 7: TỔNG KẾT CỐT LÕI & VẬN DỤNG THỰC TẾ -->
    <section class="space-y-4">
      <div class="flex items-center gap-2.5 text-emerald-900 border-b border-emerald-200 pb-2">
        <span class="w-7 h-7 rounded-lg bg-emerald-600 text-white flex items-center justify-center font-extrabold text-sm shadow">7</span>
        <h2 class="text-lg md:text-xl font-bold">Tổng kết kiến thức cốt lõi & Vận dụng thực tiễn</h2>
      </div>

      <div class="grid md:grid-cols-2 gap-4">
        <!-- Cheat sheet -->
        <div class="bg-gradient-to-br from-emerald-50 to-teal-50/50 border border-emerald-200 rounded-2xl p-5 space-y-3">
          <div class="flex items-center gap-2 font-bold text-xs text-emerald-900">
            <i class="ph-fill ph-check-circle text-emerald-600 text-base"></i> BẢNG GHI NHỚ NHANH (CHEAT SHEET)
          </div>
          <ul class="text-xs text-slate-700 space-y-2 leading-relaxed">
            <li>✔ <strong>Thiết bị vào:</strong> Bàn phím, chuột, micro, máy quét ảnh, webcam... thu nhận thông tin mã hóa thành bit 0/1.</li>
            <li>✔ <strong>Thiết bị ra:</strong> Màn hình, máy in, loa, tai nghe, máy chiếu... giải mã dữ liệu số thành hình ảnh, chữ viết, âm thanh.</li>
            <li>✔ <strong>Thiết bị vừa vào vừa ra:</strong> Màn hình cảm ứng (touchscreen), headset tai nghe có mic.</li>
            <li>✔ <strong>Cổng kết nối:</strong> USB (chuột, phím, USB), HDMI/VGA (màn hình), Audio 3.5mm (tai nghe xanh lá, micro hồng), LAN (mạng), Nguồn 220V.</li>
            <li>✔ <strong>Quy tắc an toàn:</strong> Cắm ngoại vi trước - cắm nguồn sau; Tắt máy bằng lệnh Shut down; Rút USB bằng Safely Remove Hardware.</li>
          </ul>
        </div>

        <!-- Vận dụng thực tế -->
        <div class="bg-white border border-slate-200 rounded-2xl p-5 space-y-3">
          <div class="flex items-center gap-2 font-bold text-xs text-blue-900">
            <i class="ph-fill ph-lightbulb text-amber-500 text-base"></i> TÌNH HUỐNG VẬN DỤNG THỰC TẾ (SGK TRANG 9)
          </div>
          <div class="space-y-2 text-xs text-slate-700 leading-relaxed">
            <p>
              <strong>1. Camera an ninh:</strong> Người đứng trước camera thông thường không biết mình đang bị theo dõi vì camera chỉ truyền hình ảnh một chiều về màn hình máy chủ, không phát tín hiệu hiển thị ngược lại cho người quan sát.
            </p>
            <p>
              <strong>2. Máy in in ký hiệu lạ:</strong> Cần diệt virus ở <em>MÁY TÍNH</em>! Vì máy in là thiết bị ra thụ động, virus nằm trong hệ điều hành máy tính phá hoại driver in hoặc mã phông chữ khiến dữ liệu gửi sang máy in bị sai lệch.
            </p>
            <p>
              <strong>3. Nội quy an toàn phòng máy:</strong> Giữ bàn tay khô sạch; Không mang nước uống gần máy; Không chọc vật nhọn vào màn hình; Tắt máy bằng lệnh Shut down.
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- MỤC 8: HƯỚNG DẪN GIẢI CHI TIẾT TOÀN BỘ 15 BÀI TẬP SBT (1.1 - 1.15) -->
    <section class="space-y-4">
      <div class="flex items-center justify-between border-b border-emerald-200 pb-2">
        <div class="flex items-center gap-2.5 text-emerald-900">
          <span class="w-7 h-7 rounded-lg bg-emerald-600 text-white flex items-center justify-center font-extrabold text-sm shadow">8</span>
          <h2 class="text-lg md:text-xl font-bold">Hướng dẫn giải toàn bộ bài tập Sách Bài Tập (SBT Tin học 7 - Bài 1)</h2>
        </div>
        <span class="text-xs font-semibold bg-emerald-100 text-emerald-800 px-2.5 py-1 rounded-full">
          Trang 3 – 5 SBT (Trọn bộ 15 bài)
        </span>
      </div>

      <div class="space-y-3">
        <!-- Render 15 exercises -->
        ''' + generate_sbt_cards_html() + '''
      </div>
    </section>

  </main>

  <!-- FOOTER -->
  <footer class="bg-slate-900 text-white py-8 border-t border-slate-800 mt-12 text-xs">
    <div class="max-w-5xl mx-auto px-4 flex flex-col sm:flex-row items-center justify-between gap-4">
      <div class="space-y-1 text-center sm:text-left">
        <p class="font-bold text-sm text-emerald-400">VietTeach • Hệ Sinh Thái Học Liệu & Bài Giảng Số GDPT 2018</p>
        <p class="text-slate-400">Bản quyền nội dung thuộc Bộ sách Kết nối tri thức với cuộc sống - Tin học 7</p>
      </div>
      <div class="flex items-center gap-3">
        <a href="#top" class="p-2 bg-slate-800 hover:bg-slate-700 text-slate-300 rounded-lg transition" title="Lên đầu trang">
          <i class="ph-bold ph-arrow-up text-base"></i>
        </a>
      </div>
    </div>
  </footer>

  <!-- JAVASCRIPT LOGIC -->
  <script>
    // 1. Reading progress
    window.addEventListener('scroll', () => {
      const winScroll = document.documentElement.scrollTop;
      const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
      const scrolled = (winScroll / height) * 100;
      document.getElementById('readProgressBar').style.width = scrolled + '%';
    });

    // 2. Audio reading
    let synth = window.speechSynthesis;
    let isSpeaking = false;
    function toggleAudioNarration() {
      if (!synth) { alert("Trình duyệt không hỗ trợ Text-to-Speech!"); return; }
      if (isSpeaking) {
        synth.cancel();
        isSpeaking = false;
        document.getElementById('audioBtn').classList.remove('text-emerald-600', 'bg-emerald-50');
      } else {
        const textToRead = "Bài 1: Thiết bị vào – ra. Môn Tin học 7. Chủ đề 1: Máy tính và cộng đồng. Sau bài học này em sẽ biết và nhận ra được các thiết bị vào ra có nhiều loại, hình dạng khác nhau; biết được chức năng của các thiết bị vào ra trong thu nhận, lưu trữ, xử lí và truyền thông tin; thực hiện đúng các thao tác với các thiết bị thông dụng của máy tính; và nêu được ví dụ về thao tác không đúng cách gây lỗi cho thiết bị.";
        const utter = new SpeechSynthesisUtterance(textToRead);
        utter.lang = 'vi-VN';
        utter.rate = 0.95;
        utter.onend = () => {
          isSpeaking = false;
          document.getElementById('audioBtn').classList.remove('text-emerald-600', 'bg-emerald-50');
        };
        synth.speak(utter);
        isSpeaking = true;
        document.getElementById('audioBtn').classList.add('text-emerald-600', 'bg-emerald-50');
      }
    }

    // 3. Fullscreen
    function toggleFullScreen() {
      if (!document.fullscreenElement) {
        document.documentElement.requestFullscreen();
      } else {
        if (document.exitFullscreen) document.exitFullscreen();
      }
    }

    // 4. Warmup answer check
    function checkWarmupAnswer(btn, isCorrect) {
      const fb = document.getElementById('warmupFeedback');
      fb.classList.remove('hidden', 'bg-emerald-100', 'text-emerald-800', 'bg-red-100', 'text-red-800');
      if (isCorrect) {
        fb.classList.add('bg-emerald-100', 'text-emerald-800');
        fb.innerHTML = '🎉 <strong>Chính xác!</strong> Camera và Micro thu nhận âm thanh, hình ảnh đưa vào máy tính (Thiết bị vào), trong khi Màn hình và Loa/Tai nghe xuất hình ảnh, âm thanh ra cho con người tiếp nhận (Thiết bị ra).';
      } else {
        fb.classList.add('bg-red-100', 'text-red-800');
        fb.innerHTML = '❌ <strong>Chưa chính xác!</strong> Hãy nhớ lại: Để trao đổi dữ liệu hai chiều người - máy, cần có thiết bị thu vào (camera, micro) và thiết bị phát ra ngoài (màn hình, loa).';
      }
    }

    // 5. Tabs switch
    function switchLessonTab(tabId, btn) {
      document.querySelectorAll('.lesson-tab').forEach(b => {
        b.classList.remove('tab-active');
        b.classList.add('bg-slate-100', 'text-slate-700');
      });
      btn.classList.add('tab-active');
      btn.classList.remove('bg-slate-100', 'text-slate-700');

      document.querySelectorAll('.tab-panel').forEach(p => p.classList.add('hidden'));
      document.getElementById(tabId).classList.remove('hidden');
    }

    // 6. Virtual Lab: Port connection simulator
    let selectedWire = null;
    let pluggedCount = 0;
    const pluggedState = {
      mouse_kb: false,
      screen_vga: false,
      lan_cable: false,
      audio_headphone: false,
      audio_mic: false,
      power_cord: false
    };

    function selectWire(wireId, el) {
      if (pluggedState[wireId]) return;
      document.querySelectorAll('.wire-item').forEach(w => w.classList.remove('wire-selected'));
      selectedWire = wireId;
      el.classList.add('wire-selected');
    }

    function plugIntoSlot(slotId, slotEl) {
      if (!selectedWire) {
        alert("Vui lòng nhấp chọn một đầu dây bên trái trước!");
        return;
      }

      if (selectedWire === slotId) {
        // Plugged correctly
        pluggedState[selectedWire] = true;
        pluggedCount++;
        document.getElementById('status-' + selectedWire).innerText = '✅ Đã cắm';
        document.getElementById('status-' + selectedWire).className = 'text-[10px] text-emerald-600 font-bold';
        document.getElementById('wire-' + selectedWire).classList.remove('wire-selected');
        document.getElementById('wire-' + selectedWire).classList.add('opacity-50', 'pointer-events-none');

        document.getElementById('slot-tag-' + slotId).innerText = 'ĐÃ CẮM';
        document.getElementById('slot-tag-' + slotId).className = 'text-[10px] text-emerald-400 font-bold';
        slotEl.classList.add('border-emerald-500', 'bg-emerald-950/40');
        document.getElementById('labScoreBadge').innerText = 'Đã cắm: ' + pluggedCount + '/6';

        selectedWire = null;
      } else {
        alert("❌ Sai cổng kết nối! Đầu cắm này không khớp với cấu tạo của cổng bạn vừa chọn. Hãy thử quan sát lại màu sắc và hình dạng chân cắm nhé!");
      }
    }

    function checkPowerSafetyRule() {
      const msg = document.getElementById('powerCheckMsg');
      if (!pluggedState.power_cord) {
        alert("Bạn chưa cắm Dây nguồn điện vào Cổng số 8!");
        return;
      }
      const othersPlugged = pluggedState.mouse_kb && pluggedState.screen_vga && pluggedState.lan_cable && pluggedState.audio_headphone && pluggedState.audio_mic;
      if (othersPlugged) {
        msg.className = 'text-xs text-emerald-400 font-bold';
        msg.innerText = '✅ TUYỆT VỜI! Bạn đã hoàn thành đúng quy tắc vàng: Cắm toàn bộ ngoại vi trước rồi mới cắm nguồn điện.';
      } else {
        msg.className = 'text-xs text-amber-400 font-bold';
        msg.innerText = '⚠️ LƯU Ý: Bạn đã cắm nguồn điện khi các ngoại vi khác chưa cắm xong. Hãy nhớ quy tắc: Cắm hết ngoại vi trước, cắm nguồn và bật điện sau cùng!';
      }
    }

    function resetLabSimulator() {
      selectedWire = null;
      pluggedCount = 0;
      for (let k in pluggedState) pluggedState[k] = false;
      document.querySelectorAll('.wire-item').forEach(w => {
        w.classList.remove('wire-selected', 'opacity-50', 'pointer-events-none');
      });
      ['mouse_kb', 'screen_vga', 'lan_cable', 'audio_headphone', 'audio_mic', 'power_cord'].forEach(id => {
        document.getElementById('status-' + id).innerText = 'Chưa cắm';
        document.getElementById('status-' + id).className = 'text-[10px] text-slate-400 font-bold';
        document.getElementById('slot-tag-' + id).innerText = 'Trống';
        document.getElementById('slot-tag-' + id).className = 'text-[10px] text-slate-400';
        document.getElementById('slot-' + id).classList.remove('border-emerald-500', 'bg-emerald-950/40');
      });
      document.getElementById('labScoreBadge').innerText = 'Đã cắm: 0/6';
      document.getElementById('powerCheckMsg').innerText = 'Hãy cắm đủ các dây trước khi cấp nguồn!';
      document.getElementById('powerCheckMsg').className = 'text-xs text-slate-400';
    }

    // 7. Device Classifier
    const rawDevices = [
      { id: 'd1', name: 'Máy quét ảnh (Scanner)', cat: 'input' },
      { id: 'd2', name: 'Màn hình máy tính (Monitor)', cat: 'output' },
      { id: 'd3', name: 'Ổ đĩa cứng SSD (Storage)', cat: 'storage' },
      { id: 'd4', name: 'Loa nghe nhạc (Speaker)', cat: 'output' },
      { id: 'd5', name: 'Micro thu âm (Microphone)', cat: 'input' },
      { id: 'd6', name: 'Màn hình cảm ứng (Touchscreen)', cat: 'both' },
      { id: 'd7', name: 'Bút cảm ứng (Stylus pen)', cat: 'input' },
      { id: 'd8', name: 'Bộ nhớ flash USB (Storage)', cat: 'storage' },
      { id: 'd9', name: 'Bộ tai nghe có micro (Headset)', cat: 'both' },
      { id: 'd10', name: 'Máy in giấy (Printer)', cat: 'output' }
    ];

    let currentSelectedDevice = null;
    let classifiedData = { input: [], output: [], both: [], storage: [] };

    function initClassifierPool() {
      const pool = document.getElementById('devicePool');
      pool.innerHTML = '';
      rawDevices.forEach(d => {
        const btn = document.createElement('button');
        btn.id = 'dev-btn-' + d.id;
        btn.className = 'px-2.5 py-1.5 bg-white border border-slate-300 rounded-lg text-xs font-semibold text-slate-700 hover:border-emerald-500 hover:text-emerald-700 transition shadow-sm';
        btn.innerText = d.name;
        btn.onclick = () => selectDeviceFromPool(d.id, btn);
        pool.appendChild(btn);
      });
    }

    function selectDeviceFromPool(devId, btnEl) {
      document.querySelectorAll('#devicePool button').forEach(b => b.classList.remove('ring-2', 'ring-emerald-500', 'bg-emerald-50'));
      currentSelectedDevice = devId;
      btnEl.classList.add('ring-2', 'ring-emerald-500', 'bg-emerald-50');
    }

    function dropDeviceIntoCategory(catKey) {
      if (!currentSelectedDevice) {
        alert("Vui lòng nhấp chọn một thiết bị ở danh sách hàng chờ trước!");
        return;
      }
      const devObj = rawDevices.find(d => d.id === currentSelectedDevice);
      if (!devObj) return;

      // Check if already in any category
      for (let k in classifiedData) {
        classifiedData[k] = classifiedData[k].filter(item => item.id !== devObj.id);
      }
      classifiedData[catKey].push(devObj);

      // Hide from pool
      document.getElementById('dev-btn-' + devObj.id).classList.add('hidden');
      currentSelectedDevice = null;
      renderClassifiedBoxes();
    }

    function renderClassifiedBoxes() {
      ['input', 'output', 'both', 'storage'].forEach(k => {
        const box = document.getElementById('box-' + k);
        const count = document.getElementById('count-' + k);
        box.innerHTML = '';
        count.innerText = classifiedData[k].length;
        classifiedData[k].forEach(d => {
          const badge = document.createElement('span');
          badge.className = 'classified-badge text-[11px] bg-white border border-slate-200 px-2 py-1 rounded-md font-medium text-slate-800 shadow-xs flex items-center gap-1';
          badge.innerHTML = `${d.name} <button onclick="removeDeviceFromCat('${d.id}', '${k}', event)" class="text-slate-400 hover:text-red-500 font-bold ml-1">×</button>`;
          box.appendChild(badge);
        });
      });
    }

    function removeDeviceFromCat(devId, catKey, event) {
      event.stopPropagation();
      classifiedData[catKey] = classifiedData[catKey].filter(d => d.id !== devId);
      document.getElementById('dev-btn-' + devId).classList.remove('hidden', 'ring-2', 'ring-emerald-500', 'bg-emerald-50');
      renderClassifiedBoxes();
    }

    function resetClassifier() {
      currentSelectedDevice = null;
      classifiedData = { input: [], output: [], both: [], storage: [] };
      initClassifierPool();
      renderClassifiedBoxes();
      document.getElementById('classifierResultMsg').classList.add('hidden');
    }

    function checkClassifierResults() {
      let correct = 0;
      let totalClassified = 0;
      for (let k in classifiedData) {
        classifiedData[k].forEach(d => {
          totalClassified++;
          if (d.cat === k) correct++;
        });
      }
      const msg = document.getElementById('classifierResultMsg');
      msg.classList.remove('hidden', 'bg-emerald-100', 'text-emerald-900', 'bg-amber-100', 'text-amber-900');
      if (totalClassified < 10) {
        msg.classList.add('bg-amber-100', 'text-amber-900');
        msg.innerHTML = `⚠️ Em mới phân loại ${totalClassified}/10 thiết bị. Hãy xếp hết các thiết bị vào nhóm trước khi kiểm tra nhé!`;
        return;
      }
      if (correct === 10) {
        msg.classList.add('bg-emerald-100', 'text-emerald-900');
        msg.innerHTML = `🎉 <strong>XUẤT SẮC: 10/10 ĐIỂM!</strong> Em đã phân loại hoàn hảo tất cả thiết bị vào, ra, thiết bị vừa vào vừa ra và thiết bị lưu trữ.`;
      } else {
        msg.classList.add('bg-amber-100', 'text-amber-900');
        msg.innerHTML = `Đạt <strong>${correct}/10</strong> điểm. Một số thiết bị xếp nhầm nhóm (Lưu ý: Ổ cứng SSD và USB là thiết bị lưu trữ, Tai nghe kèm mic và Màn hình cảm ứng là thiết bị vừa vào vừa ra). Hãy thử lại nhé!`;
      }
    }

    // 8. Exam GDPT 2018
    function submitExamGDPT2018() {
      let score = 0;
      const q1 = document.querySelector('input[name="q1"]:checked')?.value;
      const q2 = document.querySelector('input[name="q2"]:checked')?.value;
      const q3 = document.querySelector('input[name="q3"]:checked')?.value;
      const q4a = document.querySelector('input[name="q4_a"]:checked')?.value;
      const q4b = document.querySelector('input[name="q4_b"]:checked')?.value;
      const q4c = document.querySelector('input[name="q4_c"]:checked')?.value;
      const q4d = document.querySelector('input[name="q4_d"]:checked')?.value;
      const q5 = document.getElementById('q5_input').value.trim();

      if (q1 === 'B') score += 1.5;
      if (q2 === 'C') score += 1.5;
      if (q3 === 'B') score += 1.5;

      let q4_correct = 0;
      if (q4a === 'D') q4_correct++;
      if (q4b === 'S') q4_correct++;
      if (q4c === 'D') q4_correct++;
      if (q4d === 'S') q4_correct++;
      score += (q4_correct * 0.75); // max 3.0 pts

      if (q5 === '3') score += 2.5;

      const scoreText = document.getElementById('quizScoreText');
      scoreText.innerHTML = `Điểm bài thi: <span class="text-emerald-600 text-sm font-extrabold">${score.toFixed(1)} / 10.0</span> điểm`;

      const exp = document.getElementById('quizExplanationBox');
      exp.classList.remove('hidden');
      exp.innerHTML = `
        <h4 class="font-bold text-slate-900 border-b border-slate-200 pb-1 mb-2">ĐÁP ÁN & LỜI GIẢI CHI TIẾT:</h4>
        <p><strong>Câu 1:</strong> Đáp án <strong>B (Máy quét ảnh)</strong>. Máy quét chuyển hình ảnh thực thành bit số đưa vào máy tính.</p>
        <p><strong>Câu 2:</strong> Đáp án <strong>C (Ổ đĩa cứng HDD/SSD)</strong>. Là thiết bị lưu trữ nội bộ, không phải thiết bị vào/ra người-máy.</p>
        <p><strong>Câu 3:</strong> Đáp án <strong>B</strong>. Luôn cắm các thiết bị ngoại vi trước, cắm nguồn và bật điện sau cùng để chống sốc điện và giật điện.</p>
        <p><strong>Câu 4:</strong> a-Đúng (Touchscreen vừa vào vừa ra); b-Sai (Đĩa cứng/thẻ nhớ là thiết bị lưu trữ); c-Đúng (Quy trình ngắt an toàn USB); d-Sai (Cần diệt virus ở máy tính, không phải máy in).</p>
        <p><strong>Câu 5:</strong> Đáp án là <strong>3</strong> thiết bị vào: (1) Chuột, (3) Máy quét ảnh, (6) Micro. Các thiết bị khác: (2, 4, 7) là thiết bị ra, (5) là thiết bị lưu trữ.</p>
      `;
    }

    // 9. Toggle SBT Answer
    function toggleSbtAnswer(id) {
      const box = document.getElementById('sbt-ans-' + id);
      const icon = document.getElementById('sbt-icon-' + id);
      if (box.classList.contains('hidden')) {
        box.classList.remove('hidden');
        icon.className = 'ph-bold ph-caret-up';
      } else {
        box.classList.add('hidden');
        icon.className = 'ph-bold ph-caret-down';
      }
    }

    // Init classifier on load
    window.addEventListener('DOMContentLoaded', () => {
      initClassifierPool();
    });
  </script>
</body>
</html>
'''

    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"[OK] Da tao thanh cong file HTML tai: {out_file}")

def generate_sbt_cards_html():
    exercises = [
        {
            "id": "1-1",
            "badge": "1.1 • Trắc nghiệm nhận biết",
            "title": "Bài 1.1 (Trang 3 SBT) - Nhận diện chức năng máy quét ảnh",
            "q": "Máy quét ảnh là:<br>A. Thiết bị vào.<br>B. Thiết bị ra.<br>C. Thiết bị lưu trữ.<br>D. Thiết bị vừa vào vừa ra.",
            "ans": "<strong>ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: A (Thiết bị vào)</strong><br><br><em>Phân tích sư phạm chuyên sâu:</em><br>Máy quét ảnh (Scanner) hoạt động bằng cách sử dụng các cảm biến quang học (CIS hoặc CCD) để chiếu tia sáng qua bề mặt tài liệu giấy hoặc hình ảnh, sau đó chuyển đổi các tín hiệu phản xạ ánh sáng thành các dãy bit nhị phân (0 và 1) rồi truyền vào bộ nhớ của máy tính. Vì hướng dòng dữ liệu đi từ thế giới thực bên ngoài vào trong hệ thống máy tính, nên máy quét ảnh chính là một thiết bị vào tiêu biểu."
        },
        {
            "id": "1-2",
            "badge": "1.2 • Trắc nghiệm nhận biết",
            "title": "Bài 1.2 (Trang 3 SBT) - Nhận diện tai nghe cá nhân",
            "q": "Tai nghe là:<br>A. Thiết bị vào.<br>B. Thiết bị ra.<br>C. Thiết bị lưu trữ.<br>D. Thiết bị vừa vào vừa ra.",
            "ans": "<strong>ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: B (Thiết bị ra)</strong><br><br><em>Phân tích sư phạm chuyên sâu:</em><br>Tai nghe (Headphone / Earphone) nhận tín hiệu âm thanh dạng số từ bo mạch âm thanh (Sound Card) của máy tính, giải mã và làm rung màng loa để tạo ra sóng âm thanh truyền đến tai người nghe. Hướng dữ liệu đi từ máy tính ra ngoài môi trường cho con người tiếp nhận, do đó tai nghe là một thiết bị ra."
        },
        {
            "id": "1-3",
            "badge": "1.3 • Trắc nghiệm phân loại",
            "title": "Bài 1.3 (Trang 3 SBT) - Phân biệt thiết bị vào/ra với thiết bị lưu trữ",
            "q": "Thiết bị nào sau đây KHÔNG PHẢI là thiết bị vào hay thiết bị ra?<br>A. Màn hình.<br>B. Bàn phím.<br>C. Chuột.<br>D. Đĩa cứng.",
            "ans": "<strong>ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: D (Đĩa cứng)</strong><br><br><em>Phân tích sư phạm chuyên sâu:</em><br>Học sinh thường hay nhầm lẫn coi đĩa cứng là thiết bị vào/ra vì có thể chép tệp vào và đọc tệp ra từ đĩa. Tuy nhiên, về mặt kiến trúc hệ thống máy tính:<br>• Thiết bị vào và thiết bị ra đóng vai trò là <strong>cầu nối giao tiếp trực tiếp</strong> giữa người sử dụng (thế giới thực) và máy tính (thế giới số).<br>• Đĩa cứng (HDD / SSD) là <strong>thiết bị lưu trữ (Storage Device)</strong> bên trong máy tính, có chức năng lưu giữ dữ liệu số lâu dài, không thực hiện việc mã hóa/giải mã thông tin giữa con người và máy tính."
        },
        {
            "id": "1-4",
            "badge": "1.4 • Trắc nghiệm nhận biết",
            "title": "Bài 1.4 (Trang 3 SBT) - Nhận diện tay cầm chơi game (Gamepad)",
            "q": "Bộ điều khiển chơi game là loại thiết bị nào?<br>A. Thiết bị vào.<br>B. Thiết bị ra.<br>C. Thiết bị lưu trữ.<br>D. Thiết bị vừa vào vừa ra.",
            "ans": "<strong>ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: A (Thiết bị vào)</strong><br><br><em>Phân tích sư phạm chuyên sâu:</em><br>Bộ điều khiển chơi game (Gamepad / Joystick) gồm các cần gạt analog, nút bấm và cảm biến góc nghiêng giúp người chơi truyền các mệnh lệnh thao tác, cử chỉ điều khiển nhân vật vào trong trò chơi máy tính. Chức năng chính của nó là đưa dữ liệu điều khiển vào máy tính, do đó đây là thiết bị vào."
        },
        {
            "id": "1-5",
            "badge": "1.5 • Trắc nghiệm loại trừ",
            "title": "Bài 1.5 (Trang 3 SBT) - Loại trừ thiết bị không phải là thiết bị ra",
            "q": "Thiết bị nào sau đây KHÔNG PHẢI là thiết bị ra?<br>A. Loa.<br>B. Màn hình.<br>C. Máy in.<br>D. Máy quét.",
            "ans": "<strong>ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: D (Máy quét)</strong><br><br><em>Phân tích sư phạm chuyên sâu:</em><br>Loa phát âm thanh (Ra), Màn hình xuất hình ảnh (Ra), Máy in in tài liệu lên giấy (Ra). Riêng Máy quét (Scanner) dùng để chụp/quét dữ liệu hình ảnh từ giấy đưa vào máy tính, do đó máy quét là Thiết bị vào, không phải thiết bị ra."
        },
        {
            "id": "1-6",
            "badge": "1.6 • Thuật ngữ hệ thống",
            "title": "Bài 1.6 (Trang 4 SBT) - Thuật ngữ chỉ các thiết bị vào – ra",
            "q": "Thuật ngữ chung chỉ các thiết bị vào – ra của máy tính là gì?<br>A. Phần mềm.<br>B. Thiết bị số.<br>C. Phần cứng.<br>D. Thiết bị ngoại vi.",
            "ans": "<strong>ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: C (Phần cứng)</strong><br><br><em>Phân tích sư phạm chuyên sâu:</em><br>Toàn bộ các bộ phận vật lý cấu thành máy tính mà con người có thể nhìn thấy, chạm và cầm nắm được (bàn phím, chuột, màn hình, máy in, thân máy) đều thuộc về <strong>Phần cứng (Hardware)</strong> của máy tính."
        },
        {
            "id": "1-7",
            "badge": "1.7 • Trắc nghiệm nhận biết",
            "title": "Bài 1.7 (Trang 4 SBT) - Thiết bị nhập số và văn bản phổ biến nhất",
            "q": "Thiết bị phổ biến nhất được sử dụng để nhập dữ liệu văn bản và số vào máy tính là gì?<br>A. Chuột.<br>B. Bàn phím.<br>C. Máy quét.<br>D. Màn hình cảm ứng.",
            "ans": "<strong>ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: B (Bàn phím)</strong><br><br><em>Phân tích sư phạm chuyên sâu:</em><br>Bàn phím (Keyboard) là thiết bị chuẩn hóa tiêu chuẩn lâu đời và đạt tốc độ nhập liệu văn bản, số học nhanh và chính xác nhất với hệ thống đầy đủ các phím ký tự A-Z, phím số 0-9 và các phím điều khiển chức năng."
        },
        {
            "id": "1-8",
            "badge": "1.8 • Trắc nghiệm nhóm thiết bị",
            "title": "Bài 1.8 (Trang 4 SBT) - Phương án chỉ gồm các thiết bị vào",
            "q": "Phương án nào sau đây CHỈ GỒM các thiết bị vào?<br>A. Bàn phím, màn hình.<br>B. Chuột, máy in.<br>C. Máy quét, loa.<br>D. Bàn phím, chuột.",
            "ans": "<strong>ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: D (Bàn phím, chuột)</strong><br><br><em>Phân tích sư phạm chuyên sâu:</em><br>• Phương án A có màn hình là thiết bị ra.<br>• Phương án B có máy in là thiết bị ra.<br>• Phương án C có loa là thiết bị ra.<br>• Phương án D gồm Bàn phím và Chuột: cả hai đều là thiết bị vào chuẩn hóa của máy tính."
        },
        {
            "id": "1-9",
            "badge": "1.9 • Kỹ năng xử lý sự cố",
            "title": "Bài 1.9 (Trang 4 SBT) - Xử lý sự cố âm thanh trong cuộc gọi video",
            "q": "Em đang nói chuyện video với bạn nhưng bạn không nghe thấy em nói. Em sẽ làm gì?<br>A. Bật micro của mình và nhắc bạn bật loa.<br>B. Bật loa của mình và nhắc bạn bật micro.<br>C. Cắm lại dây màn hình.<br>D. Khởi động lại máy tính.",
            "ans": "<strong>ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: A (Bật micro của mình và nhắc bạn bật loa)</strong><br><br><em>Phân tích sư phạm chuyên sâu:</em><br>Để tín hiệu âm thanh truyền thông suốt từ em sang bạn:<br>1. Phía em: Micro (thiết bị vào thu âm) phải được bật để chuyển đổi giọng nói vào máy tính.<br>2. Phía bạn: Loa hoặc tai nghe (thiết bị ra phát âm) của bạn phải được bật để âm thanh phát ra tai bạn nghe. Do đó phương án đúng là bật micro của mình và nhắc bạn kiểm tra bật loa."
        },
        {
            "id": "1-10",
            "badge": "1.10 • Thiết bị tương tác",
            "title": "Bài 1.10 (Trang 4 SBT) - Thiết bị thay thế ngón tay trên màn hình cảm ứng",
            "q": "Thiết bị vào nào được sử dụng để thay thế ngón tay khi tương tác với màn hình cảm ứng?<br>A. Chuột.<br>B. Bút cảm ứng.<br>C. Bàn phím.<br>D. Bàn rê cảm ứng (touchpad).",
            "ans": "<strong>ĐÁP ÁN ĐÚNG CỦA TÁC GIẢ: B (Bút cảm ứng)</strong><br><br><em>Phân tích sư phạm chuyên sâu:</em><br>Bút cảm ứng (Stylus pen) được chế tạo bằng đầu dẫn điện chuyên dụng hoặc cảm ứng từ trường, cho phép người dùng viết chữ, vẽ nét đồ họa mảnh và nhấp chọn điểm ảnh cực kỳ chính xác trên bề mặt màn hình cảm ứng, khắc phục nhược điểm tiết diện ngón tay lớn."
        },
        {
            "id": "1-11",
            "badge": "1.11 • Tư duy phản biện công nghệ",
            "title": "Bài 1.11 (Trang 4 SBT) - Tranh luận về cơ chế màn hình rung khi chơi game",
            "q": "An và Minh tranh luận về việc màn hình rung lên khi chơi game đua xe. An nói màn hình không rung mà là do hình ảnh chuyển động nhanh tạo cảm giác rung, Minh nói màn hình có bộ phận rung. Em đồng ý với ai? Tại sao?",
            "ans": "<strong>LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & PHÂN TÍCH:</strong><br><br>• <strong>Em đồng ý với bạn An!</strong><br><br>• <em>Giải thích bản chất kỹ thuật:</em><br>1. Màn hình máy tính thông thường (LCD / LED / OLED) là một thiết bị ra quang học thuần túy, cấu tạo từ tấm nền điểm ảnh tinh thể lỏng, không hề chứa bất kỳ động cơ hay cơ cấu cơ khí tạo rung chấn vật lý nào.<br>2. Cảm giác 'rung' thực chất là ảo giác thị giác: Khi xe va chạm trong game, bộ vi xử lý đồ họa GPU kết xuất hình ảnh bị chớp nháy và rung giật lệch vị trí với tần số cực nhanh (30 - 60 khung hình/giây), đánh lừa mắt người dùng tạo cảm giác màn hình rung bần bật.<br>3. Mở rộng: Nếu người chơi thực sự cảm nhận được độ rung vật lý truyền vào tay thì đó là do mô-tơ rung phản hồi xúc giác (Haptic) nằm bên trong <strong>tay cầm điều khiển chơi game (Gamepad)</strong> tạo ra."
        },
        {
            "id": "1-12",
            "badge": "1.12 • An toàn thông tin số",
            "title": "Bài 1.12 (Trang 5 SBT) - Loa thông minh có ghi âm tiếng động xung quanh?",
            "q": "Khoa lo ngại loa thông minh có thể bí mật ghi âm các cuộc trò chuyện trong nhà. Hoàng nói loa chỉ phát âm thanh ra ngoài. Em đồng ý với ai? Tại sao?",
            "ans": "<strong>LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & PHÂN TÍCH:</strong><br><br>• <strong>Em đồng ý với bạn Khoa (Khoa có lý)!</strong><br><br>• <em>Giải thích bản chất kỹ thuật:</em><br>1. Loa thông minh (Smart Speaker) không đơn thuần chỉ là một chiếc loa phát âm thanh (thiết bị ra) như bạn Hoàng nghĩ. Bên trong nó bắt buộc phải tích hợp ít nhất một hoặc một cụm <strong>MICRO THU ÂM (thiết bị vào)</strong>, bộ vi xử lý và chip Wi-Fi.<br>2. Để hoạt động, cụm micro này luôn ở trạng thái thường trực lắng nghe âm thanh môi trường xung quanh nhằm nhận diện câu lệnh kích hoạt (Wake-word như 'Hey Siri', 'OK Google').<br>3. Do đó, nếu thiết bị bị cài phần mềm độc hại hoặc có lỗ hổng bảo mật, nó hoàn toàn có khả năng bí mật ghi âm các cuộc trò chuyện trong nhà và truyền dữ liệu về máy chủ Internet của kẻ xấu."
        },
        {
            "id": "1-13",
            "badge": "1.13 • Phân tích thiết bị di động",
            "title": "Bài 1.13 (Trang 5 SBT) - Bộ phận vào – ra của điện thoại thông minh",
            "q": "Bộ phận nào của điện thoại thông minh đóng vai trò là thiết bị vào và ra?",
            "ans": "<strong>LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & PHÂN TÍCH:</strong><br><br>• Bộ phận đó chính là: <strong>MÀN HÌNH CẢM ỨNG (TOUCHSCREEN)</strong>!<br><br>• <em>Phân tích tính chất hai chiều (Vào và Ra):</em><br>1. <strong>Đóng vai trò Thiết bị Ra:</strong> Màn hình hiển thị toàn bộ giao diện đồ họa, biểu tượng, hình ảnh, video và văn bản kết quả để mắt người dùng quan sát.<br>2. <strong>Đóng vai trò Thiết bị Vào:</strong> Lớp kính cảm ứng điện dung nhận biết chính xác vị trí và chuyển động của ngón tay (chạm, vuốt, gõ bàn phím ảo). Nó chuyển đổi các thao tác cơ học đó thành lệnh điều khiển và dữ liệu chữ số truyền vào bộ xử lý của điện thoại."
        },
        {
            "id": "1-14",
            "badge": "1.14 • Kiến trúc máy tính",
            "title": "Bài 1.14 (Trang 5 SBT) - Thiết bị quét OCR cầm tay có phải máy tính hoàn chỉnh?",
            "q": "Một thiết bị quét văn bản cầm tay có khả năng nhận dạng chữ quang học (OCR), lưu vào bộ nhớ trong hoặc gửi sang máy tính. Có thể coi đây là một máy tính hoàn chỉnh không? Tại sao?",
            "ans": "<strong>LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & PHÂN TÍCH:</strong><br><br>• <strong>KHÔNG THỂ coi đây là một máy tính hoàn chỉnh!</strong><br><br>• <em>Giải thích bản chất kiến trúc:</em><br>1. Thiết bị này bản chất chỉ là một <strong>thiết bị vào thông minh chuyên dụng</strong>.<br>2. Máy tính hoàn chỉnh là một hệ thống đa năng, đa mục đích (General-purpose Computer), có khả năng chạy một hệ điều hành đa nhiệm cho phép người dùng tự do cài đặt và thực thi vô số phần mềm ứng dụng khác nhau.<br>3. Chiếc máy quét cầm tay dù có bộ vi xử lý nhúng và bộ nhớ lưu trữ, nhưng chỉ được lập trình cố định cho một tác vụ duy nhất là quét ảnh và nhận dạng ký tự OCR; người dùng không thể cài đặt thêm các ứng dụng phần mềm khác vào máy quét để thực hiện các chức năng tính toán tổng quát."
        },
        {
            "id": "1-15",
            "badge": "1.15 • Thiết bị đeo hiện đại",
            "title": "Bài 1.15 (Trang 5 SBT) - Cơ chế vào – ra của Kính thông minh (Smart Glasses)",
            "q": "Kính thông minh (Smart glasses) hoạt động như thế nào về mặt thiết bị vào – ra?",
            "ans": "<strong>LỜI GIẢI CHÍNH THỨC CỦA TÁC GIẢ & PHÂN TÍCH:</strong><br><br>Kính thông minh (Smart Glasses) là thiết bị đeo thông minh tích hợp cả thiết bị vào và thiết bị ra ngay trên gọng và tròng kính:<br><br>1. <strong>Các Thiết bị Vào:</strong><br>• Cụm Micro siêu nhỏ thu giọng nói để nhận diện lệnh điều khiển bằng trợ lý ảo.<br>• Camera mini chụp ảnh, quay video góc nhìn người đeo và quét mã QR.<br>• Bàn chạm cảm ứng (Touchpad) trên gọng kính nhận cử chỉ vuốt, chạm của ngón tay.<br>• Cảm biến gia tốc và con quay hồi chuyển nhận biết cử động nghiêng, lắc đầu của người đeo.<br><br>2. <strong>Các Thiết bị Ra:</strong><br>• Màn hình quang học mini (Micro-display / HUD) chiếu hình ảnh thông tin, bản đồ dẫn đường trực tiếp lên tròng kính trước mắt người đeo dưới dạng thực tế tăng cường (AR).<br>• Loa dẫn truyền âm thanh qua xương (Bone Conduction) hoặc loa định hướng mini phát âm thanh thoại vào tai người đeo mà không làm che mất âm thanh môi trường ngoài."
        }
    ]

    cards_html = ""
    for ex in exercises:
        cards_html += f'''
        <div class="bg-white border border-slate-200 rounded-2xl p-4 shadow-sm space-y-3 study-card">
          <div class="flex items-center justify-between gap-2">
            <span class="text-[11px] font-bold text-amber-800 bg-amber-50 px-2.5 py-0.5 rounded-full border border-amber-200">
              {ex['badge']}
            </span>
            <button onclick="toggleSbtAnswer('{ex['id']}')" class="text-xs font-bold text-emerald-700 hover:text-emerald-800 flex items-center gap-1 transition">
              <span>Xem lời giải & Phân tích</span>
              <i id="sbt-icon-{ex['id']}" class="ph-bold ph-caret-down"></i>
            </button>
          </div>
          <h3 class="text-xs font-bold text-slate-900">{ex['title']}</h3>
          <div class="text-xs text-slate-700 bg-slate-50 p-3 rounded-xl border border-slate-100">
            {ex['q']}
          </div>
          <div id="sbt-ans-{ex['id']}" class="hidden text-xs bg-emerald-50/70 border border-emerald-200 rounded-xl p-3.5 text-slate-800 space-y-2 leading-relaxed">
            {ex['ans']}
          </div>
        </div>
        '''
    return cards_html

if __name__ == "__main__":
    generate_lop07_bai01_html()
