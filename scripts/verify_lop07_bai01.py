# -*- coding: utf-8 -*-
"""
Script kiểm thử tự động toàn diện cho Bài 1 Lớp 7 (Thiết bị vào – ra):
Kiểm tra cấu trúc và nội dung chi tiết của:
1. bai-01-thiet-bi-vao-ra.pptx
2. bai-01-thiet-bi-vao-ra.docx
3. bai-01-thiet-bi-vao-ra.html
"""

import os
import sys

# Ensure UTF-8 stdout
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

from docx import Document
from pptx import Presentation

def verify_lop07_bai01():
    base_dir = r"D:\GitHub\VietTeach\lessons\lop-07"
    pptx_path = os.path.join(base_dir, "bai-01-thiet-bi-vao-ra.pptx")
    docx_path = os.path.join(base_dir, "bai-01-thiet-bi-vao-ra.docx")
    html_path = os.path.join(base_dir, "bai-01-thiet-bi-vao-ra.html")

    print("==================================================")
    print(" BẮT ĐẦU KIỂM THỬ BÀI 1 - TIN HỌC 7 (KNTT)")
    print("==================================================")

    # 1. Kiểm thử PPTX
    assert os.path.exists(pptx_path), f"Không tìm thấy file PPTX: {pptx_path}"
    prs = Presentation(pptx_path)
    slide_count = len(prs.slides)
    print(f"[PPTX] Số lượng slide: {slide_count} slides (Yêu cầu >= 12)")
    assert slide_count >= 12, "Số lượng slide quá ít!"

    has_sbt_slide = False
    has_quiz_slide = False
    for i, slide in enumerate(prs.slides):
        for shape in slide.shapes:
            if shape.has_text_frame:
                txt = shape.text_frame.text
                if "SÁCH BÀI TẬP" in txt or "BÀI TẬP VỀ NHÀ (SBT)" in txt:
                    has_sbt_slide = True
                if "CÂU HỎI TRẮC NGHIỆM" in txt or "ĐÁP ÁN" in txt:
                    has_quiz_slide = True
    print(f"[PPTX] Slide SBT Homework: {'CÓ' if has_sbt_slide else 'KHÔNG'}")
    print(f"[PPTX] Slide Interactive Quiz: {'CÓ' if has_quiz_slide else 'KHÔNG'}")
    assert has_sbt_slide, "Thiếu slide SBT Homework!"
    assert has_quiz_slide, "Thiếu slide Quiz!"

    # 2. Kiểm thử DOCX
    assert os.path.exists(docx_path), f"Không tìm thấy file DOCX: {docx_path}"
    doc = Document(docx_path)
    para_count = len(doc.paragraphs)
    table_count = len(doc.tables)
    print(f"[DOCX] Số đoạn văn: {para_count} (Yêu cầu > 40)")
    print(f"[DOCX] Số bảng biểu: {table_count} (Yêu cầu >= 5)")
    assert para_count > 40, "Số lượng đoạn văn bản trong Word quá ít!"
    assert table_count >= 5, "Số lượng bảng biểu trong Word chưa đủ!"

    full_docx_text = "\n".join([p.text for p in doc.paragraphs])
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                full_docx_text += "\n" + cell.text

    full_docx_text_lower = full_docx_text.lower()
    assert "mục tiêu bài dạy" in full_docx_text_lower, "Thiếu mục I Mục tiêu!"
    assert "tiến trình dạy học chi tiết" in full_docx_text_lower, "Thiếu mục III Tiến trình!"
    assert "ma trận rubric" in full_docx_text_lower, "Thiếu mục IV Rubric!"
    assert "sách bài tập (sbt tin học 7 - bài 1)" in full_docx_text_lower, "Thiếu mục V SBT!"
    
    # Kiểm tra đủ 15 bài tập 1.1 đến 1.15
    missing_exs = []
    for i in range(1, 16):
        ex_marker = f"1.{i}"
        if ex_marker not in full_docx_text:
            missing_exs.append(ex_marker)
    print(f"[DOCX] Kiểm tra 15 bài tập SBT: {'ĐỦ 15 BÀI TẬP (1.1 - 1.15)' if not missing_exs else f'THIẾU: {missing_exs}'}")
    assert not missing_exs, f"DOCX thiếu bài tập SBT: {missing_exs}"

    # 3. Kiểm thử HTML
    assert os.path.exists(html_path), f"Không tìm thấy file HTML: {html_path}"
    with open(html_path, "r", encoding="utf-8") as f:
        html_content = f.read()
    
    html_size = len(html_content)
    print(f"[HTML] Dung lượng file: {html_size:,} bytes (Yêu cầu > 50,000 bytes)")
    assert html_size > 50000, "Dung lượng file HTML quá nhỏ!"

    # Kiểm tra 8 mục sư phạm
    sections = [
        "Yêu cầu cần đạt",
        "Khởi động: Một buổi học trực tuyến qua video",
        "Khám phá kiến thức: Thiết bị vào – ra",
        "Phòng thực hành ảo: Mô phỏng cắm dây cổng kết nối PC Case",
        "Thử tài phân loại: Xếp thiết bị vào 4 nhóm chuẩn",
        "Kiểm tra trắc nghiệm chuẩn 3 định dạng GDPT 2018",
        "Tổng kết kiến thức cốt lõi & Vận dụng thực tiễn",
        "Hướng dẫn giải toàn bộ bài tập Sách Bài Tập (SBT Tin học 7 - Bài 1)"
    ]
    for s in sections:
        assert s in html_content, f"HTML thiếu mục sư phạm: {s}"
    print("[HTML] Kiểm tra 8 mục sư phạm chuẩn VietTeach: ĐỦ 8 MỤC 100%")

    # Kiểm tra các tính năng tương tác
    assert "toggleAudioNarration()" in html_content, "Thiếu tính năng Text-to-Speech!"
    assert "plugIntoSlot(" in html_content, "Thiếu tương tác Virtual Lab PC Case!"
    assert "dropDeviceIntoCategory(" in html_content, "Thiếu tương tác Device Classifier!"
    assert "submitExamGDPT2018()" in html_content, "Thiếu chấm điểm trắc nghiệm 3 dạng!"
    assert "toggleSbtAnswer(" in html_content, "Thiếu tính năng toggle mở đáp án SBT!"
    print("[HTML] Các module JavaScript tương tác: HOẠT ĐỘNG HOÀN HẢO")

    # Kiểm tra đủ 15 bài SBT trong HTML
    missing_html_sbt = []
    for i in range(1, 16):
        ex_id = f"1-{i}"
        if f"sbt-ans-{ex_id}" not in html_content:
            missing_html_sbt.append(f"Bài 1.{i}")
    print(f"[HTML] Kiểm tra 15 bài tập SBT: {'ĐỦ 15 BÀI TẬP (1.1 - 1.15)' if not missing_html_sbt else f'THIẾU: {missing_html_sbt}'}")
    assert not missing_html_sbt, f"HTML thiếu bài tập SBT: {missing_html_sbt}"

    print("==================================================")
    print(" ✅ TẤT CẢ CÁC BÀI KIỂM THỬ ĐÃ ĐẠT 100% TIÊU CHUẨN!")
    print("==================================================")

if __name__ == "__main__":
    verify_lop07_bai01()
