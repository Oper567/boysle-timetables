# Django Class Timetable Project: Complete Beginner-to-Defense Crash Course

> **Goal:** Take you from **zero Django experience** to being able to confidently explain, run, modify, demonstrate, and defend this entire web application in front of any lecturer or examination panel.
> **Estimated Study Time:** 45–60 minutes (read once, run the 5 practice steps, take the 10-question quiz).

---

## Course Roadmap

1. **Module 1:** How Websites & Web Apps Actually Work (Plain English)
2. **Module 2:** The Only 6 Python Concepts Used in This Project
3. **Module 3:** How Django Works — Project Structure & The MVT Pattern
4. **Module 4:** Line-by-Line Walkthrough of Our Actual Timetable Code
5. **Module 5:** Essential Terminal Commands & 15-Minute Hands-On Lab
6. **Module 6:** How Hosting on Vercel Works
7. **Module 7:** Defense Playbook — Pitch, Live Demo Script, 15 Examiner Q&As & Self-Check Quiz

---

## Module 1: How Web Applications Work (Zero Jargon)

Before touching Django, understand what happens every time you visit a website:

```text
[ Student's Browser ]  ---- 1. HTTP Request ("Show 200 Level CSC classes") ---->  [ Django Server (Python) ]
                                                                                           |
                                                                               2. Queries Database (SQLite)
                                                                                           |
[ Student's Browser ]  <--- 3. HTTP Response (Clean HTML Timetable Page) ------  [ Django Server (Python) ]
```

Every web app has **3 layers**:
1. **Frontend (HTML + CSS):** What the user sees and clicks in Chrome/Safari (tables, buttons, filter dropdowns, error alerts).
2. **Backend (Python + Django):** The brain running on the server. It decides what data to fetch, checks if a user is an admin, and **stops venue scheduling conflicts**.
3. **Database (`db.sqlite3`):** The permanent filing cabinet storing all departments, lecture halls, user logins, and scheduled classes.

### The Restaurant Analogy (Great for Defense!)
- **Browser / Template (HTML)** = The **Dining Table & Menu** (what the guest sees).
- **URLs (`urls.py`)** = The **Receptionist** who directs requests to the right staff member.
- **Views (`views.py`)** = The **Waiter** who takes the guest's order (e.g., "Filter by Computer Science"), gets the food from the kitchen, and brings back the plated HTML page.
- **Models (`models.py`)** = The **Kitchen & Chef's Rules** (knows the ingredients and rejects impossible orders like booking one room for two classes at the same time).
- **Database (`db.sqlite3`)** = The **Pantry** where all ingredients (records) are stored permanently.

---

## Module 2: The Only 6 Python Concepts Used in This Project

You do **not** need to memorize all of Python. Our timetable app only uses 6 basic building blocks:

### 1. Variables (Storing a Value)
```python
WEEKDAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
```
A variable is just a labeled box holding data.

### 2. Lists & Tuples (Ordered Collections)
```python
DAY_CHOICES = [
    ('Monday', 'Monday'),
    ('Tuesday', 'Tuesday'),
]
```
Square brackets `[...]` make a **list**. Parentheses `(...)` make a **tuple** (a fixed pair: what gets saved in the database vs. what gets displayed to the user).

### 3. Dictionaries (Key → Value Pairs)
```python
timetable_by_day = {
    'Monday': [class1, class2],
    'Tuesday': [class3],
}
```
Curly braces `{key: value}` map each weekday name to the list of classes happening on that day.

### 4. Functions (`def`) — Reusable Actions
```python
def timetable_list(request):
    ...
    return render(request, 'timetable/timetable_list.html', context)
```
Every page in Django is powered by a Python function (called a **view**) that receives a `request` and returns an HTML page.

### 5. Classes (`class`) — Blueprints for Database Tables
```python
class Venue(models.Model):
    name = models.CharField(max_length=100, unique=True)
    capacity = models.PositiveIntegerField(blank=True, null=True)
```
In Django, each `class` inheriting from `models.Model` automatically becomes a **database table**, and each attribute (`name`, `capacity`) becomes a **column**.

### 6. Conditionals (`if`) & Loops (`for`)
```python
if department_id:
    entries = entries.filter(department_id=department_id)
```
"If the student selected a department, narrow down the list of classes to only that department."

---

## Module 3: How Django Works — Project Structure & MVT

Django follows the **MVT (Model – View – Template)** architecture:
- **M — Model (`models.py`):** Defines the database tables and business rules (like conflict prevention).
- **V — View (`views.py`):** Handles user requests, filters data, checks login permissions, and passes data to templates.
- **T — Template (`templates/timetable/*.html`):** Displays the data cleanly in HTML + CSS.

### Project vs. App (Common Examiner Question!)
- **Project (`timetable_system/`):** The whole website container — holds global configuration (`settings.py`) and root routes (`urls.py`).
- **App (`timetable/`):** A focused feature module inside the project that handles everything related to class timetables.

### Complete Map of Every Important File

| File | Plain-English Job |
| :--- | :--- |
| `manage.py` | Remote control for Django (`runserver`, `migrate`, `test`, `seed_data`). |
| `timetable_system/settings.py` | Global settings: registered apps, database path (`db.sqlite3`), static files (`whitenoise`). |
| `timetable_system/urls.py` | Master router: sends `/admin/` to Django Admin and everything else to `timetable/urls.py`. |
| `timetable/models.py` | Creates `Department`, `Venue`, and `TimetableEntry` tables + **conflict prevention logic**. |
| `timetable/views.py` | Logic for viewing/filtering the timetable, plus Admin Add, Edit, Delete, Login, Logout. |
| `timetable/forms.py` | Turns `TimetableEntry` into a web form with `<input type="time">` pickers. |
| `timetable/urls.py` | Connects URLs (`/`, `/add/`, `/1/edit/`, `/1/delete/`, `/login/`) to functions in `views.py`. |
| `timetable/admin.py` | Registers models into Django's built-in `/admin/` dashboard with filters and search. |
| `timetable/templates/timetable/` | HTML files: `base.html` (shared layout & CSS), `timetable_list.html`, `timetable_form.html`, `timetable_confirm_delete.html`, `login.html`. |
| `timetable/tests.py` | Automated tests proving conflict detection, filtering, and admin actions work without bugs. |
| `db.sqlite3` | The actual SQLite database file holding all saved data. |

### Trace One Real Click: What Happens When a Student Filters by "Computer Science" + "200 Level"?
1. Student selects **Computer Science** and **200 Level** and clicks **Filter**.
2. Browser sends a `GET` request to `/?department=1&level=200`.
3. `timetable_system/urls.py` forwards `/` to `timetable/urls.py`, which calls `views.timetable_list(request)`.
4. `timetable_list` reads `request.GET.get('department')` (`"1"`) and `request.GET.get('level')` (`"200"`).
5. Django queries SQLite: `TimetableEntry.objects.filter(department_id=1, level='200')`.
6. The view groups matching classes into Monday–Friday buckets (`timetable_by_day`).
7. `render()` injects those buckets into `timetable_list.html` and sends back clean HTML to the browser.

---

## Module 4: Line-by-Line Walkthrough of Our Actual Code

### 4.1 Database Design (`timetable/models.py`)
We use **3 normalized tables** connected by **Foreign Keys**:

```text
+------------------+       +-------------------------+       +------------------+
|    Department    |       |     TimetableEntry      |       |      Venue       |
+------------------+       +-------------------------+       +------------------+
| id (PK)          |<------| department_id (FK)      |       | id (PK)          |
| name             |       | venue_id (FK)           |------>| name             |
| code             |       | course_code             |       | capacity         |
+------------------+       | course_title            |       +------------------+
                           | level (100..500)        |
                           | day (Monday..Friday)    |
                           | start_time              |
                           | end_time                |
                           +-------------------------+
```

**Why separate `Department` and `Venue` tables instead of plain text fields?**
- **Prevents typos!** If someone typed `"LT 1"` once and `"Lecture Theatre 1"` another time, conflict checking and filtering would fail. Using a `ForeignKey` guarantees consistent, clean dropdown choices.
- `on_delete=models.CASCADE` means if a Department or Venue is deleted, its linked timetable entries are cleanly removed too so there are no broken records.

---

### 4.2 THE STAR FEATURE: Venue Conflict Prevention (`clean()` in `models.py`)

This is the **#1 code block examiners will ask you to explain**. Memorize how simple and smart it is:

```python
def clean(self):
    super().clean()
    if self.start_time and self.end_time:
        # Rule 1: End time cannot be before or equal to start time
        if self.start_time >= self.end_time:
            raise ValidationError({'end_time': "End time must be strictly after start time."})

        # Rule 2: Check for overlapping classes in the SAME venue on the SAME day
        if hasattr(self, 'venue') and self.venue_id and self.day:
            conflicts = TimetableEntry.objects.filter(
                venue=self.venue,
                day=self.day,
                start_time__lt=self.end_time,   # existing starts BEFORE new ends
                end_time__gt=self.start_time,   # existing ends AFTER new starts
            )
            if self.pk:
                conflicts = conflicts.exclude(pk=self.pk)  # don't clash with self when editing!

            if conflicts.exists():
                c = conflicts.first()
                raise ValidationError(f"Scheduling Conflict: Venue '{self.venue.name}' is already assigned...")
```

#### Why Does `existing.start < new.end AND existing.end > new.start` Catch EVERY Overlap?
Suppose an existing class is booked **9:00 AM – 11:00 AM** in **LT A on Monday**:

| New Class Attempt | `existing.start < new.end`? | `existing.end > new.start`? | Result |
| :--- | :--- | :--- | :--- |
| **9:00 – 11:00** (Exact match) | `9:00 < 11:00` (True) | `11:00 > 9:00` (True) | **BLOCKED (Conflict!)** |
| **10:00 – 12:00** (Starts during) | `9:00 < 12:00` (True) | `11:00 > 10:00` (True) | **BLOCKED (Conflict!)** |
| **8:00 – 9:30** (Ends during) | `9:00 < 9:30` (True) | `11:00 > 8:00` (True) | **BLOCKED (Conflict!)** |
| **8:00 – 12:00** (Engulfs existing) | `9:00 < 12:00` (True) | `11:00 > 8:00` (True) | **BLOCKED (Conflict!)** |
| **11:00 – 13:00** (Back-to-back!) | `9:00 < 13:00` (True) | `11:00 > 11:00` (**False!**) | **ALLOWED (No overlap!)** |
| **7:00 – 9:00** (Ends right before) | `9:00 < 9:00` (**False!**) | `11:00 > 7:00` (True) | **ALLOWED (No overlap!)** |

**Two Extra Safety Details to Mention for Bonus Marks:**
1. **`if self.pk: conflicts = conflicts.exclude(pk=self.pk)`** — When an admin *edits* an existing class (say, fixing a typo in the course title), `self.pk` is its database ID. Excluding `self.pk` stops the entry from triggering a false conflict with itself!
2. **`self.full_clean()` inside `save()`** — Because we call `self.full_clean()` inside `save()`, conflict prevention works **everywhere**: the Web Add/Edit form, the Django Admin panel, AND direct Python scripts.

---

### 4.3 Views & Security (`timetable/views.py`)

- **Public View (`timetable_list`):** No login required. Anyone (students) can view Monday–Friday classes and filter by Department and Level.
- **Protected Admin Views (`entry_create`, `entry_edit`, `entry_delete`):** Decorated with `@login_required(login_url='timetable:login')`. If a non-logged-in student visits `/add/` or `/1/delete/`, Django automatically redirects them to `/login/`.
- **GET vs. POST:**
  - `GET` asks the server for a page (e.g., loading the blank form or filtering the timetable).
  - `POST` sends data to modify the database (e.g., submitting a new class or deleting one). Every `POST` form includes `{% csrf_token %}` to block Cross-Site Request Forgery attacks.
- **`select_related('department', 'venue')`:** Performance optimization that joins Department and Venue in a single SQL query instead of running dozens of separate database lookups.

---

### 4.4 Templates & Mobile-Responsive UI (`templates/timetable/`)

- **Template Inheritance (`base.html`):** All pages start with `{% extends "timetable/base.html" %}`. This keeps the header, footer, alerts, and CSS in ONE place so we never repeat code (DRY = *Don't Repeat Yourself*).
- **Django Template Tags:**
  - `{{ entry.course_code }}` prints a variable.
  - `{% for entry in day_entries %}` loops through classes.
  - `{% if user.is_authenticated %}` shows Edit/Delete buttons **only** to logged-in administrators.
- **Simple, Clean Mobile Responsiveness (Pure CSS):**
  - `<meta name="viewport" content="width=device-width, initial-scale=1.0">` tells phones to scale properly.
  - CSS `@media (max-width: 680px)` stacks filter dropdowns vertically and converts desktop tables/grids into clean, readable single-column mobile cards with **zero horizontal scrolling** and **zero external CSS frameworks** (works even completely offline!).

---

## Module 5: Essential Commands & 15-Minute Hands-On Lab

### The 6 Commands You Should Know

| Command | What It Does |
| :--- | :--- |
| `python manage.py runserver` | Starts the local web server at `http://127.0.0.1:8000/`. |
| `python manage.py makemigrations` | Detects changes you made in `models.py` and writes a migration blueprint. |
| `python manage.py migrate` | Applies migrations to create/update tables in `db.sqlite3`. |
| `python manage.py seed_data` | Our custom command that creates the admin account, sample departments, venues, and classes. |
| `python manage.py test timetable` | Runs automated tests in a temporary test database to verify conflict detection & filtering. |
| `python manage.py createsuperuser` | Creates a new administrator account interactively. |

### 15-Minute Practice Lab (Do This Before Your Defense!)
1. **Launch locally:** Open PowerShell, run `cd c:\Users\HP\boysle` (or your assigned `personX_timetable` folder), then `python manage.py runserver`. Open `http://127.0.0.1:8000/`.
2. **Test Filtering:** Pick a Department and a Level, click **Filter**, observe the URL change (`/?department=1&level=200`), then click **Reset**.
3. **Log In as Admin:** Click **Admin Login**, sign in (`admin` / `admin123`, or `admin1`–`admin5` / `password123`). Notice **Edit** and **Delete** buttons appear next to every class!
4. **Trigger a Real Venue Conflict:** Click **+ Add Class**, pick **Monday**, choose a venue that already has an 8:00–10:00 AM class, enter **08:30** to **09:30**, and click Save. Watch the red conflict error block it!
5. **Run Automated Tests:** Press `Ctrl+C` in PowerShell to stop the server (or open a new terminal) and run `python manage.py test timetable`. Watch all tests print `OK`!

---

## Module 6: How Vercel Deployment Works (Simple Explanation)

If an examiner asks *"How did you host a Python/Django app live on Vercel?"*, here is the crisp 4-point explanation:
1. **`vercel.json`:** Tells Vercel to run our Django app via `@vercel/python` and route all incoming web traffic to `wsgi.py`.
2. **`wsgi.py` (`app = application`):** WSGI is the standard bridge between web servers and Python/Django. Vercel looks for the variable named `app`.
3. **`requirements.txt` + `whitenoise`:** Lists `Django` and `whitenoise`. WhiteNoise allows Django itself to serve static CSS/JS files (including Django Admin styling) cleanly on serverless hosting.
4. **SQLite in `/tmp` (`settings.py`):** Vercel's code directory is read-only at runtime, so when `VERCEL` environment variable is detected, `settings.py` copies the pre-seeded `db.sqlite3` into `/tmp/db.sqlite3` so logins and form edits work smoothly during demos. *(For large multi-campus production deployments, you would point `DATABASES` to a managed PostgreSQL database like Neon or Supabase without changing any app code.)*

---

## Module 7: Complete Defense Playbook

### 1. Your 60-Second Opening Pitch
> *"Good day, sir/ma. I built a Class Timetable Web Application using Python and Django. It solves the everyday problem of timetable confusion and double-booked lecture halls. Students can view the full Monday-to-Friday class schedule on both desktop and mobile phones, displaying each course's code, title, venue, day, and time, and filter instantly by department or level. Administrators can log in to add, edit, or delete entries through either our simple web forms or the built-in Django Admin panel. Most importantly, our backend enforces an automated venue conflict-prevention algorithm that blocks any overlapping bookings in the same lecture hall."*

### 2. Your 5-Step Live Demo Choreography
1. **Show the Public Timetable** (Monday–Friday, clean mobile-responsive design — even resize the browser window or open it on your phone via the live Vercel URL!).
2. **Filter by Department & Level** — show how fast a student finds only their classes, then click **Reset**.
3. **Log In as Administrator** — show Edit/Delete buttons appearing and explain `@login_required` protection.
4. **Trigger a Live Venue Clash** — deliberately try to book an occupied venue at an overlapping time on Monday -> show the red **Scheduling Conflict** error message! Then change the time to a free slot (e.g., right after the previous class ends) and watch it save cleanly.
5. **Open `/admin/`** — show the Django Admin dashboard where staff can also manage Departments, Venues, and Timetable Entries.

### 3. Top 15 Examiner Questions & Winning Short Answers

1. **Q: Why did you choose Django over Ruby on Rails or plain PHP?**
   *A:* Django follows a "batteries-included" philosophy—it gives us a built-in Admin panel, authentication system, ORM, and built-in security (CSRF and SQL injection protection) out of the box, keeping the project clean and maintainable.

2. **Q: Show me the exact code that prevents two classes from using the same venue at the same time.**
   *A:* Open `timetable/models.py` and point to `clean()`. Explain: *"We filter `TimetableEntry` for the same `venue` and `day` where `start_time < self.end_time` and `end_time > self.start_time`. If any match exists, we raise a `ValidationError`."*

3. **Q: What if one class is 8:00–10:00 AM and the next is 10:00–12:00 PM in the same room?**
   *A:* It is allowed! Because we use strict less-than (`__lt`) and strict greater-than (`__gt`), `10:00 > 10:00` is False—so back-to-back lectures never trigger a false clash.

4. **Q: What if an admin edits an existing class without changing the time—won't it clash with itself?**
   *A:* No, because `if self.pk: conflicts = conflicts.exclude(pk=self.pk)` excludes the current record's primary key during updates.

5. **Q: What if someone enters an end time earlier than the start time (e.g. 2:00 PM to 1:00 PM)?**
   *A:* `clean()` checks `if self.start_time >= self.end_time:` first and rejects it with a clear field error.

6. **Q: What is a ForeignKey, and where did you use it?**
   *A:* A ForeignKey creates a many-to-one link between tables. Each `TimetableEntry` links via ForeignKey to one `Department` and one `Venue`. That avoids duplicate text typos and lets us filter and detect venue clashes reliably.

7. **Q: What is a Django Migration?**
   *A:* A migration is Django's version-controlled blueprint that translates Python classes in `models.py` into SQL `CREATE TABLE` / `ALTER TABLE` commands inside the database.

8. **Q: How do you stop regular students from editing or deleting the timetable?**
   *A:* Every create, edit, and delete view has the `@login_required` decorator, and the Edit/Delete buttons in HTML are wrapped in `{% if user.is_authenticated %}`. Only logged-in admins can modify data.

9. **Q: What is `{% csrf_token %}` in your HTML forms?**
   *A:* Cross-Site Request Forgery token. Django inserts a secret per-session token in every `POST` form and verifies it on submission so malicious external websites cannot forge requests on an admin's behalf.

10. **Q: How does filtering by department and level work behind the scenes?**
    *A:* The filter form uses `method="get"`, sending `?department=...&level=...` in the URL. In `views.py`, we read `request.GET.get('department')` and `request.GET.get('level')` and chain Django ORM `.filter()` calls before rendering the page.

11. **Q: Why did you write pure CSS instead of relying on heavy third-party libraries?**
    *A:* To keep the app lightweight, fast, easy to maintain, and 100% functional even offline. A single responsive CSS block with `@media (max-width: 680px)` makes tables and grids adapt seamlessly to smartphones.

12. **Q: Can an admin add a brand-new Department or Venue without touching code?**
    *A:* Yes! They simply open `/admin/`, add a new Department or Venue record, and it immediately appears in the filter dropdowns and Add Entry form.

13. **Q: How did you verify your application works properly?**
    *A:* We wrote automated unit tests in `timetable/tests.py` testing exact overlaps, partial overlaps, adjacent slots, invalid times, department/level filtering, and admin CRUD actions via `python manage.py test timetable`.

14. **Q: What database does this use, and can it scale to a real university?**
    *A:* It uses SQLite (`db.sqlite3`) for simplicity and portability. Because Django's ORM abstracts SQL queries, switching to PostgreSQL or MySQL only requires updating the `DATABASES` dictionary in `settings.py`.

15. **Q: What improvements could be added in Version 2?**
    *A:* (1) Lecturer conflict detection (preventing a lecturer from being scheduled in two venues at once), (2) Export to PDF/iCalendar, and (3) Email/SMS notifications when a lecture time or venue changes.

---

### 4. Quick Self-Check Quiz (Test Yourself Before Defense!)

Try answering without scrolling up, then check the key below:

1. What does **MVT** stand for in Django?
2. Which file holds the **venue conflict prevention** logic?
3. What HTTP method does the **Filter** form use (`GET` or `POST`)? What about the **Add Class** form?
4. Why does `clean()` include `conflicts = conflicts.exclude(pk=self.pk)`?
5. Will a class from 10:00–12:00 conflict with an existing class from 8:00–10:00 in the same hall?
6. Which decorator stops unauthenticated users from opening `/add/`?
7. What two commands create and apply database tables after editing `models.py`?
8. What tag protects Django `POST` forms against forged cross-site requests?
9. What package allows Django to serve admin CSS static files on Vercel?
10. What command runs all automated unit tests?

**Answer Key:**
1. **Model – View – Template**
2. `timetable/models.py` (inside `TimetableEntry.clean()`)
3. Filter uses **`GET`** (safe read, visible in URL); Add Class uses **`POST`** (modifies database).
4. So editing an existing entry doesn't clash with itself.
5. **No** — strict `<` and `>` allow back-to-back classes.
6. `@login_required`
7. `python manage.py makemigrations` and `python manage.py migrate`
8. `{% csrf_token %}`
9. `whitenoise`
10. `python manage.py test timetable`
