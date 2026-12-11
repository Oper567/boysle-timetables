import os
import sqlite3

BASE_DIR = r"c:\Users\HP\boysle"

# ==============================================================================
# 17 COMPLETELY DISTINCT PROJECT THEMES, FONTS, SHELLS & LAYOUTS
# ==============================================================================
EDITIONS = [
    {
        "num": 0,
        "folder": "",
        "proj_name": "timetable_system",
        "brand": "Boysle University Timetable",
        "tagline": "Central Academic Scheduling Command",
        "admin_user": "admin",
        "admin_pass": "admin123",
        "arch": "saas_command",
        "fonts": "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap",
        "font_body": "'Inter', system-ui, sans-serif",
        "font_head": "'Inter', system-ui, sans-serif",
        "palette": {
            "bg": "#f3f6fc",
            "surface": "#ffffff",
            "surface2": "#f8fafc",
            "text": "#0f172a",
            "muted": "#64748b",
            "primary": "#4f46e5",
            "primary2": "#0ea5e9",
            "soft": "#eef2ff",
            "border": "#e2e8f0",
        },
    },
    {
        "num": 1,
        "folder": "person1_timetable",
        "proj_name": "beacon_system",
        "brand": "Beacon College",
        "tagline": "School of Computing & Informatics",
        "admin_user": "admin1",
        "admin_pass": "password123",
        "arch": "neo_brutalist",
        "fonts": "https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=JetBrains+Mono:wght@500;700&display=swap",
        "font_body": "'Space Grotesk', system-ui, sans-serif",
        "font_head": "'Space Grotesk', system-ui, sans-serif",
        "palette": {
            "bg": "#fefce8",
            "surface": "#ffffff",
            "surface2": "#ecfccb",
            "text": "#18181b",
            "muted": "#52525b",
            "primary": "#84cc16",
            "primary2": "#facc15",
            "soft": "#bef264",
            "border": "#18181b",
        },
    },
    {
        "num": 2,
        "folder": "person2_timetable",
        "proj_name": "apex_system",
        "brand": "Apex Engineering",
        "tagline": "Faculty of Mechanical, Civil & Electrical",
        "admin_user": "admin2",
        "admin_pass": "password123",
        "arch": "blueprint_cad",
        "fonts": "https://fonts.googleapis.com/css2?family=Barlow:wght@400;600;700&family=IBM+Plex+Mono:wght@400;600;700&display=swap",
        "font_body": "'Barlow', system-ui, sans-serif",
        "font_head": "'IBM Plex Mono', monospace",
        "palette": {
            "bg": "#071b33",
            "surface": "#0b2747",
            "surface2": "#10355e",
            "text": "#f0f9ff",
            "muted": "#93c5fd",
            "primary": "#38bdf8",
            "primary2": "#fbbf24",
            "soft": "rgba(56, 189, 248, 0.14)",
            "border": "#1e4b7a",
        },
    },
    {
        "num": 3,
        "folder": "person3_timetable",
        "proj_name": "horizon_system",
        "brand": "Horizon Business School",
        "tagline": "Management, Economics & Finance Gazette",
        "admin_user": "admin3",
        "admin_pass": "password123",
        "arch": "editorial_broadsheet",
        "fonts": "https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700;800&family=Source+Sans+3:wght@400;600;700&display=swap",
        "font_body": "'Source Sans 3', system-ui, sans-serif",
        "font_head": "'Playfair Display', Georgia, serif",
        "palette": {
            "bg": "#faf6ef",
            "surface": "#fffdf9",
            "surface2": "#f3ece1",
            "text": "#1c1917",
            "muted": "#78716c",
            "primary": "#881337",
            "primary2": "#b45309",
            "soft": "#fdf2f4",
            "border": "#d6cfc4",
        },
    },
    {
        "num": 4,
        "folder": "person4_timetable",
        "proj_name": "nova_system",
        "brand": "Nova Health Sciences",
        "tagline": "Clinical & Medical Lecture Portal",
        "admin_user": "admin4",
        "admin_pass": "password123",
        "arch": "glass_bioluminescent",
        "fonts": "https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap",
        "font_body": "'Plus Jakarta Sans', system-ui, sans-serif",
        "font_head": "'Plus Jakarta Sans', system-ui, sans-serif",
        "palette": {
            "bg": "#06131f",
            "surface": "rgba(15, 36, 56, 0.72)",
            "surface2": "rgba(22, 52, 78, 0.85)",
            "text": "#f0fdfa",
            "muted": "#99f6e4",
            "primary": "#06b6d4",
            "primary2": "#10b981",
            "soft": "rgba(6, 182, 212, 0.16)",
            "border": "rgba(94, 234, 212, 0.25)",
        },
    },
    {
        "num": 5,
        "folder": "person5_timetable",
        "proj_name": "crestview_system",
        "brand": "Crestview Law & Humanities",
        "tagline": "Chambers, Jurisprudence & Liberal Arts",
        "admin_user": "admin5",
        "admin_pass": "password123",
        "arch": "oxford_dossier",
        "fonts": "https://fonts.googleapis.com/css2?family=Libre+Baskerville:wght@400;700&family=Lato:wght@400;700&display=swap",
        "font_body": "'Lato', system-ui, sans-serif",
        "font_head": "'Libre Baskerville', Georgia, serif",
        "palette": {
            "bg": "#f5efe6",
            "surface": "#fffcf7",
            "surface2": "#ebe3d5",
            "text": "#292018",
            "muted": "#6e5f52",
            "primary": "#7f1d1d",
            "primary2": "#a16207",
            "soft": "#fef2f2",
            "border": "#d6cbb8",
        },
    },
    {
        "num": 6,
        "folder": "person6_timetable",
        "proj_name": "summit_system",
        "brand": "Summit Architecture",
        "tagline": "School of Spatial & Environmental Design",
        "admin_user": "admin6",
        "admin_pass": "password123",
        "arch": "swiss_bauhaus",
        "fonts": "https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=Work+Sans:wght@400;500;600;700&display=swap",
        "font_body": "'Work Sans', system-ui, sans-serif",
        "font_head": "'Syne', system-ui, sans-serif",
        "palette": {
            "bg": "#ffffff",
            "surface": "#ffffff",
            "surface2": "#f4f4f5",
            "text": "#09090b",
            "muted": "#52525b",
            "primary": "#dc2626",
            "primary2": "#09090b",
            "soft": "#fee2e2",
            "border": "#09090b",
        },
    },
    {
        "num": 7,
        "folder": "person7_timetable",
        "proj_name": "sterling_system",
        "brand": "Sterling Natural Sciences",
        "tagline": "Physics, Chemistry, Biology & Maths",
        "admin_user": "admin7",
        "admin_pass": "password123",
        "arch": "kanban_5col",
        "fonts": "https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&display=swap",
        "font_body": "'Outfit', system-ui, sans-serif",
        "font_head": "'Outfit', system-ui, sans-serif",
        "palette": {
            "bg": "#eef2f7",
            "surface": "#ffffff",
            "surface2": "#f8fafc",
            "text": "#0f172a",
            "muted": "#64748b",
            "primary": "#0284c7",
            "primary2": "#2563eb",
            "soft": "#e0f2fe",
            "border": "#dbe4ef",
        },
    },
    {
        "num": 8,
        "folder": "person8_timetable",
        "proj_name": "greenfield_system",
        "brand": "Greenfield Agriculture",
        "tagline": "Agronomy, Soil & Sustainable Ecology",
        "admin_user": "admin8",
        "admin_pass": "password123",
        "arch": "botanical_pebble",
        "fonts": "https://fonts.googleapis.com/css2?family=Fraunces:wght@600;700&family=Nunito:wght@400;600;700&display=swap",
        "font_body": "'Nunito', system-ui, sans-serif",
        "font_head": "'Fraunces', Georgia, serif",
        "palette": {
            "bg": "#f2f5ee",
            "surface": "#ffffff",
            "surface2": "#e6ede0",
            "text": "#1b2e1e",
            "muted": "#4f6853",
            "primary": "#15803d",
            "primary2": "#c2410c",
            "soft": "#dcfce7",
            "border": "#cfe0cb",
        },
    },
    {
        "num": 9,
        "folder": "person9_timetable",
        "proj_name": "meridian_system",
        "brand": "Meridian Education",
        "tagline": "Pedagogy, Curriculum & Teaching Arts",
        "admin_user": "admin9",
        "admin_pass": "password123",
        "arch": "bento_pastel",
        "fonts": "https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap",
        "font_body": "'Manrope', system-ui, sans-serif",
        "font_head": "'Manrope', system-ui, sans-serif",
        "palette": {
            "bg": "#f5f3ff",
            "surface": "#ffffff",
            "surface2": "#ede9fe",
            "text": "#1e1b4b",
            "muted": "#6d28d9",
            "primary": "#7c3aed",
            "primary2": "#ec4899",
            "soft": "#f3e8ff",
            "border": "#ddd6fe",
        },
    },
    {
        "num": 10,
        "folder": "person10_timetable",
        "proj_name": "pacific_system",
        "brand": "Pacific Maritime",
        "tagline": "Marine Engineering & Nautical Operations",
        "admin_user": "admin10",
        "admin_pass": "password123",
        "arch": "maritime_logbook",
        "fonts": "https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Space+Mono:wght@400;700&display=swap",
        "font_body": "'DM Sans', system-ui, sans-serif",
        "font_head": "'Space Mono', monospace",
        "palette": {
            "bg": "#edf4fc",
            "surface": "#ffffff",
            "surface2": "#e2ecf8",
            "text": "#0c2d57",
            "muted": "#47698f",
            "primary": "#0c2d57",
            "primary2": "#ea580c",
            "soft": "#ffedd5",
            "border": "#c7d8ec",
        },
    },
    {
        "num": 11,
        "folder": "person11_timetable",
        "proj_name": "rosewood_system",
        "brand": "Rosewood Creative Arts",
        "tagline": "Fine Arts, Cinema, Music & Stage",
        "admin_user": "admin11",
        "admin_pass": "password123",
        "arch": "gallery_mosaic",
        "fonts": "https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Karla:wght@400;500;700&display=swap",
        "font_body": "'Karla', system-ui, sans-serif",
        "font_head": "'Cormorant Garamond', Georgia, serif",
        "palette": {
            "bg": "#fff5f7",
            "surface": "#ffffff",
            "surface2": "#ffe4e8",
            "text": "#2e1026",
            "muted": "#834d6c",
            "primary": "#be185d",
            "primary2": "#6b21a8",
            "soft": "#fce7f3",
            "border": "#fbcfe8",
        },
    },
    {
        "num": 12,
        "folder": "person12_timetable",
        "proj_name": "vanguard_system",
        "brand": "Vanguard Computing & AI",
        "tagline": "Data Science, Robotics & Cloud Labs",
        "admin_user": "admin12",
        "admin_pass": "password123",
        "arch": "cyber_ide",
        "fonts": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Inter:wght@400;600;700&display=swap",
        "font_body": "'Inter', system-ui, sans-serif",
        "font_head": "'JetBrains Mono', monospace",
        "palette": {
            "bg": "#09090b",
            "surface": "#121216",
            "surface2": "#1c1c22",
            "text": "#fafafa",
            "muted": "#a1a1aa",
            "primary": "#10b981",
            "primary2": "#a855f7",
            "soft": "rgba(16, 185, 129, 0.14)",
            "border": "#27272a",
        },
    },
    {
        "num": 13,
        "folder": "person13_timetable",
        "proj_name": "veridian_system",
        "brand": "Veridian Public Health",
        "tagline": "Epidemiology, Nutrition & Community Care",
        "admin_user": "admin13",
        "admin_pass": "password123",
        "arch": "clinical_rail",
        "fonts": "https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;600;700&display=swap",
        "font_body": "'Rubik', system-ui, sans-serif",
        "font_head": "'Rubik', system-ui, sans-serif",
        "palette": {
            "bg": "#f0fdf9",
            "surface": "#ffffff",
            "surface2": "#e6f9f3",
            "text": "#064e3b",
            "muted": "#047857",
            "primary": "#059669",
            "primary2": "#0284c7",
            "soft": "#d1fae5",
            "border": "#a7f3d0",
        },
    },
    {
        "num": 14,
        "folder": "person14_timetable",
        "proj_name": "aurora_system",
        "brand": "Aurora Aviation & Aerospace",
        "tagline": "Aeronautics, Avionics & Flight Ops",
        "admin_user": "admin14",
        "admin_pass": "password123",
        "arch": "cockpit_hud",
        "fonts": "https://fonts.googleapis.com/css2?family=Rajdhani:wght@600;700&family=Inter:wght@400;500;600&display=swap",
        "font_body": "'Inter', system-ui, sans-serif",
        "font_head": "'Rajdhani', system-ui, sans-serif",
        "palette": {
            "bg": "#0a0e17",
            "surface": "#111827",
            "surface2": "#1a2234",
            "text": "#f8fafc",
            "muted": "#94a3b8",
            "primary": "#f59e0b",
            "primary2": "#38bdf8",
            "soft": "rgba(245, 158, 11, 0.14)",
            "border": "#2a354b",
        },
    },
    {
        "num": 15,
        "folder": "person15_timetable",
        "proj_name": "citrus_system",
        "brand": "Coral & Cobalt Media College",
        "tagline": "Journalism, Film & Broadcast Hub",
        "admin_user": "admin15",
        "admin_pass": "password123",
        "arch": "right_dock_media",
        "fonts": "https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;700;800&family=Inter:wght@400;500;600&display=swap",
        "font_body": "'Inter', system-ui, sans-serif",
        "font_head": "'Bricolage Grotesque', system-ui, sans-serif",
        "palette": {
            "bg": "#faf7f2",
            "surface": "#ffffff",
            "surface2": "#f4efe7",
            "text": "#1c1917",
            "muted": "#78716c",
            "primary": "#f43f5e",
            "primary2": "#2563eb",
            "soft": "#ffe4e6",
            "border": "#e7e0d6",
        },
    },
    {
        "num": 16,
        "folder": "person16_timetable",
        "proj_name": "nordic_system",
        "brand": "Nordic Industrial Polytechnic",
        "tagline": "Mechatronics, Energy & Automation",
        "admin_user": "admin16",
        "admin_pass": "password123",
        "arch": "nordic_timeline",
        "fonts": "https://fonts.googleapis.com/css2?family=Lexend:wght@400;500;600;700&display=swap",
        "font_body": "'Lexend', system-ui, sans-serif",
        "font_head": "'Lexend', system-ui, sans-serif",
        "palette": {
            "bg": "#e9eff6",
            "surface": "rgba(255,255,255,0.92)",
            "surface2": "#f1f5f9",
            "text": "#0f172a",
            "muted": "#64748b",
            "primary": "#6d28d9",
            "primary2": "#0891b2",
            "soft": "#ede9fe",
            "border": "#d1dbe8",
        },
    },
]

# ==============================================================================
# SHARED PYTHON MODULES (clean forms, views with /manage/, urls)
# ==============================================================================
FORMS_PY = '''from django import forms
from .models import TimetableEntry, Department, Venue


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['name', 'code']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'e.g. Computer Science'}),
            'code': forms.TextInput(attrs={'placeholder': 'e.g. CSC (optional)'}),
        }


class VenueForm(forms.ModelForm):
    class Meta:
        model = Venue
        fields = ['name', 'capacity']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'e.g. Lecture Theatre 1'}),
            'capacity': forms.NumberInput(attrs={'placeholder': 'e.g. 120 (optional)', 'min': 1}),
        }


class TimetableEntryForm(forms.ModelForm):
    class Meta:
        model = TimetableEntry
        fields = ['course_code', 'course_title', 'department', 'level', 'venue', 'day', 'start_time', 'end_time']
        widgets = {
            'course_code': forms.TextInput(attrs={'placeholder': 'e.g. CSC 201'}),
            'course_title': forms.TextInput(attrs={'placeholder': 'e.g. Data Structures and Algorithms'}),
            'start_time': forms.TimeInput(attrs={'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'type': 'time'}),
        }
'''

VIEWS_PY = '''from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import TimetableEntry, Department, Venue
from .forms import TimetableEntryForm, DepartmentForm, VenueForm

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
    if day and day in WEEKDAYS:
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

    return render(request, 'timetable/timetable_list.html', {
        'entries': ordered_entries,
        'timetable_by_day': timetable_by_day,
        'weekdays': WEEKDAYS,
        'departments': Department.objects.all(),
        'levels': TimetableEntry.LEVEL_CHOICES,
        'selected_department': department_id,
        'selected_level': level,
        'selected_day': day,
        'search_query': search,
        'total_count': len(ordered_entries),
        'dept_count': Department.objects.count(),
        'venue_count': Venue.objects.count(),
        'entry_count': TimetableEntry.objects.count(),
        'has_filters': bool(department_id or level or day or search),
    })


@login_required(login_url='timetable:login')
def manage_resources(request):
    dept_form = DepartmentForm()
    venue_form = VenueForm()

    if request.method == 'POST':
        action = request.POST.get('action', '')
        if action == 'add_dept':
            dept_form = DepartmentForm(request.POST)
            if dept_form.is_valid():
                d = dept_form.save()
                messages.success(request, f"Department '{d.name}' added.")
                return redirect('timetable:manage')
        elif action == 'add_venue':
            venue_form = VenueForm(request.POST)
            if venue_form.is_valid():
                v = venue_form.save()
                messages.success(request, f"Venue '{v.name}' added.")
                return redirect('timetable:manage')
        elif action == 'del_dept':
            d = get_object_or_404(Department, pk=request.POST.get('id'))
            name = d.name
            d.delete()
            messages.success(request, f"Removed department '{name}'.")
            return redirect('timetable:manage')
        elif action == 'del_venue':
            v = get_object_or_404(Venue, pk=request.POST.get('id'))
            name = v.name
            v.delete()
            messages.success(request, f"Removed venue '{name}'.")
            return redirect('timetable:manage')

    return render(request, 'timetable/manage_resources.html', {
        'dept_form': dept_form,
        'venue_form': venue_form,
        'departments': Department.objects.all(),
        'venues': Venue.objects.all(),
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
        'title': 'Schedule New Class',
        'button_text': 'Add Timetable Entry',
        'missing_prereqs': (Department.objects.count() == 0 or Venue.objects.count() == 0),
    })


@login_required(login_url='timetable:login')
def entry_edit(request, pk):
    entry = get_object_or_404(TimetableEntry, pk=pk)
    if request.method == 'POST':
        form = TimetableEntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            messages.success(request, f"Updated {entry.course_code} successfully.")
            return redirect('timetable:list')
    else:
        form = TimetableEntryForm(instance=entry)
    return render(request, 'timetable/timetable_form.html', {
        'form': form,
        'title': f'Edit Class: {entry.course_code}',
        'button_text': 'Save Changes',
        'entry': entry,
        'missing_prereqs': False,
    })


@login_required(login_url='timetable:login')
def entry_delete(request, pk):
    entry = get_object_or_404(TimetableEntry, pk=pk)
    if request.method == 'POST':
        code = entry.course_code
        entry.delete()
        messages.success(request, f"Deleted timetable entry for {code}.")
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
            next_url = request.GET.get('next') or 'timetable:list'
            return redirect(next_url)
        messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'timetable/login.html', {'form': form})


def admin_logout(request):
    logout(request)
    messages.info(request, "You have signed out.")
    return redirect('timetable:list')
'''

URLS_PY = '''from django.urls import path
from . import views

app_name = 'timetable'

urlpatterns = [
    path('', views.timetable_list, name='list'),
    path('manage/', views.manage_resources, name='manage'),
    path('add/', views.entry_create, name='entry_create'),
    path('<int:pk>/edit/', views.entry_edit, name='entry_edit'),
    path('<int:pk>/delete/', views.entry_delete, name='entry_delete'),
    path('login/', views.admin_login, name='login'),
    path('logout/', views.admin_logout, name='logout'),
]
'''


# ==============================================================================
# DISTINCT CSS & SHELL GENERATORS PER ARCHITECTURE
# ==============================================================================
def get_arch_css(cfg):
    arch = cfg["arch"]
    p = cfg["palette"]
    is_dark = arch in ("blueprint_cad", "glass_bioluminescent", "cyber_ide", "cockpit_hud")

    # Background pattern per architecture so every single canvas feels unique!
    bg_extra = ""
    if arch == "blueprint_cad":
        bg_extra = """
        background-image:
            linear-gradient(rgba(56, 189, 248, 0.08) 1px, transparent 1px),
            linear-gradient(90deg, rgba(56, 189, 248, 0.08) 1px, transparent 1px);
        background-size: 26px 26px;"""
    elif arch == "glass_bioluminescent":
        bg_extra = """
        background: radial-gradient(circle at 12% 10%, #0f3454 0%, #06131f 55%, #030a12 100%);
        background-attachment: fixed;"""
    elif arch == "maritime_logbook":
        bg_extra = """
        background-image: radial-gradient(rgba(12, 45, 87, 0.12) 1px, transparent 1px);
        background-size: 18px 18px;"""
    elif arch == "cyber_ide":
        bg_extra = """
        background-image: linear-gradient(rgba(16, 185, 129, 0.04) 1px, transparent 1px);
        background-size: 100% 32px;"""
    elif arch == "swiss_bauhaus":
        bg_extra = """
        background-image: linear-gradient(90deg, rgba(9,9,11,0.03) 1px, transparent 1px);
        background-size: 120px 100%;"""
    elif arch == "cockpit_hud":
        bg_extra = """
        background-image:
            linear-gradient(rgba(245, 158, 11, 0.05) 1px, transparent 1px),
            linear-gradient(90deg, rgba(245, 158, 11, 0.05) 1px, transparent 1px);
        background-size: 40px 40px;"""
    elif arch == "bento_pastel":
        bg_extra = """
        background: linear-gradient(135deg, #f5f3ff 0%, #fdf2f8 50%, #eff6ff 100%);
        background-attachment: fixed;"""

    input_bg = p["surface2"] if is_dark else "#ffffff"
    btn_text_on_primary = "#09090b" if arch in ("neo_brutalist", "blueprint_cad", "cyber_ide", "cockpit_hud") else "#ffffff"
    radius = "0px" if arch in ("neo_brutalist", "swiss_bauhaus", "oxford_dossier") else ("20px" if arch in ("botanical_pebble", "bento_pastel") else "12px")
    hard_shadow = "box-shadow: 5px 5px 0px #18181b;" if arch == "neo_brutalist" else (
        "backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); box-shadow: 0 12px 32px rgba(0,0,0,0.28);" if arch == "glass_bioluminescent" else
        "box-shadow: 0 8px 24px rgba(15, 23, 42, 0.06);"
    )
    border_w = "2.5px" if arch == "neo_brutalist" else ("2px" if arch == "swiss_bauhaus" else "1px")

    # Header style variations
    if arch == "saas_command":
        header_css = f"header.site-hdr {{ background: linear-gradient(120deg, {p['primary']}, {p['primary2']}); color:#fff; padding: 18px 0; }}"
        hdr_link = "#fff"
        hdr_sub = "rgba(255,255,255,0.82)"
    elif arch == "neo_brutalist":
        header_css = f"header.site-hdr {{ background: {p['primary2']}; border-bottom: 3px solid #18181b; padding: 16px 0; color:#18181b; }}"
        hdr_link = "#18181b"
        hdr_sub = "#3f3f46"
    elif arch == "editorial_broadsheet":
        header_css = f"header.site-hdr {{ background: {p['surface']}; border-top: 5px solid {p['primary']}; border-bottom: 3px double {p['text']}; padding: 18px 0; }}"
        hdr_link = p["text"]
        hdr_sub = p["muted"]
    elif arch == "oxford_dossier":
        header_css = f"header.site-hdr {{ background: {p['primary']}; color: #fffcf7; border-bottom: 4px solid {p['primary2']}; padding: 18px 0; }}"
        hdr_link = "#fffcf7"
        hdr_sub = "#fecaca"
    elif arch == "swiss_bauhaus":
        header_css = f"header.site-hdr {{ background: #09090b; color: #fff; border-bottom: 6px solid {p['primary']}; padding: 20px 0; }}"
        hdr_link = "#fff"
        hdr_sub = "#a1a1aa"
    elif arch == "gallery_mosaic":
        header_css = f"header.site-hdr {{ background: linear-gradient(100deg, #4c0519, {p['primary']}, {p['primary2']}); color: #fff; padding: 18px 0; }}"
        hdr_link = "#fff"
        hdr_sub = "#fbcfe8"
    elif arch == "maritime_logbook":
        header_css = f"header.site-hdr {{ background: {p['primary']}; color: #fff; border-bottom: 4px solid {p['primary2']}; padding: 16px 0; }}"
        hdr_link = "#fff"
        hdr_sub = "#bfdbfe"
    elif arch == "nordic_timeline":
        header_css = f"header.site-hdr {{ background: linear-gradient(90deg, {p['primary']}, {p['primary2']}); color:#fff; padding: 16px 0; }}"
        hdr_link = "#fff"
        hdr_sub = "#e0e7ff"
    elif arch in ("blueprint_cad", "glass_bioluminescent", "cyber_ide", "cockpit_hud"):
        header_css = f"header.site-hdr {{ background: {p['surface']}; border-bottom: 2px solid {p['primary']}; padding: 15px 0; }}"
        hdr_link = p["text"]
        hdr_sub = p["muted"]
    else:
        header_css = f"header.site-hdr {{ background: {p['surface']}; border-bottom: 2px solid {p['primary']}; padding: 15px 0; }}"
        hdr_link = p["text"]
        hdr_sub = p["muted"]

    max_w = "1280px" if arch == "kanban_5col" else ("880px" if arch in ("editorial_broadsheet", "oxford_dossier") else "1120px")

    return f'''
        :root {{
            --bg: {p['bg']};
            --surface: {p['surface']};
            --surface2: {p['surface2']};
            --text: {p['text']};
            --muted: {p['muted']};
            --primary: {p['primary']};
            --primary2: {p['primary2']};
            --soft: {p['soft']};
            --border: {p['border']};
            --radius: {radius};
            --danger: #e11d48;
            --ok: #10b981;
        }}
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        html {{ scroll-behavior: smooth; }}
        body {{
            font-family: {cfg['font_body']};
            background-color: var(--bg);
            {bg_extra}
            color: var(--text);
            line-height: 1.55;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
        }}
        h1, h2, h3, h4, .brand-title {{ font-family: {cfg['font_head']}; }}
        a {{ color: var(--primary); text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}

        {header_css}
        .wrap {{ max-width: {max_w}; margin: 0 auto; padding: 0 18px; width: 100%; }}
        .hdr-flex {{ display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 14px; }}
        .brand-title {{ font-size: 1.28rem; font-weight: 800; color: {hdr_link}; letter-spacing: -0.02em; display: block; }}
        .brand-title:hover {{ text-decoration: none; }}
        .brand-sub {{ font-size: 0.78rem; color: {hdr_sub}; display: block; font-weight: 500; }}

        nav.main-nav {{ display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }}
        nav.main-nav a {{
            color: {hdr_link};
            font-size: 0.88rem;
            font-weight: 600;
            padding: 7px 12px;
            border-radius: var(--radius);
            transition: all 0.15s ease;
        }}
        nav.main-nav a:hover {{ background: rgba(128,128,128,0.16); text-decoration: none; }}

        main.page-main {{ flex: 1; padding: 26px 0 40px; }}

        /* Surface Cards */
        .panel {{
            background: var(--surface);
            border: {border_w} solid var(--border);
            border-radius: var(--radius);
            padding: 20px;
            margin-bottom: 20px;
            {hard_shadow}
        }}

        /* Buttons */
        .btn {{
            display: inline-flex; align-items: center; justify-content: center; gap: 6px;
            padding: 9px 16px;
            border-radius: var(--radius);
            font-size: 0.88rem;
            font-weight: 700;
            border: {border_w} solid transparent;
            cursor: pointer;
            transition: transform 0.12s ease, opacity 0.15s ease;
            font-family: inherit;
        }}
        .btn:hover {{ opacity: 0.92; text-decoration: none; transform: translateY(-1px); }}
        .btn-primary {{ background: var(--primary); color: {btn_text_on_primary} !important; border-color: var(--border); }}
        .btn-accent2 {{ background: var(--primary2); color: #fff !important; }}
        .btn-outline {{ background: transparent; color: var(--text) !important; border-color: var(--border); }}
        .btn-danger {{ background: var(--danger); color: #fff !important; }}
        .btn-sm {{ padding: 5px 11px; font-size: 0.8rem; }}

        /* KPI Strip */
        .kpi-grid {{
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 14px;
            margin-bottom: 20px;
        }}
        .kpi-card {{
            background: var(--surface);
            border: {border_w} solid var(--border);
            border-radius: var(--radius);
            padding: 15px 18px;
            {hard_shadow}
            display: flex;
            align-items: center;
            justify-content: space-between;
        }}
        .kpi-num {{ font-size: 1.65rem; font-weight: 800; color: var(--primary); font-family: {cfg['font_head']}; line-height: 1; }}
        .kpi-lbl {{ font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); font-weight: 700; margin-top: 4px; }}

        /* Forms & Inputs */
        .filter-grid {{
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr)) auto;
            gap: 12px;
            align-items: end;
        }}
        .field {{ display: flex; flex-direction: column; gap: 5px; }}
        .field label {{ font-size: 0.78rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; color: var(--muted); }}
        input, select {{
            width: 100%;
            padding: 9px 11px;
            border: {border_w} solid var(--border);
            border-radius: var(--radius);
            background: {input_bg};
            color: var(--text);
            font-size: 0.92rem;
            font-family: inherit;
        }}
        input:focus, select:focus {{ outline: 2px solid var(--primary); border-color: var(--primary); }}

        .form-grid {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 15px; }}
        .field-error {{ color: var(--danger); font-size: 0.82rem; font-weight: 600; }}
        .form-actions {{ display: flex; justify-content: space-between; align-items: center; gap: 12px; margin-top: 20px; flex-wrap: wrap; }}

        /* Alerts */
        .alert {{
            padding: 12px 16px;
            border-radius: var(--radius);
            margin-bottom: 18px;
            font-size: 0.9rem;
            font-weight: 600;
            border: {border_w} solid var(--border);
            background: var(--surface);
        }}
        .alert-success {{ border-left: 5px solid var(--ok); color: var(--ok); }}
        .alert-error, .alert-danger {{ border-left: 5px solid var(--danger); color: var(--danger); }}
        .alert-info {{ border-left: 5px solid var(--primary); color: var(--primary); }}

        /* Badges */
        .tag {{
            display: inline-block;
            padding: 3px 9px;
            border-radius: 99px;
            font-size: 0.76rem;
            font-weight: 700;
            background: var(--soft);
            color: {"#18181b" if arch == "neo_brutalist" else "var(--primary)"};
            border: 1px solid var(--border);
        }}
        .tag-alt {{ background: var(--surface2); color: var(--text); border: 1px solid var(--border); }}
        .muted {{ color: var(--muted); font-size: 0.85rem; }}
        .actions {{ display: flex; gap: 6px; flex-wrap: wrap; }}

        /* Empty State */
        .empty-hero {{
            text-align: center;
            padding: 44px 24px;
            background: var(--surface);
            border: 2px dashed var(--border);
            border-radius: var(--radius);
        }}
        .empty-hero h3 {{ font-size: 1.25rem; margin-bottom: 8px; color: var(--text); }}
        .empty-hero p {{ max-width: 500px; margin: 0 auto 18px; color: var(--muted); font-size: 0.94rem; }}

        /* Architecture-Specific Schedule Grids */
        .arch-table {{ width: 100%; border-collapse: collapse; }}
        .arch-table th, .arch-table td {{ padding: 12px 14px; text-align: left; border-bottom: 1px solid var(--border); font-size: 0.9rem; }}
        .arch-table th {{ font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.05em; color: var(--muted); background: var(--surface2); }}
        .arch-table tr:last-child td {{ border-bottom: none; }}

        .kanban-5 {{ display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 12px; align-items: start; }}
        .cards-2 {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }}
        .cards-3 {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; }}
        .split-shell {{ display: grid; grid-template-columns: 290px 1fr; gap: 22px; align-items: start; }}
        .right-shell {{ display: grid; grid-template-columns: 1fr 300px; gap: 22px; align-items: start; }}

        .day-header-bar {{
            padding: 11px 16px;
            font-weight: 800;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: {border_w} solid var(--border);
            background: var(--surface2);
            color: var(--primary);
        }}

        footer.site-ftr {{
            background: var(--surface);
            border-top: {border_w} solid var(--border);
            padding: 16px;
            text-align: center;
            font-size: 0.82rem;
            color: var(--muted);
        }}

        /* Responsive Mobile Rules */
        @media (max-width: 980px) {{
            .kanban-5 {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
            .cards-3 {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
            .filter-grid {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
            .split-shell, .right-shell {{ grid-template-columns: 1fr; }}
        }}
        @media (max-width: 680px) {{
            .kpi-grid, .kanban-5, .cards-2, .cards-3, .form-grid, .filter-grid {{ grid-template-columns: 1fr; }}
            .btn-m-full {{ width: 100%; }}
            table.arch-table, table.arch-table thead, table.arch-table tbody, table.arch-table th, table.arch-table td, table.arch-table tr {{ display: block; }}
            table.arch-table thead {{ display: none; }}
            table.arch-table tr {{ padding: 12px 14px; border-bottom: 1px solid var(--border); }}
            table.arch-table td {{ border: none; padding: 3px 0; display: flex; justify-content: space-between; gap: 10px; }}
            table.arch-table td::before {{ content: attr(data-label); font-weight: 700; color: var(--muted); font-size: 0.78rem; }}
        }}
    '''


def render_shell_templates(cfg):
    arch = cfg["arch"]
    brand = cfg["brand"]
    tagline = cfg["tagline"]
    admin_u = cfg["admin_user"]
    admin_p = cfg["admin_pass"]
    p = cfg["palette"]
    css = get_arch_css(cfg)

    # Extra CSS tailored specifically to each of the 17 architectures
    arch_extra_css = {
        "saas_command": """
            .hero-strip { background: linear-gradient(120deg, var(--primary), var(--primary2)); color: #fff; border-radius: 16px; padding: 24px 26px; margin-bottom: 20px; display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:14px; }
            .day-pill-bar { display:flex; gap:8px; overflow-x:auto; margin-bottom:18px; }
            .day-pill { padding:7px 14px; border-radius:99px; background:#fff; border:1px solid var(--border); font-weight:600; font-size:0.84rem; color:var(--text); white-space:nowrap; }
            .day-pill:hover, .day-pill.on { background:var(--primary); color:#fff; border-color:var(--primary); text-decoration:none; }
        """,
        "neo_brutalist": """
            .hero-strip { background: #bef264; border: 3px solid #18181b; box-shadow: 6px 6px 0 #18181b; padding: 20px 24px; margin-bottom: 22px; }
            .brutal-row { background:#fff; border:2.5px solid #18181b; box-shadow:4px 4px 0 #18181b; padding:14px 16px; margin-bottom:12px; display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:12px; }
        """,
        "blueprint_cad": """
            .cad-badge { font-family:'IBM Plex Mono', monospace; font-size:0.75rem; color:var(--primary2); border:1px solid var(--primary); padding:2px 8px; }
            .cad-card { background:var(--surface); border:1px solid var(--primary); padding:14px 16px; position:relative; }
            .cad-card::after { content:''; position:absolute; top:4px; right:4px; width:8px; height:8px; border-top:2px solid var(--primary2); border-right:2px solid var(--primary2); }
        """,
        "editorial_broadsheet": """
            .gazette-title { text-align:center; border-bottom:2px solid var(--text); padding-bottom:12px; margin-bottom:18px; }
            .gazette-item { padding:14px 0; border-bottom:1px dashed var(--border); }
            .gazette-item:last-child { border-bottom:none; }
        """,
        "glass_bioluminescent": """
            .glass-pill { background: rgba(6,182,212,0.16); border:1px solid rgba(94,234,212,0.35); color:#67e8f9; padding:8px 16px; border-radius:99px; font-weight:700; font-size:0.85rem; white-space:nowrap; }
            .glass-pill.on, .glass-pill:hover { background: linear-gradient(135deg, #06b6d4, #10b981); color:#042f2e; border-color:transparent; text-decoration:none; }
        """,
        "oxford_dossier": """
            .roman-badge { display:inline-block; background:var(--primary); color:#fffcf7; font-family:'Libre Baskerville', serif; font-size:0.8rem; padding:4px 12px; border:1px solid var(--primary2); margin-bottom:8px; }
            .dossier-row { border-left:4px solid var(--primary); padding:10px 14px; background:var(--surface2); margin-bottom:10px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; }
        """,
        "swiss_bauhaus": """
            .swiss-row { display:grid; grid-template-columns: 160px 1fr; border:2px solid #09090b; margin-bottom:18px; background:#fff; }
            .swiss-day { background:#09090b; color:#fff; padding:18px; display:flex; flex-direction:column; justify-content:space-between; }
            .swiss-num { font-size:2.4rem; font-weight:800; color:var(--primary); line-height:1; font-family:'Syne', sans-serif; }
            .swiss-slot { padding:14px 18px; border-bottom:1px solid #e4e4e7; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; }
            @media (max-width:680px) { .swiss-row { grid-template-columns:1fr; } }
        """,
        "kanban_5col": """
            .k-head-0 { background:#0284c7; } .k-head-1 { background:#0d9488; } .k-head-2 { background:#4f46e5; }
            .k-head-3 { background:#d97706; } .k-head-4 { background:#e11d48; }
            .k-col { background:#fff; border:1px solid var(--border); border-radius:14px; overflow:hidden; box-shadow:0 6px 18px rgba(15,23,42,0.05); }
            .k-head { color:#fff; padding:11px 14px; font-weight:800; display:flex; justify-content:space-between; font-size:0.9rem; }
            .k-item { margin:10px; padding:12px; border-radius:10px; background:#f8fafc; border:1px solid var(--border); font-size:0.84rem; }
        """,
        "botanical_pebble": """
            details.bot-acc { background:#fff; border:1px solid var(--border); border-radius:20px; margin-bottom:14px; overflow:hidden; box-shadow:0 6px 20px rgba(21,128,61,0.06); }
            details.bot-acc summary { list-style:none; cursor:pointer; padding:15px 20px; background:var(--surface2); font-weight:800; color:var(--primary); display:flex; justify-content:space-between; align-items:center; }
            details.bot-acc summary::-webkit-details-marker { display:none; }
        """,
        "bento_pastel": """
            .bento-card { background:rgba(255,255,255,0.88); backdrop-filter:blur(8px); border:1px solid var(--border); border-radius:20px; padding:16px 18px; box-shadow:0 10px 25px rgba(124,58,237,0.08); }
            .grad-pill { background:linear-gradient(135deg, var(--primary), var(--primary2)); color:#fff; padding:4px 11px; border-radius:99px; font-size:0.78rem; font-weight:700; }
        """,
        "maritime_logbook": """
            .log-head { background:var(--primary); color:#fff; padding:10px 16px; font-family:'Space Mono', monospace; display:flex; justify-content:space-between; align-items:center; border-bottom:3px solid var(--primary2); }
        """,
        "gallery_mosaic": """
            .art-tile { background:#fff; border:1px solid var(--border); border-radius:14px; padding:16px; position:relative; overflow:hidden; box-shadow:0 8px 22px rgba(190,24,93,0.07); }
            .art-tile::before { content:''; position:absolute; top:0; left:0; right:0; height:5px; background:linear-gradient(90deg, var(--primary), var(--primary2)); }
        """,
        "cyber_ide": """
            .ide-win { background:var(--surface); border:1px solid var(--border); border-radius:10px; margin-bottom:18px; overflow:hidden; }
            .ide-bar { background:var(--surface2); padding:9px 14px; display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid var(--border); font-family:'JetBrains Mono', monospace; font-size:0.84rem; }
            .dots span { display:inline-block; width:10px; height:10px; border-radius:50%; margin-right:5px; }
            .ide-row { display:grid; grid-template-columns:150px 110px 1fr auto; gap:12px; padding:12px 16px; border-bottom:1px solid var(--border); align-items:center; font-family:'JetBrains Mono', monospace; font-size:0.85rem; }
            @media (max-width:720px) { .ide-row { grid-template-columns:1fr; gap:4px; } }
        """,
        "clinical_rail": """
            .rail-nav { position:sticky; top:12px; z-index:20; background:rgba(255,255,255,0.92); backdrop-filter:blur(8px); border:1px solid var(--border); border-radius:99px; padding:8px 12px; display:flex; gap:8px; overflow-x:auto; margin-bottom:20px; box-shadow:0 4px 16px rgba(5,150,105,0.08); }
            .rail-a { padding:6px 14px; border-radius:99px; font-weight:700; font-size:0.84rem; color:var(--text); white-space:nowrap; }
            .rail-a:hover { background:var(--primary); color:#fff; text-decoration:none; }
        """,
        "cockpit_hud": """
            .hud-card { background:var(--surface); border:1px solid var(--border); border-left:4px solid var(--primary); padding:14px 16px; display:grid; grid-template-columns:130px 1fr auto; gap:14px; align-items:center; margin-bottom:10px; }
            .hud-time { font-family:'Rajdhani', sans-serif; font-size:1.05rem; font-weight:700; color:var(--primary); background:var(--soft); padding:6px 10px; text-align:center; border:1px solid rgba(245,158,11,0.35); }
            @media (max-width:680px) { .hud-card { grid-template-columns:1fr; } .hud-time { text-align:left; width:fit-content; } }
        """,
        "right_dock_media": """
            .dock-box { position:sticky; top:18px; background:#fff; border:1px solid var(--border); border-top:5px solid var(--primary); border-radius:14px; padding:18px; box-shadow:0 10px 28px rgba(0,0,0,0.05); }
            .media-slot { padding:13px 16px; border-bottom:1px solid var(--border); display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; }
        """,
        "nordic_timeline": """
            .tl-wrap { border-left:3px solid; border-image:linear-gradient(to bottom, var(--primary), var(--primary2)) 1; margin-left:10px; padding-left:20px; display:flex; flex-direction:column; gap:12px; }
            .tl-card { position:relative; background:var(--surface); border:1px solid var(--border); border-radius:12px; padding:14px 18px; box-shadow:0 6px 18px rgba(15,23,42,0.05); }
            .tl-card::before { content:''; position:absolute; left:-28px; top:20px; width:12px; height:12px; border-radius:50%; background:var(--primary2); border:3px solid var(--bg); }
        """,
    }.get(arch, "")

    base_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{% block title %}}{brand}{{% endblock %}}</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="{cfg['fonts']}" rel="stylesheet">
    <style>
        {css}
        {arch_extra_css}
    </style>
</head>
<body>
    <header class="site-hdr">
        <div class="wrap hdr-flex">
            <a href="{{% url 'timetable:list' %}}" class="brand-title">
                {brand}
                <span class="brand-sub">{tagline}</span>
            </a>
            <nav class="main-nav">
                <a href="{{% url 'timetable:list' %}}">Timetable</a>
                {{% if user.is_authenticated %}}
                    <a href="{{% url 'timetable:entry_create' %}}">+ Schedule Class</a>
                    <a href="{{% url 'timetable:manage' %}}">Depts &amp; Venues</a>
                    <a href="/admin/" target="_blank">Django Admin</a>
                    <a href="{{% url 'timetable:logout' %}}" class="btn btn-outline btn-sm">Logout ({{{{ user.username }}}})</a>
                {{% else %}}
                    <a href="{{% url 'timetable:login' %}}" class="btn btn-primary btn-sm">Admin Login</a>
                {{% endif %}}
            </nav>
        </div>
    </header>

    <main class="page-main">
        <div class="wrap">
            {{% if messages %}}
                {{% for message in messages %}}
                    <div class="alert alert-{{{{ message.tags|default:'info' }}}}">{{{{ message }}}}</div>
                {{% endfor %}}
            {{% endif %}}
            {{% block content %}}{{% endblock %}}
        </div>
    </main>

    <footer class="site-ftr">
        <div class="wrap">
            <strong>{brand}</strong> &bull; Monday–Friday Timetable Portal &bull; Conflict-Free Venue Scheduling
        </div>
    </footer>

    <script>
    // Instant client-side quick search across visible class cards/rows
    document.addEventListener('DOMContentLoaded', function () {{
        const quickBox = document.getElementById('live-quick-search');
        if (!quickBox) return;
        quickBox.addEventListener('input', function () {{
            const term = quickBox.value.trim().toLowerCase();
            document.querySelectorAll('[data-class-item]').forEach(function (el) {{
                const text = el.textContent.toLowerCase();
                el.style.display = (!term || text.includes(term)) ? '' : 'none';
            }});
        }});
    }});
    </script>
</body>
</html>'''

    # Shared Filter & KPI partial snippet
    kpi_html = '''
<div class="kpi-grid">
    <div class="kpi-card">
        <div>
            <div class="kpi-num">{{ entry_count }}</div>
            <div class="kpi-lbl">Scheduled Classes</div>
        </div>
        <span class="tag">Mon &ndash; Fri</span>
    </div>
    <div class="kpi-card">
        <div>
            <div class="kpi-num">{{ dept_count }}</div>
            <div class="kpi-lbl">Departments</div>
        </div>
        <span class="tag-alt tag">Faculties</span>
    </div>
    <div class="kpi-card">
        <div>
            <div class="kpi-num">{{ venue_count }}</div>
            <div class="kpi-lbl">Lecture Venues</div>
        </div>
        <span class="tag-alt tag">Conflict-Guarded</span>
    </div>
</div>
'''

    filter_panel_html = '''
<div class="panel">
    <form method="get" class="filter-grid">
        <div class="field">
            <label for="department">Department</label>
            <select name="department" id="department">
                <option value="">All Departments</option>
                {% for dept in departments %}
                    <option value="{{ dept.id }}" {% if selected_department == dept.id|stringformat:"s" %}selected{% endif %}>{{ dept.name }}</option>
                {% endfor %}
            </select>
        </div>
        <div class="field">
            <label for="level">Academic Level</label>
            <select name="level" id="level">
                <option value="">All Levels</option>
                {% for code, label in levels %}
                    <option value="{{ code }}" {% if selected_level == code %}selected{% endif %}>{{ label }}</option>
                {% endfor %}
            </select>
        </div>
        <div class="field">
            <label for="day">Day</label>
            <select name="day" id="day">
                <option value="">Monday – Friday</option>
                {% for d in weekdays %}
                    <option value="{{ d }}" {% if selected_day == d %}selected{% endif %}>{{ d }}</option>
                {% endfor %}
            </select>
        </div>
        <div class="field">
            <label for="live-quick-search">Instant Filter</label>
            <input type="text" id="live-quick-search" name="q" value="{{ search_query }}" placeholder="Course code, title, venue...">
        </div>
        <div style="display:flex; gap:8px;">
            <button type="submit" class="btn btn-primary btn-m-full">Apply</button>
            {% if has_filters %}
                <a href="{% url 'timetable:list' %}" class="btn btn-outline">Reset</a>
            {% endif %}
        </div>
    </form>
</div>
'''

    empty_state_html = f'''
<div class="empty-hero">
    <h3>No Classes Scheduled Yet</h3>
    <p>
        This timetable currently starts clean with zero sample data.
        {{% if user.is_authenticated %}}
            First add your <strong>Departments &amp; Lecture Venues</strong>, then schedule your Monday–Friday classes.
        {{% else %}}
            Sign in as an administrator (<strong>{admin_u}</strong> / <strong>{admin_p}</strong>) to create Departments, Venues, and Timetable Entries.
        {{% endif %}}
    </p>
    <div style="display:flex; gap:10px; justify-content:center; flex-wrap:wrap;">
        {{% if user.is_authenticated %}}
            <a href="{{% url 'timetable:manage' %}}" class="btn btn-outline">1. Manage Depts &amp; Venues</a>
            <a href="{{% url 'timetable:entry_create' %}}" class="btn btn-primary">2. + Schedule First Class</a>
        {{% else %}}
            <a href="{{% url 'timetable:login' %}}" class="btn btn-primary">Sign In as Administrator</a>
        {{% endif %}}
    </div>
</div>
'''

    # Architecture-specific schedule blocks!
    actions_btns = '''{% if user.is_authenticated %}
        <div class="actions">
            <a href="{% url 'timetable:entry_edit' entry.pk %}" class="btn btn-outline btn-sm">Edit</a>
            <a href="{% url 'timetable:entry_delete' entry.pk %}" class="btn btn-danger btn-sm">Delete</a>
        </div>
    {% endif %}'''

    if arch == "saas_command":
        sched = f'''
<div class="hero-strip">
    <div>
        <h1 style="font-size:1.65rem; font-weight:800; margin-bottom:4px;">Weekly Class Timetable</h1>
        <p style="opacity:0.9; font-size:0.92rem;">Monday to Friday Academic Schedule &bull; Live Conflict Detection</p>
    </div>
    <div>
        {{% if user.is_authenticated %}}
            <a href="{{% url 'timetable:entry_create' %}}" class="btn" style="background:#fff; color:var(--primary);">+ Add Class</a>
        {{% endif %}}
    </div>
</div>
{kpi_html}
{filter_panel_html}
{{% if total_count == 0 and not has_filters %}}
    {empty_state_html}
{{% else %}}
    <div class="day-pill-bar">
        <a href="?" class="day-pill {{% if not selected_day %}}on{{% endif %}}">All Days</a>
        {{% for d in weekdays %}}
            <a href="?day={{{{ d }}}}" class="day-pill {{% if selected_day == d %}}on{{% endif %}}">{{{{ d }}}}</a>
        {{% endfor %}}
    </div>
    {{% for day, day_entries in timetable_by_day.items %}}
        {{% if not selected_day or selected_day == day %}}
            <div class="panel" style="padding:0; overflow:hidden;">
                <div class="day-header-bar"><span>{{{{ day }}}}</span><span class="tag">{{{{ day_entries|length }}}} Classes</span></div>
                {{% if day_entries %}}
                    <table class="arch-table">
                        <thead><tr><th>Time</th><th>Code</th><th>Course Title</th><th>Venue</th><th>Dept / Level</th>{{% if user.is_authenticated %}}<th>Actions</th>{{% endif %}}</tr></thead>
                        <tbody>
                        {{% for entry in day_entries %}}
                            <tr data-class-item>
                                <td data-label="Time"><strong>{{{{ entry.start_time|time:"g:i A" }}}} &ndash; {{{{ entry.end_time|time:"g:i A" }}}}</strong></td>
                                <td data-label="Code"><span class="tag">{{{{ entry.course_code }}}}</span></td>
                                <td data-label="Course"><strong>{{{{ entry.course_title }}}}</strong></td>
                                <td data-label="Venue">{{{{ entry.venue.name }}}}</td>
                                <td data-label="Dept / Level" class="muted">{{{{ entry.department.name }}}} &middot; {{{{ entry.get_level_display }}}}</td>
                                {{% if user.is_authenticated %}}<td data-label="Actions">{actions_btns}</td>{{% endif %}}
                            </tr>
                        {{% endfor %}}
                        </tbody>
                    </table>
                {{% else %}}
                    <div style="padding:16px;" class="muted">No classes scheduled for {{{{ day }}}}.</div>
                {{% endif %}}
            </div>
        {{% endif %}}
    {{% endfor %}}
{{% endif %}}'''

    elif arch == "neo_brutalist":
        sched = f'''
<div class="hero-strip">
    <h1 style="font-size:1.75rem; font-weight:700;">WEEKLY CLASS TIMETABLE // MON–FRI</h1>
    <p style="font-weight:600; margin-top:4px;">Zero double-booked halls. High-contrast schedule board.</p>
</div>
{kpi_html}
{filter_panel_html}
{{% if total_count == 0 and not has_filters %}}
    {empty_state_html}
{{% else %}}
    {{% for day, day_entries in timetable_by_day.items %}}
        {{% if not selected_day or selected_day == day %}}
            <section style="margin-bottom:24px;">
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
                    <h2 style="font-size:1.25rem; background:#18181b; color:#bef264; padding:4px 14px; display:inline-block;">{{{{ day|upper }}}}</h2>
                    <span class="tag">{{{{ day_entries|length }}}} SLOTS</span>
                </div>
                {{% if day_entries %}}
                    {{% for entry in day_entries %}}
                        <div class="brutal-row" data-class-item>
                            <div>
                                <div style="font-family:'JetBrains Mono', monospace; font-weight:700; font-size:0.85rem; margin-bottom:4px;">
                                    [{{{{ entry.course_code }}}}] &bull; {{{{ entry.start_time|time:"g:i A" }}}} - {{{{ entry.end_time|time:"g:i A" }}}}
                                </div>
                                <div style="font-size:1.05rem; font-weight:700;">{{{{ entry.course_title }}}}</div>
                                <div class="muted">Venue: <strong>{{{{ entry.venue.name }}}}</strong> &middot; {{{{ entry.department.name }}}} ({{{{ entry.get_level_display }}}})</div>
                            </div>
                            {actions_btns}
                        </div>
                    {{% endfor %}}
                {{% else %}}
                    <div class="panel muted">No classes scheduled on {{{{ day }}}}.</div>
                {{% endif %}}
            </section>
        {{% endif %}}
    {{% endfor %}}
{{% endif %}}'''

    elif arch == "blueprint_cad":
        sched = f'''
<div style="margin-bottom:18px; display:flex; justify-content:space-between; align-items:flex-end; flex-wrap:wrap; gap:10px;">
    <div>
        <span class="cad-badge">ENGINEERING TIMETABLE SPECIFICATION // REV-01</span>
        <h1 style="font-size:1.6rem; margin-top:6px;">WEEKLY LECTURE SCHEMATIC (MON–FRI)</h1>
    </div>
</div>
{kpi_html}
{filter_panel_html}
{{% if total_count == 0 and not has_filters %}}
    {empty_state_html}
{{% else %}}
    {{% for day, day_entries in timetable_by_day.items %}}
        {{% if not selected_day or selected_day == day %}}
            <div class="panel">
                <div style="display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid var(--border); padding-bottom:8px; margin-bottom:14px;">
                    <h2 style="font-size:1.05rem; color:var(--primary);">[{{{{ day|upper }}}}]</h2>
                    <span class="cad-badge">{{{{ day_entries|length }}}} SESSIONS</span>
                </div>
                {{% if day_entries %}}
                    <div class="cards-2">
                        {{% for entry in day_entries %}}
                            <div class="cad-card" data-class-item>
                                <div style="display:flex; justify-content:space-between; margin-bottom:6px;">
                                    <span class="cad-badge">{{{{ entry.course_code }}}}</span>
                                    <span style="font-family:'IBM Plex Mono', monospace; font-size:0.84rem; color:var(--primary2); font-weight:700;">{{{{ entry.start_time|time:"H:i" }}}}–{{{{ entry.end_time|time:"H:i" }}}}</span>
                                </div>
                                <strong style="display:block; font-size:1rem; margin-bottom:4px;">{{{{ entry.course_title }}}}</strong>
                                <div class="muted">HALL: <strong style="color:var(--text);">{{{{ entry.venue.name }}}}</strong></div>
                                <div class="muted">{{{{ entry.department.name }}}} // {{{{ entry.get_level_display }}}}</div>
                                {actions_btns}
                            </div>
                        {{% endfor %}}
                    </div>
                {{% else %}}
                    <div class="muted">NO SESSIONS ASSIGNED FOR {{{{ day|upper }}}}.</div>
                {{% endif %}}
            </div>
        {{% endif %}}
    {{% endfor %}}
{{% endif %}}'''

    elif arch == "editorial_broadsheet":
        sched = f'''
<div class="gazette-title">
    <h1 style="font-size:1.95rem; font-weight:800;">Weekly Academic Timetable</h1>
    <p class="muted">Official Monday–Friday Schedule &bull; Filtered by Department &amp; Level</p>
</div>
{kpi_html}
{filter_panel_html}
{{% if total_count == 0 and not has_filters %}}
    {empty_state_html}
{{% else %}}
    <div class="cards-2">
    {{% for day, day_entries in timetable_by_day.items %}}
        {{% if not selected_day or selected_day == day %}}
            <div class="panel">
                <h2 style="font-size:1.2rem; color:var(--primary); border-bottom:2px solid var(--primary); padding-bottom:6px; margin-bottom:8px;">
                    {{{{ day }}}} <span class="muted" style="float:right; font-family:inherit; font-size:0.85rem;">{{{{ day_entries|length }}}} classes</span>
                </h2>
                {{% if day_entries %}}
                    {{% for entry in day_entries %}}
                        <div class="gazette-item" data-class-item>
                            <div style="display:flex; justify-content:space-between; gap:8px; margin-bottom:3px;">
                                <span class="tag">{{{{ entry.course_code }}}}</span>
                                <strong style="font-size:0.86rem;">{{{{ entry.start_time|time:"g:i A" }}}} – {{{{ entry.end_time|time:"g:i A" }}}}</strong>
                            </div>
                            <strong style="font-size:1rem;">{{{{ entry.course_title }}}}</strong>
                            <div class="muted">Venue: <strong>{{{{ entry.venue.name }}}}</strong> &middot; {{{{ entry.department.name }}}} ({{{{ entry.get_level_display }}}})</div>
                            {actions_btns}
                        </div>
                    {{% endfor %}}
                {{% else %}}
                    <div class="muted" style="padding:10px 0;">No classes scheduled for {{{{ day }}}}.</div>
                {{% endif %}}
            </div>
        {{% endif %}}
    {{% endfor %}}
    </div>
{{% endif %}}'''

    elif arch == "glass_bioluminescent":
        sched = f'''
<div style="margin-bottom:18px;">
    <h1 style="font-size:1.7rem; font-weight:800;">Weekly Lecture Schedule</h1>
    <p class="muted">Monday through Friday clinical &amp; medical timetable portal.</p>
</div>
{kpi_html}
{filter_panel_html}
{{% if total_count == 0 and not has_filters %}}
    {empty_state_html}
{{% else %}}
    <div style="display:flex; gap:8px; overflow-x:auto; padding-bottom:10px; margin-bottom:16px;">
        <a href="?" class="glass-pill {{% if not selected_day %}}on{{% endif %}}">All Week</a>
        {{% for d in weekdays %}}
            <a href="?day={{{{ d }}}}" class="glass-pill {{% if selected_day == d %}}on{{% endif %}}">{{{{ d }}}}</a>
        {{% endfor %}}
    </div>
    {{% for day, day_entries in timetable_by_day.items %}}
        {{% if not selected_day or selected_day == day %}}
            <div class="panel">
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:14px;">
                    <h2 style="font-size:1.15rem; color:#67e8f9;">{{{{ day }}}}</h2>
                    <span class="tag">{{{{ day_entries|length }}}} classes</span>
                </div>
                {{% if day_entries %}}
                    <div class="cards-2">
                        {{% for entry in day_entries %}}
                            <div style="background:rgba(6,19,31,0.55); border:1px solid var(--border); border-left:4px solid var(--primary2); border-radius:12px; padding:14px;" data-class-item>
                                <div style="display:flex; justify-content:space-between; margin-bottom:6px;">
                                    <span class="tag">{{{{ entry.course_code }}}}</span>
                                    <strong style="color:#67e8f9; font-size:0.86rem;">{{{{ entry.start_time|time:"g:i A" }}}} - {{{{ entry.end_time|time:"g:i A" }}}}</strong>
                                </div>
                                <strong style="display:block; font-size:1rem; margin-bottom:4px;">{{{{ entry.course_title }}}}</strong>
                                <div class="muted">Venue: <strong style="color:#fff;">{{{{ entry.venue.name }}}}</strong> &middot; {{{{ entry.department.name }}}} ({{{{ entry.get_level_display }}}})</div>
                                {actions_btns}
                            </div>
                        {{% endfor %}}
                    </div>
                {{% else %}}
                    <div class="muted">No classes scheduled on {{{{ day }}}}.</div>
                {{% endif %}}
            </div>
        {{% endif %}}
    {{% endfor %}}
{{% endif %}}'''

    elif arch == "oxford_dossier":
        sched = f'''
<div style="margin-bottom:18px;">
    <h1 style="font-size:1.7rem;">Chambers &amp; Lecture Timetable</h1>
    <p class="muted">Monday to Friday Session Dossier</p>
</div>
{kpi_html}
{filter_panel_html}
{{% if total_count == 0 and not has_filters %}}
    {empty_state_html}
{{% else %}}
    {{% for day, day_entries in timetable_by_day.items %}}
        {{% if not selected_day or selected_day == day %}}
            <div class="panel">
                <span class="roman-badge">{{{{ day|upper }}}} &bull; {{{{ day_entries|length }}}} SESSIONS</span>
                {{% if day_entries %}}
                    {{% for entry in day_entries %}}
                        <div class="dossier-row" data-class-item>
                            <div>
                                <div style="font-weight:700; color:var(--primary); font-size:0.86rem;">{{{{ entry.course_code }}}} &mdash; {{{{ entry.start_time|time:"g:i A" }}}} to {{{{ entry.end_time|time:"g:i A" }}}}</div>
                                <strong style="font-size:1rem;">{{{{ entry.course_title }}}}</strong>
                                <div class="muted">Venue: <strong>{{{{ entry.venue.name }}}}</strong> &middot; {{{{ entry.department.name }}}} ({{{{ entry.get_level_display }}}})</div>
                            </div>
                            {actions_btns}
                        </div>
                    {{% endfor %}}
                {{% else %}}
                    <div class="muted" style="padding:8px 0;">No sessions recorded for {{{{ day }}}}.</div>
                {{% endif %}}
            </div>
        {{% endif %}}
    {{% endfor %}}
{{% endif %}}'''

    elif arch == "swiss_bauhaus":
        sched = f'''
<div style="margin-bottom:22px; border-bottom:4px solid #09090b; padding-bottom:12px;">
    <h1 style="font-size:2rem; font-weight:800; letter-spacing:-0.03em;">01–05 / WEEKLY TIMETABLE</h1>
    <p class="muted">Monday through Friday architectural studio &amp; lecture matrix.</p>
</div>
{kpi_html}
{filter_panel_html}
{{% if total_count == 0 and not has_filters %}}
    {empty_state_html}
{{% else %}}
    {{% for day, day_entries in timetable_by_day.items %}}
        {{% if not selected_day or selected_day == day %}}
            <section class="swiss-row">
                <div class="swiss-day">
                    <span class="swiss-num">0{{{{ forloop.counter }}}}</span>
                    <div>
                        <div style="font-weight:800; font-size:1.05rem;">{{{{ day|upper }}}}</div>
                        <div style="font-size:0.78rem; color:#a1a1aa;">{{{{ day_entries|length }}}} CLASSES</div>
                    </div>
                </div>
                <div>
                    {{% if day_entries %}}
                        {{% for entry in day_entries %}}
                            <div class="swiss-slot" data-class-item>
                                <div>
                                    <div><span class="tag">{{{{ entry.course_code }}}}</span> &nbsp;<strong>{{{{ entry.start_time|time:"H:i" }}}}–{{{{ entry.end_time|time:"H:i" }}}}</strong></div>
                                    <div style="font-weight:700; font-size:1rem; margin-top:4px;">{{{{ entry.course_title }}}}</div>
                                    <div class="muted">Venue: <strong>{{{{ entry.venue.name }}}}</strong> &middot; {{{{ entry.department.name }}}} ({{{{ entry.get_level_display }}}})</div>
                                </div>
                                {actions_btns}
                            </div>
                        {{% endfor %}}
                    {{% else %}}
                        <div style="padding:20px;" class="muted">NO SCHEDULED STUDIO OR LECTURE SESSIONS.</div>
                    {{% endif %}}
                </div>
            </section>
        {{% endif %}}
    {{% endfor %}}
{{% endif %}}'''

    elif arch == "kanban_5col":
        sched = f'''
<div style="margin-bottom:16px;">
    <h1 style="font-size:1.65rem; font-weight:800;">5-Day Science Timetable Board</h1>
    <p class="muted">Side-by-side Monday–Friday lecture columns.</p>
</div>
{kpi_html}
{filter_panel_html}
{{% if total_count == 0 and not has_filters %}}
    {empty_state_html}
{{% else %}}
    <div class="kanban-5">
    {{% for day, day_entries in timetable_by_day.items %}}
        {{% if not selected_day or selected_day == day %}}
            <section class="k-col">
                <div class="k-head k-head-{{{{ forloop.counter0 }}}}">
                    <span>{{{{ day }}}}</span>
                    <span>{{{{ day_entries|length }}}}</span>
                </div>
                {{% if day_entries %}}
                    {{% for entry in day_entries %}}
                        <article class="k-item" data-class-item>
                            <div style="font-weight:800; color:var(--primary); font-size:0.8rem;">{{{{ entry.start_time|time:"g:i A" }}}} - {{{{ entry.end_time|time:"g:i A" }}}}</div>
                            <div style="font-weight:700; margin:3px 0;"><span class="tag">{{{{ entry.course_code }}}}</span></div>
                            <div style="font-weight:700; margin-bottom:4px;">{{{{ entry.course_title }}}}</div>
                            <div class="muted">{{{{ entry.venue.name }}}}</div>
                            <div class="muted">{{{{ entry.department.name }}}} &middot; {{{{ entry.get_level_display }}}}</div>
                            {actions_btns}
                        </article>
                    {{% endfor %}}
                {{% else %}}
                    <div style="padding:14px;" class="muted">No classes.</div>
                {{% endif %}}
            </section>
        {{% endif %}}
    {{% endfor %}}
    </div>
{{% endif %}}'''

    elif arch == "botanical_pebble":
        sched = f'''
<div style="margin-bottom:16px;">
    <h1 style="font-size:1.68rem;">Weekly Lecture Schedule</h1>
    <p class="muted">Click any weekday drawer to expand or collapse Monday–Friday classes.</p>
</div>
{kpi_html}
{filter_panel_html}
{{% if total_count == 0 and not has_filters %}}
    {empty_state_html}
{{% else %}}
    {{% for day, day_entries in timetable_by_day.items %}}
        {{% if not selected_day or selected_day == day %}}
            <details class="bot-acc" open>
                <summary>
                    <span>{{{{ day }}}}</span>
                    <span class="tag">{{{{ day_entries|length }}}} classes &#9662;</span>
                </summary>
                {{% if day_entries %}}
                    {{% for entry in day_entries %}}
                        <div style="padding:14px 20px; border-top:1px solid var(--border); display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;" data-class-item>
                            <div>
                                <div><span class="tag">{{{{ entry.course_code }}}}</span> &nbsp;<strong>{{{{ entry.start_time|time:"g:i A" }}}} – {{{{ entry.end_time|time:"g:i A" }}}}</strong></div>
                                <strong style="display:block; margin-top:4px;">{{{{ entry.course_title }}}}</strong>
                                <div class="muted">Venue: <strong>{{{{ entry.venue.name }}}}</strong> &middot; {{{{ entry.department.name }}}} ({{{{ entry.get_level_display }}}})</div>
                            </div>
                            {actions_btns}
                        </div>
                    {{% endfor %}}
                {{% else %}}
                    <div style="padding:16px 20px;" class="muted">No classes scheduled for {{{{ day }}}}.</div>
                {{% endif %}}
            </details>
        {{% endif %}}
    {{% endfor %}}
{{% endif %}}'''

    elif arch == "bento_pastel":
        sched = f'''
<div style="margin-bottom:16px;">
    <h1 style="font-size:1.7rem; font-weight:800;">Weekly Timetable Bento</h1>
    <p class="muted">Monday to Friday class overview with instant department &amp; level filtering.</p>
</div>
{kpi_html}
{filter_panel_html}
{{% if total_count == 0 and not has_filters %}}
    {empty_state_html}
{{% else %}}
    <div class="cards-2">
    {{% for day, day_entries in timetable_by_day.items %}}
        {{% if not selected_day or selected_day == day %}}
            <div class="bento-card">
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
                    <span class="grad-pill">{{{{ day }}}}</span>
                    <span class="muted">{{{{ day_entries|length }}}} classes</span>
                </div>
                {{% if day_entries %}}
                    {{% for entry in day_entries %}}
                        <div style="padding:10px 12px; border-radius:12px; background:var(--surface2); margin-bottom:8px;" data-class-item>
                            <div style="display:flex; justify-content:space-between; font-size:0.84rem; margin-bottom:3px;">
                                <strong style="color:var(--primary);">{{{{ entry.course_code }}}}</strong>
                                <strong>{{{{ entry.start_time|time:"g:i A" }}}} - {{{{ entry.end_time|time:"g:i A" }}}}</strong>
                            </div>
                            <strong style="display:block;">{{{{ entry.course_title }}}}</strong>
                            <div class="muted">{{{{ entry.venue.name }}}} &middot; {{{{ entry.department.name }}}} ({{{{ entry.get_level_display }}}})</div>
                            {actions_btns}
                        </div>
                    {{% endfor %}}
                {{% else %}}
                    <div class="muted">No classes scheduled for {{{{ day }}}}.</div>
                {{% endif %}}
            </div>
        {{% endif %}}
    {{% endfor %}}
    </div>
{{% endif %}}'''

    elif arch == "maritime_logbook":
        sched = f'''
<div style="margin-bottom:16px;">
    <h1 style="font-size:1.55rem;">MARITIME WEEKLY LECTURE LOGBOOK</h1>
    <p class="muted">Chronological Monday–Friday Schedule &amp; Deck Assignments</p>
</div>
{kpi_html}
{filter_panel_html}
{{% if total_count == 0 and not has_filters %}}
    {empty_state_html}
{{% else %}}
    {{% for day, day_entries in timetable_by_day.items %}}
        {{% if not selected_day or selected_day == day %}}
            <div class="panel" style="padding:0; overflow:hidden;">
                <div class="log-head"><span>DAY: {{{{ day|upper }}}}</span><span>{{{{ day_entries|length }}}} LOGGED</span></div>
                {{% if day_entries %}}
                    <table class="arch-table">
                        <thead><tr><th>Hours</th><th>Code</th><th>Course Title</th><th>Deck / Venue</th><th>Dept &amp; Level</th>{{% if user.is_authenticated %}}<th>Actions</th>{{% endif %}}</tr></thead>
                        <tbody>
                        {{% for entry in day_entries %}}
                            <tr data-class-item>
                                <td data-label="Hours" style="font-family:'Space Mono', monospace;">{{{{ entry.start_time|time:"Hi" }}}}–{{{{ entry.end_time|time:"Hi" }}}} HRS</td>
                                <td data-label="Code"><span class="tag">{{{{ entry.course_code }}}}</span></td>
                                <td data-label="Course"><strong>{{{{ entry.course_title }}}}</strong></td>
                                <td data-label="Venue"><strong>{{{{ entry.venue.name }}}}</strong></td>
                                <td data-label="Dept" class="muted">{{{{ entry.department.name }}}} ({{{{ entry.get_level_display }}}})</td>
                                {{% if user.is_authenticated %}}<td data-label="Actions">{actions_btns}</td>{{% endif %}}
                            </tr>
                        {{% endfor %}}
                        </tbody>
                    </table>
                {{% else %}}
                    <div style="padding:14px;" class="muted">No classes logged for {{{{ day }}}}.</div>
                {{% endif %}}
            </div>
        {{% endif %}}
    {{% endfor %}}
{{% endif %}}'''

    elif arch == "gallery_mosaic":
        sched = f'''
<div style="margin-bottom:16px;">
    <h1 style="font-size:1.85rem;">Studio &amp; Rehearsal Timetable</h1>
    <p class="muted">Curated Monday to Friday class gallery.</p>
</div>
{kpi_html}
{filter_panel_html}
{{% if total_count == 0 and not has_filters %}}
    {empty_state_html}
{{% else %}}
    {{% for day, day_entries in timetable_by_day.items %}}
        {{% if not selected_day or selected_day == day %}}
            <section style="margin-bottom:24px;">
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
                    <h2 style="font-size:1.4rem; color:var(--primary);">{{{{ day }}}}</h2>
                    <span class="tag">{{{{ day_entries|length }}}} Sessions</span>
                </div>
                {{% if day_entries %}}
                    <div class="cards-3">
                    {{% for entry in day_entries %}}
                        <article class="art-tile" data-class-item>
                            <div style="display:flex; justify-content:space-between; margin-bottom:6px;">
                                <span class="tag">{{{{ entry.course_code }}}}</span>
                                <strong style="font-size:0.84rem;">{{{{ entry.start_time|time:"g:i A" }}}}–{{{{ entry.end_time|time:"g:i A" }}}}</strong>
                            </div>
                            <strong style="display:block; font-size:1rem; margin-bottom:4px;">{{{{ entry.course_title }}}}</strong>
                            <div class="muted">Studio/Hall: <strong>{{{{ entry.venue.name }}}}</strong></div>
                            <div class="muted">{{{{ entry.department.name }}}} &middot; {{{{ entry.get_level_display }}}}</div>
                            {actions_btns}
                        </article>
                    {{% endfor %}}
                    </div>
                {{% else %}}
                    <div class="panel muted">No sessions scheduled on {{{{ day }}}}.</div>
                {{% endif %}}
            </section>
        {{% endif %}}
    {{% endfor %}}
{{% endif %}}'''

    elif arch == "cyber_ide":
        sched = f'''
<div style="margin-bottom:16px;">
    <h1 style="font-size:1.5rem; color:var(--primary);">$ ./timetable --week=mon-fri</h1>
    <p class="muted">Vanguard Computing &amp; AI Schedule Terminal</p>
</div>
{kpi_html}
{filter_panel_html}
{{% if total_count == 0 and not has_filters %}}
    {empty_state_html}
{{% else %}}
    {{% for day, day_entries in timetable_by_day.items %}}
        {{% if not selected_day or selected_day == day %}}
            <div class="ide-win">
                <div class="ide-bar">
                    <div class="dots"><span style="background:#ef4444;"></span><span style="background:#eab308;"></span><span style="background:#10b981;"></span> &nbsp;{{{{ day|lower }}}}.schedule</div>
                    <span class="tag">{{{{ day_entries|length }}}} slots</span>
                </div>
                {{% if day_entries %}}
                    {{% for entry in day_entries %}}
                        <div class="ide-row" data-class-item>
                            <div style="color:var(--primary); font-weight:700;">{{{{ entry.start_time|time:"H:i" }}}} -&gt; {{{{ entry.end_time|time:"H:i" }}}}</div>
                            <div><span class="tag">{{{{ entry.course_code }}}}</span></div>
                            <div>
                                <strong style="display:block;">{{{{ entry.course_title }}}}</strong>
                                <span class="muted">venue="{{{{ entry.venue.name }}}}" dept="{{{{ entry.department.name }}}}" lvl={{level:{{{{ entry.level }}}}}}</span>
                            </div>
                            {actions_btns}
                        </div>
                    {{% endfor %}}
                {{% else %}}
                    <div style="padding:14px 16px;" class="muted">// 0 classes scheduled for {{{{ day }}}}</div>
                {{% endif %}}
            </div>
        {{% endif %}}
    {{% endfor %}}
{{% endif %}}'''

    elif arch == "clinical_rail":
        sched = f'''
<div style="margin-bottom:16px;">
    <h1 style="font-size:1.65rem; font-weight:700;">Weekly Public Health Timetable</h1>
    <p class="muted">Jump straight to any weekday or filter by Department and Level.</p>
</div>
{kpi_html}
{filter_panel_html}
{{% if total_count == 0 and not has_filters %}}
    {empty_state_html}
{{% else %}}
    <div class="rail-nav">
        {{% for d in weekdays %}}<a href="#day-{{{{ d }}}}" class="rail-a">{{{{ d }}}}</a>{{% endfor %}}
    </div>
    {{% for day, day_entries in timetable_by_day.items %}}
        {{% if not selected_day or selected_day == day %}}
            <div class="panel" id="day-{{{{ day }}}}" style="padding:0; overflow:hidden;">
                <div class="day-header-bar"><span>{{{{ day }}}}</span><span class="tag">{{{{ day_entries|length }}}} classes</span></div>
                {{% if day_entries %}}
                    {{% for entry in day_entries %}}
                        <div style="padding:14px 18px; border-bottom:1px solid var(--border); display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;" data-class-item>
                            <div>
                                <div style="margin-bottom:3px;"><span class="tag">{{{{ entry.course_code }}}}</span> &nbsp;<strong>{{{{ entry.start_time|time:"g:i A" }}}} - {{{{ entry.end_time|time:"g:i A" }}}}</strong></div>
                                <strong style="font-size:1rem;">{{{{ entry.course_title }}}}</strong>
                                <div class="muted">Venue: <strong>{{{{ entry.venue.name }}}}</strong> &middot; {{{{ entry.department.name }}}} ({{{{ entry.get_level_display }}}})</div>
                            </div>
                            {actions_btns}
                        </div>
                    {{% endfor %}}
                {{% else %}}
                    <div style="padding:14px 18px;" class="muted">No classes scheduled for {{{{ day }}}}.</div>
                {{% endif %}}
            </div>
        {{% endif %}}
    {{% endfor %}}
{{% endif %}}'''

    elif arch == "cockpit_hud":
        sched = f'''
<div style="margin-bottom:16px;">
    <h1 style="font-size:1.75rem; font-weight:700; color:var(--primary);">FLIGHT OPS // WEEKLY LECTURE HUD</h1>
    <p class="muted">Monday through Friday Aviation Timetable Board</p>
</div>
{kpi_html}
{filter_panel_html}
{{% if total_count == 0 and not has_filters %}}
    {empty_state_html}
{{% else %}}
    {{% for day, day_entries in timetable_by_day.items %}}
        {{% if not selected_day or selected_day == day %}}
            <section style="margin-bottom:22px;">
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
                    <h2 style="font-size:1.2rem; color:var(--primary2); letter-spacing:0.06em;">{{{{ day|upper }}}}</h2>
                    <span class="tag">{{{{ day_entries|length }}}} SORTIES</span>
                </div>
                {{% if day_entries %}}
                    {{% for entry in day_entries %}}
                        <div class="hud-card" data-class-item>
                            <div class="hud-time">{{{{ entry.start_time|time:"H:i" }}}} – {{{{ entry.end_time|time:"H:i" }}}}</div>
                            <div>
                                <div><span class="tag">{{{{ entry.course_code }}}}</span> &nbsp;<strong>{{{{ entry.course_title }}}}</strong></div>
                                <div class="muted" style="margin-top:3px;">BAY/VENUE: <strong style="color:#fff;">{{{{ entry.venue.name }}}}</strong> &middot; {{{{ entry.department.name }}}} ({{{{ entry.get_level_display }}}})</div>
                            </div>
                            {actions_btns}
                        </div>
                    {{% endfor %}}
                {{% else %}}
                    <div class="panel muted">NO CLASSES SCHEDULED ON {{{{ day|upper }}}}.</div>
                {{% endif %}}
            </section>
        {{% endif %}}
    {{% endfor %}}
{{% endif %}}'''

    elif arch == "right_dock_media":
        sched = f'''
<div style="margin-bottom:16px;">
    <h1 style="font-size:1.75rem;">Broadcast &amp; Editorial Timetable</h1>
    <p class="muted">Monday to Friday Agenda with Sticky Control Dock</p>
</div>
{kpi_html}
<div class="right-shell">
    <div>
        {{% if total_count == 0 and not has_filters %}}
            {empty_state_html}
        {{% else %}}
            {{% for day, day_entries in timetable_by_day.items %}}
                {{% if not selected_day or selected_day == day %}}
                    <div class="panel" style="padding:0; overflow:hidden;">
                        <div class="day-header-bar"><span>{{{{ day }}}}</span><span class="tag">{{{{ day_entries|length }}}} classes</span></div>
                        {{% if day_entries %}}
                            {{% for entry in day_entries %}}
                                <div class="media-slot" data-class-item>
                                    <div>
                                        <div style="margin-bottom:3px;"><span class="tag">{{{{ entry.course_code }}}}</span> &nbsp;<strong style="color:var(--primary2); font-size:0.86rem;">{{{{ entry.start_time|time:"g:i A" }}}} – {{{{ entry.end_time|time:"g:i A" }}}}</strong></div>
                                        <strong>{{{{ entry.course_title }}}}</strong>
                                        <div class="muted">Venue: <strong>{{{{ entry.venue.name }}}}</strong> &middot; {{{{ entry.department.name }}}} ({{{{ entry.get_level_display }}}})</div>
                                    </div>
                                    {actions_btns}
                                </div>
                            {{% endfor %}}
                        {{% else %}}
                            <div style="padding:14px 16px;" class="muted">No classes scheduled for {{{{ day }}}}.</div>
                        {{% endif %}}
                    </div>
                {{% endif %}}
            {{% endfor %}}
        {{% endif %}}
    </div>
    <aside class="dock-box">
        <h3 style="font-size:1.05rem; margin-bottom:12px; color:var(--primary2);">Filter Agenda</h3>
        <form method="get">
            <div class="field" style="margin-bottom:10px;">
                <label for="department">Department</label>
                <select name="department" id="department">
                    <option value="">All Departments</option>
                    {{% for dept in departments %}}<option value="{{{{ dept.id }}}}" {{% if selected_department == dept.id|stringformat:"s" %}}selected{{% endif %}}>{{{{ dept.name }}}}</option>{{% endfor %}}
                </select>
            </div>
            <div class="field" style="margin-bottom:10px;">
                <label for="level">Academic Level</label>
                <select name="level" id="level">
                    <option value="">All Levels</option>
                    {{% for code, label in levels %}}<option value="{{{{ code }}}}" {{% if selected_level == code %}}selected{{% endif %}}>{{{{ label }}}}</option>{{% endfor %}}
                </select>
            </div>
            <div class="field" style="margin-bottom:10px;">
                <label for="day">Day</label>
                <select name="day" id="day">
                    <option value="">Mon – Fri</option>
                    {{% for d in weekdays %}}<option value="{{{{ d }}}}" {{% if selected_day == d %}}selected{{% endif %}}>{{{{ d }}}}</option>{{% endfor %}}
                </select>
            </div>
            <div class="field" style="margin-bottom:12px;">
                <label for="live-quick-search">Quick Search</label>
                <input type="text" id="live-quick-search" name="q" value="{{{{ search_query }}}}" placeholder="Course or studio...">
            </div>
            <button type="submit" class="btn btn-primary" style="width:100%;">Apply Filters</button>
            {{% if has_filters %}}<a href="{{% url 'timetable:list' %}}" class="btn btn-outline" style="width:100%; margin-top:8px;">Reset</a>{{% endif %}}
        </form>
    </aside>
</div>'''

    else:  # nordic_timeline
        sched = f'''
<div style="margin-bottom:16px;">
    <h1 style="font-size:1.7rem; font-weight:700;">Polytechnic Weekly Timeline</h1>
    <p class="muted">Nordic frosted schedule view from Monday to Friday.</p>
</div>
{kpi_html}
{filter_panel_html}
{{% if total_count == 0 and not has_filters %}}
    {empty_state_html}
{{% else %}}
    {{% for day, day_entries in timetable_by_day.items %}}
        {{% if not selected_day or selected_day == day %}}
            <section style="margin-bottom:26px;">
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
                    <h2 style="font-size:1.18rem; color:var(--primary);">{{{{ day }}}}</h2>
                    <span class="tag">{{{{ day_entries|length }}}} classes</span>
                </div>
                <div class="tl-wrap">
                    {{% if day_entries %}}
                        {{% for entry in day_entries %}}
                            <article class="tl-card" data-class-item>
                                <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px; margin-bottom:4px;">
                                    <span class="tag">{{{{ entry.course_code }}}}</span>
                                    <strong style="color:var(--primary2); font-size:0.88rem;">{{{{ entry.start_time|time:"g:i A" }}}} – {{{{ entry.end_time|time:"g:i A" }}}}</strong>
                                </div>
                                <strong style="display:block; font-size:1rem;">{{{{ entry.course_title }}}}</strong>
                                <div class="muted" style="margin-top:2px;">Venue: <strong>{{{{ entry.venue.name }}}}</strong> &middot; {{{{ entry.department.name }}}} ({{{{ entry.get_level_display }}}})</div>
                                {actions_btns}
                            </article>
                        {{% endfor %}}
                    {{% else %}}
                        <div class="tl-card muted">No classes scheduled for {{{{ day }}}}.</div>
                    {{% endif %}}
                </div>
            </section>
        {{% endif %}}
    {{% endfor %}}
{{% endif %}}'''

    list_html = f'''{{% extends "timetable/base.html" %}}
{{% block title %}}{brand} - Weekly Class Timetable{{% endblock %}}
{{% block content %}}
{sched}
{{% if not user.is_authenticated %}}
    <p class="muted" style="margin-top: 22px; text-align: center;">
        Administrator? <a href="{{% url 'timetable:login' %}}">Sign in</a> (<strong>{admin_u}</strong> / <strong>{admin_p}</strong>) to add departments, venues, and classes.
    </p>
{{% endif %}}
{{% endblock %}}'''

    form_html = f'''{{% extends "timetable/base.html" %}}
{{% block title %}}{{{{ title }}}} - {brand}{{% endblock %}}
{{% block content %}}
<div class="panel" style="max-width: 680px; margin: 0 auto;">
    <h2 style="font-size: 1.35rem; margin-bottom: 6px;">{{{{ title }}}}</h2>
    <p class="muted" style="margin-bottom: 16px;">Automated check: two classes cannot share the same lecture venue at overlapping times on the same day.</p>

    {{% if missing_prereqs %}}
        <div class="alert alert-info">
            No Departments or Lecture Venues exist yet. <a href="{{% url 'timetable:manage' %}}"><strong>Add Departments &amp; Venues first &rarr;</strong></a>
        </div>
    {{% endif %}}

    {{% if form.non_field_errors %}}
        <div class="alert alert-danger">
            {{% for error in form.non_field_errors %}}<div>{{{{ error }}}}</div>{{% endfor %}}
        </div>
    {{% endif %}}

    <form method="post">
        {{% csrf_token %}}
        <div class="form-grid">
            <div class="field">
                <label for="{{{{ form.course_code.id_for_label }}}}">Course Code</label>
                {{{{ form.course_code }}}}
                {{% if form.course_code.errors %}}<span class="field-error">{{{{ form.course_code.errors.0 }}}}</span>{{% endif %}}
            </div>
            <div class="field">
                <label for="{{{{ form.course_title.id_for_label }}}}">Course Title</label>
                {{{{ form.course_title }}}}
                {{% if form.course_title.errors %}}<span class="field-error">{{{{ form.course_title.errors.0 }}}}</span>{{% endif %}}
            </div>
            <div class="field">
                <label for="{{{{ form.department.id_for_label }}}}">Department (<a href="{{% url 'timetable:manage' %}}">+ Add</a>)</label>
                {{{{ form.department }}}}
                {{% if form.department.errors %}}<span class="field-error">{{{{ form.department.errors.0 }}}}</span>{{% endif %}}
            </div>
            <div class="field">
                <label for="{{{{ form.level.id_for_label }}}}">Academic Level</label>
                {{{{ form.level }}}}
            </div>
            <div class="field">
                <label for="{{{{ form.venue.id_for_label }}}}">Lecture Venue (<a href="{{% url 'timetable:manage' %}}">+ Add</a>)</label>
                {{{{ form.venue }}}}
                {{% if form.venue.errors %}}<span class="field-error">{{{{ form.venue.errors.0 }}}}</span>{{% endif %}}
            </div>
            <div class="field">
                <label for="{{{{ form.day.id_for_label }}}}">Day of Week</label>
                {{{{ form.day }}}}
            </div>
            <div class="field">
                <label for="{{{{ form.start_time.id_for_label }}}}">Start Time</label>
                {{{{ form.start_time }}}}
            </div>
            <div class="field">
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
{{% endblock %}}'''

    manage_html = f'''{{% extends "timetable/base.html" %}}
{{% block title %}}Departments &amp; Venues - {brand}{{% endblock %}}
{{% block content %}}
<div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:18px;">
    <div>
        <h1 style="font-size:1.45rem;">Departments &amp; Lecture Venues</h1>
        <p class="muted">Create departments and lecture venues here before scheduling classes.</p>
    </div>
    <a href="{{% url 'timetable:entry_create' %}}" class="btn btn-primary">+ Schedule Class</a>
</div>

<div class="cards-2">
    <div class="panel">
        <h2 style="font-size:1.1rem; margin-bottom:12px;">Add Department</h2>
        <form method="post">
            {{% csrf_token %}}
            <input type="hidden" name="action" value="add_dept">
            <div class="field" style="margin-bottom:10px;">
                <label>Department Name</label>
                {{{{ dept_form.name }}}}
                {{% if dept_form.name.errors %}}<span class="field-error">{{{{ dept_form.name.errors.0 }}}}</span>{{% endif %}}
            </div>
            <div class="field" style="margin-bottom:12px;">
                <label>Short Code</label>
                {{{{ dept_form.code }}}}
                {{% if dept_form.code.errors %}}<span class="field-error">{{{{ dept_form.code.errors.0 }}}}</span>{{% endif %}}
            </div>
            <button type="submit" class="btn btn-primary" style="width:100%;">Add Department</button>
        </form>
        <div style="margin-top:16px; border-top:1px solid var(--border); padding-top:12px;">
            <strong class="muted" style="display:block; margin-bottom:8px;">Existing Departments ({{{{ departments|length }}}})</strong>
            {{% for d in departments %}}
                <div style="display:flex; justify-content:space-between; align-items:center; padding:6px 0; border-bottom:1px solid var(--border);">
                    <span>{{{{ d }}}}</span>
                    <form method="post" style="margin:0;">
                        {{% csrf_token %}}
                        <input type="hidden" name="action" value="del_dept">
                        <input type="hidden" name="id" value="{{{{ d.id }}}}">
                        <button type="submit" class="btn btn-danger btn-sm">Delete</button>
                    </form>
                </div>
            {{% empty %}}
                <p class="muted">No departments created yet.</p>
            {{% endfor %}}
        </div>
    </div>

    <div class="panel">
        <h2 style="font-size:1.1rem; margin-bottom:12px;">Add Lecture Venue</h2>
        <form method="post">
            {{% csrf_token %}}
            <input type="hidden" name="action" value="add_venue">
            <div class="field" style="margin-bottom:10px;">
                <label>Venue Name</label>
                {{{{ venue_form.name }}}}
                {{% if venue_form.name.errors %}}<span class="field-error">{{{{ venue_form.name.errors.0 }}}}</span>{{% endif %}}
            </div>
            <div class="field" style="margin-bottom:12px;">
                <label>Capacity (Optional)</label>
                {{{{ venue_form.capacity }}}}
            </div>
            <button type="submit" class="btn btn-primary" style="width:100%;">Add Venue</button>
        </form>
        <div style="margin-top:16px; border-top:1px solid var(--border); padding-top:12px;">
            <strong class="muted" style="display:block; margin-bottom:8px;">Existing Venues ({{{{ venues|length }}}})</strong>
            {{% for v in venues %}}
                <div style="display:flex; justify-content:space-between; align-items:center; padding:6px 0; border-bottom:1px solid var(--border);">
                    <span>{{{{ v }}}}</span>
                    <form method="post" style="margin:0;">
                        {{% csrf_token %}}
                        <input type="hidden" name="action" value="del_venue">
                        <input type="hidden" name="id" value="{{{{ v.id }}}}">
                        <button type="submit" class="btn btn-danger btn-sm">Delete</button>
                    </form>
                </div>
            {{% empty %}}
                <p class="muted">No lecture venues created yet.</p>
            {{% endfor %}}
        </div>
    </div>
</div>
{{% endblock %}}'''

    delete_html = f'''{{% extends "timetable/base.html" %}}
{{% block title %}}Delete Entry - {brand}{{% endblock %}}
{{% block content %}}
<div class="panel" style="max-width: 500px; margin: 20px auto;">
    <h2 style="font-size: 1.25rem; color: var(--danger); margin-bottom: 10px;">Delete Timetable Entry</h2>
    <p style="margin-bottom: 10px;">Are you sure you want to delete <strong>{{{{ entry.course_code }}}} &mdash; {{{{ entry.course_title }}}}</strong>?</p>
    <p class="muted" style="margin-bottom: 18px;">
        {{{{ entry.day }}}}, {{{{ entry.start_time|time:"g:i A" }}}} - {{{{ entry.end_time|time:"g:i A" }}}} &middot; {{{{ entry.venue.name }}}}
    </p>
    <form method="post" class="form-actions">
        {{% csrf_token %}}
        <a href="{{% url 'timetable:list' %}}" class="btn btn-outline">Cancel</a>
        <button type="submit" class="btn btn-danger">Yes, Delete</button>
    </form>
</div>
{{% endblock %}}'''

    login_html = f'''{{% extends "timetable/base.html" %}}
{{% block title %}}Admin Login - {brand}{{% endblock %}}
{{% block content %}}
<div class="panel" style="max-width: 430px; margin: 24px auto;">
    <h2 style="font-size: 1.35rem; margin-bottom: 6px;">Administrator Login</h2>
    <p class="muted" style="margin-bottom: 16px;">Credentials: <strong>{admin_u}</strong> / <strong>{admin_p}</strong></p>
    <form method="post">
        {{% csrf_token %}}
        <div class="field" style="margin-bottom: 12px;">
            <label for="id_username">Username</label>
            <input type="text" name="username" id="id_username" required autofocus>
        </div>
        <div class="field" style="margin-bottom: 18px;">
            <label for="id_password">Password</label>
            <input type="password" name="password" id="id_password" required>
        </div>
        <button type="submit" class="btn btn-primary" style="width: 100%;">Sign In</button>
    </form>
</div>
{{% endblock %}}'''

    return base_html, list_html, form_html, manage_html, delete_html, login_html


def apply_edition(cfg):
    p_dir = os.path.join(BASE_DIR, cfg["folder"]) if cfg["folder"] else BASE_DIR
    app_dir = os.path.join(p_dir, "timetable")

    # 1. Update forms.py, views.py, urls.py
    with open(os.path.join(app_dir, "forms.py"), "w", encoding="utf-8") as f:
        f.write(FORMS_PY)
    with open(os.path.join(app_dir, "views.py"), "w", encoding="utf-8") as f:
        f.write(VIEWS_PY)
    with open(os.path.join(app_dir, "urls.py"), "w", encoding="utf-8") as f:
        f.write(URLS_PY)

    # 2. Remove seed_data.py sample data script
    seed_path = os.path.join(app_dir, "management", "commands", "seed_data.py")
    if os.path.exists(seed_path):
        os.remove(seed_path)

    # 3. Wipe ALL sample data from db.sqlite3 (preserving superuser auth_user)
    db_path = os.path.join(p_dir, "db.sqlite3")
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("DELETE FROM timetable_timetableentry")
    cur.execute("DELETE FROM timetable_department")
    cur.execute("DELETE FROM timetable_venue")
    conn.commit()
    cur.execute("VACUUM")
    conn.close()

    # 4. Write all 6 distinct upgraded templates
    tpl_dir = os.path.join(app_dir, "templates", "timetable")
    os.makedirs(tpl_dir, exist_ok=True)
    base_h, list_h, form_h, manage_h, del_h, login_h = render_shell_templates(cfg)
    for fname, content in [
        ("base.html", base_h),
        ("timetable_list.html", list_h),
        ("timetable_form.html", form_h),
        ("manage_resources.html", manage_h),
        ("timetable_confirm_delete.html", del_h),
        ("login.html", login_h),
    ]:
        with open(os.path.join(tpl_dir, fname), "w", encoding="utf-8") as f:
            f.write(content)

    print(f"Upgraded UI & cleared sample data -> {cfg['folder'] or 'boysle (MAIN)'} [{cfg['arch']}]")


if __name__ == "__main__":
    for cfg in EDITIONS:
        apply_edition(cfg)
    print("\nALL 17 PROJECTS UPGRADED WITH DISTINCT UIS AND ZERO SAMPLE DATA!")
