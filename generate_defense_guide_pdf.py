import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas


class NumberedCanvas(canvas.Canvas):
    """
    Two-pass canvas to dynamically compute total pages and draw professional headers & footers.
    """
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

        # Running Header (pages 2+)
        if self._pageNumber > 1:
            self.drawString(54, 800, "CLASS TIMETABLE SYSTEM (DJANGO) — NON-TECHNICAL DEFENSE GUIDE")
            self.setStrokeColor(colors.HexColor("#cbd5e1"))
            self.setLineWidth(0.5)
            self.line(54, 793, 541, 793)

        # Running Footer (all pages)
        self.setStrokeColor(colors.HexColor("#cbd5e1"))
        self.setLineWidth(0.5)
        self.line(54, 45, 541, 45)
        self.drawString(54, 32, "Confidential & Academic Defense Resource • Built with Django")
        self.drawRightString(541, 32, f"Page {self._pageNumber} of {page_count}")

        self.restoreState()


def build_pdf(filename="Project_Defense_Guide_Non_Technical.pdf"):
    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    # Custom styles
    primary = colors.HexColor("#1e3a8a")     # Deep blue
    secondary = colors.HexColor("#0f766e")   # Deep teal
    dark_txt = colors.HexColor("#1e293b")    # Slate 800
    gray_txt = colors.HexColor("#475569")    # Slate 600
    accent_bg = colors.HexColor("#f8fafc")   # Off white

    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=primary,
        spaceAfter=6
    )

    subtitle_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=12,
        leading=16,
        textColor=gray_txt,
        spaceAfter=14
    )

    h1_style = ParagraphStyle(
        'SectionH1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=15,
        leading=19,
        textColor=primary,
        spaceBefore=14,
        spaceAfter=6,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'SectionH2',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=15,
        textColor=secondary,
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=dark_txt,
        spaceAfter=6
    )

    bullet_style = ParagraphStyle(
        'BulletText',
        parent=body_style,
        leftIndent=15,
        firstLineIndent=-10,
        spaceAfter=4
    )

    qa_q_style = ParagraphStyle(
        'QAQuestion',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=14,
        textColor=primary,
        spaceBefore=8,
        spaceAfter=2,
        keepWithNext=True
    )

    qa_a_style = ParagraphStyle(
        'QAAnswer',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=dark_txt,
        leftIndent=10,
        spaceAfter=6
    )

    say_this_style = ParagraphStyle(
        'SayThis',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor("#065f46"),
        spaceAfter=4
    )

    story = []

    # -------------------------------------------------------------
    # HEADER BANNER
    # -------------------------------------------------------------
    header_data = [
        [
            Paragraph("<b>PROJECT DEFENSE & PRESENTATION MANUAL</b>", ParagraphStyle('W1', fontName='Helvetica-Bold', fontSize=10, textColor=colors.HexColor("#1e3a8a"))),
            Paragraph("<b>Target Audience: Non-Technical Presenters</b>", ParagraphStyle('W2', fontName='Helvetica-Bold', fontSize=9, textColor=colors.HexColor("#0f766e"), alignment=2))
        ]
    ]
    t_header = Table(header_data, colWidths=[280, 207])
    t_header.setStyle(TableStyle([
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(t_header)
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceBefore=4, spaceAfter=12))

    story.append(Paragraph("Student Class Timetable Web Application", title_style))
    story.append(Paragraph(
        "<b>Comprehensive Defense Guide:</b> How to explain, demonstrate, and defend this project with complete confidence in front of professors, project coordinators, and technical panels.",
        subtitle_style
    ))

    # -------------------------------------------------------------
    # 1. ELEVATOR PITCH (WHAT TO SAY IN THE FIRST 60 SECONDS)
    # -------------------------------------------------------------
    story.append(Paragraph("1. Your 60-Second Opening Pitch", h1_style))
    pitch_box_data = [[
        Paragraph(
            "<b>Memorize or read this exact introduction to start your presentation:</b><br/><br/>"
            "<i>\"Good day, respected panel. Today I present our <b>Class Timetable Management Web Application</b> built using Django. "
            "In every higher institution, manual timetable scheduling causes confusion, double-booked lecture halls, and lecture clashes. "
            "Our application solves this fundamentally: it provides students with an intuitive weekly timetable from Monday to Friday, "
            "allows instant filtering by department and academic level, and empowers administrators to manage entries with an automated "
            "conflict-prevention engine that mathematically guarantees no two classes can ever be assigned to the same lecture hall at the same time. "
            "I will now walk you through the five core requirements and demonstrate the system live.\"</i>",
            say_this_style
        )
    ]]
    t_pitch = Table(pitch_box_data, colWidths=[487])
    t_pitch.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#ecfdf5")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#a7f3d0")),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
    ]))
    story.append(t_pitch)
    story.append(Spacer(1, 10))

    # -------------------------------------------------------------
    # 2. HOW THE APPLICATION MEETS EVERY EXERCISE REQUIREMENT
    # -------------------------------------------------------------
    story.append(Paragraph("2. Requirements Breakdown (How We Met Every Point)", h1_style))
    story.append(Paragraph("Examiners will test you against the exact project prompt. Here is how to explain each part:", body_style))

    req_data = [
        [
            Paragraph("<b>Requirement</b>", ParagraphStyle('TH1', fontName='Helvetica-Bold', fontSize=8.5, textColor=colors.white)),
            Paragraph("<b>What the Application Does</b>", ParagraphStyle('TH2', fontName='Helvetica-Bold', fontSize=8.5, textColor=colors.white)),
            Paragraph("<b>What You Should Say</b>", ParagraphStyle('TH3', fontName='Helvetica-Bold', fontSize=8.5, textColor=colors.white)),
        ],
        [
            Paragraph("<b>(a) Weekly Timetable (Mon - Fri)</b>", ParagraphStyle('TD1', fontName='Helvetica-Bold', fontSize=8, textColor=primary)),
            Paragraph("Groups classes cleanly into Monday, Tuesday, Wednesday, Thursday, and Friday sections.", ParagraphStyle('TD2', fontSize=8, textColor=dark_txt)),
            Paragraph("<i>\"The system is specifically tailored to institutional weeks, cleanly segregating Monday through Friday without clutter.\"</i>", ParagraphStyle('TD3', fontSize=8, textColor=colors.HexColor("#065f46"))),
        ],
        [
            Paragraph("<b>(b) Course Code, Title, Venue, Day & Time</b>", ParagraphStyle('TD1', fontName='Helvetica-Bold', fontSize=8, textColor=primary)),
            Paragraph("Every card/table row displays course code (badge), full title, venue with capacity, weekday, and formatted 12-hour time intervals.", ParagraphStyle('TD2', fontSize=8, textColor=dark_txt)),
            Paragraph("<i>\"Each lecture is fully identifiable with course code, title, exact venue, and start/end time clearly visible.\"</i>", ParagraphStyle('TD3', fontSize=8, textColor=colors.HexColor("#065f46"))),
        ],
        [
            Paragraph("<b>(c) Admin Add, Edit & Delete Entries</b>", ParagraphStyle('TD1', fontName='Helvetica-Bold', fontSize=8, textColor=primary)),
            Paragraph("Full CRUD permissions: Dedicated portal forms (`/add/`, `/<id>/edit/`, `/<id>/delete/`) plus standard Django Admin (`/admin/`).", ParagraphStyle('TD2', fontSize=8, textColor=dark_txt)),
            Paragraph("<i>\"Administrators have two convenient interfaces: a quick one-click web form on the portal, and the full Django Admin control center.\"</i>", ParagraphStyle('TD3', fontSize=8, textColor=colors.HexColor("#065f46"))),
        ],
        [
            Paragraph("<b>(d) Venue Conflict Prevention</b>", ParagraphStyle('TD1', fontName='Helvetica-Bold', fontSize=8, textColor=primary)),
            Paragraph("Mathematical overlap algorithm in `models.py` blocks any attempt to book the same venue on the same day during overlapping times.", ParagraphStyle('TD2', fontSize=8, textColor=dark_txt)),
            Paragraph("<i>\"The system strictly enforces physical reality: two classes cannot occupy the same lecture hall at overlapping times.\"</i>", ParagraphStyle('TD3', fontSize=8, textColor=colors.HexColor("#065f46"))),
        ],
        [
            Paragraph("<b>(e) Filter by Dept or Level</b>", ParagraphStyle('TD1', fontName='Helvetica-Bold', fontSize=8, textColor=primary)),
            Paragraph("Dynamic dropdown filters for Department, Academic Level (100–500), Day of Week, and instant keyword search.", ParagraphStyle('TD2', fontSize=8, textColor=dark_txt)),
            Paragraph("<i>\"A 200-level Computer Science student doesn't see other departments' clutter; they filter with one click to see only their schedule.\"</i>", ParagraphStyle('TD3', fontSize=8, textColor=colors.HexColor("#065f46"))),
        ],
    ]

    t_req = Table(req_data, colWidths=[115, 175, 197])
    t_req.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f8fafc")]),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_req)
    story.append(Spacer(1, 14))

    # -------------------------------------------------------------
    # 3. EXPLAINING HOW IT WORKS IN SIMPLE TERMS (THE RESTAURANT ANALOGY)
    # -------------------------------------------------------------
    story.append(Paragraph("3. How to Explain Django Without Being a Programmer", h1_style))
    story.append(Paragraph(
        "If an examiner asks: <i>\"How does your Django code actually process requests?\"</i>, use the <b>Restaurant Analogy</b>. "
        "It sounds professional and proves you understand the architecture:",
        body_style
    ))

    analogy_data = [
        [
            Paragraph("<b>Component</b>", ParagraphStyle('A1', fontName='Helvetica-Bold', fontSize=8.5, textColor=colors.white)),
            Paragraph("<b>Restaurant Role</b>", ParagraphStyle('A2', fontName='Helvetica-Bold', fontSize=8.5, textColor=colors.white)),
            Paragraph("<b>What It Does In Our Timetable Project</b>", ParagraphStyle('A3', fontName='Helvetica-Bold', fontSize=8.5, textColor=colors.white)),
        ],
        [
            Paragraph("<b>Template (HTML)</b>", ParagraphStyle('AT1', fontName='Helvetica-Bold', fontSize=8, textColor=primary)),
            Paragraph("The Menu & Dining Table", ParagraphStyle('AT2', fontSize=8, textColor=dark_txt)),
            Paragraph("The visual screen the student sees: the tables, blue buttons, badges, and filter dropdowns.", ParagraphStyle('AT3', fontSize=8, textColor=dark_txt)),
        ],
        [
            Paragraph("<b>View (Python)</b>", ParagraphStyle('AT1', fontName='Helvetica-Bold', fontSize=8, textColor=primary)),
            Paragraph("The Waiter", ParagraphStyle('AT2', fontSize=8, textColor=dark_txt)),
            Paragraph("Takes the student's request (e.g. \"show me 200 Level Computer Science\"), asks the kitchen for the data, and delivers it to the screen.", ParagraphStyle('AT3', fontSize=8, textColor=dark_txt)),
        ],
        [
            Paragraph("<b>Model & Validation</b>", ParagraphStyle('AT1', fontName='Helvetica-Bold', fontSize=8, textColor=primary)),
            Paragraph("The Head Chef & Kitchen Rules", ParagraphStyle('AT2', fontSize=8, textColor=dark_txt)),
            Paragraph("Enforces all rules! If someone tries to book Lecture Hall A twice at 9:00 AM, the Chef rejects the order before it can spoil the database.", ParagraphStyle('AT3', fontSize=8, textColor=dark_txt)),
        ],
        [
            Paragraph("<b>Database (SQLite)</b>", ParagraphStyle('AT1', fontName='Helvetica-Bold', fontSize=8, textColor=primary)),
            Paragraph("The Cold Storage Pantry", ParagraphStyle('AT2', fontSize=8, textColor=dark_txt)),
            Paragraph("Where all departments, venues, and classes are safely stored so nothing is lost when the computer restarts.", ParagraphStyle('AT3', fontSize=8, textColor=dark_txt)),
        ],
    ]

    t_analogy = Table(analogy_data, colWidths=[110, 120, 257])
    t_analogy.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), secondary),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f8fafc")]),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_analogy)
    story.append(Spacer(1, 14))

    # -------------------------------------------------------------
    # 4. STEP-BY-STEP LIVE DEMO GUIDE
    # -------------------------------------------------------------
    story.append(Paragraph("4. Step-by-Step Live Demonstration Script", h1_style))
    story.append(Paragraph("Follow these 5 exact steps during your practical defense session:", body_style))

    demo_steps = [
        ("Step 1: Open the Application",
         "Open your browser to <b>http://127.0.0.1:8000/</b>.",
         "Say: \"Here is the main landing page. Notice how the timetable immediately displays weekly lectures ordered chronologically from Monday through Friday.\""),

        ("Step 2: Demonstrate the Filters (Requirement E)",
         "Select 'Computer Science' under Department, then select '200 Level' under Academic Level, and click 'Filter'.",
         "Say: \"Notice that with one click, all unrelated courses disappear. Only 200-level Computer Science courses are visible. An active filter badge also confirms the criteria.\" Click 'Reset' to restore all classes."),

        ("Step 3: Demonstrate Admin Authentication (Requirement C)",
         "Click 'Admin Login' in the top right. Enter username <b>admin</b> and password <b>admin123</b>.",
         "Say: \"Once logged in as an administrator, management controls appear. Notice that each lecture now has 'Edit' and 'Delete' icons, and the 'Add Entry' button is accessible.\""),

        ("Step 4: The Showstopper — Prove Conflict Prevention Live! (Requirement D)",
         "Click 'Add Entry'. Attempt to schedule a new class with these exact conflicting details:<br/>"
         "• Day: <b>Monday</b><br/>"
         "• Venue: <b>Lecture Theatre A</b><br/>"
         "• Time: <b>08:30 AM to 10:30 AM</b> (This clashes with the existing 8:00–10:00 AM class!)<br/>"
         "Click 'Add Entry'.",
         "Say: \"Watch what happens when I deliberately attempt to double-book Lecture Theatre A. The system immediately blocks the save and displays a red alert: 'Scheduling Conflict: Venue Lecture Theatre A is already assigned on Monday from 8:00 AM to 10:00 AM.' This mathematically prevents room collisions.\""),

        ("Step 5: Show Django Admin (Bonus points)",
         "Click 'Django Admin' in the navbar (opens <b>/admin/</b>). Show the 'Timetable entries' table with filters.",
         "Say: \"For advanced institutional management, Django provides an automated administrative dashboard where records can be audited, searched, and managed securely.\""),
    ]

    for title, action, speech in demo_steps:
        step_content = [
            Paragraph(f"<b>{title}</b>", h2_style),
            Paragraph(f"<b>What to click:</b> {action}", body_style),
            Paragraph(f"<b>What to say:</b> <i>{speech}</i>", say_this_style),
            Spacer(1, 4)
        ]
        story.append(KeepTogether(step_content))

    story.append(Spacer(1, 10))

    # -------------------------------------------------------------
    # 5. TOP 10 TOUGH EXAMINER QUESTIONS & WINNING ANSWERS
    # -------------------------------------------------------------
    story.append(Paragraph("5. Anticipated Examiner Questions & Winning Answers", h1_style))
    story.append(Paragraph("Here are the exact questions professors love to ask, with clear, non-technical answers prepared for you:", body_style))

    qas = [
        (
            "Q1: \"How does your application prevent two classes from being scheduled in the same hall at the same time?\"",
            "<b>Answer:</b> \"In our database model, we implemented an interval overlap check before saving any entry. "
            "Whenever a class is being scheduled, the system queries the database for any class with the <b>same venue</b> on the <b>same day</b>. "
            "It checks if the new start time is earlier than the existing end time, AND the new end time is later than the existing start time. "
            "If both conditions are true, the times overlap. The system halts the operation, raises a validation error, and displays an alert to the user without saving the bad entry.\""
        ),
        (
            "Q2: \"What happens if a class ends at 10:00 AM and another class starts at 10:00 AM in the same hall? Does that cause a clash?\"",
            "<b>Answer:</b> \"No, that is completely permitted! The system uses strict inequality (less-than and greater-than). "
            "Since Class A ends exactly at 10:00 AM and Class B begins at 10:00 AM, there is zero time overlap. The system permits this because back-to-back classes are standard in academic environments.\""
        ),
        (
            "Q3: \"What happens when an administrator edits an existing entry? Doesn't the system clash with itself?\"",
            "<b>Answer:</b> \"We accounted for that! During an edit, the validation query excludes the current entry's ID (`exclude(pk=self.pk)`). "
            "This ensures the class checks for conflicts against all other entries in the university, but never triggers a false clash against itself.\""
        ),
        (
            "Q4: \"Why did you choose Django instead of PHP, Node.js, or Flask?\"",
            "<b>Answer:</b> \"Django was selected because of its 'batteries-included' philosophy and enterprise-grade security. "
            "Django comes with built-in administrative dashboards, secure user authentication, protection against SQL injection and CSRF attacks, "
            "and an Object-Relational Mapper (ORM) that makes querying complex timetable data simple, reliable, and fast.\""
        ),
        (
            "Q5: \"Where is the data stored? Can it be migrated to a large production database?\"",
            "<b>Answer:</b> \"Currently, it uses SQLite, which is pre-configured and stored in `db.sqlite3`. "
            "Because Django abstracts database queries through its ORM, we can transition this application to PostgreSQL, MySQL, or Oracle in production by simply changing three lines of configuration in `settings.py`—without rewriting a single line of application code.\""
        ),
        (
            "Q6: \"Can a non-technical staff member add new lecture halls or departments without editing code?\"",
            "<b>Answer:</b> \"Yes, absolutely. Departments and Venues are separate models in the database. "
            "An administrator can log into the Django Admin dashboard and add 'Lecture Hall 5' or 'Faculty of Law' with a simple form. "
            "Those new venues and departments immediately appear in the timetable dropdowns and conflict-checker automatically.\""
        ),
        (
            "Q7: \"How did you test your application to prove it is free of bugs?\"",
            "<b>Answer:</b> \"We wrote an automated test suite containing 17 unit tests in `timetable/tests.py`. "
            "These tests simulate various conditions: exact clashes, partial overlaps, engulfing times, valid adjacent times, multi-filter queries, and delete actions. "
            "All 17 automated tests pass with 100% success rate (`python manage.py test timetable`).\""
        ),
        (
            "Q8: \"Can unauthorized students modify or delete timetable entries?\"",
            "<b>Answer:</b> \"No. The modification and creation views are protected by Django's `@login_required` decorators and session authentication. "
            "Students can only view and filter the timetable. Only authenticated administrative users have permissions to add, edit, or delete records.\""
        ),
        (
            "Q9: \"Is the timetable accessible on smartphones and tablets?\"",
            "<b>Answer:</b> \"Yes. The front-end is built with Bootstrap 5's responsive grid system. Tables scroll smoothly on mobile devices, navigation collapses into a mobile hamburger menu, and all badges and filter buttons resize automatically for any screen size.\""
        ),
        (
            "Q10: \"What future enhancements would you suggest for this application?\"",
            "<b>Answer:</b> \"Three natural next steps would be: (1) Exporting student timetables to PDF or Google Calendar; (2) Lecturer conflict checking (preventing a single lecturer from being booked in two different halls at once); and (3) Student personalized login where each student only sees courses they are registered for.\""
        ),
    ]

    for q, a in qas:
        qa_content = [
            Paragraph(q, qa_q_style),
            Paragraph(a, qa_a_style),
            Spacer(1, 3)
        ]
        story.append(KeepTogether(qa_content))

    story.append(Spacer(1, 10))

    # -------------------------------------------------------------
    # 6. QUICK REFERENCE CHEAT SHEET
    # -------------------------------------------------------------
    story.append(Paragraph("6. Presenter's Quick Reference Cheat Sheet", h1_style))

    cheat_data = [
        [
            Paragraph("<b>Item</b>", ParagraphStyle('C1', fontName='Helvetica-Bold', fontSize=8.5, textColor=colors.white)),
            Paragraph("<b>Value / Command</b>", ParagraphStyle('C2', fontName='Helvetica-Bold', fontSize=8.5, textColor=colors.white)),
            Paragraph("<b>Purpose</b>", ParagraphStyle('C3', fontName='Helvetica-Bold', fontSize=8.5, textColor=colors.white)),
        ],
        [
            Paragraph("<b>Live Vercel URL</b>", ParagraphStyle('CT1', fontName='Helvetica-Bold', fontSize=8, textColor=primary)),
            Paragraph("<code>https://boysle.vercel.app</code>", ParagraphStyle('CT2', fontName='Courier', fontSize=8, textColor=primary)),
            Paragraph("Public live deployment on Vercel.", ParagraphStyle('CT3', fontSize=8, textColor=dark_txt)),
        ],
        [
            Paragraph("<b>Local Server URL</b>", ParagraphStyle('CT1', fontName='Helvetica-Bold', fontSize=8, textColor=primary)),
            Paragraph("<code>http://127.0.0.1:8000/</code>", ParagraphStyle('CT2', fontName='Courier', fontSize=8, textColor=dark_txt)),
            Paragraph("Local development server address.", ParagraphStyle('CT3', fontSize=8, textColor=dark_txt)),
        ],
        [
            Paragraph("<b>Admin Login URL</b>", ParagraphStyle('CT1', fontName='Helvetica-Bold', fontSize=8, textColor=primary)),
            Paragraph("<code>http://127.0.0.1:8000/login/</code>", ParagraphStyle('CT2', fontName='Courier', fontSize=8, textColor=dark_txt)),
            Paragraph("Sign in as admin to unlock Add, Edit, Delete controls.", ParagraphStyle('CT3', fontSize=8, textColor=dark_txt)),
        ],
        [
            Paragraph("<b>Admin Credentials</b>", ParagraphStyle('CT1', fontName='Helvetica-Bold', fontSize=8, textColor=primary)),
            Paragraph("Username: <b>admin</b><br/>Password: <b>admin123</b>", ParagraphStyle('CT2', fontSize=8, textColor=dark_txt)),
            Paragraph("Default superuser credentials created by seed script.", ParagraphStyle('CT3', fontSize=8, textColor=dark_txt)),
        ],
        [
            Paragraph("<b>Django Admin Panel</b>", ParagraphStyle('CT1', fontName='Helvetica-Bold', fontSize=8, textColor=primary)),
            Paragraph("<code>http://127.0.0.1:8000/admin/</code>", ParagraphStyle('CT2', fontName='Courier', fontSize=8, textColor=dark_txt)),
            Paragraph("Comprehensive administrative back-office interface.", ParagraphStyle('CT3', fontSize=8, textColor=dark_txt)),
        ],
        [
            Paragraph("<b>Start Server</b>", ParagraphStyle('CT1', fontName='Helvetica-Bold', fontSize=8, textColor=primary)),
            Paragraph("<code>python manage.py runserver</code>", ParagraphStyle('CT2', fontName='Courier', fontSize=8, textColor=dark_txt)),
            Paragraph("Launches the local web server.", ParagraphStyle('CT3', fontSize=8, textColor=dark_txt)),
        ],
        [
            Paragraph("<b>Run Automated Tests</b>", ParagraphStyle('CT1', fontName='Helvetica-Bold', fontSize=8, textColor=primary)),
            Paragraph("<code>python manage.py test timetable</code>", ParagraphStyle('CT2', fontName='Courier', fontSize=8, textColor=dark_txt)),
            Paragraph("Runs all 17 unit tests verifying conflict prevention.", ParagraphStyle('CT3', fontSize=8, textColor=dark_txt)),
        ],
    ]

    t_cheat = Table(cheat_data, colWidths=[115, 175, 197])
    t_cheat.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f8fafc")]),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_cheat)

    # Build document
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF successfully generated at: {os.path.abspath(filename)}")


if __name__ == "__main__":
    build_pdf()
