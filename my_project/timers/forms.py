from django import forms
from .models import Timer

class TimerForm(forms.ModelForm):
    class Meta:
        model = Timer
        fields = ['start_time', 'end_time']
        widgets = {
            'start_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'end_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }
