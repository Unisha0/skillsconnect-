from django import forms
from .models import JobApplication


class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = ['full_name', 'email', 'phone', 'current_country', 'cover_letter', 'cv']
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'Your Full Name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'your@email.com'}),
            'phone': forms.TextInput(attrs={'placeholder': '+977 XXXX XXXX'}),
            'current_country': forms.TextInput(attrs={'placeholder': 'e.g. Nepal, Philippines'}),
            'cover_letter': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Brief introduction and why you are suitable for this role...'}),
        }
        labels = {
            'cv': 'Upload CV / Resume',
        }
