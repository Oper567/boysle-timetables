from datetime import time
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from timetable.models import Department, Venue, TimetableEntry


class Command(BaseCommand):
    help = "Seed sample timetable data for Veridian Public Health"

    def handle(self, *args, **kwargs):
        u, p = "admin13", "password123"
        if not User.objects.filter(username=u).exists():
            User.objects.create_superuser(u, f"{u}@example.com", p)
            self.stdout.write(self.style.SUCCESS(f"Created {u} / {p}"))

        dept_map = {}
        for name, code in [('Epidemiology', 'EPI'), ('Environmental Health', 'ENV'), ('Nutrition & Dietetics', 'NUT'), ('Health Policy', 'HPL')]:
            d, _ = Department.objects.get_or_create(name=name, defaults={"code": code})
            dept_map[code] = d

        venue_map = {}
        for name, cap in [('Public Health Hall A', 120), ('Nutrition Demo Lab', 55), ('Biostatistics Room', 65), ('Community Health Theatre', 150)]:
            v, _ = Venue.objects.get_or_create(name=name, defaults={"capacity": cap})
            venue_map[name] = v

        count = 0
        for code, title, d_code, lvl, v_name, day, s_str, e_str in [('EPI 101', 'Introduction to Epidemiology', 'EPI', '100', 'Public Health Hall A', 'Monday', '08:00', '10:00'), ('NUT 201', 'Human Nutrition & Metabolism', 'NUT', '200', 'Nutrition Demo Lab', 'Monday', '10:30', '12:30'), ('ENV 202', 'Water Sanitation & Environmental Hygiene', 'ENV', '200', 'Community Health Theatre', 'Tuesday', '09:00', '11:00'), ('HPL 301', 'Healthcare Economics & Systems', 'HPL', '300', 'Biostatistics Room', 'Tuesday', '11:30', '13:30'), ('EPI 302', 'Biostatistics & Disease Surveillance', 'EPI', '300', 'Biostatistics Room', 'Wednesday', '08:30', '10:30'), ('NUT 304', 'Clinical Dietetics & Meal Planning', 'NUT', '300', 'Nutrition Demo Lab', 'Wednesday', '11:00', '13:00'), ('ENV 401', 'Occupational Safety & Toxicology', 'ENV', '400', 'Public Health Hall A', 'Thursday', '09:00', '11:00'), ('HPL 204', 'Global Health Governance', 'HPL', '200', 'Community Health Theatre', 'Thursday', '12:00', '14:00'), ('NUT 102', 'Food Science & Safety', 'NUT', '100', 'Nutrition Demo Lab', 'Friday', '08:30', '10:30'), ('EPI 402', 'Outbreak Investigation Methods', 'EPI', '400', 'Public Health Hall A', 'Friday', '11:00', '13:00')]:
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
        self.stdout.write(self.style.SUCCESS(f"Seeded {count} entries for Veridian Public Health!"))
