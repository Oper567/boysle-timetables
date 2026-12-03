from django import forms
from .models import TimetableEntry

class TimetableEntryForm(forms.ModelForm):
    class Meta:
        model = TimetableEntry
        fields = ['course_code', 'course_title', 'department', 'level', 'venue', 'day', 'start_time', 'end_time']
        widgets = {
            'course_code': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'e.g. MED 201'}),
            'course_title': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Course Title'}),
            'department': forms.Select(attrs={'class': 'form-select form-select-lg'}),
            'level': forms.Select(attrs={'class': 'form-select form-select-lg'}),
            'venue': forms.Select(attrs={'class': 'form-select form-select-lg'}),
            'day': forms.Select(attrs={'class': 'form-select form-select-lg'}),
            'start_time': forms.TimeInput(attrs={'class': 'form-control form-control-lg', 'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'class': 'form-control form-control-lg', 'type': 'time'}),
        }
