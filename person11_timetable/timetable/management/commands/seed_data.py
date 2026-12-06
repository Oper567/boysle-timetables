from datetime import time
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from timetable.models import Department, Venue, TimetableEntry


class Command(BaseCommand):
    help = "Seed sample timetable data for Rosewood Creative Arts"

    def handle(self, *args, **kwargs):
        u, p = "admin11", "password123"
        if not User.objects.filter(username=u).exists():
            User.objects.create_superuser(u, f"{u}@example.com", p)
            self.stdout.write(self.style.SUCCESS(f"Created {u} / {p}"))

        dept_map = {}
        for name, code in [('Fine & Applied Arts', 'FAA'), ('Theatre & Film', 'THF'), ('Music & Sound', 'MUS'), ('Graphic Design', 'GRD')]:
            d, _ = Department.objects.get_or_create(name=name, defaults={"code": code})
            dept_map[code] = d

        venue_map = {}
        for name, cap in [('Studio Gallery 1', 65), ('Black Box Theatre', 90), ('Acoustics Recital Hall', 110), ('Digital Design Lab', 50)]:
            v, _ = Venue.objects.get_or_create(name=name, defaults={"capacity": cap})
            venue_map[name] = v

        count = 0
        for code, title, d_code, lvl, v_name, day, s_str, e_str in [('FAA 101', 'Life Drawing & Composition', 'FAA', '100', 'Studio Gallery 1', 'Monday', '08:00', '10:00'), ('THF 201', 'Directing & Stagecraft Workshop', 'THF', '200', 'Black Box Theatre', 'Monday', '10:30', '12:30'), ('GRD 202', 'Typography & Visual Hierarchy', 'GRD', '200', 'Digital Design Lab', 'Tuesday', '09:00', '11:00'), ('MUS 301', 'Harmony, Acoustics & Arranging', 'MUS', '300', 'Acoustics Recital Hall', 'Tuesday', '11:30', '13:30'), ('FAA 303', 'Sculpture & Ceramic Techniques', 'FAA', '300', 'Studio Gallery 1', 'Wednesday', '08:30', '10:30'), ('THF 304', 'Cinematography & Film Editing', 'THF', '300', 'Black Box Theatre', 'Wednesday', '11:00', '13:00'), ('GRD 401', 'Brand Systems & UI Portfolio', 'GRD', '400', 'Digital Design Lab', 'Thursday', '09:00', '11:00'), ('MUS 204', 'Digital Audio Production', 'MUS', '200', 'Acoustics Recital Hall', 'Thursday', '12:00', '14:00'), ('GRD 102', 'Color Theory & Digital Illustration', 'GRD', '100', 'Digital Design Lab', 'Friday', '08:30', '10:30'), ('FAA 402', 'Contemporary Art Criticism', 'FAA', '400', 'Studio Gallery 1', 'Friday', '11:00', '13:00')]:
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
        self.stdout.write(self.style.SUCCESS(f"Seeded {count} entries for Rosewood Creative Arts!"))
