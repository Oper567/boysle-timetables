import os
import sys
import subprocess

TARGET_DIR = r"c:\Users\HP\boysle\person4_timetable"
PROJ_NAME = "nova_system"
APP_NAME = "timetable"

print(f"Creating project in {TARGET_DIR}...")
os.makedirs(TARGET_DIR, exist_ok=True)

# 1. manage.py
with open(os.path.join(TARGET_DIR, "manage.py"), "w", encoding="utf-8") as f:
    f.write(f'''#!/usr/bin/env python
import os
import sys

def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', '{PROJ_NAME}.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable?"
        ) from exc
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
''')

# 2. requirements.txt
with open(os.path.join(TARGET_DIR, "requirements.txt"), "w", encoding="utf-8") as f:
    f.write("Django\nwhitenoise\n")

# 3. vercel.json
with open(os.path.join(TARGET_DIR, "vercel.json"), "w", encoding="utf-8") as f:
    f.write(f'''{{
  "version": 2,
  "builds": [
    {{
      "src": "{PROJ_NAME}/wsgi.py",
      "use": "@vercel/python",
      "config": {{ "maxLambdaSize": "15mb" }}
    }}
  ],
  "routes": [
    {{
      "src": "/static/(.*)",
      "dest": "/static/$1"
    }},
    {{
      "src": "/(.*)",
      "dest": "{PROJ_NAME}/wsgi.py"
    }}
  ]
}}
''')

# 4. Project package
proj_dir = os.path.join(TARGET_DIR, PROJ_NAME)
os.makedirs(proj_dir, exist_ok=True)

with open(os.path.join(proj_dir, "__init__.py"), "w", encoding="utf-8") as f:
    f.write("")

# wsgi.py
with open(os.path.join(proj_dir, "wsgi.py"), "w", encoding="utf-8") as f:
    f.write(f'''import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', '{PROJ_NAME}.settings')
application = get_wsgi_application()
app = application
''')

# urls.py
with open(os.path.join(proj_dir, "urls.py"), "w", encoding="utf-8") as f:
    f.write(f'''from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "Nova Medical Timetable Administration"
admin.site.site_title = "Nova Admin"
admin.site.index_title = "Health Sciences Timetable Console"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('{APP_NAME}.urls')),
]
''')

# settings.py
with open(os.path.join(proj_dir, "settings.py"), "w", encoding="utf-8") as f:
    f.write(f'''import os
import shutil
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'secret-key-for-person4-nova-timetable'

DEBUG = True

ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    '{APP_NAME}',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = '{PROJ_NAME}.urls'

TEMPLATES = [
    {{
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {{
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        }},
    }},
]

WSGI_APPLICATION = '{PROJ_NAME}.wsgi.application'

# SQLite database: On Vercel, copy to /tmp for write access
if os.environ.get('VERCEL'):
    TMP_DB = Path('/tmp') / 'db.sqlite3'
    ORIG_DB = BASE_DIR / 'db.sqlite3'
    if not TMP_DB.exists() and ORIG_DB.exists():
        shutil.copy2(ORIG_DB, TMP_DB)
    DB_PATH = TMP_DB
else:
    DB_PATH = BASE_DIR / 'db.sqlite3'

DATABASES = {{
    'default': {{
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': DB_PATH,
    }}
}}

AUTH_PASSWORD_VALIDATORS = []

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_STORAGE = 'whitenoise.storage.CompressedStaticFilesStorage'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
''')

# 5. App package
app_dir = os.path.join(TARGET_DIR, APP_NAME)
os.makedirs(app_dir, exist_ok=True)

with open(os.path.join(app_dir, "__init__.py"), "w", encoding="utf-8") as f:
    f.write("")

# apps.py
with open(os.path.join(app_dir, "apps.py"), "w", encoding="utf-8") as f:
    f.write(f'''from django.apps import AppConfig

class TimetableConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = '{APP_NAME}'
    verbose_name = 'Nova Timetable'
''')

# models.py
with open(os.path.join(app_dir, "models.py"), "w", encoding="utf-8") as f:
    f.write('''from django.db import models
from django.core.exceptions import ValidationError


class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=15, unique=True, blank=True, null=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.code})" if self.code else self.name


class Venue(models.Model):
    name = models.CharField(max_length=100, unique=True)
    capacity = models.PositiveIntegerField(blank=True, null=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} (Cap: {self.capacity})" if self.capacity else self.name


class TimetableEntry(models.Model):
    DAY_CHOICES = [
        ('Monday', 'Monday'),
        ('Tuesday', 'Tuesday'),
        ('Wednesday', 'Wednesday'),
        ('Thursday', 'Thursday'),
        ('Friday', 'Friday'),
    ]

    LEVEL_CHOICES = [
        ('100', '100 Level'),
        ('200', '200 Level'),
        ('300', '300 Level'),
        ('400', '400 Level'),
        ('500', '500 Level'),
    ]

    course_code = models.CharField(max_length=20, verbose_name="Course Code")
    course_title = models.CharField(max_length=200, verbose_name="Course Title")
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='entries')
    level = models.CharField(max_length=10, choices=LEVEL_CHOICES)
    venue = models.ForeignKey(Venue, on_delete=models.CASCADE, related_name='entries')
    day = models.CharField(max_length=15, choices=DAY_CHOICES)
    start_time = models.TimeField()
    end_time = models.TimeField()

    class Meta:
        verbose_name = "Timetable Entry"
        verbose_name_plural = "Timetable Entries"
        ordering = ['day', 'start_time']

    def clean(self):
        super().clean()
        if self.start_time and self.end_time:
            if self.start_time >= self.end_time:
                raise ValidationError({'end_time': "End time must be strictly after start time."})

            # Scheduling conflict prevention:
            if hasattr(self, 'venue') and self.venue_id and self.day:
                conflicts = TimetableEntry.objects.filter(
                    venue=self.venue,
                    day=self.day,
                    start_time__lt=self.end_time,
                    end_time__gt=self.start_time,
                )
                if self.pk:
                    conflicts = conflicts.exclude(pk=self.pk)

                if conflicts.exists():
                    c = conflicts.first()
                    raise ValidationError(
                        f"Scheduling Conflict: Venue '{self.venue.name}' is already assigned on {self.day} "
                        f"from {c.start_time.strftime('%I:%M %p')} to {c.end_time.strftime('%I:%M %p')} "
                        f"for {c.course_code} ({c.course_title})."
                    )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.course_code} - {self.day} {self.start_time.strftime('%H:%M')}-{self.end_time.strftime('%H:%M')}"
''')

# admin.py
with open(os.path.join(app_dir, "admin.py"), "w", encoding="utf-8") as f:
    f.write('''from django.contrib import admin
from .models import Department, Venue, TimetableEntry

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'code')
    search_fields = ('name', 'code')

@admin.register(Venue)
class VenueAdmin(admin.ModelAdmin):
    list_display = ('name', 'capacity')
    search_fields = ('name',)

@admin.register(TimetableEntry)
class TimetableEntryAdmin(admin.ModelAdmin):
    list_display = ('course_code', 'course_title', 'department', 'level', 'venue', 'day', 'start_time', 'end_time')
    list_filter = ('department', 'level', 'day', 'venue')
    search_fields = ('course_code', 'course_title', 'venue__name', 'department__name')
    ordering = ('day', 'start_time')
''')

# forms.py
with open(os.path.join(app_dir, "forms.py"), "w", encoding="utf-8") as f:
    f.write('''from django import forms
from .models import TimetableEntry

class TimetableEntryForm(forms.ModelForm):
    class Meta:
        model = TimetableEntry
        fields = ['course_code', 'course_title', 'department', 'level', 'venue', 'day', 'start_time', 'end_time']
        widgets = {
            'course_code': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'e.g. MED 201'}),
            'course_title': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Course Title'}),
            'department': forms.Select(attrs={'class': 'form-select form-select-lg'}),
            'level': forms.Select(attrs={'class': 'form-select form-select-lg'}),
            'venue': forms.Select(attrs={'class': 'form-select form-select-lg'}),
            'day': forms.Select(attrs={'class': 'form-select form-select-lg'}),
            'start_time': forms.TimeInput(attrs={'class': 'form-control form-control-lg', 'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'class': 'form-control form-control-lg', 'type': 'time'}),
        }
''')

# views.py
with open(os.path.join(app_dir, "views.py"), "w", encoding="utf-8") as f:
    f.write('''from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import TimetableEntry, Department, Venue
from .forms import TimetableEntryForm

WEEKDAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']

def timetable_list(request):
    entries = TimetableEntry.objects.select_related('department', 'venue').all()

    department_id = request.GET.get('department', '').strip()
    level = request.GET.get('level', '').strip()
    active_day = request.GET.get('day', '').strip()
    search = request.GET.get('q', '').strip()
    view_mode = request.GET.get('view', 'tabs').strip()  # 'tabs' or 'all'

    if department_id:
        entries = entries.filter(department_id=department_id)
    if level:
        entries = entries.filter(level=level)
    if search:
        entries = entries.filter(
            Q(course_code__icontains=search) |
            Q(course_title__icontains=search) |
            Q(venue__name__icontains=search)
        )

    # Sort
    ordered_entries = sorted(
        entries,
        key=lambda e: (WEEKDAYS.index(e.day) if e.day in WEEKDAYS else 99, e.start_time)
    )

    timetable_by_day = {d: [] for d in WEEKDAYS}
    for entry in ordered_entries:
        if entry.day in timetable_by_day:
            timetable_by_day[entry.day].append(entry)

    # Default active day for tabs layout
    if not active_day or active_day not in WEEKDAYS:
        active_day = 'Monday'

    departments = Department.objects.all()
    levels = TimetableEntry.LEVEL_CHOICES

    # Count per day for badges
    day_counts = {d: len(timetable_by_day[d]) for d in WEEKDAYS}

    return render(request, 'timetable/timetable_list.html', {
        'entries': ordered_entries,
        'timetable_by_day': timetable_by_day,
        'weekdays': WEEKDAYS,
        'active_day': active_day,
        'active_day_entries': timetable_by_day.get(active_day, []),
        'day_counts': day_counts,
        'departments': departments,
        'levels': levels,
        'selected_department': department_id,
        'selected_level': level,
        'search_query': search,
        'view_mode': view_mode,
        'total_count': len(ordered_entries),
        'has_filters': bool(department_id or level or search or request.GET.get('day')),
    })

@login_required(login_url='timetable:login')
def entry_create(request):
    if request.method == 'POST':
        form = TimetableEntryForm(request.POST)
        if form.is_valid():
            entry = form.save()
            messages.success(request, f"Scheduled {entry.course_code} on {entry.day} at {entry.venue.name}!")
            return redirect(f"/#day-{entry.day}")
    else:
        form = TimetableEntryForm()
    return render(request, 'timetable/timetable_form.html', {
        'form': form,
        'title': 'Schedule New Lecture',
        'button_text': 'Confirm & Schedule',
    })

@login_required(login_url='timetable:login')
def entry_edit(request, pk):
    entry = get_object_or_404(TimetableEntry, pk=pk)
    if request.method == 'POST':
        form = TimetableEntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            messages.success(request, f"Updated {entry.course_code} successfully!")
            return redirect('timetable:list')
    else:
        form = TimetableEntryForm(instance=entry)
    return render(request, 'timetable/timetable_form.html', {
        'form': form,
        'title': f'Modify Schedule: {entry.course_code}',
        'button_text': 'Save Changes',
        'entry': entry,
    })

@login_required(login_url='timetable:login')
def entry_delete(request, pk):
    entry = get_object_or_404(TimetableEntry, pk=pk)
    if request.method == 'POST':
        code = entry.course_code
        entry.delete()
        messages.success(request, f"Timetable entry for {code} was removed.")
        return redirect('timetable:list')
    return render(request, 'timetable/timetable_confirm_delete.html', {'entry': entry})

def admin_login(request):
    if request.user.is_authenticated:
        return redirect('timetable:list')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome, {user.username}! Admin permissions granted.")
            return redirect('timetable:list')
        else:
            messages.error(request, "Invalid administrator credentials.")
    else:
        form = AuthenticationForm()
    return render(request, 'timetable/login.html', {'form': form})

def admin_logout(request):
    logout(request)
    messages.info(request, "You have safely signed out.")
    return redirect('timetable:list')
''')

# urls.py
with open(os.path.join(app_dir, "urls.py"), "w", encoding="utf-8") as f:
    f.write('''from django.urls import path
from . import views

app_name = 'timetable'

urlpatterns = [
    path('', views.timetable_list, name='list'),
    path('add/', views.entry_create, name='entry_create'),
    path('<int:pk>/edit/', views.entry_edit, name='entry_edit'),
    path('<int:pk>/delete/', views.entry_delete, name='entry_delete'),
    path('login/', views.admin_login, name='login'),
    path('logout/', views.admin_logout, name='logout'),
]
''')

# tests.py
with open(os.path.join(app_dir, "tests.py"), "w", encoding="utf-8") as f:
    f.write('''from datetime import time
from django.test import TestCase, Client
from django.core.exceptions import ValidationError
from .models import Department, Venue, TimetableEntry

class NovaTimetableTest(TestCase):
    def setUp(self):
        self.dept = Department.objects.create(name="Medicine", code="MED")
        self.venue = Venue.objects.create(name="Anatomy Amphitheatre", capacity=120)
        self.entry = TimetableEntry.objects.create(
            course_code="MED 201",
            course_title="Human Anatomy I",
            department=self.dept,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(9, 0),
            end_time=time(11, 0),
        )

    def test_conflict_prevented(self):
        clash = TimetableEntry(
            course_code="PHA 201",
            course_title="General Pharmacology",
            department=self.dept,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(10, 0),
            end_time=time(12, 0),
        )
        with self.assertRaises(ValidationError):
            clash.clean()
''')

# management commands
cmd_dir = os.path.join(app_dir, "management", "commands")
os.makedirs(cmd_dir, exist_ok=True)
with open(os.path.join(app_dir, "management", "__init__.py"), "w", encoding="utf-8") as f:
    f.write("")
with open(os.path.join(cmd_dir, "__init__.py"), "w", encoding="utf-8") as f:
    f.write("")

# seed_data.py
with open(os.path.join(cmd_dir, "seed_data.py"), "w", encoding="utf-8") as f:
    f.write('''from datetime import time
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from timetable.models import Department, Venue, TimetableEntry

class Command(BaseCommand):
    help = "Seed Nova Medical Timetable sample data"

    def handle(self, *args, **kwargs):
        if not User.objects.filter(username="admin4").exists():
            User.objects.create_superuser("admin4", "admin4@nova.edu", "password123")
            self.stdout.write(self.style.SUCCESS("Created admin user: admin4 / password123"))

        depts_data = [
            ("Medicine & Surgery", "MED"),
            ("Pharmacy & Pharmacology", "PHA"),
            ("Nursing Science", "NUR"),
            ("Medical Laboratory Science", "MLS"),
        ]
        dept_map = {}
        for name, code in depts_data:
            d, _ = Department.objects.get_or_create(name=name, defaults={"code": code})
            dept_map[code] = d

        venues_data = [
            ("Anatomy Amphitheatre", 150),
            ("Clinical Skills Simulation Lab", 60),
            ("Pharmacology Lecture Theatre", 100),
            ("Pathology Seminar Suite", 45),
        ]
        venue_map = {}
        for name, cap in venues_data:
            v, _ = Venue.objects.get_or_create(name=name, defaults={"capacity": cap})
            venue_map[name] = v

        raw_entries = [
            # Monday
            ("MED 101", "Gross Anatomy & Embryology", "MED", "100", "Anatomy Amphitheatre", "Monday", time(8, 0), time(10, 0)),
            ("PHA 201", "Introduction to Pharmacokinetics", "PHA", "200", "Pharmacology Lecture Theatre", "Monday", time(10, 30), time(12, 30)),
            ("NUR 301", "Maternal and Child Health Nursing", "NUR", "300", "Clinical Skills Simulation Lab", "Monday", time(13, 0), time(15, 0)),
            # Tuesday
            ("MLS 202", "Clinical Chemistry & Enzymology", "MLS", "200", "Pathology Seminar Suite", "Tuesday", time(9, 0), time(11, 0)),
            ("MED 301", "Systemic Pathology & Pathophysiology", "MED", "300", "Anatomy Amphitheatre", "Tuesday", time(11, 30), time(13, 30)),
            # Wednesday
            ("PHA 303", "Toxicology & Drug Interaction", "PHA", "300", "Pharmacology Lecture Theatre", "Wednesday", time(8, 30), time(10, 30)),
            ("NUR 201", "Foundations of Clinical Nursing", "NUR", "200", "Clinical Skills Simulation Lab", "Wednesday", time(11, 0), time(13, 0)),
            ("MED 401", "Internal Medicine & Diagnostics", "MED", "400", "Anatomy Amphitheatre", "Wednesday", time(14, 0), time(16, 0)),
            # Thursday
            ("MLS 401", "Medical Microbiology & Parasitology", "MLS", "400", "Pathology Seminar Suite", "Thursday", time(9, 0), time(11, 0)),
            ("PHA 101", "Organic Chemistry for Pharmacists", "PHA", "100", "Pharmacology Lecture Theatre", "Thursday", time(12, 0), time(14, 0)),
            # Friday
            ("MED 205", "Medical Biochemistry & Genetics", "MED", "200", "Anatomy Amphitheatre", "Friday", time(8, 30), time(10, 30)),
            ("NUR 401", "Community Health & Epidemiology", "NUR", "400", "Clinical Skills Simulation Lab", "Friday", time(11, 0), time(13, 0)),
        ]

        count = 0
        for code, title, d_code, lvl, v_name, day, st, et in raw_entries:
            if not TimetableEntry.objects.filter(course_code=code, day=day, start_time=st).exists():
                TimetableEntry.objects.create(
                    course_code=code,
                    course_title=title,
                    department=dept_map[d_code],
                    level=lvl,
                    venue=venue_map[v_name],
                    day=day,
                    start_time=st,
                    end_time=et
                )
                count += 1
        self.stdout.write(self.style.SUCCESS(f"Seeded {count} timetable entries for Nova Medical!"))
''')

# 6. Templates with completely DIFFERENT style & layout!
# Features of this layout:
# - Sleek Dark Slate / Deep Teal & Electric Cyan theme
# - Glassmorphism header & bottom bar
# - Top interactive Horizontal Day Selector (Mon, Tue, Wed, Thu, Fri pills) that act like mobile app tabs
# - Vertical Timeline / Card feed with visual time-range indicators and status dot
# - Toggle between "Single Day Tab Mode" and "Full Week Schedule View"
# - Modern floating Action Button on mobile

tpl_dir = os.path.join(app_dir, "templates", "timetable")
os.makedirs(tpl_dir, exist_ok=True)

# base.html
with open(os.path.join(tpl_dir, "base.html"), "w", encoding="utf-8") as f:
    f.write('''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>{% block title %}Nova Health Sciences - Schedule Portal{% endblock %}</title>
    <!-- Bootstrap 5 CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <!-- Bootstrap Icons -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css" rel="stylesheet">
    <!-- Google Fonts: Plus Jakarta Sans -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        :root {
            --app-bg: #090d16;
            --surface-bg: #111827;
            --card-bg: #1e293b;
            --primary-accent: #06b6d4;      /* Electric Cyan */
            --primary-hover: #0891b2;
            --secondary-accent: #10b981;    /* Emerald */
            --warning-accent: #f59e0b;
            --danger-accent: #f43f5e;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
            --border-color: #334155;
        }

        body {
            background-color: var(--app-bg);
            color: var(--text-main);
            font-family: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            overflow-x: hidden;
            -webkit-tap-highlight-color: transparent;
        }

        /* Glassmorphism Navigation */
        .app-navbar {
            background: rgba(17, 24, 39, 0.85);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border-bottom: 1px solid var(--border-color);
            position: sticky;
            top: 0;
            z-index: 1040;
        }

        .brand-logo-badge {
            width: 36px;
            height: 36px;
            background: linear-gradient(135deg, #06b6d4, #0284c7);
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: 800;
            font-size: 1.1rem;
            box-shadow: 0 4px 12px rgba(6, 182, 212, 0.35);
        }

        /* Day Selector Pills Bar (Mobile Horizontal Swipe) */
        .day-pills-container {
            display: flex;
            gap: 8px;
            overflow-x: auto;
            padding: 8px 0;
            scrollbar-width: none;
            -ms-overflow-style: none;
        }
        .day-pills-container::-webkit-scrollbar {
            display: none;
        }

        .day-pill {
            padding: 10px 18px;
            border-radius: 100px;
            background: var(--surface-bg);
            border: 1px solid var(--border-color);
            color: var(--text-muted);
            font-weight: 600;
            font-size: 0.875rem;
            white-space: nowrap;
            transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
            text-decoration: none;
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }
        .day-pill:hover {
            color: var(--text-main);
            border-color: #475569;
            background: #1f2937;
        }
        .day-pill.active {
            background: linear-gradient(135deg, #06b6d4, #0284c7);
            color: #ffffff;
            border-color: transparent;
            box-shadow: 0 4px 14px rgba(6, 182, 212, 0.4);
        }
        .day-pill .count-badge {
            font-size: 0.725rem;
            padding: 2px 7px;
            border-radius: 20px;
            background: rgba(255, 255, 255, 0.15);
        }

        /* Timeline Event Card (Distinct Modern Style) */
        .timeline-card {
            background: var(--surface-bg);
            border: 1px solid var(--border-color);
            border-left: 4px solid var(--primary-accent);
            border-radius: 16px;
            padding: 18px;
            transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
            position: relative;
        }
        .timeline-card:hover {
            transform: translateY(-2px);
            border-color: #06b6d4;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.3);
        }

        .badge-cyan {
            background: rgba(6, 182, 212, 0.15);
            color: #38bdf8;
            border: 1px solid rgba(6, 182, 212, 0.3);
            font-weight: 600;
            font-size: 0.8rem;
            padding: 5px 10px;
            border-radius: 8px;
        }

        .badge-emerald {
            background: rgba(16, 185, 129, 0.15);
            color: #34d399;
            border: 1px solid rgba(16, 185, 129, 0.3);
            font-weight: 600;
            font-size: 0.8rem;
            padding: 5px 10px;
            border-radius: 8px;
        }

        .badge-amber {
            background: rgba(245, 158, 11, 0.15);
            color: #fbbf24;
            border: 1px solid rgba(245, 158, 11, 0.3);
            font-weight: 600;
            font-size: 0.8rem;
            padding: 5px 10px;
            border-radius: 8px;
        }

        .badge-purple {
            background: rgba(168, 85, 247, 0.15);
            color: #c084fc;
            border: 1px solid rgba(168, 85, 247, 0.3);
            font-weight: 600;
            font-size: 0.8rem;
            padding: 5px 10px;
            border-radius: 8px;
        }

        /* Filter Ribbon */
        .filter-panel {
            background: var(--surface-bg);
            border: 1px solid var(--border-color);
            border-radius: 16px;
        }

        .form-select, .form-control {
            background-color: #1e293b;
            border: 1px solid #334155;
            color: #f8fafc;
            border-radius: 10px;
        }
        .form-select:focus, .form-control:focus {
            background-color: #1e293b;
            border-color: #06b6d4;
            color: #ffffff;
            box-shadow: 0 0 0 3px rgba(6, 182, 212, 0.25);
        }

        .btn-cyan {
            background: linear-gradient(135deg, #06b6d4, #0284c7);
            color: white;
            font-weight: 600;
            border: none;
            border-radius: 10px;
            transition: all 0.2s;
        }
        .btn-cyan:hover {
            background: linear-gradient(135deg, #0891b2, #0369a1);
            color: white;
            box-shadow: 0 4px 14px rgba(6, 182, 212, 0.35);
        }

        footer {
            margin-top: auto;
            border-top: 1px solid var(--border-color);
            background: rgba(17, 24, 39, 0.6);
        }

        /* Floating Mobile Action Button */
        .fab-btn {
            position: fixed;
            bottom: 24px;
            right: 20px;
            width: 56px;
            height: 56px;
            border-radius: 50%;
            background: linear-gradient(135deg, #06b6d4, #0284c7);
            color: white;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5rem;
            box-shadow: 0 8px 24px rgba(6, 182, 212, 0.5);
            z-index: 1030;
            text-decoration: none;
            transition: transform 0.2s;
        }
        .fab-btn:hover {
            transform: scale(1.08);
            color: white;
        }
    </style>
</head>
<body>
    <!-- Top App Bar -->
    <header class="app-navbar py-2 py-md-3">
        <div class="container">
            <div class="d-flex align-items-center justify-content-between">
                <a href="{% url 'timetable:list' %}" class="d-flex align-items-center gap-2 text-decoration-none">
                    <div class="brand-logo-badge">
                        <i class="bi bi-heart-pulse-fill"></i>
                    </div>
                    <div>
                        <div class="fw-bold text-white fs-6 fs-md-5 leading-none">Nova Health Sciences</div>
                        <div class="small text-secondary" style="font-size: 0.725rem;">Medical Timetable Portal</div>
                    </div>
                </a>

                <div class="d-flex align-items-center gap-2">
                    <a href="{% url 'timetable:entry_create' %}" class="btn btn-cyan btn-sm d-none d-md-inline-flex align-items-center gap-1 px-3">
                        <i class="bi bi-plus-lg"></i> Schedule Class
                    </a>
                    <a href="/admin/" target="_blank" class="btn btn-outline-secondary btn-sm d-none d-lg-inline-flex align-items-center gap-1 text-light border-secondary">
                        <i class="bi bi-shield-lock"></i> Admin Console
                    </a>
                    {% if user.is_authenticated %}
                        <a href="{% url 'timetable:logout' %}" class="btn btn-sm btn-outline-danger">
                            <i class="bi bi-box-arrow-right"></i>
                        </a>
                    {% else %}
                        <a href="{% url 'timetable:login' %}" class="btn btn-sm btn-outline-light">
                            <i class="bi bi-person-fill-lock me-1"></i> Login
                        </a>
                    {% endif %}
                </div>
            </div>
        </div>
    </header>

    <main class="container py-3 py-md-4 flex-grow-1">
        {% if messages %}
            {% for message in messages %}
                <div class="alert alert-{% if message.tags == 'error' %}danger{% elif message.tags == 'info' %}info{% else %}success{% endif %} alert-dismissible fade show border-0 shadow-sm" role="alert">
                    <i class="bi bi-info-circle-fill me-2"></i> {{ message }}
                    <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
                </div>
            {% endfor %}
        {% endif %}

        {% block content %}{% endblock %}
    </main>

    <!-- Floating Action Button for Mobile -->
    <a href="{% url 'timetable:entry_create' %}" class="fab-btn d-md-none" title="Schedule Class">
        <i class="bi bi-plus-lg"></i>
    </a>

    <!-- Footer -->
    <footer class="py-3 text-center text-secondary small">
        <div class="container">
            <p class="mb-0">Nova Institute of Health & Medical Sciences &bull; Timetable Management System</p>
        </div>
    </footer>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
''')

# timetable_list.html with Day Switcher Tabs + Timeline Cards
with open(os.path.join(tpl_dir, "timetable_list.html"), "w", encoding="utf-8") as f:
    f.write('''{% extends "timetable/base.html" %}

{% block title %}Nova Health - Weekly Class Schedule{% endblock %}

{% block content %}
<!-- Welcome & Quick Stats Banner -->
<div class="d-flex flex-column flex-md-row justify-content-between align-items-start align-items-md-center gap-3 mb-3">
    <div>
        <h2 class="fw-bold mb-1 fs-3 fs-md-2 text-white">
            <i class="bi bi-calendar2-range text-info me-2"></i>Weekly Class Timetable
        </h2>
        <p class="text-secondary small mb-0">Monday through Friday interactive schedule with automatic conflict protection.</p>
    </div>

    <!-- Layout Switcher: Tabs vs All Days -->
    <div class="d-flex align-items-center gap-2">
        <a href="?view=tabs{% if selected_department %}&department={{ selected_department }}{% endif %}{% if selected_level %}&level={{ selected_level }}{% endif %}"
           class="btn btn-sm {% if view_mode != 'all' %}btn-cyan{% else %}btn-outline-secondary text-light{% endif %}">
            <i class="bi bi-segmented-nav me-1"></i> Daily View
        </a>
        <a href="?view=all{% if selected_department %}&department={{ selected_department }}{% endif %}{% if selected_level %}&level={{ selected_level }}{% endif %}"
           class="btn btn-sm {% if view_mode == 'all' %}btn-cyan{% else %}btn-outline-secondary text-light{% endif %}">
            <i class="bi bi-view-stacked me-1"></i> Full Week View
        </a>
    </div>
</div>

<!-- Modern Filter Panel -->
<div class="filter-panel p-3 p-md-4 mb-4">
    <form method="get" class="row g-2 g-md-3 align-items-end">
        <input type="hidden" name="view" value="{{ view_mode }}">
        <input type="hidden" name="day" value="{{ active_day }}">

        <!-- Department Filter -->
        <div class="col-12 col-sm-6 col-lg-3">
            <label class="form-label small text-secondary fw-semibold mb-1">
                <i class="bi bi-hospital me-1"></i> Department / Faculty
            </label>
            <select name="department" class="form-select">
                <option value="">All Health Sciences</option>
                {% for dept in departments %}
                    <option value="{{ dept.id }}" {% if selected_department == dept.id|stringformat:"s" %}selected{% endif %}>
                        {{ dept.name }}
                    </option>
                {% endfor %}
            </select>
        </div>

        <!-- Level Filter -->
        <div class="col-12 col-sm-6 col-lg-3">
            <label class="form-label small text-secondary fw-semibold mb-1">
                <i class="bi bi-mortarboard me-1"></i> Academic Level
            </label>
            <select name="level" class="form-select">
                <option value="">All Levels (100 - 500)</option>
                {% for code, label in levels %}
                    <option value="{{ code }}" {% if selected_level == code %}selected{% endif %}>
                        {{ label }}
                    </option>
                {% endfor %}
            </select>
        </div>

        <!-- Search Input -->
        <div class="col-12 col-sm-8 col-lg-4">
            <label class="form-label small text-secondary fw-semibold mb-1">
                <i class="bi bi-search me-1"></i> Search Course or Venue
            </label>
            <input type="text" name="q" value="{{ search_query }}" class="form-control" placeholder="e.g. Anatomy, MED 201, Simulation Lab">
        </div>

        <!-- Filter Submit & Reset -->
        <div class="col-12 col-sm-4 col-lg-2 d-flex gap-2">
            <button type="submit" class="btn btn-cyan w-100 py-2">
                <i class="bi bi-funnel me-1"></i> Filter
            </button>
            {% if has_filters %}
                <a href="{% url 'timetable:list' %}?view={{ view_mode }}" class="btn btn-outline-secondary px-3" title="Clear Filters">
                    <i class="bi bi-x-lg"></i>
                </a>
            {% endif %}
        </div>
    </form>

    {% if has_filters %}
        <div class="mt-3 pt-2 border-top border-secondary border-opacity-25 d-flex flex-wrap gap-2 align-items-center">
            <span class="small text-secondary">Active Filters:</span>
            {% if selected_department %}
                <span class="badge badge-cyan">Department Filtered</span>
            {% endif %}
            {% if selected_level %}
                <span class="badge badge-amber">{{ selected_level }} Level</span>
            {% endif %}
            {% if search_query %}
                <span class="badge badge-emerald">"{{ search_query }}"</span>
            {% endif %}
            <span class="badge bg-secondary ms-auto">{{ total_count }} classes matching</span>
        </div>
    {% endif %}
</div>

{% if view_mode != 'all' %}
    <!-- ============================================================ -->
    <!-- MODE 1: MODERN DAY SELECTOR TABS (Default Mobile-App Style)  -->
    <!-- ============================================================ -->
    <div class="day-pills-container mb-4">
        {% for day in weekdays %}
            <a href="?day={{ day }}&view=tabs{% if selected_department %}&department={{ selected_department }}{% endif %}{% if selected_level %}&level={{ selected_level }}{% endif %}{% if search_query %}&q={{ search_query }}{% endif %}"
               class="day-pill {% if active_day == day %}active{% endif %}">
                <i class="bi bi-calendar-day"></i>
                <span>{{ day }}</span>
                <span class="count-badge">
                    {% for d, count in day_counts.items %}
                        {% if d == day %}{{ count }}{% endif %}
                    {% endfor %}
                </span>
            </a>
        {% endfor %}
    </div>

    <!-- Active Day Feed -->
    <div class="mb-5">
        <div class="d-flex align-items-center justify-content-between mb-3">
            <h4 class="fw-bold text-white mb-0">
                <i class="bi bi-calendar-check text-info me-2"></i>{{ active_day }} Schedule
            </h4>
            <span class="text-secondary small">{{ active_day_entries|length }} Scheduled Lectures</span>
        </div>

        {% if active_day_entries %}
            <div class="row g-3">
                {% for entry in active_day_entries %}
                    <div class="col-12 col-lg-6">
                        <div class="timeline-card h-100">
                            <!-- Top row: Time + Code -->
                            <div class="d-flex justify-content-between align-items-center mb-2">
                                <span class="badge-cyan">
                                    <i class="bi bi-clock me-1"></i>{{ entry.start_time|time:"g:i A" }} - {{ entry.end_time|time:"g:i A" }}
                                </span>
                                <span class="badge-emerald fs-6">{{ entry.course_code }}</span>
                            </div>

                            <!-- Course Title -->
                            <h5 class="fw-bold text-white mb-2">{{ entry.course_title }}</h5>

                            <!-- Badges row -->
                            <div class="d-flex flex-wrap gap-2 mb-3">
                                <span class="badge-amber">
                                    <i class="bi bi-geo-alt-fill me-1"></i>{{ entry.venue.name }}
                                </span>
                                <span class="badge-purple">
                                    <i class="bi bi-hospital me-1"></i>{{ entry.department.name }}
                                </span>
                                <span class="badge bg-dark text-secondary border border-secondary">
                                    {{ entry.get_level_display }}
                                </span>
                            </div>

                            <!-- Admin Actions -->
                            {% if user.is_authenticated %}
                                <div class="d-flex justify-content-end gap-2 pt-2 border-top border-secondary border-opacity-25">
                                    <a href="{% url 'timetable:entry_edit' entry.pk %}" class="btn btn-sm btn-outline-info px-3">
                                        <i class="bi bi-pencil me-1"></i>Edit
                                    </a>
                                    <a href="{% url 'timetable:entry_delete' entry.pk %}" class="btn btn-sm btn-outline-danger px-3">
                                        <i class="bi bi-trash me-1"></i>Delete
                                    </a>
                                </div>
                            {% endif %}
                        </div>
                    </div>
                {% endfor %}
            </div>
        {% else %}
            <div class="text-center py-5 filter-panel">
                <i class="bi bi-calendar-x text-secondary display-5 d-block mb-3"></i>
                <h5 class="text-secondary">No lectures scheduled for {{ active_day }}.</h5>
                <p class="text-secondary small mb-0">Try selecting another day or clearing applied filters.</p>
            </div>
        {% endif %}
    </div>

{% else %}
    <!-- ============================================================ -->
    <!-- MODE 2: FULL WEEK VIEW (All Monday - Friday stacked)          -->
    <!-- ============================================================ -->
    <div class="row g-4 mb-5">
        {% for day, day_entries in timetable_by_day.items %}
            <div class="col-12" id="day-{{ day }}">
                <div class="filter-panel p-3 p-md-4">
                    <div class="d-flex justify-content-between align-items-center mb-3 pb-2 border-bottom border-secondary border-opacity-25">
                        <h4 class="fw-bold text-white mb-0">
                            <i class="bi bi-calendar3 text-info me-2"></i>{{ day }}
                        </h4>
                        <span class="badge badge-cyan">{{ day_entries|length }} Lectures</span>
                    </div>

                    {% if day_entries %}
                        <div class="row g-3">
                            {% for entry in day_entries %}
                                <div class="col-12 col-md-6 col-xl-4">
                                    <div class="timeline-card h-100">
                                        <div class="d-flex justify-content-between align-items-center mb-2">
                                            <span class="badge-cyan">
                                                <i class="bi bi-clock me-1"></i>{{ entry.start_time|time:"g:i A" }} - {{ entry.end_time|time:"g:i A" }}
                                            </span>
                                            <span class="badge-emerald">{{ entry.course_code }}</span>
                                        </div>
                                        <h6 class="fw-bold text-white mb-2">{{ entry.course_title }}</h6>
                                        <div class="d-flex flex-wrap gap-1 mb-2">
                                            <span class="badge-amber small">{{ entry.venue.name }}</span>
                                            <span class="badge-purple small">{{ entry.department.code|default:entry.department.name }}</span>
                                            <span class="badge bg-dark text-secondary border border-secondary small">{{ entry.level }} Lvl</span>
                                        </div>
                                        {% if user.is_authenticated %}
                                            <div class="d-flex justify-content-end gap-2 pt-2 border-top border-secondary border-opacity-25 mt-2">
                                                <a href="{% url 'timetable:entry_edit' entry.pk %}" class="btn btn-sm btn-outline-info">Edit</a>
                                                <a href="{% url 'timetable:entry_delete' entry.pk %}" class="btn btn-sm btn-outline-danger">Delete</a>
                                            </div>
                                        {% endif %}
                                    </div>
                                </div>
                            {% endfor %}
                        </div>
                    {% else %}
                        <p class="text-secondary small mb-0 py-2">No lectures scheduled for {{ day }}.</p>
                    {% endif %}
                </div>
            </div>
        {% endfor %}
    </div>
{% endif %}

<!-- Admin Note -->
{% if not user.is_authenticated %}
    <div class="filter-panel p-3 d-flex align-items-center gap-3">
        <i class="bi bi-shield-lock-fill text-info fs-4"></i>
        <div class="small text-secondary">
            <strong>Administrator Access:</strong>
            <a href="{% url 'timetable:login' %}" class="text-info fw-bold">Sign in here</a> with username: <code>admin4</code> | password: <code>password123</code> to add, modify, or delete timetable entries.
        </div>
    </div>
{% endif %}
{% endblock %}
''')

# timetable_form.html
with open(os.path.join(tpl_dir, "timetable_form.html"), "w", encoding="utf-8") as f:
    f.write('''{% extends "timetable/base.html" %}
{% block title %}{{ title }} - Nova Health Sciences{% endblock %}

{% block content %}
<div class="row justify-content-center">
    <div class="col-12 col-md-8 col-lg-7">
        <div class="filter-panel p-4 p-md-5">
            <div class="d-flex align-items-center justify-content-between mb-3 pb-2 border-bottom border-secondary border-opacity-25">
                <h3 class="fw-bold text-white mb-0">
                    <i class="bi bi-calendar-plus text-info me-2"></i>{{ title }}
                </h3>
                <span class="badge badge-cyan">Admin Console</span>
            </div>

            <!-- Conflict Prevention Note -->
            <div class="alert alert-dark border-secondary small d-flex align-items-start gap-2 mb-4">
                <i class="bi bi-shield-check text-success fs-5"></i>
                <div class="text-secondary">
                    <strong class="text-white">Active Conflict Prevention:</strong> The system automatically enforces that no two classes can share the same venue at the same time on the same day.
                </div>
            </div>

            {% if form.non_field_errors %}
                <div class="alert alert-danger border-0 shadow-sm mb-4">
                    <h6 class="fw-bold mb-1"><i class="bi bi-exclamation-triangle-fill me-2"></i>Scheduling Conflict Detected:</h6>
                    {% for error in form.non_field_errors %}
                        <p class="mb-0">{{ error }}</p>
                    {% endfor %}
                </div>
            {% endif %}

            <form method="post" novalidate>
                {% csrf_token %}
                <div class="row g-3">
                    <div class="col-12 col-md-4">
                        <label class="form-label small text-secondary fw-semibold">Course Code</label>
                        {{ form.course_code }}
                        {% if form.course_code.errors %}<div class="text-danger small mt-1">{{ form.course_code.errors.0 }}</div>{% endif %}
                    </div>
                    <div class="col-12 col-md-8">
                        <label class="form-label small text-secondary fw-semibold">Course Title</label>
                        {{ form.course_title }}
                        {% if form.course_title.errors %}<div class="text-danger small mt-1">{{ form.course_title.errors.0 }}</div>{% endif %}
                    </div>
                    <div class="col-12 col-md-6">
                        <label class="form-label small text-secondary fw-semibold">Department</label>
                        {{ form.department }}
                    </div>
                    <div class="col-12 col-md-6">
                        <label class="form-label small text-secondary fw-semibold">Academic Level</label>
                        {{ form.level }}
                    </div>
                    <div class="col-12 col-md-6">
                        <label class="form-label small text-secondary fw-semibold">Lecture Venue</label>
                        {{ form.venue }}
                    </div>
                    <div class="col-12 col-md-6">
                        <label class="form-label small text-secondary fw-semibold">Day of Week</label>
                        {{ form.day }}
                    </div>
                    <div class="col-12 col-md-6">
                        <label class="form-label small text-secondary fw-semibold">Start Time</label>
                        {{ form.start_time }}
                    </div>
                    <div class="col-12 col-md-6">
                        <label class="form-label small text-secondary fw-semibold">End Time</label>
                        {{ form.end_time }}
                        {% if form.end_time.errors %}<div class="text-danger small mt-1">{{ form.end_time.errors.0 }}</div>{% endif %}
                    </div>
                </div>

                <div class="mt-4 pt-3 border-top border-secondary border-opacity-25 d-flex justify-content-between align-items-center">
                    <a href="{% url 'timetable:list' %}" class="btn btn-outline-secondary text-secondary">
                        <i class="bi bi-x-circle me-1"></i> Cancel
                    </a>
                    <button type="submit" class="btn btn-cyan px-4 py-2">
                        <i class="bi bi-check2-circle me-1"></i> {{ button_text }}
                    </button>
                </div>
            </form>
        </div>
    </div>
</div>
{% endblock %}
''')

# timetable_confirm_delete.html
with open(os.path.join(tpl_dir, "timetable_confirm_delete.html"), "w", encoding="utf-8") as f:
    f.write('''{% extends "timetable/base.html" %}
{% block title %}Confirm Deletion - Nova Health{% endblock %}

{% block content %}
<div class="row justify-content-center">
    <div class="col-12 col-md-6">
        <div class="filter-panel p-4 p-md-5 border-danger border-opacity-50">
            <h4 class="fw-bold text-danger mb-3">
                <i class="bi bi-exclamation-triangle-fill me-2"></i>Delete Schedule Entry?
            </h4>
            <p class="text-secondary">Are you sure you want to permanently delete this timetable slot?</p>

            <div class="bg-dark p-3 rounded-3 border border-secondary mb-4">
                <div class="fw-bold text-white fs-5">{{ entry.course_code }} - {{ entry.course_title }}</div>
                <div class="text-secondary small mt-1">
                    <div><i class="bi bi-geo-alt me-1 text-info"></i>{{ entry.venue.name }}</div>
                    <div><i class="bi bi-clock me-1 text-info"></i>{{ entry.day }}, {{ entry.start_time|time:"g:i A" }} - {{ entry.end_time|time:"g:i A" }}</div>
                </div>
            </div>

            <form method="post">
                {% csrf_token %}
                <div class="d-flex justify-content-between">
                    <a href="{% url 'timetable:list' %}" class="btn btn-outline-secondary">Cancel</a>
                    <button type="submit" class="btn btn-danger px-4">Confirm Delete</button>
                </div>
            </form>
        </div>
    </div>
</div>
{% endblock %}
''')

# login.html
with open(os.path.join(tpl_dir, "login.html"), "w", encoding="utf-8") as f:
    f.write('''{% extends "timetable/base.html" %}
{% block title %}Admin Sign In - Nova Health{% endblock %}

{% block content %}
<div class="row justify-content-center">
    <div class="col-12 col-sm-8 col-md-5">
        <div class="filter-panel p-4 p-md-5">
            <div class="text-center mb-4">
                <div class="brand-logo-badge mx-auto mb-3" style="width: 48px; height: 48px; font-size: 1.4rem;">
                    <i class="bi bi-shield-lock-fill"></i>
                </div>
                <h3 class="fw-bold text-white mb-1">Admin Sign In</h3>
                <p class="text-secondary small mb-0">Nova Health Sciences Timetable Portal</p>
            </div>

            <div class="alert alert-dark border-secondary small mb-4">
                <i class="bi bi-key-fill text-info me-1"></i>
                <strong>Demo Credentials:</strong><br>
                Username: <code>admin4</code> | Password: <code>password123</code>
            </div>

            <form method="post">
                {% csrf_token %}
                <div class="mb-3">
                    <label class="form-label small text-secondary fw-semibold">Username</label>
                    <input type="text" name="username" class="form-control form-control-lg" required autofocus>
                </div>
                <div class="mb-4">
                    <label class="form-label small text-secondary fw-semibold">Password</label>
                    <input type="password" name="password" class="form-control form-control-lg" required>
                </div>
                <button type="submit" class="btn btn-cyan w-100 py-3 fw-bold">Sign In to Dashboard</button>
            </form>
        </div>
    </div>
</div>
{% endblock %}
''')

print("All files created successfully for Person 4 (Nova Health Sciences)!")
