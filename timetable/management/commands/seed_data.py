from datetime import time
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from timetable.models import Department, Venue, TimetableEntry


class Command(BaseCommand):
    help = "Seeds initial sample data for departments, venues, timetable entries, and admin user"

    def handle(self, *args, **options):
        self.stdout.write("Seeding sample data...")

        # 1. Create default admin superuser if not exists
        if not User.objects.filter(username="admin").exists():
            User.objects.create_superuser("admin", "admin@example.com", "admin123")
            self.stdout.write(self.style.SUCCESS("Created admin user: 'admin' with password: 'admin123'"))
        else:
            self.stdout.write("Admin user already exists.")

        # 2. Create Departments
        depts_data = [
            ("Computer Science", "CSC"),
            ("Electrical & Electronics Engineering", "EEE"),
            ("Mechanical Engineering", "MEE"),
            ("Business Administration", "BUS"),
        ]
        dept_map = {}
        for name, code in depts_data:
            dept, _ = Department.objects.get_or_create(name=name, defaults={"code": code})
            dept_map[code] = dept

        # 3. Create Venues
        venues_data = [
            ("Lecture Theatre A", 120),
            ("Lecture Theatre B", 100),
            ("Computer Lab 1", 50),
            ("Engineering Hall 301", 80),
        ]
        venue_map = {}
        for name, cap in venues_data:
            venue, _ = Venue.objects.get_or_create(name=name, defaults={"capacity": cap})
            venue_map[name] = venue

        # 4. Create Sample Timetable Entries (Monday to Friday)
        sample_entries = [
            # Monday
            {
                "course_code": "CSC 201",
                "course_title": "Data Structures & Algorithms",
                "department": dept_map["CSC"],
                "level": "200",
                "venue": venue_map["Lecture Theatre A"],
                "day": "Monday",
                "start_time": time(8, 0),
                "end_time": time(10, 0),
            },
            {
                "course_code": "EEE 301",
                "course_title": "Circuit Analysis II",
                "department": dept_map["EEE"],
                "level": "300",
                "venue": venue_map["Lecture Theatre A"],
                "day": "Monday",
                "start_time": time(10, 0),
                "end_time": time(12, 0),
            },
            {
                "course_code": "BUS 101",
                "course_title": "Introduction to Management",
                "department": dept_map["BUS"],
                "level": "100",
                "venue": venue_map["Lecture Theatre B"],
                "day": "Monday",
                "start_time": time(9, 0),
                "end_time": time(11, 0),
            },
            # Tuesday
            {
                "course_code": "CSC 305",
                "course_title": "Database Systems & Design",
                "department": dept_map["CSC"],
                "level": "300",
                "venue": venue_map["Computer Lab 1"],
                "day": "Tuesday",
                "start_time": time(9, 0),
                "end_time": time(11, 0),
            },
            {
                "course_code": "MEE 202",
                "course_title": "Engineering Thermodynamics",
                "department": dept_map["MEE"],
                "level": "200",
                "venue": venue_map["Engineering Hall 301"],
                "day": "Tuesday",
                "start_time": time(11, 0),
                "end_time": time(13, 0),
            },
            # Wednesday
            {
                "course_code": "CSC 101",
                "course_title": "Introduction to Computer Science",
                "department": dept_map["CSC"],
                "level": "100",
                "venue": venue_map["Lecture Theatre A"],
                "day": "Wednesday",
                "start_time": time(8, 0),
                "end_time": time(10, 0),
            },
            {
                "course_code": "BUS 204",
                "course_title": "Principles of Marketing",
                "department": dept_map["BUS"],
                "level": "200",
                "venue": venue_map["Lecture Theatre B"],
                "day": "Wednesday",
                "start_time": time(10, 0),
                "end_time": time(12, 0),
            },
            {
                "course_code": "EEE 401",
                "course_title": "Control Systems Engineering",
                "department": dept_map["EEE"],
                "level": "400",
                "venue": venue_map["Engineering Hall 301"],
                "day": "Wednesday",
                "start_time": time(13, 0),
                "end_time": time(15, 0),
            },
            # Thursday
            {
                "course_code": "CSC 401",
                "course_title": "Artificial Intelligence & Expert Systems",
                "department": dept_map["CSC"],
                "level": "400",
                "venue": venue_map["Lecture Theatre A"],
                "day": "Thursday",
                "start_time": time(10, 0),
                "end_time": time(12, 0),
            },
            {
                "course_code": "MEE 303",
                "course_title": "Fluid Mechanics",
                "department": dept_map["MEE"],
                "level": "300",
                "venue": venue_map["Engineering Hall 301"],
                "day": "Thursday",
                "start_time": time(14, 0),
                "end_time": time(16, 0),
            },
            # Friday
            {
                "course_code": "CSC 202",
                "course_title": "Object-Oriented Programming (Java/Python)",
                "department": dept_map["CSC"],
                "level": "200",
                "venue": venue_map["Computer Lab 1"],
                "day": "Friday",
                "start_time": time(8, 30),
                "end_time": time(10, 30),
            },
            {
                "course_code": "BUS 301",
                "course_title": "Business Ethics and Corporate Governance",
                "department": dept_map["BUS"],
                "level": "300",
                "venue": venue_map["Lecture Theatre B"],
                "day": "Friday",
                "start_time": time(11, 0),
                "end_time": time(13, 0),
            },
        ]

        count = 0
        for entry_data in sample_entries:
            if not TimetableEntry.objects.filter(
                course_code=entry_data["course_code"],
                day=entry_data["day"],
                start_time=entry_data["start_time"]
            ).exists():
                TimetableEntry.objects.create(**entry_data)
                count += 1

        self.stdout.write(self.style.SUCCESS(f"Successfully seeded {count} timetable entries!"))
