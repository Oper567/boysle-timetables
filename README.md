# Student Class Timetable Web Application (Django)

A clean, modern, and simple Django web application designed for students to view their weekly class timetable and administrators to manage class schedules without venue conflicts.

---

## 📌 Features Aligned with Question 1 Requirements

| Requirement | Implementation Details |
| :--- | :--- |
| **a. Weekly Timetable (Mon - Fri)** | Organizes and presents all classes grouped by weekday from **Monday through Friday** in an intuitive, responsive timetable. |
| **b. Course & Class Details** | Displays **Course Code**, **Course Title**, **Lecture Venue**, **Day of the Week**, and **Start/End Time** for every scheduled class. |
| **c. Administrator Management** | Administrators can **Add**, **Edit**, and **Delete** timetable entries both via the built-in **Django Admin (`/admin/`)** and directly through the web portal interface (`/add/`, `/<id>/edit/`, `/<id>/delete/`). |
| **d. Conflict Prevention** | Real-time validation algorithm in `TimetableEntry.clean()` prevents two classes from being scheduled in the **same venue on the same day during overlapping hours**: `(start_time < existing.end_time AND end_time > existing.start_time)`. |
| **e. Filtering by Department or Level** | Instant dropdown filters allow students to filter the timetable by **Department** (e.g. Computer Science, Electrical Engineering) and/or **Academic Level** (100 to 500 Level), plus optional Day and keyword search. |

---

## 🛠️ Quick Start Guide

### 1. Requirements
- Python 3.10+
- Django 5.x / 6.x

### 2. Setup & Database Initialization
All migrations and sample data are pre-configured. To re-run or inspect:
```bash
# Apply database migrations
python manage.py migrate

# Seed sample departments, venues, classes, and admin user
python manage.py seed_data
```

### 3. Run the Development Server
```bash
python manage.py runserver
```
Open your browser and navigate to:
👉 **`http://127.0.0.1:8000/`**

---

## 🔐 Administrator Access

A default administrator account has been created:
- **Username:** `admin`
- **Password:** `admin123`

You can sign in using:
1. **The Web Portal Login:** `http://127.0.0.1:8000/login/` (adds quick Edit & Delete buttons next to each class and unlocks the "Add Entry" form)
2. **The Django Admin Panel:** `http://127.0.0.1:8000/admin/` (full administrative dashboard)

---

## 🧪 Automated Unit Tests

A comprehensive test suite of **17 unit tests** verifies:
- Venue scheduling conflict prevention (exact overlap, partial overlap, engulfing overlap)
- Safe adjacent time slots (e.g. 9:00-11:00 and 11:00-13:00 allowed)
- Different venue / different day safety
- Invalid time ranges (end time before start time)
- Self-update non-collision
- Department and Level filtering
- Web views and Admin CRUD actions

Run tests with:
```bash
python manage.py test timetable
```

---

## 📁 Project Structure

```text
boysle/
│
├── manage.py                          # Django CLI utility
├── db.sqlite3                         # SQLite database with sample data
├── README.md                          # Documentation and instructions
│
├── timetable_system/                  # Project configuration
│   ├── settings.py                    # Installed apps & database settings
│   ├── urls.py                        # Root URL router
│   └── wsgi.py
│
└── timetable/                         # Timetable application
    ├── admin.py                       # Django Admin configuration & filters
    ├── forms.py                       # TimetableEntryModelForm with HTML5 time pickers
    ├── models.py                      # Department, Venue, TimetableEntry + Conflict checks
    ├── views.py                       # Timetable list, filter logic, Admin CRUD views
    ├── urls.py                        # App route handlers
    ├── tests.py                       # 17 automated tests for conflicts, filters, CRUD
    ├── management/commands/
    │   └── seed_data.py               # Sample data generator
    └── templates/timetable/
        ├── base.html                  # Base layout with Bootstrap 5
        ├── timetable_list.html        # Weekly Mon-Fri timetable & filter bar
        ├── timetable_form.html        # Add / Edit class form with conflict warnings
        ├── timetable_confirm_delete.html # Deletion confirmation
        └── login.html                 # Admin login form
```

---

## 💡 How Scheduling Conflict Prevention Works

In `timetable/models.py`, the `clean()` method implements the standard interval-overlap logic:

```python
conflicts = TimetableEntry.objects.filter(
    venue=self.venue,
    day=self.day,
    start_time__lt=self.end_time,
    end_time__gt=self.start_time,
)
if self.pk:
    conflicts = conflicts.exclude(pk=self.pk)

if conflicts.exists():
    raise ValidationError(...)
```

Because `full_clean()` is invoked on `save()`, conflicts are strictly blocked everywhere:
- In the Django Admin interface
- In the Web Add/Edit forms
- In automated scripts or direct ORM calls
