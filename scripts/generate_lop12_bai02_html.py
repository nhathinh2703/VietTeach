# -*- coding: utf-8 -*-
"""
Script sinh file HTML tương tác chuẩn GDPT 2018 cho Bài 2: Trí tuệ nhân tạo trong khoa học và đời sống (Tin học 12 KNTT)
Bao gồm đầy đủ 8 mục sư phạm theo quy chuẩn VietTeach:
1. Yêu cầu cần đạt chuẩn GDPT 2018
2. Khởi động tương tác (Diễn đàn tranh biện 2 quan điểm tương lai AI)
3. Khám phá kiến thức cốt lõi (Tabs trực quan: AI trong Y học/Giao thông/Nông nghiệp, Tài chính/Giáo dục/Nghệ thuật, Khả năng của ChatGPT, 4 Nguy cơ & Đạo đức vũ khí tự hành)
4. Sandbox tương tác:
   - Lab 1: Interactive Chatbot AI & Code Debugger Playground (Mô phỏng ChatGPT sửa lỗi lập trình Python và giải đáp tri thức)
   - Lab 2: Smart Traffic & Route Optimizer Simulator (Mô phỏng bản đồ tìm đường Google Maps tự động đổi tuyến tránh kẹt xe thời gian thực)
5. Hoạt động luyện tập (SGK Trang 13: Ứng dụng AI dùng hình ảnh & Phân tích cấm vũ khí sát thương)
6. Vận dụng thực tế & Giải mã 5 biểu hiện thông minh của Google Maps
7. Đánh giá kiểm tra 3 định dạng trắc nghiệm (Chuẩn GDPT 2018) có chấm điểm tức thì
8. Hướng dẫn giải chi tiết toàn bộ bài tập SGK và SGV (sbt2_1 đến sbt2_9) với nút toggle ẩn/hiện đáp án tác giả
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

def generate_lop12_bai02_html():
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons", "lop-12")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "bai-02-tri-tue-nhan-tao-trong-khoa-hoc-va-doi-song.html")

    html_content = '''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Môn Tin học 12 - Bài 2: Trí tuệ nhân tạo trong khoa học và đời sống | VietTeach</title>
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
    .traffic-pulse {
      animation: pulse-red 1.5s infinite;
    }
    @keyframes pulse-red {
      0%, 100% { opacity: 1; filter: drop-shadow(0 0 6px #ef4444); }
      50% { opacity: 0.6; filter: drop-shadow(0 0 1px #ef4444); }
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
        <h1 class="text-sm md:text-base font-bold text-slate-800 truncate max-w-[200px] md:max-w-md">Bài 2: Trí tuệ nhân tạo trong khoa học và đời sống</h1>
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
      <div class="max-w-3xl space-y-4 relative z-10">
        <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/20 text-emerald-300 text-xs font-medium border border-emerald-400/30">
          <i class="ph ph-sparkle"></i>
          <span>Chủ đề 1: Máy tính và xã hội tri thức • Tin học 12 KNTT</span>
        </div>
        <h1 class="text-2xl md:text-4xl font-extrabold tracking-tight">Bài 2: Trí tuệ nhân tạo trong khoa học và đời sống</h1>
        <p class="text-slate-300 text-sm md:text-base leading-relaxed">
          Khám phá những bước chuyển mình vĩ đại của AI trong Y tế, Giao thông, Sản xuất, Tài chính và Giáo dục; thấu hiểu khả năng có tri thức, suy luận logic và tự học của ChatGPT; nhận diện 4 nguy cơ cảnh báo lớn và yêu cầu đạo đức ngăn cấm vũ khí tự hành.
        </p>
        <div class="flex flex-wrap gap-4 pt-2 text-xs text-emerald-200">
          <span class="flex items-center gap-1.5"><i class="ph ph-check-circle text-base"></i> Chuẩn GDPT 2018</span>
          <span class="flex items-center gap-1.5"><i class="ph ph-cpu text-base"></i> ChatGPT Code Debugger Sandbox</span>
          <span class="flex items-center gap-1.5"><i class="ph ph-map-pin text-base"></i> Mô phỏng Google Maps AI</span>
          <span class="flex items-center gap-1.5"><i class="ph ph-shield-check text-base"></i> 9 Lời giải tác giả SGK/SGV</span>
        </div>
      </div>
    </section>

    <!-- SECTION 1: YÊU CẦU CẦN ĐẠT CHUẨN GDPT 2018 -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">1</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Yêu cầu cần đạt chuẩn GDPT 2018</h2>
          <p class="text-xs text-slate-500">Mục tiêu trọng tâm về Kiến thức, Năng lực Tin học và Phẩm chất trách nhiệm công dân số</p>
        </div>
      </div>

      <div class="grid md:grid-cols-2 lg:grid-cols-4 gap-4">
        <div class="study-card p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="w-8 h-8 rounded-lg bg-teal-100 text-teal-700 flex items-center justify-center font-bold">
            <i class="ph ph-globe text-lg"></i>
          </div>
          <h3 class="font-bold text-sm text-slate-800">Thành tựu trong đời sống</h3>
          <p class="text-xs text-slate-600 leading-relaxed">
            Chỉ ra được các lĩnh vực KHCN và đời sống phát triển mạnh mẽ dựa trên AI: Y tế, Giao thông, Sản xuất, Tài chính, Nông nghiệp, Giáo dục và Nghệ thuật.
          </p>
        </div>

        <div class="study-card p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="w-8 h-8 rounded-lg bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold">
            <i class="ph ph-brain text-lg"></i>
          </div>
          <h3 class="font-bold text-sm text-slate-800">Khả năng của AI thế hệ mới</h3>
          <p class="text-xs text-slate-600 leading-relaxed">
            Nêu và phân tích được ví dụ để thấy hệ thống AI có tri thức sâu rộng, có khả năng suy luận logic và khả năng học hỏi thích ứng (minh hoạ qua ChatGPT).
          </p>
        </div>

        <div class="study-card p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="w-8 h-8 rounded-lg bg-amber-100 text-amber-700 flex items-center justify-center font-bold">
            <i class="ph ph-warning text-lg"></i>
          </div>
          <h3 class="font-bold text-sm text-slate-800">Bốn nguy cơ cảnh báo</h3>
          <p class="text-xs text-slate-600 leading-relaxed">
            Nhận thức sâu sắc về áp lực thất nghiệp, xâm phạm quyền riêng tư, sự thiếu minh bạch (hộp đen - Black box) và rủi ro an ninh khi AI bị tấn công mạng.
          </p>
        </div>

        <div class="study-card p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="w-8 h-8 rounded-lg bg-red-100 text-red-700 flex items-center justify-center font-bold">
            <i class="ph ph-scales text-lg"></i>
          </div>
          <h3 class="font-bold text-sm text-slate-800">Đạo đức & Pháp lí</h3>
          <p class="text-xs text-slate-600 leading-relaxed">
            Hiểu rõ yêu cầu ban hành khung khổ pháp lí và sự cần thiết phải tuyệt đối ngăn cấm giao toàn quyền quyết định cho AI điều khiển vũ khí sát thương.
          </p>
        </div>
      </div>
    </section>

    <!-- SECTION 2: KHỞI ĐỘNG TƯƠNG TÁC -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">2</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Khởi động tương tác: Diễn đàn tranh biện về tương lai AI</h2>
          <p class="text-xs text-slate-500">Khảo sát quan điểm của em trước 2 luồng ý kiến đối lập về sự phát triển của Trí tuệ nhân tạo (SGK Trang 9)</p>
        </div>
      </div>

      <div class="bg-slate-50 border border-slate-200 rounded-xl p-5 space-y-4">
        <p class="text-sm text-slate-700 font-medium leading-relaxed">
          <strong>Tình huống tranh biện:</strong> Trong các cuộc hội thảo công nghệ quốc tế về tương lai nhân loại, thường có 2 luồng quan điểm đối lập sâu sắc:
        </p>

        <div class="grid md:grid-cols-2 gap-4">
          <!-- QUAN ĐIỂM 1 -->
          <div class="bg-white p-5 rounded-xl border-2 border-slate-200 hover:border-emerald-500 transition cursor-pointer flex flex-col justify-between" onclick="selectDebateView(1)">
            <div class="space-y-3">
              <div class="flex items-center justify-between">
                <span class="px-2.5 py-1 rounded-md text-xs font-bold bg-blue-100 text-blue-800">Quan điểm 1</span>
                <i class="ph ph-robot text-xl text-blue-600"></i>
              </div>
              <h4 class="font-bold text-slate-900 text-sm md:text-base">AI sẽ thông minh hơn nhiều & thay thế hoàn toàn con người</h4>
              <p class="text-xs text-slate-600 leading-relaxed">
                "AI xử lí Big Data cực nhanh, làm việc 24/7 không biết mệt, độ chính xác tuyệt đối, liên tục tự học và sẽ vượt qua trí tuệ con người trên mọi lĩnh vực từ sản xuất đến quản lí tài chính."
              </p>
            </div>
            <button class="mt-4 w-full py-2 bg-blue-50 text-blue-700 hover:bg-blue-600 hover:text-white rounded-lg text-xs font-bold transition">
              Ủng hộ quan điểm này & Xem phản biện
            </button>
          </div>

          <!-- QUAN ĐIỂM 2 -->
          <div class="bg-white p-5 rounded-xl border-2 border-slate-200 hover:border-emerald-500 transition cursor-pointer flex flex-col justify-between" onclick="selectDebateView(2)">
            <div class="space-y-3">
              <div class="flex items-center justify-between">
                <span class="px-2.5 py-1 rounded-md text-xs font-bold bg-amber-100 text-amber-800">Quan điểm 2</span>
                <i class="ph ph-user-check text-xl text-amber-600"></i>
              </div>
              <h4 class="font-bold text-slate-900 text-sm md:text-base">AI làm được nhiều việc nhưng không thể thay thế con người</h4>
              <p class="text-xs text-slate-600 leading-relaxed">
                "AI dù thông minh đến đâu cũng chỉ là thuật toán mô phỏng; AI hoàn toàn thiếu cảm xúc, không có ý thức, lòng trắc ẩn và sự sáng tạo bản nguyên. Quyết định đạo đức và nhân văn bắt buộc phải do con người."
              </p>
            </div>
            <button class="mt-4 w-full py-2 bg-amber-50 text-amber-700 hover:bg-amber-600 hover:text-white rounded-lg text-xs font-bold transition">
              Ủng hộ quan điểm này & Xem phản biện
            </button>
          </div>
        </div>

        <!-- PHÂN TÍCH KẾT LUẬN TÁC GIẢ -->
        <div id="debateResultBox" class="p-4 rounded-xl bg-emerald-50 border border-emerald-200 text-xs md:text-sm text-emerald-900 space-y-2">
          <div class="font-bold flex items-center gap-2">
            <i class="ph ph-info text-emerald-700 text-base"></i>
            <span>Kết luận sư phạm của Tác giả SGV (Trang 26 - 28):</span>
          </div>
          <p class="leading-relaxed">
            Cả hai quan điểm đều có cơ sở khoa học và lập luận xác đáng. Trong thực tế, tương lai của nhân loại sẽ nằm ở <strong>điểm cân bằng hợp tác</strong>: AI phát triển mạnh mẽ như một công cụ <em>'trí tuệ tăng cường' (Augmented Intelligence)</em> mở rộng năng lực của con người, chứ không thể thay thế hoàn toàn vị thế chủ thể của con người trong xã hội.
          </p>
        </div>
      </div>
    </section>

    <!-- SECTION 3: KHÁM PHÁ KIẾN THỨC CỐT LÕI (TABS) -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">3</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Khám phá kiến thức cốt lõi</h2>
          <p class="text-xs text-slate-500">Chuyển đổi qua các thẻ chuyên đề để tìm hiểu sâu về thành tựu, năng lực của ChatGPT và các nguy cơ đạo đức</p>
        </div>
      </div>

      <!-- TABS CONTROLLER -->
      <div class="flex flex-wrap gap-2 border-b border-slate-200 pb-2">
        <button id="tabBtn1" onclick="switchTheoryTab(1)" class="px-4 py-2 rounded-lg text-xs md:text-sm font-semibold transition tab-active">
          1. Y tế, Giao thông & Nông nghiệp
        </button>
        <button id="tabBtn2" onclick="switchTheoryTab(2)" class="px-4 py-2 rounded-lg text-xs md:text-sm font-semibold text-slate-600 hover:bg-slate-100 transition">
          2. Tài chính, Giáo dục & Nghệ thuật
        </button>
        <button id="tabBtn3" onclick="switchTheoryTab(3)" class="px-4 py-2 rounded-lg text-xs md:text-sm font-semibold text-slate-600 hover:bg-slate-100 transition">
          3. Khả năng của ChatGPT (Tri thức, Suy luận, Học)
        </button>
        <button id="tabBtn4" onclick="switchTheoryTab(4)" class="px-4 py-2 rounded-lg text-xs md:text-sm font-semibold text-slate-600 hover:bg-slate-100 transition">
          4. Bốn nguy cơ & Cấm vũ khí tự hành
        </button>
      </div>

      <!-- TAB 1 CONTENT -->
      <div id="tabContent1" class="space-y-4">
        <div class="grid md:grid-cols-3 gap-4">
          <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
            <div class="flex items-center gap-2 text-teal-700 font-bold text-sm">
              <i class="ph ph-heartbeat text-lg"></i>
              <span>Y tế & Chăm sóc sức khoẻ</span>
            </div>
            <ul class="text-xs text-slate-600 space-y-2 leading-relaxed">
              <li><strong>Chẩn đoán sớm ung thư:</strong> Ứng dụng IBM Watson for Oncology phân tích hồ sơ bệnh án để gợi ý phác đồ điều trị kịp thời.</li>
              <li><strong>Thị giác máy tính:</strong> Phân tích ảnh chụp X-quang, MRI để phát hiện các khối u vi mô chính xác hơn mắt thường.</li>
              <li><strong>Nghiên cứu thuốc:</strong> AlphaFold và AI giúp mô phỏng cấu trúc protein 3D, rút ngắn thời gian phát triển dược phẩm mới từ năm xuống tuần.</li>
            </ul>
          </div>

          <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
            <div class="flex items-center gap-2 text-emerald-700 font-bold text-sm">
              <i class="ph ph-car text-lg"></i>
              <span>Giao thông vận tải thông minh</span>
            </div>
            <ul class="text-xs text-slate-600 space-y-2 leading-relaxed">
              <li><strong>Xe tự hành (Autonomous Vehicles):</strong> Xe tự lái Tesla Autopilot, Waymo xử lí hình ảnh camera và radar để nhận diện làn đường, người đi bộ.</li>
              <li><strong>Điều tiết giao thông:</strong> Camera AI nhận diện mật độ xe để tự động thay đổi chu kì đèn tín hiệu theo thời gian thực.</li>
              <li><strong>Định tuyến lộ trình:</strong> Google Maps phân tích dữ liệu lớn GPS để vẽ lại đường tránh kẹt xe và tai nạn giao thông.</li>
            </ul>
          </div>

          <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
            <div class="flex items-center gap-2 text-amber-700 font-bold text-sm">
              <i class="ph ph-plant text-lg"></i>
              <span>Sản xuất & Nông nghiệp thông minh</span>
            </div>
            <ul class="text-xs text-slate-600 space-y-2 leading-relaxed">
              <li><strong>Công nghiệp tự động:</strong> Dây chuyền cánh tay robot lắp ráp ô tô, kiểm tra khuyết tật sản phẩm (KCS) với tốc độ cao.</li>
              <li><strong>Trang trại thông minh:</strong> Cảm biến AIoT đo độ ẩm đất, dinh dưỡng và thời tiết để tối ưu hoá quy trình tưới tiêu.</li>
              <li><strong>Máy bay phun thuốc:</strong> Drone trang bị camera AI nhận diện chính xác khu vực cây bị sâu bệnh để phun thuốc cục bộ, giảm ô nhiễm.</li>
            </ul>
          </div>
        </div>
      </div>

      <!-- TAB 2 CONTENT -->
      <div id="tabContent2" class="hidden space-y-4">
        <div class="grid md:grid-cols-3 gap-4">
          <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
            <div class="flex items-center gap-2 text-blue-700 font-bold text-sm">
              <i class="ph ph-bank text-lg"></i>
              <span>Tài chính & Ngân hàng</span>
            </div>
            <ul class="text-xs text-slate-600 space-y-2 leading-relaxed">
              <li><strong>Phát hiện gian lận (Fraud Detection):</strong> AI quét hàng triệu giao dịch thẻ tín dụng trong vài phần nghìn giây để phát hiện và khoá thẻ nghi bị hack.</li>
              <li><strong>Xử lí chứng từ tự động:</strong> Đọc và phân loại hoá đơn, chứng từ kế toán tự động qua công nghệ OCR và NLP.</li>
              <li><strong>Trợ lí tài chính:</strong> Chatbot tự động tư vấn quản lí tài chính cá nhân và xếp hạng rủi ro tín dụng khách hàng.</li>
            </ul>
          </div>

          <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
            <div class="flex items-center gap-2 text-indigo-700 font-bold text-sm">
              <i class="ph ph-graduation-cap text-lg"></i>
              <span>Giáo dục cá nhân hoá</span>
            </div>
            <ul class="text-xs text-slate-600 space-y-2 leading-relaxed">
              <li><strong>Học tập thích ứng (Adaptive Learning):</strong> Hệ thống nhận diện điểm mạnh, điểm yếu của từng học sinh để tự điều chỉnh lộ trình học tập tối ưu.</li>
              <li><strong>Trợ lí học tập ảo:</strong> Trả lời câu hỏi học sinh 24/7, gợi ý phương pháp giải bài toán và chữa lỗi ngữ pháp tiếng Anh chi tiết.</li>
              <li><strong>Tự động hoá đánh giá:</strong> Hỗ trợ giáo viên chấm bài trắc nghiệm và phân tích thống kê kết quả học tập nhanh chóng.</li>
            </ul>
          </div>

          <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
            <div class="flex items-center gap-2 text-rose-700 font-bold text-sm">
              <i class="ph ph-palette text-lg"></i>
              <span>Nghệ thuật & Sáng tạo số</span>
            </div>
            <ul class="text-xs text-slate-600 space-y-2 leading-relaxed">
              <li><strong>AI tạo sinh (Generative AI):</strong> Các mô hình Midjourney, DALL-E tạo ra tranh vẽ nghệ thuật, ảnh minh hoạ chỉ từ mô tả văn bản.</li>
              <li><strong>Âm nhạc & Văn học:</strong> AI có khả năng sáng tác bài hát theo phong cách cổ điển hoặc hiện đại, viết kịch bản, làm thơ trôi chảy.</li>
              <li><strong>Hậu cần & Môi trường:</strong> Kết hợp AI và IoT (AIoT) để giám sát biến đổi khí hậu và tối ưu chuỗi cung ứng toàn cầu.</li>
            </ul>
          </div>
        </div>
      </div>

      <!-- TAB 3 CONTENT -->
      <div id="tabContent3" class="hidden space-y-4">
        <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-4">
          <div class="flex items-center gap-3">
            <div class="w-10 h-10 rounded-xl bg-emerald-600 text-white flex items-center justify-center text-xl font-bold">
              <i class="ph ph-chat-centered-text"></i>
            </div>
            <div>
              <h3 class="font-bold text-slate-800 text-base">Mô hình ngôn ngữ lớn ChatGPT (OpenAI)</h3>
              <p class="text-xs text-slate-500">Minh chứng điển hình cho hệ thống AI có tri thức sâu rộng, có khả năng suy luận logic và khả năng học hỏi</p>
            </div>
          </div>

          <div class="grid md:grid-cols-3 gap-4 text-xs">
            <div class="bg-white p-4 rounded-xl border border-slate-200 space-y-2">
              <div class="font-bold text-slate-800 text-sm flex items-center gap-2">
                <span class="w-6 h-6 rounded-full bg-teal-100 text-teal-700 flex items-center justify-center font-bold">1</span>
                <span>Có tri thức (Knowledge)</span>
              </div>
              <p class="text-slate-600 leading-relaxed">
                Được huấn luyện trên hàng trăm tỉ từ ngữ thuộc mọi lĩnh vực tri thức của nhân loại (sách báo, công trình khoa học, trang web). Hoạt động như một bách khoa toàn thư tương tác trực tiếp.
              </p>
            </div>

            <div class="bg-white p-4 rounded-xl border border-slate-200 space-y-2">
              <div class="font-bold text-slate-800 text-sm flex items-center gap-2">
                <span class="w-6 h-6 rounded-full bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold">2</span>
                <span>Có khả năng suy luận (Reasoning)</span>
              </div>
              <p class="text-slate-600 leading-relaxed">
                Đọc hiểu câu hỏi phức tạp, suy diễn logic theo ngữ cảnh. Điển hình là khả năng đọc và sửa lỗi mã nguồn lập trình Python (phát hiện lỗi cú pháp và lỗi ép kiểu dữ liệu như Hình 2.2 SGK).
              </p>
            </div>

            <div class="bg-white p-4 rounded-xl border border-slate-200 space-y-2">
              <div class="font-bold text-slate-800 text-sm flex items-center gap-2">
                <span class="w-6 h-6 rounded-full bg-blue-100 text-blue-700 flex items-center justify-center font-bold">3</span>
                <span>Có khả năng học (Learning)</span>
              </div>
              <p class="text-slate-600 leading-relaxed">
                Sử dụng kĩ thuật học tăng cường từ phản hồi của con người (RLHF), ghi nhớ ngữ cảnh hội thoại liên tục để thích nghi và hiệu chỉnh câu trả lời theo đúng yêu cầu chi tiết của người dùng.
              </p>
            </div>
          </div>
        </div>
      </div>

      <!-- TAB 4 CONTENT -->
      <div id="tabContent4" class="hidden space-y-4">
        <div class="grid md:grid-cols-2 gap-4 text-xs">
          <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
            <h4 class="font-bold text-slate-800 text-sm flex items-center gap-2 text-amber-700">
              <i class="ph ph-warning-octagon text-lg"></i>
              <span>4 Nguy cơ cảnh báo lớn của AI</span>
            </h4>
            <div class="space-y-2.5 text-slate-700 leading-relaxed">
              <p><strong>1. Áp lực thất nghiệp:</strong> Tự động hoá công việc chân tay và trí óc (soạn thảo, đồ hoạ, lập trình viên cơ bản), đe doạ việc làm và gia tăng khoảng cách giàu nghèo.</p>
              <p><strong>2. Xâm phạm quyền riêng tư:</strong> AI cần thu thập dữ liệu cá nhân khổng lồ, dẫn tới nguy cơ lộ lọt bí mật đời tư và bị các tổ chức lạm dụng theo dõi.</p>
              <p><strong>3. Thiếu tính minh bạch ('Hộp đen' - Black box):</strong> Mạng nơ-ron sâu hoạt động phức tạp đến mức con người không giải thích được vì sao AI ra quyết định, gây khó khăn cho việc quy trách nhiệm.</p>
              <p><strong>4. Rủi ro an ninh, an toàn:</strong> Nguy cơ bị hacker tấn công đầu độc mô hình dẫn đến quyết định sai lầm thảm khốc (chẩn đoán nhầm bệnh, xe tự lái gây tai nạn).</p>
            </div>
          </div>

          <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
            <h4 class="font-bold text-slate-800 text-sm flex items-center gap-2 text-red-700">
              <i class="ph ph-prohibit text-lg"></i>
              <span>Tại sao tuyệt đối cấm vũ khí sát thương tự hành (Lethal Autonomous Weapons - LAWS)?</span>
            </h4>
            <div class="space-y-2.5 text-slate-700 leading-relaxed">
              <p><strong>Nguy cơ bắn nhầm thảm khốc:</strong> Trong chiến trường hỗn loạn, AI dễ nhầm lẫn dân thường với mục tiêu quân sự.</p>
              <p><strong>Nguy cơ bị tấn công mạng:</strong> Hệ thống vũ khí AI có thể bị kẻ xấu hack và chuyển hướng tấn công ngược lại chính các mục tiêu dân sự.</p>
              <p><strong>Chạy đua vũ trang:</strong> Vũ khí tự động giá rẻ không đòi hỏi binh lính tham chiến sẽ làm giảm ngưỡng quyết định phát động chiến tranh.</p>
              <p><strong>Vi phạm đạo đức và quyền sống:</strong> Sinh mệnh con người là tối thượng; không thể giao quyền sinh tử cho một cỗ máy thuật toán vô cảm.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 4: PHÒNG THỰC HÀNH ẢO (2 SANDBOXES) -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-8">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">4</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Sandbox Thực hành ảo: Trợ lí Chatbot AI & Bản đồ Thông minh</h2>
          <p class="text-xs text-slate-500">Trực tiếp trải nghiệm tính năng sửa lỗi lập trình của ChatGPT và cơ chế tối ưu đường đi của Google Maps</p>
        </div>
      </div>

      <!-- LAB 1: SIMULATED CHATBOT AI DEBUGGER -->
      <div class="border border-slate-200 rounded-2xl p-5 md:p-6 bg-slate-900 text-white space-y-4">
        <div class="flex flex-col md:flex-row md:items-center justify-between gap-3 border-b border-slate-800 pb-4">
          <div class="flex items-center gap-3">
            <div class="w-9 h-9 rounded-xl bg-emerald-600 text-white flex items-center justify-center text-lg font-bold">
              <i class="ph ph-terminal-window"></i>
            </div>
            <div>
              <h3 class="font-bold text-sm md:text-base text-emerald-400">Lab 1: Trợ lí AI ChatGPT Sửa lỗi lập trình (Mô phỏng Hình 2.2 SGK)</h3>
              <p class="text-xs text-slate-400">Thực nghiệm khả năng suy luận logic và sửa lỗi cú pháp Python của hệ thống AI</p>
            </div>
          </div>
          <div class="flex items-center gap-2">
            <button onclick="runBuggyCode()" class="px-3 py-1.5 rounded-lg text-xs font-semibold bg-rose-600 hover:bg-rose-500 text-white transition flex items-center gap-1.5">
              <i class="ph ph-play"></i> 1. Chạy thử code lỗi
            </button>
            <button onclick="requestAiDebug()" class="px-3 py-1.5 rounded-lg text-xs font-semibold bg-emerald-600 hover:bg-emerald-500 text-white transition flex items-center gap-1.5">
              <i class="ph ph-sparkle"></i> 2. Yêu cầu AI sửa code
            </button>
          </div>
        </div>

        <div class="grid md:grid-cols-2 gap-4">
          <!-- CODE EDITOR -->
          <div class="space-y-2">
            <div class="flex items-center justify-between text-xs text-slate-400">
              <span class="font-mono">program_factorial.py</span>
              <span id="codeStatusTag" class="text-amber-400 font-medium">Chứa 2 lỗi</span>
            </div>
            <pre class="p-4 rounded-xl bg-slate-950 border border-slate-800 text-xs font-mono text-emerald-300 leading-relaxed overflow-x-auto"><span class="text-slate-500">1:</span> <span class="text-purple-400">def</span> <span class="text-yellow-400">factorial</span>(n):
<span class="text-slate-500">2:</span>     <span class="text-purple-400">if</span> n = 0:          <span class="text-rose-400 font-bold"># LỖI 1: Phép gán thay vì so sánh ==</span>
<span class="text-slate-500">3:</span>         <span class="text-purple-400">return</span> 1
<span class="text-slate-500">4:</span>     <span class="text-purple-400">else</span>:
<span class="text-slate-500">5:</span>         <span class="text-purple-400">return</span> n * factorial(n-1)
<span class="text-slate-500">6:</span> 
<span class="text-slate-500">7:</span> num = input(<span class="text-green-300">"Enter a number: "</span>) <span class="text-rose-400 font-bold"># LỖI 2: Chưa ép kiểu sang int</span>
<span class="text-slate-500">8:</span> print(<span class="text-green-300">"The factorial of"</span>, num, <span class="text-green-300">"is"</span>, factorial(num))</pre>
          </div>

          <!-- AI CHAT TERMINAL -->
          <div class="space-y-2 flex flex-col justify-between">
            <div class="text-xs text-slate-400 flex items-center justify-between">
              <span>Hộp thoại phản hồi của Trí tuệ nhân tạo (AI):</span>
              <span id="aiThinkingBadge" class="hidden text-emerald-400 text-[11px] animate-pulse">AI đang phân tích mã nguồn...</span>
            </div>
            <div id="aiChatBox" class="p-4 rounded-xl bg-slate-950 border border-slate-800 text-xs leading-relaxed space-y-2 min-h-[160px] text-slate-300">
              <div class="text-slate-500 italic">Nhấn nút "1. Chạy thử code lỗi" để xem trình biên dịch báo lỗi, sau đó nhấn "2. Yêu cầu AI sửa code" để thấy khả năng suy luận của ChatGPT...</div>
            </div>
          </div>
        </div>
      </div>

      <!-- LAB 2: SMART TRAFFIC OPTIMIZER (GOOGLE MAPS SIMULATION) -->
      <div class="border border-slate-200 rounded-2xl p-5 md:p-6 bg-slate-900 text-white space-y-4">
        <div class="flex flex-col md:flex-row md:items-center justify-between gap-3 border-b border-slate-800 pb-4">
          <div class="flex items-center gap-3">
            <div class="w-9 h-9 rounded-xl bg-blue-600 text-white flex items-center justify-center text-lg font-bold">
              <i class="ph ph-map-trifold"></i>
            </div>
            <div>
              <h3 class="font-bold text-sm md:text-base text-blue-400">Lab 2: Bản đồ Giao thông Thông minh (Mô phỏng Thuật toán Google Maps)</h3>
              <p class="text-xs text-slate-400">Minh hoạ cơ chế tự động đổi tuyến tránh kẹt xe và dự báo thời gian di chuyển (ETA) thời gian thực</p>
            </div>
          </div>
          <div class="flex items-center gap-2">
            <button id="jamBtn" onclick="toggleTrafficJam()" class="px-3 py-1.5 rounded-lg text-xs font-semibold bg-amber-600 hover:bg-amber-500 text-white transition flex items-center gap-1.5">
              <i class="ph ph-warning"></i> Giả lập: Ùn tắc Ngã tư B
            </button>
            <button id="aiRerouteBtn" onclick="applyAiReroute()" class="px-3 py-1.5 rounded-lg text-xs font-semibold bg-emerald-600 hover:bg-emerald-500 text-white transition flex items-center gap-1.5">
              <i class="ph ph-arrows-clockwise"></i> AI Tối ưu lại tuyến đường
            </button>
          </div>
        </div>

        <div class="grid md:grid-cols-3 gap-4">
          <!-- MAP VISUALIZER -->
          <div class="md:col-span-2 p-5 rounded-xl bg-slate-950 border border-slate-800 space-y-4">
            <div class="flex items-center justify-between text-xs text-slate-400">
              <span class="flex items-center gap-1.5"><i class="ph ph-navigation-arrow text-emerald-400"></i> Lộ trình: Điểm A (Trường học) ➔ Điểm D (Trung tâm Thi)</span>
              <span id="routeStatusBadge" class="px-2 py-0.5 rounded text-[11px] font-bold bg-emerald-950 text-emerald-400 border border-emerald-500/30">Lộ trình 1: Thông thoáng</span>
            </div>

            <!-- SCHEMATIC MAP SVG -->
            <div class="relative w-full h-44 bg-slate-900 rounded-xl border border-slate-800 flex items-center justify-center overflow-hidden">
              <!-- Route 1 (Top path): A -> B -> D -->
              <svg class="absolute inset-0 w-full h-full" xmlns="http://www.w3.org/2000/svg">
                <!-- Route 1 line -->
                <path id="pathRoute1" d="M 60 90 Q 240 20 420 90" fill="none" stroke="#10b981" stroke-width="6" stroke-linecap="round" />
                <!-- Route 2 line (Bottom path): A -> C -> D -->
                <path id="pathRoute2" d="M 60 90 Q 240 160 420 90" fill="none" stroke="#475569" stroke-width="4" stroke-dasharray="6" stroke-linecap="round" />
              </svg>

              <!-- Node A -->
              <div class="absolute left-8 flex flex-col items-center">
                <div class="w-8 h-8 rounded-full bg-emerald-500 flex items-center justify-center text-white font-bold text-xs shadow-lg">A</div>
                <span class="text-[10px] text-slate-300 mt-1 font-bold">Điểm Xuất phát</span>
              </div>

              <!-- Node B (Top) -->
              <div class="absolute top-2 left-1/2 -translate-x-1/2 flex flex-col items-center">
                <div id="nodeB" class="w-8 h-8 rounded-full bg-emerald-600 flex items-center justify-center text-white font-bold text-xs shadow-lg transition-all">B</div>
                <span id="nodeBLabel" class="text-[10px] text-emerald-300 mt-0.5 font-bold">Ngã tư Phố Lớn</span>
              </div>

              <!-- Node C (Bottom) -->
              <div class="absolute bottom-2 left-1/2 -translate-x-1/2 flex flex-col items-center">
                <div id="nodeC" class="w-8 h-8 rounded-full bg-slate-700 flex items-center justify-center text-white font-bold text-xs shadow-lg transition-all">C</div>
                <span id="nodeCLabel" class="text-[10px] text-slate-400 mt-0.5 font-bold">Đường Vành đai C</span>
              </div>

              <!-- Node D -->
              <div class="absolute right-8 flex flex-col items-center">
                <div class="w-8 h-8 rounded-full bg-rose-500 flex items-center justify-center text-white font-bold text-xs shadow-lg">D</div>
                <span class="text-[10px] text-slate-300 mt-1 font-bold">Điểm Đến</span>
              </div>
            </div>

            <!-- LEGEND -->
            <div class="flex items-center justify-between text-[11px] text-slate-400">
              <span class="flex items-center gap-1.5"><span class="w-3 h-3 rounded-full bg-emerald-500"></span> Tuyến được chọn</span>
              <span class="flex items-center gap-1.5"><span class="w-3 h-3 rounded-full bg-slate-600"></span> Tuyến phụ</span>
              <span class="flex items-center gap-1.5"><span class="w-3 h-3 rounded-full bg-rose-500 traffic-pulse"></span> Đoạn kẹt xe</span>
            </div>
          </div>

          <!-- ROUTE METRICS & AI RECOMMENDATION -->
          <div class="p-5 rounded-xl bg-slate-950 border border-slate-800 space-y-3 flex flex-col justify-between text-xs">
            <div class="space-y-2.5">
              <div class="font-bold text-slate-300 flex items-center gap-1.5">
                <i class="ph ph-gauge text-blue-400 text-sm"></i>
                <span>Chỉ số hành trình thời gian thực:</span>
              </div>
              <div class="p-3 rounded-lg bg-slate-900 border border-slate-800 space-y-1.5">
                <div class="flex justify-between">
                  <span class="text-slate-400">Thời gian dự kiến (ETA):</span>
                  <span id="etaVal" class="font-bold text-emerald-400">14 phút</span>
                </div>
                <div class="flex justify-between">
                  <span class="text-slate-400">Quãng đường:</span>
                  <span id="distVal" class="font-bold text-slate-200">7.2 km</span>
                </div>
                <div class="flex justify-between">
                  <span class="text-slate-400">Tình trạng tuyến:</span>
                  <span id="trafficCondition" class="font-bold text-emerald-400">Tốc độ 45 km/h</span>
                </div>
              </div>
            </div>

            <div id="aiNavMessage" class="p-3 rounded-lg bg-blue-950/60 border border-blue-800 text-blue-200 text-[11px] leading-relaxed">
              <strong>Hệ thống Google Maps AI:</strong> Tuyến đường qua Ngã tư B là tối ưu nhất. Các cảm biến GPS từ smartphone lưu thông cho thấy đường thông thoáng.
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 5: HOẠT ĐỘNG LUYỆN TẬP -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">5</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Hoạt động luyện tập (SGK Trang 13)</h2>
          <p class="text-xs text-slate-500">Khảo sát ứng dụng AI tương tác bằng thị giác hình ảnh và phân tích nguy cơ vũ khí sát thương tự hành</p>
        </div>
      </div>

      <div class="grid md:grid-cols-2 gap-6 text-xs md:text-sm">
        <!-- BÀI 1 -->
        <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-800 text-sm flex items-center gap-2">
            <span class="w-6 h-6 rounded-md bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold">1</span>
            <span>Ứng dụng AI sử dụng hình ảnh để tương tác</span>
          </h3>
          <p class="text-slate-600 leading-relaxed">
            Nếu ChatGPT dùng ngôn ngữ văn bản để giao tiếp, thì các hệ thống AI dưới đây sử dụng hình ảnh thu thập từ camera:
          </p>
          <div class="space-y-2 text-slate-700">
            <div class="p-2.5 rounded-lg bg-white border border-slate-200">
              <strong>1. Apple Face ID:</strong> Chiếu 30.000 điểm hồng ngoại quét mô hình 3D khuôn mặt, mở khoá tức thì dù trời tối hay đeo kính.
            </div>
            <div class="p-2.5 rounded-lg bg-white border border-slate-200">
              <strong>2. Google Lens:</strong> Chụp ảnh hoa lá, động vật hoặc biển hiệu tiếng nước ngoài để AI nhận dạng và dịch thuật tức thì.
            </div>
            <div class="p-2.5 rounded-lg bg-white border border-slate-200">
              <strong>3. Xe tự hành Tesla:</strong> Mạng nơ-ron xử lí 8 camera xung quanh xe để phân loại làn đường, người đi bộ và biển báo tốc độ.
            </div>
            <div class="p-2.5 rounded-lg bg-white border border-slate-200">
              <strong>4. Thị giác y khoa:</strong> Phân tích hình ảnh chụp cắt lớp vi tính CT/MRI để phát hiện tổn thương phổi và khối u não.
            </div>
          </div>
        </div>

        <!-- BÀI 2 -->
        <div class="p-5 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
          <h3 class="font-bold text-slate-800 text-sm flex items-center gap-2">
            <span class="w-6 h-6 rounded-md bg-rose-100 text-rose-700 flex items-center justify-center font-bold">2</span>
            <span>Vì sao cần cấm AI điều khiển vũ khí sát thương?</span>
          </h3>
          <p class="text-slate-600 leading-relaxed">
            Bốn lí do cốt lõi theo hướng dẫn của tác giả Sách giáo viên (SGV Trang 29 - 30):
          </p>
          <div class="space-y-2 text-slate-700">
            <div class="p-2.5 rounded-lg bg-white border border-slate-200">
              <strong>1. Quyết định sai lầm thảm khốc:</strong> Môi trường chiến trường hỗn loạn khiến AI dễ nhầm lẫn thường dân với quân đối phương.
            </div>
            <div class="p-2.5 rounded-lg bg-white border border-slate-200">
              <strong>2. Bị hack và chiếm quyền:</strong> Kẻ thù có thể đầu độc dữ liệu hoặc hack vũ khí AI quay sang bắn chính phe mình.
            </div>
            <div class="p-2.5 rounded-lg bg-white border border-slate-200">
              <strong>3. Hạ thấp ngưỡng chiến tranh:</strong> Không tổn thất sinh mạng binh lính của phe tấn công sẽ kích thích các cuộc xung đột vũ trang.
            </div>
            <div class="p-2.5 rounded-lg bg-white border border-slate-200">
              <strong>4. Vi phạm quyền sống con người:</strong> Máy móc vô cảm không bao giờ được phép phán quyết mạng sống con người.
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 6: HOẠT ĐỘNG VẬN DỤNG -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">6</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Hoạt động vận dụng thực tế (SGK Trang 13)</h2>
          <p class="text-xs text-slate-500">Giải mã 5 biểu hiện "thông minh" của ứng dụng tìm đường Google Maps trong đời sống hằng ngày</p>
        </div>
      </div>

      <div class="grid md:grid-cols-5 gap-3 text-xs">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="w-7 h-7 rounded-lg bg-blue-100 text-blue-700 flex items-center justify-center font-bold">1</div>
          <h4 class="font-bold text-slate-800">Big Data GPS</h4>
          <p class="text-slate-600 leading-relaxed">
            Thu thập liên tục toạ độ và vận tốc thực tế từ hàng trăm triệu thiết bị smartphone đang di chuyển trên đường.
          </p>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold">2</div>
          <h4 class="font-bold text-slate-800">Dự báo kẹt xe (ML)</h4>
          <p class="text-slate-600 leading-relaxed">
            Sử dụng Học máy phân tích mô hình mật độ xe theo lịch sử giờ cao điểm để tính toán thời gian đến (ETA) chính xác.
          </p>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="w-7 h-7 rounded-lg bg-amber-100 text-amber-700 flex items-center justify-center font-bold">3</div>
          <h4 class="font-bold text-slate-800">Đổi tuyến tức thời</h4>
          <p class="text-slate-600 leading-relaxed">
            Phát hiện tai nạn hoặc thi công phía trước, AI lập tức đề xuất tuyến đường tránh thông thoáng hơn để tiết kiệm thời gian.
          </p>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="w-7 h-7 rounded-lg bg-purple-100 text-purple-700 flex items-center justify-center font-bold">4</div>
          <h4 class="font-bold text-slate-800">Gợi ý địa điểm</h4>
          <p class="text-slate-600 leading-relaxed">
            Tự động gợi ý cây xăng, quán ăn, khách sạn dọc hành trình và hiển thị mức độ đông đúc theo thời gian thực.
          </p>
        </div>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <div class="w-7 h-7 rounded-lg bg-rose-100 text-rose-700 flex items-center justify-center font-bold">5</div>
          <h4 class="font-bold text-slate-800">Trợ lí giọng nói & AR</h4>
          <p class="text-slate-600 leading-relaxed">
            Tích hợp trợ lí Google Assistant chỉ đường rảnh tay khi lái xe và công nghệ Live View AR chỉ hướng 3D trên camera.
          </p>
        </div>
      </div>
    </section>

    <!-- SECTION 7: ĐÁNH GIÁ KIỂM TRA 3 ĐỊNH DẠNG TRẮC NGHIỆM -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">7</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Kiểm tra đánh giá 3 định dạng trắc nghiệm (Chuẩn GDPT 2018)</h2>
          <p class="text-xs text-slate-500">Đầy đủ 3 định dạng đề thi mới: Trắc nghiệm 4 lựa chọn, Trắc nghiệm Đúng/Sai và Điền khuyết trả lời ngắn</p>
        </div>
      </div>

      <!-- DẠNG 1: 4 LỰA CHỌN -->
      <div class="space-y-4">
        <h3 class="font-bold text-sm text-slate-800 flex items-center gap-2">
          <span class="px-2 py-0.5 rounded bg-blue-100 text-blue-800 text-xs">Phần I</span>
          <span>Câu hỏi trắc nghiệm nhiều phương án lựa chọn (Chọn 1 đáp án đúng nhất)</span>
        </h3>

        <!-- CÂU 1 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <p class="font-semibold text-slate-800">
            <strong>Câu 1:</strong> Phần mềm y tế IBM Watson for Oncology được ứng dụng chủ yếu nhằm mục đích nào sau đây?
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            <label class="p-2.5 rounded-lg border border-slate-200 bg-white hover:bg-emerald-50 cursor-pointer flex items-center gap-2">
              <input type="radio" name="q1" value="A"> A. Trực tiếp thực hiện ca phẫu thuật thay thế bác sĩ ngoại khoa
            </label>
            <label class="p-2.5 rounded-lg border border-slate-200 bg-white hover:bg-emerald-50 cursor-pointer flex items-center gap-2">
              <input type="radio" name="q1" value="B"> B. Phân tích dữ liệu bệnh án hỗ trợ đưa ra phác đồ điều trị ung thư
            </label>
            <label class="p-2.5 rounded-lg border border-slate-200 bg-white hover:bg-emerald-50 cursor-pointer flex items-center gap-2">
              <input type="radio" name="q1" value="C"> C. Tự động cấp phát thuốc và thanh toán bảo hiểm xã hội
            </label>
            <label class="p-2.5 rounded-lg border border-slate-200 bg-white hover:bg-emerald-50 cursor-pointer flex items-center gap-2">
              <input type="radio" name="q1" value="D"> D. Sản xuất các loại vắc-xin phòng ngừa bệnh truyền nhiễm
            </label>
          </div>
        </div>

        <!-- CÂU 2 -->
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <p class="font-semibold text-slate-800">
            <strong>Câu 2:</strong> Vấn đề "hộp đen" (Black box) trong các hệ thống Trí tuệ nhân tạo hiện đại đề cập đến nguy cơ nào?
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            <label class="p-2.5 rounded-lg border border-slate-200 bg-white hover:bg-emerald-50 cursor-pointer flex items-center gap-2">
              <input type="radio" name="q2" value="A"> A. Thiết bị phần cứng của AI luôn được sơn màu đen để giữ bí mật
            </label>
            <label class="p-2.5 rounded-lg border border-slate-200 bg-white hover:bg-emerald-50 cursor-pointer flex items-center gap-2">
              <input type="radio" name="q2" value="B"> B. AI chỉ có thể hoạt động trong môi trường phòng thí nghiệm tối
            </label>
            <label class="p-2.5 rounded-lg border border-slate-200 bg-white hover:bg-emerald-50 cursor-pointer flex items-center gap-2">
              <input type="radio" name="q2" value="C"> C. Sự thiếu minh bạch khi con người không thể giải thích cặn kẽ tại sao AI đưa ra quyết định
            </label>
            <label class="p-2.5 rounded-lg border border-slate-200 bg-white hover:bg-emerald-50 cursor-pointer flex items-center gap-2">
              <input type="radio" name="q2" value="D"> D. Dung lượng bộ nhớ lưu trữ của AI bị giới hạn không thể nâng cấp
            </label>
          </div>
        </div>
      </div>

      <!-- DẠNG 2: ĐÚNG / SAI -->
      <div class="space-y-4 pt-4 border-t border-slate-200">
        <h3 class="font-bold text-sm text-slate-800 flex items-center gap-2">
          <span class="px-2 py-0.5 rounded bg-emerald-100 text-emerald-800 text-xs">Phần II</span>
          <span>Câu hỏi trắc nghiệm Đúng/Sai (Mỗi ý chọn Đúng hoặc Sai)</span>
        </h3>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <p class="font-semibold text-slate-800">
            <strong>Câu 3:</strong> Khi thảo luận về các nguy cơ và quy định đạo đức của Trí tuệ nhân tạo trong tương lai:
          </p>
          <div class="space-y-2 text-xs">
            <div class="p-2.5 rounded-lg bg-white border border-slate-200 flex items-center justify-between">
              <span>a) AI tự động hoá có thể dẫn đến áp lực thất nghiệp cho cả lao động chân tay và trí óc.</span>
              <div class="flex items-center gap-3">
                <label><input type="radio" name="tf_a" value="T"> Đúng</label>
                <label><input type="radio" name="tf_a" value="F"> Sai</label>
              </div>
            </div>
            <div class="p-2.5 rounded-lg bg-white border border-slate-200 flex items-center justify-between">
              <span>b) Các chuyên gia ủng hộ việc giao toàn quyền quyết định kích hoạt vũ khí hạt nhân cho AI nhằm đảm bảo phản xạ nhanh nhất.</span>
              <div class="flex items-center gap-3">
                <label><input type="radio" name="tf_b" value="T"> Đúng</label>
                <label><input type="radio" name="tf_b" value="F"> Sai</label>
              </div>
            </div>
            <div class="p-2.5 rounded-lg bg-white border border-slate-200 flex items-center justify-between">
              <span>c) ChatGPT thể hiện khả năng suy luận thông qua việc đọc hiểu câu hỏi và phát hiện lỗi lập trình.</span>
              <div class="flex items-center gap-3">
                <label><input type="radio" name="tf_c" value="T"> Đúng</label>
                <label><input type="radio" name="tf_c" value="F"> Sai</label>
              </div>
            </div>
            <div class="p-2.5 rounded-lg bg-white border border-slate-200 flex items-center justify-between">
              <span>d) Google Maps chỉ sử dụng bản đồ vệ tinh tĩnh chứ hoàn toàn không thu thập dữ liệu di chuyển thời gian thực của người dùng.</span>
              <div class="flex items-center gap-3">
                <label><input type="radio" name="tf_d" value="T"> Đúng</label>
                <label><input type="radio" name="tf_d" value="F"> Sai</label>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- DẠNG 3: TRẢ LỜI NGẮN / ĐIỀN KHUYẾT -->
      <div class="space-y-4 pt-4 border-t border-slate-200">
        <h3 class="font-bold text-sm text-slate-800 flex items-center gap-2">
          <span class="px-2 py-0.5 rounded bg-purple-100 text-purple-800 text-xs">Phần III</span>
          <span>Câu hỏi trắc nghiệm điền khuyết / trả lời ngắn</span>
        </h3>

        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 text-xs md:text-sm">
          <p class="font-semibold text-slate-800">
            <strong>Câu 4:</strong> Điền các thuật ngữ công nghệ chính xác vào ô trống:
          </p>
          <div class="space-y-3 text-slate-700 leading-relaxed text-xs">
            <p>
              1. Thế hệ AI có khả năng tự động sáng tạo nội dung văn bản, hình ảnh, âm thanh mới được gọi là AI 
              <input type="text" id="blank1" class="blank-input" placeholder="..."> (tiếng Anh là Generative AI).
            </p>
            <p>
              2. Ứng dụng bản đồ Google Maps sử dụng dữ liệu định vị 
              <input type="text" id="blank2" class="blank-input" placeholder="..."> từ điện thoại người dùng để nhận biết mật độ kẹt xe trên đường phố.
            </p>
          </div>
        </div>
      </div>

      <!-- NÚT CHẤM ĐIỂM -->
      <div class="pt-2 flex flex-col md:flex-row items-center justify-between gap-4">
        <button onclick="gradeAllQuizzes()" class="w-full md:w-auto px-6 py-2.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-sm shadow transition flex items-center justify-center gap-2">
          <i class="ph ph-check-circle text-lg"></i>
          <span>Chấm điểm bài kiểm tra ngay</span>
        </button>
        <div id="quizResultDisplay" class="hidden text-sm font-bold text-emerald-800"></div>
      </div>
    </section>

    <!-- SECTION 8: HƯỚNG DẪN GIẢI TOÀN BỘ CÂU HỎI SGK / SGV (COLLAPSIBLE TOGGLES) -->
    <section class="bg-white rounded-2xl p-6 md:p-8 border border-slate-200 shadow-sm space-y-6">
      <div class="flex items-center gap-3 border-b border-slate-100 pb-4">
        <div class="w-10 h-10 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center text-xl font-bold">8</div>
        <div>
          <h2 class="text-xl font-bold text-slate-800">Đáp án tác giả & Hướng dẫn giải chi tiết toàn bộ bài tập SGK & SGV (Câu 1 - 9)</h2>
          <p class="text-xs text-slate-500">Chuẩn tài liệu Sách giáo viên (SGV Trang 26 - 32) có nút bấm toggle ẩn/hiện đáp án tác giả</p>
        </div>
      </div>

      <div class="space-y-4">
        <!-- ITEM 1 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt2_1')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Câu 1: Khởi động (SGK Trang 9 - Hướng dẫn SGV Trang 26 - 28) - Hai quan điểm tương lai AI
            </span>
            <i id="icon_sbt2_1" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt2_1" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đề bài:</strong> Em ủng hộ quan điểm nào trong hai quan điểm sau: (1) AI sẽ thông minh hơn nhiều và thay thế hoàn toàn con người; (2) AI có thể làm được nhiều việc nhưng không thể thay thế con người?</p>
            <p><strong>Đáp án tác giả chuẩn (SGV Trang 26 - 28):</strong> Cả hai quan điểm đều có cơ sở khoa học và lập luận xác đáng:</p>
            <ul class="list-disc list-inside space-y-1 text-slate-600">
              <li><strong>Ủng hộ quan điểm 1:</strong> AI xử lí dữ liệu lớn với tốc độ và độ chính xác vượt xa não bộ con người, tự học hỏi liên tục không biết mệt mỏi, sẽ làm chủ các ngành tự động hoá, phân tích tài chính và chẩn đoán y tế.</li>
              <li><strong>Ủng hộ quan điểm 2:</strong> AI dẫu tinh vi vẫn là cỗ máy mô phỏng thuật toán; AI hoàn toàn thiếu cảm xúc, không có ý thức, lòng trắc ẩn và trực giác sáng tạo bản nguyên. Các quyết định phức tạp về mặt đạo đức, pháp lí và nhân văn bắt buộc phải có sự phán xét của con người.</li>
              <li><strong>Kết luận sư phạm:</strong> Tương lai nằm ở sự cân bằng hợp tác: AI phát triển mạnh mẽ như một công cụ <em>'trí tuệ tăng cường' (Augmented Intelligence)</em> đồng hành và mở rộng năng lực của con người, chứ không thể thay thế hoàn toàn vị thế chủ thể của con người trong xã hội.</li>
            </ul>
          </div>
        </div>

        <!-- ITEM 2 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt2_2')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Câu 2: Hoạt động 1 (SGK Trang 9 - Hướng dẫn SGV Trang 27) - Các lĩnh vực phát triển nhờ AI
            </span>
            <i id="icon_sbt2_2" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt2_2" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đề bài:</strong> Hãy chỉ ra một vài lĩnh vực mà em tìm hiểu được qua phương tiện thông tin đại chúng và Internet đang có thay đổi lớn lao nhờ ứng dụng AI.</p>
            <p><strong>Đáp án tác giả chuẩn:</strong></p>
            <ul class="list-disc list-inside space-y-1 text-slate-600">
              <li><strong>Hậu cần (Logistics):</strong> Tối ưu hoá hải trình và tuyến đường giao hàng chặng cuối, dự báo nhu cầu kho bãi, robot tự hành bốc dỡ hàng trong kho thông minh (như kho tự động của Amazon).</li>
              <li><strong>Bảo mật & An ninh mạng:</strong> Giám sát lưu lượng mạng 24/7, phát hiện sớm các cuộc tấn công DDoS và mã độc tống tiền (Ransomware), ngăn chặn gian lận giao dịch tức thì.</li>
              <li><strong>Năng lượng & Môi trường:</strong> Điều phối mạng lưới điện thông minh (Smart Grid), dự báo sản lượng điện gió, điện mặt trời và giám sát biến đổi khí hậu thông qua ảnh vệ tinh AIoT.</li>
            </ul>
          </div>
        </div>

        <!-- ITEM 3 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt2_3')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Câu 3: Câu hỏi Củng cố Mục 1 (SGK Trang 10 - SGV Trang 28) - Đột phá của AI trong các lĩnh vực
            </span>
            <i id="icon_sbt2_3" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt2_3" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đề bài:</strong> Hãy chỉ ra một vài lĩnh vực có sự phát triển đột phá nhờ những thành tựu của AI.</p>
            <p><strong>Đáp án tác giả chuẩn:</strong> Nêu ít nhất 3 lĩnh vực tiêu biểu:</p>
            <ul class="list-disc list-inside space-y-1 text-slate-600">
              <li><strong>Y học:</strong> Ứng dụng IBM Watson for Oncology và các mô hình thị giác máy tính giúp chẩn đoán sớm ung thư, đọc phim cộng hưởng từ (MRI) chính xác hơn mắt thường.</li>
              <li><strong>Giao thông:</strong> Sự ra đời của xe tự hành cấp độ cao (Tesla, Waymo) và hệ thống camera giao thông thông minh tự động phạt nguội, điều tiết chu kì đèn tín hiệu.</li>
              <li><strong>Tài chính ngân hàng:</strong> Hệ thống phát hiện gian lận tự động khoá thẻ khi có giao dịch bất thường trong vài phần nghìn giây; hệ thống chấm điểm tín dụng tự động hoá.</li>
            </ul>
          </div>
        </div>

        <!-- ITEM 4 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt2_4')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Câu 4: Hoạt động 2 (SGK Trang 11 - SGV Trang 28) - Những hình dung về tương lai của AI
            </span>
            <i id="icon_sbt2_4" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt2_4" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đề bài:</strong> Trên cơ sở những thông tin về sự phát triển của AI ngày nay, hãy cho biết những suy nghĩ của em về tương lai của AI.</p>
            <p><strong>Đáp án tác giả chuẩn:</strong> Định hướng học sinh trình bày xoay quanh 3 trục chính:</p>
            <ul class="list-disc list-inside space-y-1 text-slate-600">
              <li><strong>Phạm vi ứng dụng ngày càng sâu rộng:</strong> AI sẽ thâm nhập vào mọi ngóc ngách của đời sống, từ robot gia đình, trợ lí chăm sóc người già đến thám hiểm không gian vũ trụ.</li>
              <li><strong>Mức độ thông minh tiệm cận AGI:</strong> AI không chỉ dừng lại ở các tác vụ hẹp (Narrow AI) mà sẽ tiến dần đến Trí tuệ nhân tạo tổng quát (AGI), có khả năng chuyển giao tri thức liên ngành và sáng tạo nghệ thuật độc lập.</li>
              <li><strong>Thách thức xã hội to lớn:</strong> Cần sự phối hợp ba bên giữa Chính phủ (ban hành luật đạo đức AI), Doanh nghiệp (đầu tư an toàn và bảo mật) và Người dân (nâng cao năng lực số, chủ động thích ứng nghề nghiệp).</li>
            </ul>
          </div>
        </div>

        <!-- ITEM 5 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt2_5')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Câu 5: Củng cố 1 Mục 2 (SGK Trang 13 - SGV Trang 28 - 29) - Ứng dụng AI đọc hiểu ngôn ngữ
            </span>
            <i id="icon_sbt2_5" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt2_5" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đề bài:</strong> Trên cơ sở các phân tích về khả năng xử lí ngôn ngữ của ChatGPT ở trên, hãy chỉ ra một vài ví dụ ứng dụng AI cũng có khả năng đọc hiểu, trả lời câu hỏi của người dùng.</p>
            <p><strong>Đáp án tác giả chuẩn:</strong></p>
            <ul class="list-disc list-inside space-y-1 text-slate-600">
              <li><strong>Trợ lí ảo giọng nói:</strong> Siri (Apple), Google Assistant, Amazon Alexa có khả năng nghe hiểu khẩu lệnh ngôn ngữ tự nhiên, tra cứu thông tin thời tiết, đặt báo thức và điều khiển thiết bị nhà thông minh.</li>
              <li><strong>Chatbot chăm sóc khách hàng:</strong> Hệ thống chatbot trên website các ngân hàng (Vietcombank, MB Bank, Techcombank) và các sàn thương mại điện tử (Shopee, Lazada) tự động giải đáp thắc mắc về số dư, trạng thái đơn hàng 24/7.</li>
              <li><strong>Công cụ dịch thuật thông minh:</strong> Google Translate, DeepL hiểu ngữ cảnh câu và thành ngữ để dịch tự nhiên giữa hàng trăm thứ tiếng.</li>
              <li><strong>Nền tảng giáo dục thông minh:</strong> Coursera, Duolingo sử dụng AI để chấm bài tự luận tiếng Anh và giải thích chi tiết lỗi ngữ pháp.</li>
            </ul>
          </div>
        </div>

        <!-- ITEM 6 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt2_6')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Câu 6: Củng cố 2 Mục 2 (SGK Trang 13 - SGV Trang 29) - Các nguy cơ cảnh báo của AI
            </span>
            <i id="icon_sbt2_6" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt2_6" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đề bài:</strong> Hãy nêu một số nguy cơ có thể xảy ra liên quan tới việc phát triển AI.</p>
            <p><strong>Đáp án tác giả chuẩn:</strong> Bên cạnh 4 nguy cơ trong SGK (Thất nghiệp, Xâm phạm riêng tư, Hộp đen thiếu minh bạch, Rủi ro an ninh an toàn), có thể nêu thêm các khía cạnh xã hội theo SGV:</p>
            <ul class="list-disc list-inside space-y-1 text-slate-600">
              <li><strong>Trầm trọng hoá bất bình đẳng xã hội:</strong> Các tập đoàn công nghệ và quốc gia nắm giữ độc quyền siêu máy tính AI sẽ chi phối phần còn lại của thế giới.</li>
              <li><strong>Tội phạm mạng và vũ khí tự động hoá:</strong> Kẻ xấu dùng AI để tạo mã độc tự biến hình tinh vi hoặc deepfake lừa đảo tài chính qua mạng.</li>
              <li><strong>Xói mòn giá trị đạo đức con người:</strong> Con người trở nên phụ thuộc thụ động vào máy móc, giảm sút năng lực tư duy độc lập và suy thoái các mối quan hệ tình cảm đời thực.</li>
            </ul>
          </div>
        </div>

        <!-- ITEM 7 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt2_7')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Câu 7: Luyện tập 1 (SGK Trang 13 - Hướng dẫn SGV Trang 29) - Ứng dụng AI dùng hình ảnh tương tác
            </span>
            <i id="icon_sbt2_7" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt2_7" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đề bài:</strong> ChatGPT là hệ thống AI sử dụng ngôn ngữ để tương tác với con người. Hãy nêu một vài ứng dụng AI sử dụng hình ảnh để tương tác.</p>
            <p><strong>Đáp án tác giả chuẩn:</strong></p>
            <ul class="list-disc list-inside space-y-1 text-slate-600">
              <li><strong>1. Face ID (Apple):</strong> Camera TrueDepth chiếu 30.000 điểm hồng ngoại quét 3D khuôn mặt để mở khoá điện thoại ngay cả khi đeo khẩu trang hay trong bóng tối.</li>
              <li><strong>2. Google Lens:</strong> Chụp ảnh đồ vật, hoa lá, biển báo tiếng nước ngoài để AI nhận dạng và cung cấp thông tin tra cứu tức thì.</li>
              <li><strong>3. Thị giác xe tự lái (Tesla, Waymo):</strong> Camera quang học 360 độ nhận diện thời gian thực làn đường, người đi bộ, biển báo tốc độ và đèn giao thông.</li>
              <li><strong>4. Ứng dụng vẽ ảnh tạo sinh (Midjourney, DALL-E):</strong> Người dùng đưa vào ảnh phác thảo để AI tạo ra tác phẩm hoàn chỉnh theo phong cách mong muốn.</li>
            </ul>
          </div>
        </div>

        <!-- ITEM 8 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt2_8')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Câu 8: Luyện tập 2 (SGK Trang 13 - Hướng dẫn SGV Trang 29 - 30) - Cấm vũ khí sát thương tự hành
            </span>
            <i id="icon_sbt2_8" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt2_8" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đề bài:</strong> Vì sao cần ngăn cấm việc giao toàn quyền quyết định cho AI điều khiển vũ khí sát thương?</p>
            <p><strong>Đáp án tác giả chuẩn (4 Lí do cốt lõi theo SGV):</strong></p>
            <ol class="list-decimal list-inside space-y-1 text-slate-600">
              <li><strong>Nguy cơ quyết định sai lầm thảm khốc:</strong> Cảm biến và thuật toán AI có thể nhầm lẫn dân thường vô tội với lực lượng đối kháng trong bối cảnh chiến trường phức tạp.</li>
              <li><strong>Nguy cơ bị tấn công mạng:</strong> Vũ khí AI có thể bị hacker đầu độc dữ liệu huấn luyện hoặc chiếm quyền điều khiển, quay sang tấn công chính mục tiêu dân sự.</li>
              <li><strong>Kích động chạy đua vũ trang:</strong> Vũ khí tự động giá rẻ không gây tổn thất sinh mạng quân lính phe tấn công sẽ làm giảm ngưỡng quyết định phát động chiến tranh của các thế lực hiếu chiến.</li>
              <li><strong>Vi phạm đạo đức và quyền sống:</strong> Sinh mệnh con người là tối thượng; để một cỗ máy thuật toán vô cảm quyết định sự sinh tử của con người là sự suy đồi nhân tính và vi phạm nghiêm trọng luật nhân đạo quốc tế.</li>
            </ol>
          </div>
        </div>

        <!-- ITEM 9 -->
        <div class="rounded-xl border border-slate-200 overflow-hidden">
          <button onclick="toggleSbtAnswer('sbt2_9')" class="w-full p-4 bg-slate-50 hover:bg-emerald-50/50 flex items-center justify-between text-left transition">
            <span class="font-bold text-sm text-slate-800 flex items-center gap-2">
              <i class="ph ph-question text-emerald-600 text-base"></i>
              Câu 9: Vận dụng (SGK Trang 13 - Hướng dẫn SGV Trang 30 - 31) - Biểu hiện thông minh của Google Maps
            </span>
            <i id="icon_sbt2_9" class="ph ph-caret-down text-slate-500 transition-transform"></i>
          </button>
          <div id="ans_sbt2_9" class="hidden p-5 bg-white border-t border-slate-200 text-xs md:text-sm text-slate-700 space-y-2 leading-relaxed">
            <p><strong>Đề bài:</strong> Hãy tìm hiểu cách thức hoạt động của ứng dụng tìm đường trên Google Maps để nhận biết các biểu hiện 'thông minh' của ứng dụng này.</p>
            <p><strong>Đáp án tác giả chuẩn (Tóm tắt 5 biểu hiện thông minh):</strong></p>
            <ul class="list-disc list-inside space-y-1 text-slate-600">
              <li><strong>1. Thu thập dữ liệu lớn thời gian thực:</strong> Tổng hợp dữ liệu GPS và tốc độ di chuyển thực tế từ hàng trăm triệu thiết bị smartphone Android/iOS đang lưu thông trên đường.</li>
              <li><strong>2. Tối ưu hoá lộ trình bằng Machine Learning:</strong> Không chỉ tìm đường ngắn nhất về khoảng cách địa lí, AI còn phân tích mô hình lưu lượng xe theo từng khung giờ trong tuần để tính toán thời gian di chuyển (ETA) chính xác.</li>
              <li><strong>3. Cập nhật giao thông và tự động đổi tuyến tránh:</strong> Khi phát hiện phía trước xảy ra ùn tắc hoặc tai nạn, AI tự động vẽ lại tuyến đường mới thông thoáng hơn để tiết kiệm thời gian.</li>
              <li><strong>4. Tích hợp dữ liệu khu vực và gợi ý thông minh:</strong> Tự động gợi ý cây xăng, quán ăn, khách sạn dọc hành trình và hiển thị mức độ đông đúc theo thời gian thực.</li>
              <li><strong>5. Giao diện giọng nói và Street View:</strong> Tích hợp trợ lí Google Assistant ra lệnh giọng nói rảnh tay an toàn khi lái xe và công nghệ Live View AR chỉ hướng 3D trên màn hình camera.</li>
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
        <span>Tin học 12 (KNTT) • Bài 2: Trí tuệ nhân tạo trong khoa học và đời sống</span>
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
        const narrativeText = "Bài hai: Trí tuệ nhân tạo trong khoa học và đời sống. Môn Tin học lớp mười hai, bộ sách Kết nối tri thức với cuộc sống. Sau bài học này, các em sẽ nắm được những thành tựu vượt bậc của trí tuệ nhân tạo trong y tế, giao thông, sản xuất, tài chính và giáo dục; hiểu rõ các đặc trưng cốt lõi của mô hình ngôn ngữ lớn ChatGPT gồm có tri thức, khả năng suy luận logic và khả năng học thích ứng; đồng thời nhận diện sâu sắc bốn nguy cơ cảnh báo lớn gồm áp lực thất nghiệp, xâm phạm quyền riêng tư, tính thiếu minh bạch hộp đen và rủi ro an ninh an toàn. Đặc biệt, các em sẽ hiểu vì sao cộng đồng quốc tế tuyệt đối ngăn cấm việc giao quyền quyết định cho AI điều khiển vũ khí sát thương tự hành. Chúc các em học tập thật tốt!";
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

    // 3. Debate View Selector
    function selectDebateView(viewId) {
      const box = document.getElementById('debateResultBox');
      if (viewId === 1) {
        box.innerHTML = `<div class="font-bold flex items-center gap-2"><i class="ph ph-check-circle text-blue-600 text-base"></i><span>Em chọn Quan điểm 1 (AI thay thế con người):</span></div>
        <p class="leading-relaxed"><strong>Phân tích lập luận:</strong> Quan điểm này phản ánh niềm tin vào sức mạnh tính toán vô hạn của công nghệ. AI đang làm chủ các dây chuyền lắp ráp tự động, chẩn đoán bệnh ung thư và giao dịch chứng khoán. Tuy nhiên, AI vẫn hoàn toàn thiếu cảm xúc, không có lương tâm và ý thức bản nguyên, do đó không thể thay thế con người trong các quyết định nhân văn và đạo đức xã hội.</p>`;
      } else {
        box.innerHTML = `<div class="font-bold flex items-center gap-2"><i class="ph ph-check-circle text-amber-600 text-base"></i><span>Em chọn Quan điểm 2 (AI không thể thay thế con người):</span></div>
        <p class="leading-relaxed"><strong>Phân tích lập luận:</strong> Quan điểm này nhấn mạnh bản sắc độc nhất của con người về cảm xúc, tình yêu thương, tư duy sáng tạo nghệ thuật độc bản và trách nhiệm đạo đức. Điểm cân bằng tối ưu là phát triển AI đóng vai trò <em>'trí tuệ tăng cường'</em> giúp giải phóng con người khỏi công việc lặp lại, nâng cao năng suất chung của toàn xã hội.</p>`;
      }
    }

    // 4. Theory Tab Switcher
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

    // 5. Lab 1: ChatGPT Code Debugger
    function runBuggyCode() {
      const box = document.getElementById('aiChatBox');
      box.innerHTML = `<div class="text-rose-400 font-mono space-y-1">
        <p><strong>[Terminal Error Output]:</strong></p>
        <p>File "program_factorial.py", line 2</p>
        <p>&nbsp;&nbsp;&nbsp;&nbsp;if n = 0:</p>
        <p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;^</p>
        <p><strong>SyntaxError:</strong> invalid syntax. Maybe you meant '==' or ':=' instead of '='?</p>
        <p class="text-slate-400 mt-2">Trình thông dịch Python dừng thực thi do lỗi cú pháp phép gán ở dòng 2 và lỗi kiểu dữ liệu ở dòng 7.</p>
      </div>`;
    }

    function requestAiDebug() {
      const box = document.getElementById('aiChatBox');
      const badge = document.getElementById('aiThinkingBadge');
      badge.classList.remove('hidden');
      box.innerHTML = `<div class="text-slate-400 italic">ChatGPT đang đọc hiểu mã nguồn và tìm kiếm lỗi cú pháp...</div>`;

      setTimeout(() => {
        badge.classList.add('hidden');
        box.innerHTML = `<div class="space-y-2 text-slate-200">
          <div class="font-bold text-emerald-400 flex items-center gap-1.5">
            <i class="ph ph-check-circle"></i>
            <span>ChatGPT đã phân tích và phát hiện 2 lỗi trong chương trình của bạn:</span>
          </div>
          <ol class="list-decimal list-inside space-y-1 text-slate-300">
            <li><strong>Lỗi cú pháp dòng 2:</strong> Bạn viết <code>if n = 0:</code> là phép gán biến. Cần sửa thành phép so sánh bằng: <code>if n == 0:</code></li>
            <li><strong>Lỗi kiểu dữ liệu dòng 7:</strong> Hàm <code>input()</code> luôn trả về kiểu chuỗi (str), làm phép nhân <code>n * factorial(n-1)</code> bị lỗi TypeError. Cần ép kiểu thành số nguyên: <code>num = int(input("Enter a number: "))</code></li>
          </ol>
          <div class="p-2 rounded bg-slate-900 border border-emerald-500/40 text-emerald-300 font-mono text-[11px]">
            ✓ Đoạn code đã sửa hoạt động hoàn hảo và cho ra kết quả giai thừa chính xác!
          </div>
        </div>`;
      }, 700);
    }

    // 6. Lab 2: Google Maps Traffic Optimizer
    let isJammed = false;
    let isAiRerouted = false;

    function toggleTrafficJam() {
      isJammed = !isJammed;
      const path1 = document.getElementById('pathRoute1');
      const path2 = document.getElementById('pathRoute2');
      const nodeB = document.getElementById('nodeB');
      const statusBadge = document.getElementById('routeStatusBadge');
      const etaVal = document.getElementById('etaVal');
      const trafficCondition = document.getElementById('trafficCondition');
      const jamBtn = document.getElementById('jamBtn');
      const aiNavMessage = document.getElementById('aiNavMessage');

      if (isJammed) {
        path1.setAttribute('stroke', '#ef4444');
        path1.classList.add('traffic-pulse');
        nodeB.className = 'w-8 h-8 rounded-full bg-rose-600 flex items-center justify-center text-white font-bold text-xs shadow-lg transition-all traffic-pulse';
        statusBadge.className = 'px-2 py-0.5 rounded text-[11px] font-bold bg-rose-950 text-rose-400 border border-rose-500/30';
        statusBadge.innerText = 'Lộ trình 1: ÙN TẮC NGHIÊM TRỌNG';
        etaVal.className = 'font-bold text-rose-400';
        etaVal.innerText = '48 phút (+34 phút trễ)';
        trafficCondition.className = 'font-bold text-rose-400';
        trafficCondition.innerText = 'Tốc độ 8 km/h (Kẹt xe kéo dài)';
        jamBtn.className = 'px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-700 text-slate-300 transition flex items-center gap-1.5';
        jamBtn.innerText = 'Xoá bỏ tình huống ùn tắc';
        aiNavMessage.className = 'p-3 rounded-lg bg-rose-950/60 border border-rose-800 text-rose-200 text-[11px] leading-relaxed';
        aiNavMessage.innerHTML = '<strong>Cảnh báo Google Maps AI:</strong> Tuyến đường Ngã tư B đang tắc nghẽn nghiêm trọng do sự cố va chạm. Nhấn nút <em>"AI Tối ưu lại tuyến đường"</em> để hệ thống tự động tìm tuyến tránh.';
      } else {
        path1.setAttribute('stroke', '#10b981');
        path1.classList.remove('traffic-pulse');
        path2.setAttribute('stroke', '#475569');
        path2.setAttribute('stroke-width', '4');
        path2.setAttribute('stroke-dasharray', '6');
        nodeB.className = 'w-8 h-8 rounded-full bg-emerald-600 flex items-center justify-center text-white font-bold text-xs shadow-lg transition-all';
        statusBadge.className = 'px-2 py-0.5 rounded text-[11px] font-bold bg-emerald-950 text-emerald-400 border border-emerald-500/30';
        statusBadge.innerText = 'Lộ trình 1: Thông thoáng';
        etaVal.className = 'font-bold text-emerald-400';
        etaVal.innerText = '14 phút';
        trafficCondition.className = 'font-bold text-emerald-400';
        trafficCondition.innerText = 'Tốc độ 45 km/h';
        jamBtn.className = 'px-3 py-1.5 rounded-lg text-xs font-semibold bg-amber-600 hover:bg-amber-500 text-white transition flex items-center gap-1.5';
        jamBtn.innerText = 'Giả lập: Ùn tắc Ngã tư B';
        aiNavMessage.className = 'p-3 rounded-lg bg-blue-950/60 border border-blue-800 text-blue-200 text-[11px] leading-relaxed';
        aiNavMessage.innerHTML = '<strong>Hệ thống Google Maps AI:</strong> Tuyến đường qua Ngã tư B là tối ưu nhất. Mật độ xe lưu thông ở mức thấp.';
      }
    }

    function applyAiReroute() {
      if (!isJammed) {
        alert('Hiện tại lộ trình 1 qua Ngã tư B vẫn thông thoáng nhất! Hãy nhấn nút "Giả lập: Ùn tắc Ngã tư B" để thử nghiệm thuật toán AI đổi tuyến.');
        return;
      }
      const path1 = document.getElementById('pathRoute1');
      const path2 = document.getElementById('pathRoute2');
      const nodeC = document.getElementById('nodeC');
      const statusBadge = document.getElementById('routeStatusBadge');
      const etaVal = document.getElementById('etaVal');
      const distVal = document.getElementById('distVal');
      const trafficCondition = document.getElementById('trafficCondition');
      const aiNavMessage = document.getElementById('aiNavMessage');

      // Swap to Route 2 (C)
      path1.setAttribute('stroke', '#ef4444');
      path1.setAttribute('stroke-width', '3');
      path1.setAttribute('stroke-dasharray', '4');
      path1.classList.remove('traffic-pulse');

      path2.setAttribute('stroke', '#10b981');
      path2.setAttribute('stroke-width', '6');
      path2.removeAttribute('stroke-dasharray');

      nodeC.className = 'w-8 h-8 rounded-full bg-emerald-500 flex items-center justify-center text-white font-bold text-xs shadow-lg transition-all';
      statusBadge.className = 'px-2 py-0.5 rounded text-[11px] font-bold bg-emerald-950 text-emerald-400 border border-emerald-500/30';
      statusBadge.innerText = 'Lộ trình 2 (Tuyến tránh qua C): Đã tối ưu';

      etaVal.className = 'font-bold text-emerald-400';
      etaVal.innerText = '21 phút (Tiết kiệm 27 phút)';
      distVal.innerText = '9.8 km (+2.6 km xa hơn)';
      trafficCondition.className = 'font-bold text-emerald-400';
      trafficCondition.innerText = 'Tốc độ 50 km/h (Đường Vành đai thông thoáng)';

      aiNavMessage.className = 'p-3 rounded-lg bg-emerald-950/80 border border-emerald-600 text-emerald-200 text-[11px] leading-relaxed';
      aiNavMessage.innerHTML = '<strong>✓ AI Google Maps tự động đổi tuyến:</strong> Mặc dù tuyến tránh C dài hơn 2.6 km, nhưng không bị kẹt xe nên giúp bạn tới đích sớm hơn 27 phút! Đây là biểu hiện thông minh dựa trên phân tích dữ liệu lớn thời gian thực.';
    }

    // 7. Toggle SBT Answers
    function toggleSbtAnswer(id) {
      const content = document.getElementById('ans_' + id);
      const icon = document.getElementById('icon_' + id);
      if (content.classList.contains('hidden')) {
        content.classList.remove('hidden');
        if (icon) icon.className = 'ph ph-caret-up text-emerald-600 transition-transform';
      } else {
        content.classList.add('hidden');
        if (icon) icon.className = 'ph ph-caret-down text-slate-500 transition-transform';
      }
    }

    // 8. Grade All Quizzes
    function gradeAllQuizzes() {
      let score = 0;
      let total = 8; // 2 MCQs + 4 TF + 2 Blanks

      // Q1: B
      const q1 = document.querySelector('input[name="q1"]:checked');
      if (q1 && q1.value === 'B') score++;

      // Q2: C
      const q2 = document.querySelector('input[name="q2"]:checked');
      if (q2 && q2.value === 'C') score++;

      // TF: a=T, b=F, c=T, d=F
      const tfa = document.querySelector('input[name="tf_a"]:checked');
      if (tfa && tfa.value === 'T') score++;

      const tfb = document.querySelector('input[name="tf_b"]:checked');
      if (tfb && tfb.value === 'F') score++;

      const tfc = document.querySelector('input[name="tf_c"]:checked');
      if (tfc && tfc.value === 'T') score++;

      const tfd = document.querySelector('input[name="tf_d"]:checked');
      if (tfd && tfd.value === 'F') score++;

      // Blank 1: tạo sinh / tao sinh
      const b1 = document.getElementById('blank1');
      if (b1) {
        const val1 = b1.value.trim().toLowerCase();
        if (val1 === 'tạo sinh' || val1 === 'tao sinh' || val1 === 'generative') {
          score++;
          b1.className = 'blank-input blank-correct';
        } else {
          b1.className = 'blank-input blank-wrong';
        }
      }

      // Blank 2: gps / định vị / toạ độ
      const b2 = document.getElementById('blank2');
      if (b2) {
        const val2 = b2.value.trim().toLowerCase();
        if (val2 === 'gps' || val2.includes('định vị') || val2.includes('dinh vi') || val2.includes('toạ độ') || val2.includes('toa do')) {
          score++;
          b2.className = 'blank-input blank-correct';
        } else {
          b2.className = 'blank-input blank-wrong';
        }
      }

      const display = document.getElementById('quizResultDisplay');
      display.classList.remove('hidden');
      const pct = Math.round((score / total) * 100);
      let feedback = 'Cần ôn tập kĩ hơn lý thuyết SGK!';
      if (score >= 7) feedback = 'Xuất sắc! Em đã nắm rất vững kiến thức Bài 2!';
      else if (score >= 5) feedback = 'Khá tốt! Em đã hiểu các nội dung trọng tâm.';

      display.innerHTML = `Kết quả của em: <span class="text-emerald-600 text-base font-extrabold">${score}/${total} câu (${pct}%)</span> — ${feedback}`;
    }
  </script>
</body>
</html>
'''

    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"[OK] Đã tạo thành công Web tương tác HTML tại: {out_file}")

if __name__ == "__main__":
    generate_lop12_bai02_html()
