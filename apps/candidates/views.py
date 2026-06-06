from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import CandidateRegistrationForm
from apps.jobs.models import Job


def for_candidates(request):
    form = CandidateRegistrationForm()
    recent_jobs = Job.objects.filter(is_active=True)[:4]
    if request.method == 'POST':
        form = CandidateRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you! Our team will review your profile within 2–3 business days.')
            return redirect('candidates:for_candidates')
    return render(request, 'candidates/for_candidates.html', {
        'form': form,
        'recent_jobs': recent_jobs,
    })
