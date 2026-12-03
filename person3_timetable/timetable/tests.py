from datetime import time
from django.test import TestCase, Client
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Department, Venue, TimetableEntry

class TimetableTestCase(TestCase):
    def setUp(self):
        self.dept = Department.objects.create(name="Test Dept", code="TST")
        self.venue = Venue.objects.create(name="Test Hall", capacity=100)
        self.entry = TimetableEntry.objects.create(
            course_code="TST 101",
            course_title="Test Course",
            department=self.dept,
            level="100",
            venue=self.venue,
            day="Monday",
            start_time=time(9, 0),
            end_time=time(11, 0),
        )

    def test_conflict_rejected(self):
        duplicate = TimetableEntry(
            course_code="TST 102",
            course_title="Conflict Course",
            department=self.dept,
            level="100",
            venue=self.venue,
            day="Monday",
            start_time=time(10, 0),
            end_time=time(12, 0),
        )
        with self.assertRaises(ValidationError):
            duplicate.clean()

    def test_filter_department(self):
        c = Client()
        res = c.get(reverse('timetable:list'), {'department': self.dept.id})
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, "TST 101")
