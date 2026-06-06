from django import forms
from .models import CandidateRegistration


class CandidateRegistrationForm(forms.ModelForm):
    class Meta:
        model = CandidateRegistration
        fields = [
            'full_name', 'email', 'phone', 'current_country',
            'industry', 'years_experience', 'visa_status', 'cv', 'message'
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'Your Full Name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'your@email.com'}),
            'phone': forms.TextInput(attrs={'placeholder': '+977 XXXX XXXX'}),
            'current_country': forms.TextInput(attrs={'placeholder': 'e.g. Nepal, Philippines'}),
            'years_experience': forms.NumberInput(attrs={'min': 0, 'max': 50}),
            'message': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Tell us about your skills and what role you are looking for...'}),
        }
        labels = {
            'cv': 'Upload Your CV / Resume',
            'visa_status': 'Where are you currently located?',
        }
