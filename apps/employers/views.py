from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import EmployerInquiryForm


def for_employers(request):
    form = EmployerInquiryForm()
    if request.method == 'POST':
        form = EmployerInquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you! Our team will be in touch within 1 business day.')
            return redirect('employers:for_employers')
    return render(request, 'employers/for_employers.html', {'form': form})
