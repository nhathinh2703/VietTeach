# -*- coding: utf-8 -*-
"""
Helper script to update index.html with new lesson cards.
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

def insert_lesson_card(
    lesson_number,
    lesson_name,
    description,
    tags,
    lesson_file,
    topic_badge="Lớp 10 • Chủ đề 5 (Python)",
    target_marker=None
):
    index_path = r"D:\GitHub\VietTeach\index.html"
    with open(index_path, "r", encoding="utf-8") as f:
        content = f.read()

    card_marker = f"bai-{lesson_number:02d}" if isinstance(lesson_number, int) else f"bai-{lesson_number}"
    if lesson_file in content:
        print(f"[SKIP] Lesson {lesson_number} ({lesson_file}) already in index.html")
        return

    tags_html = "".join([f'<span class="bg-slate-100 text-slate-600 px-2 py-0.5 rounded text-[10px]">{t}</span>' for t in tags])

    card_html = f'''        <!-- LỚP 10 - BÀI {lesson_number} -->
        <div class="lesson-card grade-10 bg-white border border-slate-200 rounded-2xl p-5 shadow-sm hover:shadow-md hover:border-emerald-400 transition-all duration-200 flex flex-col justify-between">
          <div>
            <div class="flex items-center justify-between gap-2 mb-3">
              <span class="bg-emerald-100 text-emerald-800 text-[11px] font-bold px-2.5 py-0.5 rounded-full">
                {topic_badge}
              </span>
              <span class="text-emerald-600 text-xs font-bold flex items-center gap-1">
                <i class="ph-fill ph-check-circle"></i> Sẵn sàng
              </span>
            </div>
            <h3 class="text-base font-bold text-slate-900 group-hover:text-emerald-700 leading-snug">
              Bài {lesson_number}: {lesson_name}
            </h3>
            <p class="text-xs text-slate-600 mt-2 line-clamp-3">
              {description}
            </p>
            <div class="flex flex-wrap gap-1.5 mt-3 text-[10px]">
              <span class="bg-emerald-50 text-emerald-700 border border-emerald-200 px-2 py-0.5 rounded font-bold">Word + PPTX + HTML</span>
              {tags_html}
            </div>
          </div>
          <div class="pt-5 mt-4 border-t border-slate-100 flex items-center gap-2">
            <a href="lessons/lop-10/{lesson_file}" class="flex-1 bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold py-2.5 px-3 rounded-xl text-center shadow-sm transition flex items-center justify-center gap-1.5">
              <i class="ph-bold ph-play"></i> Vào học ngay
            </a>
          </div>
        </div>
'''

    # Determine insertion position
    target = target_marker if target_marker and target_marker in content else "<!-- LỚP 11 - BÀI 1 -->"
    if target in content:
        content = content.replace(target, card_html + "\n        " + target, 1)
        with open(index_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"[OK] Đã thêm thẻ Bài {lesson_number} vào index.html (trước {target.strip()})")
    else:
        print(f"[ERROR] Không tìm thấy marker mục tiêu '{target}' để chèn vào trước đó.")

if __name__ == "__main__":
    insert_lesson_card(
        lesson_number=8,
        lesson_name="Mạng máy tính trong cuộc sống hiện đại",
        description="Phân biệt mạng LAN, WAN và Internet; khám phá Điện toán đám mây (Cloud Computing) và Internet vạn vật (IoT); trình mô phỏng IP Camera thông minh và trọn bộ 10 bài tập SBT.",
        tags=["10 Bài tập SBT", "KNTT 10", "IoT Simulator", "Cloud Computing"],
        lesson_file="bai-08-mang-may-tinh-trong-cuoc-song-hien-dai.html",
        topic_badge="Lớp 10 • Chủ đề 2 (Mạng & Internet)",
        target_marker="<!-- LỚP 10 - BÀI 16 -->"
    )
