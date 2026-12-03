from django.db import models
from django.core.exceptions import ValidationError


class Department(models.Model):
    name = models.CharField(max_length=100, unique=True, help_text="e.g. Computer Science")
    code = models.CharField(max_length=15, unique=True, blank=True, null=True, help_text="e.g. CSC")

    class Meta:
        ordering = ['name']

    def __str__(self):
        if self.code:
            return f"{self.name} ({self.code})"
        return self.name


class Venue(models.Model):
    name = models.CharField(max_length=100, unique=True, help_text="e.g. Lecture Theatre 1, Room 302, Science Hall")
    capacity = models.PositiveIntegerField(blank=True, null=True, help_text="Seating capacity (optional)")

    class Meta:
        ordering = ['name']

    def __str__(self):
        if self.capacity:
            return f"{self.name} (Cap: {self.capacity})"
        return self.name


class TimetableEntry(models.Model):
    DAY_CHOICES = [
        ('Monday', 'Monday'),
        ('Tuesday', 'Tuesday'),
        ('Wednesday', 'Wednesday'),
        ('Thursday', 'Thursday'),
        ('Friday', 'Friday'),
    ]

    LEVEL_CHOICES = [
        ('100', '100 Level'),
        ('200', '200 Level'),
        ('300', '300 Level'),
        ('400', '400 Level'),
        ('500', '500 Level'),
    ]

    course_code = models.CharField(max_length=20, verbose_name="Course Code", help_text="e.g. CSC 201")
    course_title = models.CharField(max_length=200, verbose_name="Course Title", help_text="e.g. Data Structures and Algorithms")
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='timetable_entries', verbose_name="Department")
    level = models.CharField(max_length=10, choices=LEVEL_CHOICES, verbose_name="Academic Level")
    venue = models.ForeignKey(Venue, on_delete=models.CASCADE, related_name='timetable_entries', verbose_name="Lecture Venue")
    day = models.CharField(max_length=15, choices=DAY_CHOICES, verbose_name="Day of Week")
    start_time = models.TimeField(verbose_name="Start Time")
    end_time = models.TimeField(verbose_name="End Time")

    class Meta:
        verbose_name = "Timetable Entry"
        verbose_name_plural = "Timetable Entries"
        ordering = ['day', 'start_time']

    def clean(self):
        super().clean()

        # Validate that start_time is before end_time
        if self.start_time and self.end_time:
            if self.start_time >= self.end_time:
                raise ValidationError({
                    'end_time': "End time must be strictly after start time."
                })

            # Check for scheduling conflict:
            # Two classes in the same venue on the same day cannot overlap in time.
            # Overlap occurs when:
            # existing_entry.start_time < new_entry.end_time AND existing_entry.end_time > new_entry.start_time
            if hasattr(self, 'venue') and self.venue_id and self.day:
                conflicts = TimetableEntry.objects.filter(
                    venue=self.venue,
                    day=self.day,
                    start_time__lt=self.end_time,
                    end_time__gt=self.start_time,
                )
                if self.pk:
                    conflicts = conflicts.exclude(pk=self.pk)

                if conflicts.exists():
                    c = conflicts.first()
                    start_str = c.start_time.strftime('%I:%M %p')
                    end_str = c.end_time.strftime('%I:%M %p')
                    raise ValidationError(
                        f"Scheduling Conflict: Venue '{self.venue.name}' is already assigned on {self.day} "
                        f"from {start_str} to {end_str} for {c.course_code} ({c.course_title}). "
                        f"Please choose a different venue or time slot."
                    )

    def save(self, *args, **kwargs):
        # Enforce model validation on save
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.course_code} - {self.day} {self.start_time.strftime('%H:%M')}-{self.end_time.strftime('%H:%M')} ({self.venue})"
