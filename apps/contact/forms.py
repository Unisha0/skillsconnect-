from django import forms
from .models import ContactMessage


class ContactMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['i_am', 'full_name', 'email', 'phone', 'subject', 'message']
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'Your Full Name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'your@email.com'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Optional'}),
            'message': forms.Textarea(attrs={'rows': 5, 'placeholder': 'How can we help you?'}),
        }
        labels = {
            'i_am': 'I am a...',
        }
