import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, HRFlowable
from reportlab.pdfgen import canvas

OUT_PATH = r"c:\Users\HP\boysle\person6_timetable\Defense_Guide_Person6.pdf"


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
            self.drawString(54, 800, "SUMMIT ARCHITECTURE & DESIGN — TIMETABLE DEFENSE MANUAL")
            self.setStrokeColor(colors.HexColor("#cbd5e1"))
            self.setLineWidth(0.5)
            self.line(54, 793, 541, 793)
        self.setStrokeColor(colors.HexColor("#cbd5e1"))
        self.setLineWidth(0.5)
        self.line(54, 45, 541, 45)
        self.drawString(54, 32, "Person 6 Defense Guide • Built with Django")
        self.drawRightString(541, 32, f"Page {self._pageNumber} of {page_count}")
        self.restoreState()


def build_pdf():
    doc = SimpleDocTemplate(OUT_PATH, pagesize=A4, leftMargin=54, rightMargin=54, topMargin=54, bottomMargin=54)
    styles = getSampleStyleSheet()
    primary = colors.HexColor("#c2410c")
    dark = colors.HexColor("#1f2937")
    muted = colors.HexColor("#4b5563")

    s_title = ParagraphStyle('T', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=20, leading=24, textColor=primary, spaceAfter=6)
    s_sub = ParagraphStyle('Sub', parent=styles['Normal'], fontName='Helvetica', fontSize=10.5, leading=14.5, textColor=muted, spaceAfter=12)
    s_h1 = ParagraphStyle('H1', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=13, leading=17, textColor=primary, spaceBefore=12, spaceAfter=5, keepWithNext=True)
    s_body = ParagraphStyle('B', parent=styles['Normal'], fontName='Helvetica', fontSize=9, leading=13, textColor=dark, spaceAfter=5)
    s_quote = ParagraphStyle('Q', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=8.8, leading=12.8, textColor=colors.HexColor("#9a3412"), spaceAfter=4)

    th = lambda txt: Paragraph(f"<b>{txt}</b>", ParagraphStyle('TH', fontName='Helvetica-Bold', fontSize=8, textColor=colors.white))
    td = lambda txt: Paragraph(txt, ParagraphStyle('TD', fontName='Helvetica', fontSize=8, leading=11.5, textColor=dark))
    tdb = lambda txt: Paragraph(f"<b>{txt}</b>", ParagraphStyle('TDB', fontName='Helvetica-Bold', fontSize=8, leading=11.5, textColor=primary))

    story = []
    story.append(Paragraph("<b>DEFENSE MANUAL • SUMMIT ARCHITECTURE & DESIGN (PERSON 6)</b>", ParagraphStyle('H', fontName='Helvetica-Bold', fontSize=9.5, textColor=primary)))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceBefore=4, spaceAfter=10))
    story.append(Paragraph("Summit School of Architecture — Timetable Portal", s_title))
    story.append(Paragraph("Clean Editorial Sidebar + Vertical Timeline Django application with automated venue conflict prevention and mobile-first responsiveness.", s_sub))

    story.append(Paragraph("1. Opening Pitch", s_h1))
    box = Table([[Paragraph(
        "<i>\"Good day, panel. Today I present the <b>Summit School of Architecture & Environmental Design Timetable Web Application</b> built with Django. "
        "It uses an editorial sidebar and vertical timeline layout so students in Architecture, Urban Planning, Estate Management, and Quantity Surveying can "
        "view their Monday-to-Friday classes at a glance on desktop or mobile, and filter instantly by department or level. Administrators sign in with "
        "<b>admin6</b> to add, edit, or delete classes, while our backend automatically blocks any overlapping venue bookings in studios or lecture halls.\"</i>", s_quote
    )]], colWidths=[487])
    box.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#fff7ed")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#fed7aa")),
        ('TOPPADDING', (0,0), (-1,-1), 8), ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 10), ('RIGHTPADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(box)

    story.append(Paragraph("2. Live Demonstration Steps", s_h1))
    story.append(Paragraph(
        "<b>Step 1:</b> Open the portal and highlight the dark sidebar filter panel paired with the Monday-Friday vertical timeline.<br/>"
        "<b>Step 2:</b> In the sidebar, filter by <b>Architecture</b> and <b>200 Level</b>, click <b>Apply Filter</b>, then click <b>Reset Filter</b>.<br/>"
        "<b>Step 3:</b> Click <b>Admin Login</b> and enter <b>admin6</b> / <b>password123</b>.<br/>"
        "<b>Step 4 (Conflict Proof):</b> Click <b>+ Add Class</b>, choose <b>Monday</b>, <b>Design Studio A</b>, and time <b>08:30 AM to 09:30 AM</b> (clashes with ARC 101 8:00-10:00 AM). Show the red Scheduling Conflict error!<br/>"
        "<b>Step 5:</b> Open <b>/admin/</b> to demonstrate Summit's built-in Django Admin console.",
        s_body
    ))

    story.append(Paragraph("3. Quick Reference Cheat Sheet", s_h1))
    t = Table([
        [th("Item"), th("Value"), th("Notes")],
        [tdb("Project Folder"), td("<code>person6_timetable</code>"), td("Self-contained Django project (summit_system).")],
        [tdb("Admin Credentials"), td("User: <b>admin6</b> | Pass: <b>password123</b>"), td("Pre-configured superuser account.")],
        [tdb("Local Run"), td("<code>python manage.py runserver</code>"), td("Run inside person6_timetable (http://127.0.0.1:8000/).")],
        [tdb("Run Tests"), td("<code>python manage.py test timetable</code>"), td("Verifies venue clashes, adjacent times, filters, CRUD.")],
        [tdb("GitHub / Vercel"), td("Root Directory: <code>person6_timetable</code>"), td("Import from Oper567/boysle-timetables on Vercel.")],
    ], [115, 195, 177])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#fafaf9")]),
        ('TOPPADDING', (0,0), (-1,-1), 5), ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 6), ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Generated Person 6 PDF at: {OUT_PATH}")


if __name__ == "__main__":
    build_pdf()
