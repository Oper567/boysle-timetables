from datetime import time
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from timetable.models import Department, Venue, TimetableEntry


class Command(BaseCommand):
    help = "Seed sample timetable data for Greenfield Agriculture"

    def handle(self, *args, **kwargs):
        u, p = "admin8", "password123"
        if not User.objects.filter(username=u).exists():
            User.objects.create_superuser(u, f"{u}@example.com", p)
            self.stdout.write(self.style.SUCCESS(f"Created {u} / {p}"))

        dept_map = {}
        for name, code in [('Agronomy', 'AGR'), ('Soil Science', 'SOS'), ('Animal Science', 'ANS'), ('Agricultural Economics', 'AEC')]:
            d, _ = Department.objects.get_or_create(name=name, defaults={"code": code})
            dept_map[code] = d

        venue_map = {}
        for name, cap in [('Agronomy Pavilion', 100), ('Soil Lab 2', 50), ('Livestock Seminar Hall', 80), ('Agric Lecture Theatre', 150)]:
            v, _ = Venue.objects.get_or_create(name=name, defaults={"capacity": cap})
            venue_map[name] = v

        count = 0
        for code, title, d_code, lvl, v_name, day, s_str, e_str in [('AGR 101', 'Principles of Crop Production', 'AGR', '100', 'Agronomy Pavilion', 'Monday', '08:00', '10:00'), ('SOS 201', 'Soil Chemistry & Fertility', 'SOS', '200', 'Soil Lab 2', 'Monday', '10:00', '12:00'), ('ANS 202', 'Animal Nutrition & Physiology', 'ANS', '200', 'Livestock Seminar Hall', 'Tuesday', '09:00', '11:00'), ('AEC 301', 'Farm Management & Agribusiness', 'AEC', '300', 'Agric Lecture Theatre', 'Tuesday', '11:30', '13:30'), ('AGR 302', 'Irrigation & Sustainable Farming', 'AGR', '300', 'Agronomy Pavilion', 'Wednesday', '08:30', '10:30'), ('SOS 304', 'Soil Microbiology & Conservation', 'SOS', '300', 'Soil Lab 2', 'Wednesday', '11:00', '13:00'), ('ANS 401', 'Poultry & Dairy Production Systems', 'ANS', '400', 'Livestock Seminar Hall', 'Thursday', '09:00', '11:00'), ('AEC 204', 'Agricultural Marketing & Trade', 'AEC', '200', 'Agric Lecture Theatre', 'Thursday', '12:00', '14:00'), ('AGR 205', 'Plant Genetics & Breeding', 'AGR', '200', 'Agronomy Pavilion', 'Friday', '08:30', '10:30'), ('AEC 402', 'Rural Development Policy', 'AEC', '400', 'Agric Lecture Theatre', 'Friday', '11:00', '13:00')]:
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
        self.stdout.write(self.style.SUCCESS(f"Seeded {count} entries for Greenfield Agriculture!"))
