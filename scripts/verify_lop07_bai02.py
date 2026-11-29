# -*- coding: utf-8 -*-
"""
Verification Script for Grade 7 - Lesson 2: Phần mềm máy tính
Kiểm thử tự động toàn diện cả 3 sản phẩm: PPTX, DOCX, HTML
"""

import os
import sys

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

def verify_lop07_bai02():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    lesson_dir = os.path.join(base_dir, "lessons", "lop-07")
    
    pptx_path = os.path.join(lesson_dir, "bai-02-phan-mem-may-tinh.pptx")
    docx_path = os.path.join(lesson_dir, "bai-02-phan-mem-may-tinh.docx")
    html_path = os.path.join(lesson_dir, "bai-02-phan-mem-may-tinh.html")

    print("=== BẮT ĐẦU KIỂM THỬ BÀI 2 (TIN HỌC 7) ===")

    # 1. Verify PPTX
    assert os.path.exists(pptx_path), f"PPTX not found at {pptx_path}"
    pptx_size = os.path.getsize(pptx_path)
    print(f"[PASS] PPTX exists: {pptx_size:,} bytes")
    assert pptx_size > 40000, f"PPTX too small ({pptx_size} bytes)"

    from pptx import Presentation
    prs = Presentation(pptx_path)
    print(f"[PASS] PPTX Slide count: {len(prs.slides)} slides")
    assert len(prs.slides) == 12, f"Expected 12 slides, got {len(prs.slides)}"

    # 2. Verify DOCX
    assert os.path.exists(docx_path), f"DOCX not found at {docx_path}"
    docx_size = os.path.getsize(docx_path)
    print(f"[PASS] DOCX exists: {docx_size:,} bytes")
    assert docx_size > 40000, f"DOCX too small ({docx_size} bytes)"

    import docx
    doc = docx.Document(docx_path)
    full_docx_text = "\n".join([p.text for p in doc.paragraphs] + [c.text for t in doc.tables for r in t.rows for c in r.cells])
    full_docx_lower = full_docx_text.lower()
    
    print(f"[PASS] DOCX Paragraph count: {len(doc.paragraphs)}, Table count: {len(doc.tables)}")
    assert "mục tiêu bài dạy" in full_docx_lower, "Missing Objectives"
    assert "tiến trình dạy học" in full_docx_lower, "Missing Lesson Procedure"
    assert "rubric" in full_docx_lower, "Missing Rubric"
    assert "sách bài tập" in full_docx_lower or "sbt" in full_docx_lower, "Missing SBT Section"
    
    # Assert all 16 SBT exercises exist in DOCX
    for i in range(1, 17):
        assert f"2.{i}" in full_docx_text, f"Missing SBT 2.{i} in DOCX"
    print("[PASS] All 16 SBT exercises (2.1 - 2.16) verified in DOCX!")

    # 3. Verify HTML
    assert os.path.exists(html_path), f"HTML not found at {html_path}"
    html_size = os.path.getsize(html_path)
    print(f"[PASS] HTML exists: {html_size:,} bytes")
    assert html_size > 40000, f"HTML too small ({html_size} bytes)"

    with open(html_path, "r", encoding="utf-8") as f:
        html_text = f.read()

    assert "Mục tiêu bài học" in html_text, "Missing Section 1 Objectives"
    assert "Khởi động" in html_text, "Missing Section 2 Warmup"
    assert "Khám phá kiến thức cốt lõi" in html_text, "Missing Section 3 Theory Tabs"
    assert "Phòng thực hành ảo" in html_text, "Missing Section 4 Simulator"
    assert "Bộ giải mã phần mở rộng tệp tin" in html_text, "Missing Section 5 Classifier"
    assert "Đánh giá trắc nghiệm 3 định dạng chuẩn GDPT 2018" in html_text, "Missing Section 6 Quizzes"
    assert "Tóm tắt ghi nhớ" in html_text, "Missing Section 7 Summary"
    assert "Luyện giải Sách Bài Tập" in html_text, "Missing Section 8 SBT"

    # Assert interactive functions
    assert "runLayerSimulation" in html_text, "Missing runLayerSimulation"
    assert "dropFileToCategory" in html_text, "Missing dropFileToCategory"
    assert "gradeAllQuizzes" in html_text, "Missing gradeAllQuizzes"
    assert "toggleSbtAnswer" in html_text, "Missing toggleSbtAnswer"

    # Assert all 16 SBT toggle IDs exist
    for i in range(1, 17):
        assert f"sbt2_{i}" in html_text, f"Missing sbt2_{i} toggle ID in HTML"
    print("[PASS] All 16 SBT toggle IDs (sbt2_1 to sbt2_16) verified in HTML!")

    print("\n🎉 TẤT CẢ CÁC KIỂM THỬ ĐÃ ĐẠT 100%! BÀI 2 SẴN SÀNG ĐƯA VÀO CATALOG!")

if __name__ == "__main__":
    verify_lop07_bai02()
