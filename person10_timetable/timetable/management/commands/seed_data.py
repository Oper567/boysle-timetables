from datetime import time
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from timetable.models import Department, Venue, TimetableEntry


class Command(BaseCommand):
    help = "Seed sample timetable data for Pacific Maritime"

    def handle(self, *args, **kwargs):
        u, p = "admin10", "password123"
        if not User.objects.filter(username=u).exists():
            User.objects.create_superuser(u, f"{u}@example.com", p)
            self.stdout.write(self.style.SUCCESS(f"Created {u} / {p}"))

        dept_map = {}
        for name, code in [('Marine Engineering', 'MAR'), ('Nautical Science', 'NAU'), ('Port & Logistics', 'PLM'), ('Oceanography', 'OCN')]:
            d, _ = Department.objects.get_or_create(name=name, defaults={"code": code})
            dept_map[code] = d

        venue_map = {}
        for name, cap in [('Navigation Bridge Sim', 40), ('Maritime Hall 101', 120), ('Logistics Theatre', 100), ('Ocean Lab A', 55)]:
            v, _ = Venue.objects.get_or_create(name=name, defaults={"capacity": cap})
            venue_map[name] = v

        count = 0
        for code, title, d_code, lvl, v_name, day, s_str, e_str in [('MAR 101', 'Marine Propulsion Fundamentals', 'MAR', '100', 'Maritime Hall 101', 'Monday', '08:00', '10:00'), ('NAU 201', 'Celestial & Electronic Navigation', 'NAU', '200', 'Navigation Bridge Sim', 'Monday', '10:00', '12:00'), ('PLM 202', 'Container Terminal Operations', 'PLM', '200', 'Logistics Theatre', 'Tuesday', '09:00', '11:00'), ('OCN 301', 'Physical Oceanography & Currents', 'OCN', '300', 'Ocean Lab A', 'Tuesday', '11:30', '13:30'), ('MAR 304', 'Ship Stability & Naval Architecture', 'MAR', '300', 'Maritime Hall 101', 'Wednesday', '08:30', '10:30'), ('NAU 302', 'Maritime Law & International Safety', 'NAU', '300', 'Logistics Theatre', 'Wednesday', '11:00', '13:00'), ('PLM 401', 'Global Supply Chain & Freight', 'PLM', '400', 'Logistics Theatre', 'Thursday', '09:00', '11:00'), ('OCN 204', 'Marine Meteorology & Weather', 'OCN', '200', 'Ocean Lab A', 'Thursday', '12:00', '14:00'), ('NAU 102', 'Seamanship & Vessel Handling', 'NAU', '100', 'Navigation Bridge Sim', 'Friday', '08:30', '10:30'), ('MAR 402', 'Marine Electrical & Automation', 'MAR', '400', 'Maritime Hall 101', 'Friday', '11:00', '13:00')]:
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
        self.stdout.write(self.style.SUCCESS(f"Seeded {count} entries for Pacific Maritime!"))
