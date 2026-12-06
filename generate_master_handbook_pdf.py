import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, PageBreak, HRFlowable, Preformatted
)
from reportlab.pdfgen import canvas

OUT_PATH = r"c:\Users\HP\boysle\Master_Defense_Preparation_Handbook.pdf"

NAVY = colors.HexColor("#17324D")
TEAL = colors.HexColor("#0E7C66")
SLATE = colors.HexColor("#1E293B")
MUTED = colors.HexColor("#475569")
LIGHT_BG = colors.HexColor("#F4F8FA")
CALLOUT_BG = colors.HexColor("#EEF7F4")
WARN_BG = colors.HexColor("#FEF9EC")
WARN_BORDER = colors.HexColor("#D97706")
BORDER = colors.HexColor("#CBD5E1")
CODE_BG = colors.HexColor("#F1F5F9")


class HandbookCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_chrome(total)
            super().showPage()
        super().save()

    def draw_chrome(self, total_pages):
        if self._pageNumber == 1:
            return
        self.saveState()
        # Running header
        self.setFont("Helvetica", 7.5)
        self.setFillColor(MUTED)
        self.drawString(48, 806, "CLASS TIMETABLE WEB APPLICATION  |  DEFENSE HANDBOOK")
        self.setStrokeColor(TEAL)
        self.setLineWidth(1.0)
        self.line(48, 799, 547, 799)

        # Running footer
        self.setStrokeColor(BORDER)
        self.setLineWidth(0.5)
        self.line(48, 42, 547, 42)
        self.setFont("Helvetica", 7.5)
        self.setFillColor(MUTED)
        self.drawCentredString(297.5, 29, f"MASTER PREPARATION GUIDE  •  PAGE {self._pageNumber} OF {total_pages}")
        self.restoreState()


def build_handbook():
    doc = SimpleDocTemplate(
        OUT_PATH,
        pagesize=A4,
        leftMargin=48,
        rightMargin=48,
        topMargin=56,
        bottomMargin=54,
    )

    styles = getSampleStyleSheet()

    # Typography
    s_cover_tag = ParagraphStyle("CoverTag", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=TEAL, alignment=TA_CENTER, spaceAfter=10)
    s_cover_title = ParagraphStyle("CoverTitle", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=25, leading=30, textColor=NAVY, alignment=TA_CENTER, spaceAfter=14)
    s_cover_proj = ParagraphStyle("CoverProj", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=14.5, leading=19, textColor=NAVY, alignment=TA_CENTER, spaceAfter=8)
    s_cover_sub = ParagraphStyle("CoverSub", parent=styles["Normal"], fontName="Helvetica", fontSize=10, leading=14, textColor=MUTED, alignment=TA_CENTER, spaceAfter=22)

    s_h1 = ParagraphStyle("H1", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=14.5, leading=18.5, textColor=NAVY, spaceBefore=12, spaceAfter=5, keepWithNext=True)
    s_h2 = ParagraphStyle("H2", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=11, leading=14.5, textColor=TEAL, spaceBefore=9, spaceAfter=3, keepWithNext=True)
    s_body = ParagraphStyle("Body", parent=styles["Normal"], fontName="Helvetica", fontSize=9, leading=13.2, textColor=SLATE, spaceAfter=5)
    s_bullet = ParagraphStyle("Bullet", parent=s_body, leftIndent=14, firstLineIndent=-9, spaceAfter=3)
    s_code = ParagraphStyle("Code", parent=styles["Normal"], fontName="Courier", fontSize=7.6, leading=10.5, textColor=NAVY, backColor=CODE_BG, leftIndent=8, rightIndent=8, spaceBefore=4, spaceAfter=7)

    s_th = ParagraphStyle("TH", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8, leading=11, textColor=colors.white)
    s_td = ParagraphStyle("TD", parent=styles["Normal"], fontName="Helvetica", fontSize=8.2, leading=11.5, textColor=SLATE)
    s_tdb = ParagraphStyle("TDB", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8.2, leading=11.5, textColor=NAVY)

    s_qa_q = ParagraphStyle("QAQ", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=9.2, leading=13, textColor=NAVY, spaceBefore=7, spaceAfter=2, keepWithNext=True)
    s_qa_a = ParagraphStyle("QAA", parent=styles["Normal"], fontName="Helvetica", fontSize=8.6, leading=12.4, textColor=SLATE, leftIndent=10, spaceAfter=4)

    def th(t):
        return Paragraph(t, s_th)

    def td(t):
        return Paragraph(t, s_td)

    def tdb(t):
        return Paragraph(t, s_tdb)

    def make_table(rows, widths, header_bg=NAVY):
        t = Table(rows, colWidths=widths, repeatRows=1)
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), header_bg),
            ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT_BG]),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 4.5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
            ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ]))
        return t

    def callout(title, text, warn=False):
        bg = WARN_BG if warn else CALLOUT_BG
        accent = WARN_BORDER if warn else TEAL
        title_clr = "#B45309" if warn else "#0E7C66"
        p = Paragraph(f"<b><font color='{title_clr}'>{title}</font></b><br/>{text}", s_td)
        t = Table([[p]], colWidths=[499])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), bg),
            ("LINEBEFORE", (0, 0), (0, -1), 3, accent),
            ("BOX", (0, 0), (-1, -1), 0.5, BORDER),
            ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ]))
        return KeepTogether([Spacer(1, 4), t, Spacer(1, 6)])

    def script_box(title, lines_html):
        p = Paragraph(f"<b><font color='#0E7C66'>{title}</font></b><br/>{lines_html}", s_td)
        t = Table([[p]], colWidths=[499])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), CALLOUT_BG),
            ("LINEBEFORE", (0, 0), (0, -1), 3, TEAL),
            ("BOX", (0, 0), (-1, -1), 0.5, BORDER),
            ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ]))
        return KeepTogether([Spacer(1, 3), t, Spacer(1, 5)])

    story = []

    # =========================================================================
    # PAGE 1: COVER PAGE
    # =========================================================================
    story.append(Spacer(1, 52))
    story.append(Paragraph("PROJECT DEFENSE", s_cover_tag))
    story.append(Paragraph("MASTER PREPARATION<br/>HANDBOOK", s_cover_title))

    bar = Table([[""]], colWidths=[110], rowHeights=[6])
    bar.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), TEAL)]))
    bar.hAlign = "CENTER"
    story.append(bar)
    story.append(Spacer(1, 20))

    story.append(Paragraph("CLASS TIMETABLE WEB APPLICATION", s_cover_proj))
    story.append(Paragraph("Technical understanding &bull; Presentation script &bull; Live demonstration &bull; Examiner questions", s_cover_sub))
    story.append(Spacer(1, 14))

    cover_fields = [
        [tdb("Student / Presenter"), td("______________________________________________")],
        [tdb("Matriculation Number"), td("______________________________________________")],
        [tdb("Department / Programme"), td("______________________________________________")],
        [tdb("Supervisor"), td("______________________________________________")],
        [tdb("Institution"), td("______________________________________________")],
        [tdb("Project Edition / Folder"), td("______________________________________________")],
        [tdb("Defense Date"), td("______________________________________________")],
    ]
    t_cov = Table(cover_fields, colWidths=[150, 260])
    t_cov.hAlign = "CENTER"
    t_cov.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), LIGHT_BG),
        ("BACKGROUND", (1, 0), (1, -1), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ]))
    story.append(t_cov)
    story.append(Spacer(1, 32))
    story.append(Paragraph("<i>Prepared directly from the implemented Django Timetable source code and test suite.</i>", ParagraphStyle("CNote1", fontSize=8.5, textColor=MUTED, alignment=TA_CENTER, spaceAfter=4)))
    story.append(Paragraph("<b>Use this handbook to understand the project, not to memorise words you cannot explain.</b>", ParagraphStyle("CNote2", fontName="Helvetica-Bold", fontSize=8.5, textColor=TEAL, alignment=TA_CENTER)))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 2: HOW TO USE THIS HANDBOOK & CONTENTS
    # =========================================================================
    story.append(Paragraph("HOW TO USE THIS HANDBOOK", s_h1))
    story.append(Paragraph(
        "This handbook is arranged to help a presenter move from the purpose of the project to its implementation, "
        "demonstrate the important workflows live, and answer technical follow-up questions with clarity. Read the core explanations first, "
        "practise the live demonstration on your chosen edition, and then test yourself against the 30-question examiner bank.",
        s_body
    ))

    story.append(make_table([
        [th("PART"), th("WHAT YOU WILL PREPARE")],
        [tdb("01. Project understanding"), td("Problem, proposed solution, users, objectives, Question 1 requirements (a–e), and scope.")],
        [tdb("02. Architecture"), td("Technology stack, folder structure, Django MVT, request lifecycle, and 3-table database design.")],
        [tdb("03. Implementation"), td("Interval-overlap conflict validation, views, forms, templates, and responsive pure CSS.")],
        [tdb("04. Demonstration"), td("Practical walkthrough of filtering, admin login, live venue clash blocking, and Django Admin.")],
        [tdb("05. Quality and deployment"), td("Security controls, query optimisation, automated tests, setup commands, and Vercel hosting limits.")],
        [tdb("06. Defense practice"), td("Presentation script, 30 examiner questions, revision facts, glossary, and final readiness checklist.")],
    ], [140, 359]))

    story.append(callout(
        "IMPORTANT ACCURACY RULE",
        "This handbook explains the exact system implemented across the repository. Before your defense, verify the exact folder, "
        "institution name, admin username, and layout edition you are presenting (main <b>boysle</b> or <b>person1_timetable</b>–<b>person13_timetable</b>). "
        "Only claim features that are actually implemented in your edition.",
        warn=False
    ))

    story.append(Paragraph("CONTENTS AT A GLANCE", s_h1))
    toc_items = [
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
    ]
    for item in toc_items:
        story.append(Paragraph(f"&bull; {item}", s_bullet))
    story.append(PageBreak())

    # =========================================================================
    # SECTION 1: PROJECT OVERVIEW AND PROBLEM DEFINITION
    # =========================================================================
    story.append(Paragraph("1. PROJECT OVERVIEW AND PROBLEM DEFINITION", s_h1))
    story.append(Paragraph("1.1 Project identity", s_h2))
    story.append(Paragraph(
        "The Class Timetable Web Application is a lightweight, mobile-responsive web application built with Django and SQLite. "
        "It enables students to view their Monday-to-Friday class timetable, filter courses by department or academic level, "
        "and enables administrators to add, edit, and delete timetable entries while automatically preventing venue scheduling conflicts.",
        s_body
    ))
    story.append(make_table([
        [th("PROJECT ATTRIBUTE"), th("IMPLEMENTED SPECIFICATION")],
        [tdb("Application domain"), td("Academic weekly class timetable management & venue conflict prevention (Question 1)")],
        [tdb("Backend framework"), td("Django (verified on Python 3.13 locally / Python 3.12 on Vercel); server-rendered MVT")],
        [tdb("Database"), td("SQLite 3; local database file is <b>db.sqlite3</b> (copied to <b>/tmp/db.sqlite3</b> on Vercel)")],
        [tdb("Frontend"), td("Semantic HTML5 with self-contained responsive CSS3 (mobile-ready with zero external CDN dependencies)")],
        [tdb("Static file serving"), td("WhiteNoise (<b>whitenoise.storage.CompressedStaticFilesStorage</b>) for Django Admin & assets")],
        [tdb("External AI / APIs"), td("None; scheduling conflict detection uses deterministic time-interval mathematics")],
        [tdb("Editions covered"), td("Main <b>boysle</b> project plus 13 standalone themed editions (<b>person1_timetable</b>–<b>person13_timetable</b>)")],
        [tdb("Automated tests"), td("Django <b>TestCase</b> suite (17 tests in main <b>boysle</b>; 2–4 tests in each standalone edition)")],
    ], [140, 359]))

    story.append(Paragraph("1.2 The problem being addressed", s_h2))
    story.append(Paragraph("In many universities and colleges, class timetables are still circulated via notice-board printouts, PDFs, or spreadsheets. This creates practical issues:", s_body))
    for p in [
        "<b>Double-booked lecture venues:</b> Without automated checks, two departments or levels may accidentally be assigned the same hall at the same time.",
        "<b>Cluttered schedules:</b> Students must scan long multi-department sheets just to find classes for their own department and level.",
        "<b>Slow manual updates:</b> When a lecture time or room changes, static PDFs become outdated immediately and cause student confusion.",
        "<b>Poor mobile usability:</b> Wide spreadsheet printouts require horizontal zooming and scrolling on smartphones.",
        "<b>Unauthorized or inconsistent edits:</b> Shared spreadsheets lack strict validation rules and role-gated administrative workflows.",
    ]:
        story.append(Paragraph(f"&bull; {p}", s_bullet))

    story.append(Paragraph("1.3 Proposed solution", s_h2))
    story.append(Paragraph(
        "The application replaces static schedules with a centralized Django web portal. Students open a single URL on a phone or laptop "
        "to view classes grouped clearly from Monday to Friday (displaying Course Code, Course Title, Lecture Venue, Day, and Time) and "
        "filter by Department or Academic Level. Authenticated administrators can add, edit, or delete entries via dedicated web forms or "
        "the Django Admin interface, with every save checked by an interval-overlap conflict rule.",
        s_body
    ))

    story.append(Paragraph("1.4 The project in one sentence", s_h2))
    story.append(callout(
        "MEMORISE THE IDEA, NOT THE WORDING",
        "This project is a lightweight Django-based class timetable application that lets students view and filter Monday–Friday schedules "
        "while allowing administrators to manage entries without ever double-booking a lecture venue."
    ))

    story.append(Paragraph("1.5 Who benefits?", s_h2))
    story.append(make_table([
        [th("USER / STAKEHOLDER"), th("PRACTICAL BENEFIT")],
        [tdb("Students"), td("Can view their weekly Mon–Fri classes on mobile or desktop and filter directly to their Department and Level.")],
        [tdb("Timetable Administrators"), td("Can log in to add, update, or delete classes with automatic protection against venue clashes.")],
        [tdb("Academic Departments"), td("Receive consistent, typo-free venue and department records rather than conflicting spreadsheet drafts.")],
    ], [150, 349]))

    story.append(callout(
        "SCOPE CAUTION",
        "The implemented system enforces <b>venue + day</b> time-overlap conflicts and uses Django's built-in administrator authentication "
        "for adding, editing, and deleting classes. It does not implement student personal registration accounts, lecturer-level overlap tracking, "
        "or persistent cloud PostgreSQL storage. Be clear about this boundary during the defense.",
        warn=True
    ))

    # =========================================================================
    # SECTION 2: OBJECTIVES, REQUIREMENTS AND SCOPE
    # =========================================================================
    story.append(Paragraph("2. OBJECTIVES, REQUIREMENTS AND SCOPE", s_h1))
    story.append(Paragraph("2.1 Main objective", s_h2))
    story.append(Paragraph(
        "To build a simple, reliable, mobile-responsive Django web application for publishing weekly academic timetables, "
        "filtering schedules by department or level, and preventing lecture-venue scheduling conflicts.",
        s_body
    ))

    story.append(Paragraph("2.2 Specific objectives", s_h2))
    for i, obj in enumerate([
        "Display the weekly academic timetable clearly from Monday to Friday.",
        "Show Course Code, Course Title, Lecture Venue, Day, and Start/End Time for every class.",
        "Provide authenticated administrator workflows to add, edit, and delete timetable entries.",
        "Prevent scheduling conflicts when two classes target the same venue at overlapping times on the same day.",
        "Provide instant filtering options by Department and Academic Level.",
        "Ensure mobile responsiveness across smartphones, tablets, and desktops without external frontend complexity.",
        "Verify core conflict and filtering behaviors using automated Django unit tests.",
    ], 1):
        story.append(Paragraph(f"{i}. {obj}", s_bullet))

    story.append(Paragraph("2.3 Functional requirements (aligned with Exercise Question 1)", s_h2))
    story.append(make_table([
        [th("ID"), th("REQUIREMENT"), th("WHAT THE SYSTEM DOES")],
        [tdb("FR-01"), td("Weekly Mon–Fri schedule (Q1a)"), td("Groups and orders scheduled classes chronologically from Monday through Friday.")],
        [tdb("FR-02"), td("Class metadata display (Q1b)"), td("Displays Course Code, Course Title, Lecture Venue, Day of Week, and Start/End Time.")],
        [tdb("FR-03"), td("Admin CRUD operations (Q1c)"), td("Authenticated admins can Add, Edit, and Delete entries via web views and <b>/admin/</b>.")],
        [tdb("FR-04"), td("Venue conflict prevention (Q1d)"), td("Blocks overlapping time slots in the same venue on the same day via <b>clean()</b> validation.")],
        [tdb("FR-05"), td("Department & level filters (Q1e)"), td("Filters the weekly timetable via GET dropdowns for Department and Academic Level (100–500).")],
        [tdb("FR-06"), td("Data seeding & persistence"), td("Provides <b>seed_data</b> management commands and persists records in SQLite 3.")],
    ], [48, 152, 299]))

    story.append(Paragraph("2.4 Non-functional qualities evidenced by the design", s_h2))
    story.append(make_table([
        [th("QUALITY"), th("HOW THE PROJECT ADDRESSES IT")],
        [tdb("Usability & Mobile UX"), td("Responsive CSS media queries adapt desktop tables, grids, and timelines into single-column phone cards.")],
        [tdb("Maintainability"), td("Clean Django separation across models, forms, views, URLs, admin config, templates, and tests.")],
        [tdb("Data integrity"), td("Normalized ForeignKeys, unique Department/Venue names, time-order checks, and <b>full_clean()</b> in <b>save()</b>.")],
        [tdb("Security baseline"), td("<b>@login_required</b> on mutations, CSRF middleware & tokens, POST-only deletes, ORM parameterisation, XSS escaping.")],
        [tdb("Performance"), td("<b>select_related('department', 'venue')</b> fetches linked labels in a single SQL join without N+1 queries.")],
        [tdb("Portability"), td("Self-contained CSS and SQLite 3 mean zero external database servers or Node build steps are needed.")],
    ], [125, 374]))

    story.append(Paragraph("2.5 Scope and boundaries", s_h2))
    story.append(Paragraph(
        "The system covers public student timetable viewing/filtering, authenticated admin CRUD, and venue-level conflict prevention. "
        "Out-of-scope items (good candidates for Version 2) include student user accounts, lecturer clash checks across different venues, "
        "weekend classes (Saturday/Sunday), email notifications, and persistent managed PostgreSQL in cloud hosting.",
        s_body
    ))

    # =========================================================================
    # SECTION 3: TECHNOLOGY STACK AND DESIGN DECISIONS
    # =========================================================================
    story.append(Paragraph("3. TECHNOLOGY STACK AND DESIGN DECISIONS", s_h1))
    story.append(Paragraph("3.1 Technologies and their roles", s_h2))
    story.append(make_table([
        [th("TECHNOLOGY"), th("ROLE IN THIS PROJECT"), th("HOW TO EXPLAIN IT")],
        [tdb("Python"), td("Programming language"), td("Implements models, conflict-checking rules, view functions, forms, and tests.")],
        [tdb("Django"), td("Backend web framework"), td("Provides URL routing, ORM, migrations, forms, authentication, CSRF protection, and Admin panel.")],
        [tdb("SQLite 3"), td("Relational database"), td("Stores Departments, Venues, Timetable Entries, and Admin Users in <b>db.sqlite3</b>.")],
        [tdb("HTML5"), td("Page structure"), td("Defines semantic markup for the weekly timetable, filter bar, forms, and login screens.")],
        [tdb("Self-contained CSS3"), td("Visual layout & mobile UX"), td("Provides each edition's distinct theme and responsive phone layouts without external CDNs.")],
        [tdb("WhiteNoise"), td("Static file serving"), td("Serves collected Django Admin CSS/JS directly from the Python WSGI app on Vercel.")],
        [tdb("Vercel"), td("Cloud hosting target"), td("Runs the Django WSGI app serverlessly via <b>@vercel/python</b> and <b>vercel.json</b>.")],
    ], [105, 125, 269]))

    story.append(Paragraph("3.2 Why Django instead of Ruby on Rails or plain PHP?", s_h2))
    story.append(Paragraph(
        "Question 1 gave a choice between Django and Ruby on Rails. Django was selected because it is Python-based and "
        "'batteries-included': it ships with an integrated ORM, schema migrations, session authentication, CSRF/XSS/SQLi protections, "
        "a built-in <b>/admin/</b> portal, and a unit test runner. This keeps the codebase concise and easy to audit.",
        s_body
    ))

    story.append(Paragraph("3.3 Why SQLite?", s_h2))
    story.append(Paragraph(
        "SQLite is ideal for local development, academic submission, and portable demonstrations because it stores the entire database "
        "in one file (<b>db.sqlite3</b>) with zero external server setup. Because all queries go through Django's ORM, switching to "
        "PostgreSQL or MySQL in production requires changing only the <b>DATABASES</b> dictionary in <b>settings.py</b>.",
        s_body
    ))

    story.append(Paragraph("3.4 Why no AI or external JavaScript frameworks?", s_h2))
    story.append(Paragraph(
        "Detecting whether two time ranges overlap is an exact mathematical comparison—AI would add complexity without improving accuracy. "
        "Similarly, server-rendered Django templates paired with clean pure CSS handle filtering, forms, and mobile responsiveness without "
        "needing a separate React build pipeline or API layer.",
        s_body
    ))

    story.append(callout(
        "STRONG DEFENSE PRINCIPLE",
        "Explain why each technology fits this specific timetable problem. Avoid saying one framework is universally 'better' than another."
    ))

    # =========================================================================
    # SECTION 4: FOLDER STRUCTURE AND FILE RESPONSIBILITIES
    # =========================================================================
    story.append(Paragraph("4. FOLDER STRUCTURE AND FILE RESPONSIBILITIES", s_h1))
    story.append(Paragraph(
        "Each project follows Django's standard two-package layout: a configuration package (<b>timetable_system/</b> in the main project, "
        "or <b>&lt;brand&gt;_system/</b> in standalone editions) and a domain application package named <b>timetable/</b>.",
        s_body
    ))

    story.append(Paragraph("4.1 Project directory tree", s_h2))
    story.append(Preformatted(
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
        +-- login.html             # Administrator sign-in form""",
        s_code
    ))

    story.append(Paragraph("4.2 Key file responsibilities", s_h2))
    story.append(make_table([
        [th("FILE"), th("RESPONSIBILITY")],
        [tdb("manage.py"), td("Command-line runner for <b>runserver</b>, <b>makemigrations</b>, <b>migrate</b>, <b>seed_data</b>, <b>collectstatic</b>, and <b>test</b>.")],
        [tdb("&lt;project&gt;/settings.py"), td("Registers <b>timetable</b>, configures <b>WhiteNoiseMiddleware</b>, templates, and switches SQLite to <b>/tmp/db.sqlite3</b> when <b>VERCEL</b> env var is present.")],
        [tdb("&lt;project&gt;/urls.py"), td("Dispatches <b>/admin/</b> to Django's admin site and routes root traffic into <b>timetable.urls</b>.")],
        [tdb("&lt;project&gt;/wsgi.py"), td("Exposes WSGI <b>application</b> (and alias <b>app</b>) so Vercel's Python runtime can serve requests.")],
        [tdb("timetable/models.py"), td("Defines <b>Department</b>, <b>Venue</b>, and <b>TimetableEntry</b> models, ordering, and interval-overlap validation.")],
        [tdb("timetable/forms.py"), td("Defines <b>TimetableEntryForm</b> mapping all 8 user-editable fields and HTML5 <b>type='time'</b> inputs.")],
        [tdb("timetable/views.py"), td("Implements public Mon–Fri listing/filtering and <b>@login_required</b> admin Create/Edit/Delete + login/logout.")],
        [tdb("timetable/admin.py"), td("Registers <b>DepartmentAdmin</b>, <b>VenueAdmin</b>, and <b>TimetableEntryAdmin</b> with filters and search bars.")],
        [tdb("timetable/tests.py"), td("Runs isolated unit tests checking clash rejection, adjacent slots, self-edits, filters, and CRUD.")],
    ], [135, 364]))

    story.append(callout(
        "HOW TO EXPLAIN THE STRUCTURE",
        "The project config folder (<b>&lt;project&gt;_system/</b>) controls how Django runs globally; the <b>timetable/</b> app holds all timetable domain logic, data models, conflict checks, and HTML pages."
    ))

    # =========================================================================
    # SECTION 5: DJANGO MVT ARCHITECTURE AND REQUEST LIFECYCLE
    # =========================================================================
    story.append(Paragraph("5. DJANGO MVT ARCHITECTURE AND REQUEST LIFECYCLE", s_h1))
    story.append(Paragraph("5.1 What MVT means", s_h2))
    story.append(make_table([
        [th("LAYER"), th("RESPONSIBILITY"), th("PROJECT FILES")],
        [tdb("Model"), td("Defines database tables, ForeignKey links, ordering, and venue conflict validation."), td("timetable/models.py")],
        [tdb("View"), td("Handles HTTP GET/POST requests, applies filters, checks login, saves/deletes data."), td("timetable/views.py, timetable/urls.py, timetable/forms.py")],
        [tdb("Template"), td("Renders HTML pages using Django Template Language and mobile-responsive CSS."), td("timetable/templates/timetable/*.html")],
    ], [70, 265, 164]))

    story.append(callout(
        "EXAMINER QUESTION: WHO ACTS AS THE CONTROLLER IN DJANGO?",
        "In classic MVC, a Controller routes requests. In Django's MVT, <b>Django's URL dispatcher</b> (<b>urls.py</b>) combined with the framework "
        "acts as the router, sending each request to the matching Python <b>View</b> function, which coordinates Forms and Models before rendering a <b>Template</b>."
    ))

    story.append(Paragraph("5.2 Eight stages of a request", s_h2))
    story.append(make_table([
        [th("STAGE"), th("WHAT HAPPENS")],
        [tdb("1. Browser request"), td("Student or admin opens <b>/</b>, <b>/?department=1&amp;level=200</b>, or submits <b>POST /add/</b>.")],
        [tdb("2. WSGI & Middleware"), td("Request enters <b>wsgi.py</b> and passes Security, WhiteNoise, Session, CSRF, Auth, and Messages middleware.")],
        [tdb("3. URL routing"), td("Root <b>urls.py</b> delegates to <b>timetable/urls.py</b>, matching the URL to a view function.")],
        [tdb("4. View function"), td("For example, <b>timetable_list()</b> reads query parameters or <b>entry_create()</b> checks <b>@login_required</b>.")],
        [tdb("5. Form & Model validation"), td("On POST, <b>TimetableEntryForm.is_valid()</b> invokes <b>TimetableEntry.clean()</b> to verify times and check venue clashes.")],
        [tdb("6. ORM & SQLite"), td("Django ORM translates queries into SQL against <b>db.sqlite3</b> (using <b>select_related</b> for fast joins).")],
        [tdb("7. Response generation"), td("View either renders HTML (<b>render()</b>) or redirects cleanly after a successful POST save/delete.")],
        [tdb("8. Browser presentation"), td("Browser displays the styled weekly timetable, error banner, or confirmation message.")],
    ], [125, 374]))

    story.append(Paragraph("5.3 Tracing a filter request vs. a save request", s_h2))
    story.append(Paragraph(
        "<b>Filtering (GET):</b> When a student chooses Department = 1 and Level = 200 and clicks Filter, the form sends <b>GET /?department=1&amp;level=200</b>. "
        "<b>timetable_list()</b> chains <b>entries.filter(department_id=1).filter(level='200')</b>, sorts entries by weekday order (Monday–Friday) and <b>start_time</b>, "
        "and groups them into the dictionary <b>timetable_by_day</b>.<br/>"
        "<b>Saving (POST):</b> When an admin submits <b>/add/</b>, <b>entry_create()</b> binds <b>POST</b> data to <b>TimetableEntryForm</b>. "
        "Calling <b>form.is_valid()</b> triggers <b>TimetableEntry.clean()</b>. If a venue conflict is found, validation fails and the form re-renders with the red conflict error without touching the database.",
        s_body
    ))

    # =========================================================================
    # SECTION 6: DATABASE DESIGN AND RELATIONSHIPS
    # =========================================================================
    story.append(Paragraph("6. DATABASE DESIGN AND RELATIONSHIPS", s_h1))
    story.append(Paragraph("6.1 The three database tables", s_h2))
    story.append(make_table([
        [th("MODEL / TABLE"), th("FIELDS"), th("PURPOSE AND RELATIONSHIPS")],
        [tdb("Department"), td("id, name, code"), td("Stores academic departments (e.g. Computer Science, CSC). Both <b>name</b> and <b>code</b> are unique.")],
        [tdb("Venue"), td("id, name, capacity"), td("Stores lecture halls/labs (e.g. Lecture Theatre A, capacity 120). <b>name</b> is unique.")],
        [tdb("TimetableEntry"), td("id, course_code, course_title, department (FK), level, venue (FK), day, start_time, end_time"), td("Stores each scheduled lecture, linking via ForeignKey to one Department and one Venue, with <b>day</b> limited to Monday–Friday and <b>level</b> 100–500.")],
    ], [95, 155, 249]))

    story.append(Paragraph("6.2 Relationships in plain language", s_h2))
    for r in [
        "One <b>Department</b> can have many <b>TimetableEntry</b> classes; each class belongs to one Department (One-to-Many via <b>ForeignKey</b>).",
        "One <b>Venue</b> can host many <b>TimetableEntry</b> classes across the week; each class takes place in one Venue (One-to-Many via <b>ForeignKey</b>).",
        "Both ForeignKeys use <b>on_delete=models.CASCADE</b>, meaning removing an obsolete Department or Venue cleans up dependent slots without leaving orphaned rows.",
    ]:
        story.append(Paragraph(f"&bull; {r}", s_bullet))

    story.append(Paragraph("6.3 Why separate Department and Venue models?", s_h2))
    story.append(Paragraph(
        "If Venue were a plain text box instead of a <b>ForeignKey</b> to a <b>Venue</b> table, an administrator could type <i>'LT 1'</i> once "
        "and <i>'Lecture Theatre 1'</i> the next time. Those two strings wouldn't match in database equality checks, allowing a hidden double-booking! "
        "Normalizing <b>Department</b> and <b>Venue</b> into separate tables guarantees consistent dropdown options, reliable filtering, and exact clash detection.",
        s_body
    ))

    story.append(Paragraph("6.4 Database constraints and validation rules", s_h2))
    story.append(make_table([
        [th("RULE / CONSTRAINT"), th("WHERE DEFINED"), th("WHAT IT PREVENTS")],
        [tdb("Department name & code unique"), td("Field <b>unique=True</b>"), td("Duplicate department names or short codes.")],
        [tdb("Venue name unique"), td("Field <b>unique=True</b>"), td("Duplicate lecture hall records.")],
        [tdb("Controlled Day & Level choices"), td("<b>DAY_CHOICES</b> / <b>LEVEL_CHOICES</b>"), td("Invalid weekdays (like Saturday/Sunday) or invalid level strings.")],
        [tdb("Start before End time"), td("<b>TimetableEntry.clean()</b>"), td("Saving an entry where <b>start_time &gt;= end_time</b> (zero or negative duration).")],
        [tdb("Venue time-overlap block"), td("<b>TimetableEntry.clean()</b> + <b>full_clean()</b> in <b>save()</b>"), td("Assigning two classes to the same venue on the same day at overlapping times.")],
    ], [140, 155, 204]))

    story.append(callout(
        "TERMINOLOGY PRECISION",
        "Be accurate when asked: <b>Department.name</b>, <b>Department.code</b>, and <b>Venue.name</b> use database-level <b>unique=True</b> constraints, "
        "while time-range overlap prevention is enforced in Python via Django model validation (<b>TimetableEntry.clean()</b> triggered automatically inside <b>save()</b> via <b>self.full_clean()</b>)."
    ))

    # =========================================================================
    # SECTION 7: BUSINESS LOGIC, VALIDATION AND USER INTERFACE
    # =========================================================================
    story.append(Paragraph("7. BUSINESS LOGIC, CONFLICT VALIDATION AND USER INTERFACE", s_h1))
    story.append(Paragraph("7.1 The Venue Conflict-Prevention Formula", s_h2))
    story.append(Paragraph(
        "Two classes on the same <b>day</b> in the same <b>venue</b> overlap if and only if the existing class starts before the new class ends "
        "<b>AND</b> the existing class ends after the new class starts:",
        s_body
    ))
    story.append(Preformatted(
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
    )""",
        s_code
    ))

    story.append(Paragraph("7.2 Truth table & worked examples (Existing slot: Monday 09:00 AM – 11:00 AM in Venue A)", s_h2))
    story.append(make_table([
        [th("ATTEMPTED NEW SLOT"), th("existing.start < new.end"), th("existing.end > new.start"), th("RESULT")],
        [td("09:00 – 11:00 (Exact match)"), td("09:00 &lt; 11:00 (True)"), td("11:00 &gt; 09:00 (True)"), tdb("BLOCKED (Clash)")],
        [td("10:00 – 12:00 (Starts inside)"), td("09:00 &lt; 12:00 (True)"), td("11:00 &gt; 10:00 (True)"), tdb("BLOCKED (Clash)")],
        [td("08:00 – 09:30 (Ends inside)"), td("09:00 &lt; 09:30 (True)"), td("11:00 &gt; 08:00 (True)"), tdb("BLOCKED (Clash)")],
        [td("08:00 – 12:00 (Engulfs slot)"), td("09:00 &lt; 12:00 (True)"), td("11:00 &gt; 08:00 (True)"), tdb("BLOCKED (Clash)")],
        [td("11:00 – 13:00 (Back-to-back)"), td("09:00 &lt; 13:00 (True)"), td("11:00 &gt; 11:00 (False)"), Paragraph("<b><font color='#0E7C66'>ALLOWED</font></b>", s_td)],
        [td("07:00 – 09:00 (Ends at start)"), td("09:00 &lt; 09:00 (False)"), td("11:00 &gt; 07:00 (True)"), Paragraph("<b><font color='#0E7C66'>ALLOWED</font></b>", s_td)],
        [td("09:00 – 11:00 (Venue B / Tue)"), td("Different venue or day"), td("Not matched by filter()"), Paragraph("<b><font color='#0E7C66'>ALLOWED</font></b>", s_td)],
    ], [140, 125, 130, 104]))

    story.append(Paragraph("7.3 Crucial edge cases handled", s_h2))
    for e in [
        "<b>Self-exclusion on edits (<code>if self.pk: conflicts = conflicts.exclude(pk=self.pk)</code>):</b> When an admin edits an existing class (for example changing the course title or adjusting duration), excluding its own primary key stops it from conflicting with itself.",
        "<b>Global enforcement (<code>full_clean()</code> in <code>save()</code>):</b> Django's <code>Model.save()</code> does not automatically run <code>clean()</code> on direct ORM calls. Overriding <code>save()</code> to call <code>self.full_clean()</code> guarantees conflict protection across web forms, Django Admin, seed scripts, and unit tests.",
        "<b>Chronological ordering in views:</b> Because weekday strings do not sort alphabetically (Friday would come before Monday), <code>timetable_list</code> sorts entries in Python using <code>WEEKDAYS.index(e.day)</code> and <code>e.start_time</code> before grouping into Monday–Friday.",
    ]:
        story.append(Paragraph(f"&bull; {e}", s_bullet))

    story.append(Paragraph("7.4 Templates, forms, and mobile-responsive CSS", s_h2))
    story.append(Paragraph(
        "All five HTML templates inherit from <b>base.html</b>, which sets <code>&lt;meta name='viewport' content='width=device-width, initial-scale=1.0'&gt;</code> "
        "and defines clean CSS variables and responsive breakpoints (<code>@media (max-width: 680px)</code> / <code>780px</code> / <code>960px</code>). "
        "On wide screens, editions show tables, multi-column grids, Kanban boards, or sidebars; on mobile phones, columns stack cleanly and tables turn into labeled card rows so there is zero horizontal scrolling. "
        "<code>TimetableEntryForm</code> renders native HTML5 <code>type='time'</code> inputs so mobile browsers open their native clock pickers.",
        s_body
    ))

    # =========================================================================
    # SECTION 8: FUNCTIONAL WORKFLOWS AND LIVE DEMONSTRATION
    # =========================================================================
    story.append(Paragraph("8. FUNCTIONAL WORKFLOWS AND LIVE DEMONSTRATION", s_h1))
    story.append(Paragraph("8.1 Recommended demonstration order (5 minutes)", s_h2))
    story.append(make_table([
        [th("STEP"), th("ACTION TO PERFORM"), th("WHAT TO EXPLAIN / PROVE")],
        [tdb("1. Open timetable"), td("Open the live Vercel URL or <b>http://127.0.0.1:8000/</b>."), td("Show the Monday–Friday weekly layout displaying Course Code, Title, Venue, Day, and Time.")],
        [tdb("2. Show mobile layout"), td("Narrow the browser window (or open on your phone)."), td("Prove the UI automatically adapts into clean single-column mobile cards with no cut-off text.")],
        [tdb("3. Filter by Dept/Level"), td("Select a Department and Level, click <b>Filter</b>, then click <b>Reset</b>."), td("Demonstrate GET filtering (<b>/?department=1&amp;level=200</b>) isolating a student's exact classes.")],
        [tdb("4. Admin login"), td("Click <b>Admin Login</b> and sign in with your edition's credentials."), td("Point out that Edit and Delete controls only appear after authentication (<b>@login_required</b>).")],
        [tdb("5. Trigger venue clash"), td("Click <b>+ Add Class</b>; pick Monday and an occupied venue at an overlapping time (e.g. 08:30–09:30 over 08:00–10:00)."), td("Show the red <b>Scheduling Conflict</b> error blocking the save without corrupting the database.")],
        [tdb("6. Book valid slot"), td("Change the time to a free slot (e.g. starting right when the prior class ends, 10:00–12:00) and save."), td("Prove back-to-back classes are allowed and the new class immediately appears under Monday.")],
        [tdb("7. Edit & Delete"), td("Click <b>Edit</b> on the test entry to update its title, then click <b>Delete</b> and confirm."), td("Verify self-edit doesn't self-clash and deletion uses a safe POST confirmation page.")],
        [tdb("8. Django Admin"), td("Open <b>/admin/</b> in a new tab."), td("Show Departments, Venues, and Timetable Entries manageable in Django's built-in admin console.")],
    ], [95, 200, 204]))

    story.append(Paragraph("8.2 Demonstration setup commands (local laptop backup)", s_h2))
    story.append(Preformatted(
"""# 1. Enter your assigned project folder (e.g. boysle or person1_timetable..person13_timetable)
cd c:\\Users\\HP\\boysle

# 2. Apply migrations and populate sample data (already done, safe to re-run)
python manage.py migrate
python manage.py seed_data

# 3. Run automated unit tests to verify conflict & filter logic
python manage.py test timetable

# 4. Start the local development server
python manage.py runserver""",
        s_code
    ))

    story.append(callout(
        "BEFORE THE PANEL ARRIVES",
        "Test your live Vercel URL and your local <b>runserver</b> command 15 minutes before the defense. "
        "Note one occupied Monday 8:00–10:00 AM venue in your edition so you can deliberately trigger the conflict alert smoothly without guessing.",
        warn=True
    ))

    story.append(Paragraph("8.3 Demo recovery plan", s_h2))
    for rec in [
        "If Wi-Fi drops at the venue, switch immediately to your local server at <b>http://127.0.0.1:8000/</b>—every edition works offline.",
        "Keep a second browser tab open on the main timetable page.",
        "If you accidentally delete a sample entry during practice, run <b>python manage.py seed_data</b> locally to restore missing sample classes.",
    ]:
        story.append(Paragraph(f"&bull; {rec}", s_bullet))

    # =========================================================================
    # SECTION 9: THE 14 PROJECT EDITIONS
    # =========================================================================
    story.append(Paragraph("9. THE 14 TIMETABLE EDITIONS (MAIN + PERSONS 1 TO 13)", s_h1))
    story.append(Paragraph(
        "This workspace contains the original <b>boysle</b> project plus 13 standalone editions (<b>person1_timetable</b> through <b>person13_timetable</b>). "
        "All 14 editions share the same backend architecture and venue conflict rules while demonstrating 14 distinct institutions, datasets, admin accounts, and mobile-responsive layouts.",
        s_body
    ))

    s_ed = ParagraphStyle("ED", parent=styles["Normal"], fontName="Helvetica", fontSize=7.4, leading=10.5, textColor=SLATE)
    s_edb = ParagraphStyle("EDB", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=7.4, leading=10.5, textColor=NAVY)
    ed = lambda t: Paragraph(t, s_ed)
    edb = lambda t: Paragraph(t, s_edb)

    editions_rows = [
        [th("FOLDER"), th("INSTITUTION"), th("LIVE VERCEL URL"), th("ADMIN LOGIN"), th("DISTINCT UI LAYOUT & THEME")],
        [edb("boysle (root)"), ed("Boysle Timetable"), ed("boysle.vercel.app"), ed("admin / admin123"), ed("Classic Blue — Minimal responsive table")],
        [edb("person1_timetable"), ed("Beacon College"), ed("person1timetable.vercel.app"), ed("admin1 / password123"), ed("Emerald — Bordered responsive table")],
        [edb("person2_timetable"), ed("Apex Engineering"), ed("person2timetable.vercel.app"), ed("admin2 / password123"), ed("Crimson — Left-accented list rows")],
        [edb("person3_timetable"), ed("Horizon Business"), ed("person3timetable.vercel.app"), ed("admin3 / password123"), ed("Indigo — Compact card rows")],
        [edb("person4_timetable"), ed("Nova Health"), ed("person4timetable.vercel.app"), ed("admin4 / password123"), ed("Teal — Weekday filter tabs (All | Mon..Fri)")],
        [edb("person5_timetable"), ed("Crestview Law"), ed("person5timetable.vercel.app"), ed("admin5 / password123"), ed("Warm Amber — 2-column day grid")],
        [edb("person6_timetable"), ed("Summit Arch."), ed("person6timetable.vercel.app"), ed("admin6 / password123"), ed("Charcoal & Terracotta — Sidebar + Vertical timeline")],
        [edb("person7_timetable"), ed("Sterling Sciences"), ed("person7timetable.vercel.app"), ed("admin7 / password123"), ed("Ocean Blue — 5-col Mon–Fri Kanban board")],
        [edb("person8_timetable"), ed("Greenfield Agric"), ed("person8timetable.vercel.app"), ed("admin8 / password123"), ed("Olive Green — Collapsible &lt;details&gt; accordions")],
        [edb("person9_timetable"), ed("Meridian Edu."), ed("person9timetable.vercel.app"), ed("admin9 / password123"), ed("Deep Plum — Centered magazine column")],
        [edb("person10_timetable"), ed("Pacific Maritime"), ed("person10timetable.vercel.app"), ed("admin10 / password123"), ed("Deep Navy — Zebra-striped ledger")],
        [edb("person11_timetable"), ed("Rosewood Arts"), ed("person11timetable.vercel.app"), ed("admin11 / password123"), ed("Warm Rose — 3-column class tile grid")],
        [edb("person12_timetable"), ed("Vanguard AI"), ed("person12timetable.vercel.app"), ed("admin12 / password123"), ed("Slate & Emerald — Monospace dev sheet")],
        [edb("person13_timetable"), ed("Veridian Health"), ed("person13timetable.vercel.app"), ed("admin13 / password123"), ed("Sage Green — Jump pills + 2-line rows")],
    ]
    story.append(make_table(editions_rows, [86, 72, 126, 86, 129]))

    story.append(callout(
        "MAIN ENGINEERING POINT",
        "Because Django separates presentation (templates & CSS) from data and validation logic (models & views), "
        "all 14 editions maintain identical conflict-prevention guarantees while delivering completely different user interfaces."
    ))

    # =========================================================================
    # SECTION 10: SECURITY, DATA INTEGRITY AND PERFORMANCE
    # =========================================================================
    story.append(Paragraph("10. SECURITY, DATA INTEGRITY AND PERFORMANCE", s_h1))
    story.append(Paragraph("10.1 Security controls implemented", s_h2))
    story.append(make_table([
        [th("CONTROL AREA"), th("IMPLEMENTATION"), th("PLAIN-ENGLISH EXPLANATION")],
        [tdb("Authentication"), td("<b>@login_required(login_url='timetable:login')</b>"), td("Students can view/filter freely, but Add, Edit, and Delete routes redirect unauthenticated users to login.")],
        [tdb("CSRF protection"), td("<b>CsrfViewMiddleware</b> + <b>{% csrf_token %}</b>"), td("Blocks malicious external websites from submitting forged Add/Edit/Delete requests using an admin's session.")],
        [tdb("Safe HTTP methods"), td("GET for reads/filters; POST for mutations"), td("Filtering uses safe GET links; deleting requires an explicit POST form submission (never a plain GET link).")],
        [tdb("SQL injection defense"), td("Django ORM parameterised queries"), td("User search/filter inputs are passed as parameters rather than concatenated into raw SQL strings.")],
        [tdb("XSS protection"), td("Django template auto-escaping"), td("Course titles or codes containing HTML characters are rendered safely as text, not executed as scripts.")],
        [tdb("Clickjacking protection"), td("<b>XFrameOptionsMiddleware</b>"), td("Prevents the timetable or admin forms from being embedded inside a deceptive external iframe.")],
    ], [105, 175, 219]))

    story.append(Paragraph("10.2 Data integrity and query optimisation", s_h2))
    story.append(Paragraph(
        "&bull; <b>Model-level validation everywhere:</b> Calling <b>self.full_clean()</b> inside <b>TimetableEntry.save()</b> guarantees no corrupted or conflicting schedule can enter the database.<br/>"
        "&bull; <b>Avoiding N+1 queries:</b> In <b>timetable_list()</b>, <b>TimetableEntry.objects.select_related('department', 'venue')</b> executes a SQL JOIN so reading <code>entry.department.name</code> and <code>entry.venue.name</code> in the template requires one database query instead of dozens.",
        s_body
    ))

    story.append(Paragraph("10.3 Configuration honesty for defense", s_h2))
    story.append(Paragraph(
        "In the current demonstration configuration (<b>settings.py</b>), <b>DEBUG = True</b>, <b>ALLOWED_HOSTS = ['*']</b>, and a static <b>SECRET_KEY</b> are set "
        "for smooth local/Vercel demonstration. If asked about production hardening, state honestly that before real institutional deployment, "
        "you would set <b>DEBUG = False</b>, load <b>SECRET_KEY</b> from environment variables, restrict <b>ALLOWED_HOSTS</b>, and enable HTTPS cookies.",
        s_body
    ))

    # =========================================================================
    # SECTION 11: TESTING, LOCAL SETUP AND DEPLOYMENT
    # =========================================================================
    story.append(Paragraph("11. TESTING, LOCAL SETUP AND VERCEL DEPLOYMENT", s_h1))
    story.append(Paragraph("11.1 Automated tests", s_h2))
    story.append(Paragraph(
        "Django's test runner creates an isolated temporary database so tests never alter your real data. "
        "In the main <b>boysle/timetable/tests.py</b> suite, 17 automated test methods verify every core rule:",
        s_body
    ))
    story.append(make_table([
        [th("TEST GROUP (boysle/timetable/tests.py)"), th("WHAT IT VERIFIES")],
        [tdb("Exact & partial overlap tests (4 tests)"), td("Blocks exact same time/venue, starting inside an existing slot, ending inside an existing slot, and engulfing an existing slot.")],
        [tdb("Allowed non-conflict tests (3 tests)"), td("Allows back-to-back adjacent slots (11:00 right after 9:00–11:00), same time in a different venue, and same venue on a different day.")],
        [tdb("Time order & self-update tests (2 tests)"), td("Rejects <b>start_time &gt;= end_time</b> and verifies editing an existing class does not conflict with itself.")],
        [tdb("View & filter tests (5 tests)"), td("Verifies <b>/</b> returns HTTP 200 and tests filtering by Department alone, Level alone, and Department + Level combined.")],
        [tdb("Admin CRUD tests (3 tests)"), td("Logs in as superuser and verifies adding, editing, and deleting entries via the web views.")],
    ], [185, 314]))
    story.append(Paragraph("Each standalone edition (<b>person1_timetable</b> through <b>person13_timetable</b>) also includes its own <b>tests.py</b> verifying conflict rejection, filtering, and HTTP 200 rendering.", s_body))

    story.append(Paragraph("11.2 Vercel deployment architecture", s_h2))
    story.append(Paragraph(
        "Each folder contains <b>vercel.json</b> routing all traffic to <b>wsgi.py</b> (which exports <code>app = application</code>), "
        "<b>requirements.txt</b> (<code>Django</code> and <code>whitenoise</code>), and pre-collected <b>staticfiles/</b>. "
        "When <b>VERCEL</b> is detected in environment variables, <b>settings.py</b> copies the bundled <b>db.sqlite3</b> into <b>/tmp/db.sqlite3</b> so serverless functions can write login sessions and demo edits.",
        s_body
    ))

    story.append(callout(
        "IMPORTANT DEPLOYMENT LIMITATION — DO NOT OVERLOOK",
        "Serverless <b>/tmp/db.sqlite3</b> storage on Vercel is <b>ephemeral</b> (temporary). Any new classes added online may reset when the serverless container recycles or redeploys. "
        "Present the Vercel deployment as a live interactive demo, and explain that real multi-semester university deployment should use a managed PostgreSQL database (such as Neon or Supabase).",
        warn=True
    ))

    story.append(Paragraph("11.3 Future improvements", s_h2))
    for imp in [
        "<b>Lecturer clash prevention:</b> Add a <b>Lecturer</b> model and validate that one lecturer cannot be assigned two venues simultaneously.",
        "<b>Student course registration / personalization:</b> Let students log in and save only their registered courses.",
        "<b>Export options:</b> Generate printable PDF timetables and iCalendar (<code>.ics</code>) feeds for Google/Apple Calendar.",
        "<b>Persistent cloud database & environment secrets:</b> Migrate from SQLite to managed PostgreSQL with <code>DEBUG = False</code>.",
    ]:
        story.append(Paragraph(f"&bull; {imp}", s_bullet))

    # =========================================================================
    # SECTION 12: PRESENTATION SCRIPT AND TRANSITIONS
    # =========================================================================
    story.append(Paragraph("12. PRESENTATION SCRIPT AND TRANSITION PHRASES", s_h1))
    story.append(Paragraph("12.1 Suggested opening (about 60–90 seconds)", s_h2))
    story.append(script_box(
        "OPENING SCRIPT",
        "\"Good morning, respected members of the panel. My project is a <b>Class Timetable Web Application</b> built with Python and Django. "
        "It solves the everyday problems of static paper and spreadsheet timetables—specifically double-booked lecture halls, cluttered multi-department schedules, and poor readability on mobile phones.<br/><br/>"
        "The application gives students a clean, mobile-responsive Monday-to-Friday timetable showing each class's course code, course title, lecture venue, day, and time, with instant filtering by department or academic level. "
        "For administrators, it provides secure login access to add, edit, and delete entries through simple web forms or Django's built-in Admin dashboard—backed by an automated conflict-prevention engine that blocks overlapping venue bookings. "
        "I will briefly explain the architecture and database, then demonstrate the system live.\""
    ))

    story.append(Paragraph("12.2 Explaining architecture & database", s_h2))
    story.append(script_box(
        "SUGGESTED ARCHITECTURE & DATABASE EXPLANATION",
        "\"The application follows Django's Model–View–Template (MVT) pattern. In <b>models.py</b>, we normalize data into three connected tables: "
        "<b>Department</b>, <b>Venue</b>, and <b>TimetableEntry</b>. Using ForeignKeys prevents spelling mismatches in venue names. "
        "Inside <b>TimetableEntry.clean()</b>, we run a strict time-interval overlap query whenever an entry is saved—blocking any two classes from sharing a venue at overlapping times on the same day.\""
    ))

    story.append(Paragraph("12.3 Suggested closing", s_h2))
    story.append(script_box(
        "CLOSING SCRIPT",
        "\"In conclusion, this project delivers all five requirements of Question 1 in a clean, mobile-responsive Django application. "
        "Its key strengths are separation of concerns, strict model-level venue conflict prevention, automated unit test verification, and zero-bloat accessibility on mobile phones. "
        "Its current limitations—single-admin authentication, venue-only clash checking, and ephemeral <code>/tmp</code> SQLite on serverless demos—are clear candidates for Version 2 using managed PostgreSQL and lecturer clash rules. Thank you.\""
    ))

    story.append(Paragraph("12.4 Useful transition phrases", s_h2))
    story.append(make_table([
        [th("WHEN MOVING TO..."), th("YOU CAN SAY...")],
        [tdb("Problem to solution"), td("\"To eliminate those venue clashes and cluttered sheets, we built a centralized Django portal.\"")],
        [tdb("Architecture to database"), td("\"Now that we have seen how requests flow through MVT, let us look at the three database tables.\"")],
        [tdb("Database to demonstration"), td("\"With the overlap rule in place, I will now show how the application handles both valid and conflicting bookings live.\"")],
        [tdb("Demo to limitations"), td("\"Testing confirms the core rules work; I will also note the current scope boundaries and next improvements.\"")],
    ], [140, 359]))

    # =========================================================================
    # SECTION 13: EXAMINER QUESTION BANK (30 QUESTIONS)
    # =========================================================================
    story.append(Paragraph("13. EXAMINER QUESTION BANK (30 QUESTIONS & ANSWERS)", s_h1))
    story.append(Paragraph("Understand the reasoning behind each answer and point directly to the file or live screen during your defense.", s_body))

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
        story.append(KeepTogether([Paragraph(q, s_qa_q), Paragraph(f"<b>Suggested answer:</b> {a}", s_qa_a)]))

    # =========================================================================
    # SECTION 14: FINAL PREPARATION AND DEMONSTRATION CHECKLIST
    # =========================================================================
    story.append(Paragraph("14. FINAL PREPARATION AND DEMONSTRATION CHECKLIST", s_h1))
    story.append(Paragraph("Complete this checklist before entering the defense room. You are ready when you can demonstrate every item and explain it in your own words.", s_body))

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
            "I can filter by Department & Level, log in, trigger a live Venue Conflict alert, and save an adjacent slot.",
            "I can open /admin/ and show how Departments and Venues are managed.",
        ]),
        ("Quality and limitations", [
            "I can run python manage.py test timetable and explain what the automated tests check.",
            "I can state honestly that current limitations include venue-only clashes, dev DEBUG=True settings, and ephemeral /tmp SQLite on Vercel.",
        ]),
    ]
    for sec_title, items in check_sections:
        story.append(Paragraph(sec_title, s_h2))
        for it in items:
            story.append(Paragraph(f"<font name='Courier'>[ ]</font> &nbsp;{it}", s_bullet))

    story.append(callout(
        "A USEFUL ANSWER STRUCTURE",
        "1. Give the <b>direct answer</b> first (Yes / No / In models.py). &nbsp;2. Explain the <b>reason</b> briefly. &nbsp;3. Connect it to a <b>real example or file</b> in your project."
    ))

    # =========================================================================
    # SECTION 15: QUICK REVISION SHEET AND GLOSSARY
    # =========================================================================
    story.append(Paragraph("15. QUICK REVISION SHEET AND GLOSSARY", s_h1))
    story.append(Paragraph("15.1 Facts to remember", s_h2))
    story.append(make_table([
        [th("TOPIC"), th("QUICK REFERENCE")],
        [tdb("Framework & Language"), td("Django (Python)")],
        [tdb("Database"), td("SQLite 3 (<b>db.sqlite3</b> locally; <b>/tmp/db.sqlite3</b> on Vercel)")],
        [tdb("Architecture"), td("Model–View–Template (MVT)")],
        [tdb("Database models"), td("<b>Department</b>, <b>Venue</b>, <b>TimetableEntry</b>")],
        [tdb("Schedule span & levels"), td("Monday–Friday; Levels 100, 200, 300, 400, 500")],
        [tdb("Conflict condition"), td("Same <b>venue</b> &amp; <b>day</b>, and <b>existing.start &lt; new.end</b> AND <b>existing.end &gt; new.start</b>")],
        [tdb("Self-edit safeguard"), td("<b>conflicts.exclude(pk=self.pk)</b> inside <b>clean()</b>; <b>full_clean()</b> called in <b>save()</b>")],
        [tdb("Access control"), td("Public read/filter; <b>@login_required</b> + CSRF on Add/Edit/Delete; <b>/admin/</b> for superusers")],
        [tdb("Templates"), td("5 HTML templates inheriting from <b>base.html</b> with mobile-responsive CSS")],
        [tdb("Total project editions"), td("14 standalone editions: Main <b>boysle</b> + <b>person1_timetable</b> to <b>person13_timetable</b>")],
    ], [140, 359]))

    story.append(Paragraph("15.2 Glossary", s_h2))
    story.append(make_table([
        [th("TERM"), th("PLAIN MEANING")],
        [tdb("MVT"), td("Model–View–Template: Django's separation of data rules, request handling, and HTML presentation.")],
        [tdb("ORM"), td("Object-Relational Mapper: lets Python code read/write database tables as objects instead of raw SQL.")],
        [tdb("ForeignKey"), td("A link connecting each TimetableEntry row to a specific Department and Venue row.")],
        [tdb("Migration"), td("A versioned file that creates or updates database tables to match models.py.")],
        [tdb("ValidationError"), td("An error raised by clean() that stops saving invalid/conflicting data and displays a message.")],
        [tdb("Strict Inequality"), td("Using &lt; and &gt; (not &le; or &ge;) so back-to-back classes like 9–11 and 11–13 do not clash.")],
        [tdb("select_related()"), td("ORM method that joins ForeignKey tables in one SQL query to prevent slow N+1 queries.")],
        [tdb("CSRF"), td("Cross-Site Request Forgery: blocked by Django's {% csrf_token %} on all POST forms.")],
        [tdb("XSS"), td("Cross-Site Scripting: blocked by Django templates automatically escaping HTML characters.")],
        [tdb("WSGI"), td("Web Server Gateway Interface: standard bridge connecting Python/Django to web servers and Vercel.")],
        [tdb("WhiteNoise"), td("Package serving collected static CSS/JS files directly from Django without a separate file server.")],
        [tdb("Ephemeral storage"), td("Temporary /tmp disk on serverless hosts like Vercel that resets on container restarts.")],
    ], [115, 384]))

    story.append(callout(
        "FINAL NOTE",
        "A strong defense is not about reciting long definitions. It is about showing that you understand the scheduling conflict problem, "
        "can trace how data moves from the browser through Django's clean() check to SQLite, can demonstrate the working app smoothly, "
        "and can speak honestly about current scope and future improvements."
    ))

    doc.build(story, canvasmaker=HandbookCanvas)
    print(f"Successfully built Master Defense Preparation Handbook at: {OUT_PATH}")


if __name__ == "__main__":
    build_handbook()
