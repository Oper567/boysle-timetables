from datetime import time
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from timetable.models import Department, Venue, TimetableEntry

class Command(BaseCommand):
    help = "Seed sample data"

    def handle(self, *args, **kwargs):
        # Admin user
        admin_u = "admin2"
        admin_p = "password123"
        if not User.objects.filter(username=admin_u).exists():
            User.objects.create_superuser(admin_u, f"{admin_u}@example.com", admin_p)
            self.stdout.write(self.style.SUCCESS(f"Created admin: {admin_u} / {admin_p}"))

        # Depts
        dept_map = {}
        depts_data = [('Mechanical Engineering', 'MEE'), ('Electrical & Electronics', 'EEE'), ('Civil Engineering', 'CVE'), ('Chemical Engineering', 'CHE')]
        for name, code in depts_data:
            d, _ = Department.objects.get_or_create(name=name, defaults={"code": code})
            dept_map[code] = d

        # Venues
        venue_map = {}
        venues_data = [('Engineering Hall 1', 150), ('Thermodynamics Lab', 50), ('Electrical Workshop 3', 75), ('Civil Design Studio', 60)]
        for name, cap in venues_data:
            v, _ = Venue.objects.get_or_create(name=name, defaults={"capacity": cap})
            venue_map[name] = v

        # Entries
        raw_entries = [('MEE 201', 'Engineering Thermodynamics I', 'MEE', '200', 'Thermodynamics Lab', 'Monday', '08:00', '10:00'), ('EEE 201', 'Basic Electrical Engineering', 'EEE', '200', 'Engineering Hall 1', 'Monday', '10:00', '12:00'), ('CVE 301', 'Structural Mechanics & Analysis', 'CVE', '300', 'Civil Design Studio', 'Tuesday', '09:00', '11:00'), ('CHE 202', 'Chemical Process Principles', 'CHE', '200', 'Engineering Hall 1', 'Tuesday', '11:00', '13:00'), ('EEE 305', 'Control Systems Engineering', 'EEE', '300', 'Electrical Workshop 3', 'Wednesday', '08:30', '10:30'), ('MEE 303', 'Fluid Mechanics & Turbomachinery', 'MEE', '300', 'Thermodynamics Lab', 'Wednesday', '11:00', '13:00'), ('CVE 401', 'Reinforced Concrete Design', 'CVE', '400', 'Civil Design Studio', 'Thursday', '09:00', '11:00'), ('CHE 301', 'Heat Transfer Operations', 'CHE', '300', 'Engineering Hall 1', 'Thursday', '13:00', '15:00'), ('MEE 101', 'Introduction to Mechanical Workshop', 'MEE', '100', 'Thermodynamics Lab', 'Friday', '08:00', '10:00'), ('EEE 401', 'Power System Analysis', 'EEE', '400', 'Electrical Workshop 3', 'Friday', '10:30', '12:30')]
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
