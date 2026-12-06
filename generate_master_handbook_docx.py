import os
import re
from docx import Document
from docx.shared import Inches, Pt, RGBColor, Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

OUT_PATH = r"c:\Users\HP\boysle\Master_Defense_Preparation_Handbook.docx"

NAVY_HEX = "17324D"
TEAL_HEX = "0E7C66"
SLATE_HEX = "1E293B"
MUTED_HEX = "475569"
LIGHT_BG_HEX = "F4F8FA"
CALLOUT_BG_HEX = "EEF7F4"
WARN_BG_HEX = "FEF9EC"
WARN_BORDER_HEX = "D97706"
BORDER_HEX = "CBD5E1"
CODE_BG_HEX = "F1F5F9"

NAVY = RGBColor(0x17, 0x32, 0x4D)
TEAL = RGBColor(0x0E, 0x7C, 0x66)
SLATE = RGBColor(0x1E, 0x29, 0x3B)
MUTED = RGBColor(0x47, 0x55, 0x69)
WARN_CLR = RGBColor(0xB4, 0x53, 0x09)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)


def set_cell_shading(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)


def set_cell_margins(cell, top=80, bottom=80, left=110, right=110):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_cell_borders(cell, top=None, bottom=None, left=None, right=None):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for side, spec in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        if spec is None:
            continue
        val, sz, color = spec
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:val"), val)
        if sz is not None:
            el.set(qn("w:sz"), str(sz))
        if color is not None:
            el.set(qn("w:color"), color)
        el.set(qn("w:space"), "0")
        tcBorders.append(el)
    tcPr.append(tcBorders)


def set_table_borders(table, color=BORDER_HEX, sz=4):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def prevent_row_split(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))


def repeat_header_row(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))


def add_p_border_bottom(paragraph, color=TEAL_HEX, sz=8):
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="4" w:color="{color}"/>'
        f'</w:pBdr>'
    )
    pPr.append(pBdr)


def add_p_border_top(paragraph, color=BORDER_HEX, sz=4):
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{sz}" w:space="4" w:color="{color}"/>'
        f'</w:pBdr>'
    )
    pPr.append(pBdr)


def add_field(paragraph, field_name, font_size=8, color=MUTED):
    run_begin = paragraph.add_run()
    run_begin.font.name = "Calibri"
    run_begin.font.size = Pt(font_size)
    run_begin.font.color.rgb = color
    fldChar1 = OxmlElement("w:fldChar")
    fldChar1.set(qn("w:fldCharType"), "begin")
    run_begin._r.append(fldChar1)

    run_instr = paragraph.add_run()
    run_instr.font.name = "Calibri"
    run_instr.font.size = Pt(font_size)
    run_instr.font.color.rgb = color
    instrText = OxmlElement("w:instrText")
    instrText.set(qn("xml:space"), "preserve")
    instrText.text = f" {field_name} "
    run_instr._r.append(instrText)

    run_sep = paragraph.add_run()
    fldChar2 = OxmlElement("w:fldChar")
    fldChar2.set(qn("w:fldCharType"), "separate")
    run_sep._r.append(fldChar2)

    run_val = paragraph.add_run("1")
    run_val.font.name = "Calibri"
    run_val.font.size = Pt(font_size)
    run_val.font.color.rgb = color

    run_end = paragraph.add_run()
    fldChar3 = OxmlElement("w:fldChar")
    fldChar3.set(qn("w:fldCharType"), "end")
    run_end._r.append(fldChar3)


def unescape_html(text):
    return (
        text.replace("&lt;", "<")
        .replace("&gt;", ">")
        .replace("&amp;", "&")
        .replace("&bull;", "•")
        .replace("&ndash;", "–")
        .replace("&mdash;", "—")
        .replace("&nbsp;", " ")
        .replace("&le;", "≤")
        .replace("&ge;", "≥")
    )


TOKEN_RE = re.compile(r"(<b>.*?</b>|<code>.*?</code>|<i>.*?</i>|<br\s*/?>)", re.DOTALL)


def add_rich_runs(paragraph, markup, base_size=9.5, base_color=SLATE, base_bold=False, base_italic=False, font_name="Calibri"):
    parts = TOKEN_RE.split(markup)
    for part in parts:
        if not part:
            continue
        if part.startswith("<br"):
            paragraph.add_run().add_break()
            continue
        if part.startswith("<b>") and part.endswith("</b>"):
            add_rich_runs(paragraph, part[3:-4], base_size, base_color, True, base_italic, font_name)
            continue
        if part.startswith("<code>") and part.endswith("</code>"):
            add_rich_runs(paragraph, part[6:-7], max(base_size - 0.5, 8.0), NAVY, base_bold, base_italic, "Consolas")
            continue
        if part.startswith("<i>") and part.endswith("</i>"):
            add_rich_runs(paragraph, part[3:-4], base_size, base_color, base_bold, True, font_name)
            continue

        txt = unescape_html(part)
        r = paragraph.add_run(txt)
        r.bold = base_bold
        r.italic = base_italic
        r.font.name = font_name
        r.font.size = Pt(base_size)
        r.font.color.rgb = base_color


def build_docx():
    doc = Document()

    # A4 page setup
    sec = doc.sections[0]
    sec.page_width = Mm(210)
    sec.page_height = Mm(297)
    sec.left_margin = Inches(0.68)
    sec.right_margin = Inches(0.68)
    sec.top_margin = Inches(0.72)
    sec.bottom_margin = Inches(0.70)
    sec.different_first_page_header_footer = True

    # Running Header (Pages 2+)
    hdr = sec.header
    hp = hdr.paragraphs[0]
    hp.paragraph_format.space_after = Pt(4)
    hr = hp.add_run("CLASS TIMETABLE WEB APPLICATION  |  DEFENSE HANDBOOK")
    hr.font.name = "Calibri"
    hr.font.size = Pt(8)
    hr.font.color.rgb = MUTED
    add_p_border_bottom(hp, color=TEAL_HEX, sz=8)

    # Running Footer (Pages 2+)
    ftr = sec.footer
    fp = ftr.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fp.paragraph_format.space_before = Pt(4)
    add_p_border_top(fp, color=BORDER_HEX, sz=4)
    fr1 = fp.add_run("MASTER PREPARATION GUIDE  •  PAGE ")
    fr1.font.name = "Calibri"
    fr1.font.size = Pt(8)
    fr1.font.color.rgb = MUTED
    add_field(fp, "PAGE", font_size=8, color=MUTED)
    fr2 = fp.add_run(" OF ")
    fr2.font.name = "Calibri"
    fr2.font.size = Pt(8)
    fr2.font.color.rgb = MUTED
    add_field(fp, "NUMPAGES", font_size=8, color=MUTED)

    # Default Normal font
    normal_style = doc.styles["Normal"]
    normal_style.font.name = "Calibri"
    normal_style.font.size = Pt(9.5)
    normal_style.font.color.rgb = SLATE

    CONTENT_WIDTH_IN = 6.91  # 8.27 - 0.68*2

    # Helper functions
    def add_h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(13)
        p.paragraph_format.space_after = Pt(5)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.bold = True
        r.font.name = "Calibri"
        r.font.size = Pt(14)
        r.font.color.rgb = NAVY
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(9)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.bold = True
        r.font.name = "Calibri"
        r.font.size = Pt(11)
        r.font.color.rgb = TEAL
        return p

    def add_body(markup, space_after=5):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.18
        add_rich_runs(p, markup, base_size=9.5, base_color=SLATE)
        return p

    def add_bullet(markup):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.22)
        p.paragraph_format.first_line_indent = Inches(-0.14)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.15
        add_rich_runs(p, markup, base_size=9.5, base_color=SLATE)
        return p

    def add_code_block(code_text):
        t = doc.add_table(rows=1, cols=1)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False
        cell = t.cell(0, 0)
        cell.width = Inches(CONTENT_WIDTH_IN)
        set_cell_shading(cell, CODE_BG_HEX)
        set_cell_margins(cell, top=100, bottom=100, left=130, right=130)
        set_cell_borders(
            cell,
            top=("single", 4, BORDER_HEX),
            bottom=("single", 4, BORDER_HEX),
            left=("single", 4, BORDER_HEX),
            right=("single", 4, BORDER_HEX),
        )
        prevent_row_split(t.rows[0])
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.08
        r = p.add_run(code_text)
        r.font.name = "Consolas"
        r.font.size = Pt(8)
        r.font.color.rgb = NAVY

        sp = doc.add_paragraph()
        sp.paragraph_format.space_before = Pt(0)
        sp.paragraph_format.space_after = Pt(4)

    def add_callout(title, body_markup, warn=False):
        bg = WARN_BG_HEX if warn else CALLOUT_BG_HEX
        accent = WARN_BORDER_HEX if warn else TEAL_HEX
        title_clr = WARN_CLR if warn else TEAL
        t = doc.add_table(rows=1, cols=1)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False
        cell = t.cell(0, 0)
        cell.width = Inches(CONTENT_WIDTH_IN)
        set_cell_shading(cell, bg)
        set_cell_margins(cell, top=100, bottom=100, left=150, right=140)
        set_cell_borders(
            cell,
            top=("single", 4, BORDER_HEX),
            bottom=("single", 4, BORDER_HEX),
            right=("single", 4, BORDER_HEX),
            left=("single", 24, accent),
        )
        prevent_row_split(t.rows[0])
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2)
        rt = p.add_run(title)
        rt.bold = True
        rt.font.name = "Calibri"
        rt.font.size = Pt(9)
        rt.font.color.rgb = title_clr

        p2 = cell.add_paragraph()
        p2.paragraph_format.space_before = Pt(0)
        p2.paragraph_format.space_after = Pt(0)
        p2.paragraph_format.line_spacing = 1.15
        add_rich_runs(p2, body_markup, base_size=9, base_color=SLATE)

        sp = doc.add_paragraph()
        sp.paragraph_format.space_before = Pt(0)
        sp.paragraph_format.space_after = Pt(4)

    def add_styled_table(headers, rows_data, col_widths_in, font_size=8.5, first_col_bold=True):
        t = doc.add_table(rows=1 + len(rows_data), cols=len(headers))
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False
        set_table_borders(t, color=BORDER_HEX, sz=4)

        # Header row
        hdr_row = t.rows[0]
        repeat_header_row(hdr_row)
        prevent_row_split(hdr_row)
        for ci, htext in enumerate(headers):
            cell = hdr_row.cells[ci]
            cell.width = Inches(col_widths_in[ci])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            set_cell_shading(cell, NAVY_HEX)
            set_cell_margins(cell, top=80, bottom=80, left=95, right=95)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(unescape_html(htext))
            r.bold = True
            r.font.name = "Calibri"
            r.font.size = Pt(font_size)
            r.font.color.rgb = WHITE

        # Body rows
        for ri, row_vals in enumerate(rows_data):
            row = t.rows[ri + 1]
            prevent_row_split(row)
            bg = LIGHT_BG_HEX if ri % 2 == 1 else "FFFFFF"
            for ci, val in enumerate(row_vals):
                cell = row.cells[ci]
                cell.width = Inches(col_widths_in[ci])
                cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
                set_cell_shading(cell, bg)
                set_cell_margins(cell, top=70, bottom=70, left=95, right=95)
                p = cell.paragraphs[0]
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.12
                is_b = first_col_bold and ci == 0
                clr = NAVY if is_b else SLATE
                add_rich_runs(p, val, base_size=font_size, base_color=clr, base_bold=is_b)

        sp = doc.add_paragraph()
        sp.paragraph_format.space_before = Pt(0)
        sp.paragraph_format.space_after = Pt(4)

    # =========================================================================
    # PAGE 1: COVER PAGE
    # =========================================================================
    sp_top = doc.add_paragraph()
    sp_top.paragraph_format.space_before = Pt(46)

    p_tag = doc.add_paragraph()
    p_tag.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_tag.paragraph_format.space_after = Pt(10)
    r_tag = p_tag.add_run("PROJECT DEFENSE")
    r_tag.bold = True
    r_tag.font.size = Pt(12)
    r_tag.font.color.rgb = TEAL

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(14)
    r_t = p_title.add_run("MASTER PREPARATION\nHANDBOOK")
    r_t.bold = True
    r_t.font.size = Pt(26)
    r_t.font.color.rgb = NAVY

    # Teal accent rule table centered
    bar_t = doc.add_table(rows=1, cols=1)
    bar_t.alignment = WD_TABLE_ALIGNMENT.CENTER
    bar_t.autofit = False
    bcell = bar_t.cell(0, 0)
    bcell.width = Inches(1.5)
    set_cell_shading(bcell, TEAL_HEX)
    set_cell_margins(bcell, top=25, bottom=25, left=0, right=0)
    bp = bcell.paragraphs[0]
    bp.paragraph_format.space_after = Pt(0)

    sp_b = doc.add_paragraph()
    sp_b.paragraph_format.space_after = Pt(10)

    p_proj = doc.add_paragraph()
    p_proj.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_proj.paragraph_format.space_after = Pt(6)
    r_pr = p_proj.add_run("CLASS TIMETABLE WEB APPLICATION")
    r_pr.bold = True
    r_pr.font.size = Pt(15)
    r_pr.font.color.rgb = NAVY

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(22)
    r_su = p_sub.add_run("Technical understanding  •  Presentation script  •  Live demonstration  •  Examiner questions")
    r_su.font.size = Pt(10)
    r_su.font.color.rgb = MUTED

    # Cover presenter details table
    cov_rows = [
        ("Student / Presenter", ""),
        ("Matriculation Number", ""),
        ("Department / Programme", ""),
        ("Supervisor", ""),
        ("Institution", ""),
        ("Project Edition / Folder", ""),
        ("Defense Date", ""),
    ]
    t_cov = doc.add_table(rows=len(cov_rows), cols=2)
    t_cov.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_cov.autofit = False
    set_table_borders(t_cov, color=BORDER_HEX, sz=4)
    for idx, (lbl, _) in enumerate(cov_rows):
        row = t_cov.rows[idx]
        prevent_row_split(row)
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.1)
        c1.width = Inches(3.6)
        set_cell_shading(c0, LIGHT_BG_HEX)
        set_cell_shading(c1, "FFFFFF")
        set_cell_margins(c0, top=115, bottom=115, left=130, right=120)
        set_cell_margins(c1, top=115, bottom=115, left=130, right=120)
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(lbl)
        r0.bold = True
        r0.font.size = Pt(9.5)
        r0.font.color.rgb = NAVY
        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        r1 = p1.add_run("___________________________________________")
        r1.font.size = Pt(9.5)
        r1.font.color.rgb = MUTED

    sp_c = doc.add_paragraph()
    sp_c.paragraph_format.space_before = Pt(26)

    p_fn1 = doc.add_paragraph()
    p_fn1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_fn1.paragraph_format.space_after = Pt(3)
    r_fn1 = p_fn1.add_run("Prepared directly from the implemented Django Timetable source code and test suite.")
    r_fn1.italic = True
    r_fn1.font.size = Pt(9)
    r_fn1.font.color.rgb = MUTED

    p_fn2 = doc.add_paragraph()
    p_fn2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_fn2 = p_fn2.add_run("Use this handbook to understand the project, not to memorise words you cannot explain.")
    r_fn2.bold = True
    r_fn2.font.size = Pt(9)
    r_fn2.font.color.rgb = TEAL

    doc.add_page_break()

    # =========================================================================
    # PAGE 2: HOW TO USE THIS HANDBOOK & CONTENTS
    # =========================================================================
    add_h1("HOW TO USE THIS HANDBOOK")
    add_body(
        "This handbook is arranged to help a presenter move from the purpose of the project to its implementation, "
        "demonstrate the important workflows live, and answer technical follow-up questions with clarity. Read the core explanations first, "
        "practise the live demonstration on your chosen edition, and then test yourself against the 30-question examiner bank."
    )

    add_styled_table(
        ["PART", "WHAT YOU WILL PREPARE"],
        [
            ["01. Project understanding", "Problem, proposed solution, users, objectives, Question 1 requirements (a–e), and scope."],
            ["02. Architecture", "Technology stack, folder structure, Django MVT, request lifecycle, and 3-table database design."],
            ["03. Implementation", "Interval-overlap conflict validation, views, forms, templates, and responsive pure CSS."],
            ["04. Demonstration", "Practical walkthrough of filtering, admin login, live venue clash blocking, and Django Admin."],
            ["05. Quality and deployment", "Security controls, query optimisation, automated tests, setup commands, and Vercel hosting limits."],
            ["06. Defense practice", "Presentation script, 30 examiner questions, revision facts, glossary, and final readiness checklist."],
        ],
        [1.95, 4.96],
    )

    add_callout(
        "IMPORTANT ACCURACY RULE",
        "This handbook explains the exact system implemented across the repository. Before your defense, verify the exact folder, institution "
        "name, admin username, and layout edition you are presenting (main <b>boysle</b> or <b>person1_timetable</b>–<b>person13_timetable</b>). "
        "Only claim features that are actually implemented in your edition."
    )

    add_h1("CONTENTS AT A GLANCE")
    for item in [
        "1. Project overview and problem definition",
        "2. Objectives, requirements and scope",
        "3. Technology stack and design decisions",
        "4. Folder structure and file responsibilities",
        "5. Django MVT architecture and request lifecycle",
        "6. Database design and relationships",
        "7. Business logic, conflict validation and user interface",
        "8. Functional workflows and live demonstration",
        "9. The 14 BOYSLE timetable editions (Main + Persons 1 to 13)",
        "10. Security, data integrity and performance",
        "11. Testing, local setup and Vercel deployment",
        "12. Presentation script and transition phrases",
        "13. Examiner question bank (30 questions & answers)",
        "14. Final preparation and demonstration checklist",
        "15. Quick revision sheet and glossary",
    ]:
        add_bullet(f"• {item}")

    doc.add_page_break()

    # =========================================================================
    # SECTION 1: PROJECT OVERVIEW AND PROBLEM DEFINITION
    # =========================================================================
    add_h1("1. PROJECT OVERVIEW AND PROBLEM DEFINITION")
    add_h2("1.1 Project identity")
    add_body(
        "The Class Timetable Web Application is a lightweight, mobile-responsive web application built with Django and SQLite. "
        "It enables students to view their Monday-to-Friday class timetable, filter courses by department or academic level, and "
        "enables administrators to add, edit, and delete timetable entries while automatically preventing venue scheduling conflicts."
    )
    add_styled_table(
        ["PROJECT ATTRIBUTE", "IMPLEMENTED SPECIFICATION"],
        [
            ["Application domain", "Academic weekly class timetable management & venue conflict prevention (Question 1)"],
            ["Backend framework", "Django (verified on Python 3.13 locally / Python 3.12 on Vercel); server-rendered MVT"],
            ["Database", "SQLite 3; local database file is <b>db.sqlite3</b> (copied to <b>/tmp/db.sqlite3</b> on Vercel)"],
            ["Frontend", "Semantic HTML5 with self-contained responsive CSS3 (mobile-ready with zero external CDN dependencies)"],
            ["Static file serving", "WhiteNoise (<b>whitenoise.storage.CompressedStaticFilesStorage</b>) for Django Admin & assets"],
            ["External AI / APIs", "None; scheduling conflict detection uses deterministic time-interval mathematics"],
            ["Editions covered", "Main <b>boysle</b> project plus 13 standalone themed editions (<b>person1_timetable</b>–<b>person13_timetable</b>)"],
            ["Automated tests", "Django <b>TestCase</b> suite (17 tests in main <b>boysle</b>; 2–4 tests in each standalone edition)"],
        ],
        [1.95, 4.96],
    )

    add_h2("1.2 The problem being addressed")
    add_body("In many universities and colleges, class timetables are still circulated via notice-board printouts, PDFs, or spreadsheets. This creates practical issues:")
    for p in [
        "• <b>Double-booked lecture venues:</b> Without automated checks, two departments or levels may accidentally be assigned the same hall at the same time.",
        "• <b>Cluttered schedules:</b> Students must scan long multi-department sheets just to find classes for their own department and level.",
        "• <b>Slow manual updates:</b> When a lecture time or room changes, static PDFs become outdated immediately and cause student confusion.",
        "• <b>Poor mobile usability:</b> Wide spreadsheet printouts require horizontal zooming and scrolling on smartphones.",
        "• <b>Unauthorized or inconsistent edits:</b> Shared spreadsheets lack strict validation rules and role-gated administrative workflows.",
    ]:
        add_bullet(p)

    add_h2("1.3 Proposed solution")
    add_body(
        "The application replaces static schedules with a centralized Django web portal. Students open a single URL on a phone or "
        "laptop to view classes grouped clearly from Monday to Friday (displaying Course Code, Course Title, Lecture Venue, Day, "
        "and Time) and filter by Department or Academic Level. Authenticated administrators can add, edit, or delete entries via "
        "dedicated web forms or the Django Admin interface, with every save checked by an interval-overlap conflict rule."
    )

    add_h2("1.4 The project in one sentence")
    add_callout(
        "MEMORISE THE IDEA, NOT THE WORDING",
        "This project is a lightweight Django-based class timetable application that lets students view and filter Monday–Friday schedules "
        "while allowing administrators to manage entries without ever double-booking a lecture venue."
    )

    add_h2("1.5 Who benefits?")
    add_styled_table(
        ["USER / STAKEHOLDER", "PRACTICAL BENEFIT"],
        [
            ["Students", "Can view their weekly Mon–Fri classes on mobile or desktop and filter directly to their Department and Level."],
            ["Timetable Administrators", "Can log in to add, update, or delete classes with automatic protection against venue clashes."],
            ["Academic Departments", "Receive consistent, typo-free venue and department records rather than conflicting spreadsheet drafts."],
        ],
        [2.05, 4.86],
    )

    add_callout(
        "SCOPE CAUTION",
        "The implemented system enforces <b>venue + day</b> time-overlap conflicts and uses Django's built-in administrator authentication "
        "for adding, editing, and deleting classes. It does not implement student personal registration accounts, lecturer-level overlap tracking, "
        "or persistent cloud PostgreSQL storage. Be clear about this boundary during the defense.",
        warn=True,
    )

    # =========================================================================
    # SECTION 2: OBJECTIVES, REQUIREMENTS AND SCOPE
    # =========================================================================
    add_h1("2. OBJECTIVES, REQUIREMENTS AND SCOPE")
    add_h2("2.1 Main objective")
    add_body(
        "To build a simple, reliable, mobile-responsive Django web application for publishing weekly academic timetables, "
        "filtering schedules by department or level, and preventing lecture-venue scheduling conflicts."
    )

    add_h2("2.2 Specific objectives")
    for i, obj in enumerate([
        "Display the weekly academic timetable clearly from Monday to Friday.",
        "Show Course Code, Course Title, Lecture Venue, Day, and Start/End Time for every class.",
        "Provide authenticated administrator workflows to add, edit, and delete timetable entries.",
        "Prevent scheduling conflicts when two classes target the same venue at overlapping times on the same day.",
        "Provide instant filtering options by Department and Academic Level.",
        "Ensure mobile responsiveness across smartphones, tablets, and desktops without external frontend complexity.",
        "Verify core conflict and filtering behaviors using automated Django unit tests.",
    ], 1):
        add_bullet(f"{i}. {obj}")

    add_h2("2.3 Functional requirements (aligned with Exercise Question 1)")
    add_styled_table(
        ["ID", "REQUIREMENT", "WHAT THE SYSTEM DOES"],
        [
            ["FR-01", "Weekly Mon–Fri schedule (Q1a)", "Groups and orders scheduled classes chronologically from Monday through Friday."],
            ["FR-02", "Class metadata display (Q1b)", "Displays Course Code, Course Title, Lecture Venue, Day of Week, and Start/End Time."],
            ["FR-03", "Admin CRUD operations (Q1c)", "Authenticated admins can Add, Edit, and Delete entries via web views and <b>/admin/</b>."],
            ["FR-04", "Venue conflict prevention (Q1d)", "Blocks overlapping time slots in the same venue on the same day via <b>clean()</b> validation."],
            ["FR-05", "Department & level filters (Q1e)", "Filters the weekly timetable via GET dropdowns for Department and Academic Level (100–500)."],
            ["FR-06", "Data seeding & persistence", "Provides <b>seed_data</b> management commands and persists records in SQLite 3."],
        ],
        [0.68, 2.05, 4.18],
    )

    add_h2("2.4 Non-functional qualities evidenced by the design")
    add_styled_table(
        ["QUALITY", "HOW THE PROJECT ADDRESSES IT"],
        [
            ["Usability & Mobile UX", "Responsive CSS media queries adapt desktop tables, grids, and timelines into single-column phone cards."],
            ["Maintainability", "Clean Django separation across models, forms, views, URLs, admin config, templates, and tests."],
            ["Data integrity", "Normalized ForeignKeys, unique Department/Venue names, time-order checks, and <b>full_clean()</b> in <b>save()</b>."],
            ["Security baseline", "<b>@login_required</b> on mutations, CSRF middleware & tokens, POST-only deletes, ORM parameterisation, XSS escaping."],
            ["Performance", "<b>select_related('department', 'venue')</b> fetches linked labels in a single SQL join without N+1 queries."],
            ["Portability", "Self-contained CSS and SQLite 3 mean zero external database servers or Node build steps are needed."],
        ],
        [1.75, 5.16],
    )

    add_h2("2.5 Scope and boundaries")
    add_body(
        "The system covers public student timetable viewing/filtering, authenticated admin CRUD, and venue-level conflict prevention. "
        "Out-of-scope items (good candidates for Version 2) include student user accounts, lecturer clash checks across different venues, "
        "weekend classes (Saturday/Sunday), email notifications, and persistent managed PostgreSQL in cloud hosting."
    )

    # =========================================================================
    # SECTION 3: TECHNOLOGY STACK AND DESIGN DECISIONS
    # =========================================================================
    add_h1("3. TECHNOLOGY STACK AND DESIGN DECISIONS")
    add_h2("3.1 Technologies and their roles")
    add_styled_table(
        ["TECHNOLOGY", "ROLE IN THIS PROJECT", "HOW TO EXPLAIN IT"],
        [
            ["Python", "Programming language", "Implements models, conflict-checking rules, view functions, forms, and tests."],
            ["Django", "Backend web framework", "Provides URL routing, ORM, migrations, forms, authentication, CSRF protection, and Admin panel."],
            ["SQLite 3", "Relational database", "Stores Departments, Venues, Timetable Entries, and Admin Users in <b>db.sqlite3</b>."],
            ["HTML5", "Page structure", "Defines semantic markup for the weekly timetable, filter bar, forms, and login screens."],
            ["Self-contained CSS3", "Visual layout & mobile UX", "Provides each edition's distinct theme and responsive phone layouts without external CDNs."],
            ["WhiteNoise", "Static file serving", "Serves collected Django Admin CSS/JS directly from the Python WSGI app on Vercel."],
            ["Vercel", "Cloud hosting target", "Runs the Django WSGI app serverlessly via <b>@vercel/python</b> and <b>vercel.json</b>."],
        ],
        [1.45, 1.72, 3.74],
    )

    add_h2("3.2 Why Django instead of Ruby on Rails or plain PHP?")
    add_body(
        "Question 1 gave a choice between Django and Ruby on Rails. Django was selected because it is Python-based and "
        "'batteries-included': it ships with an integrated ORM, schema migrations, session authentication, CSRF/XSS/SQLi protections, "
        "a built-in <b>/admin/</b> portal, and a unit test runner. This keeps the codebase concise and easy to audit."
    )

    add_h2("3.3 Why SQLite?")
    add_body(
        "SQLite is ideal for local development, academic submission, and portable demonstrations because it stores the entire database "
        "in one file (<b>db.sqlite3</b>) with zero external server setup. Because all queries go through Django's ORM, switching to "
        "PostgreSQL or MySQL in production requires changing only the <b>DATABASES</b> dictionary in <b>settings.py</b>."
    )

    add_h2("3.4 Why no AI or external JavaScript frameworks?")
    add_body(
        "Detecting whether two time ranges overlap is an exact mathematical comparison—AI would add complexity without improving accuracy. "
        "Similarly, server-rendered Django templates paired with clean pure CSS handle filtering, forms, and mobile responsiveness without "
        "needing a separate React build pipeline or API layer."
    )

    add_callout(
        "STRONG DEFENSE PRINCIPLE",
        "Explain why each technology fits this specific timetable problem. Avoid saying one framework is universally 'better' than another."
    )

    # =========================================================================
    # SECTION 4: FOLDER STRUCTURE AND FILE RESPONSIBILITIES
    # =========================================================================
    add_h1("4. FOLDER STRUCTURE AND FILE RESPONSIBILITIES")
    add_body(
        "Each project follows Django's standard two-package layout: a configuration package (<b>timetable_system/</b> in the main project, "
        "or <b>&lt;brand&gt;_system/</b> in standalone editions) and a domain application package named <b>timetable/</b>."
    )

    add_h2("4.1 Project directory tree")
    add_code_block(
"""timetable-project/
|-- manage.py                      # Django CLI (runserver, migrate, test, seed_data)
|-- requirements.txt               # Django and whitenoise dependencies
|-- vercel.json                    # Vercel @vercel/python build and routing rules
|-- db.sqlite3                     # Pre-seeded SQLite 3 database
|-- staticfiles/                   # Collected static assets for WhiteNoise
|-- <project>_system/              # Configuration package (e.g. timetable_system/)
|   |-- settings.py                # Apps, middleware, SQLite /tmp logic, WhiteNoise
|   |-- urls.py                    # Root router (/admin/ and timetable.urls)
|   +-- wsgi.py                    # WSGI application entrypoint (`app` for Vercel)
+-- timetable/                     # Core timetable application
    |-- models.py                  # Department, Venue, TimetableEntry + clean()
    |-- forms.py                   # TimetableEntryForm with HTML5 time inputs
    |-- views.py                   # timetable_list, CRUD views, login/logout
    |-- urls.py                    # App routes ('', 'add/', '<pk>/edit/', '<pk>/delete/')
    |-- admin.py                   # Django Admin (list_display, list_filter, search)
    |-- tests.py                   # Automated Django TestCase suite
    |-- migrations/0001_initial.py # Database schema migration
    |-- management/commands/
    |   +-- seed_data.py           # Populates admin user, depts, venues, classes
    +-- templates/timetable/
        |-- base.html              # Shared layout, nav, messages, responsive CSS
        |-- timetable_list.html    # Weekly Mon-Fri schedule & Dept/Level filter
        |-- timetable_form.html    # Add / Edit form displaying conflict errors
        |-- timetable_confirm_delete.html  # Safe POST deletion confirmation
        +-- login.html             # Administrator sign-in form"""
    )

    add_h2("4.2 Key file responsibilities")
    add_styled_table(
        ["FILE", "RESPONSIBILITY"],
        [
            ["manage.py", "Command-line runner for <b>runserver</b>, <b>makemigrations</b>, <b>migrate</b>, <b>seed_data</b>, <b>collectstatic</b>, and <b>test</b>."],
            ["<project>/settings.py", "Registers <b>timetable</b>, configures <b>WhiteNoiseMiddleware</b>, templates, and switches SQLite to <b>/tmp/db.sqlite3</b> when <b>VERCEL</b> env var is present."],
            ["<project>/urls.py", "Dispatches <b>/admin/</b> to Django's admin site and routes root traffic into <b>timetable.urls</b>."],
            ["<project>/wsgi.py", "Exposes WSGI <b>application</b> (and alias <b>app</b>) so Vercel's Python runtime can serve requests."],
            ["timetable/models.py", "Defines <b>Department</b>, <b>Venue</b>, and <b>TimetableEntry</b> models, ordering, and interval-overlap validation."],
            ["timetable/forms.py", "Defines <b>TimetableEntryForm</b> mapping all 8 user-editable fields and HTML5 <b>type='time'</b> inputs."],
            ["timetable/views.py", "Implements public Mon–Fri listing/filtering and <b>@login_required</b> admin Create/Edit/Delete + login/logout."],
            ["timetable/admin.py", "Registers <b>DepartmentAdmin</b>, <b>VenueAdmin</b>, and <b>TimetableEntryAdmin</b> with filters and search bars."],
            ["timetable/tests.py", "Runs isolated unit tests checking clash rejection, adjacent slots, self-edits, filters, and CRUD."],
        ],
        [1.85, 5.06],
    )

    add_callout(
        "HOW TO EXPLAIN THE STRUCTURE",
        "The project config folder (<b>&lt;project&gt;_system/</b>) controls how Django runs globally; the <b>timetable/</b> app holds all timetable domain logic, data models, conflict checks, and HTML pages."
    )

    # =========================================================================
    # SECTION 5: DJANGO MVT ARCHITECTURE AND REQUEST LIFECYCLE
    # =========================================================================
    add_h1("5. DJANGO MVT ARCHITECTURE AND REQUEST LIFECYCLE")
    add_h2("5.1 What MVT means")
    add_styled_table(
        ["LAYER", "RESPONSIBILITY", "PROJECT FILES"],
        [
            ["Model", "Defines database tables, ForeignKey links, ordering, and venue conflict validation.", "timetable/models.py"],
            ["View", "Handles HTTP GET/POST requests, applies filters, checks login, saves/deletes data.", "timetable/views.py, timetable/urls.py, timetable/forms.py"],
            ["Template", "Renders HTML pages using Django Template Language and mobile-responsive CSS.", "timetable/templates/timetable/*.html"],
        ],
        [0.95, 3.68, 2.28],
    )

    add_callout(
        "EXAMINER QUESTION: WHO ACTS AS THE CONTROLLER IN DJANGO?",
        "In classic MVC, a Controller routes requests. In Django's MVT, <b>Django's URL dispatcher</b> (<b>urls.py</b>) combined with the framework "
        "acts as the router, sending each request to the matching Python <b>View</b> function, which coordinates Forms and Models before rendering a <b>Template</b>."
    )

    add_h2("5.2 Eight stages of a request")
    add_styled_table(
        ["STAGE", "WHAT HAPPENS"],
        [
            ["1. Browser request", "Student or admin opens <b>/</b>, <b>/?department=1&amp;level=200</b>, or submits <b>POST /add/</b>."],
            ["2. WSGI & Middleware", "Request enters <b>wsgi.py</b> and passes Security, WhiteNoise, Session, CSRF, Auth, and Messages middleware."],
            ["3. URL routing", "Root <b>urls.py</b> delegates to <b>timetable/urls.py</b>, matching the URL to a view function."],
            ["4. View function", "For example, <b>timetable_list()</b> reads query parameters or <b>entry_create()</b> checks <b>@login_required</b>."],
            ["5. Form & Model validation", "On POST, <b>TimetableEntryForm.is_valid()</b> invokes <b>TimetableEntry.clean()</b> to verify times and check venue clashes."],
            ["6. ORM & SQLite", "Django ORM translates queries into SQL against <b>db.sqlite3</b> (using <b>select_related</b> for fast joins)."],
            ["7. Response generation", "View either renders HTML (<b>render()</b>) or redirects cleanly after a successful POST save/delete."],
            ["8. Browser presentation", "Browser displays the styled weekly timetable, error banner, or confirmation message."],
        ],
        [1.75, 5.16],
    )

    add_h2("5.3 Tracing a filter request vs. a save request")
    add_body(
        "<b>Filtering (GET):</b> When a student chooses Department = 1 and Level = 200 and clicks Filter, the form sends <b>GET /?department=1&amp;level=200</b>. "
        "<b>timetable_list()</b> chains <b>entries.filter(department_id=1).filter(level='200')</b>, sorts entries by weekday order (Monday–Friday) and <b>start_time</b>, "
        "and groups them into the dictionary <b>timetable_by_day</b>.<br/>"
        "<b>Saving (POST):</b> When an admin submits <b>/add/</b>, <b>entry_create()</b> binds <b>POST</b> data to <b>TimetableEntryForm</b>. "
        "Calling <b>form.is_valid()</b> triggers <b>TimetableEntry.clean()</b>. If a venue conflict is found, validation fails and the form re-renders with the red conflict error without touching the database."
    )

    # =========================================================================
    # SECTION 6: DATABASE DESIGN AND RELATIONSHIPS
    # =========================================================================
    add_h1("6. DATABASE DESIGN AND RELATIONSHIPS")
    add_h2("6.1 The three database tables")
    add_styled_table(
        ["MODEL / TABLE", "FIELDS", "PURPOSE AND RELATIONSHIPS"],
        [
            ["Department", "id, name, code", "Stores academic departments (e.g. Computer Science, CSC). Both <b>name</b> and <b>code</b> are unique."],
            ["Venue", "id, name, capacity", "Stores lecture halls/labs (e.g. Lecture Theatre A, capacity 120). <b>name</b> is unique."],
            ["TimetableEntry", "id, course_code, course_title, department (FK), level, venue (FK), day, start_time, end_time", "Stores each scheduled lecture, linking via ForeignKey to one Department and one Venue, with <b>day</b> limited to Monday–Friday and <b>level</b> 100–500."],
        ],
        [1.30, 2.15, 3.46],
    )

    add_h2("6.2 Relationships in plain language")
    for r in [
        "• One <b>Department</b> can have many <b>TimetableEntry</b> classes; each class belongs to one Department (One-to-Many via <b>ForeignKey</b>).",
        "• One <b>Venue</b> can host many <b>TimetableEntry</b> classes across the week; each class takes place in one Venue (One-to-Many via <b>ForeignKey</b>).",
        "• Both ForeignKeys use <b>on_delete=models.CASCADE</b>, meaning removing an obsolete Department or Venue cleans up dependent slots without leaving orphaned rows.",
    ]:
        add_bullet(r)

    add_h2("6.3 Why separate Department and Venue models?")
    add_body(
        "If Venue were a plain text box instead of a <b>ForeignKey</b> to a <b>Venue</b> table, an administrator could type <i>'LT 1'</i> once "
        "and <i>'Lecture Theatre 1'</i> the next time. Those two strings wouldn't match in database equality checks, allowing a hidden double-booking! "
        "Normalizing <b>Department</b> and <b>Venue</b> into separate tables guarantees consistent dropdown options, reliable filtering, and exact clash detection."
    )

    add_h2("6.4 Database constraints and validation rules")
    add_styled_table(
        ["RULE / CONSTRAINT", "WHERE DEFINED", "WHAT IT PREVENTS"],
        [
            ["Department name & code unique", "Field <b>unique=True</b>", "Duplicate department names or short codes."],
            ["Venue name unique", "Field <b>unique=True</b>", "Duplicate lecture hall records."],
            ["Controlled Day & Level choices", "<b>DAY_CHOICES</b> / <b>LEVEL_CHOICES</b>", "Invalid weekdays (like Saturday/Sunday) or invalid level strings."],
            ["Start before End time", "<b>TimetableEntry.clean()</b>", "Saving an entry where <b>start_time &gt;= end_time</b> (zero or negative duration)."],
            ["Venue time-overlap block", "<b>TimetableEntry.clean()</b> + <b>full_clean()</b> in <b>save()</b>", "Assigning two classes to the same venue on the same day at overlapping times."],
        ],
        [1.95, 2.15, 2.81],
    )

    add_callout(
        "TERMINOLOGY PRECISION",
        "Be accurate when asked: <b>Department.name</b>, <b>Department.code</b>, and <b>Venue.name</b> use database-level <b>unique=True</b> constraints, "
        "while time-range overlap prevention is enforced in Python via Django model validation (<b>TimetableEntry.clean()</b> triggered automatically inside <b>save()</b> via <b>self.full_clean()</b>)."
    )

    # =========================================================================
    # SECTION 7: BUSINESS LOGIC, VALIDATION AND USER INTERFACE
    # =========================================================================
    add_h1("7. BUSINESS LOGIC, CONFLICT VALIDATION AND USER INTERFACE")
    add_h2("7.1 The Venue Conflict-Prevention Formula")
    add_body(
        "Two classes on the same <b>day</b> in the same <b>venue</b> overlap if and only if the existing class starts before the new class ends "
        "<b>AND</b> the existing class ends after the new class starts:"
    )
    add_code_block(
"""if self.start_time >= self.end_time:
    raise ValidationError({'end_time': "End time must be strictly after start time."})

conflicts = TimetableEntry.objects.filter(
    venue=self.venue,
    day=self.day,
    start_time__lt=self.end_time,   # existing.start_time < new.end_time
    end_time__gt=self.start_time,   # existing.end_time   > new.start_time
)
if self.pk:
    conflicts = conflicts.exclude(pk=self.pk)  # exclude self when editing!

if conflicts.exists():
    c = conflicts.first()
    raise ValidationError(
        f"Scheduling Conflict: Venue '{self.venue.name}' is already assigned..."
    )"""
    )

    add_h2("7.2 Truth table & worked examples (Existing slot: Monday 09:00 AM – 11:00 AM in Venue A)")
    add_styled_table(
        ["ATTEMPTED NEW SLOT", "existing.start < new.end", "existing.end > new.start", "RESULT"],
        [
            ["09:00 – 11:00 (Exact match)", "09:00 &lt; 11:00 (True)", "11:00 &gt; 09:00 (True)", "<b>BLOCKED (Clash)</b>"],
            ["10:00 – 12:00 (Starts inside)", "09:00 &lt; 12:00 (True)", "11:00 &gt; 10:00 (True)", "<b>BLOCKED (Clash)</b>"],
            ["08:00 – 09:30 (Ends inside)", "09:00 &lt; 09:30 (True)", "11:00 &gt; 08:00 (True)", "<b>BLOCKED (Clash)</b>"],
            ["08:00 – 12:00 (Engulfs slot)", "09:00 &lt; 12:00 (True)", "11:00 &gt; 08:00 (True)", "<b>BLOCKED (Clash)</b>"],
            ["11:00 – 13:00 (Back-to-back)", "09:00 &lt; 13:00 (True)", "11:00 &gt; 11:00 (False)", "<b>ALLOWED</b>"],
            ["07:00 – 09:00 (Ends at start)", "09:00 &lt; 09:00 (False)", "11:00 &gt; 07:00 (True)", "<b>ALLOWED</b>"],
            ["09:00 – 11:00 (Venue B / Tue)", "Different venue or day", "Not matched by filter()", "<b>ALLOWED</b>"],
        ],
        [1.95, 1.75, 1.80, 1.41],
        first_col_bold=False,
    )

    add_h2("7.3 Crucial edge cases handled")
    for e in [
        "• <b>Self-exclusion on edits (<code>if self.pk: conflicts = conflicts.exclude(pk=self.pk)</code>):</b> When an admin edits an existing class (for example changing the course title or adjusting duration), excluding its own primary key stops it from conflicting with itself.",
        "• <b>Global enforcement (<code>full_clean()</code> in <code>save()</code>):</b> Django's <code>Model.save()</code> does not automatically run <code>clean()</code> on direct ORM calls. Overriding <code>save()</code> to call <code>self.full_clean()</code> guarantees conflict protection across web forms, Django Admin, seed scripts, and unit tests.",
        "• <b>Chronological ordering in views:</b> Because weekday strings do not sort alphabetically (Friday would come before Monday), <code>timetable_list</code> sorts entries in Python using <code>WEEKDAYS.index(e.day)</code> and <code>e.start_time</code> before grouping into Monday–Friday.",
    ]:
        add_bullet(e)

    add_h2("7.4 Templates, forms, and mobile-responsive CSS")
    add_body(
        "All five HTML templates inherit from <b>base.html</b>, which sets <code>&lt;meta name='viewport' content='width=device-width, initial-scale=1.0'&gt;</code> "
        "and defines clean CSS variables and responsive breakpoints (<code>@media (max-width: 680px)</code> / <code>780px</code> / <code>960px</code>). "
        "On wide screens, editions show tables, multi-column grids, Kanban boards, or sidebars; on mobile phones, columns stack cleanly and tables turn into labeled card rows so there is zero horizontal scrolling. "
        "<code>TimetableEntryForm</code> renders native HTML5 <code>type='time'</code> inputs so mobile browsers open their native clock pickers."
    )

    # =========================================================================
    # SECTION 8: FUNCTIONAL WORKFLOWS AND LIVE DEMONSTRATION
    # =========================================================================
    add_h1("8. FUNCTIONAL WORKFLOWS AND LIVE DEMONSTRATION")
    add_h2("8.1 Recommended demonstration order (5 minutes)")
    add_styled_table(
        ["STEP", "ACTION TO PERFORM", "WHAT TO EXPLAIN / PROVE"],
        [
            ["1. Open timetable", "Open the live Vercel URL or <b>http://127.0.0.1:8000/</b>.", "Show the Monday–Friday weekly layout displaying Course Code, Title, Venue, Day, and Time."],
            ["2. Show mobile layout", "Narrow the browser window (or open on your phone).", "Prove the UI automatically adapts into clean single-column mobile cards with no cut-off text."],
            ["3. Filter by Dept/Level", "Select a Department and Level, click <b>Filter</b>, then click <b>Reset</b>.", "Demonstrate GET filtering (<b>/?department=1&amp;level=200</b>) isolating a student's exact classes."],
            ["4. Admin login", "Click <b>Admin Login</b> and sign in with your edition's credentials.", "Point out that Edit and Delete controls only appear after authentication (<b>@login_required</b>)."],
            ["5. Trigger venue clash", "Click <b>+ Add Class</b>; pick Monday and an occupied venue at an overlapping time (e.g. 08:30–09:30 over 08:00–10:00).", "Show the red <b>Scheduling Conflict</b> error blocking the save without corrupting the database."],
            ["6. Book valid slot", "Change the time to a free slot (e.g. starting right when the prior class ends, 10:00–12:00) and save.", "Prove back-to-back classes are allowed and the new class immediately appears under Monday."],
            ["7. Edit & Delete", "Click <b>Edit</b> on the test entry to update its title, then click <b>Delete</b> and confirm.", "Verify self-edit doesn't self-clash and deletion uses a safe POST confirmation page."],
            ["8. Django Admin", "Open <b>/admin/</b> in a new tab.", "Show Departments, Venues, and Timetable Entries manageable in Django's built-in admin console."],
        ],
        [1.30, 2.75, 2.86],
    )

    add_h2("8.2 Demonstration setup commands (local laptop backup)")
    add_code_block(
"""# 1. Enter your assigned project folder (e.g. boysle or person1_timetable..person13_timetable)
cd c:\\Users\\HP\\boysle

# 2. Apply migrations and populate sample data (already done, safe to re-run)
python manage.py migrate
python manage.py seed_data

# 3. Run automated unit tests to verify conflict & filter logic
python manage.py test timetable

# 4. Start the local development server
python manage.py runserver"""
    )

    add_callout(
        "BEFORE THE PANEL ARRIVES",
        "Test your live Vercel URL and your local <b>runserver</b> command 15 minutes before the defense. "
        "Note one occupied Monday 8:00–10:00 AM venue in your edition so you can deliberately trigger the conflict alert smoothly without guessing.",
        warn=True,
    )

    add_h2("8.3 Demo recovery plan")
    for rec in [
        "• If Wi-Fi drops at the venue, switch immediately to your local server at <b>http://127.0.0.1:8000/</b>—every edition works offline.",
        "• Keep a second browser tab open on the main timetable page.",
        "• If you accidentally delete a sample entry during practice, run <b>python manage.py seed_data</b> locally to restore missing sample classes.",
    ]:
        add_bullet(rec)

    # =========================================================================
    # SECTION 9: THE 14 PROJECT EDITIONS
    # =========================================================================
    add_h1("9. THE 14 TIMETABLE EDITIONS (MAIN + PERSONS 1 TO 13)")
    add_body(
        "This workspace contains the original <b>boysle</b> project plus 13 standalone editions (<b>person1_timetable</b> through <b>person13_timetable</b>). "
        "All 14 editions share the same backend architecture and venue conflict rules while demonstrating 14 distinct institutions, datasets, admin accounts, and mobile-responsive layouts."
    )

    add_styled_table(
        ["FOLDER", "INSTITUTION", "LIVE VERCEL URL", "ADMIN LOGIN", "DISTINCT UI LAYOUT & THEME"],
        [
            ["boysle (root)", "Boysle Timetable", "boysle.vercel.app", "admin / admin123", "Classic Blue — Minimal responsive table"],
            ["person1_timetable", "Beacon College", "person1timetable.vercel.app", "admin1 / password123", "Emerald — Bordered responsive table"],
            ["person2_timetable", "Apex Engineering", "person2timetable.vercel.app", "admin2 / password123", "Crimson — Left-accented list rows"],
            ["person3_timetable", "Horizon Business", "person3timetable.vercel.app", "admin3 / password123", "Indigo — Compact card rows"],
            ["person4_timetable", "Nova Health", "person4timetable.vercel.app", "admin4 / password123", "Teal — Weekday filter tabs (All | Mon..Fri)"],
            ["person5_timetable", "Crestview Law", "person5timetable.vercel.app", "admin5 / password123", "Warm Amber — 2-column day grid"],
            ["person6_timetable", "Summit Arch.", "person6timetable.vercel.app", "admin6 / password123", "Charcoal & Terracotta — Sidebar + Vertical timeline"],
            ["person7_timetable", "Sterling Sciences", "person7timetable.vercel.app", "admin7 / password123", "Ocean Blue — 5-col Mon–Fri Kanban board"],
            ["person8_timetable", "Greenfield Agric", "person8timetable.vercel.app", "admin8 / password123", "Olive Green — Collapsible &lt;details&gt; accordions"],
            ["person9_timetable", "Meridian Edu.", "person9timetable.vercel.app", "admin9 / password123", "Deep Plum — Centered magazine column"],
            ["person10_timetable", "Pacific Maritime", "person10timetable.vercel.app", "admin10 / password123", "Deep Navy — Zebra-striped ledger"],
            ["person11_timetable", "Rosewood Arts", "person11timetable.vercel.app", "admin11 / password123", "Warm Rose — 3-column class tile grid"],
            ["person12_timetable", "Vanguard AI", "person12timetable.vercel.app", "admin12 / password123", "Slate & Emerald — Monospace dev sheet"],
            ["person13_timetable", "Veridian Health", "person13timetable.vercel.app", "admin13 / password123", "Sage Green — Jump pills + 2-line rows"],
        ],
        [1.22, 1.02, 1.72, 1.18, 1.77],
        font_size=7.6,
    )

    add_callout(
        "MAIN ENGINEERING POINT",
        "Because Django separates presentation (templates & CSS) from data and validation logic (models & views), "
        "all 14 editions maintain identical conflict-prevention guarantees while delivering completely different user interfaces."
    )

    # =========================================================================
    # SECTION 10: SECURITY, DATA INTEGRITY AND PERFORMANCE
    # =========================================================================
    add_h1("10. SECURITY, DATA INTEGRITY AND PERFORMANCE")
    add_h2("10.1 Security controls implemented")
    add_styled_table(
        ["CONTROL AREA", "IMPLEMENTATION", "PLAIN-ENGLISH EXPLANATION"],
        [
            ["Authentication", "<b>@login_required(login_url='timetable:login')</b>", "Students can view/filter freely, but Add, Edit, and Delete routes redirect unauthenticated users to login."],
            ["CSRF protection", "<b>CsrfViewMiddleware</b> + <b>{% csrf_token %}</b>", "Blocks malicious external websites from submitting forged Add/Edit/Delete requests using an admin's session."],
            ["Safe HTTP methods", "GET for reads/filters; POST for mutations", "Filtering uses safe GET links; deleting requires an explicit POST form submission (never a plain GET link)."],
            ["SQL injection defense", "Django ORM parameterised queries", "User search/filter inputs are passed as parameters rather than concatenated into raw SQL strings."],
            ["XSS protection", "Django template auto-escaping", "Course titles or codes containing HTML characters are rendered safely as text, not executed as scripts."],
            ["Clickjacking protection", "<b>XFrameOptionsMiddleware</b>", "Prevents the timetable or admin forms from being embedded inside a deceptive external iframe."],
        ],
        [1.45, 2.40, 3.06],
    )

    add_h2("10.2 Data integrity and query optimisation")
    add_bullet("• <b>Model-level validation everywhere:</b> Calling <b>self.full_clean()</b> inside <b>TimetableEntry.save()</b> guarantees no corrupted or conflicting schedule can enter the database.")
    add_bullet("• <b>Avoiding N+1 queries:</b> In <b>timetable_list()</b>, <b>TimetableEntry.objects.select_related('department', 'venue')</b> executes a SQL JOIN so reading <code>entry.department.name</code> and <code>entry.venue.name</code> in the template requires one database query instead of dozens.")

    add_h2("10.3 Configuration honesty for defense")
    add_body(
        "In the current demonstration configuration (<b>settings.py</b>), <b>DEBUG = True</b>, <b>ALLOWED_HOSTS = ['*']</b>, and a static <b>SECRET_KEY</b> are set "
        "for smooth local/Vercel demonstration. If asked about production hardening, state honestly that before real institutional deployment, "
        "you would set <b>DEBUG = False</b>, load <b>SECRET_KEY</b> from environment variables, restrict <b>ALLOWED_HOSTS</b>, and enable HTTPS cookies."
    )

    # =========================================================================
    # SECTION 11: TESTING, LOCAL SETUP AND DEPLOYMENT
    # =========================================================================
    add_h1("11. TESTING, LOCAL SETUP AND VERCEL DEPLOYMENT")
    add_h2("11.1 Automated tests")
    add_body(
        "Django's test runner creates an isolated temporary database so tests never alter your real data. "
        "In the main <b>boysle/timetable/tests.py</b> suite, 17 automated test methods verify every core rule:"
    )
    add_styled_table(
        ["TEST GROUP (boysle/timetable/tests.py)", "WHAT IT VERIFIES"],
        [
            ["Exact & partial overlap tests (4 tests)", "Blocks exact same time/venue, starting inside an existing slot, ending inside an existing slot, and engulfing an existing slot."],
            ["Allowed non-conflict tests (3 tests)", "Allows back-to-back adjacent slots (11:00 right after 9:00–11:00), same time in a different venue, and same venue on a different day."],
            ["Time order & self-update tests (2 tests)", "Rejects <b>start_time &gt;= end_time</b> and verifies editing an existing class does not conflict with itself."],
            ["View & filter tests (5 tests)", "Verifies <b>/</b> returns HTTP 200 and tests filtering by Department alone, Level alone, and Department + Level combined."],
            ["Admin CRUD tests (3 tests)", "Logs in as superuser and verifies adding, editing, and deleting entries via the web views."],
        ],
        [2.55, 4.36],
    )
    add_body("Each standalone edition (<b>person1_timetable</b> through <b>person13_timetable</b>) also includes its own <b>tests.py</b> verifying conflict rejection, filtering, and HTTP 200 rendering.")

    add_h2("11.2 Vercel deployment architecture")
    add_body(
        "Each folder contains <b>vercel.json</b> routing all traffic to <b>wsgi.py</b> (which exports <code>app = application</code>), "
        "<b>requirements.txt</b> (<code>Django</code> and <code>whitenoise</code>), and pre-collected <b>staticfiles/</b>. "
        "When <b>VERCEL</b> is detected in environment variables, <b>settings.py</b> copies the bundled <b>db.sqlite3</b> into <b>/tmp/db.sqlite3</b> so serverless functions can write login sessions and demo edits."
    )

    add_callout(
        "IMPORTANT DEPLOYMENT LIMITATION — DO NOT OVERLOOK",
        "Serverless <b>/tmp/db.sqlite3</b> storage on Vercel is <b>ephemeral</b> (temporary). Any new classes added online may reset when the serverless container recycles or redeploys. "
        "Present the Vercel deployment as a live interactive demo, and explain that real multi-semester university deployment should use a managed PostgreSQL database (such as Neon or Supabase).",
        warn=True,
    )

    add_h2("11.3 Future improvements")
    for imp in [
        "• <b>Lecturer clash prevention:</b> Add a <b>Lecturer</b> model and validate that one lecturer cannot be assigned two venues simultaneously.",
        "• <b>Student course registration / personalization:</b> Let students log in and save only their registered courses.",
        "• <b>Export options:</b> Generate printable PDF timetables and iCalendar (<code>.ics</code>) feeds for Google/Apple Calendar.",
        "• <b>Persistent cloud database & environment secrets:</b> Migrate from SQLite to managed PostgreSQL with <code>DEBUG = False</code>.",
    ]:
        add_bullet(imp)

    # =========================================================================
    # SECTION 12: PRESENTATION SCRIPT AND TRANSITIONS
    # =========================================================================
    add_h1("12. PRESENTATION SCRIPT AND TRANSITION PHRASES")
    add_h2("12.1 Suggested opening (about 60–90 seconds)")
    add_callout(
        "OPENING SCRIPT",
        "\"Good morning, respected members of the panel. My project is a <b>Class Timetable Web Application</b> built with Python and Django. "
        "It solves the everyday problems of static paper and spreadsheet timetables—specifically double-booked lecture halls, cluttered multi-department schedules, and poor readability on mobile phones.<br/><br/>"
        "The application gives students a clean, mobile-responsive Monday-to-Friday timetable showing each class's course code, course title, lecture venue, day, and time, with instant filtering by department or academic level. "
        "For administrators, it provides secure login access to add, edit, and delete entries through simple web forms or Django's built-in Admin dashboard—backed by an automated conflict-prevention engine that blocks overlapping venue bookings. "
        "I will briefly explain the architecture and database, then demonstrate the system live.\""
    )

    add_h2("12.2 Explaining architecture & database")
    add_callout(
        "SUGGESTED ARCHITECTURE & DATABASE EXPLANATION",
        "\"The application follows Django's Model–View–Template (MVT) pattern. In <b>models.py</b>, we normalize data into three connected tables: "
        "<b>Department</b>, <b>Venue</b>, and <b>TimetableEntry</b>. Using ForeignKeys prevents spelling mismatches in venue names. "
        "Inside <b>TimetableEntry.clean()</b>, we run a strict time-interval overlap query whenever an entry is saved—blocking any two classes from sharing a venue at overlapping times on the same day.\""
    )

    add_h2("12.3 Suggested closing")
    add_callout(
        "CLOSING SCRIPT",
        "\"In conclusion, this project delivers all five requirements of Question 1 in a clean, mobile-responsive Django application. "
        "Its key strengths are separation of concerns, strict model-level venue conflict prevention, automated unit test verification, and zero-bloat accessibility on mobile phones. "
        "Its current limitations—single-admin authentication, venue-only clash checking, and ephemeral <code>/tmp</code> SQLite on serverless demos—are clear candidates for Version 2 using managed PostgreSQL and lecturer clash rules. Thank you.\""
    )

    add_h2("12.4 Useful transition phrases")
    add_styled_table(
        ["WHEN MOVING TO...", "YOU CAN SAY..."],
        [
            ["Problem to solution", "\"To eliminate those venue clashes and cluttered sheets, we built a centralized Django portal.\""],
            ["Architecture to database", "\"Now that we have seen how requests flow through MVT, let us look at the three database tables.\""],
            ["Database to demonstration", "\"With the overlap rule in place, I will now show how the application handles both valid and conflicting bookings live.\""],
            ["Demo to limitations", "\"Testing confirms the core rules work; I will also note the current scope boundaries and next improvements.\""],
        ],
        [1.95, 4.96],
    )

    # =========================================================================
    # SECTION 13: EXAMINER QUESTION BANK (30 QUESTIONS)
    # =========================================================================
    add_h1("13. EXAMINER QUESTION BANK (30 QUESTIONS & ANSWERS)")
    add_body("Understand the reasoning behind each answer and point directly to the file or live screen during your defense.")

    qbank = [
        ("Q1. Why did you choose Django instead of Ruby on Rails or plain PHP?",
         "Django is 'batteries-included' in Python: it gives us an ORM, schema migrations, built-in authentication, CSRF/XSS/SQLi protections, an Admin console, and a test runner with minimal boilerplate."),
        ("Q2. How does your application prevent two classes from using the same venue at the same time?",
         "In <b>timetable/models.py</b> inside <b>TimetableEntry.clean()</b>, we filter for entries with the same <b>venue</b> and <b>day</b> where <code>start_time__lt=self.end_time</code> and <code>end_time__gt=self.start_time</code>. If any match exists, it raises a <b>ValidationError</b> and cancels the save."),
        ("Q3. What happens if Class A ends at 10:00 AM and Class B starts at 10:00 AM in the same venue?",
         "It is allowed! Because our query uses strict less-than (<code>__lt</code>) and strict greater-than (<code>__gt</code>), <code>10:00 &gt; 10:00</code> is False, so back-to-back lectures never trigger a false conflict."),
        ("Q4. When an admin edits an existing class, why doesn't it clash with itself?",
         "Before checking <code>conflicts.exists()</code>, we run <code>if self.pk: conflicts = conflicts.exclude(pk=self.pk)</code> so an existing record never checks against its own database row."),
        ("Q5. What if someone types an End Time earlier than Start Time (e.g. 2:00 PM to 1:00 PM)?",
         "The very first check in <b>clean()</b> tests <code>if self.start_time &gt;= self.end_time:</code> and raises a <b>ValidationError</b> on the <code>end_time</code> field."),
        ("Q6. Why did you override save() to call self.full_clean()?",
         "Django's <code>Model.save()</code> skips <code>clean()</code> when called directly from code or scripts. Calling <code>self.full_clean()</code> inside <b>save()</b> guarantees conflict validation runs everywhere—web forms, Django Admin, and ORM calls."),
        ("Q7. Why use separate Department and Venue tables instead of plain text inputs?",
         "Plain text allows inconsistent spellings like 'LT 1' vs 'LT1', which would break both filtering and venue clash checks. ForeignKeys enforce consistent dropdown choices across all classes."),
        ("Q8. What happens if a Department or Venue is deleted?",
         "Both ForeignKeys use <code>on_delete=models.CASCADE</code>, so dependent timetable entries are removed cleanly with no broken references."),
        ("Q9. Explain Django MVT using your timetable feature.",
         "Models (<code>models.py</code>) define Department/Venue/TimetableEntry and conflict rules; Views (<code>views.py</code>) filter entries and handle Add/Edit/Delete; Templates (<code>*.html</code>) render the Monday–Friday UI."),
        ("Q10. Who acts as the Controller in Django?",
         "Django's URL dispatcher (<code>urls.py</code>) plus the framework handle controller-style routing, matching URLs to the right Python View function."),
        ("Q11. How does filtering by department and level work?",
         "The filter form submits a <b>GET</b> request (e.g. <code>/?department=1&amp;level=200</code>). In <code>timetable_list()</code>, we read <code>request.GET.get()</code> values and chain <code>.filter()</code> calls on the QuerySet."),
        ("Q12. Why does filtering use GET while Add/Edit/Delete use POST?",
         "GET is for safe read-only queries and keeps filters bookmarkable in the URL. POST modifies database state and is protected by Django's CSRF token."),
        ("Q13. How do you ensure Monday appears before Tuesday and Friday instead of alphabetical order?",
         "Alphabetically, 'Friday' comes before 'Monday'. So <code>timetable_list()</code> sorts entries using <code>WEEKDAYS.index(e.day)</code> and <code>e.start_time</code>, then groups them into <code>timetable_by_day</code>."),
        ("Q14. How do you stop ordinary students from adding, editing, or deleting classes?",
         "<code>entry_create</code>, <code>entry_edit</code>, and <code>entry_delete</code> are protected by <code>@login_required(login_url='timetable:login')</code>, and Edit/Delete buttons in HTML are wrapped inside <code>{% if user.is_authenticated %}</code>."),
        ("Q15. Why does Delete show a confirmation page instead of deleting on a single link click?",
         "Deleting via a GET link is unsafe (browser pre-fetchers or accidental clicks could erase records). Using a dedicated confirmation template with a POST form and <code>{% csrf_token %}</code> ensures intentional, protected deletion."),
        ("Q16. What is {% csrf_token %}?",
         "A Cross-Site Request Forgery token embedded in every POST form and checked by <code>CsrfViewMiddleware</code> to stop external sites from forging actions on a logged-in admin's behalf."),
        ("Q17. How does Django protect against SQL injection and XSS?",
         "Django's ORM uses parameterised queries (blocking SQL injection), and Django templates auto-escape rendered variables (blocking HTML/script XSS injection)."),
        ("Q18. What is the N+1 query problem and how did you avoid it?",
         "Looping over 20 classes and looking up <code>entry.department.name</code> and <code>entry.venue.name</code> separately would trigger 40 extra queries. Calling <code>.select_related('department', 'venue')</code> fetches everything in a single SQL JOIN."),
        ("Q19. How is the app mobile responsive without Bootstrap or React?",
         "Each project uses clean viewport meta tags and pure CSS Flexbox/Grid with <code>@media</code> breakpoints (such as <code>max-width: 680px</code>) that stack filters and transform desktop tables into readable mobile cards."),
        ("Q20. Why not use React or a separate REST API?",
         "Server-rendered Django templates deliver full HTML directly for simple forms and weekly schedules without adding API token complexity, npm build steps, or heavy client bundles."),
        ("Q21. What is a Django Migration?",
         "A version-controlled Python file (<code>migrations/0001_initial.py</code>) generated by <code>makemigrations</code> and applied by <code>migrate</code> to build SQLite tables from our Python models."),
        ("Q22. What is the purpose of seed_data.py?",
         "It is a custom Django management command (<code>python manage.py seed_data</code>) that idempotently creates the default admin account, departments, venues, and sample Mon–Fri classes for testing and demos."),
        ("Q23. Can an admin add a brand-new Venue or Department without editing code?",
         "Yes—log into <code>/admin/</code>, create a new Venue or Department record, and it immediately appears in the web form dropdowns and filter bar."),
        ("Q24. How did you verify the conflict prevention logic works?",
         "With automated <code>TestCase</code> unit tests in <code>timetable/tests.py</code> (17 tests in the main project) executed via <code>python manage.py test timetable</code>."),
        ("Q25. Why are there multiple editions (person1 through person13) in the workspace?",
         "They demonstrate separation of concerns: the same reliable Django models, conflict rules, and test patterns powering 14 distinct institutions, datasets, and responsive UI layouts."),
        ("Q26. What is the role of WhiteNoise?",
         "WhiteNoise serves collected static assets (especially Django Admin's CSS and JavaScript) directly from the Python WSGI process on Vercel without needing an external web server like Nginx."),
        ("Q27. What does wsgi.py do?",
         "WSGI (Web Server Gateway Interface) is the Python standard connecting web servers (or Vercel's serverless runtime via <code>app = application</code>) to our Django project."),
        ("Q28. Is SQLite on Vercel suitable for permanent real-world university data?",
         "No—Vercel's serverless <code>/tmp/db.sqlite3</code> storage is ephemeral and resets on container recycles/redeploys. It works well for live demos, whereas production requires a persistent database like PostgreSQL."),
        ("Q29. What security settings would you change before launching for a real university?",
         "Set <code>DEBUG = False</code>, move <code>SECRET_KEY</code> into environment variables, lock <code>ALLOWED_HOSTS</code> to our real domain, and connect managed PostgreSQL."),
        ("Q30. What would you add in Version 2?",
         "Lecturer conflict detection across rooms, student course-registration personalization, PDF/iCalendar timetable export, and automated schedule-change notifications."),
    ]
    for q, a in qbank:
        pq = doc.add_paragraph()
        pq.paragraph_format.space_before = Pt(6)
        pq.paragraph_format.space_after = Pt(2)
        pq.paragraph_format.keep_with_next = True
        rq = pq.add_run(q)
        rq.bold = True
        rq.font.size = Pt(9.5)
        rq.font.color.rgb = NAVY

        pa = doc.add_paragraph()
        pa.paragraph_format.left_indent = Inches(0.16)
        pa.paragraph_format.space_before = Pt(0)
        pa.paragraph_format.space_after = Pt(4)
        pa.paragraph_format.line_spacing = 1.15
        add_rich_runs(pa, f"<b>Suggested answer:</b> {a}", base_size=9, base_color=SLATE)

    # =========================================================================
    # SECTION 14: FINAL PREPARATION AND DEMONSTRATION CHECKLIST
    # =========================================================================
    add_h1("14. FINAL PREPARATION AND DEMONSTRATION CHECKLIST")
    add_body("Complete this checklist before entering the defense room. You are ready when you can demonstrate every item and explain it in your own words.")

    check_sections = [
        ("Project understanding", [
            "I can explain the double-booking and schedule-clutter problem in plain English.",
            "I can map features (a)–(e) of Exercise Question 1 directly to our app screens.",
            "I know why Django, SQLite, pure responsive CSS, and deterministic overlap math were chosen.",
        ]),
        ("Architecture and code", [
            "I know the job of manage.py, settings.py, urls.py, wsgi.py, models.py, forms.py, views.py, admin.py, and tests.py.",
            "I can trace one GET filter request and one POST save request through Django MVT.",
            "I can explain the 3 tables (Department, Venue, TimetableEntry) and why ForeignKeys prevent typos.",
            "I can write or point to the clean() overlap formula, explain strict &lt;/&gt;, and explain exclude(pk=self.pk).",
        ]),
        ("Live demonstration", [
            "I have verified my live Vercel URL AND tested local runserver offline as backup.",
            "I know my exact admin username and password for my project edition.",
            "I can filter by Department &amp; Level, log in, trigger a live Venue Conflict alert, and save an adjacent slot.",
            "I can open /admin/ and show how Departments and Venues are managed.",
        ]),
        ("Quality and limitations", [
            "I can run python manage.py test timetable and explain what the automated tests check.",
            "I can state honestly that current limitations include venue-only clashes, dev DEBUG=True settings, and ephemeral /tmp SQLite on Vercel.",
        ]),
    ]
    for sec_title, items in check_sections:
        add_h2(sec_title)
        for it in items:
            add_bullet(f"<code>[ ]</code>  {it}")

    add_callout(
        "A USEFUL ANSWER STRUCTURE",
        "1. Give the <b>direct answer</b> first (Yes / No / In models.py).  2. Explain the <b>reason</b> briefly.  3. Connect it to a <b>real example or file</b> in your project."
    )

    # =========================================================================
    # SECTION 15: QUICK REVISION SHEET AND GLOSSARY
    # =========================================================================
    add_h1("15. QUICK REVISION SHEET AND GLOSSARY")
    add_h2("15.1 Facts to remember")
    add_styled_table(
        ["TOPIC", "QUICK REFERENCE"],
        [
            ["Framework & Language", "Django (Python)"],
            ["Database", "SQLite 3 (<b>db.sqlite3</b> locally; <b>/tmp/db.sqlite3</b> on Vercel)"],
            ["Architecture", "Model–View–Template (MVT)"],
            ["Database models", "<b>Department</b>, <b>Venue</b>, <b>TimetableEntry</b>"],
            ["Schedule span & levels", "Monday–Friday; Levels 100, 200, 300, 400, 500"],
            ["Conflict condition", "Same <b>venue</b> &amp; <b>day</b>, and <b>existing.start &lt; new.end</b> AND <b>existing.end &gt; new.start</b>"],
            ["Self-edit safeguard", "<b>conflicts.exclude(pk=self.pk)</b> inside <b>clean()</b>; <b>full_clean()</b> called in <b>save()</b>"],
            ["Access control", "Public read/filter; <b>@login_required</b> + CSRF on Add/Edit/Delete; <b>/admin/</b> for superusers"],
            ["Templates", "5 HTML templates inheriting from <b>base.html</b> with mobile-responsive CSS"],
            ["Total project editions", "14 standalone editions: Main <b>boysle</b> + <b>person1_timetable</b> to <b>person13_timetable</b>"],
        ],
        [1.95, 4.96],
    )

    add_h2("15.2 Glossary")
    add_styled_table(
        ["TERM", "PLAIN MEANING"],
        [
            ["MVT", "Model–View–Template: Django's separation of data rules, request handling, and HTML presentation."],
            ["ORM", "Object-Relational Mapper: lets Python code read/write database tables as objects instead of raw SQL."],
            ["ForeignKey", "A link connecting each TimetableEntry row to a specific Department and Venue row."],
            ["Migration", "A versioned file that creates or updates database tables to match models.py."],
            ["ValidationError", "An error raised by clean() that stops saving invalid/conflicting data and displays a message."],
            ["Strict Inequality", "Using &lt; and &gt; (not &le; or &ge;) so back-to-back classes like 9–11 and 11–13 do not clash."],
            ["select_related()", "ORM method that joins ForeignKey tables in one SQL query to prevent slow N+1 queries."],
            ["CSRF", "Cross-Site Request Forgery: blocked by Django's {% csrf_token %} on all POST forms."],
            ["XSS", "Cross-Site Scripting: blocked by Django templates automatically escaping HTML characters."],
            ["WSGI", "Web Server Gateway Interface: standard bridge connecting Python/Django to web servers and Vercel."],
            ["WhiteNoise", "Package serving collected static CSS/JS files directly from Django without a separate file server."],
            ["Ephemeral storage", "Temporary /tmp disk on serverless hosts like Vercel that resets on container restarts."],
        ],
        [1.55, 5.36],
    )

    add_callout(
        "FINAL NOTE",
        "A strong defense is not about reciting long definitions. It is about showing that you understand the scheduling conflict problem, "
        "can trace how data moves from the browser through Django's clean() check to SQLite, can demonstrate the working app smoothly, "
        "and can speak honestly about current scope and future improvements."
    )

    doc.save(OUT_PATH)
    print(f"Successfully built DOCX handbook at: {OUT_PATH}")


if __name__ == "__main__":
    build_docx()
