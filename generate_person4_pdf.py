import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

PDF_PATH = r"c:\Users\HP\boysle\person4_timetable\Defense_Guide_Person4.pdf"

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
            self.drawString(54, 800, "NOVA HEALTH SCIENCES — TIMETABLE DEFENSE MANUAL")
            self.setStrokeColor(colors.HexColor("#cbd5e1"))
            self.setLineWidth(0.5)
            self.line(54, 793, 541, 793)

        self.setStrokeColor(colors.HexColor("#cbd5e1"))
        self.setLineWidth(0.5)
        self.line(54, 45, 541, 45)
        self.drawString(54, 32, "Confidential Academic Defense Material • Built with Django & Hosted on Vercel")
        self.drawRightString(541, 32, f"Page {self._pageNumber} of {page_count}")
        self.restoreState()


def build_pdf():
    doc = SimpleDocTemplate(
        PDF_PATH,
        pagesize=A4,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()
    primary = colors.HexColor("#0891b2")       # Dark Cyan / Teal
    secondary = colors.HexColor("#0e7490")
    dark_txt = colors.HexColor("#1e293b")
    gray_txt = colors.HexColor("#475569")

    title_style = ParagraphStyle(
        'DocTitle', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=22, leading=26,
        textColor=primary, spaceAfter=6
    )

    subtitle_style = ParagraphStyle(
        'DocSubTitle', parent=styles['Normal'],
        fontName='Helvetica', fontSize=11, leading=15,
        textColor=gray_txt, spaceAfter=14
    )

    h1_style = ParagraphStyle(
        'SectionH1', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=13.5, leading=17.5,
        textColor=primary, spaceBefore=14, spaceAfter=6, keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'SectionH2', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=10, leading=14,
        textColor=secondary, spaceBefore=10, spaceAfter=4, keepWithNext=True
    )

    body_style = ParagraphStyle(
        'BodyDark', parent=styles['Normal'],
        fontName='Helvetica', fontSize=8.5, leading=12.5,
        textColor=dark_txt, spaceAfter=5
    )

    say_this_style = ParagraphStyle(
        'SayThis', parent=styles['Normal'],
        fontName='Helvetica-Oblique', fontSize=8.5, leading=12.5,
        textColor=colors.HexColor("#047857"), spaceAfter=4
    )

    qa_q_style = ParagraphStyle(
        'QAQ', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=9, leading=13,
        textColor=primary, spaceBefore=8, spaceAfter=2, keepWithNext=True
    )

    qa_a_style = ParagraphStyle(
        'QAA', parent=styles['Normal'],
        fontName='Helvetica', fontSize=8.5, leading=12,
        textColor=dark_txt, leftIndent=10, spaceAfter=5
    )

    story = []

    # Header Bar
    hdr_data = [
        [
            Paragraph("<b>DEFENSE MANUAL • NOVA HEALTH SCIENCES</b>", ParagraphStyle('H1', fontName='Helvetica-Bold', fontSize=10, textColor=primary)),
            Paragraph("<b>Assigned to: Person 4</b>", ParagraphStyle('H2', fontName='Helvetica-Bold', fontSize=9, textColor=secondary, alignment=2))
        ]
    ]
    t_hdr = Table(hdr_data, colWidths=[280, 207])
    t_hdr.setStyle(TableStyle([
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(t_hdr)
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceBefore=4, spaceAfter=12))

    story.append(Paragraph("Nova Health & Medical Sciences - Timetable Portal", title_style))
    story.append(Paragraph(
        "<b>Modern App-Style Layout & Presentation Guide:</b> Featuring an interactive Day Selector tabs interface, modern event card feed, and instant venue conflict prevention.",
        subtitle_style
    ))

    # 1. Opening Pitch
    story.append(Paragraph("1. Your 60-Second Opening Pitch", h1_style))
    pitch_text = (
        "<i>\"Good day, respected examiners. Today I present the <b>Nova Health Sciences Class Timetable Management Web Application</b>. "
        "Unlike traditional flat schedule tables, our portal features a modern, mobile-first design with interactive Day Selector tabs, "
        "allowing medical and healthcare students to switch between Monday through Friday seamlessly on smartphones or desktops. "
        "It provides instant filtering across four faculties—Medicine, Pharmacy, Nursing, and Medical Laboratory Science—and enforces a mathematical "
        "interval-overlap algorithm that strictly prevents lecture halls from being double-booked. It is currently deployed live on Vercel at "
        "<b>https://person4timetable.vercel.app</b>. I will now demonstrate the system live.\"</i>"
    )
    t_pitch = Table([[Paragraph(pitch_text, say_this_style)]], colWidths=[487])
    t_pitch.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#f0fdfa")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#99f6e4")),
        ('TOPPADDING', (0,0), (-1,-1), 9),
        ('BOTTOMPADDING', (0,0), (-1,-1), 9),
        ('LEFTPADDING', (0,0), (-1,-1), 11),
        ('RIGHTPADDING', (0,0), (-1,-1), 11),
    ]))
    story.append(t_pitch)
    story.append(Spacer(1, 10))

    # 2. Unique UI Features
    story.append(Paragraph("2. Distinct Layout & Mobile-First Features", h1_style))
    ui_rows = [
        [
            Paragraph("<b>Layout Feature</b>", ParagraphStyle('U0', fontName='Helvetica-Bold', fontSize=8, textColor=colors.white)),
            Paragraph("<b>How It Works in Nova Health Sciences</b>", ParagraphStyle('U1', fontName='Helvetica-Bold', fontSize=8, textColor=colors.white)),
            Paragraph("<b>Examiner Value</b>", ParagraphStyle('U2', fontName='Helvetica-Bold', fontSize=8, textColor=colors.white)),
        ],
        [
            Paragraph("<b>Interactive Day Switcher</b>", ParagraphStyle('UB', fontName='Helvetica-Bold', fontSize=7.5, textColor=primary)),
            Paragraph("Horizontal pill tabs (Mon, Tue, Wed, Thu, Fri) with lecture counters that act like a native mobile app.", ParagraphStyle('UN', fontSize=7.5, textColor=dark_txt)),
            Paragraph("Eliminates endless vertical scrolling; displays focused daily feeds.", ParagraphStyle('US', fontSize=7.5, textColor=dark_txt)),
        ],
        [
            Paragraph("<b>Timeline Event Cards</b>", ParagraphStyle('UB', fontName='Helvetica-Bold', fontSize=7.5, textColor=primary)),
            Paragraph("Cyan left-accented cards with time range badge, course code, venue tag, and department badge.", ParagraphStyle('UN', fontSize=7.5, textColor=dark_txt)),
            Paragraph("Highly legible on small smartphone screens and tablets.", ParagraphStyle('US', fontSize=7.5, textColor=dark_txt)),
        ],
        [
            Paragraph("<b>View Mode Switcher</b>", ParagraphStyle('UB', fontName='Helvetica-Bold', fontSize=7.5, textColor=primary)),
            Paragraph("One-click toggle between 'Daily Tab View' and 'Full Week Schedule View'.", ParagraphStyle('UN', fontSize=7.5, textColor=dark_txt)),
            Paragraph("Gives students full flexibility to plan a day or an entire week.", ParagraphStyle('US', fontSize=7.5, textColor=dark_txt)),
        ],
        [
            Paragraph("<b>Mobile Floating Button (FAB)</b>", ParagraphStyle('UB', fontName='Helvetica-Bold', fontSize=7.5, textColor=primary)),
            Paragraph("Floating cyan action button for quick lecture scheduling on mobile screens.", ParagraphStyle('UN', fontSize=7.5, textColor=dark_txt)),
            Paragraph("Demonstrates modern mobile UI/UX design patterns.", ParagraphStyle('US', fontSize=7.5, textColor=dark_txt)),
        ],
    ]
    t_ui = Table(ui_rows, colWidths=[120, 190, 177])
    t_ui.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f8fafc")]),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_ui)
    story.append(Spacer(1, 10))

    # 3. Live Demo Script
    story.append(Paragraph("3. Step-by-Step Live Demonstration Script", h1_style))
    steps = [
        ("Step 1: Open the Live URL",
         "Navigate to <b>https://person4timetable.vercel.app</b> (or <code>http://127.0.0.1:8000/</code> locally).",
         "\"Notice the modern dark-slate and electric-cyan aesthetic designed for high-contrast visibility on mobile screens and medical lab tablets.\""),
        ("Step 2: Demonstrate Day Tabs & View Switcher",
         "Tap on the 'Wednesday' tab, then click 'Full Week View'.",
         "\"Students can tap between weekdays or toggle to Full Week View to see Monday through Friday organized chronologically.\""),
        ("Step 3: Demonstrate Department & Level Filtering",
         "Select 'Pharmacy & Pharmacology' in Department filter and click 'Filter'.",
         "\"All non-pharmacy courses are filtered out immediately. An active filter ribbon displays applied criteria.\""),
        ("Step 4: Prove Conflict Prevention Live (The Showstopper)",
         "Log in with <b>admin4</b> / <b>password123</b>. Click 'Schedule Class'. Attempt to add a class on <b>Monday</b> in <b>Anatomy Amphitheatre</b> between <b>08:30 AM and 09:30 AM</b>.",
         "\"The system halts the save and displays a red scheduling conflict alert explaining that Anatomy Amphitheatre is already booked from 8:00 AM to 10:00 AM.\""),
    ]
    for stitle, saction, sspeech in steps:
        step_items = [
            Paragraph(f"<b>{stitle}</b>", h2_style),
            Paragraph(f"<b>What to click:</b> {saction}", body_style),
            Paragraph(f"<b>What to say:</b> <i>{sspeech}</i>", say_this_style),
            Spacer(1, 2)
        ]
        story.append(KeepTogether(step_items))

    story.append(Spacer(1, 8))

    # 4. Tough Questions
    story.append(Paragraph("4. Top Examiner Questions & Winning Answers", h1_style))
    top_qas = [
        ("Q1: How does the system detect venue scheduling conflicts?",
         "<b>Answer:</b> In our database model, the `clean()` method checks if any class in the same venue on the same day has overlapping hours: `(start_time < existing.end_time AND end_time > existing.start_time)`. If an overlap exists, Django raises a `ValidationError`."),
        ("Q2: What happens if Class A ends at 10:00 AM and Class B starts at 10:00 AM?",
         "<b>Answer:</b> That is permitted because back-to-back classes do not overlap. The check uses strict inequality (`<` and `>`), so adjacent time slots are completely safe."),
        ("Q3: How does your UI adapt to mobile phones?",
         "<b>Answer:</b> We built a mobile-first app shell: day switcher pills scroll horizontally, event cards display time and venue badges with large touch targets, forms use HTML5 time pickers, and a floating action button allows quick access on phones."),
        ("Q4: Where is the application hosted?",
         "<b>Answer:</b> It is deployed on Vercel's serverless platform at `https://person4timetable.vercel.app`, with WhiteNoise handling static assets and pre-seeded SQLite data automatically mounted in `/tmp`."),
    ]
    for q, a in top_qas:
        q_items = [
            Paragraph(q, qa_q_style),
            Paragraph(a, qa_a_style),
            Spacer(1, 2)
        ]
        story.append(KeepTogether(q_items))

    story.append(Spacer(1, 8))

    # 5. Quick Reference Cheat Sheet
    story.append(Paragraph("5. Presenter's Quick Reference Cheat Sheet", h1_style))
    cheat_rows = [
        [
            Paragraph("<b>Item</b>", ParagraphStyle('C0', fontName='Helvetica-Bold', fontSize=8, textColor=colors.white)),
            Paragraph("<b>Value</b>", ParagraphStyle('C1', fontName='Helvetica-Bold', fontSize=8, textColor=colors.white)),
            Paragraph("<b>Notes</b>", ParagraphStyle('C2', fontName='Helvetica-Bold', fontSize=8, textColor=colors.white)),
        ],
        [
            Paragraph("<b>Live Vercel URL</b>", ParagraphStyle('CB', fontName='Helvetica-Bold', fontSize=7.5, textColor=primary)),
            Paragraph("<code>https://person4timetable.vercel.app</code>", ParagraphStyle('CN', fontName='Courier', fontSize=7.5, textColor=primary)),
            Paragraph("Public live deployment on Vercel.", ParagraphStyle('CN2', fontSize=7.5, textColor=dark_txt)),
        ],
        [
            Paragraph("<b>Project Folder</b>", ParagraphStyle('CB', fontName='Helvetica-Bold', fontSize=7.5, textColor=primary)),
            Paragraph("<code>person4_timetable</code>", ParagraphStyle('CN', fontName='Courier', fontSize=7.5, textColor=dark_txt)),
            Paragraph("Self-contained project folder with its own database.", ParagraphStyle('CN2', fontSize=7.5, textColor=dark_txt)),
        ],
        [
            Paragraph("<b>Local Server</b>", ParagraphStyle('CB', fontName='Helvetica-Bold', fontSize=7.5, textColor=primary)),
            Paragraph("<code>python manage.py runserver</code>", ParagraphStyle('CN', fontName='Courier', fontSize=7.5, textColor=dark_txt)),
            Paragraph("Run inside this project folder to launch locally.", ParagraphStyle('CN2', fontSize=7.5, textColor=dark_txt)),
        ],
        [
            Paragraph("<b>Admin Credentials</b>", ParagraphStyle('CB', fontName='Helvetica-Bold', fontSize=7.5, textColor=primary)),
            Paragraph("User: <b>admin4</b><br/>Pass: <b>password123</b>", ParagraphStyle('CN', fontSize=7.5, textColor=dark_txt)),
            Paragraph("Pre-configured administrator credentials.", ParagraphStyle('CN2', fontSize=7.5, textColor=dark_txt)),
        ],
        [
            Paragraph("<b>Admin Panel URL</b>", ParagraphStyle('CB', fontName='Helvetica-Bold', fontSize=7.5, textColor=primary)),
            Paragraph("<code>https://person4timetable.vercel.app/admin/</code>", ParagraphStyle('CN', fontName='Courier', fontSize=7.5, textColor=dark_txt)),
            Paragraph("Advanced administrative control center.", ParagraphStyle('CN2', fontSize=7.5, textColor=dark_txt)),
        ],
    ]
    t_ch = Table(cheat_rows, colWidths=[110, 180, 197])
    t_ch.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f8fafc")]),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_ch)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Generated PDF for Person 4 at: {PDF_PATH}")


if __name__ == "__main__":
    build_pdf()
