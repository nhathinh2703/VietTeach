import os
import sys
from docx import Document
from pptx import Presentation

def verify():
    base_dir = r"D:\GitHub\VietTeach"
    docx_path = os.path.join(base_dir, r"lessons\lop-12\bai-02-tri-tue-nhan-tao-trong-khoa-hoc-va-doi-song.docx")
    pptx_path = os.path.join(base_dir, r"lessons\lop-12\bai-02-tri-tue-nhan-tao-trong-khoa-hoc-va-doi-song.pptx")
    html_path = os.path.join(base_dir, r"lessons\lop-12\bai-02-tri-tue-nhan-tao-trong-khoa-hoc-va-doi-song.html")

    print("=== KIEM THU LOP 12 - BAI 2 ===")
    
    # 1. DOCX
    assert os.path.exists(docx_path), f"Missing docx: {docx_path}"
    doc = Document(docx_path)
    paras = len(doc.paragraphs)
    tables = len(doc.tables)
    print(f"[DOCX] Kich thuoc: {os.path.getsize(docx_path):,} bytes | Doan van: {paras} | Bang: {tables}")
    assert paras >= 60, f"Docx paragraphs too low: {paras}"
    assert tables >= 10, f"Docx tables too low: {tables}"

    # 2. PPTX
    assert os.path.exists(pptx_path), f"Missing pptx: {pptx_path}"
    prs = Presentation(pptx_path)
    slides = len(prs.slides)
    print(f"[PPTX] Kich thuoc: {os.path.getsize(pptx_path):,} bytes | So slide: {slides}")
    assert slides >= 10, f"PPTX slides count too low: {slides}"

    # 3. HTML
    assert os.path.exists(html_path), f"Missing html: {html_path}"
    with open(html_path, "r", encoding="utf-8") as f:
        html = f.read()
    size = len(html.encode("utf-8"))
    print(f"[HTML] Kich thuoc: {size:,} bytes | Ky tu: {len(html):,}")
    assert size > 50000, f"HTML size too small: {size}"

    # Key elements
    required_elements = [
        "readProgressBar",
        "toggleAudioNarration",
        "selectDebateView",
        "runBuggyCode",
        "requestAiDebug",
        "toggleTrafficJam",
        "applyAiReroute",
        "gradeAllQuizzes",
        "toggleSbtAnswer",
        "ans_sbt2_1",
        "ans_sbt2_9",
        "ChatGPT",
        "Lethal Autonomous Weapons",
        "Hộp đen",
        "Google Maps"
    ]
    for el in required_elements:
        assert el in html, f"HTML missing element: {el}"
    
    print(">>> 100% PASS TAT CA TIEU CHI BAI 2 LOP 12! <<<")

if __name__ == "__main__":
    verify()
