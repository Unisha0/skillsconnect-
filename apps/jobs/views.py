from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q
from .models import Job, JobCategory
from .forms import JobApplicationForm


def job_list(request):
    jobs = Job.objects.filter(is_active=True)
    categories = JobCategory.objects.all()

    # Search & filter
    keyword = request.GET.get('q', '').strip()
    category_slug = request.GET.get('category', '').strip()
    location = request.GET.get('location', '').strip()
    job_type = request.GET.get('job_type', '').strip()
    visa_only = request.GET.get('visa', '').strip()

    if keyword:
        jobs = jobs.filter(
            Q(title__icontains=keyword) |
            Q(description__icontains=keyword) |
            Q(company__icontains=keyword)
        )
    if category_slug:
        jobs = jobs.filter(category__slug=category_slug)
    if location:
        jobs = jobs.filter(location__icontains=location)
    if job_type:
        jobs = jobs.filter(job_type=job_type)
    if visa_only == '1':
        jobs = jobs.filter(visa_sponsorship=True)

    featured = jobs.filter(is_featured=True)
    regular = jobs.filter(is_featured=False)

    return render(request, 'jobs/list.html', {
        'featured_jobs': featured,
        'jobs': regular,
        'categories': categories,
        'job_type_choices': Job.JOB_TYPE_CHOICES,
        'location_choices': Job.LOCATION_CHOICES,
        'total_count': jobs.count(),
        'filters': {
            'q': keyword,
            'category': category_slug,
            'location': location,
            'job_type': job_type,
            'visa': visa_only,
        },
    })


def job_detail(request, slug):
    job = get_object_or_404(Job, slug=slug, is_active=True)

    # Increment view count
    Job.objects.filter(pk=job.pk).update(views_count=job.views_count + 1)

    related_jobs = Job.objects.filter(
        is_active=True, category=job.category
    ).exclude(pk=job.pk)[:3]

    form = JobApplicationForm()

    if request.method == 'POST':
        form = JobApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.save()
            messages.success(request, 'Your application has been submitted! Our team will be in touch within 2–3 business days.')
            return redirect('jobs:detail', slug=slug)

    return render(request, 'jobs/detail.html', {
        'job': job,
        'related_jobs': related_jobs,
        'form': form,
    })
