from datetime import time
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from timetable.models import Department, Venue, TimetableEntry

class Command(BaseCommand):
    help = "Seed Nova Medical Timetable sample data"

    def handle(self, *args, **kwargs):
        if not User.objects.filter(username="admin4").exists():
            User.objects.create_superuser("admin4", "admin4@nova.edu", "password123")
            self.stdout.write(self.style.SUCCESS("Created admin user: admin4 / password123"))

        depts_data = [
            ("Medicine & Surgery", "MED"),
            ("Pharmacy & Pharmacology", "PHA"),
            ("Nursing Science", "NUR"),
            ("Medical Laboratory Science", "MLS"),
        ]
        dept_map = {}
        for name, code in depts_data:
            d, _ = Department.objects.get_or_create(name=name, defaults={"code": code})
            dept_map[code] = d

        venues_data = [
            ("Anatomy Amphitheatre", 150),
            ("Clinical Skills Simulation Lab", 60),
            ("Pharmacology Lecture Theatre", 100),
            ("Pathology Seminar Suite", 45),
        ]
        venue_map = {}
        for name, cap in venues_data:
            v, _ = Venue.objects.get_or_create(name=name, defaults={"capacity": cap})
            venue_map[name] = v

        raw_entries = [
            # Monday
            ("MED 101", "Gross Anatomy & Embryology", "MED", "100", "Anatomy Amphitheatre", "Monday", time(8, 0), time(10, 0)),
            ("PHA 201", "Introduction to Pharmacokinetics", "PHA", "200", "Pharmacology Lecture Theatre", "Monday", time(10, 30), time(12, 30)),
            ("NUR 301", "Maternal and Child Health Nursing", "NUR", "300", "Clinical Skills Simulation Lab", "Monday", time(13, 0), time(15, 0)),
            # Tuesday
            ("MLS 202", "Clinical Chemistry & Enzymology", "MLS", "200", "Pathology Seminar Suite", "Tuesday", time(9, 0), time(11, 0)),
            ("MED 301", "Systemic Pathology & Pathophysiology", "MED", "300", "Anatomy Amphitheatre", "Tuesday", time(11, 30), time(13, 30)),
            # Wednesday
            ("PHA 303", "Toxicology & Drug Interaction", "PHA", "300", "Pharmacology Lecture Theatre", "Wednesday", time(8, 30), time(10, 30)),
            ("NUR 201", "Foundations of Clinical Nursing", "NUR", "200", "Clinical Skills Simulation Lab", "Wednesday", time(11, 0), time(13, 0)),
            ("MED 401", "Internal Medicine & Diagnostics", "MED", "400", "Anatomy Amphitheatre", "Wednesday", time(14, 0), time(16, 0)),
            # Thursday
            ("MLS 401", "Medical Microbiology & Parasitology", "MLS", "400", "Pathology Seminar Suite", "Thursday", time(9, 0), time(11, 0)),
            ("PHA 101", "Organic Chemistry for Pharmacists", "PHA", "100", "Pharmacology Lecture Theatre", "Thursday", time(12, 0), time(14, 0)),
            # Friday
            ("MED 205", "Medical Biochemistry & Genetics", "MED", "200", "Anatomy Amphitheatre", "Friday", time(8, 30), time(10, 30)),
            ("NUR 401", "Community Health & Epidemiology", "NUR", "400", "Clinical Skills Simulation Lab", "Friday", time(11, 0), time(13, 0)),
        ]

        count = 0
        for code, title, d_code, lvl, v_name, day, st, et in raw_entries:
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
        self.stdout.write(self.style.SUCCESS(f"Seeded {count} timetable entries for Nova Medical!"))
