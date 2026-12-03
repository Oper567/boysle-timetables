import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

BASE_DIR = r"c:\Users\HP\boysle"

PERSON_PDF_CONFIGS = [
    {
        "output_path": os.path.join(BASE_DIR, "person1_timetable", "Defense_Guide_Person1.pdf"),
        "person_label": "Person 1",
        "institution": "Beacon College",
        "folder": "person1_timetable",
        "vercel_url": "https://person1timetable.vercel.app",
        "admin_user": "admin1",
        "admin_pass": "password123",
        "primary_color": "#065f46",
        "secondary_color": "#0d9488",
        "demo_venue": "Science Complex LT 1",
        "demo_dept": "Computer Science",
        "demo_conflict_course": "CSC 105",
        "depts_text": "Computer Science, Software Engineering, Cybersecurity, Information Technology",
    },
    {
        "output_path": os.path.join(BASE_DIR, "person2_timetable", "Defense_Guide_Person2.pdf"),
        "person_label": "Person 2",
        "institution": "Apex Engineering Institute",
        "folder": "person2_timetable",
        "vercel_url": "https://person2timetable.vercel.app",
        "admin_user": "admin2",
        "admin_pass": "password123",
        "primary_color": "#7f1d1d",
        "secondary_color": "#b91c1c",
        "demo_venue": "Engineering Hall 1",
        "demo_dept": "Mechanical Engineering",
        "demo_conflict_course": "MEE 205",
        "depts_text": "Mechanical Engineering, Electrical & Electronics, Civil Engineering, Chemical Engineering",
    },
    {
        "output_path": os.path.join(BASE_DIR, "person3_timetable", "Defense_Guide_Person3.pdf"),
        "person_label": "Person 3",
        "institution": "Horizon Business & Social Sciences",
        "folder": "person3_timetable",
        "vercel_url": "https://person3timetable.vercel.app",
        "admin_user": "admin3",
        "admin_pass": "password123",
        "primary_color": "#312e81",
        "secondary_color": "#4338ca",
        "demo_venue": "Management Hall A",
        "demo_dept": "Accounting & Finance",
        "demo_conflict_course": "ACC 205",
        "depts_text": "Accounting & Finance, Business Administration, Economics, Mass Communication",
    },
]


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
            self.drawString(54, 800, getattr(self, 'custom_header', "TIMETABLE SYSTEM — NON-TECHNICAL DEFENSE MANUAL"))
            self.setStrokeColor(colors.HexColor("#cbd5e1"))
            self.setLineWidth(0.5)
            self.line(54, 793, 541, 793)

        self.setStrokeColor(colors.HexColor("#cbd5e1"))
        self.setLineWidth(0.5)
        self.line(54, 45, 541, 45)
        self.drawString(54, 32, "Confidential Academic Defense Material • Built with Django")
        self.drawRightString(541, 32, f"Page {self._pageNumber} of {page_count}")
        self.restoreState()


def build_defense_pdf(pcfg):
    doc = SimpleDocTemplate(
        pcfg["output_path"],
        pagesize=A4,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()
    primary = colors.HexColor(pcfg["primary_color"])
    secondary = colors.HexColor(pcfg["secondary_color"])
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
        fontName='Helvetica-Bold', fontSize=14, leading=18,
        textColor=primary, spaceBefore=14, spaceAfter=6, keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'SectionH2', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=10.5, leading=14,
        textColor=secondary, spaceBefore=10, spaceAfter=4, keepWithNext=True
    )

    body_style = ParagraphStyle(
        'BodyDark', parent=styles['Normal'],
        fontName='Helvetica', fontSize=9, leading=13,
        textColor=dark_txt, spaceAfter=5
    )

    say_this_style = ParagraphStyle(
        'SayThis', parent=styles['Normal'],
        fontName='Helvetica-Oblique', fontSize=8.5, leading=12.5,
        textColor=colors.HexColor("#065f46"), spaceAfter=4
    )

    qa_q_style = ParagraphStyle(
        'QAQ', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=9.5, leading=13.5,
        textColor=primary, spaceBefore=8, spaceAfter=2, keepWithNext=True
    )

    qa_a_style = ParagraphStyle(
        'QAA', parent=styles['Normal'],
        fontName='Helvetica', fontSize=8.5, leading=12.5,
        textColor=dark_txt, leftIndent=10, spaceAfter=6
    )

    story = []

    # Header Bar
    hdr_data = [
        [
            Paragraph(f"<b>DEFENSE MANUAL • {pcfg['institution'].upper()}</b>", ParagraphStyle('H1', fontName='Helvetica-Bold', fontSize=10, textColor=primary)),
            Paragraph(f"<b>Assigned to: {pcfg['person_label']}</b>", ParagraphStyle('H2', fontName='Helvetica-Bold', fontSize=9, textColor=secondary, alignment=2))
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

    story.append(Paragraph(f"{pcfg['institution']} - Timetable Management System", title_style))
    story.append(Paragraph(
        f"<b>Non-Technical Defense & Presentation Guide:</b> How to explain, demonstrate, and defend this project with full confidence in front of project supervisors and examiners.",
        subtitle_style
    ))

    # 1. Opening Pitch
    story.append(Paragraph("1. Your 60-Second Opening Pitch", h1_style))
    pitch_text = (
        f"<i>\"Good day, respected examiners. Today I present the <b>{pcfg['institution']} Class Timetable Management Web Application</b> developed with Django. "
        f"Our application solves the institutional problem of lecture hall clashes and disorganized scheduling. "
        f"It displays an intuitive weekly timetable from Monday to Friday, enables instant filtering by department ({pcfg['depts_text']}) "
        f"and academic level (100–500), and empowers administrators with an automated conflict-prevention engine that mathematically ensures "
        f"no two classes can occupy the same venue at the same time. I will now demonstrate the system live.\"</i>"
    )
    t_pitch = Table([[Paragraph(pitch_text, say_this_style)]], colWidths=[487])
    t_pitch.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#ecfdf5")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#a7f3d0")),
        ('TOPPADDING', (0,0), (-1,-1), 9),
        ('BOTTOMPADDING', (0,0), (-1,-1), 9),
        ('LEFTPADDING', (0,0), (-1,-1), 11),
        ('RIGHTPADDING', (0,0), (-1,-1), 11),
    ]))
    story.append(t_pitch)
    story.append(Spacer(1, 10))

    # 2. Requirements Table
    story.append(Paragraph("2. Requirements Breakdown (How Every Requirement is Met)", h1_style))
    req_rows = [
        [
            Paragraph("<b>Requirement</b>", ParagraphStyle('R0', fontName='Helvetica-Bold', fontSize=8, textColor=colors.white)),
            Paragraph("<b>Implementation in This Project</b>", ParagraphStyle('R1', fontName='Helvetica-Bold', fontSize=8, textColor=colors.white)),
            Paragraph("<b>What to Say to Examiners</b>", ParagraphStyle('R2', fontName='Helvetica-Bold', fontSize=8, textColor=colors.white)),
        ],
        [
            Paragraph("<b>(a) Weekly Timetable (Mon-Fri)</b>", ParagraphStyle('RB', fontName='Helvetica-Bold', fontSize=7.5, textColor=primary)),
            Paragraph("Displays lectures cleanly grouped under Monday, Tuesday, Wednesday, Thursday, Friday.", ParagraphStyle('RN', fontSize=7.5, textColor=dark_txt)),
            Paragraph("<i>\"The interface organizes lectures strictly by academic weekdays without clutter.\"</i>", ParagraphStyle('RS', fontSize=7.5, textColor=colors.HexColor("#065f46"))),
        ],
        [
            Paragraph("<b>(b) Course Code, Title, Venue, Day, Time</b>", ParagraphStyle('RB', fontName='Helvetica-Bold', fontSize=7.5, textColor=primary)),
            Paragraph("Every entry shows course code, full title, lecture hall, day, and formatted time slot.", ParagraphStyle('RN', fontSize=7.5, textColor=dark_txt)),
            Paragraph("<i>\"Each lecture is completely identified with its room, time, and department.\"</i>", ParagraphStyle('RS', fontSize=7.5, textColor=colors.HexColor("#065f46"))),
        ],
        [
            Paragraph("<b>(c) Admin Add, Edit, Delete</b>", ParagraphStyle('RB', fontName='Helvetica-Bold', fontSize=7.5, textColor=primary)),
            Paragraph("Authenticated portal forms (`/add/`, `/edit/`, `/delete/`) + Django Admin dashboard.", ParagraphStyle('RN', fontSize=7.5, textColor=dark_txt)),
            Paragraph(f"<i>\"Administrators log in with credentials '{pcfg['admin_user']}' to manage entries.\"</i>", ParagraphStyle('RS', fontSize=7.5, textColor=colors.HexColor("#065f46"))),
        ],
        [
            Paragraph("<b>(d) Venue Conflict Prevention</b>", ParagraphStyle('RB', fontName='Helvetica-Bold', fontSize=7.5, textColor=primary)),
            Paragraph("Mathematical overlap check in `models.py` blocks double-booking the same hall.", ParagraphStyle('RN', fontSize=7.5, textColor=dark_txt)),
            Paragraph(f"<i>\"If someone attempts to book {pcfg['demo_venue']} twice at once, it is blocked.\"</i>", ParagraphStyle('RS', fontSize=7.5, textColor=colors.HexColor("#065f46"))),
        ],
        [
            Paragraph("<b>(e) Filter by Dept or Level</b>", ParagraphStyle('RB', fontName='Helvetica-Bold', fontSize=7.5, textColor=primary)),
            Paragraph("Dynamic dropdown filters for Department, Academic Level (100–500), and search bar.", ParagraphStyle('RN', fontSize=7.5, textColor=dark_txt)),
            Paragraph("<i>\"Students filter in 1 click to view only their department's lectures.\"</i>", ParagraphStyle('RS', fontSize=7.5, textColor=colors.HexColor("#065f46"))),
        ],
    ]
    t_req = Table(req_rows, colWidths=[110, 180, 197])
    t_req.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f8fafc")]),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_req)
    story.append(Spacer(1, 10))

    # 3. Live Demo Script
    story.append(Paragraph("3. Step-by-Step Live Demonstration Script", h1_style))
    steps = [
        ("Step 1: Open the Timetable",
         f"Navigate to <b>http://127.0.0.1:8000/</b>.",
         f"\"Here is the main timetable for {pcfg['institution']}. Lectures are organized from Monday to Friday with room names and times.\""),
        ("Step 2: Demonstrate Department & Level Filtering",
         f"Select '{pcfg['demo_dept']}' in the Department filter and click 'Filter'.",
         "\"Notice how unrelated courses disappear. Only courses for this department are displayed with an active filter badge.\""),
        ("Step 3: Log In as Administrator",
         f"Click 'Admin Login'. Enter username <b>{pcfg['admin_user']}</b> and password <b>{pcfg['admin_pass']}</b>.",
         "\"Once signed in as an administrator, management controls ('Add Entry', 'Edit', 'Delete') become active.\""),
        ("Step 4: Prove Conflict Prevention Live (Crucial Step)",
         f"Click 'Add Entry'. Schedule a course on <b>Monday</b> in <b>{pcfg['demo_venue']}</b> between <b>08:30 AM and 09:30 AM</b> (overlapping existing 8:00–10:00 AM class).",
         f"\"Watch how the system prevents double-booking. It instantly blocks the save and displays a red conflict alert explaining that {pcfg['demo_venue']} is already booked.\""),
    ]
    for stitle, saction, sspeech in steps:
        step_items = [
            Paragraph(f"<b>{stitle}</b>", h2_style),
            Paragraph(f"<b>What to click:</b> {saction}", body_style),
            Paragraph(f"<b>What to say:</b> <i>{sspeech}</i>", say_this_style),
            Spacer(1, 3)
        ]
        story.append(KeepTogether(step_items))

    story.append(Spacer(1, 8))

    # 4. Tough Questions
    story.append(Paragraph("4. Top Examiner Questions & Winning Answers", h1_style))
    top_qas = [
        ("Q1: How does the system detect venue scheduling conflicts?",
         "<b>Answer:</b> In our database model, the `clean()` method checks if any existing class in the same venue on the same day has overlapping hours: `(start_time < existing.end_time AND end_time > existing.start_time)`. If an overlap is found, Django halts execution and displays a clear error."),
        ("Q2: What happens if Class A ends at 10:00 AM and Class B starts at 10:00 AM in the same hall?",
         "<b>Answer:</b> That is permitted because back-to-back classes do not overlap. The check uses strict inequality, so adjacent time slots are completely safe."),
        ("Q3: When an administrator edits an existing entry, why doesn't it conflict with itself?",
         "<b>Answer:</b> When updating an existing entry, our query explicitly excludes the current entry's ID (`exclude(pk=self.pk)`), preventing false self-conflicts."),
        ("Q4: Why was Django chosen for this project?",
         "<b>Answer:</b> Django provides built-in enterprise authentication, automatic CSRF and SQL injection protection, a clean admin back-office, and a powerful Object-Relational Mapper (ORM)."),
        ("Q5: Can non-technical administrators add new halls or departments?",
         "<b>Answer:</b> Yes. Departments and Venues are separate database tables. Administrators can add new lecture halls or departments via Django Admin, and they immediately appear in the timetable dropdowns."),
    ]
    for q, a in top_qas:
        q_items = [
            Paragraph(q, qa_q_style),
            Paragraph(a, qa_a_style),
            Spacer(1, 2)
        ]
        story.append(KeepTogether(q_items))

    story.append(Spacer(1, 8))

    # 5. Cheat Sheet Table
    story.append(Paragraph("5. Presenter's Quick Reference Cheat Sheet", h1_style))
    cheat_rows = [
        [
            Paragraph("<b>Item</b>", ParagraphStyle('C0', fontName='Helvetica-Bold', fontSize=8, textColor=colors.white)),
            Paragraph("<b>Value</b>", ParagraphStyle('C1', fontName='Helvetica-Bold', fontSize=8, textColor=colors.white)),
            Paragraph("<b>Notes</b>", ParagraphStyle('C2', fontName='Helvetica-Bold', fontSize=8, textColor=colors.white)),
        ],
        [
            Paragraph("<b>Live Vercel URL</b>", ParagraphStyle('CB', fontName='Helvetica-Bold', fontSize=7.5, textColor=primary)),
            Paragraph(f"<code>{pcfg['vercel_url']}</code>", ParagraphStyle('CN', fontName='Courier', fontSize=7.5, textColor=primary)),
            Paragraph("Hosted live on Vercel for public access.", ParagraphStyle('CN2', fontSize=7.5, textColor=dark_txt)),
        ],
        [
            Paragraph("<b>Project Folder</b>", ParagraphStyle('CB', fontName='Helvetica-Bold', fontSize=7.5, textColor=primary)),
            Paragraph(f"<code>{pcfg['folder']}</code>", ParagraphStyle('CN', fontName='Courier', fontSize=7.5, textColor=dark_txt)),
            Paragraph("Self-contained project folder with its own database.", ParagraphStyle('CN2', fontSize=7.5, textColor=dark_txt)),
        ],
        [
            Paragraph("<b>Local Server</b>", ParagraphStyle('CB', fontName='Helvetica-Bold', fontSize=7.5, textColor=primary)),
            Paragraph("<code>python manage.py runserver</code>", ParagraphStyle('CN', fontName='Courier', fontSize=7.5, textColor=dark_txt)),
            Paragraph("Run inside this project folder to launch locally.", ParagraphStyle('CN2', fontSize=7.5, textColor=dark_txt)),
        ],
        [
            Paragraph("<b>Admin Credentials</b>", ParagraphStyle('CB', fontName='Helvetica-Bold', fontSize=7.5, textColor=primary)),
            Paragraph(f"User: <b>{pcfg['admin_user']}</b><br/>Pass: <b>{pcfg['admin_pass']}</b>", ParagraphStyle('CN', fontSize=7.5, textColor=dark_txt)),
            Paragraph("Pre-configured administrator credentials.", ParagraphStyle('CN2', fontSize=7.5, textColor=dark_txt)),
        ],
        [
            Paragraph("<b>Admin Panel URL</b>", ParagraphStyle('CB', fontName='Helvetica-Bold', fontSize=7.5, textColor=primary)),
            Paragraph(f"<code>{pcfg['vercel_url']}/admin/</code>", ParagraphStyle('CN', fontName='Courier', fontSize=7.5, textColor=dark_txt)),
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

    canvas_class = NumberedCanvas
    canvas_class.custom_header = f"{pcfg['institution'].upper()} — TIMETABLE DEFENSE MANUAL"
    doc.build(story, canvasmaker=canvas_class)
    print(f"Generated PDF for {pcfg['person_label']} at: {pcfg['output_path']}")


if __name__ == "__main__":
    for pcfg in PERSON_PDF_CONFIGS:
        build_defense_pdf(pcfg)
