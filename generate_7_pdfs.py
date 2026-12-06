import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, HRFlowable
from reportlab.pdfgen import canvas
from create_7_more_projects import SEVEN_PROJECTS, BASE_DIR


class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_header_footer(num_pages)
            super().showPage()
        super().save()

    def draw_header_footer(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#64748b"))
        if self._pageNumber > 1:
            self.drawString(54, 800, getattr(self, 'hdr', "TIMETABLE DEFENSE MANUAL"))
            self.setStrokeColor(colors.HexColor("#cbd5e1"))
            self.setLineWidth(0.5)
            self.line(54, 793, 541, 793)
        self.setStrokeColor(colors.HexColor("#cbd5e1"))
        self.setLineWidth(0.5)
        self.line(54, 45, 541, 45)
        self.drawString(54, 32, getattr(self, 'ftr', "Defense Guide • Built with Django"))
        self.drawRightString(541, 32, f"Page {self._pageNumber} of {page_count}")
        self.restoreState()


LAYOUT_DESC = {
    "kanban_board": "5-column Monday-Friday weekly board (stacks cleanly on mobile)",
    "accordion": "Collapsible native HTML accordion sections per weekday",
    "magazine": "Centered editorial magazine column layout with pill time badges",
    "striped_ledger": "High-density zebra-striped academic table (auto-stacks on phones)",
    "tile_grid": "3-column class tile card grid per weekday",
    "mono_dev": "Minimalist monochrome developer sheet with monospace times & codes",
    "jump_rows": "Quick weekday anchor jump pills paired with two-line class rows",
}


def build_pdf(cfg):
    num = cfg["num"]
    out_path = os.path.join(BASE_DIR, cfg["folder"], f"Defense_Guide_Person{num}.pdf")
    url = f"https://person{num}timetable.vercel.app"
    depts_str = ", ".join(d[0] for d in cfg["departments"])
    first_entry = cfg["entries"][0]
    clash_venue = first_entry[4]
    clash_code = first_entry[0]
    demo_dept = cfg["departments"][0][0]

    doc = SimpleDocTemplate(out_path, pagesize=A4, leftMargin=54, rightMargin=54, topMargin=54, bottomMargin=54)
    styles = getSampleStyleSheet()
    primary = colors.HexColor(cfg["accent"])
    dark = colors.HexColor("#1e293b")
    muted = colors.HexColor("#475569")

    s_title = ParagraphStyle('T', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=20, leading=24, textColor=primary, spaceAfter=6)
    s_sub = ParagraphStyle('Sub', parent=styles['Normal'], fontName='Helvetica', fontSize=10.5, leading=14.5, textColor=muted, spaceAfter=12)
    s_h1 = ParagraphStyle('H1', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=13, leading=17, textColor=primary, spaceBefore=12, spaceAfter=5, keepWithNext=True)
    s_body = ParagraphStyle('B', parent=styles['Normal'], fontName='Helvetica', fontSize=9, leading=13, textColor=dark, spaceAfter=5)
    s_quote = ParagraphStyle('Q', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=8.8, leading=12.8, textColor=dark, spaceAfter=4)

    th = lambda txt: Paragraph(f"<b>{txt}</b>", ParagraphStyle('TH', fontName='Helvetica-Bold', fontSize=8, textColor=colors.white))
    td = lambda txt: Paragraph(txt, ParagraphStyle('TD', fontName='Helvetica', fontSize=8, leading=11.5, textColor=dark))
    tdb = lambda txt: Paragraph(f"<b>{txt}</b>", ParagraphStyle('TDB', fontName='Helvetica-Bold', fontSize=8, leading=11.5, textColor=primary))

    story = []
    story.append(Paragraph(f"<b>DEFENSE MANUAL • {cfg['brand'].upper()} (PERSON {num})</b>", ParagraphStyle('H', fontName='Helvetica-Bold', fontSize=9.5, textColor=primary)))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceBefore=4, spaceAfter=10))
    story.append(Paragraph(f"{cfg['brand']} — Timetable Portal", s_title))
    story.append(Paragraph(f"{cfg['tagline']} • {LAYOUT_DESC[cfg['layout']]}.", s_sub))

    story.append(Paragraph("1. Your 60-Second Opening Pitch", s_h1))
    box = Table([[Paragraph(
        f"<i>\"Good day, panel. Today I present the <b>{cfg['brand']} Class Timetable Web Application</b> built with Django. "
        f"It provides students across {depts_str} with a clean, mobile-responsive Monday-to-Friday class timetable showing each course's code, title, venue, day, and time. "
        f"Students can filter instantly by department or level, while administrators sign in with <b>{cfg['admin_user']}</b> to add, edit, or delete classes. "
        f"Most importantly, our backend runs an automatic venue conflict check that prevents any two classes from being booked in the same venue at overlapping times.\"</i>", s_quote
    )]], colWidths=[487])
    box.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor(cfg["accent_soft"])),
        ('BOX', (0,0), (-1,-1), 1, primary),
        ('TOPPADDING', (0,0), (-1,-1), 8), ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 10), ('RIGHTPADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(box)

    story.append(Paragraph("2. Step-by-Step Live Demonstration", s_h1))
    story.append(Paragraph(
        f"<b>Step 1:</b> Open <b>{url}</b> (or <code>http://127.0.0.1:8000/</code> locally) and show the Monday-Friday weekly schedule.<br/>"
        f"<b>Step 2:</b> Filter by <b>{demo_dept}</b> and <b>100 Level</b>, click <b>Filter</b>, then click <b>Reset</b>.<br/>"
        f"<b>Step 3:</b> Click <b>Admin Login</b> and enter <b>{cfg['admin_user']}</b> / <b>{cfg['admin_pass']}</b>.<br/>"
        f"<b>Step 4 (Conflict Proof):</b> Click <b>+ Add Class</b>, choose <b>Monday</b>, <b>{clash_venue}</b>, and time <b>08:30 AM to 09:30 AM</b> (overlaps {clash_code} 8:00-10:00 AM). Show the red Scheduling Conflict error!<br/>"
        f"<b>Step 5:</b> Open <b>{url}/admin/</b> to demonstrate the built-in Django Admin panel.",
        s_body
    ))

    story.append(Paragraph("3. Quick Reference Cheat Sheet", s_h1))
    t = Table([
        [th("Item"), th("Value"), th("Notes")],
        [tdb("Live Vercel URL"), td(f"<code>{url}</code>"), td("Public live deployment on Vercel.")],
        [tdb("Django Admin URL"), td(f"<code>{url}/admin/</code>"), td(f"{cfg['admin_header']}.")],
        [tdb("Admin Credentials"), td(f"User: <b>{cfg['admin_user']}</b> | Pass: <b>{cfg['admin_pass']}</b>"), td("Pre-configured superuser.")],
        [tdb("Project Folder"), td(f"<code>{cfg['folder']}</code>"), td(f"Self-contained project ({cfg['proj_name']}).")],
        [tdb("Local Run / Test"), td("<code>python manage.py runserver</code><br/><code>python manage.py test timetable</code>"), td("Run inside project folder.")],
    ], [115, 195, 177])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f8fafc")]),
        ('TOPPADDING', (0,0), (-1,-1), 5), ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 6), ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t)

    c_cls = NumberedCanvas
    c_cls.hdr = f"{cfg['brand'].upper()} — DEFENSE MANUAL"
    c_cls.ftr = f"Person {num} Defense Guide • Built with Django & Hosted on Vercel"
    doc.build(story, canvasmaker=c_cls)
    print(f"Generated PDF: {out_path}")


if __name__ == "__main__":
    for p in SEVEN_PROJECTS:
        build_pdf(p)
    print("ALL 7 DEFENSE PDFS GENERATED!")
