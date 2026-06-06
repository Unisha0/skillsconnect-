from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactMessageForm


def contact(request):
    form = ContactMessageForm()
    if request.method == 'POST':
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you! We'll be in touch within 1 business day.")
            return redirect('contact:contact')
    return render(request, 'contact/contact.html', {'form': form})
