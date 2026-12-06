from django import forms
from .models import TimetableEntry

class TimetableEntryForm(forms.ModelForm):
    class Meta:
        model = TimetableEntry
        fields = ['course_code', 'course_title', 'department', 'level', 'venue', 'day', 'start_time', 'end_time']
        widgets = {
            'course_code': forms.TextInput(attrs={'placeholder': 'e.g. AERO 101'}),
            'course_title': forms.TextInput(attrs={'placeholder': 'Course Title'}),
            'start_time': forms.TimeInput(attrs={'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'type': 'time'}),
        }
