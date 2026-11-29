# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 1: Làm quen với Trí tuệ nhân tạo (Tin học 12 KNTT)
Bao gồm đầy đủ 8 mục sư phạm theo quy chuẩn VietTeach:
1. Yêu cầu cần đạt chuẩn GDPT 2018
2. Khởi động tương tác (Tình huống Alibaba & Trắc nghiệm phân biệt AI ban đầu)
3. Khám phá kiến thức cốt lõi (Tabs trực quan: Khái niệm & 5 Đặc trưng, Narrow AI vs AGI, AI vs Tự động hoá, Cột mốc & Ứng dụng)
4. Sandbox tương tác:
   - Lab 1: AI Vision & OCR Digit Recognition Playground (Vẽ số và nhận dạng mạng nơ-ron tức thì)
   - Lab 2: Phép thử Turing & Bộ phân loại AI vs Tự động hoá cơ học
5. Hoạt động luyện tập (SGK Trang 8: Phân tích 5 năng lực của Dịch máy & Trợ lí ảo)
6. Vận dụng thực tế & Đạo đức sử dụng AI
7. Đánh giá kiểm tra 3 định dạng trắc nghiệm (Chuẩn GDPT 2018) có chấm điểm tức thì
8. Hướng dẫn giải chi tiết toàn bộ bài tập SGK/SGV với nút toggle ẩn/hiện đáp án tác giả (sbt1_1 đến sbt1_8)
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

def generate_lop12_bai01_html():
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-12")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "bai-01-lam-quen-voi-tri-tue-nhan-tao.html")

    html_content = '''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Môn Tin học 12 - Bài 1: Làm quen với Trí tuệ nhân tạo | VietTeach</title>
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
        <a href="../../index.html#lop-12" class="p-2 text-slate-500 hover:text-emerald-700 hover:bg-slate-100 rounded-lg transition-colors flex items-center gap-1 text-sm font-medium">
          <i class="ph ph-arrow-left text-lg"></i>
          <span>Danh mục</span>
        </a>
        <div class="h-4 w-px bg-slate-300"></div>
        <span class="px-2 py-0.5 text-xs font-bold uppercase tracking-wider bg-emerald-100 text-emerald-800 rounded">Lớp 12 KNTT</span>
        <h1 class="text-sm md:text-base font-bold text-slate-800 truncate max-w-[200px] md:max-w-md">Bài 1: Làm quen với Trí tuệ nhân tạo</h1>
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
          BÀI 1: LÀM QUEN VỚI TRÍ TUỆ NHÂN TẠO
        </h1>
        <p class="text-emerald-100/90 text-sm md:text-base leading-relaxed">
          Khám phá khái niệm Trí tuệ nhân tạo (AI), 5 đặc trưng trí tuệ cốt lõi, phân biệt cấp độ Narrow AI và General AI (AGI), đối chiếu AI với tự động hoá cơ học và trải nghiệm mô phỏng nhận diện nét chữ viết tay mạng nơ-ron ngay trên trình duyệt.
        </p>
        <div class="pt-2 flex flex-wrap gap-4 text-xs font-medium text-emerald-200">
          <span class="flex items-center gap-1.5"><i class="ph ph-brain text-amber-400 text-base"></i> 5 Đặc trưng trí tuệ</span>
          <span class="flex items-center gap-1.5"><i class="ph ph-cpu text-emerald-300 text-base"></i> Phân biệt Narrow AI vs AGI</span>
          <span class="flex items-center gap-1.5"><i class="ph ph-hand-eye text-teal-300 text-base"></i> Sandbox OCR Playground</span>
          <span class="flex items-center gap-1.5"><i class="ph ph-check-circle text-amber-300 text-base"></i> 8 Lời giải SGK/SGV</span>
        </div>
      </div>
    </section>

    <!-- SECTION 1: YÊU CẦU CẦN ĐẠT CHUẨN GDPT 2018 -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">1</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Yêu cầu cần đạt chuẩn GDPT 2018</h2>
          <p class="text-xs text-slate-500">Mục tiêu phát triển phẩm chất và năng lực học sinh theo chuẩn chương trình</p>
        </div>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div class="p-5 rounded-xl bg-slate-50 border border-slate-200/80 space-y-3">
          <div class="flex items-center gap-2 text-emerald-700 font-bold text-sm">
            <i class="ph ph-book-open-text text-lg"></i>
            <span>Về kiến thức cốt lõi</span>
          </div>
          <ul class="text-xs md:text-sm text-slate-600 space-y-2 list-disc list-inside">
            <li>Trình bày được sơ lược khái niệm Trí tuệ nhân tạo (AI): khả năng máy tính làm việc trí tuệ con người.</li>
            <li>Chỉ ra và giải thích được 5 đặc trưng: Học, Suy luận, Nhận thức, Hiểu ngôn ngữ, Giải quyết vấn đề.</li>
            <li>Phân biệt được Trí tuệ nhân tạo hẹp (Narrow AI) và Trí tuệ nhân tạo tổng quát (AGI).</li>
            <li>Phân biệt rạch ròi giữa hệ thống AI và các thiết bị tự động hoá cơ học thông thường.</li>
          </ul>
        </div>

        <div class="p-5 rounded-xl bg-slate-50 border border-slate-200/80 space-y-3">
          <div class="flex items-center gap-2 text-teal-700 font-bold text-sm">
            <i class="ph ph-gear-six text-lg"></i>
            <span>Về năng lực tin học</span>
          </div>
          <ul class="text-xs md:text-sm text-slate-600 space-y-2 list-disc list-inside">
            <li><strong>NLa:</strong> Biết cách sử dụng an toàn, hiệu quả các công cụ và ứng dụng tích hợp AI hàng ngày.</li>
            <li><strong>NLc:</strong> Tư duy logic cách hệ thống AI học từ dữ liệu lớn để đưa ra kết luận và giải quyết vấn đề.</li>
            <li><strong>NLd:</strong> Tự học, khai thác dịch máy, trợ lí ảo và công cụ nhận dạng phục vụ học tập.</li>
            <li>Phân tích và phản biện khách quan về giới hạn công nghệ hiện tại của AI.</li>
          </ul>
        </div>

        <div class="p-5 rounded-xl bg-slate-50 border border-slate-200/80 space-y-3">
          <div class="flex items-center gap-2 text-amber-600 font-bold text-sm">
            <i class="ph ph-shield-check text-lg"></i>
            <span>Về phẩm chất & Đạo đức</span>
          </div>
          <ul class="text-xs md:text-sm text-slate-600 space-y-2 list-disc list-inside">
            <li><strong>Chăm chỉ:</strong> Tích cực tìm tòi, khám phá công nghệ mới và các thuật ngữ trí tuệ nhân tạo.</li>
            <li><strong>Trách nhiệm:</strong> Tuân thủ liêm chính học thuật, sử dụng AI có đạo đức và minh bạch.</li>
            <li>Có ý thức bảo vệ dữ liệu cá nhân và quyền riêng tư khi tương tác với các ứng dụng AI trực tuyến.</li>
            <li>Không phụ thuộc thụ động hoặc sao chép mù quáng nội dung từ AI.</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- SECTION 2: KHỞI ĐỘNG TƯƠNG TÁC -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">2</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Khởi động tương tác: Huyền thoại Alibaba & AI quanh ta</h2>
          <p class="text-xs text-slate-500">Tình huống thảo luận mở đầu bài học (SGK Tin học 12 Trang 5)</p>
        </div>
      </div>

      <div class="bg-emerald-50/60 rounded-xl p-5 border border-emerald-100 space-y-4">
        <div class="flex items-start gap-3">
          <div class="w-8 h-8 rounded-lg bg-emerald-600 text-white flex items-center justify-center shrink-0 mt-0.5">
            <i class="ph ph-chats-circle text-lg"></i>
          </div>
          <div class="space-y-2">
            <p class="text-sm font-semibold text-slate-800">
              Trong câu chuyện cổ tích Nghìn lẻ một đêm, chàng Alibaba đọc câu thần chú <em class="text-emerald-800 font-bold">"Vừng ơi, mở ra!"</em> thì cửa hang đá lập tức tự động mở ra. Ngày nay, con người đã chế tạo được những cỗ máy có thể nghe hiểu tiếng nói và làm được nhiều việc kì diệu.
            </p>
            <p class="text-sm text-slate-700">
              <strong>Câu hỏi thảo luận (SGK Trang 5):</strong> Trong các trường hợp sau đây, trường hợp nào là ứng dụng của Trí tuệ nhân tạo (AI)? Hãy bấm chọn để xem phân tích sư phạm của tác giả SGV:
            </p>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-3 pt-2" id="warmupOptions">
          <button onclick="checkWarmupOption('A')" class="p-4 rounded-xl border-2 border-slate-200 bg-white hover:border-emerald-500 text-left transition study-card">
            <div class="flex items-center justify-between mb-1">
              <span class="font-bold text-sm text-slate-800">A. Ấm đun nước tự ngắt điện</span>
              <span class="text-xs font-semibold px-2 py-0.5 rounded bg-slate-100 text-slate-600">Gia dụng</span>
            </div>
            <p class="text-xs text-slate-500">Cơ chế tự ngắt điện khi nước sôi của ấm đun nước gia đình.</p>
          </button>

          <button onclick="checkWarmupOption('B')" class="p-4 rounded-xl border-2 border-slate-200 bg-white hover:border-emerald-500 text-left transition study-card">
            <div class="flex items-center justify-between mb-1">
              <span class="font-bold text-sm text-slate-800">B. Máy tìm kiếm Google</span>
              <span class="text-xs font-semibold px-2 py-0.5 rounded bg-emerald-100 text-emerald-800">Phần mềm</span>
            </div>
            <p class="text-xs text-slate-500">Gợi ý từ khoá, phân tích ngữ nghĩa truy vấn và xếp hạng kết quả.</p>
          </button>

          <button onclick="checkWarmupOption('C')" class="p-4 rounded-xl border-2 border-slate-200 bg-white hover:border-emerald-500 text-left transition study-card">
            <div class="flex items-center justify-between mb-1">
              <span class="font-bold text-sm text-slate-800">C. Cửa tự động ở siêu thị</span>
              <span class="text-xs font-semibold px-2 py-0.5 rounded bg-slate-100 text-slate-600">Cảm biến</span>
            </div>
            <p class="text-xs text-slate-500">Cửa kính tự trượt mở sang hai bên khi có người bước đến gần.</p>
          </button>

          <button onclick="checkWarmupOption('D')" class="p-4 rounded-xl border-2 border-slate-200 bg-white hover:border-emerald-500 text-left transition study-card">
            <div class="flex items-center justify-between mb-1">
              <span class="font-bold text-sm text-slate-800">D. Guồng nước đồng quê</span>
              <span class="text-xs font-semibold px-2 py-0.5 rounded bg-slate-100 text-slate-600">Cơ học</span>
            </div>
            <p class="text-xs text-slate-500">Guồng nước quay liên tục để múc nước từ kênh dẫn lên ruộng đồng.</p>
          </button>
        </div>

        <div id="warmupFeedback" class="hidden p-4 rounded-xl text-xs md:text-sm leading-relaxed transition-all duration-300"></div>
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
          1. Khái niệm & 5 Đặc trưng AI
        </button>
        <button onclick="switchTheoryTab(2)" id="tabBtn2" class="px-4 py-2 rounded-lg text-xs md:text-sm font-semibold text-slate-600 hover:bg-slate-100 transition">
          2. Narrow AI vs General AI (AGI)
        </button>
        <button onclick="switchTheoryTab(3)" id="tabBtn3" class="px-4 py-2 rounded-lg text-xs md:text-sm font-semibold text-slate-600 hover:bg-slate-100 transition">
          3. AI vs Tự động hoá cơ học
        </button>
        <button onclick="switchTheoryTab(4)" id="tabBtn4" class="px-4 py-2 rounded-lg text-xs md:text-sm font-semibold text-slate-600 hover:bg-slate-100 transition">
          4. Cột mốc & Ứng dụng tiêu biểu
        </button>
      </div>

      <!-- TAB CONTENT 1: KHÁI NIỆM & 5 ĐẶC TRƯNG -->
      <div id="tabContent1" class="space-y-5">
        <div class="p-4 rounded-xl bg-emerald-50/80 border border-emerald-200">
          <h3 class="font-bold text-emerald-900 text-sm md:text-base flex items-center gap-2">
            <i class="ph ph-lightbulb text-amber-500 text-lg"></i>
            Khái niệm Trí tuệ nhân tạo (Theo Bách khoa toàn thư Britannica):
          </h3>
          <p class="text-xs md:text-sm text-emerald-800 mt-1 leading-relaxed">
            <strong>Trí tuệ nhân tạo (AI - Artificial Intelligence)</strong> là khả năng của máy tính có thể làm những công việc mang tính trí tuệ của con người như đọc chữ, hiểu tiếng nói, dịch thuật, lái xe hay khả năng học và ra quyết định.
          </p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-5 gap-4">
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2 study-card">
            <div class="w-8 h-8 rounded-lg bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-sm">1</div>
            <h4 class="font-bold text-slate-800 text-sm">Khả năng học (Learning)</h4>
            <p class="text-xs text-slate-600">Tích luỹ thông tin từ dữ liệu quá khứ và kinh nghiệm để tự điều chỉnh thuật toán, nâng cao độ chính xác.</p>
            <span class="inline-block px-2 py-0.5 rounded bg-emerald-100/60 text-emerald-800 text-[11px] font-medium">VD: Gợi ý TikTok, YouTube</span>
          </div>

          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2 study-card">
            <div class="w-8 h-8 rounded-lg bg-teal-100 text-teal-700 flex items-center justify-center font-bold text-sm">2</div>
            <h4 class="font-bold text-slate-800 text-sm">Khả năng suy luận (Reasoning)</h4>
            <p class="text-xs text-slate-600">Vận dụng các quy tắc logic và kho tri thức để suy diễn và đưa ra kết luận hoặc quyết định hợp lí.</p>
            <span class="inline-block px-2 py-0.5 rounded bg-teal-100/60 text-teal-800 text-[11px] font-medium">VD: Hệ chuyên gia y tế MYCIN</span>
          </div>

          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2 study-card">
            <div class="w-8 h-8 rounded-lg bg-blue-100 text-blue-700 flex items-center justify-center font-bold text-sm">3</div>
            <h4 class="font-bold text-slate-800 text-sm">Khả năng nhận thức (Perception)</h4>
            <p class="text-xs text-slate-600">Cảm nhận và thu nhận thông tin môi trường qua cảm biến (camera, lidar, micro) để giải mã tín hiệu.</p>
            <span class="inline-block px-2 py-0.5 rounded bg-blue-100/60 text-blue-800 text-[11px] font-medium">VD: Xe tự lái nhận diện biển báo</span>
          </div>

          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2 study-card">
            <div class="w-8 h-8 rounded-lg bg-indigo-100 text-indigo-700 flex items-center justify-center font-bold text-sm">4</div>
            <h4 class="font-bold text-slate-800 text-sm">Hiểu ngôn ngữ (Language)</h4>
            <p class="text-xs text-slate-600">Phân tích ngữ pháp, ngữ cảnh và sắc thái ngôn ngữ tự nhiên của con người để phản hồi trúng ý.</p>
            <span class="inline-block px-2 py-0.5 rounded bg-indigo-100/60 text-indigo-800 text-[11px] font-medium">VD: Google Dịch, Siri khẩu lệnh</span>
          </div>

          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2 study-card">
            <div class="w-8 h-8 rounded-lg bg-amber-100 text-amber-700 flex items-center justify-center font-bold text-sm">5</div>
            <h4 class="font-bold text-slate-800 text-sm">Giải quyết vấn đề (Solving)</h4>
            <p class="text-xs text-slate-600">Tìm kiếm giải pháp tối ưu hoặc hành động thích hợp trong những tình huống phức tạp, chưa biết trước.</p>
            <span class="inline-block px-2 py-0.5 rounded bg-amber-100/60 text-amber-800 text-[11px] font-medium">VD: AlphaGo chơi cờ vây</span>
          </div>
        </div>
      </div>

      <!-- TAB CONTENT 2: NARROW AI VS AGI -->
      <div id="tabContent2" class="hidden space-y-5">
        <div class="overflow-x-auto rounded-xl border border-slate-200">
          <table class="w-full text-left text-xs md:text-sm">
            <thead class="bg-slate-100 text-slate-700 font-bold border-b border-slate-200">
              <tr>
                <th class="p-3">Tiêu chí so sánh</th>
                <th class="p-3 text-emerald-800">Trí tuệ nhân tạo hẹp (Narrow AI / Weak AI)</th>
                <th class="p-3 text-teal-800">Trí tuệ nhân tạo tổng quát (General AI / AGI)</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-200 text-slate-600">
              <tr>
                <td class="p-3 font-semibold text-slate-800">Mục tiêu thiết kế</td>
                <td class="p-3">Xây dựng và huấn luyện chuyên biệt để giải quyết một nhiệm vụ cụ thể duy nhất.</td>
                <td class="p-3">Có trí tuệ toàn diện tương đương con người, tự học và làm được đa dạng mọi lĩnh vực.</td>
              </tr>
              <tr>
                <td class="p-3 font-semibold text-slate-800">Khả năng chuyển giao</td>
                <td class="p-3">Không thể tự chuyển giao tri thức (AI đánh cờ giỏi không thể tự viết bài văn hay lái xe).</td>
                <td class="p-3">Linh hoạt thích ứng, chuyển giao kiến thức từ lĩnh vực này sang lĩnh vực khác dễ dàng.</td>
              </tr>
              <tr>
                <td class="p-3 font-semibold text-slate-800">Thực trạng thế giới</td>
                <td class="p-3 font-bold text-emerald-700">Toàn bộ các hệ thống AI đang ứng dụng hiện nay đều thuộc loại này.</td>
                <td class="p-3 font-bold text-amber-700">Hiện vẫn là khát vọng nghiên cứu dài hạn, chưa có cỗ máy nào đạt được.</td>
              </tr>
              <tr>
                <td class="p-3 font-semibold text-slate-800">Ví dụ tiêu biểu</td>
                <td class="p-3">Face ID, Google Translate, AlphaGo, xe tự lái Tesla, bộ lọc thư rác Spam.</td>
                <td class="p-3">Các robot viễn tưởng như Jarvis (Iron Man), Skynet, cỗ máy tự nhận thức có ý thức riêng.</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- TAB CONTENT 3: AI VS TỰ ĐỘNG HOÁ CƠ HỌC -->
      <div id="tabContent3" class="hidden space-y-5">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div class="p-5 rounded-xl bg-amber-50/70 border border-amber-200 space-y-3">
            <div class="flex items-center gap-2 text-amber-900 font-bold text-sm">
              <i class="ph ph-wrench text-lg"></i>
              <span>Tự động hoá cơ học truyền thống (KHÔNG PHẢI AI)</span>
            </div>
            <ul class="text-xs md:text-sm text-slate-700 space-y-2 list-disc list-inside">
              <li>Hoạt động dựa trên quy luật vật lí đơn thuần (nhiệt độ, trọng lực, dòng chảy) hoặc mạch điện tử có ngưỡng kích hoạt cứng.</li>
              <li><strong>Ấm đun nước:</strong> Rơ-le nhiệt (thanh kim loại kép) cong lại khi nước sôi 100°C làm đứt mạch điện cơ học. Không hề có dữ liệu hay khả năng học hỏi.</li>
              <li><strong>Cửa siêu thị:</strong> Cảm biến hồng ngoại phát hiện có vật chắn tia sáng thì bật mô tơ kéo cửa mở. Không nhận biết ai đi qua, không thể phân biệt người quen hay người lạ.</li>
              <li><strong>Guồng nước:</strong> Vận hành nhờ lực đẩy của dòng chảy tự nhiên.</li>
            </ul>
          </div>

          <div class="p-5 rounded-xl bg-emerald-50/70 border border-emerald-200 space-y-3">
            <div class="flex items-center gap-2 text-emerald-900 font-bold text-sm">
              <i class="ph ph-brain text-lg"></i>
              <span>Hệ thống Trí tuệ nhân tạo (AI đích thực)</span>
            </div>
            <ul class="text-xs md:text-sm text-slate-700 space-y-2 list-disc list-inside">
              <li>Bắt buộc phải có sự kết hợp ở các mức độ khác nhau của 5 đặc trưng: Học, Suy luận, Nhận thức, Hiểu ngôn ngữ, Giải quyết vấn đề.</li>
              <li><strong>Học máy từ dữ liệu:</strong> Càng xử lí nhiều dữ liệu thì độ chính xác và thông minh càng tăng dần theo thời gian.</li>
              <li><strong>Thích ứng linh hoạt:</strong> Xử lí được các tình huống mới lạ chưa từng được lập trình thủ công trước đó.</li>
              <li><strong>Google Search:</strong> Sử dụng AI để hiểu đúng ngữ cảnh ý định tìm kiếm, sửa lỗi gõ sai và cá nhân hoá kết quả cho từng người.</li>
            </ul>
          </div>
        </div>
      </div>

      <!-- TAB CONTENT 4: CỘT MỐC & ỨNG DỤNG -->
      <div id="tabContent4" class="hidden space-y-5">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <span class="text-xs font-bold text-emerald-700 uppercase tracking-wider">Cột mốc lịch sử 1950 - 1956</span>
            <h4 class="font-bold text-slate-800 text-sm">Phép thử Turing & Hội thảo Dartmouth</h4>
            <p class="text-xs text-slate-600">
              Năm 1950, Alan Turing đề xuất phép thử Turing để xác định trí thông minh máy tính. Năm 1956, John McCarthy chính thức đặt ra thuật ngữ "Artificial Intelligence" tại hội thảo trường Đại học Dartmouth (Mỹ).
            </p>
          </div>

          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <span class="text-xs font-bold text-emerald-700 uppercase tracking-wider">Hệ chuyên gia y tế 1972</span>
            <h4 class="font-bold text-slate-800 text-sm">MYCIN - Stanford University</h4>
            <p class="text-xs text-slate-600">
              Sử dụng hơn 600 luật suy diễn chuyên gia để chẩn đoán vi khuẩn gây nhiễm trùng máu và đề xuất liều lượng kháng sinh chính xác theo thể trạng bệnh nhân.
            </p>
          </div>

          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <span class="text-xs font-bold text-emerald-700 uppercase tracking-wider">Robot hình người 1986</span>
            <h4 class="font-bold text-slate-800 text-sm">Asimo (Honda) & Hậu duệ hiện đại</h4>
            <p class="text-xs text-slate-600">
              Robot dạng người tiên phong di chuyển linh hoạt bằng 2 chân, leo cầu thang, nhận diện khuôn mặt và cử chỉ; mở đường cho robot Atlas (Boston Dynamics) và Optimus (Tesla).
            </p>
          </div>

          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <span class="text-xs font-bold text-emerald-700 uppercase tracking-wider">Đời sống đương đại</span>
            <h4 class="font-bold text-slate-800 text-sm">Google Dịch, Face ID, OCR & Trợ lí ảo</h4>
            <p class="text-xs text-slate-600">
              Dịch máy sâu hơn 100 ngôn ngữ, camera 3D Face ID tự học biến đổi khuôn mặt, số hoá chữ viết tay OCR và các trợ lí ảo Siri, Alexa nghe hiểu ngôn ngữ đời thường.
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 4: SANDBOX THỰC HÀNH ẢO (VIRTUAL LAB) -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">4</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Sandbox Thực hành ảo: AI Vision & Bộ phân loại tương tác</h2>
          <p class="text-xs text-slate-500">Mô phỏng mạng nơ-ron nhận diện chữ số viết tay và bộ phân tích đặc trưng AI trực quan</p>
        </div>
      </div>

      <!-- LAB 1: AI DIGIT CLASSIFIER -->
      <div class="bg-slate-900 text-slate-100 rounded-xl p-6 space-y-6">
        <div class="flex flex-wrap items-center justify-between gap-3 border-b border-slate-800 pb-4">
          <div>
            <h3 class="text-base font-bold text-emerald-400 flex items-center gap-2">
              <i class="ph ph-hand-eye text-xl"></i>
              Phòng thực hành 1: Trình giả lập Nhận dạng Chữ số viết tay (AI OCR Playground)
            </h3>
            <p class="text-xs text-slate-400 mt-1">Dùng chuột hoặc ngón tay vẽ một chữ số (từ 0 đến 9) lên khung vẽ bên dưới để xem AI trích xuất đặc trưng và dự đoán:</p>
          </div>
          <div class="flex items-center gap-2">
            <button onclick="loadSampleDigit(0)" class="px-2.5 py-1 rounded bg-slate-800 hover:bg-slate-700 text-xs font-medium text-slate-300">Mẫu số 0</button>
            <button onclick="loadSampleDigit(1)" class="px-2.5 py-1 rounded bg-slate-800 hover:bg-slate-700 text-xs font-medium text-slate-300">Mẫu số 1</button>
            <button onclick="loadSampleDigit(7)" class="px-2.5 py-1 rounded bg-slate-800 hover:bg-slate-700 text-xs font-medium text-slate-300">Mẫu số 7</button>
            <button onclick="loadSampleDigit(8)" class="px-2.5 py-1 rounded bg-slate-800 hover:bg-slate-700 text-xs font-medium text-slate-300">Mẫu số 8</button>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-12 gap-6 items-center">
          <!-- CANVAS COLUMN -->
          <div class="md:col-span-5 flex flex-col items-center space-y-3">
            <div class="relative bg-slate-950 p-2 rounded-xl border-2 border-emerald-500/40 shadow-inner">
              <canvas id="ocrCanvas" width="224" height="224" class="bg-black rounded-lg cursor-crosshair touch-none"></canvas>
              <div class="absolute bottom-3 right-3 text-[10px] text-slate-500 font-mono">14x14 Grid</div>
            </div>
            <div class="flex gap-2">
              <button onclick="predictDigit()" class="px-4 py-2 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white font-bold text-xs flex items-center gap-1.5 transition">
                <i class="ph ph-sparkle text-base"></i>
                <span>Nhận dạng ngay</span>
              </button>
              <button onclick="clearCanvas()" class="px-3 py-2 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 font-semibold text-xs flex items-center gap-1 transition">
                <i class="ph ph-trash text-base"></i>
                <span>Xoá khung</span>
              </button>
            </div>
          </div>

          <!-- PREDICTION RESULTS COLUMN -->
          <div class="md:col-span-7 bg-slate-950 p-5 rounded-xl border border-slate-800 space-y-4">
            <div class="flex items-center justify-between border-b border-slate-800 pb-2">
              <span class="text-xs text-slate-400 font-mono">XÁC SUẤT DỰ ĐOÁN MẠNG NƠ-RON</span>
              <span id="predictedBadge" class="px-2.5 py-0.5 rounded text-xs font-bold bg-emerald-950 text-emerald-400 border border-emerald-500/30">Chờ nhận dạng...</span>
            </div>

            <!-- 10 DIGIT BARS -->
            <div class="grid grid-cols-2 gap-x-4 gap-y-1.5 text-xs font-mono" id="probBars">
              <!-- Rendered via JS -->
            </div>

            <!-- EXPLANATION OF 5 CHARACTERISTICS -->
            <div class="pt-3 border-t border-slate-800/80 text-xs text-slate-400 space-y-1">
              <div class="font-bold text-emerald-400 flex items-center gap-1">
                <i class="ph ph-check-circle"></i>
                5 Đặc trưng AI biểu hiện trong quy trình OCR trên:
              </div>
              <p>• <strong>Nhận thức:</strong> Quét toạ độ pixel từ canvas chuyển thành ma trận nhị phân 14x14.</p>
              <p>• <strong>Học hỏi:</strong> Sử dụng bộ trọng số đối xứng, mật độ điểm và phân bố tâm khối.</p>
              <p>• <strong>Suy luận & Giải quyết:</strong> Tính hàm kích hoạt Softmax để phân loại ra chữ số có độ tin cậy cao nhất.</p>
            </div>
          </div>
        </div>
      </div>

      <!-- LAB 2: TURING & AI CLASSIFIER MATRIX -->
      <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-4">
        <div class="flex items-center justify-between">
          <h3 class="text-sm md:text-base font-bold text-slate-800 flex items-center gap-2">
            <i class="ph ph-test-tube text-teal-600 text-lg"></i>
            Phòng thực hành 2: Bộ chẩn đoán Ma trận Đặc trưng AI & Phép thử Turing
          </h3>
          <span class="text-xs text-slate-500">Bấm chọn một thiết bị để kiểm tra 5 tiêu chí:</span>
        </div>

        <div class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-6 gap-2" id="scenarioButtons">
          <button onclick="diagnoseScenario(0)" class="p-2 rounded-lg text-xs font-semibold bg-emerald-100 text-emerald-900 border border-emerald-300 text-center">Ấm đun nước</button>
          <button onclick="diagnoseScenario(1)" class="p-2 rounded-lg text-xs font-semibold bg-white text-slate-700 border border-slate-200 hover:bg-slate-100 text-center">Cửa siêu thị</button>
          <button onclick="diagnoseScenario(2)" class="p-2 rounded-lg text-xs font-semibold bg-white text-slate-700 border border-slate-200 hover:bg-slate-100 text-center">Google Search</button>
          <button onclick="diagnoseScenario(3)" class="p-2 rounded-lg text-xs font-semibold bg-white text-slate-700 border border-slate-200 hover:bg-slate-100 text-center">Xe Tesla tự lái</button>
          <button onclick="diagnoseScenario(4)" class="p-2 rounded-lg text-xs font-semibold bg-white text-slate-700 border border-slate-200 hover:bg-slate-100 text-center">AI Đánh cờ vua</button>
          <button onclick="diagnoseScenario(5)" class="p-2 rounded-lg text-xs font-semibold bg-white text-slate-700 border border-slate-200 hover:bg-slate-100 text-center">Trợ lí ảo Siri</button>
        </div>

        <div id="scenarioResultBox" class="p-4 rounded-xl bg-white border border-slate-200 space-y-3">
          <!-- Rendered via JS -->
        </div>
      </div>
    </section>

    <!-- SECTION 5: HOẠT ĐỘNG LUYỆN TẬP (SGK TRANG 8) -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">5</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Hoạt động luyện tập: Mổ xẻ 5 năng lực của Dịch máy & Trợ lí ảo</h2>
          <p class="text-xs text-slate-500">Bài tập Luyện tập trọng tâm (SGK Tin học 12 Trang 8 & SGV Trang 22 - 24)</p>
        </div>
      </div>

      <div class="overflow-x-auto rounded-xl border border-slate-200">
        <table class="w-full text-left text-xs md:text-sm">
          <thead class="bg-emerald-800 text-white font-bold">
            <tr>
              <th class="p-3 w-1/5">Năng lực trí tuệ</th>
              <th class="p-3 w-2/5">Biểu hiện ở Phần mềm Dịch máy (Google Translate)</th>
              <th class="p-3 w-2/5">Biểu hiện ở Trợ lí ảo (Siri, Alexa, Google)</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-slate-200 text-slate-700">
            <tr class="hover:bg-slate-50 transition">
              <td class="p-3 font-bold text-emerald-900 bg-emerald-50/40">1. Khả năng Học (Learning)</td>
              <td class="p-3">Thuật toán học máy (Machine Learning) học từ hàng tỉ cặp câu song ngữ đối chiếu trên mạng để cải thiện độ tự nhiên của bản dịch.</td>
              <td class="p-3">Học từ các tương tác, thói quen sinh hoạt và lịch sử tìm kiếm của người dùng để đưa ra câu trả lời cá nhân hoá ngày càng chuẩn xác.</td>
            </tr>
            <tr class="hover:bg-slate-50 transition">
              <td class="p-3 font-bold text-teal-900 bg-teal-50/40">2. Khả năng Suy luận (Reasoning)</td>
              <td class="p-3">Xác định mối quan hệ ngữ pháp và ngữ nghĩa giữa các từ trong ngữ cảnh toàn câu để lựa chọn nghĩa dịch đúng nhất.</td>
              <td class="p-3">Suy luận ý định thực sự của người dùng từ các câu nói ngắn gọn hoặc ngập ngừng để đưa ra phản hồi hợp lí.</td>
            </tr>
            <tr class="hover:bg-slate-50 transition">
              <td class="p-3 font-bold text-blue-900 bg-blue-50/40">3. Khả năng Nhận thức (Perception)</td>
              <td class="p-3">Nhận thức văn bản trực tiếp từ tệp chữ, hình ảnh chụp camera hoặc âm thanh tiếng nói người bản xứ.</td>
              <td class="p-3">Cảm nhận môi trường âm thanh, nhận diện tiếng nói (Speech-to-Text) và phân biệt giọng chủ nhân với tiếng ồn xung quanh.</td>
            </tr>
            <tr class="hover:bg-slate-50 transition">
              <td class="p-3 font-bold text-indigo-900 bg-indigo-50/40">4. Hiểu ngôn ngữ tự nhiên</td>
              <td class="p-3">Phân tích cú pháp, thành ngữ, sắc thái biểu cảm phong phú để chuyển thể chính xác giữa hai hệ thống ngôn ngữ.</td>
              <td class="p-3">Hiểu các câu thoại tự nhiên của con người bằng ngôn ngữ đời thường (ví dụ: "Mai đi học có cần mang áo mưa không?").</td>
            </tr>
            <tr class="hover:bg-slate-50 transition">
              <td class="p-3 font-bold text-amber-900 bg-amber-50/40">5. Giải quyết vấn đề</td>
              <td class="p-3">Xử lí linh hoạt những tình huống dịch thuật mơ hồ, cấu trúc câu phức hoặc các từ ngữ chuyên ngành hẹp.</td>
              <td class="p-3">Tự động kết nối chuỗi hành động phối hợp: mở bản đồ dẫn đường, gọi điện thoại, hẹn giờ báo thức và điều khiển nhà thông minh.</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <!-- SECTION 6: VẬN DỤNG THỰC TẾ & ĐẠO ĐỨC AI -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">6</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Vận dụng thực tế & Đạo đức sử dụng AI</h2>
          <p class="text-xs text-slate-500">Liên hệ thực tiễn và xây dựng văn hoá ứng xử số trong kỷ nguyên trí tuệ nhân tạo</p>
        </div>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-800 text-sm md:text-base flex items-center gap-2 text-emerald-700">
            <i class="ph ph-device-mobile text-lg"></i>
            Dự án nhỏ: Khảo sát Trợ lí ảo trên điện thoại
          </h3>
          <p class="text-xs md:text-sm text-slate-600 leading-relaxed">
            Học sinh thử nghiệm kích hoạt trợ lí ảo có sẵn (Google Assistant, Siri) và thực hiện 3 nhóm câu lệnh:
          </p>
          <div class="space-y-1.5 text-xs text-slate-700">
            <p><strong>1. Tra cứu thông tin:</strong> "Hôm nay thời tiết Hà Nội thế nào?", "Đỉnh Fansipan cao bao nhiêu mét?"</p>
            <p><strong>2. Yêu cầu tác vụ:</strong> "Đặt báo thức lúc 6 giờ sáng mai", "Mở ứng dụng YouTube"</p>
            <p><strong>3. Giao tiếp hài hước:</strong> "Kể cho tôi nghe một câu chuyện cười", "Bạn có biết làm thơ không?"</p>
          </div>
          <p class="text-xs text-emerald-700 font-semibold pt-1">
            → Ghi lại kết quả và chỉ ra trợ lí ảo đã vận dụng đặc trưng Nhận thức và Hiểu ngôn ngữ như thế nào.
          </p>
        </div>

        <div class="p-5 rounded-xl bg-amber-50/70 border border-amber-200 space-y-3">
          <h3 class="font-bold text-amber-900 text-sm md:text-base flex items-center gap-2">
            <i class="ph ph-scales text-lg"></i>
            Góc suy ngẫm: Đạo đức & Trách nhiệm số
          </h3>
          <p class="text-xs md:text-sm text-slate-700 leading-relaxed">
            AI mang lại sức mạnh to lớn, nhưng học sinh cần tuân thủ 3 nguyên tắc vàng:
          </p>
          <ul class="text-xs md:text-sm text-slate-700 space-y-2 list-disc list-inside">
            <li><strong>Liêm chính học thuật:</strong> Coi AI là trợ lí hỗ trợ tìm kiếm ý tưởng và gợi ý tư duy, tuyệt đối không sao chép nguyên văn bài làm của AI nộp cho thầy cô.</li>
            <li><strong>Kiểm chứng thông tin:</strong> AI hẹp vẫn có hiện tượng "ảo giác" (hallucination) tạo ra thông tin sai lệch. Luôn đối chiếu với SGK và nguồn chính thống.</li>
            <li><strong>Bảo vệ dữ liệu cá nhân:</strong> Không cung cấp mật khẩu, thông tin tài khoản ngân hàng hoặc dữ liệu đời tư nhạy cảm cho các chatbot AI công cộng.</li>
          </ul>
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
            <strong>Câu 1:</strong> Theo Bách khoa toàn thư Britannica, khái niệm Trí tuệ nhân tạo (AI) được định nghĩa là gì?
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs md:text-sm">
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc1" value="A" class="text-emerald-600 focus:ring-emerald-500">
              <span>A. Khả năng máy tính tự động ngắt nguồn điện khi đạt ngưỡng nhiệt.</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc1" value="B" class="text-emerald-600 focus:ring-emerald-500">
              <span>B. Khả năng máy tính có thể làm những công việc mang tính trí tuệ của con người.</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc1" value="C" class="text-emerald-600 focus:ring-emerald-500">
              <span>C. Khả năng máy tính xử lí các phép toán số học nhanh hơn con người.</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc1" value="D" class="text-emerald-600 focus:ring-emerald-500">
              <span>D. Phần mềm ứng dụng văn phòng giúp soạn thảo và in ấn tài liệu.</span>
            </label>
          </div>
        </div>

        <!-- MC 2 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50 space-y-3">
          <p class="text-sm font-semibold text-slate-800">
            <strong>Câu 2:</strong> Hệ thống AI nào dưới đây là một trong những hệ chuyên gia y tế thành công sớm nhất (1972) với hơn 600 luật suy diễn?
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs md:text-sm">
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc2" value="A" class="text-emerald-600 focus:ring-emerald-500">
              <span>A. AlphaGo</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc2" value="B" class="text-emerald-600 focus:ring-emerald-500">
              <span>B. Deep Blue</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc2" value="C" class="text-emerald-600 focus:ring-emerald-500">
              <span>C. MYCIN</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc2" value="D" class="text-emerald-600 focus:ring-emerald-500">
              <span>D. Asimo</span>
            </label>
          </div>
        </div>

        <!-- MC 3 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50 space-y-3">
          <p class="text-sm font-semibold text-slate-800">
            <strong>Câu 3:</strong> Phát biểu nào sau đây là ĐÚNG về Trí tuệ nhân tạo hẹp (Narrow AI)?
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs md:text-sm">
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc3" value="A" class="text-emerald-600 focus:ring-emerald-500">
              <span>A. Đã có ý thức và cảm xúc giống hệt bộ não con người.</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc3" value="B" class="text-emerald-600 focus:ring-emerald-500">
              <span>B. Toàn bộ các hệ thống AI ứng dụng hiện nay trên thế giới đều thuộc loại này.</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc3" value="C" class="text-emerald-600 focus:ring-emerald-500">
              <span>C. Có thể tự chuyển giao tri thức từ chơi cờ sang lái xe mà không cần nạp dữ liệu.</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc3" value="D" class="text-emerald-600 focus:ring-emerald-500">
              <span>D. Là mục tiêu viễn tưởng chỉ có trong các bộ phim khoa học.</span>
            </label>
          </div>
        </div>

        <!-- MC 4 -->
        <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50 space-y-3">
          <p class="text-sm font-semibold text-slate-800">
            <strong>Câu 4:</strong> Điểm khác biệt CỐT LÕI giữa ứng dụng AI và thiết bị tự động hoá cơ học (như ấm nước tự ngắt) là gì?
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs md:text-sm">
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc4" value="A" class="text-emerald-600 focus:ring-emerald-500">
              <span>A. Ứng dụng AI dùng nguồn điện xoay chiều 220V còn thiết bị cơ học dùng pin.</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc4" value="B" class="text-emerald-600 focus:ring-emerald-500">
              <span>B. Ứng dụng AI luôn được lắp ráp trong vỏ kim loại sáng bóng.</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc4" value="C" class="text-emerald-600 focus:ring-emerald-500">
              <span>C. Ứng dụng AI có khả năng học từ dữ liệu, nhận thức và suy luận logic để thích ứng.</span>
            </label>
            <label class="flex items-center gap-2.5 p-3 rounded-lg border border-slate-200 bg-white hover:bg-slate-50 cursor-pointer">
              <input type="radio" name="mc4" value="D" class="text-emerald-600 focus:ring-emerald-500">
              <span>D. Thiết bị tự động hoá cơ học không có nút bật tắt nguồn vật lí.</span>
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
            <strong>Câu 1:</strong> Xét các nhận định sau về các đặc trưng cơ bản của Trí tuệ nhân tạo (AI):
          </p>
          <div class="space-y-2 text-xs md:text-sm">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>a) Khả năng học là việc tích luỹ thông tin từ dữ liệu để tự điều chỉnh hành vi.</span>
              <div class="flex gap-4">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf1_a" value="T"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf1_a" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>b) Mọi hệ thống máy móc có lắp cảm biến chuyển động đều được coi là có Trí tuệ nhân tạo.</span>
              <div class="flex gap-4">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf1_b" value="T"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf1_b" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>c) Khả năng hiểu ngôn ngữ giúp AI hiểu được ngữ cảnh và câu từ tự nhiên của con người.</span>
              <div class="flex gap-4">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf1_c" value="T"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf1_c" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>d) Một phần mềm AI bắt buộc phải có đầy đủ đồng thời cả 5 đặc trưng trí tuệ ở mức hoàn hảo tuyệt đối.</span>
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
            <strong>Câu 2:</strong> Xét các nhận định sau về các ứng dụng thực tế của AI:
          </p>
          <div class="space-y-2 text-xs md:text-sm">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>a) Phần mềm dịch máy tự động (Google Translate) và kiểm tra chính tả là các ứng dụng của AI.</span>
              <div class="flex gap-4">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf2_a" value="T"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf2_a" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>b) Robot Asimo của hãng Honda (1986) có khả năng di chuyển bằng hai chân và nhận diện cử chỉ.</span>
              <div class="flex gap-4">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf2_a" value="T"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf2_b" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>c) Cửa ra vào trượt tự động tại các siêu thị hiện nay là một ứng dụng tiêu biểu của AI tổng quát (AGI).</span>
              <div class="flex gap-4">
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf2_c" value="T"> Đúng</label>
                <label class="flex items-center gap-1 cursor-pointer"><input type="radio" name="tf2_c" value="F"> Sai</label>
              </div>
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-white border border-slate-200">
              <span>d) Công nghệ nhận dạng khuôn mặt Face ID có khả năng học hỏi sự thay đổi khuôn mặt theo thời gian của chủ nhân.</span>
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
          <span>Phần 3: Ghép nối đặc trưng & Điền khuyết thuật ngữ</span>
        </div>

        <!-- MATCHING -->
        <div class="p-4 rounded-xl border border-slate-200 bg-slate-50/50 space-y-3">
          <p class="text-sm font-semibold text-slate-800">
            <strong>Bài tập ghép cặp:</strong> Bấm chọn 1 đặc trưng ở cột Trái, sau đó bấm chọn 1 ví dụ tương ứng ở cột Phải để nối cặp:
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs md:text-sm">
            <div class="space-y-2" id="matchLeftCols">
              <button onclick="handleMatchLeft(0)" id="mLeft0" class="w-full p-2.5 rounded-lg border-2 border-slate-200 bg-white text-left font-semibold hover:border-emerald-500 transition">1. Khả năng Học (Learning)</button>
              <button onclick="handleMatchLeft(1)" id="mLeft1" class="w-full p-2.5 rounded-lg border-2 border-slate-200 bg-white text-left font-semibold hover:border-emerald-500 transition">2. Khả năng Suy luận (Reasoning)</button>
              <button onclick="handleMatchLeft(2)" id="mLeft2" class="w-full p-2.5 rounded-lg border-2 border-slate-200 bg-white text-left font-semibold hover:border-emerald-500 transition">3. Khả năng Nhận thức (Perception)</button>
              <button onclick="handleMatchLeft(3)" id="mLeft3" class="w-full p-2.5 rounded-lg border-2 border-slate-200 bg-white text-left font-semibold hover:border-emerald-500 transition">4. Hiểu ngôn ngữ tự nhiên</button>
            </div>
            <div class="space-y-2" id="matchRightCols">
              <button onclick="handleMatchRight(1)" id="mRight1" class="w-full p-2.5 rounded-lg border-2 border-slate-200 bg-white text-left hover:border-emerald-500 transition">B. Vận dụng 600 quy tắc chuyên gia chẩn đoán bệnh nhiễm trùng (MYCIN)</button>
              <button onclick="handleMatchRight(3)" id="mRight3" class="w-full p-2.5 rounded-lg border-2 border-slate-200 bg-white text-left hover:border-emerald-500 transition">D. Google Dịch hiểu ngữ pháp, ngữ cảnh để chuyển đổi ngôn ngữ trôi chảy</button>
              <button onclick="handleMatchRight(0)" id="mRight0" class="w-full p-2.5 rounded-lg border-2 border-slate-200 bg-white text-left hover:border-emerald-500 transition">A. Thuật toán YouTube tích luỹ lịch sử xem để gợi ý video ngày càng đúng gu</button>
              <button onclick="handleMatchRight(2)" id="mRight2" class="w-full p-2.5 rounded-lg border-2 border-slate-200 bg-white text-left hover:border-emerald-500 transition">C. Camera quét 3D TrueDepth chiếu hàng chục ngàn tia để nhận dạng Face ID</button>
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
              1. Toàn bộ các hệ thống AI đang ứng dụng trên thế giới hiện nay đều thuộc phạm trù Trí tuệ nhân tạo <input type="text" id="blank1" class="blank-input" placeholder="(nhập từ)"> (Narrow AI).
            </p>
            <p>
              2. Trí tuệ nhân tạo <input type="text" id="blank2" class="blank-input" placeholder="(nhập từ)"> (AGI) là cỗ máy giả định có năng lực trí tuệ toàn diện tương đương con người.
            </p>
            <p>
              3. Năm 1950, nhà toán học Alan Turing đã đề xuất Phép thử <input type="text" id="blank3" class="blank-input" placeholder="(nhập từ)"> để đánh giá trí thông minh của máy tính.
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

    <!-- SECTION 8: HƯỚNG DẪN GIẢI TOÀN BỘ CÂU HỎI SGK / SGV (COLLAPSIBLE TOGGLES) -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">8</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Đáp án tác giả & Hướng dẫn giải chi tiết toàn bộ câu hỏi SGK / SGV</h2>
          <p class="text-xs text-slate-500">Chuẩn tài liệu Sách giáo viên (SGV) có nút bấm toggle ẩn/hiện lời giải thuận tiện cho tự học</p>
        </div>
      </div>

      <div class="space-y-4">
        <!-- ITEM 1 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt1_1')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Hoạt động Khởi động (SGK Trang 5) - Phân biệt Ấm nước, Google Search, Cửa siêu thị, Guồng nước
            </span>
            <i id="icon_sbt1_1" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt1_1" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đáp án tác giả chuẩn:</strong> Chỉ có trường hợp <strong>B (Máy tìm kiếm Google)</strong> là ứng dụng của AI.</p>
            <p><strong>Phân tích sư phạm chuyên sâu của tác giả SGV (Trang 21):</strong></p>
            <ul class="list-disc list-inside space-y-1 text-slate-600">
              <li><strong>Trường hợp A (Ấm đun nước):</strong> Cơ chế tự ngắt điện thuần tuý dựa trên nguyên tắc dãn nở nhiệt của rơ-le nhiệt (thanh song kim). Khi nước sôi, rơ-le bị uốn cong cơ học và cắt mạch điện. Hoàn toàn không có dữ liệu hay tư duy.</li>
              <li><strong>Trường hợp B (Google Search):</strong> Sử dụng Học máy (Machine Learning) để cải thiện độ chính xác, Xử lí ngôn ngữ tự nhiên (NLP) để hiểu ý nghĩa truy vấn và mạng nơ-ron để cá nhân hoá kết quả tìm kiếm.</li>
              <li><strong>Trường hợp C (Cửa tự động siêu thị):</strong> Chỉ sử dụng cảm biến quang/hồng ngoại hoặc radar để phát hiện chuyển động chắn tia sáng rồi kéo cửa mở. Đây là tự động hoá đơn thuần, không thể nhận biết ai đi qua hay học hỏi. (Nếu có tích hợp camera Face ID thì phần Face ID mới là AI).</li>
              <li><strong>Trường hợp D (Guồng nước):</strong> Hoàn toàn do động lực học dòng chảy của nước làm quay bánh xe cơ học.</li>
            </ul>
          </div>
        </div>

        <!-- ITEM 2 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt1_2')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Câu hỏi 1 Hộp xanh (SGK Trang 7) - 5 Đặc trưng cơ bản của AI
            </span>
            <i id="icon_sbt1_2" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt1_2" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đề bài:</strong> Những đặc trưng của AI được thể hiện qua các khả năng nào?</p>
            <p><strong>Đáp án tác giả chuẩn (SGV Trang 21):</strong> Đặc trưng của AI được thể hiện qua 5 khả năng cốt lõi:</p>
            <ol class="list-decimal list-inside space-y-1 text-slate-600">
              <li><strong>Khả năng học (Learning):</strong> Nắm bắt thông tin từ dữ liệu để điều chỉnh hành vi.</li>
              <li><strong>Khả năng suy luận (Reasoning):</strong> Vận dụng logic và tri thức để đưa ra kết luận hoặc quyết định.</li>
              <li><strong>Khả năng nhận thức (Perception):</strong> Cảm nhận môi trường qua các cảm biến (camera, radar, micro).</li>
              <li><strong>Khả năng hiểu ngôn ngữ (Language understanding):</strong> Phân tích và hiểu ngữ nghĩa của ngôn ngữ tự nhiên con người.</li>
              <li><strong>Khả năng giải quyết vấn đề (Problem solving):</strong> Tìm kiếm giải pháp trong các tình huống phức tạp.</li>
            </ol>
          </div>
        </div>

        <!-- ITEM 3 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt1_3')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Câu hỏi 2 Hộp xanh (SGK Trang 7) - Dịch máy và kiểm tra lỗi chính tả có phải AI?
            </span>
            <i id="icon_sbt1_3" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt1_3" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đề bài:</strong> Các phần mềm dịch tự động hay phần mềm kiểm tra lỗi chính tả có phải là ứng dụng AI hay không? Giải thích.</p>
            <p><strong>Đáp án tác giả chuẩn (SGV Trang 21 - 22):</strong> Có, các phần mềm dịch máy và kiểm tra lỗi chính tả đều là các ứng dụng của AI.</p>
            <p><strong>Giải thích:</strong> Vì chúng thực hiện các nhiệm vụ đòi hỏi trí thông minh con người:</p>
            <ul class="list-disc list-inside space-y-1 text-slate-600">
              <li><strong>Dịch máy:</strong> Tự động chuyển đổi văn bản giữa hai ngôn ngữ, đòi hỏi sự hiểu biết về ngữ pháp, từ vựng, ngữ cảnh (hiểu ngôn ngữ), suy luận logic và khả năng học từ dữ liệu song ngữ.</li>
              <li><strong>Kiểm tra lỗi chính tả:</strong> Tự động phát hiện và đề xuất sửa lỗi từ ngữ trong câu, đòi hỏi hiểu biết ngữ pháp, nhận thức mẫu từ và phân tích ngữ cảnh văn bản.</li>
            </ul>
          </div>
        </div>

        <!-- ITEM 4 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt1_4')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Câu hỏi 1 Hộp xanh (SGK Trang 8) - Phân tích đặc trưng AI trong Face ID
            </span>
            <i id="icon_sbt1_4" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt1_4" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đề bài:</strong> Em hãy nêu một ứng dụng AI mà em biết và cho biết ứng dụng đó có những đặc trưng nào của AI?</p>
            <p><strong>Ví dụ phân tích:</strong> Hệ thống nhận dạng khuôn mặt (Face ID trên điện thoại thông minh):</p>
            <ul class="list-disc list-inside space-y-1 text-slate-600">
              <li><strong>Đặc trưng Nhận thức:</strong> Camera TrueDepth chiếu hàng chục ngàn điểm hồng ngoại để quét hình ảnh chiều sâu 3D khuôn mặt.</li>
              <li><strong>Đặc trưng Khả năng học:</strong> Mạng nơ-ron học sự biến đổi tự nhiên của khuôn mặt theo thời gian (khi chủ nhân đeo kính, trang điểm, thay đổi kiểu tóc, mọc râu hoặc già đi).</li>
              <li><strong>Đặc trưng Suy luận & Giải quyết vấn đề:</strong> So sánh dữ liệu quét hiện tại với mẫu gốc đã mã hoá an toàn để ra quyết định mở khoá chỉ trong phần nghìn giây.</li>
            </ul>
          </div>
        </div>

        <!-- ITEM 5 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt1_5')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Câu hỏi 2 Hộp xanh (SGK Trang 8) - Phân biệt Narrow AI và AGI
            </span>
            <i id="icon_sbt1_5" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt1_5" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đề bài:</strong> Phân biệt Trí tuệ nhân tạo hẹp (Narrow AI) và Trí tuệ nhân tạo tổng quát (AGI).</p>
            <p><strong>Đáp án chuẩn:</strong></p>
            <ul class="list-disc list-inside space-y-1 text-slate-600">
              <li><strong>Trí tuệ nhân tạo hẹp (Narrow AI / Weak AI):</strong> Được thiết kế và huấn luyện để giải quyết một nhiệm vụ duy nhất hoặc phạm vi rất hẹp (nhận dạng khuôn mặt, dịch thuật, chơi cờ). Không thể tự chuyển giao tri thức sang tác vụ khác. Toàn bộ các hệ thống AI hiện nay đều thuộc loại này.</li>
              <li><strong>Trí tuệ nhân tạo tổng quát (General AI / AGI):</strong> Là cỗ máy có trí tuệ toàn diện tương đương con người, có khả năng tự học, suy nghĩ, thích nghi và làm được mọi việc đa năng trong nhiều lĩnh vực. Hiện vẫn là mục tiêu nghiên cứu dài hạn, chưa có hệ thống nào đạt tới.</li>
            </ul>
          </div>
        </div>

        <!-- ITEM 6 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt1_6')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Hoạt động Luyện tập (SGK Trang 8) - Phân tích 5 năng lực của Dịch máy & Trợ lí ảo
            </span>
            <i id="icon_sbt1_6" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt1_6" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đáp án chi tiết tác giả SGV (Trang 22 - 24):</strong> Xem bảng phân tích đối chiếu chi tiết tại Mục 5 của bài giảng này (Khả năng Học, Suy luận, Nhận thức, Hiểu ngôn ngữ, Giải quyết vấn đề).</p>
            <p class="text-slate-600 text-xs"><em>Lưu ý sư phạm của tác giả:</em> Với học sinh THPT, không yêu cầu câu trả lời quá nặng về thuật toán học sâu, chỉ cần học sinh nêu được ngắn gọn cách thức dịch máy học từ văn bản song ngữ và trợ lí ảo nhận diện giọng nói, hiểu khẩu lệnh là đạt yêu cầu.</p>
          </div>
        </div>

        <!-- ITEM 7 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt1_7')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Hoạt động Vận dụng (SGK Trang 8) - Khảo sát Trợ lí ảo Siri, Alexa
            </span>
            <i id="icon_sbt1_7" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt1_7" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đề bài:</strong> Tìm kiếm trên Internet thông tin về các trợ lí ảo như Siri, Alexa,... Em hãy cho biết tại sao chúng được coi là các ứng dụng AI?</p>
            <p><strong>Đáp án chuẩn:</strong> Chúng được coi là các ứng dụng AI tiêu biểu vì:</p>
            <ol class="list-decimal list-inside space-y-1 text-slate-600">
              <li>Có khả năng nhận diện tiếng nói con người (Speech-to-Text) trong nhiều điều kiện âm thanh thực tế.</li>
              <li>Có khả năng xử lí và thấu hiểu ngôn ngữ tự nhiên (NLP) qua các câu hỏi đời thường không gò bó.</li>
              <li>Có khả năng học thói quen, sở thích và lịch sử truy vấn của người dùng để phản hồi thích hợp.</li>
              <li>Có khả năng suy luận và kết hợp nhiều công cụ (tra cứu dữ liệu, đặt lịch, điều khiển thiết bị) để giải quyết mệnh lệnh của con người.</li>
            </ol>
          </div>
        </div>

        <!-- ITEM 8 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt1_8')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Thông tin bổ sung dành cho GV (SGV Trang 24) - 4 Quan điểm tiếp cận AI của Russell & Norvig
            </span>
            <i id="icon_sbt1_8" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt1_8" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>4 nhóm định nghĩa hệ thống AI (Sách giáo khoa kinh điển Russell & Norvig):</strong></p>
            <ul class="list-disc list-inside space-y-1 text-slate-600">
              <li><strong>1. Hệ thống suy nghĩ như người:</strong> Nghiên cứu mô phỏng các quá trình tư duy, tâm lí học nhận thức của bộ não con người.</li>
              <li><strong>2. Hệ thống hành động như người:</strong> Gốc rễ từ Phép thử Turing (1950) - nếu máy tính đối thoại khiến con người không thể nhận ra đó là máy, thì máy tính có trí tuệ.</li>
              <li><strong>3. Hệ thống suy nghĩ hợp lí:</strong> Dựa trên các quy luật của logic học hình thức (Laws of thought) để suy diễn đúng đắn.</li>
              <li><strong>4. Hệ thống hành động hợp lí (Rational Agent):</strong> Cách tiếp cận hiện đại phổ biến nhất - xây dựng các tác nhân nhận thức môi trường và hành động tối ưu để đạt mục tiêu tốt nhất.</li>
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
        <span>Tin học 12 (KNTT) • Bài 1: Làm quen với Trí tuệ nhân tạo</span>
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
        const narrativeText = "Bài một: Làm quen với Trí tuệ nhân tạo. Môn Tin học lớp mười hai, bộ sách Kết nối tri thức với cuộc sống. Trí tuệ nhân tạo, viết tắt là AI, là khả năng của máy tính có thể làm những công việc mang tính trí tuệ của con người như đọc chữ, hiểu tiếng nói, dịch thuật, lái xe hay khả năng học và ra quyết định. Năm đặc trưng cơ bản của AI bao gồm: Khả năng học, khả năng suy luận, khả năng nhận thức, khả năng hiểu ngôn ngữ và khả năng giải quyết vấn đề. Toàn bộ các hệ thống AI đang ứng dụng trên thế giới hiện nay đều thuộc phạm trù Trí tuệ nhân tạo hẹp, Narrow AI. Chúc các em có một tiết học thật hào hứng và bổ ích!";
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

    // 3. Warm-up interactive feedback
    function checkWarmupOption(choice) {
      const fb = document.getElementById('warmupFeedback');
      fb.classList.remove('hidden', 'bg-emerald-100', 'text-emerald-900', 'border-emerald-300', 'bg-amber-100', 'text-amber-900', 'border-amber-300', 'border');

      if (choice === 'B') {
        fb.classList.add('bg-emerald-100', 'text-emerald-900', 'border', 'border-emerald-300');
        fb.innerHTML = `<strong>Chính xác! Phương án B (Máy tìm kiếm Google) là ứng dụng của AI.</strong><br>
        Theo hướng dẫn của tác giả SGV: Google Search sử dụng Học máy (Machine Learning) để xếp hạng kết quả, Xử lí ngôn ngữ tự nhiên (NLP) để hiểu ý định tìm kiếm và mạng nơ-ron để cá nhân hoá kết quả cho từng người dùng.`;
      } else if (choice === 'A') {
        fb.classList.add('bg-amber-100', 'text-amber-900', 'border', 'border-amber-300');
        fb.innerHTML = `<strong>Chưa đúng! Ấm đun nước tự ngắt điện KHÔNG PHẢI là AI.</strong><br>
        Cơ chế này hoàn toàn dựa trên nguyên lí dãn nở nhiệt cơ học của thanh song kim (rơ-le nhiệt). Khi sôi, thanh kim loại bị uốn cong cơ học làm hở mạch điện. Đây là tự động hoá cơ học cổ điển, không hề có dữ liệu hay tư duy.`;
      } else if (choice === 'C') {
        fb.classList.add('bg-amber-100', 'text-amber-900', 'border', 'border-amber-300');
        fb.innerHTML = `<strong>Chưa chính xác! Cửa siêu thị thông thường KHÔNG PHẢI là AI.</strong><br>
        Cửa trượt siêu thị chỉ sử dụng cảm biến quang/hồng ngoại hoặc radar để phát hiện có vật cản chắn tia sáng rồi đóng/ngắt mạch mô tơ kéo cửa. Thiết bị không có khả năng nhận biết ai đi qua hay học hỏi. (Chỉ khi tích hợp camera Face ID thì phần Face ID mới là AI).`;
      } else {
        fb.classList.add('bg-amber-100', 'text-amber-900', 'border', 'border-amber-300');
        fb.innerHTML = `<strong>Chưa đúng! Guồng nước KHÔNG PHẢI là AI.</strong><br>
        Guồng nước vận hành 100% nhờ động lực dòng chảy của nước suối đẩy các nan quạt cơ học quay tròn. Không có yếu tố máy tính hay trí tuệ.`;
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

    // 5. Virtual Lab 1: Digit Recognition Canvas
    const canvas = document.getElementById('ocrCanvas');
    const ctx = canvas.getContext('2d');
    let isDrawing = false;

    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.strokeStyle = '#ffffff';
    ctx.lineWidth = 14;
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';

    function getCanvasPos(e) {
      const rect = canvas.getBoundingClientRect();
      const clientX = e.touches ? e.touches[0].clientX : e.clientX;
      const clientY = e.touches ? e.touches[0].clientY : e.clientY;
      return {
        x: clientX - rect.left,
        y: clientY - rect.top
      };
    }

    function startDraw(e) {
      isDrawing = true;
      const pos = getCanvasPos(e);
      ctx.beginPath();
      ctx.moveTo(pos.x, pos.y);
      e.preventDefault();
    }

    function draw(e) {
      if (!isDrawing) return;
      const pos = getCanvasPos(e);
      ctx.lineTo(pos.x, pos.y);
      ctx.stroke();
      e.preventDefault();
    }

    function stopDraw(e) {
      if (isDrawing) {
        ctx.closePath();
        isDrawing = false;
        predictDigit();
      }
    }

    canvas.addEventListener('mousedown', startDraw);
    canvas.addEventListener('mousemove', draw);
    window.addEventListener('mouseup', stopDraw);
    canvas.addEventListener('touchstart', startDraw, { passive: false });
    canvas.addEventListener('touchmove', draw, { passive: false });
    window.addEventListener('touchend', stopDraw);

    function clearCanvas() {
      ctx.fillStyle = '#000000';
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      renderProbs(new Array(10).fill(0), null);
      document.getElementById('predictedBadge').innerText = 'Chờ nét vẽ...';
    }

    function loadSampleDigit(digit) {
      clearCanvas();
      ctx.strokeStyle = '#ffffff';
      ctx.lineWidth = 14;

      if (digit === 0) {
        ctx.beginPath();
        ctx.ellipse(112, 112, 45, 70, 0, 0, Math.PI * 2);
        ctx.stroke();
      } else if (digit === 1) {
        ctx.beginPath();
        ctx.moveTo(95, 70);
        ctx.lineTo(115, 50);
        ctx.lineTo(115, 175);
        ctx.moveTo(85, 175);
        ctx.lineTo(145, 175);
        ctx.stroke();
      } else if (digit === 7) {
        ctx.beginPath();
        ctx.moveTo(70, 60);
        ctx.lineTo(155, 60);
        ctx.lineTo(100, 175);
        ctx.moveTo(95, 115);
        ctx.lineTo(135, 115);
        ctx.stroke();
      } else if (digit === 8) {
        ctx.beginPath();
        ctx.ellipse(112, 85, 35, 30, 0, 0, Math.PI * 2);
        ctx.stroke();
        ctx.beginPath();
        ctx.ellipse(112, 140, 42, 36, 0, 0, Math.PI * 2);
        ctx.stroke();
      }
      predictDigit();
    }

    function predictDigit() {
      const imgData = ctx.getImageData(0, 0, canvas.width, canvas.height);
      const data = imgData.data;

      // Extract bounding box & pixel density
      let minX = canvas.width, maxX = 0, minY = canvas.height, maxY = 0;
      let totalWhite = 0;
      let sumX = 0, sumY = 0;

      for (let y = 0; y < canvas.height; y++) {
        for (let x = 0; x < canvas.width; x++) {
          const idx = (y * canvas.width + x) * 4;
          if (data[idx] > 50) { // bright pixel
            totalWhite++;
            sumX += x;
            sumY += y;
            if (x < minX) minX = x;
            if (x > maxX) maxX = x;
            if (y < minY) minY = y;
            if (y > maxY) maxY = y;
          }
        }
      }

      if (totalWhite < 100) {
        renderProbs(new Array(10).fill(0), null);
        document.getElementById('predictedBadge').innerText = 'Chưa có nét vẽ rõ';
        return;
      }

      const centerX = sumX / totalWhite;
      const centerY = sumY / totalWhite;
      const width = maxX - minX;
      const height = maxY - minY;
      const aspectRatio = width / (height || 1);

      // Top vs bottom density
      let topWhite = 0, bottomWhite = 0, leftWhite = 0, rightWhite = 0;
      const midY = minY + height / 2;
      const midX = minX + width / 2;

      for (let y = minY; y <= maxY; y++) {
        for (let x = minX; x <= maxX; x++) {
          const idx = (y * canvas.width + x) * 4;
          if (data[idx] > 50) {
            if (y < midY) topWhite++; else bottomWhite++;
            if (x < midX) leftWhite++; else rightWhite++;
          }
        }
      }

      const topRatio = topWhite / (totalWhite || 1);
      const leftRatio = leftWhite / (totalWhite || 1);

      // Heuristic score calculation
      let scores = new Array(10).fill(0.1);

      if (aspectRatio < 0.45) {
        scores[1] += 0.8;
      } else {
        if (topRatio > 0.45 && topRatio < 0.55 && leftRatio > 0.45 && leftRatio < 0.55) {
          scores[0] += 0.6;
          scores[8] += 0.5;
        }
        if (topRatio > 0.55) {
          scores[7] += 0.65;
          scores[9] += 0.5;
        }
        if (bottomRatio(totalWhite, topWhite) > 0.58) {
          scores[6] += 0.6;
          scores[2] += 0.45;
        }
        if (aspectRatio >= 0.45 && aspectRatio <= 0.8) {
          scores[3] += 0.4;
          scores[4] += 0.4;
          scores[5] += 0.35;
        }
      }

      // Softmax normalization
      const expScores = scores.map(s => Math.exp(s * 2.5));
      const sumExp = expScores.reduce((a, b) => a + b, 0);
      const probs = expScores.map(e => e / sumExp);

      let maxIdx = 0;
      for (let i = 1; i < 10; i++) {
        if (probs[i] > probs[maxIdx]) maxIdx = i;
      }

      renderProbs(probs, maxIdx);
      document.getElementById('predictedBadge').innerText = `Dự đoán: Số ${maxIdx} (${(probs[maxIdx] * 100).toFixed(1)}%)`;
    }

    function bottomRatio(total, top) {
      return (total - top) / (total || 1);
    }

    function renderProbs(probs, maxIdx) {
      const container = document.getElementById('probBars');
      container.innerHTML = '';
      for (let i = 0; i < 10; i++) {
        const p = probs[i] || 0;
        const pct = (p * 100).toFixed(1);
        const isMax = (i === maxIdx);
        container.innerHTML += `
          <div class="flex items-center gap-2">
            <span class="w-4 font-bold ${isMax ? 'text-emerald-400' : 'text-slate-400'}">${i}:</span>
            <div class="flex-1 bg-slate-800 h-2.5 rounded-full overflow-hidden">
              <div class="h-full rounded-full transition-all duration-300 ${isMax ? 'bg-emerald-500' : 'bg-slate-600'}" style="width: ${pct}%"></div>
            </div>
            <span class="w-10 text-right ${isMax ? 'text-emerald-300 font-bold' : 'text-slate-500'}">${pct}%</span>
          </div>
        `;
      }
    }
    renderProbs(new Array(10).fill(0), null);

    // 6. Virtual Lab 2: Scenario Diagnoser
    const scenarios = [
      {
        name: "Ấm đun nước tự ngắt điện",
        type: "Tự động hoá cơ học thuần tuý (KHÔNG PHẢI AI)",
        badges: ["Học: 0%", "Suy luận: 0%", "Nhận thức: Cơ học rơ-le", "Hiểu ngôn ngữ: Không", "Giải quyết: Cố định"],
        explain: "Cơ chế hoàn toàn cơ học dựa trên sự dãn nở nhiệt của thanh song kim cắt tiếp điểm điện khi đạt nhiệt độ sôi 100°C. Hoàn toàn không lưu trữ dữ liệu, không có khả năng suy luận logic hay điều chỉnh thuật toán.",
        verdict: "Không đạt bất kì tiêu chuẩn nào của Phép thử Turing hay AI."
      },
      {
        name: "Cửa siêu thị tự động đóng mở",
        type: "Tự động hoá dùng cảm biến vật lí (KHÔNG PHẢI AI)",
        badges: ["Học: 0%", "Suy luận: 0%", "Nhận thức: Cảm biến quang/hồng ngoại", "Hiểu ngôn ngữ: Không", "Giải quyết: Nhị phân 0/1"],
        explain: "Chỉ phát hiện có vật thể chắn tia sáng hoặc radar chuyển động để đóng ngắt rơ-le kéo mô tơ. Không thể nhận biết đó là người hay đồ vật, không phân biệt người quen người lạ và không có tính thích ứng.",
        verdict: "Không phải AI. (Chỉ khi tích hợp thêm camera nhận dạng khuôn mặt Face ID thì bộ phận nhận dạng đó mới là AI)."
      },
      {
        name: "Máy tìm kiếm Google Search",
        type: "Trí tuệ nhân tạo hẹp (Narrow AI đích thực)",
        badges: ["Học: 95%", "Suy luận: 90%", "Nhận thức: Văn bản & Âm thanh", "Hiểu ngôn ngữ: 92% (NLP)", "Giải quyết: Tối ưu hoá xếp hạng"],
        explain: "Sử dụng Machine Learning để xếp hạng hàng tỉ trang web, NLP để hiểu sâu sắc ngữ cảnh câu hỏi của người dùng và mạng nơ-ron học thói quen tìm kiếm để cá nhân hoá kết quả trong vài mili-giây.",
        verdict: "Ứng dụng AI kinh điển bùng nổ toàn cầu."
      },
      {
        name: "Xe ô tô tự lái Tesla / Waymo",
        type: "Trí tuệ nhân tạo hẹp cấp độ cao (Thị giác máy tính & Điều khiển thông minh)",
        badges: ["Học: 98%", "Suy luận: 95%", "Nhận thức: 99% (Camera, Radar, Lidar)", "Hiểu ngôn ngữ: Tốt", "Giải quyết: Lái xe thời gian thực"],
        explain: "Nhận thức môi trường 360 độ quanh xe, nhận diện người đi bộ, làn đường, biển báo giao thông; suy luận quỹ đạo di chuyển của các phương tiện khác và giải quyết bài toán phanh gấp, chuyển làn an toàn.",
        verdict: "Hội tụ đầy đủ cả 5 đặc trưng trí tuệ cốt lõi ở cấp độ rất cao."
      },
      {
        name: "Phần mềm đánh cờ vua Deep Blue / AlphaGo",
        type: "Trí tuệ nhân tạo hẹp chuyên sâu (Game AI)",
        badges: ["Học: 99% (Học tăng cường)", "Suy luận: 99%", "Nhận thức: Bàn cờ số", "Hiểu ngôn ngữ: Không cần", "Giải quyết: Tuyệt đỉnh"],
        explain: "AlphaGo tự chơi hàng triệu ván cờ với chính nó để học hỏi các nước cờ vượt xa hiểu biết của con người và đánh bại kì thủ vô địch thế giới. Tuy nhiên, nó hoàn toàn không thể làm thơ hay trò chuyện.",
        verdict: "Minh chứng rõ nét nhất cho Trí tuệ nhân tạo hẹp (Narrow AI)."
      },
      {
        name: "Trợ lí ảo Siri / Alexa / Google Assistant",
        type: "Trí tuệ nhân tạo hẹp đa tính năng",
        badges: ["Học: 90%", "Suy luận: 88%", "Nhận thức: Nhận diện giọng nói", "Hiểu ngôn ngữ: 90%", "Giải quyết: Tự động hoá tác vụ"],
        explain: "Lắng nghe khẩu lệnh bằng ngôn ngữ tự nhiên, suy luận mong muốn của người dùng và kích hoạt chuỗi hành động như hẹn giờ, tra cứu thời tiết, mở nhạc hoặc điều khiển thiết bị điện thông minh.",
        verdict: "Cầu nối trực quan nhất giữa con người và thế giới AI hàng ngày."
      }
    ];

    function diagnoseScenario(idx) {
      const btns = document.querySelectorAll('#scenarioButtons button');
      btns.forEach((b, i) => {
        if (i === idx) {
          b.className = 'p-2 rounded-lg text-xs font-semibold bg-emerald-100 text-emerald-900 border border-emerald-300 text-center';
        } else {
          b.className = 'p-2 rounded-lg text-xs font-semibold bg-white text-slate-700 border border-slate-200 hover:bg-slate-100 text-center';
        }
      });

      const sc = scenarios[idx];
      const res = document.getElementById('scenarioResultBox');
      res.innerHTML = `
        <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-100 pb-2">
          <span class="font-bold text-sm text-slate-800">${sc.name}</span>
          <span class="px-2.5 py-0.5 rounded-full text-xs font-bold ${sc.type.includes('KHÔNG PHẢI') ? 'bg-amber-100 text-amber-800' : 'bg-emerald-100 text-emerald-800'}">${sc.type}</span>
        </div>
        <div class="flex flex-wrap gap-1.5 pt-1">
          ${sc.badges.map(b => `<span class="px-2 py-0.5 rounded text-[11px] font-mono font-medium bg-slate-100 text-slate-700 border border-slate-200">${b}</span>`).join('')}
        </div>
        <p class="text-xs text-slate-600 leading-relaxed pt-1"><strong>Phân tích bản chất:</strong> ${sc.explain}</p>
        <p class="text-xs text-emerald-700 font-bold"><strong>Kết luận sư phạm:</strong> ${sc.verdict}</p>
      `;
    }
    diagnoseScenario(0);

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
      document.getElementById('matchNotice').innerText = 'Hãy chọn ví dụ tương ứng ở cột phải...';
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
      let total = 10;
      let review = [];

      // Part 1: Multiple Choice (4 questions = 4 points)
      const mcAnswers = { mc1: 'B', mc2: 'C', mc3: 'B', mc4: 'C' };
      for (let key in mcAnswers) {
        const rad = document.querySelector(`input[name="${key}"]:checked`);
        if (rad && rad.value === mcAnswers[key]) {
          score += 1.0;
        } else {
          review.push(`Phần 1 - ${key.toUpperCase()}: Đáp án đúng là ${mcAnswers[key]}`);
        }
      }

      // Part 2: True/False (2 questions, BGDDT grading formula: 1 correct=0.1, 2=0.25, 3=0.5, 4=1.0)
      const tf1 = { tf1_a: 'T', tf1_b: 'F', tf1_c: 'T', tf1_d: 'F' };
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

      if (b1Val === 'hẹp' || b1Val === 'narrow' || b1Val === 'yếu') {
        b1.className = 'blank-input blank-correct';
        score += 0.65;
      } else {
        b1.className = 'blank-input blank-wrong';
      }

      if (b2Val === 'tổng quát' || b2Val === 'mạnh' || b2Val === 'general') {
        b2.className = 'blank-input blank-correct';
        score += 0.65;
      } else {
        b2.className = 'blank-input blank-wrong';
      }

      if (b3Val === 'turing') {
        b3.className = 'blank-input blank-correct';
        score += 0.7;
      } else {
        b3.className = 'blank-input blank-wrong';
      }

      const scoreBox = document.getElementById('quizScoreBox');
      scoreBox.classList.remove('hidden');
      score = Math.min(10, Math.round(score * 10) / 10);

      let msg = '';
      if (score >= 8.5) msg = 'Xuất sắc! Em đã nắm rất vững kiến thức về Trí tuệ nhân tạo.';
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
    generate_lop12_bai01_html()
