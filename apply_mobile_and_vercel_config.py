import os
import shutil

BASE_DIR = r"c:\Users\HP\boysle"

PROJECTS = [
    {
        "folder": "person1_timetable",
        "proj_name": "beacon_system",
        "brand_name": "Beacon College Timetable",
        "primary_color": "#059669",
        "primary_dark": "#065f46",
        "accent_bg": "#ecfdf5",
        "admin_user": "admin1",
        "admin_pass": "password123",
    },
    {
        "folder": "person2_timetable",
        "proj_name": "apex_system",
        "brand_name": "Apex Engineering Institute",
        "primary_color": "#b91c1c",
        "primary_dark": "#7f1d1d",
        "accent_bg": "#fef2f2",
        "admin_user": "admin2",
        "admin_pass": "password123",
    },
    {
        "folder": "person3_timetable",
        "proj_name": "horizon_system",
        "brand_name": "Horizon Business & Social Sciences",
        "primary_color": "#4338ca",
        "primary_dark": "#312e81",
        "accent_bg": "#eef2ff",
        "admin_user": "admin3",
        "admin_pass": "password123",
    },
    {
        "folder": "",  # Root project (boysle)
        "proj_name": "timetable_system",
        "brand_name": "Boysle Timetable Portal",
        "primary_color": "#1a56db",
        "primary_dark": "#1e293b",
        "accent_bg": "#eff6ff",
        "admin_user": "admin",
        "admin_pass": "admin123",
    }
]

def update_project(p):
    p_dir = os.path.join(BASE_DIR, p["folder"]) if p["folder"] else BASE_DIR
    proj_name = p["proj_name"]
    app_dir = os.path.join(p_dir, "timetable")

    print(f"Updating mobile responsiveness and Vercel config for: {p['brand_name']} ({p_dir})...")

    # 1. requirements.txt
    req_path = os.path.join(p_dir, "requirements.txt")
    with open(req_path, "w", encoding="utf-8") as f:
        f.write("Django\nwhitenoise\n")

    # 2. vercel.json
    vercel_json = f'''{{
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
'''
    with open(os.path.join(p_dir, "vercel.json"), "w", encoding="utf-8") as f:
        f.write(vercel_json)

    # 3. wsgi.py
    wsgi_path = os.path.join(p_dir, proj_name, "wsgi.py")
    with open(wsgi_path, "w", encoding="utf-8") as f:
        f.write(f'''import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', '{proj_name}.settings')
application = get_wsgi_application()
app = application
''')

    # 4. settings.py
    settings_path = os.path.join(p_dir, proj_name, "settings.py")
    with open(settings_path, "w", encoding="utf-8") as f:
        f.write(f'''import os
import shutil
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'secret-key-for-{p["folder"] or "main"}-project'

DEBUG = True

ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'timetable',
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

    # 5. Mobile Responsive timetable_list.html
    tpl_path = os.path.join(app_dir, "templates", "timetable", "timetable_list.html")
    with open(tpl_path, "w", encoding="utf-8") as f:
        f.write(f'''{{% extends "timetable/base.html" %}}

{{% block title %}}{p['brand_name']} - Weekly Class Timetable{{% endblock %}}

{{% block content %}}
<div class="row mb-3 mb-md-4">
    <div class="col-12 d-flex flex-column flex-md-row justify-content-between align-items-start align-items-md-center gap-3">
        <div>
            <h2 class="fw-bold mb-1 fs-3 fs-md-2">
                <i class="bi bi-calendar3-week text-primary me-2"></i>Weekly Class Timetable
            </h2>
            <p class="text-muted small mb-0">Monday through Friday schedule for all courses and lecture venues.</p>
        </div>
        <div class="w-100 w-md-auto">
            <a href="{{% url 'timetable:entry_create' %}}" class="btn btn-primary shadow-sm w-100 w-md-auto py-2">
                <i class="bi bi-plus-lg me-1"></i> Add Timetable Entry
            </a>
        </div>
    </div>
</div>

<!-- Responsive Filter Section -->
<div class="card mb-4 shadow-sm border-0">
    <div class="card-body p-3 p-md-4">
        <form method="get" class="row g-2 g-md-3 align-items-end">
            <!-- Department Filter -->
            <div class="col-12 col-sm-6 col-lg-3">
                <label for="department" class="form-label fw-semibold small text-secondary mb-1">
                    <i class="bi bi-buildings me-1"></i> Department
                </label>
                <select name="department" id="department" class="form-select">
                    <option value="">All Departments</option>
                    {{% for dept in departments %}}
                        <option value="{{{{ dept.id }}}}" {{% if selected_department == dept.id|stringformat:"s" %}}selected{{% endif %}}>
                            {{{{ dept.name }}}}
                        </option>
                    {{% endfor %}}
                </select>
            </div>

            <!-- Level Filter -->
            <div class="col-12 col-sm-6 col-lg-3">
                <label for="level" class="form-label fw-semibold small text-secondary mb-1">
                    <i class="bi bi-mortarboard me-1"></i> Academic Level
                </label>
                <select name="level" id="level" class="form-select">
                    <option value="">All Levels</option>
                    {{% for code, label in levels %}}
                        <option value="{{{{ code }}}}" {{% if selected_level == code %}}selected{{% endif %}}>
                            {{{{ label }}}}
                        </option>
                    {{% endfor %}}
                </select>
            </div>

            <!-- Day Filter -->
            <div class="col-6 col-lg-2">
                <label for="day" class="form-label fw-semibold small text-secondary mb-1">
                    <i class="bi bi-calendar-day me-1"></i> Day
                </label>
                <select name="day" id="day" class="form-select">
                    <option value="">Mon - Fri (All)</option>
                    {{% for d in weekdays %}}
                        <option value="{{{{ d }}}}" {{% if selected_day == d %}}selected{{% endif %}}>{{{{ d }}}}</option>
                    {{% endfor %}}
                </select>
            </div>

            <!-- Search Filter -->
            <div class="col-6 col-lg-2">
                <label for="q" class="form-label fw-semibold small text-secondary mb-1">
                    <i class="bi bi-search me-1"></i> Search
                </label>
                <input type="text" name="q" id="q" value="{{{{ search_query }}}}" class="form-control" placeholder="Code, title, venue">
            </div>

            <!-- Action Buttons -->
            <div class="col-12 col-lg-2 d-flex gap-2 mt-3 mt-lg-0">
                <button type="submit" class="btn btn-primary flex-grow-1">
                    <i class="bi bi-funnel me-1"></i> Filter
                </button>
                {{% if has_filters %}}
                    <a href="{{% url 'timetable:list' %}}" class="btn btn-outline-secondary" title="Reset Filters">
                        <i class="bi bi-arrow-counterclockwise"></i>
                    </a>
                {{% endif %}}
            </div>
        </form>

        {{% if has_filters %}}
            <div class="mt-3 pt-2 border-top d-flex flex-wrap gap-2 align-items-center">
                <span class="small text-muted">Active Filters:</span>
                {{% if selected_department %}}
                    <span class="badge bg-light text-dark border">Department Filtered</span>
                {{% endif %}}
                {{% if selected_level %}}
                    <span class="badge bg-light text-dark border">{{{{ selected_level }}}} Level</span>
                {{% endif %}}
                {{% if selected_day %}}
                    <span class="badge bg-light text-dark border">{{{{ selected_day }}}}</span>
                {{% endif %}}
                {{% if search_query %}}
                    <span class="badge bg-light text-dark border">"{{{{ search_query }}}}"</span>
                {{% endif %}}
                <span class="badge bg-primary ms-auto">{{{{ total_count }}}} classes matched</span>
            </div>
        {{% endif %}}
    </div>
</div>

<!-- Weekly Schedule (Monday to Friday) -->
<div class="row g-3 g-md-4">
    {{% for day, day_entries in timetable_by_day.items %}}
        {{% if not selected_day or selected_day == day %}}
            <div class="col-12">
                <div class="card shadow-sm border-0">
                    <!-- Day Header -->
                    <div class="day-header d-flex justify-content-between align-items-center px-3 py-2 px-md-4 py-md-3">
                        <div class="d-flex align-items-center gap-2">
                            <i class="bi bi-calendar3"></i>
                            <h5 class="mb-0 fw-bold fs-6 fs-md-5">{{{{ day }}}}</h5>
                        </div>
                        <span class="badge bg-light text-dark">
                            {{{{ day_entries|length }}}} {{{{ day_entries|length|pluralize:"Class,Classes" }}}}
                        </span>
                    </div>

                    <div class="card-body p-0">
                        {{% if day_entries %}}
                            <!-- DESKTOP TABLE VIEW: Shown on Medium screens and up (Tablets/Laptops/Desktops) -->
                            <div class="table-responsive d-none d-md-block">
                                <table class="table table-hover align-middle mb-0">
                                    <thead class="table-light">
                                        <tr>
                                            <th style="width: 140px;">Time</th>
                                            <th style="width: 120px;">Course Code</th>
                                            <th>Course Title</th>
                                            <th>Department</th>
                                            <th style="width: 110px;">Level</th>
                                            <th>Lecture Venue</th>
                                            {{% if user.is_authenticated %}}
                                                <th style="width: 120px;" class="text-end">Actions</th>
                                            {{% endif %}}
                                        </tr>
                                    </thead>
                                    <tbody>
                                        {{% for entry in day_entries %}}
                                            <tr>
                                                <td>
                                                    <span class="badge badge-time px-2 py-1">
                                                        <i class="bi bi-clock me-1"></i>
                                                        {{{{ entry.start_time|time:"g:i A" }}}} - {{{{ entry.end_time|time:"g:i A" }}}}
                                                    </span>
                                                </td>
                                                <td><span class="badge badge-code px-2 py-1">{{{{ entry.course_code }}}}</span></td>
                                                <td class="fw-semibold text-dark">{{{{ entry.course_title }}}}</td>
                                                <td><span class="badge badge-dept px-2 py-1">{{{{ entry.department.name }}}}</span></td>
                                                <td><span class="badge badge-level px-2 py-1">{{{{ entry.get_level_display }}}}</span></td>
                                                <td>
                                                    <span class="badge badge-venue px-2 py-1">
                                                        <i class="bi bi-geo-alt-fill me-1"></i>{{{{ entry.venue.name }}}}
                                                    </span>
                                                </td>
                                                {{% if user.is_authenticated %}}
                                                    <td class="text-end">
                                                        <div class="btn-group btn-group-sm">
                                                            <a href="{{% url 'timetable:entry_edit' entry.pk %}}" class="btn btn-outline-primary" title="Edit">
                                                                <i class="bi bi-pencil-square"></i>
                                                            </a>
                                                            <a href="{{% url 'timetable:entry_delete' entry.pk %}}" class="btn btn-outline-danger" title="Delete">
                                                                <i class="bi bi-trash"></i>
                                                            </a>
                                                        </div>
                                                    </td>
                                                {{% endif %}}
                                            </tr>
                                        {{% endfor %}}
                                    </tbody>
                                </table>
                            </div>

                            <!-- MOBILE CARD VIEW: Shown on Mobile Devices (Screen width < 768px) -->
                            <div class="d-block d-md-none p-3">
                                <div class="row g-2">
                                    {{% for entry in day_entries %}}
                                        <div class="col-12">
                                            <div class="card border rounded-3 p-3 bg-white shadow-none">
                                                <!-- Top Row: Course Code & Time -->
                                                <div class="d-flex justify-content-between align-items-center mb-2">
                                                    <span class="badge badge-code fs-6 px-2 py-1">{{{{ entry.course_code }}}}</span>
                                                    <span class="badge badge-time px-2 py-1">
                                                        <i class="bi bi-clock me-1"></i>
                                                        {{{{ entry.start_time|time:"g:i A" }}}} - {{{{ entry.end_time|time:"g:i A" }}}}
                                                    </span>
                                                </div>

                                                <!-- Course Title -->
                                                <h6 class="fw-bold text-dark mb-2">{{{{ entry.course_title }}}}</h6>

                                                <!-- Pills: Department, Level, Venue -->
                                                <div class="d-flex flex-wrap gap-1 mb-2">
                                                    <span class="badge badge-venue">
                                                        <i class="bi bi-geo-alt-fill me-1"></i>{{{{ entry.venue.name }}}}
                                                    </span>
                                                    <span class="badge badge-dept">{{{{ entry.department.name }}}}</span>
                                                    <span class="badge badge-level">{{{{ entry.get_level_display }}}}</span>
                                                </div>

                                                <!-- Admin Action Buttons (Mobile) -->
                                                {{% if user.is_authenticated %}}
                                                    <div class="d-flex justify-content-end gap-2 pt-2 border-top mt-1">
                                                        <a href="{{% url 'timetable:entry_edit' entry.pk %}}" class="btn btn-sm btn-outline-primary px-3">
                                                            <i class="bi bi-pencil me-1"></i>Edit
                                                        </a>
                                                        <a href="{{% url 'timetable:entry_delete' entry.pk %}}" class="btn btn-sm btn-outline-danger px-3">
                                                            <i class="bi bi-trash me-1"></i>Delete
                                                        </a>
                                                    </div>
                                                {{% endif %}}
                                            </div>
                                        </div>
                                    {{% endfor %}}
                                </div>
                            </div>
                        {{% else %}}
                            <div class="p-4 text-center text-muted">
                                <i class="bi bi-cup-hot display-6 d-block mb-2 text-secondary"></i>
                                <p class="mb-0 small">No classes scheduled for {{{{ day }}}}.</p>
                            </div>
                        {{% endif %}}
                    </div>
                </div>
            </div>
        {{% endif %}}
    {{% endfor %}}
</div>

{{% if not user.is_authenticated %}}
    <div class="alert alert-info mt-4 d-flex align-items-center gap-3">
        <i class="bi bi-info-circle-fill fs-4 text-info"></i>
        <div class="small">
            <strong>Administrator Access:</strong>
            <a href="{{% url 'timetable:login' %}}" class="alert-link">Sign in here</a> (Username: <code>{p['admin_user']}</code> | Password: <code>{p['admin_pass']}</code>) to add, edit, or delete timetable entries.
        </div>
    </div>
{{% endif %}}
{{% endblock %}}
''')

    print(f"Done updating {p['brand_name']}.")

if __name__ == "__main__":
    for p in PROJECTS:
        update_project(p)
