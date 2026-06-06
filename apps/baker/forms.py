from django import forms
from .models import BakerApplication


class BakerApplicationForm(forms.ModelForm):
    class Meta:
        model = BakerApplication
        fields = [
            'full_name', 'email', 'phone', 'age', 'current_city',
            'prior_experience', 'experience_details', 'motivation', 'availability'
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'Your Full Name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'your@email.com'}),
            'phone': forms.TextInput(attrs={'placeholder': '+977 XXXX XXXX'}),
            'age': forms.NumberInput(attrs={'min': 16, 'max': 45}),
            'current_city': forms.TextInput(attrs={'placeholder': 'e.g. Kathmandu'}),
            'experience_details': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Describe any relevant experience...'}),
            'motivation': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Why do you want to join this program and move to Australia?'}),
        }
        labels = {
            'prior_experience': 'Do you have any prior baking or cooking experience?',
            'availability': 'I can commit to the full 9–12 month training program',
        }
