from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'progress_status']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 6}),
        }