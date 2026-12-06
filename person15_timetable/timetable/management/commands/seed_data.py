from datetime import time
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from timetable.models import Department, Venue, TimetableEntry


class Command(BaseCommand):
    help = "Seed sample timetable data for Coral & Cobalt Media College"

    def handle(self, *args, **kwargs):
        u, p = "admin15", "password123"
        if not User.objects.filter(username=u).exists():
            User.objects.create_superuser(u, f"{u}@example.com", p)
            self.stdout.write(self.style.SUCCESS(f"Created {u} / {p}"))

        dept_map = {}
        for name, code in [('Digital Journalism', 'DJR'), ('Film & Broadcasting', 'FLM'), ('Public Relations', 'PRL'), ('Media Graphics', 'MGR')]:
            d, _ = Department.objects.get_or_create(name=name, defaults={"code": code})
            dept_map[code] = d

        venue_map = {}
        for name, cap in [('Broadcast Studio A', 60), ('Newsroom Lab', 50), ('Cinema Screening Hall', 150), ('Editorial Suite 4', 45)]:
            v, _ = Venue.objects.get_or_create(name=name, defaults={"capacity": cap})
            venue_map[name] = v

        count = 0
        for code, title, d_code, lvl, v_name, day, s_str, e_str in [('DJR 101', 'News Writing & Reporting', 'DJR', '100', 'Newsroom Lab', 'Monday', '08:00', '10:00'), ('FLM 201', 'Television Production Workshop', 'FLM', '200', 'Broadcast Studio A', 'Monday', '10:30', '12:30'), ('PRL 202', 'Strategic Media & Crisis PR', 'PRL', '200', 'Editorial Suite 4', 'Tuesday', '09:00', '11:00'), ('MGR 301', 'Motion Graphics & Post-Production', 'MGR', '300', 'Newsroom Lab', 'Tuesday', '11:30', '13:30'), ('FLM 303', 'Documentary Filmmaking', 'FLM', '300', 'Cinema Screening Hall', 'Wednesday', '08:30', '10:30'), ('DJR 304', 'Investigative & Data Journalism', 'DJR', '300', 'Editorial Suite 4', 'Wednesday', '11:00', '13:00'), ('PRL 401', 'Corporate Communication Campaigns', 'PRL', '400', 'Cinema Screening Hall', 'Thursday', '09:00', '11:00'), ('MGR 204', 'Interactive UI & Editorial Layout', 'MGR', '200', 'Newsroom Lab', 'Thursday', '12:00', '14:00'), ('FLM 102', 'History of World Cinema', 'FLM', '100', 'Cinema Screening Hall', 'Friday', '08:30', '10:30'), ('DJR 402', 'Media Law & Press Ethics', 'DJR', '400', 'Broadcast Studio A', 'Friday', '11:00', '13:00')]:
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
        self.stdout.write(self.style.SUCCESS(f"Seeded {count} entries for Coral & Cobalt Media College!"))
