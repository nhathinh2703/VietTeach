# -*- coding: utf-8 -*-
import os
import sys
from docx import Document
from pptx import Presentation

# Ensure UTF-8 stdout on Windows
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

def verify():
    base_dir = r"D:\GitHub\VietTeach"
    docx_path = os.path.join(base_dir, r"lessons\lop-12\bai-03-mot-so-thiet-bi-mang-thong-dung.docx")
    pptx_path = os.path.join(base_dir, r"lessons\lop-12\bai-03-mot-so-thiet-bi-mang-thong-dung.pptx")
    html_path = os.path.join(base_dir, r"lessons\lop-12\bai-03-mot-so-thiet-bi-mang-thong-dung.html")

    print("=== KIỂM THỬ LỚP 12 - BÀI 3: MỘT SỐ THIẾT BỊ MẠNG THÔNG DỤNG ===")
    
    # 1. DOCX
    assert os.path.exists(docx_path), f"Missing docx: {docx_path}"
    doc = Document(docx_path)
    paras = len(doc.paragraphs)
    tables = len(doc.tables)
    print(f"[DOCX] Kích thước: {os.path.getsize(docx_path):,} bytes | Đoạn văn: {paras} | Bảng: {tables}")
    assert paras >= 60, f"Docx paragraphs too low: {paras}"
    assert tables >= 10, f"Docx tables too low: {tables}"

    # 2. PPTX
    assert os.path.exists(pptx_path), f"Missing pptx: {pptx_path}"
    prs = Presentation(pptx_path)
    slides = len(prs.slides)
    print(f"[PPTX] Kích thước: {os.path.getsize(pptx_path):,} bytes | Số slide: {slides}")
    assert slides >= 10, f"PPTX slides count too low: {slides}"

    # 3. HTML
    assert os.path.exists(html_path), f"Missing html: {html_path}"
    with open(html_path, "r", encoding="utf-8") as f:
        html = f.read()
    size = len(html.encode("utf-8"))
    print(f"[HTML] Kích thước: {size:,} bytes | Ký tự: {len(html):,}")
    assert size > 50000, f"HTML size too small: {size}"

    # Key elements
    required_elements = [
        "readProgressBar",
        "toggleAudioNarration",
        "switchTab",
        "simulateSinglePacket",
        "simulateDualStreams",
        "loadScenario",
        "gradeQuizFormat1",
        "gradeQuizFormat2",
        "gradeQuizFormat3",
        "toggleSbtAnswer",
        "sbt3_1",
        "sbt3_7",
        "HUB (Bộ Chia Tín Hiệu)",
        "SWITCH (Bộ Chuyển Mạch)",
        "Wireless Access Point",
        "Router",
        "Modem",
        "RJ45"
    ]
    for el in required_elements:
        assert el in html, f"HTML missing element: {el}"
    
    print(">>> 100% PASS TẤT CẢ TIÊU CHÍ BÀI 3 LỚP 12! <<<")

if __name__ == "__main__":
    verify()
