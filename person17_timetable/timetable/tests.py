from datetime import time
from django.test import TestCase, Client
from django.core.exceptions import ValidationError
from django.contrib.auth import get_user_model
from django.urls import reverse
from .models import Department, Venue, TimetableEntry


class TimetableProjectTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_superuser("admin17", "admin17@example.com", "password123")
        self.dept1 = Department.objects.create(name="Petroleum Engineering", code="PET")
        self.dept2 = Department.objects.create(name="Energy Systems", code="ENG")
        self.venue = Venue.objects.create(name="Hall A", capacity=120)
        self.entry = TimetableEntry.objects.create(
            course_code="PET 201",
            course_title="Reservoir Fundamentals",
            department=self.dept1,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(9, 0),
            end_time=time(11, 0),
        )

    def test_conflict_blocked(self):
        clash = TimetableEntry(
            course_code="ENG 201",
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
            course_code="ENG 201",
            course_title="Back To Back",
            department=self.dept2,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(11, 0),
            end_time=time(13, 0),
        )
        self.assertIsNotNone(nxt.pk)

    def test_views_manage_and_filters(self):
        c = Client()
        r1 = c.get(reverse('timetable:list'), {'department': self.dept1.id, 'level': '200'})
        self.assertEqual(r1.status_code, 200)
        self.assertContains(r1, "PET 201")
        self.assertEqual(c.get(reverse('timetable:login')).status_code, 200)
        c.force_login(self.user)
        self.assertEqual(c.get(reverse('timetable:manage')).status_code, 200)
        r_post = c.post(reverse('timetable:manage'), {'action': 'add_venue', 'name': 'Lab B', 'capacity': '40'})
        self.assertEqual(r_post.status_code, 302)
        self.assertTrue(Venue.objects.filter(name='Lab B').exists())
