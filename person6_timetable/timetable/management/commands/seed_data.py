from datetime import time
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
