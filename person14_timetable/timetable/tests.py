from datetime import time
from django.test import TestCase, Client
from django.core.exceptions import ValidationError
from django.urls import reverse
from .models import Department, Venue, TimetableEntry


class TimetableProjectTests(TestCase):
    def setUp(self):
        self.dept1 = Department.objects.create(name="Dept One", code="DP1")
        self.dept2 = Department.objects.create(name="Dept Two", code="DP2")
        self.venue = Venue.objects.create(name="Main Hall", capacity=100)
        self.entry = TimetableEntry.objects.create(
            course_code="DP1 201",
            course_title="Core Course",
            department=self.dept1,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(9, 0),
            end_time=time(11, 0),
        )

    def test_conflict_blocked(self):
        clash = TimetableEntry(
            course_code="DP2 201",
            course_title="Overlap Course",
            department=self.dept2,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(10, 0),
            end_time=time(12, 0),
        )
        with self.assertRaises(ValidationError):
            clash.clean()

    def test_adjacent_slot_allowed(self):
        nxt = TimetableEntry.objects.create(
            course_code="DP2 201",
            course_title="Back To Back",
            department=self.dept2,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(11, 0),
            end_time=time(13, 0),
        )
        self.assertIsNotNone(nxt.pk)

    def test_filter_and_views(self):
        c = Client()
        r1 = c.get(reverse('timetable:list'), {'department': self.dept1.id, 'level': '200'})
        self.assertEqual(r1.status_code, 200)
        self.assertContains(r1, "DP1 201")
        self.assertEqual(c.get(reverse('timetable:login')).status_code, 200)
