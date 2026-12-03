import os
import sys
import shutil
import subprocess

BASE_DIR = r"c:\Users\HP\boysle"

PROJECTS_CONFIG = [
    {
        "folder": "person1_timetable",
        "proj_name": "beacon_system",
        "app_name": "timetable",
        "brand_name": "Beacon College Timetable",
        "admin_header": "Beacon Timetable Administration Portal",
        "admin_title": "Beacon Admin",
        "admin_user": "admin1",
        "admin_pass": "password123",
        "primary_color": "#059669",      # Emerald Green
        "primary_dark": "#065f46",
        "secondary_color": "#0d9488",
        "accent_bg": "#ecfdf5",
        "departments": [
            ("Computer Science", "CSC"),
            ("Software Engineering", "SEN"),
            ("Cybersecurity", "CYS"),
            ("Information Technology", "IFT"),
        ],
        "venues": [
            ("Science Complex LT 1", 120),
            ("Software Engineering Lab", 60),
            ("Innovation Hub 204", 45),
            ("Main University Auditorium", 250),
        ],
        "sample_entries": [
            ("CSC 101", "Introduction to Computing", "CSC", "100", "Science Complex LT 1", "Monday", "08:00", "10:00"),
            ("SEN 201", "Software Requirements Analysis", "SEN", "200", "Software Engineering Lab", "Monday", "10:30", "12:30"),
            ("CYS 301", "Cryptography & Network Security", "CYS", "300", "Innovation Hub 204", "Tuesday", "09:00", "11:00"),
            ("IFT 202", "Web Systems & Technologies", "IFT", "200", "Software Engineering Lab", "Tuesday", "11:30", "13:30"),
            ("CSC 205", "Data Structures & Algorithms", "CSC", "200", "Science Complex LT 1", "Wednesday", "08:00", "10:00"),
            ("SEN 304", "Object-Oriented Design & Patterns", "SEN", "300", "Software Engineering Lab", "Wednesday", "10:00", "12:00"),
            ("CYS 401", "Ethical Hacking & Defense", "CYS", "400", "Innovation Hub 204", "Thursday", "09:00", "11:00"),
            ("IFT 102", "Hardware and Digital Logic", "IFT", "100", "Science Complex LT 1", "Thursday", "12:00", "14:00"),
            ("CSC 301", "Operating Systems Internals", "CSC", "300", "Software Engineering Lab", "Friday", "08:30", "10:30"),
            ("SEN 402", "Cloud Computing & DevOps", "SEN", "400", "Science Complex LT 1", "Friday", "11:00", "13:00"),
        ]
    },
    {
        "folder": "person2_timetable",
        "proj_name": "apex_system",
        "app_name": "timetable",
        "brand_name": "Apex Engineering Institute",
        "admin_header": "Apex Academic Portal - Admin Console",
        "admin_title": "Apex Admin",
        "admin_user": "admin2",
        "admin_pass": "password123",
        "primary_color": "#b91c1c",      # Crimson / Deep Red
        "primary_dark": "#7f1d1d",
        "secondary_color": "#c2410c",
        "accent_bg": "#fef2f2",
        "departments": [
            ("Mechanical Engineering", "MEE"),
            ("Electrical & Electronics", "EEE"),
            ("Civil Engineering", "CVE"),
            ("Chemical Engineering", "CHE"),
        ],
        "venues": [
            ("Engineering Hall 1", 150),
            ("Thermodynamics Lab", 50),
            ("Electrical Workshop 3", 75),
            ("Civil Design Studio", 60),
        ],
        "sample_entries": [
            ("MEE 201", "Engineering Thermodynamics I", "MEE", "200", "Thermodynamics Lab", "Monday", "08:00", "10:00"),
            ("EEE 201", "Basic Electrical Engineering", "EEE", "200", "Engineering Hall 1", "Monday", "10:00", "12:00"),
            ("CVE 301", "Structural Mechanics & Analysis", "CVE", "300", "Civil Design Studio", "Tuesday", "09:00", "11:00"),
            ("CHE 202", "Chemical Process Principles", "CHE", "200", "Engineering Hall 1", "Tuesday", "11:00", "13:00"),
            ("EEE 305", "Control Systems Engineering", "EEE", "300", "Electrical Workshop 3", "Wednesday", "08:30", "10:30"),
            ("MEE 303", "Fluid Mechanics & Turbomachinery", "MEE", "300", "Thermodynamics Lab", "Wednesday", "11:00", "13:00"),
            ("CVE 401", "Reinforced Concrete Design", "CVE", "400", "Civil Design Studio", "Thursday", "09:00", "11:00"),
            ("CHE 301", "Heat Transfer Operations", "CHE", "300", "Engineering Hall 1", "Thursday", "13:00", "15:00"),
            ("MEE 101", "Introduction to Mechanical Workshop", "MEE", "100", "Thermodynamics Lab", "Friday", "08:00", "10:00"),
            ("EEE 401", "Power System Analysis", "EEE", "400", "Electrical Workshop 3", "Friday", "10:30", "12:30"),
        ]
    },
    {
        "folder": "person3_timetable",
        "proj_name": "horizon_system",
        "app_name": "timetable",
        "brand_name": "Horizon Business & Social Sciences",
        "admin_header": "Horizon Central Timetable Management",
        "admin_title": "Horizon Admin",
        "admin_user": "admin3",
        "admin_pass": "password123",
        "primary_color": "#4338ca",      # Indigo / Royal Purple
        "primary_dark": "#312e81",
        "secondary_color": "#6366f1",
        "accent_bg": "#eef2ff",
        "departments": [
            ("Accounting & Finance", "ACC"),
            ("Business Administration", "BUS"),
            ("Economics", "ECO"),
            ("Mass Communication", "MAC"),
        ],
        "venues": [
            ("Management Hall A", 120),
            ("Accounting Lab 2", 60),
            ("Media & Broadcast Studio", 40),
            ("Main Faculty Theatre", 200),
        ],
        "sample_entries": [
            ("ACC 201", "Financial Accounting Principles", "ACC", "200", "Accounting Lab 2", "Monday", "08:00", "10:00"),
            ("BUS 101", "Introduction to Business Management", "BUS", "100", "Management Hall A", "Monday", "10:00", "12:00"),
            ("ECO 201", "Microeconomic Theory", "ECO", "200", "Management Hall A", "Tuesday", "09:00", "11:00"),
            ("MAC 301", "Broadcast Journalism & Editing", "MAC", "300", "Media & Broadcast Studio", "Tuesday", "11:30", "13:30"),
            ("BUS 301", "Organizational Behavior", "BUS", "300", "Management Hall A", "Wednesday", "08:30", "10:30"),
            ("ACC 305", "Auditing and Assurance Services", "ACC", "300", "Accounting Lab 2", "Wednesday", "11:00", "13:00"),
            ("ECO 401", "Econometrics & Quantitative Analysis", "ECO", "400", "Main Faculty Theatre", "Thursday", "09:00", "11:00"),
            ("MAC 202", "Public Relations Principles", "MAC", "200", "Media & Broadcast Studio", "Thursday", "12:00", "14:00"),
            ("BUS 402", "Strategic Management", "BUS", "400", "Management Hall A", "Friday", "08:30", "10:30"),
            ("ACC 101", "Foundations of Accounting", "ACC", "100", "Main Faculty Theatre", "Friday", "11:00", "13:00"),
        ]
    }
]

def generate_project(cfg):
    target_dir = os.path.join(BASE_DIR, cfg["folder"])
    proj_name = cfg["proj_name"]
    app_name = cfg["app_name"]

    print(f"\n==========================================")
    print(f"Creating project in {target_dir}...")
    print(f"==========================================")

    os.makedirs(target_dir, exist_ok=True)

    # 1. manage.py
    manage_py = f'''#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys

def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', '{proj_name}.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
'''
    with open(os.path.join(target_dir, "manage.py"), "w", encoding="utf-8") as f:
        f.write(manage_py)

    # 2. Project package
    proj_dir = os.path.join(target_dir, proj_name)
    os.makedirs(proj_dir, exist_ok=True)

    with open(os.path.join(proj_dir, "__init__.py"), "w", encoding="utf-8") as f:
        f.write("")

    settings_py = f'''from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'secret-key-for-{cfg["folder"]}-project'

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

DATABASES = {{
    'default': {{
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }}
}}

AUTH_PASSWORD_VALIDATORS = []

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
'''
    with open(os.path.join(proj_dir, "settings.py"), "w", encoding="utf-8") as f:
        f.write(settings_py)

    urls_py = f'''from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "{cfg['admin_header']}"
admin.site.site_title = "{cfg['admin_title']}"
admin.site.index_title = "Timetable System Management"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('{app_name}.urls')),
]
'''
    with open(os.path.join(proj_dir, "urls.py"), "w", encoding="utf-8") as f:
        f.write(urls_py)

    wsgi_py = f'''import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', '{proj_name}.settings')
application = get_wsgi_application()
'''
    with open(os.path.join(proj_dir, "wsgi.py"), "w", encoding="utf-8") as f:
        f.write(wsgi_py)

    # 3. App package
    app_dir = os.path.join(target_dir, app_name)
    os.makedirs(app_dir, exist_ok=True)

    with open(os.path.join(app_dir, "__init__.py"), "w", encoding="utf-8") as f:
        f.write("")

    apps_py = f'''from django.apps import AppConfig

class TimetableConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = '{app_name}'
    verbose_name = 'Timetable Management'
'''
    with open(os.path.join(app_dir, "apps.py"), "w", encoding="utf-8") as f:
        f.write(apps_py)

    models_py = '''from django.db import models
from django.core.exceptions import ValidationError


class Department(models.Model):
    name = models.CharField(max_length=100, unique=True, help_text="Department name")
    code = models.CharField(max_length=15, unique=True, blank=True, null=True, help_text="e.g. CSC")

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.code})" if self.code else self.name


class Venue(models.Model):
    name = models.CharField(max_length=100, unique=True, help_text="Lecture venue name")
    capacity = models.PositiveIntegerField(blank=True, null=True, help_text="Capacity (optional)")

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

            # Scheduling conflict prevention logic:
            # Overlap occurs when: start_time < existing.end_time AND end_time > existing.start_time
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
        return f"{self.course_code} - {self.day} {self.start_time.strftime('%H:%M')}-{self.end_time.strftime('%H:%M')} ({self.venue.name})"
'''
    with open(os.path.join(app_dir, "models.py"), "w", encoding="utf-8") as f:
        f.write(models_py)

    admin_py = '''from django.contrib import admin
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
'''
    with open(os.path.join(app_dir, "admin.py"), "w", encoding="utf-8") as f:
        f.write(admin_py)

    forms_py = '''from django import forms
from .models import TimetableEntry

class TimetableEntryForm(forms.ModelForm):
    class Meta:
        model = TimetableEntry
        fields = ['course_code', 'course_title', 'department', 'level', 'venue', 'day', 'start_time', 'end_time']
        widgets = {
            'course_code': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. CSC 201'}),
            'course_title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Course Title'}),
            'department': forms.Select(attrs={'class': 'form-select'}),
            'level': forms.Select(attrs={'class': 'form-select'}),
            'venue': forms.Select(attrs={'class': 'form-select'}),
            'day': forms.Select(attrs={'class': 'form-select'}),
            'start_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
        }
'''
    with open(os.path.join(app_dir, "forms.py"), "w", encoding="utf-8") as f:
        f.write(forms_py)

    views_py = '''from django.shortcuts import render, get_object_or_404, redirect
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
    day = request.GET.get('day', '').strip()
    search = request.GET.get('q', '').strip()

    if department_id:
        entries = entries.filter(department_id=department_id)
    if level:
        entries = entries.filter(level=level)
    if day:
        entries = entries.filter(day=day)
    if search:
        entries = entries.filter(
            Q(course_code__icontains=search) |
            Q(course_title__icontains=search) |
            Q(venue__name__icontains=search)
        )

    ordered_entries = sorted(
        entries,
        key=lambda e: (WEEKDAYS.index(e.day) if e.day in WEEKDAYS else 99, e.start_time)
    )

    timetable_by_day = {d: [] for d in WEEKDAYS}
    for entry in ordered_entries:
        if entry.day in timetable_by_day:
            timetable_by_day[entry.day].append(entry)

    departments = Department.objects.all()
    levels = TimetableEntry.LEVEL_CHOICES

    return render(request, 'timetable/timetable_list.html', {
        'entries': ordered_entries,
        'timetable_by_day': timetable_by_day,
        'weekdays': WEEKDAYS,
        'departments': departments,
        'levels': levels,
        'selected_department': department_id,
        'selected_level': level,
        'selected_day': day,
        'search_query': search,
        'total_count': len(ordered_entries),
        'has_filters': bool(department_id or level or day or search),
    })

@login_required(login_url='timetable:login')
def entry_create(request):
    if request.method == 'POST':
        form = TimetableEntryForm(request.POST)
        if form.is_valid():
            entry = form.save()
            messages.success(request, f"Scheduled {entry.course_code} ({entry.day} at {entry.venue.name}) successfully!")
            return redirect('timetable:list')
    else:
        form = TimetableEntryForm()
    return render(request, 'timetable/timetable_form.html', {
        'form': form,
        'title': 'Add Timetable Entry',
        'button_text': 'Add Entry',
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
        'title': f'Edit Entry: {entry.course_code}',
        'button_text': 'Save Changes',
        'entry': entry,
    })

@login_required(login_url='timetable:login')
def entry_delete(request, pk):
    entry = get_object_or_404(TimetableEntry, pk=pk)
    if request.method == 'POST':
        code = entry.course_code
        entry.delete()
        messages.success(request, f"Timetable entry for {code} was deleted.")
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
            messages.success(request, f"Welcome, {user.username}! Admin privileges activated.")
            return redirect('timetable:list')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'timetable/login.html', {'form': form})

def admin_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('timetable:list')
'''
    with open(os.path.join(app_dir, "views.py"), "w", encoding="utf-8") as f:
        f.write(views_py)

    urls_app_py = '''from django.urls import path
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
'''
    with open(os.path.join(app_dir, "urls.py"), "w", encoding="utf-8") as f:
        f.write(urls_app_py)

    tests_py = '''from datetime import time
from django.test import TestCase, Client
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Department, Venue, TimetableEntry

class TimetableTestCase(TestCase):
    def setUp(self):
        self.dept = Department.objects.create(name="Test Dept", code="TST")
        self.venue = Venue.objects.create(name="Test Hall", capacity=100)
        self.entry = TimetableEntry.objects.create(
            course_code="TST 101",
            course_title="Test Course",
            department=self.dept,
            level="100",
            venue=self.venue,
            day="Monday",
            start_time=time(9, 0),
            end_time=time(11, 0),
        )

    def test_conflict_rejected(self):
        duplicate = TimetableEntry(
            course_code="TST 102",
            course_title="Conflict Course",
            department=self.dept,
            level="100",
            venue=self.venue,
            day="Monday",
            start_time=time(10, 0),
            end_time=time(12, 0),
        )
        with self.assertRaises(ValidationError):
            duplicate.clean()

    def test_filter_department(self):
        c = Client()
        res = c.get(reverse('timetable:list'), {'department': self.dept.id})
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, "TST 101")
'''
    with open(os.path.join(app_dir, "tests.py"), "w", encoding="utf-8") as f:
        f.write(tests_py)

    # 4. Management commands
    cmd_dir = os.path.join(app_dir, "management", "commands")
    os.makedirs(cmd_dir, exist_ok=True)
    with open(os.path.join(app_dir, "management", "__init__.py"), "w", encoding="utf-8") as f:
        f.write("")
    with open(os.path.join(cmd_dir, "__init__.py"), "w", encoding="utf-8") as f:
        f.write("")

    seed_py = f'''from datetime import time
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from {app_name}.models import Department, Venue, TimetableEntry

class Command(BaseCommand):
    help = "Seed sample data"

    def handle(self, *args, **kwargs):
        # Admin user
        admin_u = "{cfg['admin_user']}"
        admin_p = "{cfg['admin_pass']}"
        if not User.objects.filter(username=admin_u).exists():
            User.objects.create_superuser(admin_u, f"{{admin_u}}@example.com", admin_p)
            self.stdout.write(self.style.SUCCESS(f"Created admin: {{admin_u}} / {{admin_p}}"))

        # Depts
        dept_map = {{}}
        depts_data = {cfg['departments']}
        for name, code in depts_data:
            d, _ = Department.objects.get_or_create(name=name, defaults={{"code": code}})
            dept_map[code] = d

        # Venues
        venue_map = {{}}
        venues_data = {cfg['venues']}
        for name, cap in venues_data:
            v, _ = Venue.objects.get_or_create(name=name, defaults={{"capacity": cap}})
            venue_map[name] = v

        # Entries
        raw_entries = {cfg['sample_entries']}
        count = 0
        for code, title, d_code, lvl, v_name, day, s_str, e_str in raw_entries:
            sh, sm = map(int, s_str.split(':'))
            eh, em = map(int, e_str.split(':'))
            st = time(sh, sm)
            et = time(eh, em)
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
        self.stdout.write(self.style.SUCCESS(f"Seeded {{count}} timetable entries!"))
'''
    with open(os.path.join(cmd_dir, "seed_data.py"), "w", encoding="utf-8") as f:
        f.write(seed_py)

    # 5. Templates
    tpl_dir = os.path.join(app_dir, "templates", "timetable")
    os.makedirs(tpl_dir, exist_ok=True)

    base_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{% block title %}}{cfg['brand_name']}{{% endblock %}}</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css" rel="stylesheet">
    <style>
        :root {{
            --primary-color: {cfg['primary_color']};
            --primary-dark: {cfg['primary_dark']};
        }}
        body {{
            background-color: #f8fafc;
            font-family: system-ui, -apple-system, sans-serif;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
        }}
        .navbar-custom {{
            background-color: {cfg['primary_dark']};
        }}
        .day-header {{
            background: linear-gradient(135deg, {cfg['primary_dark']}, {cfg['primary_color']});
            color: white;
            border-radius: 10px 10px 0 0;
            padding: 12px 20px;
        }}
        .badge-code {{
            background-color: {cfg['primary_color']};
            color: white;
            font-weight: 700;
        }}
        .badge-venue {{
            background-color: {cfg['accent_bg']};
            color: {cfg['primary_dark']};
            font-weight: 600;
            border: 1px solid #cbd5e1;
        }}
        .btn-theme {{
            background-color: {cfg['primary_color']};
            color: white;
        }}
        .btn-theme:hover {{
            background-color: {cfg['primary_dark']};
            color: white;
        }}
        footer {{
            margin-top: auto;
            background-color: white;
            border-top: 1px solid #e2e8f0;
        }}
    </style>
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark navbar-custom sticky-top shadow-sm">
        <div class="container">
            <a class="navbar-brand d-flex align-items-center gap-2" href="{{% url 'timetable:list' %}}">
                <i class="bi bi-calendar3-week"></i>
                <span class="fw-bold">{cfg['brand_name']}</span>
            </a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navContent">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navContent">
                <ul class="navbar-nav me-auto mb-2 mb-lg-0">
                    <li class="nav-item">
                        <a class="nav-link active" href="{{% url 'timetable:list' %}}">
                            <i class="bi bi-table me-1"></i> Weekly Timetable
                        </a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" href="{{% url 'timetable:entry_create' %}}">
                            <i class="bi bi-plus-circle me-1"></i> Add Entry
                        </a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" href="/admin/" target="_blank">
                            <i class="bi bi-shield-lock me-1"></i> Admin Portal
                        </a>
                    </li>
                </ul>
                <div class="d-flex align-items-center gap-2">
                    {{% if user.is_authenticated %}}
                        <span class="navbar-text text-light small me-2">
                            <i class="bi bi-person-check-fill text-warning"></i> Admin: <strong>{{{{ user.username }}}}</strong>
                        </span>
                        <a href="{{% url 'timetable:logout' %}}" class="btn btn-outline-light btn-sm">Logout</a>
                    {{% else %}}
                        <a href="{{% url 'timetable:login' %}}" class="btn btn-light btn-sm fw-semibold">Admin Login</a>
                    {{% endif %}}
                </div>
            </div>
        </div>
    </nav>

    <main class="container my-4">
        {{% if messages %}}
            {{% for message in messages %}}
                <div class="alert alert-{{% if message.tags == 'error' %}}danger{{% elif message.tags == 'info' %}}info{{% else %}}success{{% endif %}} alert-dismissible fade show" role="alert">
                    {{{{ message }}}}
                    <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
                </div>
            {{% endfor %}}
        {{% endif %}}

        {{% block content %}}{{% endblock %}}
    </main>

    <footer class="py-3 text-center text-muted small">
        <div class="container">
            <p class="mb-0">{cfg['brand_name']} &bull; Class Project &bull; Built with Django</p>
        </div>
    </footer>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
'''
    with open(os.path.join(tpl_dir, "base.html"), "w", encoding="utf-8") as f:
        f.write(base_html)

    list_html = f'''{{% extends "timetable/base.html" %}}

{{% block title %}}{cfg['brand_name']} - Weekly Class Schedule{{% endblock %}}

{{% block content %}}
<div class="row mb-4">
    <div class="col-12 d-flex flex-wrap justify-content-between align-items-center gap-3">
        <div>
            <h2 class="fw-bold mb-1"><i class="bi bi-calendar-range me-2 text-success"></i>Weekly Class Timetable</h2>
            <p class="text-muted mb-0">Monday to Friday schedule with venue conflict prevention and department filtering.</p>
        </div>
        <div>
            <a href="{{% url 'timetable:entry_create' %}}" class="btn btn-theme shadow-sm">
                <i class="bi bi-plus-lg me-1"></i> Add Timetable Entry
            </a>
        </div>
    </div>
</div>

<!-- Filters -->
<div class="card mb-4 shadow-sm">
    <div class="card-body p-3 p-md-4">
        <form method="get" class="row g-3 align-items-end">
            <div class="col-md-3 col-sm-6">
                <label for="department" class="form-label fw-semibold small text-secondary">Department</label>
                <select name="department" id="department" class="form-select">
                    <option value="">All Departments</option>
                    {{% for dept in departments %}}
                        <option value="{{{{ dept.id }}}}" {{% if selected_department == dept.id|stringformat:"s" %}}selected{{% endif %}}>
                            {{{{ dept.name }}}}
                        </option>
                    {{% endfor %}}
                </select>
            </div>
            <div class="col-md-3 col-sm-6">
                <label for="level" class="form-label fw-semibold small text-secondary">Academic Level</label>
                <select name="level" id="level" class="form-select">
                    <option value="">All Levels</option>
                    {{% for code, label in levels %}}
                        <option value="{{{{ code }}}}" {{% if selected_level == code %}}selected{{% endif %}}>
                            {{{{ label }}}}
                        </option>
                    {{% endfor %}}
                </select>
            </div>
            <div class="col-md-2 col-sm-6">
                <label for="day" class="form-label fw-semibold small text-secondary">Day</label>
                <select name="day" id="day" class="form-select">
                    <option value="">Mon - Fri (All)</option>
                    {{% for d in weekdays %}}
                        <option value="{{{{ d }}}}" {{% if selected_day == d %}}selected{{% endif %}}>{{{{ d }}}}</option>
                    {{% endfor %}}
                </select>
            </div>
            <div class="col-md-2 col-sm-6">
                <label for="q" class="form-label fw-semibold small text-secondary">Search</label>
                <input type="text" name="q" id="q" value="{{{{ search_query }}}}" class="form-control" placeholder="Code, title, venue">
            </div>
            <div class="col-md-2 col-sm-12 d-flex gap-2">
                <button type="submit" class="btn btn-theme w-100">Filter</button>
                {{% if has_filters %}}
                    <a href="{{% url 'timetable:list' %}}" class="btn btn-outline-secondary" title="Reset"><i class="bi bi-x-lg"></i></a>
                {{% endif %}}
            </div>
        </form>
    </div>
</div>

<!-- Weekly Timetable Cards -->
<div class="row g-4">
    {{% for day, day_entries in timetable_by_day.items %}}
        {{% if not selected_day or selected_day == day %}}
            <div class="col-12">
                <div class="card shadow-sm border-0">
                    <div class="day-header d-flex justify-content-between align-items-center">
                        <h5 class="mb-0 fw-bold"><i class="bi bi-calendar3 me-2"></i>{{{{ day }}}}</h5>
                        <span class="badge bg-light text-dark">{{{{ day_entries|length }}}} Classes</span>
                    </div>
                    <div class="card-body p-0">
                        {{% if day_entries %}}
                            <div class="table-responsive">
                                <table class="table table-hover align-middle mb-0">
                                    <thead class="table-light">
                                        <tr>
                                            <th>Time</th>
                                            <th>Course Code</th>
                                            <th>Course Title</th>
                                            <th>Department</th>
                                            <th>Level</th>
                                            <th>Lecture Venue</th>
                                            {{% if user.is_authenticated %}}
                                                <th class="text-end">Actions</th>
                                            {{% endif %}}
                                        </tr>
                                    </thead>
                                    <tbody>
                                        {{% for entry in day_entries %}}
                                            <tr>
                                                <td>
                                                    <span class="badge bg-light text-dark border">
                                                        <i class="bi bi-clock me-1"></i>
                                                        {{{{ entry.start_time|time:"g:i A" }}}} - {{{{ entry.end_time|time:"g:i A" }}}}
                                                    </span>
                                                </td>
                                                <td><span class="badge badge-code">{{{{ entry.course_code }}}}</span></td>
                                                <td class="fw-semibold">{{{{ entry.course_title }}}}</td>
                                                <td><span class="badge bg-secondary-subtle text-secondary">{{{{ entry.department.name }}}}</span></td>
                                                <td><span class="badge bg-warning-subtle text-dark">{{{{ entry.get_level_display }}}}</span></td>
                                                <td><span class="badge badge-venue"><i class="bi bi-geo-alt me-1"></i>{{{{ entry.venue.name }}}}</span></td>
                                                {{% if user.is_authenticated %}}
                                                    <td class="text-end">
                                                        <div class="btn-group btn-group-sm">
                                                            <a href="{{% url 'timetable:entry_edit' entry.pk %}}" class="btn btn-outline-primary" title="Edit"><i class="bi bi-pencil"></i></a>
                                                            <a href="{{% url 'timetable:entry_delete' entry.pk %}}" class="btn btn-outline-danger" title="Delete"><i class="bi bi-trash"></i></a>
                                                        </div>
                                                    </td>
                                                {{% endif %}}
                                            </tr>
                                        {{% endfor %}}
                                    </tbody>
                                </table>
                            </div>
                        {{% else %}}
                            <div class="p-4 text-center text-muted">No classes scheduled for {{{{ day }}}}.</div>
                        {{% endif %}}
                    </div>
                </div>
            </div>
        {{% endif %}}
    {{% endfor %}}
</div>

{{% if not user.is_authenticated %}}
    <div class="alert alert-secondary mt-4 d-flex align-items-center gap-3">
        <i class="bi bi-info-circle fs-4"></i>
        <div>
            Admin Access: <a href="{{% url 'timetable:login' %}}" class="fw-bold">Login here</a> with username: <code>{cfg['admin_user']}</code> | password: <code>{cfg['admin_pass']}</code> to add, edit, or delete classes.
        </div>
    </div>
{{% endif %}}
{{% endblock %}}
'''
    with open(os.path.join(tpl_dir, "timetable_list.html"), "w", encoding="utf-8") as f:
        f.write(list_html)

    form_html = f'''{{% extends "timetable/base.html" %}}
{{% block title %}}{{{{ title }}}} - {cfg['brand_name']}{{% endblock %}}

{{% block content %}}
<div class="row justify-content-center">
    <div class="col-md-8">
        <div class="card shadow-sm">
            <div class="card-header bg-white py-3 border-bottom">
                <h4 class="mb-0 fw-bold">{{{{ title }}}}</h4>
            </div>
            <div class="card-body p-4">
                <div class="alert alert-info small mb-3">
                    <i class="bi bi-shield-check me-1"></i>
                    <strong>Conflict Prevention Active:</strong> Two classes cannot be scheduled at the same venue at the same time.
                </div>

                {{% if form.non_field_errors %}}
                    <div class="alert alert-danger">
                        {{% for error in form.non_field_errors %}}
                            <p class="mb-0">{{{{ error }}}}</p>
                        {{% endfor %}}
                    </div>
                {{% endif %}}

                <form method="post">
                    {{% csrf_token %}}
                    <div class="row g-3">
                        <div class="col-md-4">
                            <label class="form-label fw-semibold">Course Code</label>
                            {{{{ form.course_code }}}}
                            {{% if form.course_code.errors %}}<div class="text-danger small">{{{{ form.course_code.errors.0 }}}}</div>{{% endif %}}
                        </div>
                        <div class="col-md-8">
                            <label class="form-label fw-semibold">Course Title</label>
                            {{{{ form.course_title }}}}
                            {{% if form.course_title.errors %}}<div class="text-danger small">{{{{ form.course_title.errors.0 }}}}</div>{{% endif %}}
                        </div>
                        <div class="col-md-6">
                            <label class="form-label fw-semibold">Department</label>
                            {{{{ form.department }}}}
                        </div>
                        <div class="col-md-6">
                            <label class="form-label fw-semibold">Academic Level</label>
                            {{{{ form.level }}}}
                        </div>
                        <div class="col-md-6">
                            <label class="form-label fw-semibold">Lecture Venue</label>
                            {{{{ form.venue }}}}
                        </div>
                        <div class="col-md-6">
                            <label class="form-label fw-semibold">Day of Week</label>
                            {{{{ form.day }}}}
                        </div>
                        <div class="col-md-6">
                            <label class="form-label fw-semibold">Start Time</label>
                            {{{{ form.start_time }}}}
                        </div>
                        <div class="col-md-6">
                            <label class="form-label fw-semibold">End Time</label>
                            {{{{ form.end_time }}}}
                            {{% if form.end_time.errors %}}<div class="text-danger small">{{{{ form.end_time.errors.0 }}}}</div>{{% endif %}}
                        </div>
                    </div>
                    <div class="mt-4 d-flex justify-content-between">
                        <a href="{{% url 'timetable:list' %}}" class="btn btn-outline-secondary">Cancel</a>
                        <button type="submit" class="btn btn-theme px-4">{{{{ button_text }}}}</button>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
{{% endblock %}}
'''
    with open(os.path.join(tpl_dir, "timetable_form.html"), "w", encoding="utf-8") as f:
        f.write(form_html)

    delete_html = '''{% extends "timetable/base.html" %}
{% block title %}Confirm Delete{% endblock %}

{% block content %}
<div class="row justify-content-center">
    <div class="col-md-6">
        <div class="card shadow-sm border-danger">
            <div class="card-header bg-danger text-white py-3">
                <h5 class="mb-0 fw-bold">Confirm Deletion</h5>
            </div>
            <div class="card-body p-4">
                <p>Are you sure you want to delete <strong>{{ entry.course_code }} - {{ entry.course_title }}</strong>?</p>
                <p class="text-muted small">Day: {{ entry.day }} | Venue: {{ entry.venue.name }} | Time: {{ entry.start_time }} - {{ entry.end_time }}</p>
                <form method="post">
                    {% csrf_token %}
                    <div class="d-flex justify-content-between mt-4">
                        <a href="{% url 'timetable:list' %}" class="btn btn-outline-secondary">Cancel</a>
                        <button type="submit" class="btn btn-danger">Confirm Delete</button>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}
'''
    with open(os.path.join(tpl_dir, "timetable_confirm_delete.html"), "w", encoding="utf-8") as f:
        f.write(delete_html)

    login_html = f'''{{% extends "timetable/base.html" %}}
{{% block title %}}Admin Login - {cfg['brand_name']}{{% endblock %}}

{{% block content %}}
<div class="row justify-content-center">
    <div class="col-md-5">
        <div class="card shadow-sm">
            <div class="card-header bg-dark text-white py-3 text-center">
                <h4 class="mb-0 fw-bold">Admin Portal Login</h4>
                <p class="text-secondary small mb-0">{cfg['brand_name']}</p>
            </div>
            <div class="card-body p-4">
                <div class="alert alert-secondary small mb-3">
                    Username: <code>{cfg['admin_user']}</code> | Password: <code>{cfg['admin_pass']}</code>
                </div>
                <form method="post">
                    {{% csrf_token %}}
                    <div class="mb-3">
                        <label class="form-label fw-semibold">Username</label>
                        <input type="text" name="username" class="form-control" required autofocus>
                    </div>
                    <div class="mb-4">
                        <label class="form-label fw-semibold">Password</label>
                        <input type="password" name="password" class="form-control" required>
                    </div>
                    <button type="submit" class="btn btn-theme w-100 py-2">Sign In</button>
                </form>
            </div>
        </div>
    </div>
</div>
{{% endblock %}}
'''
    with open(os.path.join(tpl_dir, "login.html"), "w", encoding="utf-8") as f:
        f.write(login_html)

    # 6. README.md
    readme_content = f'''# {cfg['brand_name']} - Timetable Management System

A standalone, simple Django timetable web application fulfilling all Question 1 requirements.

## 🚀 How to Run
```bash
# 1. Enter this project folder
cd {cfg['folder']}

# 2. Run the development server
python manage.py runserver
```
Then visit: **http://127.0.0.1:8000/**

## 🔐 Admin Credentials
- **Username:** `{cfg['admin_user']}`
- **Password:** `{cfg['admin_pass']}`
- **Admin Panel:** `http://127.0.0.1:8000/admin/`

## 📋 Features Aligned with Question 1
a. Weekly Timetable (Monday through Friday)  
b. Displays Course Code, Course Title, Venue, Day, Time  
c. Administrator can Add, Edit, Delete entries  
d. Venue Scheduling Conflict Prevention: Blocks double-booking the same venue at overlapping times  
e. Filtering by Department and Academic Level  

## 🧪 Run Tests
```bash
python manage.py test timetable
```
'''
    with open(os.path.join(target_dir, "README.md"), "w", encoding="utf-8") as f:
        f.write(readme_content)

    # 7. Run migrations and seed data
    print(f"Applying migrations for {cfg['folder']}...")
    subprocess.run([sys.executable, "manage.py", "makemigrations", app_name], cwd=target_dir, check=True)
    subprocess.run([sys.executable, "manage.py", "migrate"], cwd=target_dir, check=True)
    subprocess.run([sys.executable, "manage.py", "test", app_name], cwd=target_dir, check=True)
    subprocess.run([sys.executable, "manage.py", "seed_data"], cwd=target_dir, check=True)
    print(f"Successfully configured and seeded {cfg['folder']}!")


if __name__ == "__main__":
    for p in PROJECTS_CONFIG:
        generate_project(p)
    print("\nALL 3 PROJECTS CREATED SUCCESSFULLY!")
