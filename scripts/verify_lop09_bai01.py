import os
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')
import docx
from pptx import Presentation

def verify():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    lesson_dir = os.path.join(base_dir, "lessons", "lop-09")
    
    pptx_path = os.path.join(lesson_dir, "bai-01-the-gioi-ki-thuat-so.pptx")
    docx_path = os.path.join(lesson_dir, "bai-01-the-gioi-ki-thuat-so.docx")
    html_path = os.path.join(lesson_dir, "bai-01-the-gioi-ki-thuat-so.html")

    print("=== BẮT ĐẦU KIỂM THỬ BÀI 1 (TIN HỌC 9) ===")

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
    assert "luyện tập 1" in full_docx_lower, "Missing Practice 1 in DOCX"
    assert "vận dụng" in full_docx_lower, "Missing Application in DOCX"
    print("[PASS] DOCX contents, rubrics and exercises fully verified!")

    # 3. Verify HTML
    assert os.path.exists(html_path), f"HTML not found at {html_path}"
    html_size = os.path.getsize(html_path)
    print(f"[PASS] HTML exists: {html_size:,} bytes")
    assert html_size > 50000, f"HTML too small ({html_size} bytes)"

    with open(html_path, "r", encoding="utf-8") as f:
        html_text = f.read()

    # Verify features and progress bar
    assert "readProgressBar" in html_text, "Missing readProgressBar"
    assert "toggleAudioNarration()" in html_text, "Missing audio reader"

    # Verify 8 Pedagogy Sections
    assert "1. Mục tiêu bài học (Yêu cầu cần đạt)" in html_text, "Missing Section 1"
    assert "2. Hoạt động khởi động" in html_text or "Khởi động" in html_text, "Missing Section 2"
    assert "3. Khám phá kiến thức cốt lõi" in html_text, "Missing Section 3"
    assert "4. Phòng thực hành ảo: Bản đồ thiết bị số & Đo lường Siêu máy tính" in html_text, "Missing Section 4"
    assert "5. Hoạt động luyện tập (SGK Trang 8)" in html_text, "Missing Section 5"
    assert "6. Hoạt động vận dụng: Nghiên cứu Đồng hồ thông minh (Smartwatch)" in html_text, "Missing Section 6"
    assert "7. Đánh giá kiểm tra 3 định dạng trắc nghiệm (Chuẩn GDPT 2018)" in html_text, "Missing Section 7"
    assert "8. Hướng dẫn giải toàn bộ bài tập & câu hỏi SGK/SGV" in html_text, "Missing Section 8"

    # Verify interactive JS functions
    assert "toggleAudioNarration" in html_text, "Missing toggleAudioNarration function"
    assert "checkWarmupAnswer" in html_text, "Missing checkWarmupAnswer function"
    assert "switchTab" in html_text, "Missing switchTab function"
    assert "exploreZone" in html_text, "Missing exploreZone function"
    assert "gradeAllQuizzes" in html_text, "Missing gradeAllQuizzes function"
    assert "toggleSbtAnswer" in html_text, "Missing toggleSbtAnswer function"

    # Verify all 9 exercise toggle IDs
    for i in range(1, 10):
        tid = f"sbt1_{i}"
        assert f'id="{tid}"' in html_text, f"Missing toggle ID {tid} in HTML"
        assert f"toggleSbtAnswer('{tid}')" in html_text, f"Missing toggle call for {tid}"
    print("[PASS] All 9 exercise toggle buttons (sbt1_1 - sbt1_9) verified in HTML!")

    print("\n🎉 TẤT CẢ CÁC BỘ KIỂM THỬ CHO BÀI 1 (TIN HỌC 9) ĐÃ ĐẠT 100%! BÀI HỌC SẴN SÀNG!")

if __name__ == "__main__":
    verify()
