from datetime import time
from django.test import TestCase, Client
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Department, Venue, TimetableEntry


class CrestviewTimetableTests(TestCase):
    def setUp(self):
        self.dept = Department.objects.create(name="Law", code="LAW")
        self.dept2 = Department.objects.create(name="Philosophy", code="PHI")
        self.venue = Venue.objects.create(name="Moot Court Hall", capacity=100)
        self.entry = TimetableEntry.objects.create(
            course_code="LAW 201",
            course_title="Constitutional Law",
            department=self.dept,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(9, 0),
            end_time=time(11, 0),
        )

    def test_venue_conflict_blocked(self):
        clash = TimetableEntry(
            course_code="PHI 201",
            course_title="Logic & Critical Thinking",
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
            course_code="PHI 201",
            course_title="Logic & Critical Thinking",
            department=self.dept2,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(11, 0),
            end_time=time(13, 0),
        )
        self.assertIsNotNone(nxt.pk)

    def test_department_and_level_filter(self):
        c = Client()
        res = c.get(reverse('timetable:list'), {'department': self.dept.id, 'level': '200'})
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, "LAW 201")
