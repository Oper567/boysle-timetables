from datetime import time
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from timetable.models import Department, Venue, TimetableEntry


class Command(BaseCommand):
    help = "Seed sample timetable data for Nordic Industrial Polytechnic"

    def handle(self, *args, **kwargs):
        u, p = "admin16", "password123"
        if not User.objects.filter(username=u).exists():
            User.objects.create_superuser(u, f"{u}@example.com", p)
            self.stdout.write(self.style.SUCCESS(f"Created {u} / {p}"))

        dept_map = {}
        for name, code in [('Mechatronics', 'MEC'), ('Renewable Energy', 'REN'), ('Industrial Automation', 'IND'), ('Welding & Metallurgy', 'WLD')]:
            d, _ = Department.objects.get_or_create(name=name, defaults={"code": code})
            dept_map[code] = d

        venue_map = {}
        for name, cap in [('Mechatronics Bay 1', 70), ('Solar Innovation Hall', 110), ('CNC Workshop 2', 55), ('Polytechnic Auditorium', 180)]:
            v, _ = Venue.objects.get_or_create(name=name, defaults={"capacity": cap})
            venue_map[name] = v

        count = 0
        for code, title, d_code, lvl, v_name, day, s_str, e_str in [('MEC 101', 'Applied Mechanics & Robotics', 'MEC', '100', 'Mechatronics Bay 1', 'Monday', '08:00', '10:00'), ('REN 201', 'Solar Photovoltaic Engineering', 'REN', '200', 'Solar Innovation Hall', 'Monday', '10:30', '12:30'), ('IND 202', 'PLC Programming & Pneumatics', 'IND', '200', 'CNC Workshop 2', 'Tuesday', '09:00', '11:00'), ('WLD 301', 'Advanced Metallurgy & Testing', 'WLD', '300', 'Polytechnic Auditorium', 'Tuesday', '11:30', '13:30'), ('MEC 303', 'Embedded Control Systems', 'MEC', '300', 'Mechatronics Bay 1', 'Wednesday', '08:30', '10:30'), ('REN 304', 'Wind & Hydro Power Systems', 'REN', '300', 'Solar Innovation Hall', 'Wednesday', '11:00', '13:00'), ('IND 401', 'Factory Automation & SCADA', 'IND', '400', 'CNC Workshop 2', 'Thursday', '09:00', '11:00'), ('WLD 204', 'Non-Destructive Inspection', 'WLD', '200', 'Polytechnic Auditorium', 'Thursday', '12:00', '14:00'), ('MEC 205', 'Hydraulics & Electro-Mechanical Drives', 'MEC', '200', 'CNC Workshop 2', 'Friday', '08:30', '10:30'), ('REN 102', 'Energy Storage & Smart Grids', 'REN', '100', 'Solar Innovation Hall', 'Friday', '11:00', '13:00')]:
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
        self.stdout.write(self.style.SUCCESS(f"Seeded {count} entries for Nordic Industrial Polytechnic!"))
