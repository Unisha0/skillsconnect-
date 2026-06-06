from django.shortcuts import render
from .models import Industry


def industries(request):
    all_industries = Industry.objects.filter(is_active=True)
    featured = all_industries.filter(is_featured=True).first()
    return render(request, 'industries/industries.html', {
        'industries': all_industries,
        'featured': featured,
    })
