from datetime import time
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from timetable.models import Department, Venue, TimetableEntry

class Command(BaseCommand):
    help = "Seed sample data"

    def handle(self, *args, **kwargs):
        # Admin user
        admin_u = "admin1"
        admin_p = "password123"
        if not User.objects.filter(username=admin_u).exists():
            User.objects.create_superuser(admin_u, f"{admin_u}@example.com", admin_p)
            self.stdout.write(self.style.SUCCESS(f"Created admin: {admin_u} / {admin_p}"))

        # Depts
        dept_map = {}
        depts_data = [('Computer Science', 'CSC'), ('Software Engineering', 'SEN'), ('Cybersecurity', 'CYS'), ('Information Technology', 'IFT')]
        for name, code in depts_data:
            d, _ = Department.objects.get_or_create(name=name, defaults={"code": code})
            dept_map[code] = d

        # Venues
        venue_map = {}
        venues_data = [('Science Complex LT 1', 120), ('Software Engineering Lab', 60), ('Innovation Hub 204', 45), ('Main University Auditorium', 250)]
        for name, cap in venues_data:
            v, _ = Venue.objects.get_or_create(name=name, defaults={"capacity": cap})
            venue_map[name] = v

        # Entries
        raw_entries = [('CSC 101', 'Introduction to Computing', 'CSC', '100', 'Science Complex LT 1', 'Monday', '08:00', '10:00'), ('SEN 201', 'Software Requirements Analysis', 'SEN', '200', 'Software Engineering Lab', 'Monday', '10:30', '12:30'), ('CYS 301', 'Cryptography & Network Security', 'CYS', '300', 'Innovation Hub 204', 'Tuesday', '09:00', '11:00'), ('IFT 202', 'Web Systems & Technologies', 'IFT', '200', 'Software Engineering Lab', 'Tuesday', '11:30', '13:30'), ('CSC 205', 'Data Structures & Algorithms', 'CSC', '200', 'Science Complex LT 1', 'Wednesday', '08:00', '10:00'), ('SEN 304', 'Object-Oriented Design & Patterns', 'SEN', '300', 'Software Engineering Lab', 'Wednesday', '10:00', '12:00'), ('CYS 401', 'Ethical Hacking & Defense', 'CYS', '400', 'Innovation Hub 204', 'Thursday', '09:00', '11:00'), ('IFT 102', 'Hardware and Digital Logic', 'IFT', '100', 'Science Complex LT 1', 'Thursday', '12:00', '14:00'), ('CSC 301', 'Operating Systems Internals', 'CSC', '300', 'Software Engineering Lab', 'Friday', '08:30', '10:30'), ('SEN 402', 'Cloud Computing & DevOps', 'SEN', '400', 'Science Complex LT 1', 'Friday', '11:00', '13:00')]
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
