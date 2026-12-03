from datetime import time
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from timetable.models import Department, Venue, TimetableEntry

class Command(BaseCommand):
    help = "Seed sample data"

    def handle(self, *args, **kwargs):
        # Admin user
        admin_u = "admin3"
        admin_p = "password123"
        if not User.objects.filter(username=admin_u).exists():
            User.objects.create_superuser(admin_u, f"{admin_u}@example.com", admin_p)
            self.stdout.write(self.style.SUCCESS(f"Created admin: {admin_u} / {admin_p}"))

        # Depts
        dept_map = {}
        depts_data = [('Accounting & Finance', 'ACC'), ('Business Administration', 'BUS'), ('Economics', 'ECO'), ('Mass Communication', 'MAC')]
        for name, code in depts_data:
            d, _ = Department.objects.get_or_create(name=name, defaults={"code": code})
            dept_map[code] = d

        # Venues
        venue_map = {}
        venues_data = [('Management Hall A', 120), ('Accounting Lab 2', 60), ('Media & Broadcast Studio', 40), ('Main Faculty Theatre', 200)]
        for name, cap in venues_data:
            v, _ = Venue.objects.get_or_create(name=name, defaults={"capacity": cap})
            venue_map[name] = v

        # Entries
        raw_entries = [('ACC 201', 'Financial Accounting Principles', 'ACC', '200', 'Accounting Lab 2', 'Monday', '08:00', '10:00'), ('BUS 101', 'Introduction to Business Management', 'BUS', '100', 'Management Hall A', 'Monday', '10:00', '12:00'), ('ECO 201', 'Microeconomic Theory', 'ECO', '200', 'Management Hall A', 'Tuesday', '09:00', '11:00'), ('MAC 301', 'Broadcast Journalism & Editing', 'MAC', '300', 'Media & Broadcast Studio', 'Tuesday', '11:30', '13:30'), ('BUS 301', 'Organizational Behavior', 'BUS', '300', 'Management Hall A', 'Wednesday', '08:30', '10:30'), ('ACC 305', 'Auditing and Assurance Services', 'ACC', '300', 'Accounting Lab 2', 'Wednesday', '11:00', '13:00'), ('ECO 401', 'Econometrics & Quantitative Analysis', 'ECO', '400', 'Main Faculty Theatre', 'Thursday', '09:00', '11:00'), ('MAC 202', 'Public Relations Principles', 'MAC', '200', 'Media & Broadcast Studio', 'Thursday', '12:00', '14:00'), ('BUS 402', 'Strategic Management', 'BUS', '400', 'Management Hall A', 'Friday', '08:30', '10:30'), ('ACC 101', 'Foundations of Accounting', 'ACC', '100', 'Main Faculty Theatre', 'Friday', '11:00', '13:00')]
        count = 0
        for code, title, d_code, lvl, v_name, day, s_str, e_str in raw_entries:
            sh, sm = map(int, s_str.split(':'))
            eh, em = map(int, e_str.split(':'))
            st = time(sh, sm)
            et = time(eh, em)
            if not TimetableEntry.objects.filter(course_code=code, day=day, start_time=st).exists():
                TimetableEntry.objects.create(
                    course_code=code,
                    course_title=title,
                    department=dept_map[d_code],
                    level=lvl,
                    venue=venue_map[v_name],
                    day=day,
                    start_time=st,
                    end_time=et
                )
                count += 1
        self.stdout.write(self.style.SUCCESS(f"Seeded {count} timetable entries!"))
