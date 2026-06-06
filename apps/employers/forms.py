from django import forms
from .models import EmployerInquiry


class EmployerInquiryForm(forms.ModelForm):
    class Meta:
        model = EmployerInquiry
        fields = [
            'business_name', 'contact_person', 'email', 'phone',
            'industry', 'role_needed', 'number_of_workers', 'visa_required', 'message'
        ]
        widgets = {
            'business_name': forms.TextInput(attrs={'placeholder': 'Your Business Name'}),
            'contact_person': forms.TextInput(attrs={'placeholder': 'Your Name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'you@business.com.au'}),
            'phone': forms.TextInput(attrs={'placeholder': '07 XXXX XXXX'}),
            'role_needed': forms.TextInput(attrs={'placeholder': 'e.g. Baker, Aged Care Worker'}),
            'number_of_workers': forms.NumberInput(attrs={'min': 1}),
            'message': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Any additional details about your staffing needs...'}),
        }
        labels = {
            'visa_required': 'Will this role require a 482 employer-sponsored visa?',
            'number_of_workers': 'How many workers do you need?',
        }
