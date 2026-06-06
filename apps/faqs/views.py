from django.shortcuts import render
from .models import FAQ


def faqs(request):
    employer_faqs = FAQ.objects.filter(is_active=True, category='employer')
    candidate_faqs = FAQ.objects.filter(is_active=True, category='candidate')
    baker_faqs = FAQ.objects.filter(is_active=True, category='baker')
    general_faqs = FAQ.objects.filter(is_active=True, category='general')
    return render(request, 'faqs/faqs.html', {
        'employer_faqs': employer_faqs,
        'candidate_faqs': candidate_faqs,
        'baker_faqs': baker_faqs,
        'general_faqs': general_faqs,
    })
