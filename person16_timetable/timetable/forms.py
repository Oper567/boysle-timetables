from django import forms
from .models import TimetableEntry, Department, Venue


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['name', 'code']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'e.g. Computer Science'}),
            'code': forms.TextInput(attrs={'placeholder': 'e.g. CSC (optional)'}),
        }


class VenueForm(forms.ModelForm):
    class Meta:
        model = Venue
        fields = ['name', 'capacity']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'e.g. Lecture Theatre 1'}),
            'capacity': forms.NumberInput(attrs={'placeholder': 'e.g. 120 (optional)', 'min': 1}),
        }


class TimetableEntryForm(forms.ModelForm):
    class Meta:
        model = TimetableEntry
        fields = ['course_code', 'course_title', 'department', 'level', 'venue', 'day', 'start_time', 'end_time']
        widgets = {
            'course_code': forms.TextInput(attrs={'placeholder': 'e.g. CSC 201'}),
            'course_title': forms.TextInput(attrs={'placeholder': 'e.g. Data Structures and Algorithms'}),
            'start_time': forms.TimeInput(attrs={'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'type': 'time'}),
        }
