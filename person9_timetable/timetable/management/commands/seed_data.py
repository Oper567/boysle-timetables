from datetime import time
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from timetable.models import Department, Venue, TimetableEntry


class Command(BaseCommand):
    help = "Seed sample timetable data for Meridian Education"

    def handle(self, *args, **kwargs):
        u, p = "admin9", "password123"
        if not User.objects.filter(username=u).exists():
            User.objects.create_superuser(u, f"{u}@example.com", p)
            self.stdout.write(self.style.SUCCESS(f"Created {u} / {p}"))

        dept_map = {}
        for name, code in [('Educational Psychology', 'EPS'), ('Curriculum Studies', 'CUR'), ('Science Education', 'SED'), ('Guidance & Counseling', 'GCO')]:
            d, _ = Department.objects.get_or_create(name=name, defaults={"code": code})
            dept_map[code] = d

        venue_map = {}
        for name, cap in [('Pedagogical Hall 1', 110), ('Micro-Teaching Studio', 45), ('Education Auditorium', 180), ('Seminar Room B', 60)]:
            v, _ = Venue.objects.get_or_create(name=name, defaults={"capacity": cap})
            venue_map[name] = v

        count = 0
        for code, title, d_code, lvl, v_name, day, s_str, e_str in [('EPS 101', 'Foundations of Educational Psychology', 'EPS', '100', 'Pedagogical Hall 1', 'Monday', '08:00', '10:00'), ('CUR 201', 'Curriculum Design & Evaluation', 'CUR', '200', 'Education Auditorium', 'Monday', '10:30', '12:30'), ('SED 202', 'Methods of Teaching STEM', 'SED', '200', 'Micro-Teaching Studio', 'Tuesday', '09:00', '11:00'), ('GCO 301', 'Counseling Theories & Practice', 'GCO', '300', 'Seminar Room B', 'Tuesday', '11:00', '13:00'), ('EPS 303', 'Child & Adolescent Development', 'EPS', '300', 'Pedagogical Hall 1', 'Wednesday', '08:30', '10:30'), ('CUR 305', 'Instructional Technology & Media', 'CUR', '300', 'Micro-Teaching Studio', 'Wednesday', '11:00', '13:00'), ('SED 401', 'Assessment in Science Classrooms', 'SED', '400', 'Education Auditorium', 'Thursday', '09:00', '11:00'), ('GCO 204', 'Career Guidance & Assessment', 'GCO', '200', 'Seminar Room B', 'Thursday', '12:00', '14:00'), ('CUR 102', 'History & Philosophy of Education', 'CUR', '100', 'Education Auditorium', 'Friday', '08:30', '10:30'), ('EPS 402', 'Special Needs & Inclusive Education', 'EPS', '400', 'Pedagogical Hall 1', 'Friday', '11:00', '13:00')]:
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
        self.stdout.write(self.style.SUCCESS(f"Seeded {count} entries for Meridian Education!"))
