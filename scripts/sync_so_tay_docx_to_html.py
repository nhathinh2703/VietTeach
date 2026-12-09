# -*- coding: utf-8 -*-
r"""
VietTeach - Đồng bộ ngược từ file Word (so-tay-python/so-tay-python-10.docx) sang HTML.
Khi giáo viên chỉnh sửa hoặc bổ sung thêm nội dung / chuyên đề mới trực tiếp trong Word,
chạy script này để biên dịch lại toàn bộ bộ trang web so-tay-python/*.html theo đúng
giao diện Sổ tay dot-grid chuẩn của VietTeach.

Cách dùng:
  .\.venv\Scripts\python.exe scripts\sync_so_tay_docx_to_html.py --dry-run   # Kiểm tra phân tích
  .\.venv\Scripts\python.exe scripts\sync_so_tay_docx_to_html.py             # Ghi đè cập nhật HTML
"""

import argparse
import glob
import html
import os
import re
import sys
import unicodedata

import docx
from docx.oxml.ns import qn
from docx.oxml.table import CT_Tbl
from docx.oxml.text.paragraph import CT_P
from docx.table import Table
from docx.text.paragraph import Paragraph

sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(SCRIPT_DIR)
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from generate_11_so_tay_lessons import LESSON_PAGES, OUT_DIR, render_hub_index, render_lesson_html


def slugify_vi(text):
    text = text.replace("đ", "d").replace("Đ", "D")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text.lower()).strip("-")
    return text or "chuyen-de"


def get_cell_fill(cell):
    tc_pr = cell._tc.tcPr
    if tc_pr is not None:
        shd = tc_pr.find(qn("w:shd"))
        if shd is not None:
            return (shd.get(qn("w:fill")) or "").upper()
    return ""


def get_cell_left_border_color(cell):
    tc_pr = cell._tc.tcPr
    if tc_pr is not None:
        bdr = tc_pr.find(qn("w:tcBorders"))
        if bdr is not None:
            left = bdr.find(qn("w:left"))
            if left is not None:
                return (left.get(qn("w:color")) or "").upper()
    return ""


def get_run_fill(run):
    r_pr = run._r.rPr
    if r_pr is not None:
        shd = r_pr.find(qn("w:shd"))
        if shd is not None:
            return (shd.get(qn("w:fill")) or "").upper()
    return ""


def runs_to_html(paragraph):
    parts = []
    for run in paragraph.runs:
        txt = run.text
        if not txt:
            continue
        esc = html.escape(txt).replace("\n", "<br>")
        font_name = (run.font.name or "").lower()
        r_fill = get_run_fill(run)
        is_code = ("consolas" in font_name or "courier" in font_name or "fira" in font_name)
        is_hl = (r_fill == "FEF08A")

        if run.font.superscript:
            esc = f"<sup>{esc}</sup>"
        if is_code:
            cls = "code-font font-bold" if run.bold else "code-font"
            esc = f'<code class="{cls} bg-slate-100 px-1 rounded">{esc}</code>'
        else:
            if run.bold:
                esc = f"<strong>{esc}</strong>"
            if run.italic:
                esc = f"<em>{esc}</em>"
            if run.underline:
                esc = f'<span class="underline">{esc}</span>'
        if is_hl:
            esc = f'<span class="highlighter-yellow font-bold">{esc}</span>'
        parts.append(esc)
    return "".join(parts).strip()


def code_box_to_html(cell):
    lines_html = []
    for p in cell.paragraphs:
        raw = p.text.rstrip("\r\n")
        if not raw.strip():
            continue
        leading = len(raw) - len(raw.lstrip(" "))
        indent_cls = ""
        if leading >= 8:
            indent_cls = "pl-8 "
        elif leading >= 4:
            indent_cls = "pl-4 "
        elif leading >= 2:
            indent_cls = "pl-2 "

        stripped = raw.lstrip(" ")
        esc = html.escape(stripped)
        if "#" in esc:
            idx = esc.index("#")
            code_part = esc[:idx]
            comment_part = esc[idx:]
            esc = f'{code_part}<span class="text-slate-400">{comment_part}</span>'
        lines_html.append(f'<div class="{indent_cls}text-emerald-300">{esc}</div>')

    inner = "\n".join(lines_html)
    return (
        '<div class="code-font text-xs bg-slate-900 text-slate-100 p-3 rounded-xl space-y-0.5 mb-2.5">\n'
        f"{inner}\n"
        "</div>"
    )


def callout_box_to_html(cell, fill):
    theme_map = {
        "FEF2F2": ("bg-rose-50/80 border-rose-300 text-rose-950"),
        "FFFBEB": ("bg-amber-50/80 border-amber-300 text-amber-950"),
        "ECFDF5": ("bg-emerald-50/80 border-emerald-300 text-emerald-950"),
        "EFF6FF": ("bg-blue-50/80 border-blue-300 text-blue-950"),
    }
    cls = theme_map.get(fill, "bg-slate-50 border-slate-300 text-slate-800")
    inner_parts = []
    for p in cell.paragraphs:
        h = runs_to_html(p)
        if h:
            inner_parts.append(f"<p>{h}</p>")
    inner = "\n".join(inner_parts)
    return f'<div class="p-3 rounded-2xl border text-xs space-y-1.5 mb-2.5 {cls}">\n{inner}\n</div>'


def table_to_html(table):
    if len(table.rows) == 1 and len(table.columns) == 1:
        cell = table.cell(0, 0)
        fill = get_cell_fill(cell)
        left_bdr = get_cell_left_border_color(cell)
        if fill == "F1F5F9" or left_bdr == "2563EB":
            return code_box_to_html(cell)
        return callout_box_to_html(cell, fill)

    # Bảng sơ đồ 1x3
    if len(table.rows) == 1 and len(table.columns) == 3:
        cols_html = []
        for c in table.rows[0].cells:
            ps = [runs_to_html(p) for p in c.paragraphs if runs_to_html(p)]
            cols_html.append(
                f'<div class="p-2.5 bg-white rounded-xl border border-indigo-200 space-y-1 text-xs">{"<br>".join(ps)}</div>'
            )
        return (
            '<div class="p-3 bg-gradient-to-r from-indigo-50 via-blue-50 to-emerald-50 border-2 border-indigo-200 rounded-2xl mb-3">\n'
            '  <div class="grid grid-cols-1 md:grid-cols-3 gap-2.5">\n'
            + "\n".join(cols_html)
            + "\n  </div>\n</div>"
        )

    # Bảng dữ liệu chuẩn
    rows_html = []
    for r_idx, row in enumerate(table.rows):
        tag = "th" if r_idx == 0 else "td"
        cls_cell = "py-1.5 px-3"
        cells_html = []
        for c in row.cells:
            ps = [runs_to_html(p) for p in c.paragraphs if runs_to_html(p)]
            cells_html.append(f'<{tag} class="{cls_cell}">{"<br>".join(ps)}</{tag}>')
        row_str = "<tr>" + "".join(cells_html) + "</tr>"
        rows_html.append((r_idx == 0, row_str))

    thead = "\n".join(r for is_h, r in rows_html if is_h)
    tbody = "\n".join(r for is_h, r in rows_html if not is_h)
    return (
        '<div class="overflow-x-auto mb-2.5">\n'
        '  <table class="w-full text-xs notebook-table border-collapse">\n'
        f'    <thead><tr class="text-slate-800 text-left">{thead[4:-5]}</tr></thead>\n'
        f'    <tbody>\n{tbody}\n    </tbody>\n'
        '  </table>\n'
        '</div>'
    )


def parse_docx_to_lessons(docx_path):
    doc = docx.Document(docx_path)
    existing_by_id = {l["id"]: l for l in LESSON_PAGES}

    lessons = []
    current_lesson = None
    current_card = None
    list_buffer = []
    list_ordered = False
    expecting_meta = False

    def flush_list():
        nonlocal list_buffer, list_ordered
        if not list_buffer or current_card is None:
            list_buffer = []
            return
        tag = "ol" if list_ordered else "ul"
        cls = "list-decimal" if list_ordered else "list-disc"
        items = "\n".join(f"<li>{item}</li>" for item in list_buffer)
        current_card["_blocks"].append(
            f'<{tag} class="{cls} list-inside text-xs space-y-1 text-slate-700 mb-2">\n{items}\n</{tag}>'
        )
        list_buffer = []

    def ensure_default_card():
        nonlocal current_card
        if current_card is None and current_lesson is not None:
            current_card = {
                "num": str(len(current_lesson["cards"]) + 1),
                "title": "Nội dung trọng tâm",
                "badge": "Ghi chú",
                "_blocks": [],
            }
            current_lesson["cards"].append(current_card)

    for child in doc.element.body.iterchildren():
        if isinstance(child, CT_P):
            p = Paragraph(child, doc)
            style_name = p.style.name if p.style else ""
            txt = p.text.strip()
            if not txt:
                continue

            if style_name == "Heading 1":
                flush_list()
                m = re.match(r"Chuyên\s*đề\s*(\d+)\s*:\s*(.+)", txt, re.IGNORECASE)
                if m:
                    lid = m.group(1).zfill(2)
                    ltitle = m.group(2).strip()
                else:
                    lid = str(len(lessons) + 1).zfill(2)
                    ltitle = txt

                base = existing_by_id.get(lid, {})
                current_lesson = {
                    "id": lid,
                    "sgk": base.get("sgk", lid),
                    "title": ltitle,
                    "category": base.get("category", "Bổ sung"),
                    "cat_color": base.get("cat_color", "blue"),
                    "tags": base.get("tags", ["Python 10"]),
                    "summary": base.get("summary", ltitle),
                    "file": base.get("file", f"bai-{lid}-{slugify_vi(ltitle)}.html"),
                    "sgk_link": base.get("sgk_link", "../index.html"),
                    "cards": [],
                }
                lessons.append(current_lesson)
                current_card = None
                expecting_meta = True
                continue

            if current_lesson is None:
                continue

            if expecting_meta and ("SGK Bài" in txt or "Trọng tâm:" in txt):
                expecting_meta = False
                m_sgk = re.search(r"SGK\s*Bài\s*([^|📘]+)", txt)
                if m_sgk:
                    current_lesson["sgk"] = m_sgk.group(1).replace("KNTT", "").strip()
                m_cat = re.search(r"Nhóm:\s*([^\n]+)", txt)
                if m_cat:
                    current_lesson["category"] = m_cat.group(1).strip()
                m_sum = re.search(r"Trọng tâm:\s*(.+)", txt, re.DOTALL)
                if m_sum:
                    current_lesson["summary"] = m_sum.group(1).strip()
                continue

            expecting_meta = False

            if style_name == "Heading 2":
                flush_list()
                m2 = re.match(r"(?:(\d+)\.\s*)?(.+?)(?:\s+\[([^\]]+)\])?$", txt)
                if m2:
                    cnum = m2.group(1) or str(len(current_lesson["cards"]) + 1)
                    ctitle = m2.group(2).strip()
                    cbadge = (m2.group(3) or "Kiến thức").strip()
                else:
                    cnum = str(len(current_lesson["cards"]) + 1)
                    ctitle = txt
                    cbadge = "Kiến thức"
                current_card = {"num": cnum, "title": ctitle, "badge": cbadge, "_blocks": []}
                current_lesson["cards"].append(current_card)
                continue

            ensure_default_card()

            # Xử lý bullet / numbered list
            if txt.startswith("•"):
                if list_buffer and list_ordered:
                    flush_list()
                list_ordered = False
                h = runs_to_html(p)
                h = re.sub(r"^<strong>•\s*</strong>\s*|^•\s*", "", h)
                list_buffer.append(h)
                continue

            if "List Bullet" in style_name:
                if list_buffer and list_ordered:
                    flush_list()
                list_ordered = False
                list_buffer.append(runs_to_html(p))
                continue

            if "List Number" in style_name:
                if list_buffer and not list_ordered:
                    flush_list()
                list_ordered = True
                list_buffer.append(runs_to_html(p))
                continue

            flush_list()
            h = runs_to_html(p)
            if h:
                current_card["_blocks"].append(f'<p class="text-xs text-slate-700 mb-2">{h}</p>')

        elif isinstance(child, CT_Tbl):
            if current_lesson is None:
                continue
            expecting_meta = False
            flush_list()
            ensure_default_card()
            t = Table(child, doc)
            current_card["_blocks"].append(table_to_html(t))

    flush_list()

    for l in lessons:
        for c in l["cards"]:
            c["content"] = "\n".join(c.pop("_blocks"))

    return lessons


def write_html_from_lessons(lessons):
    total = len(lessons)
    for old_file in glob.glob(os.path.join(OUT_DIR, "bai-*.html")):
        try:
            os.remove(old_file)
        except Exception:
            pass

    for i, lesson in enumerate(lessons):
        prev_l = lessons[i - 1] if i > 0 else None
        next_l = lessons[i + 1] if i < total - 1 else None
        html_str = render_lesson_html(lesson, prev_l, next_l, total_count=total)
        fp = os.path.join(OUT_DIR, lesson["file"])
        with open(fp, "w", encoding="utf-8") as f:
            f.write(html_str)
        print(f"✓ Synced HTML: {lesson['file']}")

    hub_html = render_hub_index(lessons)
    with open(os.path.join(OUT_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(hub_html)
    print(f"✓ Synced Master Hub: so-tay-python/index.html ({total} chuyên đề)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Đồng bộ file Word Sổ tay Python sang HTML")
    parser.add_argument(
        "--docx",
        default=os.path.join(OUT_DIR, "so-tay-python-10.docx"),
        help="Đường dẫn file Word đầu vào",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Chỉ phân tích và in báo cáo, không ghi đè file HTML",
    )
    args = parser.parse_args()

    parsed_lessons = parse_docx_to_lessons(args.docx)
    print(f"Parsed {len(parsed_lessons)} Chuyên đề from {args.docx}:")
    for l in parsed_lessons:
        print(f"  - CĐ {l['id']}: {l['title']} ({len(l['cards'])} mục, SGK {l['sgk']}) -> {l['file']}")

    if not args.dry_run:
        write_html_from_lessons(parsed_lessons)
