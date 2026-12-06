import os

BASE_DIR = r"c:\Users\HP\boysle"

THREE_PROJECTS = [
    {
        "num": 14,
        "folder": "person14_timetable",
        "proj_name": "aurora_system",
        "brand": "Aurora Aviation & Aerospace",
        "tagline": "School of Aeronautics & Flight Systems",
        "admin_header": "Aurora Aviation Timetable Administration",
        "admin_title": "Aurora Admin",
        "admin_user": "admin14",
        "admin_pass": "password123",
        "layout": "dark_split_cards",   # Midnight dark theme + gold time blocks
        "departments": [
            ("Aeronautical Engineering", "AERO"),
            ("Avionics & Guidance", "AVN"),
            ("Air Traffic Management", "ATM"),
            ("Aircraft Maintenance", "AMM"),
        ],
        "venues": [
            ("Hangar Lecture Bay 1", 120),
            ("Flight Sim Theatre", 45),
            ("Avionics Lab 302", 60),
            ("Propulsion Hall", 100),
        ],
        "entries": [
            ("AERO 101", "Principles of Aerodynamics", "AERO", "100", "Hangar Lecture Bay 1", "Monday", "08:00", "10:00"),
            ("AVN 201", "Aircraft Instrumentation & Sensors", "AVN", "200", "Avionics Lab 302", "Monday", "10:30", "12:30"),
            ("ATM 202", "Airspace Control & Radar Systems", "ATM", "200", "Flight Sim Theatre", "Tuesday", "09:00", "11:00"),
            ("AMM 301", "Turbine Engine Overhaul", "AMM", "300", "Propulsion Hall", "Tuesday", "11:30", "13:30"),
            ("AERO 302", "Flight Mechanics & Stability", "AERO", "300", "Hangar Lecture Bay 1", "Wednesday", "08:30", "10:30"),
            ("AVN 304", "Satellite Navigation & GPS", "AVN", "300", "Avionics Lab 302", "Wednesday", "11:00", "13:00"),
            ("ATM 401", "Aviation Meteorology & Dispatch", "ATM", "400", "Flight Sim Theatre", "Thursday", "09:00", "11:00"),
            ("AMM 204", "Airframe Structures & Composites", "AMM", "200", "Propulsion Hall", "Thursday", "12:00", "14:00"),
            ("AERO 205", "Gas Dynamics & Propulsion", "AERO", "200", "Propulsion Hall", "Friday", "08:30", "10:30"),
            ("ATM 102", "Introduction to Aviation Safety", "ATM", "100", "Hangar Lecture Bay 1", "Friday", "11:00", "13:00"),
        ],
    },
    {
        "num": 15,
        "folder": "person15_timetable",
        "proj_name": "citrus_system",
        "brand": "Coral & Cobalt Media College",
        "tagline": "Faculty of Journalism, Film & Broadcast",
        "admin_header": "Media College Timetable Administration",
        "admin_title": "Media Admin",
        "admin_user": "admin15",
        "admin_pass": "password123",
        "layout": "right_agenda",       # Warm cream paper + coral/blue + right sticky filter sidebar
        "departments": [
            ("Digital Journalism", "DJR"),
            ("Film & Broadcasting", "FLM"),
            ("Public Relations", "PRL"),
            ("Media Graphics", "MGR"),
        ],
        "venues": [
            ("Broadcast Studio A", 60),
            ("Newsroom Lab", 50),
            ("Cinema Screening Hall", 150),
            ("Editorial Suite 4", 45),
        ],
        "entries": [
            ("DJR 101", "News Writing & Reporting", "DJR", "100", "Newsroom Lab", "Monday", "08:00", "10:00"),
            ("FLM 201", "Television Production Workshop", "FLM", "200", "Broadcast Studio A", "Monday", "10:30", "12:30"),
            ("PRL 202", "Strategic Media & Crisis PR", "PRL", "200", "Editorial Suite 4", "Tuesday", "09:00", "11:00"),
            ("MGR 301", "Motion Graphics & Post-Production", "MGR", "300", "Newsroom Lab", "Tuesday", "11:30", "13:30"),
            ("FLM 303", "Documentary Filmmaking", "FLM", "300", "Cinema Screening Hall", "Wednesday", "08:30", "10:30"),
            ("DJR 304", "Investigative & Data Journalism", "DJR", "300", "Editorial Suite 4", "Wednesday", "11:00", "13:00"),
            ("PRL 401", "Corporate Communication Campaigns", "PRL", "400", "Cinema Screening Hall", "Thursday", "09:00", "11:00"),
            ("MGR 204", "Interactive UI & Editorial Layout", "MGR", "200", "Newsroom Lab", "Thursday", "12:00", "14:00"),
            ("FLM 102", "History of World Cinema", "FLM", "100", "Cinema Screening Hall", "Friday", "08:30", "10:30"),
            ("DJR 402", "Media Law & Press Ethics", "DJR", "400", "Broadcast Studio A", "Friday", "11:00", "13:00"),
        ],
    },
    {
        "num": 16,
        "folder": "person16_timetable",
        "proj_name": "nordic_system",
        "brand": "Nordic Industrial Polytechnic",
        "tagline": "Institute of Mechatronics & Energy Tech",
        "admin_header": "Nordic Polytechnic Timetable Admin",
        "admin_title": "Nordic Admin",
        "admin_user": "admin16",
        "admin_pass": "password123",
        "layout": "nordic_stepped",     # Ice gray + violet/cyan duotone ribbons + 2-col stepped cards
        "departments": [
            ("Mechatronics", "MEC"),
            ("Renewable Energy", "REN"),
            ("Industrial Automation", "IND"),
            ("Welding & Metallurgy", "WLD"),
        ],
        "venues": [
            ("Mechatronics Bay 1", 70),
            ("Solar Innovation Hall", 110),
            ("CNC Workshop 2", 55),
            ("Polytechnic Auditorium", 180),
        ],
        "entries": [
            ("MEC 101", "Applied Mechanics & Robotics", "MEC", "100", "Mechatronics Bay 1", "Monday", "08:00", "10:00"),
            ("REN 201", "Solar Photovoltaic Engineering", "REN", "200", "Solar Innovation Hall", "Monday", "10:30", "12:30"),
            ("IND 202", "PLC Programming & Pneumatics", "IND", "200", "CNC Workshop 2", "Tuesday", "09:00", "11:00"),
            ("WLD 301", "Advanced Metallurgy & Testing", "WLD", "300", "Polytechnic Auditorium", "Tuesday", "11:30", "13:30"),
            ("MEC 303", "Embedded Control Systems", "MEC", "300", "Mechatronics Bay 1", "Wednesday", "08:30", "10:30"),
            ("REN 304", "Wind & Hydro Power Systems", "REN", "300", "Solar Innovation Hall", "Wednesday", "11:00", "13:00"),
            ("IND 401", "Factory Automation & SCADA", "IND", "400", "CNC Workshop 2", "Thursday", "09:00", "11:00"),
            ("WLD 204", "Non-Destructive Inspection", "WLD", "200", "Polytechnic Auditorium", "Thursday", "12:00", "14:00"),
            ("MEC 205", "Hydraulics & Electro-Mechanical Drives", "MEC", "200", "CNC Workshop 2", "Friday", "08:30", "10:30"),
            ("REN 102", "Energy Storage & Smart Grids", "REN", "100", "Solar Innovation Hall", "Friday", "11:00", "13:00"),
        ],
    },
]


def render_templates_for_project(cfg):
    layout = cfg["layout"]
    brand = cfg["brand"]
    tagline = cfg["tagline"]
    admin_u = cfg["admin_user"]
    admin_p = cfg["admin_pass"]

    if layout == "dark_split_cards":
        # Midnight Obsidian + Electric Gold Theme (True Dark Mode!)
        base_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{% block title %}}{brand}{{% endblock %}}</title>
    <style>
        :root {{
            --bg: #0b1120;
            --surface: #111827;
            --card: #1e293b;
            --gold: #eab308;
            --gold-soft: rgba(234, 179, 8, 0.14);
            --text: #f8fafc;
            --muted: #94a3b8;
            --border: #334155;
            --danger: #f43f5e;
            --danger-bg: rgba(244, 63, 94, 0.14);
            --ok: #34d399;
            --ok-bg: rgba(52, 211, 153, 0.14);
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
        a {{ color: var(--gold); text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}

        header {{
            background: var(--surface);
            border-bottom: 2px solid var(--gold);
            padding: 14px 16px;
        }}
        .header-inner {{
            max-width: 1060px;
            margin: 0 auto;
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
        }}
        .brand {{ font-size: 1.15rem; font-weight: 800; color: var(--text); }}
        .brand span {{ color: var(--gold); }}
        .brand small {{ display: block; font-size: 0.76rem; color: var(--muted); font-weight: 500; }}
        nav {{ display: flex; flex-wrap: wrap; align-items: center; gap: 10px; font-size: 0.88rem; }}
        nav a {{ color: var(--text); padding: 6px 10px; border-radius: 6px; }}
        nav a:hover {{ background: var(--card); text-decoration: none; }}

        main {{
            width: 100%;
            max-width: 1060px;
            margin: 24px auto;
            padding: 0 16px;
            flex: 1;
        }}
        .btn {{
            display: inline-block;
            padding: 8px 14px;
            border-radius: 6px;
            font-size: 0.88rem;
            font-weight: 700;
            border: 1px solid transparent;
            cursor: pointer;
            text-align: center;
        }}
        .btn:hover {{ text-decoration: none; opacity: 0.9; }}
        .btn-primary {{ background: var(--gold); color: #0b1120 !important; }}
        .btn-outline {{ background: transparent; color: var(--text) !important; border-color: var(--border); }}
        .btn-danger {{ background: var(--danger); color: #fff !important; }}
        .btn-sm {{ padding: 4px 10px; font-size: 0.8rem; }}

        .alert {{
            padding: 12px 14px;
            border-radius: 8px;
            margin-bottom: 16px;
            font-size: 0.9rem;
            border: 1px solid var(--border);
            background: var(--surface);
        }}
        .alert-success {{ background: var(--ok-bg); color: var(--ok); border-color: rgba(52,211,153,0.4); }}
        .alert-error, .alert-danger {{ background: var(--danger-bg); color: #fda4af; border-color: rgba(244,63,94,0.45); }}
        .alert-info {{ background: var(--gold-soft); color: var(--gold); border-color: rgba(234,179,8,0.4); }}

        .box {{
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 10px;
            padding: 18px;
            margin-bottom: 18px;
        }}
        .filter-bar {{ display: flex; flex-wrap: wrap; gap: 12px; align-items: flex-end; }}
        .filter-group {{ flex: 1 1 180px; display: flex; flex-direction: column; gap: 4px; }}
        .filter-group label {{ font-size: 0.8rem; font-weight: 600; color: var(--muted); }}
        input, select {{
            width: 100%;
            padding: 9px 10px;
            border: 1px solid var(--border);
            border-radius: 6px;
            font-size: 0.9rem;
            background: var(--card);
            color: var(--text);
        }}
        input:focus, select:focus {{ outline: 2px solid var(--gold); border-color: var(--gold); }}

        .day-wrap {{ margin-bottom: 24px; }}
        .day-head {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 10px;
            border-bottom: 1px solid var(--border);
            padding-bottom: 6px;
        }}
        .day-head h2 {{ font-size: 1.08rem; color: var(--gold); text-transform: uppercase; letter-spacing: 0.06em; }}
        .split-grid {{
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 12px;
        }}
        .split-card {{
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 10px;
            overflow: hidden;
            display: grid;
            grid-template-columns: 122px 1fr;
        }}
        .split-time {{
            background: var(--gold-soft);
            border-right: 2px solid var(--gold);
            padding: 12px 10px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            text-align: center;
            font-weight: 800;
            font-size: 0.84rem;
            color: var(--gold);
        }}
        .split-body {{ padding: 12px 14px; display: flex; flex-direction: column; gap: 4px; }}
        .code {{ font-weight: 800; color: var(--gold); font-size: 0.88rem; }}
        .muted {{ color: var(--muted); font-size: 0.83rem; }}
        .actions {{ display: flex; gap: 6px; margin-top: 6px; flex-wrap: wrap; }}

        .form-grid {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; }}
        .form-field {{ display: flex; flex-direction: column; gap: 4px; }}
        .form-field label {{ font-size: 0.84rem; font-weight: 600; color: var(--muted); }}
        .field-error {{ color: #fda4af; font-size: 0.8rem; }}
        .form-actions {{ display: flex; justify-content: space-between; align-items: center; margin-top: 18px; gap: 10px; }}

        footer {{
            text-align: center;
            padding: 16px;
            font-size: 0.82rem;
            color: var(--muted);
            border-top: 1px solid var(--border);
            background: var(--surface);
            margin-top: 24px;
        }}

        @media (max-width: 720px) {{
            .split-grid, .form-grid {{ grid-template-columns: 1fr; }}
            .split-card {{ grid-template-columns: 1fr; }}
            .split-time {{
                border-right: none;
                border-bottom: 2px solid var(--gold);
                flex-direction: row;
                justify-content: space-between;
                padding: 8px 14px;
            }}
            .filter-bar {{ flex-direction: column; align-items: stretch; }}
            .btn-mobile-full {{ width: 100%; }}
        }}
    </style>
</head>
<body>
    <header>
        <div class="header-inner">
            <a href="{{% url 'timetable:list' %}}" class="brand">
                <span>Aurora</span> Aviation &amp; Aerospace
                <small>{tagline}</small>
            </a>
            <nav>
                <a href="{{% url 'timetable:list' %}}">Timetable</a>
                <a href="{{% url 'timetable:entry_create' %}}">+ Add Class</a>
                <a href="/admin/" target="_blank">Django Admin</a>
                {{% if user.is_authenticated %}}
                    <a href="{{% url 'timetable:logout' %}}" class="btn btn-outline btn-sm">Logout ({{{{ user.username }}}})</a>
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
    <footer>{brand} &middot; Midnight Gold Schedule Portal</footer>
</body>
</html>'''

        schedule_html = '''
{% for day, day_entries in timetable_by_day.items %}
    <section class="day-wrap">
        <div class="day-head">
            <h2>{{ day }}</h2>
            <span class="muted">{{ day_entries|length }} class{{ day_entries|length|pluralize:"es" }}</span>
        </div>
        {% if day_entries %}
            <div class="split-grid">
                {% for entry in day_entries %}
                    <article class="split-card">
                        <div class="split-time">
                            <span>{{ entry.start_time|time:"g:i A" }}</span>
                            <span style="opacity:0.7; font-size:0.74rem;">to</span>
                            <span>{{ entry.end_time|time:"g:i A" }}</span>
                        </div>
                        <div class="split-body">
                            <div><span class="code">{{ entry.course_code }}</span></div>
                            <strong>{{ entry.course_title }}</strong>
                            <div class="muted">Venue: <strong style="color:#f8fafc;">{{ entry.venue.name }}</strong></div>
                            <div class="muted">{{ entry.department.name }} &middot; {{ entry.get_level_display }}</div>
                            {% if user.is_authenticated %}
                                <div class="actions">
                                    <a href="{% url 'timetable:entry_edit' entry.pk %}" class="btn btn-outline btn-sm">Edit</a>
                                    <a href="{% url 'timetable:entry_delete' entry.pk %}" class="btn btn-danger btn-sm">Delete</a>
                                </div>
                            {% endif %}
                        </div>
                    </article>
                {% endfor %}
            </div>
        {% else %}
            <div class="box muted">No classes scheduled for {{ day }}.</div>
        {% endif %}
    </section>
{% endfor %}'''

    elif layout == "right_agenda":
        # Warm Cream Paper + Coral & Cobalt Blue + Right Sticky Filter Sidebar
        base_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{% block title %}}{brand}{{% endblock %}}</title>
    <style>
        :root {{
            --bg: #fffaf5;
            --surface: #ffffff;
            --ink: #1c1917;
            --muted: #78716c;
            --coral: #e11d48;
            --coral-soft: #fff1f2;
            --cobalt: #1d4ed8;
            --cobalt-soft: #eff6ff;
            --border: #e7e5e4;
            --danger: #dc2626;
            --danger-bg: #fef2f2;
            --ok: #15803d;
            --ok-bg: #f0fdf4;
        }}
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background: var(--bg);
            color: var(--ink);
            line-height: 1.5;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
        }}
        a {{ color: var(--coral); text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}

        header {{
            background: var(--surface);
            border-bottom: 3px solid var(--coral);
            padding: 14px 16px;
        }}
        .header-inner {{
            max-width: 1120px;
            margin: 0 auto;
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
        }}
        .brand {{ font-size: 1.15rem; font-weight: 800; color: var(--ink); }}
        .brand span {{ color: var(--coral); }}
        .brand small {{ display: block; font-size: 0.76rem; color: var(--muted); font-weight: 500; }}
        nav {{ display: flex; flex-wrap: wrap; align-items: center; gap: 10px; font-size: 0.88rem; }}
        nav a {{ color: var(--ink); padding: 6px 10px; border-radius: 6px; }}
        nav a:hover {{ background: var(--coral-soft); text-decoration: none; }}

        main {{
            width: 100%;
            max-width: 1120px;
            margin: 24px auto;
            padding: 0 16px;
            flex: 1;
        }}

        /* Right-Sidebar Workspace Layout */
        .workspace {{
            display: grid;
            grid-template-columns: 1fr 290px;
            gap: 22px;
            align-items: start;
        }}
        .right-panel {{
            position: sticky;
            top: 18px;
            background: var(--surface);
            border: 1px solid var(--border);
            border-top: 4px solid var(--cobalt);
            border-radius: 12px;
            padding: 18px;
        }}

        .btn {{
            display: inline-block;
            padding: 8px 14px;
            border-radius: 8px;
            font-size: 0.88rem;
            font-weight: 600;
            border: 1px solid transparent;
            cursor: pointer;
            text-align: center;
        }}
        .btn:hover {{ text-decoration: none; opacity: 0.92; }}
        .btn-primary {{ background: var(--coral); color: #fff !important; }}
        .btn-outline {{ background: #fff; color: var(--ink) !important; border-color: var(--border); }}
        .btn-danger {{ background: var(--danger); color: #fff !important; }}
        .btn-sm {{ padding: 4px 10px; font-size: 0.8rem; }}

        .alert {{
            padding: 12px 14px;
            border-radius: 8px;
            margin-bottom: 16px;
            font-size: 0.9rem;
            border: 1px solid var(--border);
            background: var(--surface);
        }}
        .alert-success {{ background: var(--ok-bg); color: var(--ok); border-color: #bbf7d0; }}
        .alert-error, .alert-danger {{ background: var(--danger-bg); color: var(--danger); border-color: #fecaca; }}
        .alert-info {{ background: var(--coral-soft); color: var(--coral); }}

        .box {{
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 18px;
            margin-bottom: 18px;
        }}
        .filter-group {{ display: flex; flex-direction: column; gap: 4px; margin-bottom: 12px; }}
        .filter-group label {{ font-size: 0.8rem; font-weight: 700; color: var(--muted); }}
        input, select {{
            width: 100%;
            padding: 9px 10px;
            border: 1px solid var(--border);
            border-radius: 7px;
            font-size: 0.9rem;
            background: #fff;
            color: var(--ink);
        }}
        input:focus, select:focus {{ outline: 2px solid var(--cobalt); border-color: var(--cobalt); }}

        .agenda-day {{
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 12px;
            margin-bottom: 16px;
            overflow: hidden;
        }}
        .agenda-head {{
            background: var(--coral-soft);
            padding: 10px 16px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid var(--border);
        }}
        .agenda-head strong {{ color: var(--coral); font-size: 0.98rem; }}
        .agenda-item {{
            padding: 12px 16px;
            border-bottom: 1px solid var(--border);
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
            flex-wrap: wrap;
        }}
        .agenda-item:last-child {{ border-bottom: none; }}
        .pill-blue {{
            display: inline-block;
            background: var(--cobalt-soft);
            color: var(--cobalt);
            font-weight: 700;
            font-size: 0.78rem;
            padding: 3px 9px;
            border-radius: 99px;
            margin-right: 6px;
        }}
        .pill-coral {{
            display: inline-block;
            background: var(--coral-soft);
            color: var(--coral);
            font-weight: 700;
            font-size: 0.78rem;
            padding: 3px 9px;
            border-radius: 99px;
        }}
        .muted {{ color: var(--muted); font-size: 0.84rem; }}
        .actions {{ display: flex; gap: 6px; }}

        .form-grid {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; }}
        .form-field {{ display: flex; flex-direction: column; gap: 4px; }}
        .form-field label {{ font-size: 0.84rem; font-weight: 600; }}
        .field-error {{ color: var(--danger); font-size: 0.8rem; }}
        .form-actions {{ display: flex; justify-content: space-between; align-items: center; margin-top: 18px; gap: 10px; }}

        footer {{
            text-align: center;
            padding: 16px;
            font-size: 0.82rem;
            color: var(--muted);
            border-top: 1px solid var(--border);
            background: var(--surface);
            margin-top: 24px;
        }}

        @media (max-width: 820px) {{
            .workspace {{ grid-template-columns: 1fr; }}
            .right-panel {{ position: static; order: -1; }}
            .form-grid {{ grid-template-columns: 1fr; }}
        }}
    </style>
</head>
<body>
    <header>
        <div class="header-inner">
            <a href="{{% url 'timetable:list' %}}" class="brand">
                <span>Coral &amp; Cobalt</span> Media College
                <small>{tagline}</small>
            </a>
            <nav>
                <a href="{{% url 'timetable:list' %}}">Agenda</a>
                <a href="{{% url 'timetable:entry_create' %}}">+ Add Class</a>
                <a href="/admin/" target="_blank">Django Admin</a>
                {{% if user.is_authenticated %}}
                    <a href="{{% url 'timetable:logout' %}}" class="btn btn-outline btn-sm">Logout ({{{{ user.username }}}})</a>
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
    <footer>{brand} &middot; Agenda &amp; Schedule Portal</footer>
</body>
</html>'''

        schedule_html = None  # handled custom right-sidebar block in timetable_list

    else:
        # "nordic_stepped" -> Nordic Ice-Gray + Violet/Cyan Duotone Ribbons + 2-Column Stepped Cards
        base_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{% block title %}}{brand}{{% endblock %}}</title>
    <style>
        :root {{
            --bg: #eef2f6;
            --surface: #ffffff;
            --ink: #0f172a;
            --muted: #64748b;
            --violet: #6d28d9;
            --cyan: #0891b2;
            --violet-soft: #f5f3ff;
            --cyan-soft: #ecfeff;
            --border: #dbe2ea;
            --danger: #dc2626;
            --danger-bg: #fef2f2;
            --ok: #15803d;
            --ok-bg: #f0fdf4;
        }}
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background: var(--bg);
            color: var(--ink);
            line-height: 1.5;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
        }}
        a {{ color: var(--violet); text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}

        header {{
            background: linear-gradient(90deg, #4c1d95, #0e7490);
            color: #ffffff;
            padding: 15px 16px;
        }}
        .header-inner {{
            max-width: 1060px;
            margin: 0 auto;
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
        }}
        .brand {{ font-size: 1.15rem; font-weight: 800; color: #ffffff; }}
        .brand small {{ display: block; font-size: 0.76rem; color: #e0e7ff; font-weight: 400; }}
        nav {{ display: flex; flex-wrap: wrap; align-items: center; gap: 10px; font-size: 0.88rem; }}
        nav a {{ color: #ffffff; padding: 6px 10px; border-radius: 6px; }}
        nav a:hover {{ background: rgba(255,255,255,0.14); text-decoration: none; }}

        main {{
            width: 100%;
            max-width: 1060px;
            margin: 24px auto;
            padding: 0 16px;
            flex: 1;
        }}
        .btn {{
            display: inline-block;
            padding: 8px 14px;
            border-radius: 7px;
            font-size: 0.88rem;
            font-weight: 600;
            border: 1px solid transparent;
            cursor: pointer;
            text-align: center;
        }}
        .btn:hover {{ text-decoration: none; opacity: 0.92; }}
        .btn-primary {{ background: var(--violet); color: #fff !important; }}
        .btn-light {{ background: #ffffff; color: #4c1d95 !important; }}
        .btn-outline {{ background: #fff; color: var(--ink) !important; border-color: var(--border); }}
        .btn-danger {{ background: var(--danger); color: #fff !important; }}
        .btn-sm {{ padding: 4px 10px; font-size: 0.8rem; }}

        .alert {{
            padding: 12px 14px;
            border-radius: 8px;
            margin-bottom: 16px;
            font-size: 0.9rem;
            border: 1px solid var(--border);
            background: var(--surface);
        }}
        .alert-success {{ background: var(--ok-bg); color: var(--ok); border-color: #bbf7d0; }}
        .alert-error, .alert-danger {{ background: var(--danger-bg); color: var(--danger); border-color: #fecaca; }}
        .alert-info {{ background: var(--violet-soft); color: var(--violet); }}

        .box {{
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 18px;
            margin-bottom: 20px;
        }}
        .filter-bar {{ display: flex; flex-wrap: wrap; gap: 12px; align-items: flex-end; }}
        .filter-group {{ flex: 1 1 180px; display: flex; flex-direction: column; gap: 4px; }}
        .filter-group label {{ font-size: 0.8rem; font-weight: 700; color: var(--muted); }}
        input, select {{
            width: 100%;
            padding: 9px 10px;
            border: 1px solid var(--border);
            border-radius: 7px;
            font-size: 0.9rem;
            background: #fff;
            color: var(--ink);
        }}
        input:focus, select:focus {{ outline: 2px solid var(--cyan); border-color: var(--cyan); }}

        /* Duotone Day Ribbon + 2-Col Stepped Cards */
        .day-block {{ margin-bottom: 24px; }}
        .day-ribbon {{
            background: linear-gradient(90deg, var(--violet), var(--cyan));
            color: #ffffff;
            padding: 9px 16px;
            border-radius: 9px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-weight: 700;
            margin-bottom: 12px;
        }}
        .stepped-grid {{
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 12px;
        }}
        .stepped-card {{
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 10px;
            padding: 14px 16px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            gap: 8px;
        }}
        .card-top {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 8px;
        }}
        .code-tag {{
            background: var(--violet-soft);
            color: var(--violet);
            font-weight: 800;
            font-size: 0.82rem;
            padding: 3px 9px;
            border-radius: 6px;
        }}
        .lvl-tag {{
            background: var(--cyan-soft);
            color: var(--cyan);
            font-weight: 700;
            font-size: 0.78rem;
            padding: 3px 9px;
            border-radius: 99px;
        }}
        .venue-strip {{
            background: var(--bg);
            padding: 7px 10px;
            border-radius: 6px;
            font-size: 0.83rem;
            display: flex;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 6px;
        }}
        .muted {{ color: var(--muted); font-size: 0.84rem; }}
        .actions {{ display: flex; gap: 6px; }}

        .form-grid {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; }}
        .form-field {{ display: flex; flex-direction: column; gap: 4px; }}
        .form-field label {{ font-size: 0.84rem; font-weight: 600; }}
        .field-error {{ color: var(--danger); font-size: 0.8rem; }}
        .form-actions {{ display: flex; justify-content: space-between; align-items: center; margin-top: 18px; gap: 10px; }}

        footer {{
            text-align: center;
            padding: 16px;
            font-size: 0.82rem;
            color: var(--muted);
            border-top: 1px solid var(--border);
            background: var(--surface);
            margin-top: 24px;
        }}

        @media (max-width: 680px) {{
            .stepped-grid, .form-grid {{ grid-template-columns: 1fr; }}
            .filter-bar {{ flex-direction: column; align-items: stretch; }}
            .btn-mobile-full {{ width: 100%; }}
        }}
    </style>
</head>
<body>
    <header>
        <div class="header-inner">
            <a href="{{% url 'timetable:list' %}}" class="brand">
                {brand}
                <small>{tagline}</small>
            </a>
            <nav>
                <a href="{{% url 'timetable:list' %}}">Timetable</a>
                <a href="{{% url 'timetable:entry_create' %}}">+ Add Class</a>
                <a href="/admin/" target="_blank">Django Admin</a>
                {{% if user.is_authenticated %}}
                    <a href="{{% url 'timetable:logout' %}}" class="btn btn-light btn-sm">Logout ({{{{ user.username }}}})</a>
                {{% else %}}
                    <a href="{{% url 'timetable:login' %}}" class="btn btn-light btn-sm">Admin Login</a>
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
    <footer>{brand} &middot; Polytechnic Schedule Portal</footer>
</body>
</html>'''

        schedule_html = '''
{% for day, day_entries in timetable_by_day.items %}
    <section class="day-block">
        <div class="day-ribbon">
            <span>{{ day }}</span>
            <span style="font-size:0.82rem; opacity:0.9;">{{ day_entries|length }} class{{ day_entries|length|pluralize:"es" }}</span>
        </div>
        {% if day_entries %}
            <div class="stepped-grid">
                {% for entry in day_entries %}
                    <article class="stepped-card">
                        <div>
                            <div class="card-top" style="margin-bottom:6px;">
                                <span class="code-tag">{{ entry.course_code }}</span>
                                <span class="lvl-tag">{{ entry.get_level_display }}</span>
                            </div>
                            <strong style="font-size:0.98rem;">{{ entry.course_title }}</strong>
                            <div class="muted" style="margin-top:2px;">{{ entry.department.name }}</div>
                        </div>
                        <div class="venue-strip">
                            <span><strong>{{ entry.start_time|time:"g:i A" }} - {{ entry.end_time|time:"g:i A" }}</strong></span>
                            <span class="muted">Venue: <strong style="color:var(--ink);">{{ entry.venue.name }}</strong></span>
                        </div>
                        {% if user.is_authenticated %}
                            <div class="actions">
                                <a href="{% url 'timetable:entry_edit' entry.pk %}" class="btn btn-outline btn-sm">Edit</a>
                                <a href="{% url 'timetable:entry_delete' entry.pk %}" class="btn btn-danger btn-sm">Delete</a>
                            </div>
                        {% endif %}
                    </article>
                {% endfor %}
            </div>
        {% else %}
            <div class="box muted">No classes scheduled for {{ day }}.</div>
        {% endif %}
    </section>
{% endfor %}'''

    if layout == "right_agenda":
        list_html = f'''{{% extends "timetable/base.html" %}}

{{% block title %}}{brand} - Weekly Class Timetable{{% endblock %}}

{{% block content %}}
<div style="margin-bottom: 18px;">
    <h1 style="font-size: 1.5rem; margin-bottom: 4px;">Weekly Class Agenda</h1>
    <p class="muted">Monday to Friday class schedule. Use the side panel to filter by department or level.</p>
</div>

<div class="workspace">
    <!-- Left Column: Weekly Agenda -->
    <div>
        {{% for day, day_entries in timetable_by_day.items %}}
            <section class="agenda-day">
                <div class="agenda-head">
                    <strong>{{{{ day }}}}</strong>
                    <span class="muted">{{{{ day_entries|length }}}} class{{{{ day_entries|length|pluralize:"es" }}}}</span>
                </div>
                {{% if day_entries %}}
                    {{% for entry in day_entries %}}
                        <div class="agenda-item">
                            <div>
                                <div style="margin-bottom:3px;">
                                    <span class="pill-blue">{{{{ entry.course_code }}}}</span>
                                    <span class="pill-coral">{{{{ entry.start_time|time:"g:i A" }}}} - {{{{ entry.end_time|time:"g:i A" }}}}</span>
                                </div>
                                <strong style="font-size:0.96rem;">{{{{ entry.course_title }}}}</strong>
                                <div class="muted">Venue: <strong>{{{{ entry.venue.name }}}}</strong> &middot; {{{{ entry.department.name }}}} ({{{{ entry.get_level_display }}}})</div>
                            </div>
                            {{% if user.is_authenticated %}}
                                <div class="actions">
                                    <a href="{{% url 'timetable:entry_edit' entry.pk %}}" class="btn btn-outline btn-sm">Edit</a>
                                    <a href="{{% url 'timetable:entry_delete' entry.pk %}}" class="btn btn-danger btn-sm">Delete</a>
                                </div>
                            {{% endif %}}
                        </div>
                    {{% endfor %}}
                {{% else %}}
                    <div class="agenda-item"><span class="muted">No classes scheduled for {{{{ day }}}}.</span></div>
                {{% endif %}}
            </section>
        {{% endfor %}}
    </div>

    <!-- Right Column: Sticky Filter & Admin Card -->
    <aside class="right-panel">
        <h3 style="font-size: 1rem; margin-bottom: 12px; color: var(--cobalt);">Filter Timetable</h3>
        <form method="get">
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
                <label for="level">Academic Level</label>
                <select name="level" id="level">
                    <option value="">All Levels</option>
                    {{% for code, label in levels %}}
                        <option value="{{{{ code }}}}" {{% if selected_level == code %}}selected{{% endif %}}>
                            {{{{ label }}}}
                        </option>
                    {{% endfor %}}
                </select>
            </div>

            <button type="submit" class="btn btn-primary" style="width:100%;">Apply Filters</button>
            {{% if has_filters %}}
                <a href="{{% url 'timetable:list' %}}" class="btn btn-outline" style="width:100%; margin-top:8px;">Reset Filters</a>
            {{% endif %}}
        </form>

        <div style="margin-top:16px; padding-top:14px; border-top:1px solid var(--border); font-size:0.84rem;" class="muted">
            Showing <strong>{{{{ total_count }}}}</strong> scheduled class{{{{ total_count|pluralize:"es" }}}}.
            {{% if not user.is_authenticated %}}
                <div style="margin-top:8px;">
                    Admin? <a href="{{% url 'timetable:login' %}}">Sign in</a> (<strong>{admin_u}</strong> / <strong>{admin_p}</strong>).
                </div>
            {{% endif %}}
        </div>
    </aside>
</div>
{{% endblock %}}'''
    else:
        list_html = f'''{{% extends "timetable/base.html" %}}

{{% block title %}}{brand} - Weekly Class Timetable{{% endblock %}}

{{% block content %}}
<div style="margin-bottom: 16px;">
    <h1 style="font-size: 1.48rem; margin-bottom: 3px;">Weekly Class Timetable</h1>
    <p class="muted">Monday to Friday class schedule. Filter by department or level below.</p>
</div>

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

{schedule_html}

{{% if not user.is_authenticated %}}
    <p class="muted" style="margin-top: 16px; text-align: center;">
        Administrator? <a href="{{% url 'timetable:login' %}}">Sign in</a> (Username: <strong>{admin_u}</strong>, Password: <strong>{admin_p}</strong>) to add, edit, or delete classes.
    </p>
{{% endif %}}
{{% endblock %}}'''

    form_html = f'''{{% extends "timetable/base.html" %}}
{{% block title %}}{{{{ title }}}} - {brand}{{% endblock %}}

{{% block content %}}
<div class="box" style="max-width: 650px; margin: 0 auto;">
    <h2 style="font-size: 1.25rem; margin-bottom: 6px;">{{{{ title }}}}</h2>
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
            </div>
            <div class="form-field">
                <label for="{{{{ form.level.id_for_label }}}}">Level</label>
                {{{{ form.level }}}}
            </div>
            <div class="form-field">
                <label for="{{{{ form.venue.id_for_label }}}}">Lecture Venue</label>
                {{{{ form.venue }}}}
            </div>
            <div class="form-field">
                <label for="{{{{ form.day.id_for_label }}}}">Day</label>
                {{{{ form.day }}}}
            </div>
            <div class="form-field">
                <label for="{{{{ form.start_time.id_for_label }}}}">Start Time</label>
                {{{{ form.start_time }}}}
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
{{% endblock %}}'''

    delete_html = f'''{{% extends "timetable/base.html" %}}
{{% block title %}}Delete Entry - {brand}{{% endblock %}}

{{% block content %}}
<div class="box" style="max-width: 500px; margin: 0 auto;">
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
<div class="box" style="max-width: 420px; margin: 20px auto;">
    <h2 style="font-size: 1.25rem; margin-bottom: 6px;">Admin Login</h2>
    <p class="muted" style="margin-bottom: 16px;">Demo credentials: <strong>{admin_u}</strong> / <strong>{admin_p}</strong></p>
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
{{% endblock %}}'''

    return base_html, list_html, form_html, delete_html, login_html


def create_project(cfg):
    target_dir = os.path.join(BASE_DIR, cfg["folder"])
    proj_name = cfg["proj_name"]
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

    # requirements.txt, .vercelignore, vercel.json
    with open(os.path.join(target_dir, "requirements.txt"), "w", encoding="utf-8") as f:
        f.write("Django\nwhitenoise\n")
    with open(os.path.join(target_dir, ".vercelignore"), "w", encoding="utf-8") as f:
        f.write("*.pdf\n__pycache__\n*.pyc\n")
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

    # Project package
    proj_dir = os.path.join(target_dir, proj_name)
    os.makedirs(proj_dir, exist_ok=True)
    open(os.path.join(proj_dir, "__init__.py"), "w").close()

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

admin.site.site_header = "{cfg['admin_header']}"
admin.site.site_title = "{cfg['admin_title']}"
admin.site.index_title = "Timetable Administration"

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

    # App package
    app_dir = os.path.join(target_dir, app_name)
    os.makedirs(app_dir, exist_ok=True)
    open(os.path.join(app_dir, "__init__.py"), "w").close()

    with open(os.path.join(app_dir, "apps.py"), "w", encoding="utf-8") as f:
        f.write(f'''from django.apps import AppConfig

class TimetableConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = '{app_name}'
    verbose_name = '{cfg["brand"]} Timetable'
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

    first_code = cfg["entries"][0][0]
    with open(os.path.join(app_dir, "forms.py"), "w", encoding="utf-8") as f:
        f.write(f'''from django import forms
from .models import TimetableEntry

class TimetableEntryForm(forms.ModelForm):
    class Meta:
        model = TimetableEntry
        fields = ['course_code', 'course_title', 'department', 'level', 'venue', 'day', 'start_time', 'end_time']
        widgets = {{
            'course_code': forms.TextInput(attrs={{'placeholder': 'e.g. {first_code}'}}),
            'course_title': forms.TextInput(attrs={{'placeholder': 'Course Title'}}),
            'start_time': forms.TimeInput(attrs={{'type': 'time'}}),
            'end_time': forms.TimeInput(attrs={{'type': 'time'}}),
        }}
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
from django.urls import reverse
from .models import Department, Venue, TimetableEntry


class TimetableProjectTests(TestCase):
    def setUp(self):
        self.dept1 = Department.objects.create(name="Dept One", code="DP1")
        self.dept2 = Department.objects.create(name="Dept Two", code="DP2")
        self.venue = Venue.objects.create(name="Main Hall", capacity=100)
        self.entry = TimetableEntry.objects.create(
            course_code="DP1 201",
            course_title="Core Course",
            department=self.dept1,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(9, 0),
            end_time=time(11, 0),
        )

    def test_conflict_blocked(self):
        clash = TimetableEntry(
            course_code="DP2 201",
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
            course_code="DP2 201",
            course_title="Back To Back",
            department=self.dept2,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(11, 0),
            end_time=time(13, 0),
        )
        self.assertIsNotNone(nxt.pk)

    def test_filter_and_views(self):
        c = Client()
        r1 = c.get(reverse('timetable:list'), {'department': self.dept1.id, 'level': '200'})
        self.assertEqual(r1.status_code, 200)
        self.assertContains(r1, "DP1 201")
        self.assertEqual(c.get(reverse('timetable:login')).status_code, 200)
''')

    # Seed management command
    cmd_dir = os.path.join(app_dir, "management", "commands")
    os.makedirs(cmd_dir, exist_ok=True)
    open(os.path.join(app_dir, "management", "__init__.py"), "w").close()
    open(os.path.join(cmd_dir, "__init__.py"), "w").close()

    with open(os.path.join(cmd_dir, "seed_data.py"), "w", encoding="utf-8") as f:
        f.write(f'''from datetime import time
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from timetable.models import Department, Venue, TimetableEntry


class Command(BaseCommand):
    help = "Seed sample timetable data for {cfg['brand']}"

    def handle(self, *args, **kwargs):
        u, p = "{cfg['admin_user']}", "{cfg['admin_pass']}"
        if not User.objects.filter(username=u).exists():
            User.objects.create_superuser(u, f"{{u}}@example.com", p)
            self.stdout.write(self.style.SUCCESS(f"Created {{u}} / {{p}}"))

        dept_map = {{}}
        for name, code in {cfg['departments']}:
            d, _ = Department.objects.get_or_create(name=name, defaults={{"code": code}})
            dept_map[code] = d

        venue_map = {{}}
        for name, cap in {cfg['venues']}:
            v, _ = Venue.objects.get_or_create(name=name, defaults={{"capacity": cap}})
            venue_map[name] = v

        count = 0
        for code, title, d_code, lvl, v_name, day, s_str, e_str in {cfg['entries']}:
            sh, sm = map(int, s_str.split(':'))
            eh, em = map(int, e_str.split(':'))
            st, et = time(sh, sm), time(eh, em)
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
        self.stdout.write(self.style.SUCCESS(f"Seeded {{count}} entries for {cfg['brand']}!"))
''')

    # Templates
    tpl_dir = os.path.join(app_dir, "templates", "timetable")
    os.makedirs(tpl_dir, exist_ok=True)
    base_html, list_html, form_html, delete_html, login_html = render_templates_for_project(cfg)
    for fname, content in [
        ("base.html", base_html),
        ("timetable_list.html", list_html),
        ("timetable_form.html", form_html),
        ("timetable_confirm_delete.html", delete_html),
        ("login.html", login_html),
    ]:
        with open(os.path.join(tpl_dir, fname), "w", encoding="utf-8") as f:
            f.write(content)

    # README.md
    with open(os.path.join(target_dir, "README.md"), "w", encoding="utf-8") as f:
        f.write(f'''# {cfg['brand']} — Class Timetable Portal

{cfg['tagline']} — A clean, simple, mobile-responsive Django timetable web application.

## Admin Credentials
- Username: `{cfg['admin_user']}`
- Password: `{cfg['admin_pass']}`

## Run Locally
```bash
cd {cfg['folder']}
python manage.py runserver
```
''')

    print(f"Created {cfg['folder']} ({cfg['brand']} - layout: {cfg['layout']})")


if __name__ == "__main__":
    for p in THREE_PROJECTS:
        create_project(p)
    print("\nALL 3 NEW PROJECTS CREATED!")
