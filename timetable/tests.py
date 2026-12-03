from datetime import time
from django.test import TestCase, Client
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Department, Venue, TimetableEntry


class TimetableConflictAndModelTests(TestCase):
    def setUp(self):
        self.dept_cs = Department.objects.create(name="Computer Science", code="CSC")
        self.dept_eng = Department.objects.create(name="Electrical Engineering", code="EEE")
        self.venue1 = Venue.objects.create(name="Lecture Theatre 1", capacity=100)
        self.venue2 = Venue.objects.create(name="Lecture Theatre 2", capacity=80)

        # Base entry: Monday, LT1, 09:00 - 11:00
        self.base_entry = TimetableEntry.objects.create(
            course_code="CSC 201",
            course_title="Data Structures",
            department=self.dept_cs,
            level="200",
            venue=self.venue1,
            day="Monday",
            start_time=time(9, 0),
            end_time=time(11, 0),
        )

    def test_base_entry_created(self):
        """Verify timetable entry saves correctly and fields are accessible."""
        entry = TimetableEntry.objects.get(course_code="CSC 201")
        self.assertEqual(entry.course_title, "Data Structures")
        self.assertEqual(entry.venue.name, "Lecture Theatre 1")
        self.assertEqual(entry.day, "Monday")
        self.assertEqual(entry.start_time, time(9, 0))
        self.assertEqual(entry.end_time, time(11, 0))

    def test_conflict_exact_same_time_and_venue(self):
        """Conflict: Two classes at exact same time and venue on same day must fail."""
        entry2 = TimetableEntry(
            course_code="EEE 201",
            course_title="Circuit Theory",
            department=self.dept_eng,
            level="200",
            venue=self.venue1,
            day="Monday",
            start_time=time(9, 0),
            end_time=time(11, 0),
        )
        with self.assertRaises(ValidationError) as context:
            entry2.clean()
        self.assertIn("Scheduling Conflict", str(context.exception))

    def test_conflict_partial_overlap_starts_during_existing(self):
        """Conflict: Class starting during an ongoing class at same venue must fail."""
        entry2 = TimetableEntry(
            course_code="EEE 202",
            course_title="Analog Electronics",
            department=self.dept_eng,
            level="200",
            venue=self.venue1,
            day="Monday",
            start_time=time(10, 0),  # starts at 10:00 (during 9:00-11:00)
            end_time=time(12, 0),
        )
        with self.assertRaises(ValidationError) as context:
            entry2.clean()
        self.assertIn("Scheduling Conflict", str(context.exception))

    def test_conflict_partial_overlap_ends_during_existing(self):
        """Conflict: Class ending during an ongoing class at same venue must fail."""
        entry2 = TimetableEntry(
            course_code="CSC 101",
            course_title="Intro to Computing",
            department=self.dept_cs,
            level="100",
            venue=self.venue1,
            day="Monday",
            start_time=time(8, 0),
            end_time=time(9, 30),  # ends at 9:30 (overlaps 9:00-11:00)
        )
        with self.assertRaises(ValidationError) as context:
            entry2.clean()
        self.assertIn("Scheduling Conflict", str(context.exception))

    def test_conflict_enveloping_time(self):
        """Conflict: Class that completely engulfs existing class time must fail."""
        entry2 = TimetableEntry(
            course_code="CSC 301",
            course_title="Algorithms Lab",
            department=self.dept_cs,
            level="300",
            venue=self.venue1,
            day="Monday",
            start_time=time(8, 30),
            end_time=time(11, 30),
        )
        with self.assertRaises(ValidationError) as context:
            entry2.clean()
        self.assertIn("Scheduling Conflict", str(context.exception))

    def test_allowed_adjacent_times_same_venue(self):
        """Valid: Class starting right when previous class ends is allowed."""
        entry2 = TimetableEntry.objects.create(
            course_code="CSC 202",
            course_title="Programming Lab",
            department=self.dept_cs,
            level="200",
            venue=self.venue1,
            day="Monday",
            start_time=time(11, 0),  # starts at 11:00 right when base ends
            end_time=time(13, 0),
        )
        self.assertIsNotNone(entry2.pk)

    def test_allowed_same_time_different_venue(self):
        """Valid: Two classes at the same time in different venues are allowed."""
        entry2 = TimetableEntry.objects.create(
            course_code="EEE 301",
            course_title="Electromagnetics",
            department=self.dept_eng,
            level="300",
            venue=self.venue2,  # Venue 2
            day="Monday",
            start_time=time(9, 0),
            end_time=time(11, 0),
        )
        self.assertIsNotNone(entry2.pk)

    def test_allowed_same_venue_different_day(self):
        """Valid: Same venue and same time on Tuesday is allowed."""
        entry2 = TimetableEntry.objects.create(
            course_code="CSC 302",
            course_title="Operating Systems",
            department=self.dept_cs,
            level="300",
            venue=self.venue1,
            day="Tuesday",  # Tuesday
            start_time=time(9, 0),
            end_time=time(11, 0),
        )
        self.assertIsNotNone(entry2.pk)

    def test_invalid_start_time_after_end_time(self):
        """Invalid: End time must be after start time."""
        entry = TimetableEntry(
            course_code="CSC 401",
            course_title="AI",
            department=self.dept_cs,
            level="400",
            venue=self.venue1,
            day="Wednesday",
            start_time=time(14, 0),
            end_time=time(12, 0),  # Before start time!
        )
        with self.assertRaises(ValidationError) as context:
            entry.clean()
        self.assertIn("End time must be strictly after start time", str(context.exception))

    def test_self_update_does_not_conflict_with_itself(self):
        """Editing an existing entry without time changes should not conflict with itself."""
        self.base_entry.course_title = "Data Structures and Algorithms (Updated)"
        # Should not raise
        self.base_entry.full_clean()
        self.base_entry.save()
        self.assertEqual(self.base_entry.course_title, "Data Structures and Algorithms (Updated)")


class TimetableFilteringAndViewsTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.dept_cs = Department.objects.create(name="Computer Science", code="CSC")
        self.dept_bus = Department.objects.create(name="Business Admin", code="BUS")
        self.venue1 = Venue.objects.create(name="LT 1", capacity=100)
        self.venue2 = Venue.objects.create(name="LT 2", capacity=50)

        # Admin user
        self.admin_user = User.objects.create_superuser("admin", "admin@test.com", "admin123")

        # Classes
        self.c1 = TimetableEntry.objects.create(
            course_code="CSC 101",
            course_title="Intro to CS",
            department=self.dept_cs,
            level="100",
            venue=self.venue1,
            day="Monday",
            start_time=time(8, 0),
            end_time=time(10, 0),
        )
        self.c2 = TimetableEntry.objects.create(
            course_code="CSC 401",
            course_title="AI Systems",
            department=self.dept_cs,
            level="400",
            venue=self.venue1,
            day="Tuesday",
            start_time=time(10, 0),
            end_time=time(12, 0),
        )
        self.c3 = TimetableEntry.objects.create(
            course_code="BUS 101",
            course_title="Management Basics",
            department=self.dept_bus,
            level="100",
            venue=self.venue2,
            day="Wednesday",
            start_time=time(12, 0),
            end_time=time(14, 0),
        )

    def test_timetable_view_loads_successfully(self):
        """View displays timetable page with 200 OK."""
        response = self.client.get(reverse('timetable:list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Weekly Class Timetable")
        self.assertContains(response, "CSC 101")
        self.assertContains(response, "CSC 401")
        self.assertContains(response, "BUS 101")

    def test_filter_by_department(self):
        """Filter options for department return only matching department entries."""
        response = self.client.get(reverse('timetable:list'), {'department': self.dept_bus.id})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "BUS 101")
        self.assertNotContains(response, "CSC 101")
        self.assertNotContains(response, "CSC 401")

    def test_filter_by_level(self):
        """Filter options for level return only matching level entries."""
        response = self.client.get(reverse('timetable:list'), {'level': '400'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "CSC 401")
        self.assertNotContains(response, "CSC 101")
        self.assertNotContains(response, "BUS 101")

    def test_filter_by_both_department_and_level(self):
        """Filter by both department and level."""
        response = self.client.get(reverse('timetable:list'), {
            'department': self.dept_cs.id,
            'level': '100'
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "CSC 101")
        self.assertNotContains(response, "CSC 401")
        self.assertNotContains(response, "BUS 101")

    def test_admin_add_entry_via_view(self):
        """Administrator can add an entry through the web view."""
        self.client.login(username="admin", password="admin123")
        post_data = {
            'course_code': 'CSC 301',
            'course_title': 'Operating Systems',
            'department': self.dept_cs.id,
            'level': '300',
            'venue': self.venue1.id,
            'day': 'Friday',
            'start_time': '10:00',
            'end_time': '12:00',
        }
        response = self.client.post(reverse('timetable:entry_create'), data=post_data, follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(TimetableEntry.objects.filter(course_code="CSC 301").exists())

    def test_admin_edit_entry_via_view(self):
        """Administrator can edit an entry through the web view."""
        self.client.login(username="admin", password="admin123")
        post_data = {
            'course_code': 'CSC 101',
            'course_title': 'Introduction to Computer Science (Revised)',
            'department': self.dept_cs.id,
            'level': '100',
            'venue': self.venue1.id,
            'day': 'Monday',
            'start_time': '08:00',
            'end_time': '10:00',
        }
        response = self.client.post(reverse('timetable:entry_edit', args=[self.c1.pk]), data=post_data, follow=True)
        self.assertEqual(response.status_code, 200)
        self.c1.refresh_from_db()
        self.assertEqual(self.c1.course_title, 'Introduction to Computer Science (Revised)')

    def test_admin_delete_entry_via_view(self):
        """Administrator can delete an entry."""
        self.client.login(username="admin", password="admin123")
        response = self.client.post(reverse('timetable:entry_delete', args=[self.c3.pk]), follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertFalse(TimetableEntry.objects.filter(pk=self.c3.pk).exists())
