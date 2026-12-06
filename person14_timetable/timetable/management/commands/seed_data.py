from datetime import time
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from timetable.models import Department, Venue, TimetableEntry


class Command(BaseCommand):
    help = "Seed sample timetable data for Aurora Aviation & Aerospace"

    def handle(self, *args, **kwargs):
        u, p = "admin14", "password123"
        if not User.objects.filter(username=u).exists():
            User.objects.create_superuser(u, f"{u}@example.com", p)
            self.stdout.write(self.style.SUCCESS(f"Created {u} / {p}"))

        dept_map = {}
        for name, code in [('Aeronautical Engineering', 'AERO'), ('Avionics & Guidance', 'AVN'), ('Air Traffic Management', 'ATM'), ('Aircraft Maintenance', 'AMM')]:
            d, _ = Department.objects.get_or_create(name=name, defaults={"code": code})
            dept_map[code] = d

        venue_map = {}
        for name, cap in [('Hangar Lecture Bay 1', 120), ('Flight Sim Theatre', 45), ('Avionics Lab 302', 60), ('Propulsion Hall', 100)]:
            v, _ = Venue.objects.get_or_create(name=name, defaults={"capacity": cap})
            venue_map[name] = v

        count = 0
        for code, title, d_code, lvl, v_name, day, s_str, e_str in [('AERO 101', 'Principles of Aerodynamics', 'AERO', '100', 'Hangar Lecture Bay 1', 'Monday', '08:00', '10:00'), ('AVN 201', 'Aircraft Instrumentation & Sensors', 'AVN', '200', 'Avionics Lab 302', 'Monday', '10:30', '12:30'), ('ATM 202', 'Airspace Control & Radar Systems', 'ATM', '200', 'Flight Sim Theatre', 'Tuesday', '09:00', '11:00'), ('AMM 301', 'Turbine Engine Overhaul', 'AMM', '300', 'Propulsion Hall', 'Tuesday', '11:30', '13:30'), ('AERO 302', 'Flight Mechanics & Stability', 'AERO', '300', 'Hangar Lecture Bay 1', 'Wednesday', '08:30', '10:30'), ('AVN 304', 'Satellite Navigation & GPS', 'AVN', '300', 'Avionics Lab 302', 'Wednesday', '11:00', '13:00'), ('ATM 401', 'Aviation Meteorology & Dispatch', 'ATM', '400', 'Flight Sim Theatre', 'Thursday', '09:00', '11:00'), ('AMM 204', 'Airframe Structures & Composites', 'AMM', '200', 'Propulsion Hall', 'Thursday', '12:00', '14:00'), ('AERO 205', 'Gas Dynamics & Propulsion', 'AERO', '200', 'Propulsion Hall', 'Friday', '08:30', '10:30'), ('ATM 102', 'Introduction to Aviation Safety', 'ATM', '100', 'Hangar Lecture Bay 1', 'Friday', '11:00', '13:00')]:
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
        self.stdout.write(self.style.SUCCESS(f"Seeded {count} entries for Aurora Aviation & Aerospace!"))
