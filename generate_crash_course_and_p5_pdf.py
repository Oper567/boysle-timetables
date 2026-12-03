import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, HRFlowable, Preformatted
)
from reportlab.pdfgen import canvas

BASE_DIR = r"c:\Users\HP\boysle"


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
            self.drawString(50, 804, getattr(self, 'header_title', "DJANGO TIMETABLE — BEGINNER TO DEFENSE CRASH COURSE"))
            self.setStrokeColor(colors.HexColor("#cbd5e1"))
            self.setLineWidth(0.5)
            self.line(50, 797, 545, 797)

        self.setStrokeColor(colors.HexColor("#cbd5e1"))
        self.setLineWidth(0.5)
        self.line(50, 44, 545, 44)
        self.drawString(50, 31, getattr(self, 'footer_title', "Complete Beginner-to-Defense Study Manual • Django Timetable Project"))
        self.drawRightString(545, 31, f"Page {self._pageNumber} of {page_count}")
        self.restoreState()


def build_crash_course_pdf():
    out_path = os.path.join(BASE_DIR, "Django_Beginner_to_Defense_Crash_Course.pdf")
    doc = SimpleDocTemplate(out_path, pagesize=A4, leftMargin=50, rightMargin=50, topMargin=52, bottomMargin=54)
    styles = getSampleStyleSheet()

    primary = colors.HexColor("#1e3a8a")
    teal = colors.HexColor("#0f766e")
    dark = colors.HexColor("#1e293b")
    muted = colors.HexColor("#475569")

    s_title = ParagraphStyle('T', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=21, leading=25, textColor=primary, spaceAfter=6)
    s_sub = ParagraphStyle('Sub', parent=styles['Normal'], fontName='Helvetica', fontSize=10.5, leading=14.5, textColor=muted, spaceAfter=12)
    s_h1 = ParagraphStyle('H1', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=13.5, leading=17, textColor=primary, spaceBefore=13, spaceAfter=5, keepWithNext=True)
    s_h2 = ParagraphStyle('H2', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=10.5, leading=14, textColor=teal, spaceBefore=8, spaceAfter=3, keepWithNext=True)
    s_body = ParagraphStyle('B', parent=styles['Normal'], fontName='Helvetica', fontSize=9, leading=13, textColor=dark, spaceAfter=5)
    s_quote = ParagraphStyle('Q', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=8.8, leading=12.8, textColor=colors.HexColor("#065f46"), spaceAfter=4)
    s_code = ParagraphStyle('C', parent=styles['Normal'], fontName='Courier', fontSize=7.8, leading=10.8, textColor=colors.HexColor("#0f172a"), backColor=colors.HexColor("#f1f5f9"), leftIndent=6, rightIndent=6, spaceBefore=3, spaceAfter=6)
    s_qa_q = ParagraphStyle('QQ', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.2, leading=13, textColor=primary, spaceBefore=6, spaceAfter=1, keepWithNext=True)
    s_qa_a = ParagraphStyle('QA', parent=styles['Normal'], fontName='Helvetica', fontSize=8.7, leading=12.4, textColor=dark, leftIndent=10, spaceAfter=4)

    def make_table(rows, widths, header_color=primary):
        t = Table(rows, colWidths=widths)
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), header_color),
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
            ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f8fafc")]),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('TOPPADDING', (0,0), (-1,-1), 5),
            ('BOTTOMPADDING', (0,0), (-1,-1), 5),
            ('LEFTPADDING', (0,0), (-1,-1), 6),
            ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ]))
        return t

    th = lambda txt: Paragraph(f"<b>{txt}</b>", ParagraphStyle('TH', fontName='Helvetica-Bold', fontSize=8, textColor=colors.white))
    td = lambda txt: Paragraph(txt, ParagraphStyle('TD', fontName='Helvetica', fontSize=8, leading=11.5, textColor=dark))
    tdb = lambda txt: Paragraph(f"<b>{txt}</b>", ParagraphStyle('TDB', fontName='Helvetica-Bold', fontSize=8, leading=11.5, textColor=primary))

    story = []

    # Cover Header
    story.append(Paragraph("<b>COMPLETE CRASH COURSE • ZERO TO DEFENSE READY</b>", ParagraphStyle('Tag', fontName='Helvetica-Bold', fontSize=9, textColor=teal)))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceBefore=4, spaceAfter=10))
    story.append(Paragraph("Django Class Timetable Project:<br/>Beginner-to-Defense Crash Course", s_title))
    story.append(Paragraph("A 45-minute plain-English handbook covering web fundamentals, Python basics, Django MVT, our exact venue conflict algorithm, Vercel hosting, live demo choreography, 15 examiner Q&As, and a self-check quiz.", s_sub))

    # Module 1
    story.append(Paragraph("Module 1: How Web Applications Work (Plain English)", s_h1))
    story.append(Paragraph("Every time a student opens our timetable, three layers work together: <b>1. Frontend (HTML + CSS)</b> draws the page in the browser; <b>2. Backend (Python + Django)</b> processes filters, checks admin login, and blocks venue clashes; <b>3. Database (SQLite)</b> stores departments, venues, users, and classes permanently.", s_body))
    story.append(make_table([
        [th("Django Part"), th("Restaurant Analogy"), th("What It Does in Our Timetable App")],
        [tdb("Template (HTML/CSS)"), td("Menu & Dining Table"), td("What students see: weekday schedule, filter dropdowns, error banners.")],
        [tdb("URLs (urls.py)"), td("Receptionist"), td("Routes / to the timetable, /add/ to the Add form, /admin/ to Django Admin.")],
        [tdb("View (views.py)"), td("The Waiter"), td("Reads chosen Department/Level, asks the database, and returns HTML.")],
        [tdb("Model (models.py)"), td("Head Chef & Kitchen Rules"), td("Defines tables AND rejects invalid bookings (like double-booked rooms).")],
        [tdb("SQLite (db.sqlite3)"), td("Storage Pantry"), td("Saves all records permanently on disk.")],
    ], [115, 115, 265], teal))

    # Module 2
    story.append(Paragraph("Module 2: The Only 6 Python Concepts Used in This Project", s_h1))
    story.append(Paragraph("You do not need to know all of Python to defend this project. Only 6 simple building blocks appear in our code:", s_body))
    story.append(make_table([
        [th("Python Concept"), th("Real Example From Our Project"), th("Plain-English Meaning")],
        [tdb("1. Variable"), td("<code>WEEKDAYS = ['Monday', ...]</code>"), td("A named label storing data.")],
        [tdb("2. List & Tuple"), td("<code>('100', '100 Level')</code>"), td("Ordered values: saved code vs display label.")],
        [tdb("3. Dictionary"), td("<code>{'Monday': [class1, class2]}</code>"), td("Maps each day name to its list of classes.")],
        [tdb("4. Function (def)"), td("<code>def timetable_list(request):</code>"), td("Reusable action that handles one web page.")],
        [tdb("5. Class (class)"), td("<code>class Venue(models.Model):</code>"), td("Blueprint that Django turns into a DB table.")],
        [tdb("6. if / for"), td("<code>if level: entries = entries.filter(...)</code>"), td("Makes decisions and repeats over items.")],
    ], [95, 195, 205]))

    # Module 3
    story.append(Paragraph("Module 3: Django MVT & Complete Project File Map", s_h1))
    story.append(Paragraph("<b>Project vs. App:</b> The <b>Project</b> folder (e.g. <code>timetable_system/</code>) holds global settings and main URLs. The <b>App</b> folder (<code>timetable/</code>) contains the actual timetable feature (models, views, forms, templates, tests).", s_body))
    story.append(make_table([
        [th("File Path"), th("Exact Job in This Project")],
        [tdb("manage.py"), td("Command-line tool used to run the server, migrate the database, seed data, and run tests.")],
        [tdb("settings.py"), td("Registers our 'timetable' app, configures SQLite (and /tmp on Vercel), and enables WhiteNoise.")],
        [tdb("urls.py"), td("Maps URLs (/, /add/, /1/edit/, /1/delete/, /login/, /admin/) to view functions.")],
        [tdb("timetable/models.py"), td("Defines Department, Venue, and TimetableEntry tables + the clean() conflict checker.")],
        [tdb("timetable/views.py"), td("Handles filtering, Monday-Friday grouping, login/logout, and @login_required CRUD.")],
        [tdb("timetable/forms.py"), td("Converts TimetableEntry into a web form with native HTML5 time inputs.")],
        [tdb("timetable/admin.py"), td("Configures the built-in Django Admin panel with list columns, search, and filters.")],
        [tdb("templates/timetable/"), td("base.html (shared layout + responsive pure CSS), timetable_list.html, forms, login.")],
        [tdb("timetable/tests.py"), td("Automated test suite verifying clash rejection, adjacent times, filtering, and CRUD.")],
    ], [140, 355]))

    # Module 4
    story.append(Paragraph("Module 4: Inside Our Code — The Venue Conflict Engine", s_h1))
    story.append(Paragraph("<b>1. Normalized Tables (ForeignKeys):</b> We store <code>Department</code> and <code>Venue</code> in separate tables and link <code>TimetableEntry</code> to them via <code>ForeignKey</code>. This stops spelling inconsistencies (like 'LT 1' vs 'LT1') that would break filtering or clash detection.", s_body))
    story.append(Paragraph("<b>2. The Conflict Algorithm (<code>timetable/models.py</code>):</b> Examiners almost always ask to see this block:", s_body))
    story.append(Preformatted(
"""def clean(self):
    if self.start_time >= self.end_time:
        raise ValidationError({'end_time': "End time must be strictly after start time."})
    conflicts = TimetableEntry.objects.filter(
        venue=self.venue, day=self.day,
        start_time__lt=self.end_time,   # existing starts BEFORE new class ends
        end_time__gt=self.start_time,   # existing ends AFTER new class starts
    )
    if self.pk:
        conflicts = conflicts.exclude(pk=self.pk)  # don't clash with self on edit!
    if conflicts.exists():
        raise ValidationError("Scheduling Conflict: Venue is already booked...")""", s_code))

    story.append(Paragraph("<b>How This One Formula Handles Every Case</b> (Assuming existing class is Monday 9:00 AM - 11:00 AM in LT A):", s_body))
    story.append(make_table([
        [th("Attempted Booking"), th("existing.start < new.end"), th("existing.end > new.start"), th("Decision")],
        [td("9:00 - 11:00 (Exact clash)"), td("9:00 < 11:00 (True)"), td("11:00 > 9:00 (True)"), tdb("BLOCKED")],
        [td("10:00 - 12:00 (Starts during)"), td("9:00 < 12:00 (True)"), td("11:00 > 10:00 (True)"), tdb("BLOCKED")],
        [td("8:00 - 9:30 (Ends during)"), td("9:00 < 9:30 (True)"), td("11:00 > 8:00 (True)"), tdb("BLOCKED")],
        [td("8:00 - 12:00 (Engulfs existing)"), td("9:00 < 12:00 (True)"), td("11:00 > 8:00 (True)"), tdb("BLOCKED")],
        [td("11:00 - 13:00 (Back-to-back)"), td("9:00 < 13:00 (True)"), td("11:00 > 11:00 (False)"), Paragraph("<b><font color='#047857'>ALLOWED</font></b>", ParagraphStyle('OK', fontSize=8))],
    ], [140, 125, 130, 100], teal))

    story.append(Paragraph("<b>3. Security & Mobile Responsiveness:</b> All Add/Edit/Delete views use <code>@login_required</code> so students cannot alter records, every POST form uses <code>{% csrf_token %}</code> against forged requests, and clean CSS media queries (<code>@media (max-width: 680px)</code>) automatically adapt desktop tables/grids into single-column cards on phones with zero external library bloat.", s_body))

    # Module 5
    story.append(Paragraph("Module 5: Essential Commands & 15-Minute Hands-On Lab", s_h1))
    story.append(make_table([
        [th("Command"), th("Purpose")],
        [td("<code>python manage.py runserver</code>"), td("Starts the web app locally at http://127.0.0.1:8000/")],
        [td("<code>python manage.py makemigrations</code>"), td("Generates database schema blueprint after editing models.py")],
        [td("<code>python manage.py migrate</code>"), td("Applies blueprints to create/update tables in db.sqlite3")],
        [td("<code>python manage.py seed_data</code>"), td("Populates admin user, departments, venues, and sample classes")],
        [td("<code>python manage.py test timetable</code>"), td("Runs automated unit tests in a clean temporary test database")],
    ], [190, 305]))
    story.append(Paragraph("<b>Practice Routine (Do once before defense):</b> (1) Start server locally or open your Vercel URL; (2) Filter by Department + Level, then Reset; (3) Log in as Admin so Edit/Delete buttons appear; (4) Deliberately book an occupied Monday hall at an overlapping time to witness the red Conflict Alert; (5) Run <code>python manage.py test timetable</code> and confirm OK.", s_body))

    # Module 6
    story.append(Paragraph("Module 6: How Vercel Hosting Works (4 Simple Points)", s_h1))
    story.append(Paragraph("• <b>vercel.json:</b> Instructs Vercel's Python runtime (<code>@vercel/python</code>) to forward all web requests to <code>wsgi.py</code>.<br/>• <b>wsgi.py (<code>app = application</code>):</b> Standard Python web bridge that Vercel executes on each request.<br/>• <b>WhiteNoise:</b> Serves Django Admin's static CSS/JS files directly without needing a separate static server.<br/>• <b>SQLite in /tmp:</b> Vercel's deployment folder is read-only, so on Vercel our <code>settings.py</code> copies pre-seeded <code>db.sqlite3</code> to <code>/tmp/db.sqlite3</code> for live demo writes. For large institutional deployments, changing 3 lines in <code>settings.py</code> switches cleanly to PostgreSQL.", s_body))

    # Module 7
    story.append(Paragraph("Module 7: Defense Playbook — Pitch, Demo & Top 15 Examiner Q&As", s_h1))
    pitch_box = Table([[Paragraph(
        "<b>60-Second Opening Pitch:</b> <i>\"Good day, panel. I built a Class Timetable Web Application using Python and Django. "
        "It solves timetable confusion and double-booked lecture halls. Students can view the full Monday-to-Friday schedule on phones or laptops, "
        "showing course code, title, venue, day, and time, and filter instantly by department or level. Administrators can log in to add, edit, or delete "
        "entries via simple web forms or the Django Admin panel. Most importantly, an automated backend conflict-prevention engine mathematically stops "
        "two classes from being booked in the same venue at overlapping times.\"</i>", s_quote
    )]], colWidths=[495])
    pitch_box.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#ecfdf5")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#a7f3d0")),
        ('TOPPADDING', (0,0), (-1,-1), 8), ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 10), ('RIGHTPADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(pitch_box)
    story.append(Spacer(1, 6))

    qas = [
        ("Q1. Why Django instead of Ruby on Rails or PHP?", "Django is 'batteries-included' — it gives us a ready-made Admin panel, user authentication, ORM, and CSRF/SQL-injection security out of the box."),
        ("Q2. How does your conflict prevention work?", "In models.py clean(), we query TimetableEntry for the same venue and day where existing.start_time < new.end_time AND existing.end_time > new.start_time. If any match exists, Django raises ValidationError and blocks the save."),
        ("Q3. Are back-to-back classes (e.g. 8-10 AM and 10-12 PM) allowed in the same room?", "Yes! Because we use strict less-than and greater-than, 10:00 > 10:00 is False — so adjacent classes never cause false conflicts."),
        ("Q4. What happens when editing an existing entry — won't it clash with itself?", "No. We call conflicts.exclude(pk=self.pk) so an entry never checks against its own saved row."),
        ("Q5. What if someone puts End Time before Start Time?", "clean() explicitly checks if start_time >= end_time and rejects it before checking conflicts."),
        ("Q6. Why call full_clean() inside save()?", "So conflict rules are enforced everywhere — web forms, Django Admin, and direct Python scripts."),
        ("Q7. What is a ForeignKey and why use it?", "It links TimetableEntry to separate Department and Venue tables, eliminating typos and keeping dropdowns and clash detection consistent."),
        ("Q8. What is a Django Migration?", "A versioned Python file that translates model definitions into SQL database table changes."),
        ("Q9. How do you stop students from deleting classes?", "Admin routes are guarded with @login_required, and Edit/Delete buttons only render when user.is_authenticated is True."),
        ("Q10. What is {% csrf_token %}?", "A per-session security token Django verifies on every POST submission to block Cross-Site Request Forgery attacks."),
        ("Q11. Why does the filter form use GET instead of POST?", "Filtering only reads data; GET puts parameters in the URL (?department=1&level=200) so filtered schedules can be refreshed or bookmarked."),
        ("Q12. How is the app mobile responsive?", "Our clean self-contained CSS uses responsive flex/grid layouts and @media (max-width: 680px) to transform tables into stacked mobile cards."),
        ("Q13. Can staff add new departments or halls without editing code?", "Yes — via /admin/, any new Department or Venue immediately appears in forms and filters."),
        ("Q14. How did you verify there are no bugs?", "By running automated unit tests (python manage.py test timetable) covering clash overlaps, adjacent times, filters, and CRUD."),
        ("Q15. What features could be added next?", "Lecturer clash detection, PDF/Calendar timetable export, and student course-registration alerts."),
    ]
    for q, a in qas:
        story.append(KeepTogether([Paragraph(q, s_qa_q), Paragraph(a, s_qa_a)]))

    # Self-check quiz
    story.append(Paragraph("Quick 5-Question Self-Check (Answers at Bottom)", s_h2))
    story.append(Paragraph(
        "1. What does MVT stand for? &nbsp;&nbsp; 2. Which file contains clean()? &nbsp;&nbsp; "
        "3. Why use exclude(pk=self.pk)? &nbsp;&nbsp; 4. Which decorator blocks unauthenticated edits? &nbsp;&nbsp; "
        "5. What command runs automated tests?<br/>"
        "<i><b>Answers:</b> (1) Model-View-Template; (2) timetable/models.py; (3) Prevents self-conflict on edits; (4) @login_required; (5) python manage.py test timetable.</i>",
        s_body
    ))

    c_cls = NumberedCanvas
    c_cls.header_title = "DJANGO TIMETABLE — BEGINNER TO DEFENSE CRASH COURSE"
    c_cls.footer_title = "Complete Beginner-to-Defense Crash Course • Django Timetable Project"
    doc.build(story, canvasmaker=c_cls)
    print(f"Generated Crash Course PDF: {out_path}")


def build_person5_pdf():
    out_path = os.path.join(BASE_DIR, "person5_timetable", "Defense_Guide_Person5.pdf")
    doc = SimpleDocTemplate(out_path, pagesize=A4, leftMargin=54, rightMargin=54, topMargin=54, bottomMargin=54)
    styles = getSampleStyleSheet()

    primary = colors.HexColor("#b45309")
    secondary = colors.HexColor("#92400e")
    dark = colors.HexColor("#1e293b")
    muted = colors.HexColor("#475569")

    s_title = ParagraphStyle('T', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=21, leading=25, textColor=primary, spaceAfter=6)
    s_sub = ParagraphStyle('Sub', parent=styles['Normal'], fontName='Helvetica', fontSize=10.5, leading=14.5, textColor=muted, spaceAfter=12)
    s_h1 = ParagraphStyle('H1', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=13.5, leading=17, textColor=primary, spaceBefore=13, spaceAfter=5, keepWithNext=True)
    s_body = ParagraphStyle('B', parent=styles['Normal'], fontName='Helvetica', fontSize=9, leading=13, textColor=dark, spaceAfter=5)
    s_quote = ParagraphStyle('Q', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=8.8, leading=12.8, textColor=colors.HexColor("#78350f"), spaceAfter=4)

    th = lambda txt: Paragraph(f"<b>{txt}</b>", ParagraphStyle('TH', fontName='Helvetica-Bold', fontSize=8, textColor=colors.white))
    td = lambda txt: Paragraph(txt, ParagraphStyle('TD', fontName='Helvetica', fontSize=8, leading=11.5, textColor=dark))
    tdb = lambda txt: Paragraph(f"<b>{txt}</b>", ParagraphStyle('TDB', fontName='Helvetica-Bold', fontSize=8, leading=11.5, textColor=primary))

    story = []
    story.append(Paragraph("<b>DEFENSE MANUAL • CRESTVIEW LAW & HUMANITIES (PERSON 5)</b>", ParagraphStyle('H', fontName='Helvetica-Bold', fontSize=9.5, textColor=primary)))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary, spaceBefore=4, spaceAfter=10))
    story.append(Paragraph("Crestview Law & Humanities — Timetable Portal", s_title))
    story.append(Paragraph("Minimalist 2-column responsive Django timetable web app with automated venue conflict prevention and dedicated Django Admin.", s_sub))

    story.append(Paragraph("1. Opening Pitch", s_h1))
    box = Table([[Paragraph(
        "<i>\"Good day, panel. Today I present the <b>Crestview Law & Humanities Class Timetable Web Application</b> built with Django. "
        "It gives students in Law, History, English, and Philosophy a super simple, mobile-responsive Monday-to-Friday timetable they can filter "
        "by department or academic level. Administrators sign in with <b>admin5</b> to add, edit, or delete entries, backed by an automatic "
        "conflict-prevention algorithm that prevents double-booking venues such as Moot Court Hall or Humanities Auditorium.\"</i>", s_quote
    )]], colWidths=[487])
    box.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#fffbeb")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#fde68a")),
        ('TOPPADDING', (0,0), (-1,-1), 8), ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 10), ('RIGHTPADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(box)

    story.append(Paragraph("2. Live Demonstration Steps", s_h1))
    story.append(Paragraph(
        "<b>Step 1:</b> Open <b>https://person5timetable.vercel.app</b> (notice the clean 2-column grid on desktop that stacks cleanly on mobile).<br/>"
        "<b>Step 2:</b> Filter by <b>Law</b> and <b>200 Level</b>, click <b>Filter</b>, then click <b>Reset</b>.<br/>"
        "<b>Step 3:</b> Click <b>Admin Login</b> and enter <b>admin5</b> / <b>password123</b>.<br/>"
        "<b>Step 4 (Conflict Proof):</b> Click <b>+ Add Class</b>, choose <b>Monday</b>, <b>Moot Court Hall</b>, and time <b>08:30 AM to 09:30 AM</b> (overlaps LAW 101 8:00-10:00 AM). Show the red Scheduling Conflict error!<br/>"
        "<b>Step 5:</b> Open <b>/admin/</b> to display Crestview's custom Django Admin panel.",
        s_body
    ))

    story.append(Paragraph("3. Quick Reference Cheat Sheet", s_h1))
    t = Table([
        [th("Item"), th("Value"), th("Notes")],
        [tdb("Live Vercel URL"), td("<code>https://person5timetable.vercel.app</code>"), td("Hosted live on Vercel.")],
        [tdb("Admin Panel URL"), td("<code>https://person5timetable.vercel.app/admin/</code>"), td("Crestview Django Admin Console.")],
        [tdb("Admin Credentials"), td("User: <b>admin5</b> | Pass: <b>password123</b>"), td("Pre-configured superuser.")],
        [tdb("Project Folder"), td("<code>person5_timetable</code>"), td("Self-contained Django project.")],
        [tdb("Local Run / Test"), td("<code>python manage.py runserver</code><br/><code>python manage.py test timetable</code>"), td("Run inside person5_timetable.")],
    ], [115, 195, 177])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#fafaf9")]),
        ('TOPPADDING', (0,0), (-1,-1), 5), ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 6), ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t)

    c_cls = NumberedCanvas
    c_cls.header_title = "CRESTVIEW LAW & HUMANITIES — DEFENSE MANUAL"
    c_cls.footer_title = "Person 5 Defense Guide • Built with Django & Hosted on Vercel"
    doc.build(story, canvasmaker=c_cls)
    print(f"Generated Person 5 PDF: {out_path}")


if __name__ == "__main__":
    build_crash_course_pdf()
    build_person5_pdf()
