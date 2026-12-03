from datetime import time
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
