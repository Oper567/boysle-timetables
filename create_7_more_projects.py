import os

BASE_DIR = r"c:\Users\HP\boysle"

SEVEN_PROJECTS = [
    {
        "num": 7,
        "folder": "person7_timetable",
        "proj_name": "sterling_system",
        "brand": "Sterling Natural Sciences",
        "tagline": "Faculty of Physical & Biological Sciences",
        "admin_header": "Sterling Natural Sciences Admin",
        "admin_title": "Sterling Admin",
        "admin_user": "admin7",
        "admin_pass": "password123",
        "accent": "#0369a1",       # Ocean Blue
        "accent_soft": "#e0f2fe",
        "bg": "#f8fafc",
        "layout": "kanban_board",  # 5-column Monday-Friday board on desktop, stacked on mobile
        "departments": [
            ("Physics", "PHY"),
            ("Chemistry", "CHM"),
            ("Mathematics", "MTH"),
            ("Biology", "BIO"),
        ],
        "venues": [
            ("Newton Physics Hall", 120),
            ("Faraday Chemistry Lab", 60),
            ("Euler Maths Theatre", 140),
            ("Darwin Bio Lab", 75),
        ],
        "entries": [
            ("PHY 101", "General Mechanics & Properties of Matter", "PHY", "100", "Newton Physics Hall", "Monday", "08:00", "10:00"),
            ("MTH 201", "Linear Algebra & Differential Equations", "MTH", "200", "Euler Maths Theatre", "Monday", "10:30", "12:30"),
            ("CHM 202", "Organic Chemistry & Reaction Mechanisms", "CHM", "200", "Faraday Chemistry Lab", "Tuesday", "09:00", "11:00"),
            ("BIO 102", "Cell Biology & Genetics", "BIO", "100", "Darwin Bio Lab", "Tuesday", "11:30", "13:30"),
            ("PHY 301", "Quantum Mechanics I", "PHY", "300", "Newton Physics Hall", "Wednesday", "08:30", "10:30"),
            ("MTH 304", "Real Analysis & Topology", "MTH", "300", "Euler Maths Theatre", "Wednesday", "11:00", "13:00"),
            ("CHM 305", "Analytical Spectroscopy", "CHM", "300", "Faraday Chemistry Lab", "Thursday", "09:00", "11:00"),
            ("BIO 401", "Molecular Biotechnology", "BIO", "400", "Darwin Bio Lab", "Thursday", "12:00", "14:00"),
            ("MTH 101", "Elementary Calculus & Vectors", "MTH", "100", "Euler Maths Theatre", "Friday", "08:30", "10:30"),
            ("PHY 402", "Solid State Physics", "PHY", "400", "Newton Physics Hall", "Friday", "11:00", "13:00"),
        ],
    },
    {
        "num": 8,
        "folder": "person8_timetable",
        "proj_name": "greenfield_system",
        "brand": "Greenfield Agriculture",
        "tagline": "College of Agricultural Sciences",
        "admin_header": "Greenfield Agriculture Admin",
        "admin_title": "Greenfield Admin",
        "admin_user": "admin8",
        "admin_pass": "password123",
        "accent": "#3f6212",       # Olive / Moss Green
        "accent_soft": "#ecfccb",
        "bg": "#f7fee7",
        "layout": "accordion",     # Clean native HTML <details open> collapsible day accordions
        "departments": [
            ("Agronomy", "AGR"),
            ("Soil Science", "SOS"),
            ("Animal Science", "ANS"),
            ("Agricultural Economics", "AEC"),
        ],
        "venues": [
            ("Agronomy Pavilion", 100),
            ("Soil Lab 2", 50),
            ("Livestock Seminar Hall", 80),
            ("Agric Lecture Theatre", 150),
        ],
        "entries": [
            ("AGR 101", "Principles of Crop Production", "AGR", "100", "Agronomy Pavilion", "Monday", "08:00", "10:00"),
            ("SOS 201", "Soil Chemistry & Fertility", "SOS", "200", "Soil Lab 2", "Monday", "10:00", "12:00"),
            ("ANS 202", "Animal Nutrition & Physiology", "ANS", "200", "Livestock Seminar Hall", "Tuesday", "09:00", "11:00"),
            ("AEC 301", "Farm Management & Agribusiness", "AEC", "300", "Agric Lecture Theatre", "Tuesday", "11:30", "13:30"),
            ("AGR 302", "Irrigation & Sustainable Farming", "AGR", "300", "Agronomy Pavilion", "Wednesday", "08:30", "10:30"),
            ("SOS 304", "Soil Microbiology & Conservation", "SOS", "300", "Soil Lab 2", "Wednesday", "11:00", "13:00"),
            ("ANS 401", "Poultry & Dairy Production Systems", "ANS", "400", "Livestock Seminar Hall", "Thursday", "09:00", "11:00"),
            ("AEC 204", "Agricultural Marketing & Trade", "AEC", "200", "Agric Lecture Theatre", "Thursday", "12:00", "14:00"),
            ("AGR 205", "Plant Genetics & Breeding", "AGR", "200", "Agronomy Pavilion", "Friday", "08:30", "10:30"),
            ("AEC 402", "Rural Development Policy", "AEC", "400", "Agric Lecture Theatre", "Friday", "11:00", "13:00"),
        ],
    },
    {
        "num": 9,
        "folder": "person9_timetable",
        "proj_name": "meridian_system",
        "brand": "Meridian Education",
        "tagline": "School of Education & Pedagogy",
        "admin_header": "Meridian Education Admin",
        "admin_title": "Meridian Admin",
        "admin_user": "admin9",
        "admin_pass": "password123",
        "accent": "#86198f",       # Deep Plum / Berry
        "accent_soft": "#fae8ff",
        "bg": "#fdf4ff",
        "layout": "magazine",      # Centered compact editorial magazine column (max 760px)
        "departments": [
            ("Educational Psychology", "EPS"),
            ("Curriculum Studies", "CUR"),
            ("Science Education", "SED"),
            ("Guidance & Counseling", "GCO"),
        ],
        "venues": [
            ("Pedagogical Hall 1", 110),
            ("Micro-Teaching Studio", 45),
            ("Education Auditorium", 180),
            ("Seminar Room B", 60),
        ],
        "entries": [
            ("EPS 101", "Foundations of Educational Psychology", "EPS", "100", "Pedagogical Hall 1", "Monday", "08:00", "10:00"),
            ("CUR 201", "Curriculum Design & Evaluation", "CUR", "200", "Education Auditorium", "Monday", "10:30", "12:30"),
            ("SED 202", "Methods of Teaching STEM", "SED", "200", "Micro-Teaching Studio", "Tuesday", "09:00", "11:00"),
            ("GCO 301", "Counseling Theories & Practice", "GCO", "300", "Seminar Room B", "Tuesday", "11:00", "13:00"),
            ("EPS 303", "Child & Adolescent Development", "EPS", "300", "Pedagogical Hall 1", "Wednesday", "08:30", "10:30"),
            ("CUR 305", "Instructional Technology & Media", "CUR", "300", "Micro-Teaching Studio", "Wednesday", "11:00", "13:00"),
            ("SED 401", "Assessment in Science Classrooms", "SED", "400", "Education Auditorium", "Thursday", "09:00", "11:00"),
            ("GCO 204", "Career Guidance & Assessment", "GCO", "200", "Seminar Room B", "Thursday", "12:00", "14:00"),
            ("CUR 102", "History & Philosophy of Education", "CUR", "100", "Education Auditorium", "Friday", "08:30", "10:30"),
            ("EPS 402", "Special Needs & Inclusive Education", "EPS", "400", "Pedagogical Hall 1", "Friday", "11:00", "13:00"),
        ],
    },
    {
        "num": 10,
        "folder": "person10_timetable",
        "proj_name": "pacific_system",
        "brand": "Pacific Maritime",
        "tagline": "Maritime & Transport Institute",
        "admin_header": "Pacific Maritime Admin",
        "admin_title": "Pacific Admin",
        "admin_user": "admin10",
        "admin_pass": "password123",
        "accent": "#1e3a5f",       # Deep Navy Slate
        "accent_soft": "#e2e8f0",
        "bg": "#f1f5f9",
        "layout": "striped_ledger",  # Classic high-density zebra-striped academic ledger
        "departments": [
            ("Marine Engineering", "MAR"),
            ("Nautical Science", "NAU"),
            ("Port & Logistics", "PLM"),
            ("Oceanography", "OCN"),
        ],
        "venues": [
            ("Navigation Bridge Sim", 40),
            ("Maritime Hall 101", 120),
            ("Logistics Theatre", 100),
            ("Ocean Lab A", 55),
        ],
        "entries": [
            ("MAR 101", "Marine Propulsion Fundamentals", "MAR", "100", "Maritime Hall 101", "Monday", "08:00", "10:00"),
            ("NAU 201", "Celestial & Electronic Navigation", "NAU", "200", "Navigation Bridge Sim", "Monday", "10:00", "12:00"),
            ("PLM 202", "Container Terminal Operations", "PLM", "200", "Logistics Theatre", "Tuesday", "09:00", "11:00"),
            ("OCN 301", "Physical Oceanography & Currents", "OCN", "300", "Ocean Lab A", "Tuesday", "11:30", "13:30"),
            ("MAR 304", "Ship Stability & Naval Architecture", "MAR", "300", "Maritime Hall 101", "Wednesday", "08:30", "10:30"),
            ("NAU 302", "Maritime Law & International Safety", "NAU", "300", "Logistics Theatre", "Wednesday", "11:00", "13:00"),
            ("PLM 401", "Global Supply Chain & Freight", "PLM", "400", "Logistics Theatre", "Thursday", "09:00", "11:00"),
            ("OCN 204", "Marine Meteorology & Weather", "OCN", "200", "Ocean Lab A", "Thursday", "12:00", "14:00"),
            ("NAU 102", "Seamanship & Vessel Handling", "NAU", "100", "Navigation Bridge Sim", "Friday", "08:30", "10:30"),
            ("MAR 402", "Marine Electrical & Automation", "MAR", "400", "Maritime Hall 101", "Friday", "11:00", "13:00"),
        ],
    },
    {
        "num": 11,
        "folder": "person11_timetable",
        "proj_name": "rosewood_system",
        "brand": "Rosewood Creative Arts",
        "tagline": "School of Fine Arts, Film & Design",
        "admin_header": "Rosewood Creative Arts Admin",
        "admin_title": "Rosewood Admin",
        "admin_user": "admin11",
        "admin_pass": "password123",
        "accent": "#9f1239",       # Warm Rose / Wine
        "accent_soft": "#ffe4e6",
        "bg": "#fff1f2",
        "layout": "tile_grid",     # 3-column class tile cards inside each weekday
        "departments": [
            ("Fine & Applied Arts", "FAA"),
            ("Theatre & Film", "THF"),
            ("Music & Sound", "MUS"),
            ("Graphic Design", "GRD"),
        ],
        "venues": [
            ("Studio Gallery 1", 65),
            ("Black Box Theatre", 90),
            ("Acoustics Recital Hall", 110),
            ("Digital Design Lab", 50),
        ],
        "entries": [
            ("FAA 101", "Life Drawing & Composition", "FAA", "100", "Studio Gallery 1", "Monday", "08:00", "10:00"),
            ("THF 201", "Directing & Stagecraft Workshop", "THF", "200", "Black Box Theatre", "Monday", "10:30", "12:30"),
            ("GRD 202", "Typography & Visual Hierarchy", "GRD", "200", "Digital Design Lab", "Tuesday", "09:00", "11:00"),
            ("MUS 301", "Harmony, Acoustics & Arranging", "MUS", "300", "Acoustics Recital Hall", "Tuesday", "11:30", "13:30"),
            ("FAA 303", "Sculpture & Ceramic Techniques", "FAA", "300", "Studio Gallery 1", "Wednesday", "08:30", "10:30"),
            ("THF 304", "Cinematography & Film Editing", "THF", "300", "Black Box Theatre", "Wednesday", "11:00", "13:00"),
            ("GRD 401", "Brand Systems & UI Portfolio", "GRD", "400", "Digital Design Lab", "Thursday", "09:00", "11:00"),
            ("MUS 204", "Digital Audio Production", "MUS", "200", "Acoustics Recital Hall", "Thursday", "12:00", "14:00"),
            ("GRD 102", "Color Theory & Digital Illustration", "GRD", "100", "Digital Design Lab", "Friday", "08:30", "10:30"),
            ("FAA 402", "Contemporary Art Criticism", "FAA", "400", "Studio Gallery 1", "Friday", "11:00", "13:00"),
        ],
    },
    {
        "num": 12,
        "folder": "person12_timetable",
        "proj_name": "vanguard_system",
        "brand": "Vanguard Computing & AI",
        "tagline": "School of AI, Data & Robotics",
        "admin_header": "Vanguard Computing & AI Admin",
        "admin_title": "Vanguard Admin",
        "admin_user": "admin12",
        "admin_pass": "password123",
        "accent": "#059669",       # Emerald accent on crisp dark slate monochrome frame
        "accent_soft": "#ecfdf5",
        "bg": "#f8fafc",
        "layout": "mono_dev",      # Crisp monochrome/monospace developer schedule style
        "departments": [
            ("Data Science", "DSC"),
            ("Artificial Intelligence", "AIT"),
            ("Robotics & Embedded", "ROB"),
            ("Cloud Systems", "CLD"),
        ],
        "venues": [
            ("Turing Compute Lab", 70),
            ("Robotics Bay 2", 45),
            ("AI Seminar Theatre", 130),
            ("Systems Room 404", 60),
        ],
        "entries": [
            ("DSC 101", "Python for Data Analysis", "DSC", "100", "Turing Compute Lab", "Monday", "08:00", "10:00"),
            ("AIT 201", "Search Algorithms & Knowledge Systems", "AIT", "200", "AI Seminar Theatre", "Monday", "10:30", "12:30"),
            ("ROB 202", "Microcontrollers & Sensor Interfacing", "ROB", "200", "Robotics Bay 2", "Tuesday", "09:00", "11:00"),
            ("CLD 301", "Distributed Systems & Containers", "CLD", "300", "Systems Room 404", "Tuesday", "11:30", "13:30"),
            ("DSC 303", "Statistical Learning & Visualization", "DSC", "300", "Turing Compute Lab", "Wednesday", "08:30", "10:30"),
            ("AIT 304", "Deep Learning & Neural Networks", "AIT", "300", "AI Seminar Theatre", "Wednesday", "11:00", "13:00"),
            ("ROB 401", "Autonomous Navigation & Kinematics", "ROB", "400", "Robotics Bay 2", "Thursday", "09:00", "11:00"),
            ("CLD 204", "Linux Administration & Networking", "CLD", "200", "Systems Room 404", "Thursday", "12:00", "14:00"),
            ("CLD 402", "Site Reliability & Cloud Security", "CLD", "400", "Systems Room 404", "Friday", "08:30", "10:30"),
            ("AIT 402", "Natural Language Processing", "AIT", "400", "AI Seminar Theatre", "Friday", "11:00", "13:00"),
        ],
    },
    {
        "num": 13,
        "folder": "person13_timetable",
        "proj_name": "veridian_system",
        "brand": "Veridian Public Health",
        "tagline": "School of Public Health & Nutrition",
        "admin_header": "Veridian Public Health Admin",
        "admin_title": "Veridian Admin",
        "admin_user": "admin13",
        "admin_pass": "password123",
        "accent": "#047857",       # Sage / Pine Green
        "accent_soft": "#d1fae5",
        "bg": "#fafaf7",
        "layout": "jump_rows",     # Weekday anchor jump pills (Mon..Fri) + clean two-line rows
        "departments": [
            ("Epidemiology", "EPI"),
            ("Environmental Health", "ENV"),
            ("Nutrition & Dietetics", "NUT"),
            ("Health Policy", "HPL"),
        ],
        "venues": [
            ("Public Health Hall A", 120),
            ("Nutrition Demo Lab", 55),
            ("Biostatistics Room", 65),
            ("Community Health Theatre", 150),
        ],
        "entries": [
            ("EPI 101", "Introduction to Epidemiology", "EPI", "100", "Public Health Hall A", "Monday", "08:00", "10:00"),
            ("NUT 201", "Human Nutrition & Metabolism", "NUT", "200", "Nutrition Demo Lab", "Monday", "10:30", "12:30"),
            ("ENV 202", "Water Sanitation & Environmental Hygiene", "ENV", "200", "Community Health Theatre", "Tuesday", "09:00", "11:00"),
            ("HPL 301", "Healthcare Economics & Systems", "HPL", "300", "Biostatistics Room", "Tuesday", "11:30", "13:30"),
            ("EPI 302", "Biostatistics & Disease Surveillance", "EPI", "300", "Biostatistics Room", "Wednesday", "08:30", "10:30"),
            ("NUT 304", "Clinical Dietetics & Meal Planning", "NUT", "300", "Nutrition Demo Lab", "Wednesday", "11:00", "13:00"),
            ("ENV 401", "Occupational Safety & Toxicology", "ENV", "400", "Public Health Hall A", "Thursday", "09:00", "11:00"),
            ("HPL 204", "Global Health Governance", "HPL", "200", "Community Health Theatre", "Thursday", "12:00", "14:00"),
            ("NUT 102", "Food Science & Safety", "NUT", "100", "Nutrition Demo Lab", "Friday", "08:30", "10:30"),
            ("EPI 402", "Outbreak Investigation Methods", "EPI", "400", "Public Health Hall A", "Friday", "11:00", "13:00"),
        ],
    },
]


def render_base_html(cfg):
    accent = cfg["accent"]
    accent_soft = cfg["accent_soft"]
    bg = cfg["bg"]
    brand = cfg["brand"]
    tagline = cfg["tagline"]
    layout = cfg["layout"]

    header_bg = "#0f172a" if layout == "mono_dev" else ("#1e3a5f" if layout == "striped_ledger" else "#ffffff")
    header_text = "#ffffff" if layout in ("mono_dev", "striped_ledger") else "#111827"
    header_muted = "#94a3b8" if layout in ("mono_dev", "striped_ledger") else "#6b7280"
    container_max = "1240px" if layout == "kanban_board" else ("780px" if layout == "magazine" else "1040px")
    code_font = '"SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace' if layout == "mono_dev" else "inherit"

    return f'''<!DOCTYPE html>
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
            --border: #e2e8f0;
            --danger: #dc2626;
            --danger-soft: #fef2f2;
            --ok: #15803d;
            --ok-soft: #f0fdf4;
        }}
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        html {{ scroll-behavior: smooth; }}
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

        header {{
            background: {header_bg};
            color: {header_text};
            border-bottom: 2px solid var(--accent);
            padding: 14px 16px;
        }}
        .header-inner {{
            max-width: {container_max};
            margin: 0 auto;
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
        }}
        .brand {{
            font-size: 1.12rem;
            font-weight: 800;
            color: {header_text};
        }}
        .brand small {{
            display: block;
            font-size: 0.76rem;
            font-weight: 500;
            color: {header_muted};
        }}
        nav {{
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 8px;
            font-size: 0.88rem;
        }}
        nav a {{
            color: {header_text};
            padding: 6px 10px;
            border-radius: 6px;
        }}
        nav a:hover {{ opacity: 0.85; text-decoration: none; }}

        main {{
            width: 100%;
            max-width: {container_max};
            margin: 22px auto;
            padding: 0 16px;
            flex: 1;
        }}

        /* Buttons */
        .btn {{
            display: inline-block;
            padding: 8px 14px;
            border-radius: 6px;
            font-size: 0.88rem;
            font-weight: 600;
            border: 1px solid transparent;
            cursor: pointer;
            text-align: center;
        }}
        .btn:hover {{ text-decoration: none; opacity: 0.92; }}
        .btn-primary {{ background: var(--accent); color: #ffffff !important; }}
        .btn-outline {{ background: #ffffff; color: var(--text) !important; border-color: var(--border); }}
        .btn-danger {{ background: var(--danger); color: #ffffff !important; }}
        .btn-sm {{ padding: 4px 9px; font-size: 0.8rem; }}

        .alert {{
            padding: 11px 14px;
            border-radius: 8px;
            margin-bottom: 16px;
            font-size: 0.9rem;
            border: 1px solid var(--border);
            background: var(--surface);
        }}
        .alert-success {{ background: var(--ok-soft); color: var(--ok); border-color: #bbf7d0; }}
        .alert-error, .alert-danger {{ background: var(--danger-soft); color: var(--danger); border-color: #fecaca; }}
        .alert-info {{ background: var(--accent-soft); color: var(--accent); }}

        .box {{
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 10px;
            padding: 16px 18px;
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
            font-size: 0.8rem;
            font-weight: 600;
            color: var(--muted);
        }}
        input, select {{
            width: 100%;
            padding: 8px 10px;
            border: 1px solid var(--border);
            border-radius: 6px;
            font-size: 0.9rem;
            background: #fff;
            color: var(--text);
        }}
        input:focus, select:focus {{
            outline: 2px solid var(--accent);
            border-color: var(--accent);
        }}

        .code {{ font-weight: 800; color: var(--accent); font-family: {code_font}; }}
        .time {{ font-weight: 600; font-family: {code_font}; white-space: nowrap; }}
        .muted {{ color: var(--muted); font-size: 0.84rem; }}
        .actions {{ display: flex; gap: 6px; flex-wrap: wrap; margin-top: 6px; }}

        /* --- LAYOUT 1: 5-COLUMN KANBAN BOARD (Person 7) --- */
        .kanban {{
            display: grid;
            grid-template-columns: repeat(5, minmax(0, 1fr));
            gap: 12px;
            align-items: start;
        }}
        .kanban-col {{
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 10px;
            overflow: hidden;
        }}
        .kanban-head {{
            background: var(--accent);
            color: #fff;
            padding: 10px 12px;
            font-weight: 700;
            font-size: 0.9rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}
        .kanban-body {{ padding: 10px; display: flex; flex-direction: column; gap: 10px; }}
        .kanban-item {{
            background: var(--bg);
            border: 1px solid var(--border);
            border-left: 3px solid var(--accent);
            border-radius: 7px;
            padding: 10px;
            font-size: 0.84rem;
        }}

        /* --- LAYOUT 2: ACCORDION DAYS (Person 8) --- */
        details.acc-day {{
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 10px;
            margin-bottom: 12px;
            overflow: hidden;
        }}
        details.acc-day summary {{
            list-style: none;
            cursor: pointer;
            padding: 13px 16px;
            background: var(--accent-soft);
            color: var(--accent);
            font-weight: 700;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}
        details.acc-day summary::-webkit-details-marker {{ display: none; }}
        .acc-row {{
            padding: 12px 16px;
            border-top: 1px solid var(--border);
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            gap: 10px;
            align-items: center;
        }}

        /* --- LAYOUT 3: CENTERED MAGAZINE (Person 9) --- */
        .mag-day {{ margin-bottom: 24px; }}
        .mag-heading {{
            font-size: 0.82rem;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            color: var(--accent);
            border-bottom: 2px solid var(--accent);
            padding-bottom: 5px;
            margin-bottom: 10px;
            display: flex;
            justify-content: space-between;
        }}
        .mag-card {{
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 10px;
            padding: 14px 16px;
            margin-bottom: 10px;
        }}
        .pill {{
            display: inline-block;
            background: var(--accent-soft);
            color: var(--accent);
            padding: 2px 9px;
            border-radius: 99px;
            font-size: 0.78rem;
            font-weight: 700;
        }}

        /* --- LAYOUT 4: ZEBRA STRIPED LEDGER (Person 10) --- */
        .ledger-card {{
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 8px;
            margin-bottom: 16px;
            overflow: hidden;
        }}
        .ledger-head {{
            background: var(--accent-soft);
            color: var(--accent);
            padding: 9px 14px;
            font-weight: 800;
            font-size: 0.9rem;
            border-bottom: 1px solid var(--border);
            display: flex;
            justify-content: space-between;
        }}
        table.ledger {{ width: 100%; border-collapse: collapse; }}
        table.ledger th, table.ledger td {{
            padding: 9px 12px;
            text-align: left;
            font-size: 0.87rem;
            border-bottom: 1px solid var(--border);
        }}
        table.ledger th {{ font-size: 0.75rem; text-transform: uppercase; color: var(--muted); background: #f8fafc; }}
        table.ledger tbody tr:nth-child(even) {{ background: #f8fafc; }}

        /* --- LAYOUT 5: TILE GRID CARDS (Person 11) --- */
        .day-section {{ margin-bottom: 22px; }}
        .day-section-head {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 10px;
        }}
        .day-section-head h2 {{ font-size: 1.05rem; color: var(--accent); }}
        .tile-grid {{
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 12px;
        }}
        .tile {{
            background: var(--surface);
            border: 1px solid var(--border);
            border-top: 4px solid var(--accent);
            border-radius: 9px;
            padding: 14px;
            display: flex;
            flex-direction: column;
            gap: 6px;
        }}

        /* --- LAYOUT 6: MONO DEV SHEET (Person 12) --- */
        .mono-sheet {{
            background: var(--surface);
            border: 1px solid #cbd5e1;
            border-radius: 6px;
            margin-bottom: 16px;
            overflow: hidden;
        }}
        .mono-day-bar {{
            background: #0f172a;
            color: #f8fafc;
            padding: 8px 14px;
            font-family: {code_font};
            font-size: 0.86rem;
            display: flex;
            justify-content: space-between;
        }}
        .mono-row {{
            display: grid;
            grid-template-columns: 160px 100px 1fr 190px auto;
            gap: 12px;
            padding: 11px 14px;
            border-bottom: 1px solid #e2e8f0;
            align-items: center;
            font-size: 0.88rem;
        }}
        .mono-row:last-child {{ border-bottom: none; }}

        /* --- LAYOUT 7: JUMP PILLS + TWO-LINE ROWS (Person 13) --- */
        .jump-bar {{
            display: flex;
            gap: 8px;
            overflow-x: auto;
            margin-bottom: 16px;
            padding-bottom: 4px;
        }}
        .jump-pill {{
            background: var(--surface);
            border: 1px solid var(--border);
            color: var(--text);
            padding: 6px 14px;
            border-radius: 99px;
            font-size: 0.85rem;
            font-weight: 600;
            white-space: nowrap;
        }}
        .jump-pill:hover {{ background: var(--accent); color: #fff; border-color: var(--accent); text-decoration: none; }}
        .two-line-card {{
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 10px;
            margin-bottom: 16px;
            overflow: hidden;
        }}
        .two-line-head {{
            padding: 10px 16px;
            background: var(--accent-soft);
            color: var(--accent);
            font-weight: 700;
            display: flex;
            justify-content: space-between;
        }}
        .two-line-row {{
            padding: 12px 16px;
            border-top: 1px solid var(--border);
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
            flex-wrap: wrap;
        }}

        /* Forms */
        .form-grid {{
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 14px;
        }}
        .form-field {{ display: flex; flex-direction: column; gap: 4px; }}
        .form-field label {{ font-size: 0.84rem; font-weight: 600; }}
        .field-error {{ color: var(--danger); font-size: 0.8rem; }}
        .form-actions {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-top: 18px;
            gap: 10px;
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

        /* Mobile Responsive Breakpoints */
        @media (max-width: 960px) {{
            .kanban {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
            .tile-grid {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
            .mono-row {{ grid-template-columns: 1fr; gap: 4px; }}
        }}
        @media (max-width: 680px) {{
            .kanban, .tile-grid, .form-grid {{ grid-template-columns: 1fr; }}
            .filter-bar {{ flex-direction: column; align-items: stretch; }}
            .filter-group {{ flex: 1 1 auto; }}
            .btn-mobile-full {{ width: 100%; }}

            /* Responsive ledger table -> stacked cards on phone */
            table.ledger, table.ledger thead, table.ledger tbody, table.ledger th, table.ledger td, table.ledger tr {{ display: block; }}
            table.ledger thead {{ display: none; }}
            table.ledger tr {{ padding: 10px 12px; border-bottom: 1px solid var(--border); }}
            table.ledger td {{
                border: none;
                padding: 3px 0;
                display: flex;
                justify-content: space-between;
                gap: 10px;
            }}
            table.ledger td::before {{
                content: attr(data-label);
                font-weight: 600;
                color: var(--muted);
                font-size: 0.78rem;
            }}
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

    <footer>
        {brand} &middot; Weekly Class Timetable Portal
    </footer>
</body>
</html>
'''


def render_schedule_block(layout):
    if layout == "kanban_board":
        return '''
<div class="kanban">
{% for day, day_entries in timetable_by_day.items %}
    <section class="kanban-col">
        <div class="kanban-head">
            <span>{{ day }}</span>
            <span style="opacity:0.85; font-size:0.78rem;">{{ day_entries|length }}</span>
        </div>
        <div class="kanban-body">
            {% if day_entries %}
                {% for entry in day_entries %}
                    <article class="kanban-item">
                        <div class="time" style="color:var(--accent);">{{ entry.start_time|time:"g:i A" }} - {{ entry.end_time|time:"g:i A" }}</div>
                        <div style="margin: 3px 0;"><span class="code">{{ entry.course_code }}</span> &middot; <strong>{{ entry.course_title }}</strong></div>
                        <div class="muted">{{ entry.venue.name }}</div>
                        <div class="muted">{{ entry.department.name }} ({{ entry.get_level_display }})</div>
                        {% if user.is_authenticated %}
                            <div class="actions">
                                <a href="{% url 'timetable:entry_edit' entry.pk %}" class="btn btn-outline btn-sm">Edit</a>
                                <a href="{% url 'timetable:entry_delete' entry.pk %}" class="btn btn-danger btn-sm">Delete</a>
                            </div>
                        {% endif %}
                    </article>
                {% endfor %}
            {% else %}
                <p class="muted">No classes.</p>
            {% endif %}
        </div>
    </section>
{% endfor %}
</div>
'''
    if layout == "accordion":
        return '''
{% for day, day_entries in timetable_by_day.items %}
    <details class="acc-day" open>
        <summary>
            <span>{{ day }}</span>
            <span class="muted">{{ day_entries|length }} class{{ day_entries|length|pluralize:"es" }} &#9662;</span>
        </summary>
        {% if day_entries %}
            {% for entry in day_entries %}
                <div class="acc-row">
                    <div>
                        <div><span class="code">{{ entry.course_code }}</span> &mdash; <strong>{{ entry.course_title }}</strong></div>
                        <div class="muted">{{ entry.start_time|time:"g:i A" }} - {{ entry.end_time|time:"g:i A" }} &middot; Venue: <strong>{{ entry.venue.name }}</strong> &middot; {{ entry.department.name }} ({{ entry.get_level_display }})</div>
                    </div>
                    {% if user.is_authenticated %}
                        <div class="actions" style="margin-top:0;">
                            <a href="{% url 'timetable:entry_edit' entry.pk %}" class="btn btn-outline btn-sm">Edit</a>
                            <a href="{% url 'timetable:entry_delete' entry.pk %}" class="btn btn-danger btn-sm">Delete</a>
                        </div>
                    {% endif %}
                </div>
            {% endfor %}
        {% else %}
            <div class="acc-row"><span class="muted">No classes scheduled for {{ day }}.</span></div>
        {% endif %}
    </details>
{% endfor %}
'''
    if layout == "magazine":
        return '''
{% for day, day_entries in timetable_by_day.items %}
    <section class="mag-day">
        <div class="mag-heading">
            <span>{{ day }}</span>
            <span>{{ day_entries|length }} class{{ day_entries|length|pluralize:"es" }}</span>
        </div>
        {% if day_entries %}
            {% for entry in day_entries %}
                <article class="mag-card">
                    <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px; margin-bottom:5px;">
                        <span class="code">{{ entry.course_code }}</span>
                        <span class="pill">{{ entry.start_time|time:"g:i A" }} - {{ entry.end_time|time:"g:i A" }}</span>
                    </div>
                    <div style="font-weight:700; margin-bottom:4px;">{{ entry.course_title }}</div>
                    <div class="muted">Venue: <strong>{{ entry.venue.name }}</strong> &middot; {{ entry.department.name }} &middot; {{ entry.get_level_display }}</div>
                    {% if user.is_authenticated %}
                        <div class="actions">
                            <a href="{% url 'timetable:entry_edit' entry.pk %}" class="btn btn-outline btn-sm">Edit</a>
                            <a href="{% url 'timetable:entry_delete' entry.pk %}" class="btn btn-danger btn-sm">Delete</a>
                        </div>
                    {% endif %}
                </article>
            {% endfor %}
        {% else %}
            <p class="muted">No classes scheduled for {{ day }}.</p>
        {% endif %}
    </section>
{% endfor %}
'''
    if layout == "striped_ledger":
        return '''
{% for day, day_entries in timetable_by_day.items %}
    <section class="ledger-card">
        <div class="ledger-head">
            <span>{{ day }}</span>
            <span class="muted">{{ day_entries|length }} class{{ day_entries|length|pluralize:"es" }}</span>
        </div>
        {% if day_entries %}
            <table class="ledger">
                <thead>
                    <tr>
                        <th>Time</th>
                        <th>Code</th>
                        <th>Course Title</th>
                        <th>Lecture Venue</th>
                        <th>Dept / Level</th>
                        {% if user.is_authenticated %}<th>Admin</th>{% endif %}
                    </tr>
                </thead>
                <tbody>
                    {% for entry in day_entries %}
                        <tr>
                            <td class="time" data-label="Time">{{ entry.start_time|time:"g:i A" }} - {{ entry.end_time|time:"g:i A" }}</td>
                            <td class="code" data-label="Code">{{ entry.course_code }}</td>
                            <td data-label="Course">{{ entry.course_title }}</td>
                            <td data-label="Venue">{{ entry.venue.name }}</td>
                            <td class="muted" data-label="Dept / Level">{{ entry.department.name }} ({{ entry.get_level_display }})</td>
                            {% if user.is_authenticated %}
                                <td data-label="Admin">
                                    <div class="actions" style="margin-top:0;">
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
            <div style="padding:12px 14px;" class="muted">No classes scheduled for {{ day }}.</div>
        {% endif %}
    </section>
{% endfor %}
'''
    if layout == "tile_grid":
        return '''
{% for day, day_entries in timetable_by_day.items %}
    <section class="day-section">
        <div class="day-section-head">
            <h2>{{ day }}</h2>
            <span class="muted">{{ day_entries|length }} class{{ day_entries|length|pluralize:"es" }}</span>
        </div>
        {% if day_entries %}
            <div class="tile-grid">
                {% for entry in day_entries %}
                    <article class="tile">
                        <div style="display:flex; justify-content:space-between; align-items:center; gap:6px;">
                            <span class="code">{{ entry.course_code }}</span>
                            <span class="muted time">{{ entry.start_time|time:"g:i A" }} - {{ entry.end_time|time:"g:i A" }}</span>
                        </div>
                        <strong style="font-size:0.94rem;">{{ entry.course_title }}</strong>
                        <div class="muted">Venue: <strong>{{ entry.venue.name }}</strong></div>
                        <div class="muted">{{ entry.department.name }} &middot; {{ entry.get_level_display }}</div>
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
{% endfor %}
'''
    if layout == "mono_dev":
        return '''
{% for day, day_entries in timetable_by_day.items %}
    <section class="mono-sheet">
        <div class="mono-day-bar">
            <span>// {{ day|upper }}</span>
            <span>{{ day_entries|length }} slot{{ day_entries|length|pluralize }}</span>
        </div>
        {% if day_entries %}
            {% for entry in day_entries %}
                <div class="mono-row">
                    <div class="time">{{ entry.start_time|time:"H:i" }} - {{ entry.end_time|time:"H:i" }}</div>
                    <div class="code">{{ entry.course_code }}</div>
                    <div>
                        <strong>{{ entry.course_title }}</strong>
                        <div class="muted">{{ entry.department.name }} &middot; {{ entry.get_level_display }}</div>
                    </div>
                    <div class="muted">Venue: <strong style="color:var(--text);">{{ entry.venue.name }}</strong></div>
                    {% if user.is_authenticated %}
                        <div class="actions" style="margin-top:0;">
                            <a href="{% url 'timetable:entry_edit' entry.pk %}" class="btn btn-outline btn-sm">Edit</a>
                            <a href="{% url 'timetable:entry_delete' entry.pk %}" class="btn btn-danger btn-sm">Delete</a>
                        </div>
                    {% endif %}
                </div>
            {% endfor %}
        {% else %}
            <div style="padding:12px 14px;" class="muted">No classes scheduled for {{ day }}.</div>
        {% endif %}
    </section>
{% endfor %}
'''
    # "jump_rows" (Person 13)
    return '''
<div class="jump-bar">
    {% for d in weekdays %}
        <a href="#day-{{ d }}" class="jump-pill">{{ d }}</a>
    {% endfor %}
</div>

{% for day, day_entries in timetable_by_day.items %}
    <section class="two-line-card" id="day-{{ day }}">
        <div class="two-line-head">
            <span>{{ day }}</span>
            <span class="muted">{{ day_entries|length }} class{{ day_entries|length|pluralize:"es" }}</span>
        </div>
        {% if day_entries %}
            {% for entry in day_entries %}
                <div class="two-line-row">
                    <div>
                        <div><span class="code">{{ entry.course_code }}</span> &middot; <strong>{{ entry.course_title }}</strong></div>
                        <div class="muted">{{ entry.department.name }} ({{ entry.get_level_display }})</div>
                    </div>
                    <div style="text-align:right;">
                        <div class="time">{{ entry.start_time|time:"g:i A" }} - {{ entry.end_time|time:"g:i A" }}</div>
                        <div class="muted">{{ entry.venue.name }}</div>
                        {% if user.is_authenticated %}
                            <div class="actions" style="justify-content:flex-end;">
                                <a href="{% url 'timetable:entry_edit' entry.pk %}" class="btn btn-outline btn-sm">Edit</a>
                                <a href="{% url 'timetable:entry_delete' entry.pk %}" class="btn btn-danger btn-sm">Delete</a>
                            </div>
                        {% endif %}
                    </div>
                </div>
            {% endfor %}
        {% else %}
            <div class="two-line-row"><span class="muted">No classes scheduled for {{ day }}.</span></div>
        {% endif %}
    </section>
{% endfor %}
'''


def create_one_project(cfg):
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
        f.write(f'''from datetime import time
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
        r1 = c.get(reverse('timetable:list'), {{'department': self.dept1.id, 'level': '200'}})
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

    with open(os.path.join(tpl_dir, "base.html"), "w", encoding="utf-8") as f:
        f.write(render_base_html(cfg))

    with open(os.path.join(tpl_dir, "timetable_list.html"), "w", encoding="utf-8") as f:
        f.write(f'''{{% extends "timetable/base.html" %}}

{{% block title %}}{cfg['brand']} - Weekly Class Timetable{{% endblock %}}

{{% block content %}}
<div style="margin-bottom: 16px;">
    <h1 style="font-size: 1.45rem; margin-bottom: 3px;">Weekly Class Timetable</h1>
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

{render_schedule_block(cfg["layout"])}

{{% if not user.is_authenticated %}}
    <p class="muted" style="margin-top: 16px; text-align: center;">
        Administrator? <a href="{{% url 'timetable:login' %}}">Sign in</a> (Username: <strong>{cfg['admin_user']}</strong>, Password: <strong>{cfg['admin_pass']}</strong>) to add, edit, or delete classes.
    </p>
{{% endif %}}
{{% endblock %}}
''')

    with open(os.path.join(tpl_dir, "timetable_form.html"), "w", encoding="utf-8") as f:
        f.write(f'''{{% extends "timetable/base.html" %}}
{{% block title %}}{{{{ title }}}} - {cfg['brand']}{{% endblock %}}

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
{{% endblock %}}
''')

    with open(os.path.join(tpl_dir, "timetable_confirm_delete.html"), "w", encoding="utf-8") as f:
        f.write(f'''{{% extends "timetable/base.html" %}}
{{% block title %}}Delete Entry - {cfg['brand']}{{% endblock %}}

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
{{% endblock %}}
''')

    with open(os.path.join(tpl_dir, "login.html"), "w", encoding="utf-8") as f:
        f.write(f'''{{% extends "timetable/base.html" %}}
{{% block title %}}Admin Login - {cfg['brand']}{{% endblock %}}

{{% block content %}}
<div class="box" style="max-width: 420px; margin: 20px auto;">
    <h2 style="font-size: 1.25rem; margin-bottom: 6px;">Admin Login</h2>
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
''')

    # README.md
    with open(os.path.join(target_dir, "README.md"), "w", encoding="utf-8") as f:
        f.write(f'''# {cfg['brand']} — Class Timetable Portal

{cfg['tagline']} — A clean, simple, mobile-responsive Django timetable web application.

## Live Vercel URL
- Public Timetable: https://person{cfg['num']}timetable.vercel.app
- Django Admin: https://person{cfg['num']}timetable.vercel.app/admin/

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
    for p in SEVEN_PROJECTS:
        create_one_project(p)
    print("\nALL 7 NEW PROJECTS CREATED!")
