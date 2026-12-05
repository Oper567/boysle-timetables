from datetime import time
from django.test import TestCase, Client
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Department, Venue, TimetableEntry


class SummitTimetableTests(TestCase):
    def setUp(self):
        self.dept_arc = Department.objects.create(name="Architecture", code="ARC")
        self.dept_urp = Department.objects.create(name="Urban Planning", code="URP")
        self.venue = Venue.objects.create(name="Design Studio A", capacity=80)
        self.admin_user = User.objects.create_superuser("admin6", "admin6@summit.edu", "password123")
        self.entry = TimetableEntry.objects.create(
            course_code="ARC 201",
            course_title="Architectural Design Studio I",
            department=self.dept_arc,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(9, 0),
            end_time=time(11, 0),
        )

    def test_conflict_blocked(self):
        clash = TimetableEntry(
            course_code="URP 202",
            course_title="Urban Morphology",
            department=self.dept_urp,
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
            course_code="URP 202",
            course_title="Urban Morphology",
            department=self.dept_urp,
            level="200",
            venue=self.venue,
            day="Monday",
            start_time=time(11, 0),
            end_time=time(13, 0),
        )
        self.assertIsNotNone(nxt.pk)

    def test_self_edit_allowed(self):
        self.entry.course_title = "Architectural Design Studio I (Updated)"
        self.entry.save()
        self.assertEqual(TimetableEntry.objects.get(pk=self.entry.pk).course_title, "Architectural Design Studio I (Updated)")

    def test_filter_and_admin_crud(self):
        c = Client()
        res = c.get(reverse('timetable:list'), {'department': self.dept_arc.id, 'level': '200'})
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, "ARC 201")
        c.login(username="admin6", password="password123")
        del_res = c.post(reverse('timetable:entry_delete', args=[self.entry.pk]), follow=True)
        self.assertEqual(del_res.status_code, 200)
        self.assertFalse(TimetableEntry.objects.filter(pk=self.entry.pk).exists())
