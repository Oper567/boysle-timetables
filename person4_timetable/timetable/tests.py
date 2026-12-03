from datetime import time
from django.test import TestCase, Client
from django.core.exceptions import ValidationError
from .models import Department, Venue, TimetableEntry

class NovaTimetableTest(TestCase):
    def setUp(self):
        self.dept = Department.objects.create(name="Medicine", code="MED")
        self.venue = Venue.objects.create(name="Anatomy Amphitheatre", capacity=120)
        self.entry = TimetableEntry.objects.create(
            course_code="MED 201",
            course_title="Human Anatomy I",
            department=self.dept,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(9, 0),
            end_time=time(11, 0),
        )

    def test_conflict_prevented(self):
        clash = TimetableEntry(
            course_code="PHA 201",
            course_title="General Pharmacology",
            department=self.dept,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(10, 0),
            end_time=time(12, 0),
        )
        with self.assertRaises(ValidationError):
            clash.clean()
