from django.contrib import admin
from .models import Department, Venue, TimetableEntry


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'total_classes')
    search_fields = ('name', 'code')

    def total_classes(self, obj):
        return obj.timetable_entries.count()
    total_classes.short_description = 'Classes Scheduled'


@admin.register(Venue)
class VenueAdmin(admin.ModelAdmin):
    list_display = ('name', 'capacity', 'total_bookings')
    search_fields = ('name',)

    def total_bookings(self, obj):
        return obj.timetable_entries.count()
    total_bookings.short_description = 'Booked Slots'


@admin.register(TimetableEntry)
class TimetableEntryAdmin(admin.ModelAdmin):
    list_display = (
        'course_code',
        'course_title',
        'department',
        'level',
        'venue',
        'day',
        'start_time',
        'end_time',
    )
    list_filter = ('department', 'level', 'day', 'venue')
    search_fields = ('course_code', 'course_title', 'venue__name', 'department__name')
    ordering = ('day', 'start_time')
    fieldsets = (
        ('Course Information', {
            'fields': ('course_code', 'course_title', 'department', 'level')
        }),
        ('Schedule & Venue', {
            'fields': ('venue', 'day', 'start_time', 'end_time')
        }),
    )
