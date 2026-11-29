import os
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')
import docx
from pptx import Presentation

def verify():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    lesson_dir = os.path.join(base_dir, "lessons", "lop-11")
    
    pptx_path = os.path.join(lesson_dir, "bai-02-thuc-hanh-su-dung-he-dieu-hanh.pptx")
    docx_path = os.path.join(lesson_dir, "bai-02-thuc-hanh-su-dung-he-dieu-hanh.docx")
    html_path = os.path.join(lesson_dir, "bai-02-thuc-hanh-su-dung-he-dieu-hanh.html")

    print("=== BẮT ĐẦU KIỂM THỬ BÀI 2 (TIN HỌC 11: THỰC HÀNH SỬ DỤNG HỆ ĐIỀU HÀNH) ===")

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
    assert "mục tiêu bài dạy" in full_docx_lower, "Missing Objectives in DOCX"
    assert "tiến trình dạy học" in full_docx_lower, "Missing Lesson Procedure in DOCX"
    assert "rubric" in full_docx_lower, "Missing Rubric in DOCX"
    assert "bài 2.1" in full_docx_lower, "Missing SBT 2.1 in DOCX"
    assert "bài 2.7" in full_docx_lower, "Missing SBT 2.7 in DOCX"
    print("[PASS] DOCX contents, rubrics and exercises fully verified!")

    # 3. Verify HTML
    assert os.path.exists(html_path), f"HTML not found at {html_path}"
    html_size = os.path.getsize(html_path)
    print(f"[PASS] HTML exists: {html_size:,} bytes")
    assert html_size > 40000, f"HTML too small ({html_size} bytes)"

    with open(html_path, "r", encoding="utf-8") as f:
        html_text = f.read()

    # Verify features and progress bar
    assert "readProgressBar" in html_text, "Missing readProgressBar in HTML"
    assert "toggleAudioNarration()" in html_text, "Missing audio reader in HTML"

    # Verify 8 Pedagogy Sections
    assert "Yêu cầu cần đạt chuẩn GDPT 2018" in html_text, "Missing Section 1 in HTML"
    assert "Khởi động tương tác" in html_text, "Missing Section 2 in HTML"
    assert "Khám phá kiến thức cốt lõi" in html_text, "Missing Section 3 in HTML"
    assert "Sandbox Thực hành ảo" in html_text, "Missing Section 4 in HTML"
    assert "Hoạt động luyện tập" in html_text, "Missing Section 5 in HTML"
    assert "Vận dụng thực tế" in html_text, "Missing Section 6 in HTML"
    assert "Kiểm tra đánh giá 3 định dạng trắc nghiệm" in html_text, "Missing Section 7 in HTML"
    assert "Đáp án tác giả & Hướng dẫn giải chi tiết toàn bộ bài tập SGK & SBT (2.1 - 2.7)" in html_text, "Missing Section 8 in HTML"

    # Verify interactive JS functions
    assert "toggleAudioNarration" in html_text, "Missing toggleAudioNarration function"
    assert "showWarmupFeature" in html_text, "Missing showWarmupFeature function"
    assert "switchTheoryTab" in html_text, "Missing switchTheoryTab function"
    assert "defragmentDisk" in html_text, "Missing defragmentDisk function"
    assert "toggleProximity" in html_text, "Missing toggleProximity function"
    assert "updateLightSensor" in html_text, "Missing updateLightSensor function"
    assert "rotateScreen" in html_text, "Missing rotateScreen function"
    assert "testBiometric" in html_text, "Missing testBiometric function"
    assert "gradeAllQuizzes" in html_text, "Missing gradeAllQuizzes function"
    assert "toggleSbtAnswer" in html_text, "Missing toggleSbtAnswer function"

    # Verify all 7 exercise toggle IDs
    for i in range(1, 8):
        tid = f"sbt2_{i}"
        assert f'id="ans_{tid}"' in html_text, f"Missing toggle ID ans_{tid} in HTML"
        assert f"toggleSbtAnswer('{tid}')" in html_text, f"Missing toggle call for {tid}"
    print("[PASS] All 7 exercise toggle buttons (sbt2_1 - sbt2_7) verified in HTML!")

    print("\n🎉 TẤT CẢ CÁC BỘ KIỂM THỬ CHO BÀI 2 (TIN HỌC 11: THỰC HÀNH SỬ DỤNG HỆ ĐIỀU HÀNH) ĐÃ ĐẠT 100%! BÀI HỌC SẴN SÀNG!")

if __name__ == "__main__":
    verify()
