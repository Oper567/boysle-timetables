import os
import sys
import subprocess

BASE_DIR = r"c:\Users\HP\boysle"

# ==============================================================================
# 1. CREATE NEW 6TH PROJECT: person5_timetable (Crestview Law & Humanities)
# ==============================================================================
def create_person5():
    target_dir = os.path.join(BASE_DIR, "person5_timetable")
    proj_name = "crestview_system"
    app_name = "timetable"
    os.makedirs(target_dir, exist_ok=True)

    # manage.py
    with open(os.path.join(target_dir, "manage.py"), "w", encoding="utf-8") as f:
        f.write(f'''#!/usr/bin/env python
import os
import sys

def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', '{proj_name}.settings')
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
''')

    # requirements.txt
    with open(os.path.join(target_dir, "requirements.txt"), "w", encoding="utf-8") as f:
        f.write("Django\nwhitenoise\n")

    # vercel.json
    with open(os.path.join(target_dir, "vercel.json"), "w", encoding="utf-8") as f:
        f.write(f'''{{
  "version": 2,
  "builds": [
    {{
      "src": "{proj_name}/wsgi.py",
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
      "dest": "{proj_name}/wsgi.py"
    }}
  ]
}}
''')

    # .vercelignore
    with open(os.path.join(target_dir, ".vercelignore"), "w", encoding="utf-8") as f:
        f.write("*.pdf\n__pycache__\n*.pyc\n")

    # Project folder
    proj_dir = os.path.join(target_dir, proj_name)
    os.makedirs(proj_dir, exist_ok=True)
    with open(os.path.join(proj_dir, "__init__.py"), "w", encoding="utf-8") as f:
        f.write("")

    with open(os.path.join(proj_dir, "wsgi.py"), "w", encoding="utf-8") as f:
        f.write(f'''import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', '{proj_name}.settings')
application = get_wsgi_application()
app = application
''')

    with open(os.path.join(proj_dir, "urls.py"), "w", encoding="utf-8") as f:
        f.write(f'''from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "Crestview Law & Humanities Admin"
admin.site.site_title = "Crestview Admin"
admin.site.index_title = "Class Timetable Administration"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('{app_name}.urls')),
]
''')

    with open(os.path.join(proj_dir, "settings.py"), "w", encoding="utf-8") as f:
        f.write(f'''import os
import shutil
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'secret-key-for-person5-crestview-timetable'

DEBUG = True

ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    '{app_name}',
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

ROOT_URLCONF = '{proj_name}.urls'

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

WSGI_APPLICATION = '{proj_name}.wsgi.application'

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

    # App folder
    app_dir = os.path.join(target_dir, app_name)
    os.makedirs(app_dir, exist_ok=True)
    with open(os.path.join(app_dir, "__init__.py"), "w", encoding="utf-8") as f:
        f.write("")

    with open(os.path.join(app_dir, "apps.py"), "w", encoding="utf-8") as f:
        f.write(f'''from django.apps import AppConfig

class TimetableConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = '{app_name}'
    verbose_name = 'Crestview Timetable'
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
            'course_code': forms.TextInput(attrs={'placeholder': 'e.g. LAW 201'}),
            'course_title': forms.TextInput(attrs={'placeholder': 'e.g. Constitutional Law'}),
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
            messages.success(request, f"Added {entry.course_code} on {entry.day} at {entry.venue.name}.")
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


class CrestviewTimetableTests(TestCase):
    def setUp(self):
        self.dept = Department.objects.create(name="Law", code="LAW")
        self.dept2 = Department.objects.create(name="Philosophy", code="PHI")
        self.venue = Venue.objects.create(name="Moot Court Hall", capacity=100)
        self.entry = TimetableEntry.objects.create(
            course_code="LAW 201",
            course_title="Constitutional Law",
            department=self.dept,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(9, 0),
            end_time=time(11, 0),
        )

    def test_venue_conflict_blocked(self):
        clash = TimetableEntry(
            course_code="PHI 201",
            course_title="Logic & Critical Thinking",
            department=self.dept2,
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
            course_code="PHI 201",
            course_title="Logic & Critical Thinking",
            department=self.dept2,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(11, 0),
            end_time=time(13, 0),
        )
        self.assertIsNotNone(nxt.pk)

    def test_department_and_level_filter(self):
        c = Client()
        res = c.get(reverse('timetable:list'), {'department': self.dept.id, 'level': '200'})
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, "LAW 201")
''')

    # Seed management command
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
    help = "Seed Crestview Law & Humanities sample timetable"

    def handle(self, *args, **kwargs):
        if not User.objects.filter(username="admin5").exists():
            User.objects.create_superuser("admin5", "admin5@crestview.edu", "password123")
            self.stdout.write(self.style.SUCCESS("Created admin5 / password123"))

        depts_data = [
            ("Law", "LAW"),
            ("History & International Studies", "HIS"),
            ("English & Literature", "ENG"),
            ("Philosophy", "PHI"),
        ]
        dept_map = {}
        for name, code in depts_data:
            d, _ = Department.objects.get_or_create(name=name, defaults={"code": code})
            dept_map[code] = d

        venues_data = [
            ("Moot Court Hall", 110),
            ("Humanities Auditorium", 160),
            ("Senate Seminar Room", 50),
            ("Arts Lecture Room 102", 70),
        ]
        venue_map = {}
        for name, cap in venues_data:
            v, _ = Venue.objects.get_or_create(name=name, defaults={"capacity": cap})
            venue_map[name] = v

        raw_entries = [
            # Monday
            ("LAW 101", "Legal Methods & Research", "LAW", "100", "Moot Court Hall", "Monday", time(8, 0), time(10, 0)),
            ("ENG 201", "Modern Poetry & Drama", "ENG", "200", "Arts Lecture Room 102", "Monday", time(10, 0), time(12, 0)),
            # Tuesday
            ("HIS 202", "African Diplomatic History", "HIS", "200", "Humanities Auditorium", "Tuesday", time(9, 0), time(11, 0)),
            ("PHI 301", "Ethics & Moral Philosophy", "PHI", "300", "Senate Seminar Room", "Tuesday", time(11, 0), time(13, 0)),
            # Wednesday
            ("LAW 201", "Constitutional Law I", "LAW", "200", "Moot Court Hall", "Wednesday", time(8, 30), time(10, 30)),
            ("ENG 304", "African Literature & Criticism", "ENG", "300", "Arts Lecture Room 102", "Wednesday", time(11, 0), time(13, 0)),
            # Thursday
            ("HIS 401", "International Law & Diplomacy", "HIS", "400", "Humanities Auditorium", "Thursday", time(9, 0), time(11, 0)),
            ("LAW 305", "Law of Contract", "LAW", "300", "Moot Court Hall", "Thursday", time(12, 0), time(14, 0)),
            # Friday
            ("PHI 101", "Introduction to Logic", "PHI", "100", "Senate Seminar Room", "Friday", time(8, 30), time(10, 30)),
            ("ENG 402", "Stylistics & Discourse Analysis", "ENG", "400", "Arts Lecture Room 102", "Friday", time(11, 0), time(13, 0)),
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
        self.stdout.write(self.style.SUCCESS(f"Seeded {count} entries for Crestview!"))
''')

    # README.md
    with open(os.path.join(target_dir, "README.md"), "w", encoding="utf-8") as f:
        f.write('''# Crestview Law & Humanities — Class Timetable System

A super simple, clean, mobile-responsive Django timetable web application.

## Live URL
- Public Timetable: https://person5timetable.vercel.app
- Django Admin: https://person5timetable.vercel.app/admin/

## Admin Credentials
- Username: `admin5`
- Password: `password123`

## Run Locally
```bash
cd person5_timetable
python manage.py runserver
```
''')
    print("Created person5_timetable structure.")


# ==============================================================================
# 2. ULTRA-SIMPLE, CLEAN, MOBILE-RESPONSIVE UI FOR ALL 6 PROJECTS
#    Pure minimal CSS (zero Bootstrap/CDN bloat), distinct clean look per project!
# ==============================================================================

ALL_PROJECTS = [
    {
        "folder": "",
        "brand": "Boysle Timetable",
        "subtitle": "Weekly Class Timetable (Monday - Friday)",
        "accent": "#2563eb",      # Classic Blue
        "accent_soft": "#eff6ff",
        "bg": "#f8fafc",
        "layout": "table",        # Crisp minimal table (auto-stacks on mobile)
        "admin_user": "admin",
        "admin_pass": "admin123",
    },
    {
        "folder": "person1_timetable",
        "brand": "Beacon College",
        "subtitle": "Weekly Class Timetable (Monday - Friday)",
        "accent": "#047857",      # Clean Emerald
        "accent_soft": "#ecfdf5",
        "bg": "#f9fafb",
        "layout": "table",        # Clean bordered emerald header table
        "admin_user": "admin1",
        "admin_pass": "password123",
    },
    {
        "folder": "person2_timetable",
        "brand": "Apex Engineering",
        "subtitle": "Weekly Class Timetable (Monday - Friday)",
        "accent": "#b91c1c",      # Clean Crimson
        "accent_soft": "#fef2f2",
        "bg": "#fafaf9",
        "layout": "accent_list",  # Clean left-accented schedule rows
        "admin_user": "admin2",
        "admin_pass": "password123",
    },
    {
        "folder": "person3_timetable",
        "brand": "Horizon Business",
        "subtitle": "Weekly Class Timetable (Monday - Friday)",
        "accent": "#4338ca",      # Clean Indigo
        "accent_soft": "#eef2ff",
        "bg": "#f8fafc",
        "layout": "cards",        # Clean minimal row-cards
        "admin_user": "admin3",
        "admin_pass": "password123",
    },
    {
        "folder": "person4_timetable",
        "brand": "Nova Health Sciences",
        "subtitle": "Weekly Class Timetable (Monday - Friday)",
        "accent": "#0f766e",      # Clean Teal
        "accent_soft": "#f0fdfa",
        "bg": "#f8fafc",
        "layout": "tabs",         # Clean simple weekday tabs (All | Mon..Fri) + cards
        "admin_user": "admin4",
        "admin_pass": "password123",
    },
    {
        "folder": "person5_timetable",
        "brand": "Crestview Law & Humanities",
        "subtitle": "Weekly Class Timetable (Monday - Friday)",
        "accent": "#b45309",      # Clean Warm Amber
        "accent_soft": "#fffbeb",
        "bg": "#fafaf9",
        "layout": "grid",         # Clean 2-column day grid on desktop, 1-col on mobile
        "admin_user": "admin5",
        "admin_pass": "password123",
    },
]


def fix_person4_views():
    """Simplify person4 views so All Days (Mon-Fri) shows by default, and clicking a day tab filters cleanly."""
    vpath = os.path.join(BASE_DIR, "person4_timetable", "timetable", "views.py")
    with open(vpath, "w", encoding="utf-8") as f:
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
    selected_day = request.GET.get('day', '').strip()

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
        'selected_day': selected_day,
        'total_count': len(ordered_entries),
        'has_filters': bool(department_id or level or selected_day),
    })


@login_required(login_url='timetable:login')
def entry_create(request):
    if request.method == 'POST':
        form = TimetableEntryForm(request.POST)
        if form.is_valid():
            entry = form.save()
            messages.success(request, f"Added {entry.course_code} on {entry.day} at {entry.venue.name}.")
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


def write_simplified_templates(cfg):
    p_dir = os.path.join(BASE_DIR, cfg["folder"]) if cfg["folder"] else BASE_DIR
    tpl_dir = os.path.join(p_dir, "timetable", "templates", "timetable")
    os.makedirs(tpl_dir, exist_ok=True)

    accent = cfg["accent"]
    accent_soft = cfg["accent_soft"]
    bg = cfg["bg"]
    brand = cfg["brand"]
    layout = cfg["layout"]

    # 1. base.html — Ultra-clean, readable, self-contained responsive CSS
    base_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{% block title %}}{brand}{{% endblock %}}</title>
    <style>
        :root {{
            --accent: {accent};
            --accent-soft: {accent_soft};
            --bg: {bg};
            --surface: #ffffff;
            --text: #111827;
            --muted: #6b7280;
            --border: #e5e7eb;
            --danger: #dc2626;
            --danger-soft: #fef2f2;
            --success: #15803d;
            --success-soft: #f0fdf4;
        }}
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background: var(--bg);
            color: var(--text);
            line-height: 1.5;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
        }}
        a {{ color: var(--accent); text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}

        /* Simple Header */
        header {{
            background: var(--surface);
            border-bottom: 2px solid var(--accent);
            padding: 14px 16px;
        }}
        .header-inner {{
            max-width: 1040px;
            margin: 0 auto;
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
        }}
        .brand {{
            font-size: 1.15rem;
            font-weight: 700;
            color: var(--text);
        }}
        .brand span {{ color: var(--accent); }}
        nav {{
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 10px;
            font-size: 0.9rem;
        }}
        nav a {{
            color: var(--text);
            padding: 6px 10px;
            border-radius: 6px;
        }}
        nav a:hover {{ background: var(--accent-soft); text-decoration: none; }}

        /* Main Container */
        main {{
            width: 100%;
            max-width: 1040px;
            margin: 24px auto;
            padding: 0 16px;
            flex: 1;
        }}

        /* Buttons */
        .btn {{
            display: inline-block;
            padding: 8px 14px;
            border-radius: 6px;
            font-size: 0.9rem;
            font-weight: 600;
            border: 1px solid transparent;
            cursor: pointer;
            text-align: center;
        }}
        .btn:hover {{ text-decoration: none; opacity: 0.92; }}
        .btn-primary {{ background: var(--accent); color: #fff; }}
        .btn-outline {{ background: #fff; color: var(--text); border-color: var(--border); }}
        .btn-danger {{ background: var(--danger); color: #fff; }}
        .btn-sm {{ padding: 5px 10px; font-size: 0.82rem; }}

        /* Messages / Alerts */
        .alert {{
            padding: 12px 14px;
            border-radius: 8px;
            margin-bottom: 16px;
            font-size: 0.92rem;
            border: 1px solid var(--border);
            background: var(--surface);
        }}
        .alert-success {{ background: var(--success-soft); color: var(--success); border-color: #bbf7d0; }}
        .alert-error, .alert-danger {{ background: var(--danger-soft); color: var(--danger); border-color: #fecaca; }}
        .alert-info {{ background: var(--accent-soft); color: var(--accent); border-color: var(--border); }}

        /* Cards & Panels */
        .box {{
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 10px;
            padding: 18px;
            margin-bottom: 18px;
        }}

        /* Filter Bar */
        .filter-bar {{
            display: flex;
            flex-wrap: wrap;
            gap: 12px;
            align-items: flex-end;
        }}
        .filter-group {{
            flex: 1 1 180px;
            display: flex;
            flex-direction: column;
            gap: 4px;
        }}
        .filter-group label {{
            font-size: 0.82rem;
            font-weight: 600;
            color: var(--muted);
        }}
        input, select {{
            width: 100%;
            padding: 9px 10px;
            border: 1px solid var(--border);
            border-radius: 6px;
            font-size: 0.92rem;
            background: #fff;
            color: var(--text);
        }}
        input:focus, select:focus {{
            outline: 2px solid var(--accent);
            border-color: var(--accent);
        }}

        /* Day Section */
        .day-card {{
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 10px;
            margin-bottom: 18px;
            overflow: hidden;
        }}
        .day-title {{
            background: var(--accent-soft);
            border-bottom: 1px solid var(--border);
            padding: 10px 16px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-weight: 700;
            color: var(--accent);
        }}
        .day-count {{
            font-size: 0.8rem;
            color: var(--muted);
            font-weight: 500;
        }}

        /* Simple Responsive Table */
        table {{
            width: 100%;
            border-collapse: collapse;
        }}
        th, td {{
            text-align: left;
            padding: 11px 14px;
            border-bottom: 1px solid var(--border);
            font-size: 0.9rem;
        }}
        th {{
            font-size: 0.78rem;
            text-transform: uppercase;
            letter-spacing: 0.03em;
            color: var(--muted);
            background: #fafafa;
        }}
        tr:last-child td {{ border-bottom: none; }}
        .code {{ font-weight: 700; color: var(--accent); white-space: nowrap; }}
        .time {{ white-space: nowrap; font-weight: 500; }}
        .muted {{ color: var(--muted); font-size: 0.85rem; }}
        .actions {{ display: flex; gap: 6px; flex-wrap: wrap; }}

        /* Simple List / Card / Grid Layouts */
        .entry-row {{
            padding: 14px 16px;
            border-bottom: 1px solid var(--border);
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 10px;
        }}
        .entry-row:last-child {{ border-bottom: none; }}
        .entry-accent {{ border-left: 4px solid var(--accent); }}
        .entry-meta {{
            display: flex;
            flex-wrap: wrap;
            gap: 12px;
            font-size: 0.85rem;
            color: var(--muted);
            margin-top: 4px;
        }}
        .week-grid {{
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 16px;
        }}

        /* Simple Day Tabs (for Tabbed Layout) */
        .tabs {{
            display: flex;
            gap: 8px;
            overflow-x: auto;
            padding-bottom: 8px;
            margin-bottom: 16px;
        }}
        .tab {{
            padding: 7px 14px;
            border-radius: 20px;
            border: 1px solid var(--border);
            background: var(--surface);
            color: var(--text);
            font-size: 0.88rem;
            font-weight: 600;
            white-space: nowrap;
        }}
        .tab.active {{
            background: var(--accent);
            color: #fff;
            border-color: var(--accent);
        }}

        /* Form Grid */
        .form-grid {{
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 14px;
        }}
        .form-field {{ display: flex; flex-direction: column; gap: 4px; }}
        .form-field.full {{ grid-column: 1 / -1; }}
        .form-field label {{ font-size: 0.85rem; font-weight: 600; }}
        .field-error {{ color: var(--danger); font-size: 0.82rem; }}
        .form-actions {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-top: 18px;
            gap: 10px;
        }}

        .empty {{
            padding: 18px 16px;
            color: var(--muted);
            font-size: 0.9rem;
        }}

        footer {{
            text-align: center;
            padding: 16px;
            font-size: 0.82rem;
            color: var(--muted);
            border-top: 1px solid var(--border);
            background: var(--surface);
            margin-top: 24px;
        }}

        /* Mobile Responsive Rules */
        @media (max-width: 680px) {{
            .week-grid, .form-grid {{ grid-template-columns: 1fr; }}
            .filter-bar {{ flex-direction: column; align-items: stretch; }}
            .filter-group {{ flex: 1 1 auto; }}
            .btn-mobile-full {{ width: 100%; }}

            /* Convert tables into clean stacked cards on phones */
            table, thead, tbody, th, td, tr {{ display: block; }}
            thead {{ display: none; }}
            tr {{
                padding: 12px 14px;
                border-bottom: 1px solid var(--border);
            }}
            td {{
                border: none;
                padding: 3px 0;
                display: flex;
                justify-content: space-between;
                gap: 12px;
            }}
            td::before {{
                content: attr(data-label);
                font-weight: 600;
                color: var(--muted);
                font-size: 0.8rem;
                flex-shrink: 0;
            }}
            td:last-child {{ margin-top: 4px; }}
        }}
    </style>
</head>
<body>
    <header>
        <div class="header-inner">
            <a href="{{% url 'timetable:list' %}}" class="brand"><span>{brand}</span></a>
            <nav>
                <a href="{{% url 'timetable:list' %}}">Timetable</a>
                <a href="{{% url 'timetable:entry_create' %}}">+ Add Class</a>
                <a href="/admin/" target="_blank">Django Admin</a>
                {{% if user.is_authenticated %}}
                    <span class="muted">({{{{ user.username }}}})</span>
                    <a href="{{% url 'timetable:logout' %}}" class="btn btn-outline btn-sm">Logout</a>
                {{% else %}}
                    <a href="{{% url 'timetable:login' %}}" class="btn btn-primary btn-sm">Admin Login</a>
                {{% endif %}}
            </nav>
        </div>
    </header>

    <main>
        {{% if messages %}}
            {{% for message in messages %}}
                <div class="alert alert-{{{{ message.tags|default:'info' }}}}">{{{{ message }}}}</div>
            {{% endfor %}}
        {{% endif %}}

        {{% block content %}}{{% endblock %}}
    </main>

    <footer>
        {brand} &middot; Student Class Timetable Application
    </footer>
</body>
</html>
'''
    with open(os.path.join(tpl_dir, "base.html"), "w", encoding="utf-8") as f:
        f.write(base_html)

    # 2. timetable_list.html — Tailored clean simple layout per project
    if layout == "table":
        schedule_block = '''
{% for day, day_entries in timetable_by_day.items %}
    <section class="day-card">
        <div class="day-title">
            <span>{{ day }}</span>
            <span class="day-count">{{ day_entries|length }} class{{ day_entries|length|pluralize:"es" }}</span>
        </div>
        {% if day_entries %}
            <table>
                <thead>
                    <tr>
                        <th>Time</th>
                        <th>Course Code</th>
                        <th>Course Title</th>
                        <th>Lecture Venue</th>
                        <th>Department / Level</th>
                        {% if user.is_authenticated %}<th>Actions</th>{% endif %}
                    </tr>
                </thead>
                <tbody>
                    {% for entry in day_entries %}
                        <tr>
                            <td class="time" data-label="Time">{{ entry.start_time|time:"g:i A" }} - {{ entry.end_time|time:"g:i A" }}</td>
                            <td class="code" data-label="Code">{{ entry.course_code }}</td>
                            <td data-label="Course">{{ entry.course_title }}</td>
                            <td data-label="Venue">{{ entry.venue.name }}</td>
                            <td class="muted" data-label="Dept / Level">{{ entry.department.name }} &middot; {{ entry.get_level_display }}</td>
                            {% if user.is_authenticated %}
                                <td data-label="Actions">
                                    <div class="actions">
                                        <a href="{% url 'timetable:entry_edit' entry.pk %}" class="btn btn-outline btn-sm">Edit</a>
                                        <a href="{% url 'timetable:entry_delete' entry.pk %}" class="btn btn-danger btn-sm">Delete</a>
                                    </div>
                                </td>
                            {% endif %}
                        </tr>
                    {% endfor %}
                </tbody>
            </table>
        {% else %}
            <div class="empty">No classes scheduled for {{ day }}.</div>
        {% endif %}
    </section>
{% endfor %}
'''
    elif layout == "accent_list":
        schedule_block = '''
{% for day, day_entries in timetable_by_day.items %}
    <section class="day-card">
        <div class="day-title">
            <span>{{ day }}</span>
            <span class="day-count">{{ day_entries|length }} class{{ day_entries|length|pluralize:"es" }}</span>
        </div>
        {% if day_entries %}
            {% for entry in day_entries %}
                <div class="entry-row entry-accent">
                    <div>
                        <div><span class="code">{{ entry.course_code }}</span> &mdash; <strong>{{ entry.course_title }}</strong></div>
                        <div class="entry-meta">
                            <span><strong>Time:</strong> {{ entry.start_time|time:"g:i A" }} - {{ entry.end_time|time:"g:i A" }}</span>
                            <span><strong>Venue:</strong> {{ entry.venue.name }}</span>
                            <span><strong>Dept:</strong> {{ entry.department.name }} ({{ entry.get_level_display }})</span>
                        </div>
                    </div>
                    {% if user.is_authenticated %}
                        <div class="actions">
                            <a href="{% url 'timetable:entry_edit' entry.pk %}" class="btn btn-outline btn-sm">Edit</a>
                            <a href="{% url 'timetable:entry_delete' entry.pk %}" class="btn btn-danger btn-sm">Delete</a>
                        </div>
                    {% endif %}
                </div>
            {% endfor %}
        {% else %}
            <div class="empty">No classes scheduled for {{ day }}.</div>
        {% endif %}
    </section>
{% endfor %}
'''
    elif layout == "cards":
        schedule_block = '''
{% for day, day_entries in timetable_by_day.items %}
    <section class="day-card">
        <div class="day-title">
            <span>{{ day }}</span>
            <span class="day-count">{{ day_entries|length }} class{{ day_entries|length|pluralize:"es" }}</span>
        </div>
        {% if day_entries %}
            {% for entry in day_entries %}
                <div class="entry-row">
                    <div>
                        <div class="muted">{{ entry.start_time|time:"g:i A" }} &ndash; {{ entry.end_time|time:"g:i A" }} &middot; {{ entry.venue.name }}</div>
                        <div><span class="code">{{ entry.course_code }}</span> {{ entry.course_title }}</div>
                        <div class="muted">{{ entry.department.name }} &middot; {{ entry.get_level_display }}</div>
                    </div>
                    {% if user.is_authenticated %}
                        <div class="actions">
                            <a href="{% url 'timetable:entry_edit' entry.pk %}" class="btn btn-outline btn-sm">Edit</a>
                            <a href="{% url 'timetable:entry_delete' entry.pk %}" class="btn btn-danger btn-sm">Delete</a>
                        </div>
                    {% endif %}
                </div>
            {% endfor %}
        {% else %}
            <div class="empty">No classes scheduled for {{ day }}.</div>
        {% endif %}
    </section>
{% endfor %}
'''
    elif layout == "tabs":
        schedule_block = '''
<div class="tabs">
    <a href="?{% if selected_department %}department={{ selected_department }}&{% endif %}{% if selected_level %}level={{ selected_level }}{% endif %}"
       class="tab {% if not selected_day %}active{% endif %}">All (Mon - Fri)</a>
    {% for d in weekdays %}
        <a href="?day={{ d }}{% if selected_department %}&department={{ selected_department }}{% endif %}{% if selected_level %}&level={{ selected_level }}{% endif %}"
           class="tab {% if selected_day == d %}active{% endif %}">{{ d }}</a>
    {% endfor %}
</div>

{% for day, day_entries in timetable_by_day.items %}
    {% if not selected_day or selected_day == day %}
        <section class="day-card">
            <div class="day-title">
                <span>{{ day }}</span>
                <span class="day-count">{{ day_entries|length }} class{{ day_entries|length|pluralize:"es" }}</span>
            </div>
            {% if day_entries %}
                {% for entry in day_entries %}
                    <div class="entry-row">
                        <div>
                            <div><span class="code">{{ entry.course_code }}</span> &middot; <strong>{{ entry.course_title }}</strong></div>
                            <div class="entry-meta">
                                <span>{{ entry.start_time|time:"g:i A" }} - {{ entry.end_time|time:"g:i A" }}</span>
                                <span>{{ entry.venue.name }}</span>
                                <span>{{ entry.department.name }} ({{ entry.get_level_display }})</span>
                            </div>
                        </div>
                        {% if user.is_authenticated %}
                            <div class="actions">
                                <a href="{% url 'timetable:entry_edit' entry.pk %}" class="btn btn-outline btn-sm">Edit</a>
                                <a href="{% url 'timetable:entry_delete' entry.pk %}" class="btn btn-danger btn-sm">Delete</a>
                            </div>
                        {% endif %}
                    </div>
                {% endfor %}
            {% else %}
                <div class="empty">No classes scheduled for {{ day }}.</div>
            {% endif %}
        </section>
    {% endif %}
{% endfor %}
'''
    else:  # "grid" (Crestview Law & Humanities - Person 5)
        schedule_block = '''
<div class="week-grid">
{% for day, day_entries in timetable_by_day.items %}
    <section class="day-card" style="margin-bottom: 0;">
        <div class="day-title">
            <span>{{ day }}</span>
            <span class="day-count">{{ day_entries|length }} class{{ day_entries|length|pluralize:"es" }}</span>
        </div>
        {% if day_entries %}
            {% for entry in day_entries %}
                <div class="entry-row">
                    <div>
                        <div class="time muted">{{ entry.start_time|time:"g:i A" }} - {{ entry.end_time|time:"g:i A" }}</div>
                        <div><span class="code">{{ entry.course_code }}</span> {{ entry.course_title }}</div>
                        <div class="muted">{{ entry.venue.name }} &middot; {{ entry.department.name }} ({{ entry.get_level_display }})</div>
                    </div>
                    {% if user.is_authenticated %}
                        <div class="actions">
                            <a href="{% url 'timetable:entry_edit' entry.pk %}" class="btn btn-outline btn-sm">Edit</a>
                            <a href="{% url 'timetable:entry_delete' entry.pk %}" class="btn btn-danger btn-sm">Delete</a>
                        </div>
                    {% endif %}
                </div>
            {% endfor %}
        {% else %}
            <div class="empty">No classes scheduled for {{ day }}.</div>
        {% endif %}
    </section>
{% endfor %}
</div>
'''

    list_html = f'''{{% extends "timetable/base.html" %}}

{{% block title %}}{brand} - Weekly Class Timetable{{% endblock %}}

{{% block content %}}
<div style="margin-bottom: 18px;">
    <h1 style="font-size: 1.5rem; margin-bottom: 4px;">Weekly Class Timetable</h1>
    <p class="muted">Monday to Friday class schedule. Filter by department or level below.</p>
</div>

<!-- Simple Filter Form -->
<div class="box">
    <form method="get" class="filter-bar">
        <div class="filter-group">
            <label for="department">Department</label>
            <select name="department" id="department">
                <option value="">All Departments</option>
                {{% for dept in departments %}}
                    <option value="{{{{ dept.id }}}}" {{% if selected_department == dept.id|stringformat:"s" %}}selected{{% endif %}}>
                        {{{{ dept.name }}}}
                    </option>
                {{% endfor %}}
            </select>
        </div>

        <div class="filter-group">
            <label for="level">Level</label>
            <select name="level" id="level">
                <option value="">All Levels</option>
                {{% for code, label in levels %}}
                    <option value="{{{{ code }}}}" {{% if selected_level == code %}}selected{{% endif %}}>
                        {{{{ label }}}}
                    </option>
                {{% endfor %}}
            </select>
        </div>

        <div style="display: flex; gap: 8px;">
            <button type="submit" class="btn btn-primary btn-mobile-full">Filter</button>
            {{% if has_filters %}}
                <a href="{{% url 'timetable:list' %}}" class="btn btn-outline">Reset</a>
            {{% endif %}}
        </div>
    </form>
</div>

{schedule_block}

{{% if not user.is_authenticated %}}
    <p class="muted" style="margin-top: 16px; text-align: center;">
        Administrator? <a href="{{% url 'timetable:login' %}}">Sign in</a> (Username: <strong>{cfg['admin_user']}</strong>, Password: <strong>{cfg['admin_pass']}</strong>) to add, edit, or delete classes.
    </p>
{{% endif %}}
{{% endblock %}}
'''
    with open(os.path.join(tpl_dir, "timetable_list.html"), "w", encoding="utf-8") as f:
        f.write(list_html)

    # 3. timetable_form.html
    form_html = f'''{{% extends "timetable/base.html" %}}

{{% block title %}}{{{{ title }}}} - {brand}{{% endblock %}}

{{% block content %}}
<div class="box" style="max-width: 660px; margin: 0 auto;">
    <h2 style="font-size: 1.3rem; margin-bottom: 6px;">{{{{ title }}}}</h2>
    <p class="muted" style="margin-bottom: 16px;">Two classes cannot use the same lecture venue at overlapping times on the same day.</p>

    {{% if form.non_field_errors %}}
        <div class="alert alert-danger">
            {{% for error in form.non_field_errors %}}
                <div><strong>{{{{ error }}}}</strong></div>
            {{% endfor %}}
        </div>
    {{% endif %}}

    <form method="post">
        {{% csrf_token %}}
        <div class="form-grid">
            <div class="form-field">
                <label for="{{{{ form.course_code.id_for_label }}}}">Course Code</label>
                {{{{ form.course_code }}}}
                {{% if form.course_code.errors %}}<span class="field-error">{{{{ form.course_code.errors.0 }}}}</span>{{% endif %}}
            </div>
            <div class="form-field">
                <label for="{{{{ form.course_title.id_for_label }}}}">Course Title</label>
                {{{{ form.course_title }}}}
                {{% if form.course_title.errors %}}<span class="field-error">{{{{ form.course_title.errors.0 }}}}</span>{{% endif %}}
            </div>
            <div class="form-field">
                <label for="{{{{ form.department.id_for_label }}}}">Department</label>
                {{{{ form.department }}}}
                {{% if form.department.errors %}}<span class="field-error">{{{{ form.department.errors.0 }}}}</span>{{% endif %}}
            </div>
            <div class="form-field">
                <label for="{{{{ form.level.id_for_label }}}}">Level</label>
                {{{{ form.level }}}}
                {{% if form.level.errors %}}<span class="field-error">{{{{ form.level.errors.0 }}}}</span>{{% endif %}}
            </div>
            <div class="form-field">
                <label for="{{{{ form.venue.id_for_label }}}}">Lecture Venue</label>
                {{{{ form.venue }}}}
                {{% if form.venue.errors %}}<span class="field-error">{{{{ form.venue.errors.0 }}}}</span>{{% endif %}}
            </div>
            <div class="form-field">
                <label for="{{{{ form.day.id_for_label }}}}">Day</label>
                {{{{ form.day }}}}
                {{% if form.day.errors %}}<span class="field-error">{{{{ form.day.errors.0 }}}}</span>{{% endif %}}
            </div>
            <div class="form-field">
                <label for="{{{{ form.start_time.id_for_label }}}}">Start Time</label>
                {{{{ form.start_time }}}}
                {{% if form.start_time.errors %}}<span class="field-error">{{{{ form.start_time.errors.0 }}}}</span>{{% endif %}}
            </div>
            <div class="form-field">
                <label for="{{{{ form.end_time.id_for_label }}}}">End Time</label>
                {{{{ form.end_time }}}}
                {{% if form.end_time.errors %}}<span class="field-error">{{{{ form.end_time.errors.0 }}}}</span>{{% endif %}}
            </div>
        </div>

        <div class="form-actions">
            <a href="{{% url 'timetable:list' %}}" class="btn btn-outline">Cancel</a>
            <button type="submit" class="btn btn-primary">{{{{ button_text }}}}</button>
        </div>
    </form>
</div>
{{% endblock %}}
'''
    with open(os.path.join(tpl_dir, "timetable_form.html"), "w", encoding="utf-8") as f:
        f.write(form_html)

    # 4. timetable_confirm_delete.html
    delete_html = f'''{{% extends "timetable/base.html" %}}

{{% block title %}}Delete Entry - {brand}{{% endblock %}}

{{% block content %}}
<div class="box" style="max-width: 500px; margin: 0 auto;">
    <h2 style="font-size: 1.25rem; color: var(--danger); margin-bottom: 10px;">Delete Timetable Entry</h2>
    <p style="margin-bottom: 12px;">Are you sure you want to delete <strong>{{{{ entry.course_code }}}} &mdash; {{{{ entry.course_title }}}}</strong>?</p>
    <p class="muted" style="margin-bottom: 18px;">
        {{{{ entry.day }}}}, {{{{ entry.start_time|time:"g:i A" }}}} - {{{{ entry.end_time|time:"g:i A" }}}} &middot; {{{{ entry.venue.name }}}}
    </p>
    <form method="post" class="form-actions">
        {{% csrf_token %}}
        <a href="{{% url 'timetable:list' %}}" class="btn btn-outline">Cancel</a>
        <button type="submit" class="btn btn-danger">Yes, Delete</button>
    </form>
</div>
{{% endblock %}}
'''
    with open(os.path.join(tpl_dir, "timetable_confirm_delete.html"), "w", encoding="utf-8") as f:
        f.write(delete_html)

    # 5. login.html
    login_html = f'''{{% extends "timetable/base.html" %}}

{{% block title %}}Admin Login - {brand}{{% endblock %}}

{{% block content %}}
<div class="box" style="max-width: 420px; margin: 20px auto;">
    <h2 style="font-size: 1.3rem; margin-bottom: 6px;">Admin Login</h2>
    <p class="muted" style="margin-bottom: 16px;">Demo credentials: <strong>{cfg['admin_user']}</strong> / <strong>{cfg['admin_pass']}</strong></p>

    <form method="post">
        {{% csrf_token %}}
        <div class="form-field" style="margin-bottom: 12px;">
            <label for="id_username">Username</label>
            <input type="text" name="username" id="id_username" required autofocus>
        </div>
        <div class="form-field" style="margin-bottom: 18px;">
            <label for="id_password">Password</label>
            <input type="password" name="password" id="id_password" required>
        </div>
        <button type="submit" class="btn btn-primary" style="width: 100%;">Sign In</button>
    </form>
</div>
{{% endblock %}}
'''
    with open(os.path.join(tpl_dir, "login.html"), "w", encoding="utf-8") as f:
        f.write(login_html)

    print(f"Simplified templates written for: {brand}")


if __name__ == "__main__":
    create_person5()
    fix_person4_views()
    for cfg in ALL_PROJECTS:
        write_simplified_templates(cfg)
    print("\nALL 6 PROJECTS READY WITH SIMPLIFIED RESPONSIVE UI!")
