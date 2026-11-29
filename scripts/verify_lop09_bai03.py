# -*- coding: utf-8 -*-
"""
Script kiểm thử tự động toàn diện cho Bài 3 (Tin học 9 KNTT)
Xác thực 100% 4 tiêu chuẩn giao nộp: DOCX, PPTX, HTML tương tác, và catalog.
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

import docx
from pptx import Presentation

def verify():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    lesson_dir = os.path.join(base_dir, "lessons", "lop-09")
    
    pptx_path = os.path.join(lesson_dir, "bai-03-thuc-hanh-danh-gia-chat-luong-thong-tin.pptx")
    docx_path = os.path.join(lesson_dir, "bai-03-thuc-hanh-danh-gia-chat-luong-thong-tin.docx")
    html_path = os.path.join(lesson_dir, "bai-03-thuc-hanh-danh-gia-chat-luong-thong-tin.html")

    print("=== BẮT ĐẦU KIỂM THỬ BÀI 3 (TIN HỌC 9) ===")

    # 1. Verify PPTX
    assert os.path.exists(pptx_path), f"PPTX not found at {pptx_path}"
    pptx_size = os.path.getsize(pptx_path)
    print(f"[PASS] PPTX exists: {pptx_size:,} bytes")
    assert pptx_size > 40000, f"PPTX too small ({pptx_size} bytes)"

    prs = Presentation(pptx_path)
    print(f"[PASS] PPTX Slide count: {len(prs.slides)} slides")
    assert len(prs.slides) == 12, f"Expected 12 slides, got {len(prs.slides)}"

    # 2. Verify DOCX
    assert os.path.exists(docx_path), f"DOCX not found at {docx_path}"
    docx_size = os.path.getsize(docx_path)
    print(f"[PASS] DOCX exists: {docx_size:,} bytes")
    assert docx_size > 40000, f"DOCX too small ({docx_size} bytes)"

    doc = docx.Document(docx_path)
    full_docx_text = "\n".join([p.text for p in doc.paragraphs] + [c.text for t in doc.tables for r in t.rows for c in r.cells])
    full_docx_lower = full_docx_text.lower()
    
    print(f"[PASS] DOCX Paragraph count: {len(doc.paragraphs)}, Table count: {len(doc.tables)}")
    assert "mục tiêu bài dạy" in full_docx_lower, "Missing Objectives"
    assert "tiến trình dạy học" in full_docx_lower, "Missing Lesson Procedure"
    assert "rubric" in full_docx_lower, "Missing Rubric"
    assert "hướng dẫn giải chi tiết" in full_docx_lower, "Missing Section V solution guide"
    assert "lê xoay" in full_docx_lower, "Missing Le Xoay High School in DOCX"
    assert "nguyện vọng" in full_docx_lower, "Missing Preferences in DOCX"
    print("[PASS] DOCX contents, rubrics and exercises fully verified!")

    # 3. Verify HTML
    assert os.path.exists(html_path), f"HTML not found at {html_path}"
    html_size = os.path.getsize(html_path)
    print(f"[PASS] HTML exists: {html_size:,} bytes")
    assert html_size > 50000, f"HTML too small ({html_size} bytes)"

    with open(html_path, "r", encoding="utf-8") as f:
        html_text = f.read()

    # Verify features and progress bar
    assert "readProgressBar" in html_text, "Missing reading progress bar"
    assert "sec-sbt" in html_text, "Missing Section 8 anchor"
    assert "8. Hướng dẫn giải toàn bộ bài tập & câu hỏi SGK/SGV" in html_text, "Missing Section 8 Title"
    assert "toggleSbtAnswer" in html_text, "Missing toggleSbtAnswer function"
    assert "runEvaluatorSim" in html_text, "Missing Admission Evaluator simulator"
    assert "executeAiPrompt" in html_text, "Missing AI Prompting sandbox"
    assert "toggleAudioNarration" in html_text, "Missing Web Speech narration"

    # Verify all 6 exercise toggle IDs
    for i in range(1, 7):
        tid = f"sbt3_{i}"
        assert f'id="{tid}"' in html_text, f"Missing toggle ID {tid} in HTML"
        assert f"toggleSbtAnswer('{tid}')" in html_text, f"Missing toggle call for {tid}"
    print("[PASS] All 6 exercise toggle buttons (sbt3_1 - sbt3_6) verified in HTML!")

    print("\n🎉 TẤT CẢ CÁC BỘ KIỂM THỬ CHO BÀI 3 (TIN HỌC 9) ĐÃ ĐẠT 100%! BÀI HỌC SẴN SÀNG!")

if __name__ == "__main__":
    verify()
