from django.db import models
from django.core.exceptions import ValidationError


class Department(models.Model):
    name = models.CharField(max_length=100, unique=True, help_text="Department name")
    code = models.CharField(max_length=15, unique=True, blank=True, null=True, help_text="e.g. CSC")

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.code})" if self.code else self.name


class Venue(models.Model):
    name = models.CharField(max_length=100, unique=True, help_text="Lecture venue name")
    capacity = models.PositiveIntegerField(blank=True, null=True, help_text="Capacity (optional)")

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} (Cap: {self.capacity})" if self.capacity else self.name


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

    course_code = models.CharField(max_length=20, verbose_name="Course Code")
    course_title = models.CharField(max_length=200, verbose_name="Course Title")
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='entries')
    level = models.CharField(max_length=10, choices=LEVEL_CHOICES)
    venue = models.ForeignKey(Venue, on_delete=models.CASCADE, related_name='entries')
    day = models.CharField(max_length=15, choices=DAY_CHOICES)
    start_time = models.TimeField()
    end_time = models.TimeField()

    class Meta:
        verbose_name = "Timetable Entry"
        verbose_name_plural = "Timetable Entries"
        ordering = ['day', 'start_time']

    def clean(self):
        super().clean()
        if self.start_time and self.end_time:
            if self.start_time >= self.end_time:
                raise ValidationError({'end_time': "End time must be strictly after start time."})

            # Scheduling conflict prevention logic:
            # Overlap occurs when: start_time < existing.end_time AND end_time > existing.start_time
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
                    raise ValidationError(
                        f"Scheduling Conflict: Venue '{self.venue.name}' is already assigned on {self.day} "
                        f"from {c.start_time.strftime('%I:%M %p')} to {c.end_time.strftime('%I:%M %p')} "
                        f"for {c.course_code} ({c.course_title})."
                    )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.course_code} - {self.day} {self.start_time.strftime('%H:%M')}-{self.end_time.strftime('%H:%M')} ({self.venue.name})"
