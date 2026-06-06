from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import BakerApplicationForm
from .models import BakerGraduate


def baker_program(request):
    form = BakerApplicationForm()
    graduates = BakerGraduate.objects.filter(is_active=True)
    if request.method == 'POST':
        form = BakerApplicationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your application has been submitted! We will review it and contact you soon.')
            return redirect('baker:baker_program')
    return render(request, 'baker/baker_program.html', {
        'form': form,
        'graduates': graduates,
    })
