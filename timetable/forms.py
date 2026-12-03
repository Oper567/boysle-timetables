from django import forms
from .models import TimetableEntry, Department, Venue


class TimetableEntryForm(forms.ModelForm):
    class Meta:
        model = TimetableEntry
        fields = [
            'course_code',
            'course_title',
            'department',
            'level',
            'venue',
            'day',
            'start_time',
            'end_time',
        ]
        widgets = {
            'course_code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. CSC 201'
            }),
            'course_title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Data Structures and Algorithms'
            }),
            'department': forms.Select(attrs={'class': 'form-select'}),
            'level': forms.Select(attrs={'class': 'form-select'}),
            'venue': forms.Select(attrs={'class': 'form-select'}),
            'day': forms.Select(attrs={'class': 'form-select'}),
            'start_time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time'
            }),
            'end_time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time'
            }),
        }

    def clean(self):
        cleaned_data = super().clean()
        # The model's clean() method will also run during full_clean() in save()
        return cleaned_data
