import os
import shutil
import subprocess
import sys

BASE_DIR = r"c:\Users\HP\boysle"
SRC_DIR = os.path.join(BASE_DIR, "person16_timetable")


def copy_clean_base(dst_dir, proj_pkg, folder_name, brand_admin_header, brand_admin_title):
    if os.path.exists(dst_dir):
        shutil.rmtree(dst_dir)
    os.makedirs(dst_dir, exist_ok=True)

    # Copy staticfiles and shared timetable boilerplate (except seed_data / templates / __pycache__)
    shutil.copytree(os.path.join(SRC_DIR, "staticfiles"), os.path.join(dst_dir, "staticfiles"))
    os.makedirs(os.path.join(dst_dir, "timetable", "migrations"), exist_ok=True)
    os.makedirs(os.path.join(dst_dir, "timetable", "templates", "timetable"), exist_ok=True)
    os.makedirs(os.path.join(dst_dir, proj_pkg), exist_ok=True)

    for fname in ("__init__.py", "apps.py", "models.py", "admin.py", "forms.py", "views.py", "urls.py"):
        shutil.copy2(os.path.join(SRC_DIR, "timetable", fname), os.path.join(dst_dir, "timetable", fname))
    for fname in ("__init__.py", "0001_initial.py"):
        shutil.copy2(os.path.join(SRC_DIR, "timetable", "migrations", fname), os.path.join(dst_dir, "timetable", "migrations", fname))

    for fname in ("requirements.txt", ".vercelignore"):
        shutil.copy2(os.path.join(SRC_DIR, fname), os.path.join(dst_dir, fname))

    with open(os.path.join(dst_dir, ".gitignore"), "w", encoding="utf-8") as f:
        f.write(".vercel\n")

    with open(os.path.join(dst_dir, "manage.py"), "w", encoding="utf-8") as f:
        f.write(
            "#!/usr/bin/env python\n"
            "import os\n"
            "import sys\n\n"
            "def main():\n"
            f"    os.environ.setdefault('DJANGO_SETTINGS_MODULE', '{proj_pkg}.settings')\n"
            "    from django.core.management import execute_from_command_line\n"
            "    execute_from_command_line(sys.argv)\n\n"
            "if __name__ == '__main__':\n"
            "    main()\n"
        )

    with open(os.path.join(dst_dir, "vercel.json"), "w", encoding="utf-8") as f:
        f.write(
            "{\n"
            '  "version": 2,\n'
            '  "builds": [\n'
            "    {\n"
            f'      "src": "{proj_pkg}/wsgi.py",\n'
            '      "use": "@vercel/python",\n'
            '      "config": { "maxLambdaSize": "15mb" }\n'
            "    }\n"
            "  ],\n"
            '  "routes": [\n'
            "    {\n"
            '      "src": "/static/(.*)",\n'
            '      "dest": "/static/$1"\n'
            "    },\n"
            "    {\n"
            '      "src": "/(.*)",\n'
            f'      "dest": "{proj_pkg}/wsgi.py"\n'
            "    }\n"
            "  ]\n"
            "}\n"
        )

    # Project package files
    open(os.path.join(dst_dir, proj_pkg, "__init__.py"), "w", encoding="utf-8").close()

    with open(os.path.join(dst_dir, proj_pkg, "wsgi.py"), "w", encoding="utf-8") as f:
        f.write(
            "import os\n"
            "from django.core.wsgi import get_wsgi_application\n\n"
            f"os.environ.setdefault('DJANGO_SETTINGS_MODULE', '{proj_pkg}.settings')\n"
            "application = get_wsgi_application()\n"
            "app = application\n"
        )

    with open(os.path.join(dst_dir, proj_pkg, "urls.py"), "w", encoding="utf-8") as f:
        f.write(
            "from django.contrib import admin\n"
            "from django.urls import path, include\n\n"
            f'admin.site.site_header = "{brand_admin_header}"\n'
            f'admin.site.site_title = "{brand_admin_title}"\n'
            'admin.site.index_title = "Timetable Administration"\n\n'
            "urlpatterns = [\n"
            "    path('admin/', admin.site.urls),\n"
            "    path('', include('timetable.urls')),\n"
            "]\n"
        )

    with open(os.path.join(SRC_DIR, "nordic_system", "settings.py"), "r", encoding="utf-8") as f:
        settings_src = f.read()
    settings_src = (
        settings_src
        .replace("person16_timetable", folder_name)
        .replace("nordic_system", proj_pkg)
    )
    with open(os.path.join(dst_dir, proj_pkg, "settings.py"), "w", encoding="utf-8") as f:
        f.write(settings_src)


def write_shared_tests(dst_dir, admin_user, admin_pass):
    tests_src = f'''from datetime import time
from django.test import TestCase, Client
from django.core.exceptions import ValidationError
from django.contrib.auth import get_user_model
from django.urls import reverse
from .models import Department, Venue, TimetableEntry


class TimetableProjectTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_superuser("{admin_user}", "{admin_user}@example.com", "{admin_pass}")
        self.dept1 = Department.objects.create(name="Petroleum Engineering", code="PET")
        self.dept2 = Department.objects.create(name="Energy Systems", code="ENG")
        self.venue = Venue.objects.create(name="Hall A", capacity=120)
        self.entry = TimetableEntry.objects.create(
            course_code="PET 201",
            course_title="Reservoir Fundamentals",
            department=self.dept1,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(9, 0),
            end_time=time(11, 0),
        )

    def test_conflict_blocked(self):
        clash = TimetableEntry(
            course_code="ENG 201",
            course_title="Overlap Course",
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
            course_code="ENG 201",
            course_title="Back To Back",
            department=self.dept2,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(11, 0),
            end_time=time(13, 0),
        )
        self.assertIsNotNone(nxt.pk)

    def test_views_manage_and_filters(self):
        c = Client()
        r1 = c.get(reverse('timetable:list'), {{'department': self.dept1.id, 'level': '200'}})
        self.assertEqual(r1.status_code, 200)
        self.assertContains(r1, "PET 201")
        self.assertEqual(c.get(reverse('timetable:login')).status_code, 200)
        c.force_login(self.user)
        self.assertEqual(c.get(reverse('timetable:manage')).status_code, 200)
        r_post = c.post(reverse('timetable:manage'), {{'action': 'add_venue', 'name': 'Lab B', 'capacity': '40'}})
        self.assertEqual(r_post.status_code, 302)
        self.assertTrue(Venue.objects.filter(name='Lab B').exists())
'''
    with open(os.path.join(dst_dir, "timetable", "tests.py"), "w", encoding="utf-8") as f:
        f.write(tests_src)


# ==============================================================================
# EDITION 17 UI: Zenith Energy & Petroleum Institute (Interactive Tabs + Ticket Stubs)
# ==============================================================================
def write_person17_templates(dst_dir):
    tpl_dir = os.path.join(dst_dir, "timetable", "templates", "timetable")
    brand = "Zenith Energy & Petroleum Institute"
    admin_u, admin_p = "admin17", "password123"

    base_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{% block title %}}{brand}{{% endblock %}}</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {{
            --bg: #f6f1eb;
            --surface: #fffefb;
            --surface2: #f1e9df;
            --ink: #1b1a17;
            --muted: #6b6359;
            --primary: #c2410c;
            --primary-dark: #9a3412;
            --accent: #d97706;
            --soft: #ffedd5;
            --border: #dfd3c3;
            --danger: #b91c1c;
            --success: #15803d;
        }}
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            font-family: 'IBM Plex Sans', system-ui, sans-serif;
            background: var(--bg);
            background-image: repeating-linear-gradient(
                -45deg,
                rgba(194, 65, 12, 0.025),
                rgba(194, 65, 12, 0.025) 10px,
                transparent 10px,
                transparent 20px
            );
            color: var(--ink);
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            line-height: 1.5;
        }}
        h1, h2, h3, .brand-name {{ font-family: 'Archivo', system-ui, sans-serif; }}
        a {{ color: var(--primary); text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}
        .wrap {{ width: 100%; max-width: 1120px; margin: 0 auto; padding: 0 20px; }}

        /* Top Utility Strip + Crisp Header */
        .top-ribbon {{
            background: var(--ink);
            color: #f5ebe0;
            font-size: 0.78rem;
            padding: 6px 0;
            letter-spacing: 0.04em;
        }}
        .top-ribbon .wrap {{ display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px; }}
        header.zenith-hdr {{
            background: var(--surface);
            border-bottom: 3px solid var(--primary);
            padding: 15px 0;
        }}
        .hdr-row {{ display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 14px; }}
        .brand-name {{ font-size: 1.32rem; font-weight: 800; color: var(--ink); display: block; text-decoration: none; }}
        .brand-name:hover {{ text-decoration: none; color: var(--primary); }}
        .brand-sub {{ display: block; font-size: 0.8rem; font-weight: 500; font-family: 'IBM Plex Sans', sans-serif; color: var(--muted); }}
        nav.z-nav {{ display: flex; align-items: center; flex-wrap: wrap; gap: 10px; }}
        nav.z-nav a {{ padding: 7px 12px; font-weight: 600; font-size: 0.88rem; color: var(--ink); border-radius: 6px; }}
        nav.z-nav a:hover {{ background: var(--surface2); text-decoration: none; }}

        .btn {{
            display: inline-flex; align-items: center; justify-content: center; gap: 6px;
            padding: 9px 16px; border-radius: 8px; font-weight: 700; font-size: 0.88rem;
            border: 1.5px solid transparent; cursor: pointer; font-family: inherit;
        }}
        .btn:hover {{ text-decoration: none; filter: brightness(0.95); }}
        .btn-primary {{ background: var(--primary); color: #fff; }}
        .btn-outline {{ background: var(--surface); border-color: var(--border); color: var(--ink); }}
        .btn-danger {{ background: var(--danger); color: #fff; }}
        .btn-sm {{ padding: 5px 11px; font-size: 0.8rem; border-radius: 6px; }}

        main.z-main {{ flex: 1; padding: 26px 0 44px; }}
        .panel {{
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 20px;
            margin-bottom: 20px;
            box-shadow: 0 6px 20px rgba(27, 26, 23, 0.05);
        }}

        /* KPI Strip */
        .metric-bar {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; margin-bottom: 20px; }}
        .metric-tile {{
            background: var(--surface);
            border: 1px solid var(--border);
            border-top: 4px solid var(--primary);
            border-radius: 10px;
            padding: 14px 16px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}
        .metric-val {{ font-family: 'Archivo', sans-serif; font-size: 1.65rem; font-weight: 800; color: var(--ink); line-height: 1.1; }}
        .metric-lbl {{ font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.05em; color: var(--muted); font-weight: 700; }}
        .badge {{ display: inline-block; padding: 3px 10px; border-radius: 6px; font-size: 0.76rem; font-weight: 700; background: var(--soft); color: var(--primary-dark); }}

        /* Forms & Filter Bar */
        .filter-row {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)) auto; gap: 12px; align-items: end; }}
        .form-grid {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }}
        .cards-2 {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }}
        .field label {{ display: block; font-size: 0.78rem; font-weight: 700; color: var(--muted); text-transform: uppercase; margin-bottom: 5px; }}
        .field input, .field select {{
            width: 100%; padding: 9px 12px; border: 1.5px solid var(--border);
            border-radius: 8px; background: #fff; color: var(--ink); font-size: 0.92rem; font-family: inherit;
        }}
        .field input:focus, .field select:focus {{ outline: none; border-color: var(--primary); }}
        .field-error {{ display: block; color: var(--danger); font-size: 0.8rem; font-weight: 600; margin-top: 4px; }}
        .form-actions {{ display: flex; justify-content: flex-end; gap: 10px; flex-wrap: wrap; margin-top: 18px; }}

        /* Alerts */
        .alert {{ padding: 12px 16px; border-radius: 8px; margin-bottom: 16px; font-weight: 600; font-size: 0.9rem; border-left: 5px solid var(--primary); background: var(--soft); color: var(--primary-dark); }}
        .alert-danger, .alert-error {{ border-left-color: var(--danger); background: #fee2e2; color: #991b1b; }}
        .alert-success {{ border-left-color: var(--success); background: #dcfce7; color: #166534; }}

        /* Architecture 17: Interactive Tab Strip + Perforated Ticket Pass Cards */
        .tab-bar {{
            display: flex;
            gap: 8px;
            overflow-x: auto;
            border-bottom: 2px solid var(--border);
            padding-bottom: 12px;
            margin-bottom: 20px;
        }}
        .z-tab {{
            padding: 9px 16px;
            border-radius: 8px;
            border: 1.5px solid var(--border);
            background: var(--surface);
            color: var(--ink);
            font-weight: 700;
            font-size: 0.86rem;
            cursor: pointer;
            white-space: nowrap;
            font-family: 'Archivo', sans-serif;
        }}
        .z-tab.active {{
            background: var(--ink);
            color: #ffedd5;
            border-color: var(--ink);
        }}
        .ticket-card {{
            display: grid;
            grid-template-columns: 175px 1fr auto;
            background: var(--surface);
            border: 1.5px solid var(--border);
            border-radius: 12px;
            margin-bottom: 12px;
            overflow: hidden;
            box-shadow: 0 4px 12px rgba(27, 26, 23, 0.04);
        }}
        .ticket-stub {{
            background: var(--surface2);
            border-right: 2px dashed var(--border);
            padding: 16px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            position: relative;
        }}
        .ticket-body {{ padding: 14px 18px; display: flex; flex-direction: column; justify-content: center; }}
        .ticket-actions {{ padding: 14px 16px; display: flex; align-items: center; gap: 6px; background: #faf6f0; border-left: 1px solid var(--border); }}

        .empty-hero {{
            text-align: center; padding: 48px 24px; background: var(--surface);
            border: 2px dashed var(--border); border-radius: 14px;
        }}
        .empty-hero h3 {{ font-size: 1.28rem; margin-bottom: 8px; }}
        .empty-hero p {{ max-width: 520px; margin: 0 auto 18px; color: var(--muted); font-size: 0.94rem; }}
        .muted {{ color: var(--muted); font-size: 0.86rem; }}

        footer.z-ftr {{
            background: var(--ink); color: #d6ccc2; text-align: center;
            padding: 16px; font-size: 0.82rem;
        }}
        @media (max-width: 920px) {{
            .filter-row {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
            .ticket-card {{ grid-template-columns: 1fr; }}
            .ticket-stub {{ border-right: none; border-bottom: 2px dashed var(--border); flex-direction: row; justify-content: space-between; align-items: center; }}
            .ticket-actions {{ border-left: none; border-top: 1px solid var(--border); justify-content: flex-end; }}
        }}
        @media (max-width: 640px) {{
            .metric-bar, .filter-row, .form-grid, .cards-2 {{ grid-template-columns: 1fr; }}
            .btn-m-full {{ width: 100%; }}
        }}
    </style>
</head>
<body data-arch="ticket_tabs">
    <div class="top-ribbon">
        <div class="wrap">
            <span>ACADEMIC TIMETABLE BOARD &bull; MONDAY – FRIDAY</span>
            <span>CONFLICT-FREE VENUE DISPATCH</span>
        </div>
    </div>
    <header class="zenith-hdr">
        <div class="wrap hdr-row">
            <a href="{{% url 'timetable:list' %}}" class="brand-name">
                {brand}
                <span class="brand-sub">Upstream, Refining &amp; Energy Systems Schedule</span>
            </a>
            <nav class="z-nav">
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

    <main class="z-main">
        <div class="wrap">
            {{% if messages %}}
                {{% for message in messages %}}
                    <div class="alert alert-{{{{ message.tags|default:'info' }}}}">{{{{ message }}}}</div>
                {{% endfor %}}
            {{% endif %}}
            {{% block content %}}{{% endblock %}}
        </div>
    </main>

    <footer class="z-ftr">
        <div class="wrap">
            <strong>{brand}</strong> &bull; Monday–Friday Timetable Portal &bull; Zero-Conflict Scheduling
        </div>
    </footer>

    <script>
    document.addEventListener('DOMContentLoaded', function () {{
        const quickBox = document.getElementById('live-quick-search');
        if (quickBox) {{
            quickBox.addEventListener('input', function () {{
                const term = quickBox.value.trim().toLowerCase();
                document.querySelectorAll('[data-class-item]').forEach(function (el) {{
                    el.style.display = (!term || el.textContent.toLowerCase().includes(term)) ? '' : 'none';
                }});
            }});
        }}
        const tabs = document.querySelectorAll('[data-day-tab]');
        const groups = document.querySelectorAll('[data-day-group]');
        if (tabs.length && groups.length) {{
            tabs.forEach(function (btn) {{
                btn.addEventListener('click', function () {{
                    tabs.forEach(t => t.classList.remove('active'));
                    btn.classList.add('active');
                    const target = btn.getAttribute('data-day-tab');
                    groups.forEach(function (grp) {{
                        grp.style.display = (target === 'ALL' || grp.getAttribute('data-day-group') === target) ? '' : 'none';
                    }});
                }});
            }});
        }}
    }});
    </script>
</body>
</html>'''

    list_html = f'''{{% extends "timetable/base.html" %}}
{{% block title %}}{brand} - Weekly Class Timetable{{% endblock %}}
{{% block content %}}
<div style="display:flex; justify-content:space-between; align-items:flex-end; flex-wrap:wrap; gap:12px; margin-bottom:18px;">
    <div>
        <h1 style="font-size:1.72rem; font-weight:800;">Weekly Lecture Pass Board</h1>
        <p class="muted">Select a weekday tab below or inspect the full Monday–Friday schedule ticket deck.</p>
    </div>
    {{% if user.is_authenticated %}}
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
            <a href="{{% url 'timetable:manage' %}}" class="btn btn-outline">Manage Depts &amp; Venues</a>
            <a href="{{% url 'timetable:entry_create' %}}" class="btn btn-primary">+ Schedule Class</a>
        </div>
    {{% endif %}}
</div>

<div class="metric-bar">
    <div class="metric-tile">
        <div><div class="metric-val">{{{{ entry_count }}}}</div><div class="metric-lbl">Classes Scheduled</div></div>
        <span class="badge">Mon–Fri</span>
    </div>
    <div class="metric-tile">
        <div><div class="metric-val">{{{{ dept_count }}}}</div><div class="metric-lbl">Departments</div></div>
        <span class="badge">Programs</span>
    </div>
    <div class="metric-tile">
        <div><div class="metric-val">{{{{ venue_count }}}}</div><div class="metric-lbl">Lecture Venues</div></div>
        <span class="badge">Guarded</span>
    </div>
</div>

<div class="panel">
    <form method="get" class="filter-row">
        <div class="field">
            <label for="department">Department</label>
            <select name="department" id="department">
                <option value="">All Departments</option>
                {{% for dept in departments %}}
                    <option value="{{{{ dept.id }}}}" {{% if selected_department == dept.id|stringformat:"s" %}}selected{{% endif %}}>{{{{ dept.name }}}}</option>
                {{% endfor %}}
            </select>
        </div>
        <div class="field">
            <label for="level">Academic Level</label>
            <select name="level" id="level">
                <option value="">All Levels</option>
                {{% for code, label in levels %}}
                    <option value="{{{{ code }}}}" {{% if selected_level == code %}}selected{{% endif %}}>{{{{ label }}}}</option>
                {{% endfor %}}
            </select>
        </div>
        <div class="field">
            <label for="day">Day Filter</label>
            <select name="day" id="day">
                <option value="">Monday – Friday</option>
                {{% for d in weekdays %}}
                    <option value="{{{{ d }}}}" {{% if selected_day == d %}}selected{{% endif %}}>{{{{ d }}}}</option>
                {{% endfor %}}
            </select>
        </div>
        <div class="field">
            <label for="live-quick-search">Instant Search</label>
            <input type="text" id="live-quick-search" name="q" value="{{{{ search_query }}}}" placeholder="Course code, title, hall...">
        </div>
        <div style="display:flex; gap:8px;">
            <button type="submit" class="btn btn-primary btn-m-full">Apply</button>
            {{% if has_filters %}}<a href="{{% url 'timetable:list' %}}" class="btn btn-outline">Reset</a>{{% endif %}}
        </div>
    </form>
</div>

{{% if total_count == 0 and not has_filters %}}
<div class="empty-hero">
    <h3>No Classes Scheduled Yet</h3>
    <p>
        This timetable starts completely clean with zero sample data.
        {{% if user.is_authenticated %}}
            First add <strong>Departments &amp; Lecture Venues</strong>, then schedule your classes.
        {{% else %}}
            Sign in as an administrator (<strong>{admin_u}</strong> / <strong>{admin_p}</strong>) to create Departments, Venues, and Classes.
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
{{% else %}}
    <div class="tab-bar">
        <button type="button" class="z-tab active" data-day-tab="ALL">All Week ({{{{ total_count }}}})</button>
        {{% for day, day_entries in timetable_by_day.items %}}
            {{% if not selected_day or selected_day == day %}}
                <button type="button" class="z-tab" data-day-tab="{{{{ day }}}}">{{{{ day }}}} ({{{{ day_entries|length }}}})</button>
            {{% endif %}}
        {{% endfor %}}
    </div>

    {{% for day, day_entries in timetable_by_day.items %}}
        {{% if not selected_day or selected_day == day %}}
            <section data-day-group="{{{{ day }}}}" style="margin-bottom:24px;">
                <h2 style="font-size:1.12rem; color:var(--primary); margin-bottom:10px; text-transform:uppercase; letter-spacing:0.04em;">{{{{ day }}}}</h2>
                {{% if day_entries %}}
                    {{% for entry in day_entries %}}
                        <div class="ticket-card" data-class-item>
                            <div class="ticket-stub">
                                <span class="badge" style="width:fit-content; margin-bottom:4px;">{{{{ entry.course_code }}}}</span>
                                <strong style="font-size:0.94rem;">{{{{ entry.start_time|time:"g:i A" }}}} &ndash; {{{{ entry.end_time|time:"g:i A" }}}}</strong>
                            </div>
                            <div class="ticket-body">
                                <strong style="font-size:1.03rem; margin-bottom:3px;">{{{{ entry.course_title }}}}</strong>
                                <div class="muted">
                                    Venue: <strong>{{{{ entry.venue.name }}}}</strong> &bull;
                                    {{{{ entry.department.name }}}} ({{{{ entry.get_level_display }}}})
                                </div>
                            </div>
                            {{% if user.is_authenticated %}}
                                <div class="ticket-actions">
                                    <a href="{{% url 'timetable:entry_edit' entry.pk %}}" class="btn btn-outline btn-sm">Edit</a>
                                    <a href="{{% url 'timetable:entry_delete' entry.pk %}}" class="btn btn-danger btn-sm">Delete</a>
                                </div>
                            {{% endif %}}
                        </div>
                    {{% endfor %}}
                {{% else %}}
                    <div class="panel muted">No classes scheduled on {{{{ day }}}}.</div>
                {{% endif %}}
            </section>
        {{% endif %}}
    {{% endfor %}}
{{% endif %}}

{{% if not user.is_authenticated %}}
    <p class="muted" style="margin-top:20px; text-align:center;">
        Administrator? <a href="{{% url 'timetable:login' %}}">Sign in</a> (<strong>{admin_u}</strong> / <strong>{admin_p}</strong>) to manage timetables.
    </p>
{{% endif %}}
{{% endblock %}}'''

    _write_common_forms_auth(tpl_dir, base_html, list_html, brand, admin_u, admin_p)


# ==============================================================================
# EDITION 18 UI: Atelier Design & Textile Polytechnic (Fixed Left App Sidebar Shell + Grid/Agenda Switcher)
# ==============================================================================
def write_person18_templates(dst_dir):
    tpl_dir = os.path.join(dst_dir, "timetable", "templates", "timetable")
    brand = "Atelier Design & Textile Polytechnic"
    admin_u, admin_p = "admin18", "password123"

    base_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{% block title %}}{brand}{{% endblock %}}</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Lora:wght@600;700&family=Sora:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {{
            --rail: #2e1065;
            --rail2: #4c1d95;
            --bg: #faf8fc;
            --surface: #ffffff;
            --surface2: #f4f1f8;
            --text: #1f192e;
            --muted: #6b5f80;
            --primary: #0d9488;
            --accent: #f59e0b;
            --soft: #ccfbf1;
            --border: #e5dff0;
            --danger: #dc2626;
            --success: #059669;
        }}
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            font-family: 'Sora', system-ui, sans-serif;
            background: var(--bg);
            color: var(--text);
            min-height: 100vh;
            line-height: 1.5;
        }}
        h1, h2, h3, .serif {{ font-family: 'Lora', Georgia, serif; }}
        a {{ color: var(--primary); text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}

        /* True App Shell: Persistent Left Dark Plum Sidebar + Main Workspace Canvas */
        .app-shell {{
            display: grid;
            grid-template-columns: 270px 1fr;
            min-height: 100vh;
        }}
        aside.app-rail {{
            background: linear-gradient(180deg, var(--rail), var(--rail2));
            color: #f5f3ff;
            padding: 24px 18px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            position: sticky;
            top: 0;
            height: 100vh;
        }}
        .crest {{
            display: inline-flex; width: 40px; height: 40px; border-radius: 10px;
            background: linear-gradient(135deg, var(--primary), var(--accent));
            color: #fff; font-weight: 800; font-family: 'Lora', serif; font-size: 1.25rem;
            align-items: center; justify-content: center; margin-bottom: 12px;
        }}
        .rail-brand {{ color: #fff; font-family: 'Lora', serif; font-size: 1.2rem; font-weight: 700; display: block; line-height: 1.3; }}
        .rail-sub {{ color: #ddd6fe; font-size: 0.78rem; display: block; margin-top: 4px; margin-bottom: 24px; }}
        .rail-menu {{ display: flex; flex-direction: column; gap: 6px; }}
        .rail-link {{
            display: flex; align-items: center; justify-content: space-between;
            padding: 10px 12px; border-radius: 10px; color: #ede9fe;
            font-size: 0.88rem; font-weight: 600;
            background: rgba(255, 255, 255, 0.06);
        }}
        .rail-link:hover {{ background: rgba(255, 255, 255, 0.16); color: #fff; text-decoration: none; }}
        .rail-foot {{
            margin-top: 20px; padding-top: 14px; border-top: 1px solid rgba(255,255,255,0.16);
            font-size: 0.78rem; color: #ddd6fe;
        }}

        .workspace {{ display: flex; flex-direction: column; min-width: 0; }}
        .top-bar {{
            background: var(--surface);
            border-bottom: 1px solid var(--border);
            padding: 13px 26px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 10px;
        }}
        main.ws-body {{ flex: 1; padding: 24px 26px 40px; max-width: 1120px; width: 100%; }}

        .btn {{
            display: inline-flex; align-items: center; justify-content: center; gap: 6px;
            padding: 9px 16px; border-radius: 9px; font-weight: 600; font-size: 0.86rem;
            border: 1px solid transparent; cursor: pointer; font-family: inherit;
        }}
        .btn:hover {{ text-decoration: none; filter: brightness(0.95); }}
        .btn-primary {{ background: var(--primary); color: #fff; }}
        .btn-outline {{ background: var(--surface); border-color: var(--border); color: var(--text); }}
        .btn-danger {{ background: var(--danger); color: #fff; }}
        .btn-sm {{ padding: 5px 11px; font-size: 0.78rem; border-radius: 7px; }}

        .panel {{
            background: var(--surface); border: 1px solid var(--border); border-radius: 14px;
            padding: 20px; margin-bottom: 20px; box-shadow: 0 4px 16px rgba(46, 16, 101, 0.04);
        }}
        .kpi-grid {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; margin-bottom: 18px; }}
        .kpi-card {{
            background: var(--surface); border: 1px solid var(--border); border-left: 4px solid var(--primary);
            border-radius: 12px; padding: 14px 16px; display: flex; justify-content: space-between; align-items: center;
        }}
        .kpi-num {{ font-size: 1.55rem; font-weight: 700; color: var(--rail); line-height: 1.1; }}
        .kpi-lbl {{ font-size: 0.78rem; color: var(--muted); font-weight: 600; }}
        .tag {{ display: inline-block; padding: 3px 10px; border-radius: 99px; font-size: 0.75rem; font-weight: 700; background: var(--soft); color: #115e59; }}

        .filter-grid {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)) auto; gap: 12px; align-items: end; }}
        .form-grid {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }}
        .cards-2 {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }}
        .atelier-grid {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }}
        .atelier-grid.agenda-mode {{ grid-template-columns: 1fr; }}

        .studio-card {{
            background: var(--surface); border: 1px solid var(--border); border-radius: 14px;
            padding: 16px; display: flex; gap: 14px; align-items: flex-start;
            box-shadow: 0 4px 14px rgba(46, 16, 101, 0.04);
        }}
        .day-mono {{
            min-width: 46px; height: 46px; border-radius: 12px;
            background: var(--surface2); color: var(--rail2); border: 1px solid var(--border);
            display: flex; align-items: center; justify-content: center;
            font-family: 'Lora', serif; font-weight: 700; font-size: 1rem;
        }}

        .field label {{ display: block; font-size: 0.78rem; font-weight: 600; color: var(--muted); margin-bottom: 5px; }}
        .field input, .field select {{
            width: 100%; padding: 9px 11px; border: 1px solid var(--border); border-radius: 8px;
            font-size: 0.9rem; font-family: inherit; background: #fff; color: var(--text);
        }}
        .field input:focus, .field select:focus {{ outline: none; border-color: var(--primary); }}
        .field-error {{ display: block; color: var(--danger); font-size: 0.8rem; font-weight: 600; margin-top: 4px; }}
        .form-actions {{ display: flex; justify-content: flex-end; gap: 10px; flex-wrap: wrap; margin-top: 18px; }}

        .alert {{ padding: 12px 16px; border-radius: 10px; margin-bottom: 16px; font-weight: 600; font-size: 0.88rem; border-left: 4px solid var(--primary); background: var(--soft); color: #115e59; }}
        .alert-danger, .alert-error {{ border-left-color: var(--danger); background: #fee2e2; color: #991b1b; }}
        .alert-success {{ border-left-color: var(--success); background: #dcfce7; color: #065f46; }}

        .empty-hero {{
            text-align: center; padding: 48px 24px; background: var(--surface);
            border: 2px dashed var(--border); border-radius: 16px;
        }}
        .empty-hero h3 {{ font-size: 1.3rem; margin-bottom: 8px; }}
        .empty-hero p {{ max-width: 500px; margin: 0 auto 18px; color: var(--muted); font-size: 0.92rem; }}
        .muted {{ color: var(--muted); font-size: 0.84rem; }}
        .mode-btn.on {{ background: var(--rail); color: #fff; border-color: var(--rail); }}

        footer.ws-ftr {{ padding: 14px 26px; border-top: 1px solid var(--border); font-size: 0.8rem; color: var(--muted); background: var(--surface); }}

        @media (max-width: 980px) {{
            .app-shell {{ grid-template-columns: 1fr; }}
            aside.app-rail {{ position: static; height: auto; padding: 16px 20px; }}
            .rail-sub {{ margin-bottom: 12px; }}
            .rail-menu {{ flex-direction: row; flex-wrap: wrap; }}
            .filter-grid {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
        }}
        @media (max-width: 680px) {{
            .kpi-grid, .filter-grid, .form-grid, .cards-2, .atelier-grid {{ grid-template-columns: 1fr; }}
            .btn-m-full {{ width: 100%; }}
            .top-bar, main.ws-body {{ padding-left: 16px; padding-right: 16px; }}
        }}
    </style>
</head>
<body data-arch="atelier_sidebar_shell">
    <div class="app-shell">
        <aside class="app-rail">
            <div>
                <div class="crest">A</div>
                <a href="{{% url 'timetable:list' %}}" class="rail-brand">{brand}</a>
                <span class="rail-sub">Studios, Textiles &amp; Spatial Architecture</span>
                <nav class="rail-menu">
                    <a href="{{% url 'timetable:list' %}}" class="rail-link"><span>Weekly Timetable</span><span>&rarr;</span></a>
                    {{% if user.is_authenticated %}}
                        <a href="{{% url 'timetable:entry_create' %}}" class="rail-link"><span>+ Schedule Class</span><span>&rarr;</span></a>
                        <a href="{{% url 'timetable:manage' %}}" class="rail-link"><span>Depts &amp; Venues</span><span>&rarr;</span></a>
                        <a href="/admin/" target="_blank" class="rail-link"><span>Django Admin</span><span>&#8599;</span></a>
                        <a href="{{% url 'timetable:logout' %}}" class="rail-link"><span>Sign Out ({{{{ user.username }}}})</span><span>&times;</span></a>
                    {{% else %}}
                        <a href="{{% url 'timetable:login' %}}" class="rail-link"><span>Admin Login</span><span>&rarr;</span></a>
                    {{% endif %}}
                </nav>
            </div>
            <div class="rail-foot">
                Monday – Friday Studio Schedule &bull; Live Conflict Detection
            </div>
        </aside>

        <div class="workspace">
            <div class="top-bar">
                <strong>Weekly Academic Schedule &bull; Mon – Fri</strong>
                <span class="tag">{{% if user.is_authenticated %}}Signed in: {{{{ user.username }}}}{{% else %}}Student View{{% endif %}}</span>
            </div>

            <main class="ws-body">
                {{% if messages %}}
                    {{% for message in messages %}}
                        <div class="alert alert-{{{{ message.tags|default:'info' }}}}">{{{{ message }}}}</div>
                    {{% endfor %}}
                {{% endif %}}
                {{% block content %}}{{% endblock %}}
            </main>

            <footer class="ws-ftr">
                <strong>{brand}</strong> &bull; Conflict-Guarded Venue Scheduling Portal
            </footer>
        </div>
    </div>

    <script>
    document.addEventListener('DOMContentLoaded', function () {{
        const quickBox = document.getElementById('live-quick-search');
        if (quickBox) {{
            quickBox.addEventListener('input', function () {{
                const term = quickBox.value.trim().toLowerCase();
                document.querySelectorAll('[data-class-item]').forEach(function (el) {{
                    el.style.display = (!term || el.textContent.toLowerCase().includes(term)) ? '' : 'none';
                }});
            }});
        }}
        const gridBtn = document.getElementById('mode-grid');
        const listBtn = document.getElementById('mode-list');
        const containers = document.querySelectorAll('.atelier-grid');
        if (gridBtn && listBtn && containers.length) {{
            gridBtn.addEventListener('click', function () {{
                gridBtn.classList.add('on'); listBtn.classList.remove('on');
                containers.forEach(c => c.classList.remove('agenda-mode'));
            }});
            listBtn.addEventListener('click', function () {{
                listBtn.classList.add('on'); gridBtn.classList.remove('on');
                containers.forEach(c => c.classList.add('agenda-mode'));
            }});
        }}
    }});
    </script>
</body>
</html>'''

    list_html = f'''{{% extends "timetable/base.html" %}}
{{% block title %}}{brand} - Weekly Class Timetable{{% endblock %}}
{{% block content %}}
<div style="display:flex; justify-content:space-between; align-items:flex-end; flex-wrap:wrap; gap:12px; margin-bottom:18px;">
    <div>
        <h1 style="font-size:1.72rem;">Studio &amp; Lecture Matrix</h1>
        <p class="muted">Browse Monday to Friday studio blocks or switch between Grid Cards and Agenda Rows.</p>
    </div>
    <div style="display:flex; gap:6px;">
        <button type="button" id="mode-grid" class="btn btn-outline btn-sm mode-btn on">Grid Cards</button>
        <button type="button" id="mode-list" class="btn btn-outline btn-sm mode-btn">Agenda Rows</button>
    </div>
</div>

<div class="kpi-grid">
    <div class="kpi-card">
        <div><div class="kpi-num">{{{{ entry_count }}}}</div><div class="kpi-lbl">Scheduled Classes</div></div>
        <span class="tag">Mon–Fri</span>
    </div>
    <div class="kpi-card">
        <div><div class="kpi-num">{{{{ dept_count }}}}</div><div class="kpi-lbl">Departments</div></div>
        <span class="tag">Studios</span>
    </div>
    <div class="kpi-card">
        <div><div class="kpi-num">{{{{ venue_count }}}}</div><div class="kpi-lbl">Lecture Venues</div></div>
        <span class="tag">Conflict-Free</span>
    </div>
</div>

<div class="panel">
    <form method="get" class="filter-grid">
        <div class="field">
            <label for="department">Department</label>
            <select name="department" id="department">
                <option value="">All Departments</option>
                {{% for dept in departments %}}
                    <option value="{{{{ dept.id }}}}" {{% if selected_department == dept.id|stringformat:"s" %}}selected{{% endif %}}>{{{{ dept.name }}}}</option>
                {{% endfor %}}
            </select>
        </div>
        <div class="field">
            <label for="level">Academic Level</label>
            <select name="level" id="level">
                <option value="">All Levels</option>
                {{% for code, label in levels %}}
                    <option value="{{{{ code }}}}" {{% if selected_level == code %}}selected{{% endif %}}>{{{{ label }}}}</option>
                {{% endfor %}}
            </select>
        </div>
        <div class="field">
            <label for="day">Day</label>
            <select name="day" id="day">
                <option value="">Monday – Friday</option>
                {{% for d in weekdays %}}
                    <option value="{{{{ d }}}}" {{% if selected_day == d %}}selected{{% endif %}}>{{{{ d }}}}</option>
                {{% endfor %}}
            </select>
        </div>
        <div class="field">
            <label for="live-quick-search">Instant Search</label>
            <input type="text" id="live-quick-search" name="q" value="{{{{ search_query }}}}" placeholder="Course code, title, studio...">
        </div>
        <div style="display:flex; gap:8px;">
            <button type="submit" class="btn btn-primary btn-m-full">Filter</button>
            {{% if has_filters %}}<a href="{{% url 'timetable:list' %}}" class="btn btn-outline">Reset</a>{{% endif %}}
        </div>
    </form>
</div>

{{% if total_count == 0 and not has_filters %}}
<div class="empty-hero">
    <h3>No Classes Scheduled Yet</h3>
    <p>
        This timetable begins clean with zero sample data.
        {{% if user.is_authenticated %}}
            Start by adding <strong>Departments &amp; Venues</strong>, then schedule your classes.
        {{% else %}}
            Sign in as administrator (<strong>{admin_u}</strong> / <strong>{admin_p}</strong>) to create Departments, Venues, and Classes.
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
{{% else %}}
    {{% for day, day_entries in timetable_by_day.items %}}
        {{% if not selected_day or selected_day == day %}}
            <section style="margin-bottom:26px;">
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
                    <h2 style="font-size:1.25rem;">{{{{ day }}}}</h2>
                    <span class="tag">{{{{ day_entries|length }}}} Sessions</span>
                </div>
                {{% if day_entries %}}
                    <div class="atelier-grid">
                    {{% for entry in day_entries %}}
                        <article class="studio-card" data-class-item>
                            <div class="day-mono">{{{{ day|slice:":3"|upper }}}}</div>
                            <div style="flex:1; min-width:0;">
                                <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:6px; margin-bottom:4px;">
                                    <span class="tag">{{{{ entry.course_code }}}}</span>
                                    <strong style="font-size:0.84rem; color:var(--rail2);">{{{{ entry.start_time|time:"g:i A" }}}} – {{{{ entry.end_time|time:"g:i A" }}}}</strong>
                                </div>
                                <strong style="display:block; font-size:0.98rem; margin-bottom:3px;">{{{{ entry.course_title }}}}</strong>
                                <div class="muted">Venue: <strong>{{{{ entry.venue.name }}}}</strong> &middot; {{{{ entry.department.name }}}} ({{{{ entry.get_level_display }}}})</div>
                                {{% if user.is_authenticated %}}
                                    <div style="display:flex; gap:6px; margin-top:10px;">
                                        <a href="{{% url 'timetable:entry_edit' entry.pk %}}" class="btn btn-outline btn-sm">Edit</a>
                                        <a href="{{% url 'timetable:entry_delete' entry.pk %}}" class="btn btn-danger btn-sm">Delete</a>
                                    </div>
                                {{% endif %}}
                            </div>
                        </article>
                    {{% endfor %}}
                    </div>
                {{% else %}}
                    <div class="panel muted">No studio or lecture classes scheduled for {{{{ day }}}}.</div>
                {{% endif %}}
            </section>
        {{% endif %}}
    {{% endfor %}}
{{% endif %}}

{{% if not user.is_authenticated %}}
    <p class="muted" style="margin-top:20px; text-align:center;">
        Administrator? <a href="{{% url 'timetable:login' %}}">Sign in</a> (<strong>{admin_u}</strong> / <strong>{admin_p}</strong>) to manage the schedule.
    </p>
{{% endif %}}
{{% endblock %}}'''

    _write_common_forms_auth(tpl_dir, base_html, list_html, brand, admin_u, admin_p)


def _write_common_forms_auth(tpl_dir, base_html, list_html, brand, admin_u, admin_p):
    form_html = f'''{{% extends "timetable/base.html" %}}
{{% block title %}}{{{{ title }}}} - {brand}{{% endblock %}}
{{% block content %}}
<div class="panel" style="max-width: 680px; margin: 0 auto;">
    <h2 style="font-size: 1.35rem; margin-bottom: 6px;">{{{{ title }}}}</h2>
    <p class="muted" style="margin-bottom: 16px;">Automated check: two classes cannot share the same lecture venue at overlapping times on the same day.</p>

    {{% if missing_prereqs %}}
        <div class="alert">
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

    for fname, content in [
        ("base.html", base_html),
        ("timetable_list.html", list_html),
        ("timetable_form.html", form_html),
        ("manage_resources.html", manage_html),
        ("timetable_confirm_delete.html", delete_html),
        ("login.html", login_html),
    ]:
        with open(os.path.join(tpl_dir, fname), "w", encoding="utf-8") as f:
            f.write(content)


def init_empty_db_with_admin(dst_dir, proj_pkg, admin_u, admin_p):
    env = os.environ.copy()
    env["DJANGO_SETTINGS_MODULE"] = f"{proj_pkg}.settings"
    subprocess.run([sys.executable, "manage.py", "migrate", "--noinput"], cwd=dst_dir, env=env, check=True)
    create_user_py = (
        "import django; django.setup(); "
        "from django.contrib.auth import get_user_model; "
        "U=get_user_model(); "
        f"U.objects.filter(username='{admin_u}').exists() or U.objects.create_superuser('{admin_u}', '{admin_u}@example.com', '{admin_p}')"
    )
    subprocess.run([sys.executable, "-c", create_user_py], cwd=dst_dir, env=env, check=True)


def main():
    # Create person17_timetable
    d17 = os.path.join(BASE_DIR, "person17_timetable")
    copy_clean_base(d17, "zenith_system", "person17_timetable", "Zenith Institute Timetable Admin", "Zenith Admin")
    write_shared_tests(d17, "admin17", "password123")
    write_person17_templates(d17)
    init_empty_db_with_admin(d17, "zenith_system", "admin17", "password123")
    print("Created person17_timetable (zenith_system) [ticket_tabs]")

    # Create person18_timetable
    d18 = os.path.join(BASE_DIR, "person18_timetable")
    copy_clean_base(d18, "atelier_system", "person18_timetable", "Atelier Polytechnic Timetable Admin", "Atelier Admin")
    write_shared_tests(d18, "admin18", "password123")
    write_person18_templates(d18)
    init_empty_db_with_admin(d18, "atelier_system", "admin18", "password123")
    print("Created person18_timetable (atelier_system) [atelier_sidebar_shell]")


if __name__ == "__main__":
    main()
