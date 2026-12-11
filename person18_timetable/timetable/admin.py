from django.contrib import admin
from .models import Department, Venue, TimetableEntry

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'code')
    search_fields = ('name', 'code')

@admin.register(Venue)
class VenueAdmin(admin.ModelAdmin):
    list_display = ('name', 'capacity')
    search_fields = ('name',)

@admin.register(TimetableEntry)
class TimetableEntryAdmin(admin.ModelAdmin):
    list_display = ('course_code', 'course_title', 'department', 'level', 'venue', 'day', 'start_time', 'end_time')
    list_filter = ('department', 'level', 'day', 'venue')
    search_fields = ('course_code', 'course_title', 'venue__name', 'department__name')
    ordering = ('day', 'start_time')
