import os

BASE_DIR = r"c:\Users\HP\boysle"
TARGET_DIR = os.path.join(BASE_DIR, "person6_timetable")
PROJ_NAME = "summit_system"
APP_NAME = "timetable"

os.makedirs(TARGET_DIR, exist_ok=True)

# 1. manage.py
with open(os.path.join(TARGET_DIR, "manage.py"), "w", encoding="utf-8") as f:
    f.write(f'''#!/usr/bin/env python
import os
import sys

def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', '{PROJ_NAME}.settings')
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
''')

# 2. requirements.txt, vercel.json, .vercelignore
with open(os.path.join(TARGET_DIR, "requirements.txt"), "w", encoding="utf-8") as f:
    f.write("Django\nwhitenoise\n")

with open(os.path.join(TARGET_DIR, ".vercelignore"), "w", encoding="utf-8") as f:
    f.write("*.pdf\n__pycache__\n*.pyc\n")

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

# 3. Project package (summit_system)
proj_dir = os.path.join(TARGET_DIR, PROJ_NAME)
os.makedirs(proj_dir, exist_ok=True)
with open(os.path.join(proj_dir, "__init__.py"), "w", encoding="utf-8") as f:
    f.write("")

with open(os.path.join(proj_dir, "wsgi.py"), "w", encoding="utf-8") as f:
    f.write(f'''import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', '{PROJ_NAME}.settings')
application = get_wsgi_application()
app = application
''')

with open(os.path.join(proj_dir, "urls.py"), "w", encoding="utf-8") as f:
    f.write(f'''from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "Summit Architecture & Design Admin"
admin.site.site_title = "Summit Admin"
admin.site.index_title = "Timetable Management Console"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('{APP_NAME}.urls')),
]
''')

with open(os.path.join(proj_dir, "settings.py"), "w", encoding="utf-8") as f:
    f.write(f'''import os
import shutil
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'secret-key-for-person6-summit-architecture-timetable'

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

# 4. App package (timetable)
app_dir = os.path.join(TARGET_DIR, APP_NAME)
os.makedirs(app_dir, exist_ok=True)
with open(os.path.join(app_dir, "__init__.py"), "w", encoding="utf-8") as f:
    f.write("")

with open(os.path.join(app_dir, "apps.py"), "w", encoding="utf-8") as f:
    f.write(f'''from django.apps import AppConfig

class TimetableConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = '{APP_NAME}'
    verbose_name = 'Summit Timetable'
''')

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

with open(os.path.join(app_dir, "forms.py"), "w", encoding="utf-8") as f:
    f.write('''from django import forms
from .models import TimetableEntry

class TimetableEntryForm(forms.ModelForm):
    class Meta:
        model = TimetableEntry
        fields = ['course_code', 'course_title', 'department', 'level', 'venue', 'day', 'start_time', 'end_time']
        widgets = {
            'course_code': forms.TextInput(attrs={'placeholder': 'e.g. ARC 201'}),
            'course_title': forms.TextInput(attrs={'placeholder': 'e.g. Architectural Design Studio'}),
            'start_time': forms.TimeInput(attrs={'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'type': 'time'}),
        }
''')

with open(os.path.join(app_dir, "views.py"), "w", encoding="utf-8") as f:
    f.write('''from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import TimetableEntry, Department
from .forms import TimetableEntryForm

WEEKDAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']


def timetable_list(request):
    entries = TimetableEntry.objects.select_related('department', 'venue').all()

    department_id = request.GET.get('department', '').strip()
    level = request.GET.get('level', '').strip()

    if department_id:
        entries = entries.filter(department_id=department_id)
    if level:
        entries = entries.filter(level=level)

    ordered_entries = sorted(
        entries,
        key=lambda e: (WEEKDAYS.index(e.day) if e.day in WEEKDAYS else 99, e.start_time)
    )

    timetable_by_day = {d: [] for d in WEEKDAYS}
    for entry in ordered_entries:
        if entry.day in timetable_by_day:
            timetable_by_day[entry.day].append(entry)

    return render(request, 'timetable/timetable_list.html', {
        'entries': ordered_entries,
        'timetable_by_day': timetable_by_day,
        'weekdays': WEEKDAYS,
        'departments': Department.objects.all(),
        'levels': TimetableEntry.LEVEL_CHOICES,
        'selected_department': department_id,
        'selected_level': level,
        'total_count': len(ordered_entries),
        'has_filters': bool(department_id or level),
    })


@login_required(login_url='timetable:login')
def entry_create(request):
    if request.method == 'POST':
        form = TimetableEntryForm(request.POST)
        if form.is_valid():
            entry = form.save()
            messages.success(request, f"Scheduled {entry.course_code} on {entry.day} at {entry.venue.name}.")
            return redirect('timetable:list')
    else:
        form = TimetableEntryForm()
    return render(request, 'timetable/timetable_form.html', {
        'form': form,
        'title': 'Add Timetable Entry',
        'button_text': 'Save Entry',
    })


@login_required(login_url='timetable:login')
def entry_edit(request, pk):
    entry = get_object_or_404(TimetableEntry, pk=pk)
    if request.method == 'POST':
        form = TimetableEntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            messages.success(request, f"Updated {entry.course_code}.")
            return redirect('timetable:list')
    else:
        form = TimetableEntryForm(instance=entry)
    return render(request, 'timetable/timetable_form.html', {
        'form': form,
        'title': f'Edit {entry.course_code}',
        'button_text': 'Update Entry',
        'entry': entry,
    })


@login_required(login_url='timetable:login')
def entry_delete(request, pk):
    entry = get_object_or_404(TimetableEntry, pk=pk)
    if request.method == 'POST':
        code = entry.course_code
        entry.delete()
        messages.success(request, f"Deleted {code}.")
        return redirect('timetable:list')
    return render(request, 'timetable/timetable_confirm_delete.html', {'entry': entry})


def admin_login(request):
    if request.user.is_authenticated:
        return redirect('timetable:list')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            messages.success(request, "Signed in as administrator.")
            return redirect('timetable:list')
        messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'timetable/login.html', {'form': form})


def admin_logout(request):
    logout(request)
    messages.info(request, "Logged out.")
    return redirect('timetable:list')
''')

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

with open(os.path.join(app_dir, "tests.py"), "w", encoding="utf-8") as f:
    f.write('''from datetime import time
from django.test import TestCase, Client
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Department, Venue, TimetableEntry


class SummitTimetableTests(TestCase):
    def setUp(self):
        self.dept_arc = Department.objects.create(name="Architecture", code="ARC")
        self.dept_urp = Department.objects.create(name="Urban Planning", code="URP")
        self.venue = Venue.objects.create(name="Design Studio A", capacity=80)
        self.admin_user = User.objects.create_superuser("admin6", "admin6@summit.edu", "password123")
        self.entry = TimetableEntry.objects.create(
            course_code="ARC 201",
            course_title="Architectural Design Studio I",
            department=self.dept_arc,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(9, 0),
            end_time=time(11, 0),
        )

    def test_conflict_blocked(self):
        clash = TimetableEntry(
            course_code="URP 202",
            course_title="Urban Morphology",
            department=self.dept_urp,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(10, 0),
            end_time=time(12, 0),
        )
        with self.assertRaises(ValidationError):
            clash.clean()

    def test_adjacent_slot_allowed(self):
        nxt = TimetableEntry.objects.create(
            course_code="URP 202",
            course_title="Urban Morphology",
            department=self.dept_urp,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(11, 0),
            end_time=time(13, 0),
        )
        self.assertIsNotNone(nxt.pk)

    def test_self_edit_allowed(self):
        self.entry.course_title = "Architectural Design Studio I (Updated)"
        self.entry.save()
        self.assertEqual(TimetableEntry.objects.get(pk=self.entry.pk).course_title, "Architectural Design Studio I (Updated)")

    def test_filter_and_admin_crud(self):
        c = Client()
        res = c.get(reverse('timetable:list'), {'department': self.dept_arc.id, 'level': '200'})
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, "ARC 201")
        c.login(username="admin6", password="password123")
        del_res = c.post(reverse('timetable:entry_delete', args=[self.entry.pk]), follow=True)
        self.assertEqual(del_res.status_code, 200)
        self.assertFalse(TimetableEntry.objects.filter(pk=self.entry.pk).exists())
''')

# Management command: seed_data.py
cmd_dir = os.path.join(app_dir, "management", "commands")
os.makedirs(cmd_dir, exist_ok=True)
with open(os.path.join(app_dir, "management", "__init__.py"), "w", encoding="utf-8") as f:
    f.write("")
with open(os.path.join(cmd_dir, "__init__.py"), "w", encoding="utf-8") as f:
    f.write("")

with open(os.path.join(cmd_dir, "seed_data.py"), "w", encoding="utf-8") as f:
    f.write('''from datetime import time
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from timetable.models import Department, Venue, TimetableEntry


class Command(BaseCommand):
    help = "Seed Summit School of Architecture & Environmental Design sample timetable"

    def handle(self, *args, **kwargs):
        if not User.objects.filter(username="admin6").exists():
            User.objects.create_superuser("admin6", "admin6@summit.edu", "password123")
            self.stdout.write(self.style.SUCCESS("Created admin6 / password123"))

        depts_data = [
            ("Architecture", "ARC"),
            ("Urban & Regional Planning", "URP"),
            ("Estate Management", "ESM"),
            ("Quantity Surveying", "QSV"),
        ]
        dept_map = {}
        for name, code in depts_data:
            d, _ = Department.objects.get_or_create(name=name, defaults={"code": code})
            dept_map[code] = d

        venues_data = [
            ("Design Studio A", 80),
            ("CAD & Drafting Lab", 50),
            ("Environmental Auditorium", 140),
            ("Surveying Seminar Room", 60),
        ]
        venue_map = {}
        for name, cap in venues_data:
            v, _ = Venue.objects.get_or_create(name=name, defaults={"capacity": cap})
            venue_map[name] = v

        raw_entries = [
            # Monday
            ("ARC 101", "Freehand Drawing & Visual Communication", "ARC", "100", "Design Studio A", "Monday", time(8, 0), time(10, 0)),
            ("URP 201", "Introduction to Land Use Planning", "URP", "200", "Environmental Auditorium", "Monday", time(10, 30), time(12, 30)),
            # Tuesday
            ("ESM 202", "Principles of Property Valuation", "ESM", "200", "Surveying Seminar Room", "Tuesday", time(9, 0), time(11, 0)),
            ("ARC 301", "Computer-Aided Architectural Design", "ARC", "300", "CAD & Drafting Lab", "Tuesday", time(11, 30), time(13, 30)),
            # Wednesday
            ("QSV 301", "Measurement of Building Works", "QSV", "300", "Surveying Seminar Room", "Wednesday", time(8, 30), time(10, 30)),
            ("ARC 204", "History of Modern Architecture", "ARC", "200", "Environmental Auditorium", "Wednesday", time(11, 0), time(13, 0)),
            # Thursday
            ("URP 401", "Transportation & Infrastructure Planning", "URP", "400", "CAD & Drafting Lab", "Thursday", time(9, 0), time(11, 0)),
            ("ESM 305", "Real Estate Finance & Feasibility", "ESM", "300", "Environmental Auditorium", "Thursday", time(12, 0), time(14, 0)),
            # Friday
            ("QSV 102", "Construction Materials & Technology", "QSV", "100", "Design Studio A", "Friday", time(8, 30), time(10, 30)),
            ("ARC 402", "Sustainable Environmental Design", "ARC", "400", "Design Studio A", "Friday", time(11, 0), time(13, 0)),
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
                    end_time=et,
                )
                count += 1
        self.stdout.write(self.style.SUCCESS(f"Seeded {count} entries for Summit Architecture!"))
''')

# 5. Distinct Editorial Sidebar + Vertical Timeline Templates (Pure Mobile-Responsive CSS)
tpl_dir = os.path.join(app_dir, "templates", "timetable")
os.makedirs(tpl_dir, exist_ok=True)

with open(os.path.join(tpl_dir, "base.html"), "w", encoding="utf-8") as f:
    f.write('''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}Summit Architecture & Design{% endblock %}</title>
    <style>
        :root {
            --canvas: #f5f4f0;
            --paper: #ffffff;
            --ink: #1f2937;
            --muted: #6b7280;
            --accent: #c2410c;       /* Warm Terracotta */
            --accent-soft: #fff7ed;
            --charcoal: #18181b;
            --line: #e5e2dc;
            --danger: #dc2626;
            --danger-bg: #fef2f2;
            --ok: #15803d;
            --ok-bg: #f0fdf4;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background: var(--canvas);
            color: var(--ink);
            line-height: 1.5;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
        }
        a { color: var(--accent); text-decoration: none; }
        a:hover { text-decoration: underline; }

        /* Two-Column App Shell (Sidebar on Desktop, Top Bar on Mobile) */
        .shell {
            display: grid;
            grid-template-columns: 270px 1fr;
            min-height: 100vh;
        }

        /* Dark Charcoal Editorial Sidebar */
        .sidebar {
            background: var(--charcoal);
            color: #f4f4f5;
            padding: 24px 20px;
            display: flex;
            flex-direction: column;
            gap: 22px;
        }
        .sidebar-brand {
            border-bottom: 1px solid #27272a;
            padding-bottom: 16px;
        }
        .sidebar-brand a {
            color: #ffffff;
            font-size: 1.15rem;
            font-weight: 800;
            letter-spacing: -0.01em;
            display: block;
        }
        .sidebar-brand a:hover { text-decoration: none; }
        .sidebar-brand span {
            display: block;
            font-size: 0.78rem;
            color: #a1a1aa;
            margin-top: 3px;
        }

        .side-nav {
            display: flex;
            flex-direction: column;
            gap: 6px;
        }
        .side-nav a {
            color: #e4e4e7;
            padding: 9px 12px;
            border-radius: 7px;
            font-size: 0.9rem;
            font-weight: 500;
        }
        .side-nav a:hover, .side-nav a.active {
            background: #27272a;
            color: #ffffff;
            text-decoration: none;
        }
        .side-nav a.cta {
            background: var(--accent);
            color: #ffffff;
            font-weight: 600;
            text-align: center;
        }
        .side-nav a.cta:hover { opacity: 0.92; background: var(--accent); }

        .sidebar-box {
            background: #27272a;
            border-radius: 8px;
            padding: 14px;
        }
        .sidebar-box h3 {
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: #a1a1aa;
            margin-bottom: 10px;
        }
        .sidebar-field { margin-bottom: 10px; }
        .sidebar-field label {
            display: block;
            font-size: 0.8rem;
            color: #d4d4d8;
            margin-bottom: 4px;
        }
        .sidebar-field select {
            width: 100%;
            padding: 8px 9px;
            border-radius: 6px;
            border: 1px solid #3f3f46;
            background: #18181b;
            color: #ffffff;
            font-size: 0.88rem;
        }

        .sidebar-footer {
            margin-top: auto;
            padding-top: 16px;
            border-top: 1px solid #27272a;
            font-size: 0.82rem;
            color: #a1a1aa;
        }

        /* Right Main Content Area */
        .content {
            padding: 28px 32px;
            max-width: 960px;
            width: 100%;
        }

        .page-head {
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: baseline;
            gap: 10px;
            margin-bottom: 22px;
            padding-bottom: 14px;
            border-bottom: 2px solid var(--line);
        }
        .page-head h1 {
            font-size: 1.55rem;
            font-weight: 800;
            letter-spacing: -0.02em;
        }

        /* Alerts */
        .alert {
            padding: 11px 14px;
            border-radius: 8px;
            margin-bottom: 18px;
            font-size: 0.9rem;
            border: 1px solid var(--line);
            background: var(--paper);
        }
        .alert-success { background: var(--ok-bg); color: var(--ok); border-color: #bbf7d0; }
        .alert-error, .alert-danger { background: var(--danger-bg); color: var(--danger); border-color: #fecaca; }
        .alert-info { background: var(--accent-soft); color: var(--accent); border-color: #fed7aa; }

        /* Buttons */
        .btn {
            display: inline-block;
            padding: 8px 14px;
            border-radius: 6px;
            font-size: 0.88rem;
            font-weight: 600;
            border: 1px solid transparent;
            cursor: pointer;
            text-align: center;
        }
        .btn:hover { text-decoration: none; opacity: 0.92; }
        .btn-primary { background: var(--accent); color: #ffffff; }
        .btn-outline { background: var(--paper); color: var(--ink); border-color: var(--line); }
        .btn-danger { background: var(--danger); color: #ffffff; }
        .btn-sm { padding: 5px 10px; font-size: 0.8rem; }
        .btn-block { width: 100%; }

        /* Distinct Vertical Timeline per Weekday */
        .day-block {
            margin-bottom: 26px;
        }
        .day-label {
            display: flex;
            align-items: center;
            gap: 10px;
            margin-bottom: 10px;
        }
        .day-pill {
            background: var(--charcoal);
            color: #ffffff;
            padding: 4px 12px;
            border-radius: 4px;
            font-size: 0.84rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }
        .day-count { font-size: 0.82rem; color: var(--muted); }

        .timeline {
            border-left: 2px solid var(--line);
            margin-left: 10px;
            padding-left: 18px;
            display: flex;
            flex-direction: column;
            gap: 10px;
        }
        .slot {
            position: relative;
            background: var(--paper);
            border: 1px solid var(--line);
            border-radius: 8px;
            padding: 13px 16px;
            display: grid;
            grid-template-columns: 155px 1fr auto;
            gap: 14px;
            align-items: center;
        }
        .slot::before {
            content: "";
            position: absolute;
            left: -25px;
            top: 50%;
            transform: translateY(-50%);
            width: 10px;
            height: 10px;
            border-radius: 50%;
            background: var(--accent);
            border: 2px solid var(--canvas);
        }
        .slot-time {
            font-size: 0.84rem;
            font-weight: 700;
            color: var(--accent);
            background: var(--accent-soft);
            padding: 5px 9px;
            border-radius: 5px;
            text-align: center;
            white-space: nowrap;
        }
        .slot-course strong {
            font-size: 0.96rem;
            color: var(--ink);
        }
        .slot-code {
            display: inline-block;
            font-weight: 800;
            color: var(--accent);
            margin-right: 6px;
        }
        .slot-meta {
            font-size: 0.83rem;
            color: var(--muted);
            margin-top: 3px;
        }
        .slot-actions {
            display: flex;
            gap: 6px;
        }

        /* Clean Paper Forms (Add / Edit / Login / Delete) */
        .paper-card {
            background: var(--paper);
            border: 1px solid var(--line);
            border-radius: 10px;
            padding: 22px;
            max-width: 640px;
        }
        .form-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 14px;
        }
        .field { display: flex; flex-direction: column; gap: 4px; }
        .field label { font-size: 0.84rem; font-weight: 600; }
        .field input, .field select {
            width: 100%;
            padding: 9px 10px;
            border: 1px solid var(--line);
            border-radius: 6px;
            font-size: 0.92rem;
            background: #fff;
            color: var(--ink);
        }
        .field input:focus, .field select:focus {
            outline: 2px solid var(--accent);
            border-color: var(--accent);
        }
        .field-error { color: var(--danger); font-size: 0.8rem; }
        .form-actions {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-top: 18px;
            gap: 10px;
        }
        .muted { color: var(--muted); font-size: 0.86rem; }

        /* Mobile Responsive Breakpoint */
        @media (max-width: 780px) {
            .shell { grid-template-columns: 1fr; }
            .sidebar { padding: 16px; gap: 14px; }
            .side-nav { flex-direction: row; flex-wrap: wrap; }
            .side-nav a { flex: 1 1 auto; text-align: center; }
            .content { padding: 18px 14px; }
            .slot {
                grid-template-columns: 1fr;
                gap: 8px;
            }
            .slot::before { top: 20px; transform: none; }
            .slot-time { text-align: left; width: fit-content; }
            .form-grid { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>
    <div class="shell">
        <aside class="sidebar">
            <div class="sidebar-brand">
                <a href="{% url 'timetable:list' %}">Summit Architecture</a>
                <span>School of Environmental Design</span>
            </div>

            <nav class="side-nav">
                <a href="{% url 'timetable:list' %}">Weekly Timetable</a>
                <a href="{% url 'timetable:entry_create' %}" class="cta">+ Add Class</a>
                <a href="/admin/" target="_blank">Django Admin</a>
                {% if user.is_authenticated %}
                    <a href="{% url 'timetable:logout' %}">Logout ({{ user.username }})</a>
                {% else %}
                    <a href="{% url 'timetable:login' %}">Admin Login</a>
                {% endif %}
            </nav>

            {% block sidebar_extra %}{% endblock %}

            <div class="sidebar-footer">
                {% if not user.is_authenticated %}
                    Demo Admin: <strong style="color:#fff;">admin6</strong> / <strong style="color:#fff;">password123</strong>
                {% else %}
                    Signed in as <strong style="color:#fff;">{{ user.username }}</strong>
                {% endif %}
            </div>
        </aside>

        <main class="content">
            {% if messages %}
                {% for message in messages %}
                    <div class="alert alert-{{ message.tags|default:'info' }}">{{ message }}</div>
                {% endfor %}
            {% endif %}

            {% block content %}{% endblock %}
        </main>
    </div>
</body>
</html>
''')

with open(os.path.join(tpl_dir, "timetable_list.html"), "w", encoding="utf-8") as f:
    f.write('''{% extends "timetable/base.html" %}

{% block title %}Summit Architecture - Weekly Class Timetable{% endblock %}

{% block sidebar_extra %}
<div class="sidebar-box">
    <h3>Filter Schedule</h3>
    <form method="get">
        <div class="sidebar-field">
            <label for="department">Department</label>
            <select name="department" id="department">
                <option value="">All Departments</option>
                {% for dept in departments %}
                    <option value="{{ dept.id }}" {% if selected_department == dept.id|stringformat:"s" %}selected{% endif %}>
                        {{ dept.name }}
                    </option>
                {% endfor %}
            </select>
        </div>

        <div class="sidebar-field">
            <label for="level">Level</label>
            <select name="level" id="level">
                <option value="">All Levels</option>
                {% for code, label in levels %}
                    <option value="{{ code }}" {% if selected_level == code %}selected{% endif %}>
                        {{ label }}
                    </option>
                {% endfor %}
            </select>
        </div>

        <button type="submit" class="btn btn-primary btn-block">Apply Filter</button>
        {% if has_filters %}
            <a href="{% url 'timetable:list' %}" class="btn btn-outline btn-block" style="margin-top:8px;">Reset Filter</a>
        {% endif %}
    </form>
</div>
{% endblock %}

{% block content %}
<div class="page-head">
    <h1>Weekly Class Timetable</h1>
    <span class="muted">Monday &ndash; Friday &middot; {{ total_count }} class{{ total_count|pluralize:"es" }}</span>
</div>

{% for day, day_entries in timetable_by_day.items %}
    <section class="day-block">
        <div class="day-label">
            <span class="day-pill">{{ day }}</span>
            <span class="day-count">{{ day_entries|length }} class{{ day_entries|length|pluralize:"es" }}</span>
        </div>

        <div class="timeline">
            {% if day_entries %}
                {% for entry in day_entries %}
                    <article class="slot">
                        <div class="slot-time">
                            {{ entry.start_time|time:"g:i A" }} - {{ entry.end_time|time:"g:i A" }}
                        </div>
                        <div class="slot-course">
                            <div><span class="slot-code">{{ entry.course_code }}</span><strong>{{ entry.course_title }}</strong></div>
                            <div class="slot-meta">
                                Venue: <strong>{{ entry.venue.name }}</strong> &middot; {{ entry.department.name }} ({{ entry.get_level_display }})
                            </div>
                        </div>
                        {% if user.is_authenticated %}
                            <div class="slot-actions">
                                <a href="{% url 'timetable:entry_edit' entry.pk %}" class="btn btn-outline btn-sm">Edit</a>
                                <a href="{% url 'timetable:entry_delete' entry.pk %}" class="btn btn-danger btn-sm">Delete</a>
                            </div>
                        {% endif %}
                    </article>
                {% endfor %}
            {% else %}
                <p class="muted" style="padding: 6px 0;">No classes scheduled for {{ day }}.</p>
            {% endif %}
        </div>
    </section>
{% endfor %}
{% endblock %}
''')

with open(os.path.join(tpl_dir, "timetable_form.html"), "w", encoding="utf-8") as f:
    f.write('''{% extends "timetable/base.html" %}

{% block title %}{{ title }} - Summit Architecture{% endblock %}

{% block content %}
<div class="page-head">
    <h1>{{ title }}</h1>
</div>

<div class="paper-card">
    <p class="muted" style="margin-bottom: 16px;">Automatic conflict check: two classes cannot share the same venue at overlapping times on the same day.</p>

    {% if form.non_field_errors %}
        <div class="alert alert-danger">
            {% for error in form.non_field_errors %}
                <div><strong>{{ error }}</strong></div>
            {% endfor %}
        </div>
    {% endif %}

    <form method="post">
        {% csrf_token %}
        <div class="form-grid">
            <div class="field">
                <label for="{{ form.course_code.id_for_label }}">Course Code</label>
                {{ form.course_code }}
                {% if form.course_code.errors %}<span class="field-error">{{ form.course_code.errors.0 }}</span>{% endif %}
            </div>
            <div class="field">
                <label for="{{ form.course_title.id_for_label }}">Course Title</label>
                {{ form.course_title }}
                {% if form.course_title.errors %}<span class="field-error">{{ form.course_title.errors.0 }}</span>{% endif %}
            </div>
            <div class="field">
                <label for="{{ form.department.id_for_label }}">Department</label>
                {{ form.department }}
            </div>
            <div class="field">
                <label for="{{ form.level.id_for_label }}">Level</label>
                {{ form.level }}
            </div>
            <div class="field">
                <label for="{{ form.venue.id_for_label }}">Lecture Venue</label>
                {{ form.venue }}
            </div>
            <div class="field">
                <label for="{{ form.day.id_for_label }}">Day</label>
                {{ form.day }}
            </div>
            <div class="field">
                <label for="{{ form.start_time.id_for_label }}">Start Time</label>
                {{ form.start_time }}
            </div>
            <div class="field">
                <label for="{{ form.end_time.id_for_label }}">End Time</label>
                {{ form.end_time }}
                {% if form.end_time.errors %}<span class="field-error">{{ form.end_time.errors.0 }}</span>{% endif %}
            </div>
        </div>

        <div class="form-actions">
            <a href="{% url 'timetable:list' %}" class="btn btn-outline">Cancel</a>
            <button type="submit" class="btn btn-primary">{{ button_text }}</button>
        </div>
    </form>
</div>
{% endblock %}
''')

with open(os.path.join(tpl_dir, "timetable_confirm_delete.html"), "w", encoding="utf-8") as f:
    f.write('''{% extends "timetable/base.html" %}

{% block title %}Delete Entry - Summit Architecture{% endblock %}

{% block content %}
<div class="page-head">
    <h1 style="color: var(--danger);">Delete Timetable Entry</h1>
</div>

<div class="paper-card" style="max-width: 500px;">
    <p style="margin-bottom: 10px;">Delete <strong>{{ entry.course_code }} &mdash; {{ entry.course_title }}</strong>?</p>
    <p class="muted" style="margin-bottom: 18px;">
        {{ entry.day }}, {{ entry.start_time|time:"g:i A" }} - {{ entry.end_time|time:"g:i A" }} &middot; {{ entry.venue.name }}
    </p>
    <form method="post" class="form-actions">
        {% csrf_token %}
        <a href="{% url 'timetable:list' %}" class="btn btn-outline">Cancel</a>
        <button type="submit" class="btn btn-danger">Yes, Delete</button>
    </form>
</div>
{% endblock %}
''')

with open(os.path.join(tpl_dir, "login.html"), "w", encoding="utf-8") as f:
    f.write('''{% extends "timetable/base.html" %}

{% block title %}Admin Login - Summit Architecture{% endblock %}

{% block content %}
<div class="page-head">
    <h1>Administrator Login</h1>
</div>

<div class="paper-card" style="max-width: 420px;">
    <p class="muted" style="margin-bottom: 16px;">Demo credentials: <strong>admin6</strong> / <strong>password123</strong></p>
    <form method="post">
        {% csrf_token %}
        <div class="field" style="margin-bottom: 12px;">
            <label for="id_username">Username</label>
            <input type="text" name="username" id="id_username" required autofocus>
        </div>
        <div class="field" style="margin-bottom: 18px;">
            <label for="id_password">Password</label>
            <input type="password" name="password" id="id_password" required>
        </div>
        <button type="submit" class="btn btn-primary btn-block">Sign In</button>
    </form>
</div>
{% endblock %}
''')

# README.md
with open(os.path.join(TARGET_DIR, "README.md"), "w", encoding="utf-8") as f:
    f.write('''# Summit School of Architecture & Environmental Design — Timetable Portal

A clean, simple, mobile-responsive Django class timetable application featuring a distinct **Editorial Sidebar + Vertical Timeline** UI.

## Admin Credentials
- **Username:** `admin6`
- **Password:** `password123`

## Run Locally
```bash
cd person6_timetable
python manage.py runserver
```
Visit `http://127.0.0.1:8000/` (and `/admin/` for Django Admin).

## Run Automated Tests
```bash
python manage.py test timetable
```
''')

print("Successfully generated person6_timetable (Summit Architecture & Design)!")
