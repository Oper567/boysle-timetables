from datetime import time
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from timetable.models import Department, Venue, TimetableEntry


class Command(BaseCommand):
    help = "Seed sample timetable data for Sterling Natural Sciences"

    def handle(self, *args, **kwargs):
        u, p = "admin7", "password123"
        if not User.objects.filter(username=u).exists():
            User.objects.create_superuser(u, f"{u}@example.com", p)
            self.stdout.write(self.style.SUCCESS(f"Created {u} / {p}"))

        dept_map = {}
        for name, code in [('Physics', 'PHY'), ('Chemistry', 'CHM'), ('Mathematics', 'MTH'), ('Biology', 'BIO')]:
            d, _ = Department.objects.get_or_create(name=name, defaults={"code": code})
            dept_map[code] = d

        venue_map = {}
        for name, cap in [('Newton Physics Hall', 120), ('Faraday Chemistry Lab', 60), ('Euler Maths Theatre', 140), ('Darwin Bio Lab', 75)]:
            v, _ = Venue.objects.get_or_create(name=name, defaults={"capacity": cap})
            venue_map[name] = v

        count = 0
        for code, title, d_code, lvl, v_name, day, s_str, e_str in [('PHY 101', 'General Mechanics & Properties of Matter', 'PHY', '100', 'Newton Physics Hall', 'Monday', '08:00', '10:00'), ('MTH 201', 'Linear Algebra & Differential Equations', 'MTH', '200', 'Euler Maths Theatre', 'Monday', '10:30', '12:30'), ('CHM 202', 'Organic Chemistry & Reaction Mechanisms', 'CHM', '200', 'Faraday Chemistry Lab', 'Tuesday', '09:00', '11:00'), ('BIO 102', 'Cell Biology & Genetics', 'BIO', '100', 'Darwin Bio Lab', 'Tuesday', '11:30', '13:30'), ('PHY 301', 'Quantum Mechanics I', 'PHY', '300', 'Newton Physics Hall', 'Wednesday', '08:30', '10:30'), ('MTH 304', 'Real Analysis & Topology', 'MTH', '300', 'Euler Maths Theatre', 'Wednesday', '11:00', '13:00'), ('CHM 305', 'Analytical Spectroscopy', 'CHM', '300', 'Faraday Chemistry Lab', 'Thursday', '09:00', '11:00'), ('BIO 401', 'Molecular Biotechnology', 'BIO', '400', 'Darwin Bio Lab', 'Thursday', '12:00', '14:00'), ('MTH 101', 'Elementary Calculus & Vectors', 'MTH', '100', 'Euler Maths Theatre', 'Friday', '08:30', '10:30'), ('PHY 402', 'Solid State Physics', 'PHY', '400', 'Newton Physics Hall', 'Friday', '11:00', '13:00')]:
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
        self.stdout.write(self.style.SUCCESS(f"Seeded {count} entries for Sterling Natural Sciences!"))
