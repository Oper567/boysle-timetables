from datetime import time
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from timetable.models import Department, Venue, TimetableEntry


class Command(BaseCommand):
    help = "Seed sample timetable data for Vanguard Computing & AI"

    def handle(self, *args, **kwargs):
        u, p = "admin12", "password123"
        if not User.objects.filter(username=u).exists():
            User.objects.create_superuser(u, f"{u}@example.com", p)
            self.stdout.write(self.style.SUCCESS(f"Created {u} / {p}"))

        dept_map = {}
        for name, code in [('Data Science', 'DSC'), ('Artificial Intelligence', 'AIT'), ('Robotics & Embedded', 'ROB'), ('Cloud Systems', 'CLD')]:
            d, _ = Department.objects.get_or_create(name=name, defaults={"code": code})
            dept_map[code] = d

        venue_map = {}
        for name, cap in [('Turing Compute Lab', 70), ('Robotics Bay 2', 45), ('AI Seminar Theatre', 130), ('Systems Room 404', 60)]:
            v, _ = Venue.objects.get_or_create(name=name, defaults={"capacity": cap})
            venue_map[name] = v

        count = 0
        for code, title, d_code, lvl, v_name, day, s_str, e_str in [('DSC 101', 'Python for Data Analysis', 'DSC', '100', 'Turing Compute Lab', 'Monday', '08:00', '10:00'), ('AIT 201', 'Search Algorithms & Knowledge Systems', 'AIT', '200', 'AI Seminar Theatre', 'Monday', '10:30', '12:30'), ('ROB 202', 'Microcontrollers & Sensor Interfacing', 'ROB', '200', 'Robotics Bay 2', 'Tuesday', '09:00', '11:00'), ('CLD 301', 'Distributed Systems & Containers', 'CLD', '300', 'Systems Room 404', 'Tuesday', '11:30', '13:30'), ('DSC 303', 'Statistical Learning & Visualization', 'DSC', '300', 'Turing Compute Lab', 'Wednesday', '08:30', '10:30'), ('AIT 304', 'Deep Learning & Neural Networks', 'AIT', '300', 'AI Seminar Theatre', 'Wednesday', '11:00', '13:00'), ('ROB 401', 'Autonomous Navigation & Kinematics', 'ROB', '400', 'Robotics Bay 2', 'Thursday', '09:00', '11:00'), ('CLD 204', 'Linux Administration & Networking', 'CLD', '200', 'Systems Room 404', 'Thursday', '12:00', '14:00'), ('CLD 402', 'Site Reliability & Cloud Security', 'CLD', '400', 'Systems Room 404', 'Friday', '08:30', '10:30'), ('AIT 402', 'Natural Language Processing', 'AIT', '400', 'AI Seminar Theatre', 'Friday', '11:00', '13:00')]:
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
        self.stdout.write(self.style.SUCCESS(f"Seeded {count} entries for Vanguard Computing & AI!"))
