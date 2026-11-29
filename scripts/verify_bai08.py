# -*- coding: utf-8 -*-
import os
import sys
sys.stdout.reconfigure(encoding='utf-8')
import pptx
import docx

def verify():
    pptx_path = r"D:\GitHub\VietTeach\lessons\lop-10\bai-08-mang-may-tinh-trong-cuoc-song-hien-dai.pptx"
    docx_path = r"D:\GitHub\VietTeach\lessons\lop-10\bai-08-mang-may-tinh-trong-cuoc-song-hien-dai.docx"
    html_path = r"D:\GitHub\VietTeach\lessons\lop-10\bai-08-mang-may-tinh-trong-cuoc-song-hien-dai.html"

    print("=== KIỂM TRA SẢN PHẨM BÀI 8 ===")
    # PPTX
    if os.path.exists(pptx_path):
        prs = pptx.Presentation(pptx_path)
        print(f"[OK] PPTX: {os.path.getsize(pptx_path)} bytes, {len(prs.slides)} slides")
    else:
        print("[FAIL] Khong tim thay PPTX")

    # DOCX
    if os.path.exists(docx_path):
        doc = docx.Document(docx_path)
        print(f"[OK] DOCX: {os.path.getsize(docx_path)} bytes, {len(doc.paragraphs)} doan van, {len(doc.tables)} bang")
    else:
        print("[FAIL] Khong tim thay DOCX")

    # HTML
    if os.path.exists(html_path):
        with open(html_path, "r", encoding="utf-8") as f:
            html_text = f.read()
        print(f"[OK] HTML: {os.path.getsize(html_path)} bytes")
        sections_ok = all(f'id="section-{s}"' in html_text for s in range(1, 9))
        sbt_ok = all(f'sbt-ans-8-{i}' in html_text for i in range(1, 11))
        print(f"[OK] HTML du 8 Sections: {sections_ok}")
        print(f"[OK] HTML du 10 bai tap SBT 8.1 - 8.10: {sbt_ok}")
    else:
        print("[FAIL] Khong tim thay HTML")

if __name__ == "__main__":
    verify()
