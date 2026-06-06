from django.shortcuts import render
from apps.core.models import Testimonial, PartnerLogo
from apps.jobs.models import Job, JobCategory
from apps.industries.models import Industry


def home(request):
    featured_jobs = Job.objects.filter(is_active=True, is_featured=True)[:3]
    recent_jobs = Job.objects.filter(is_active=True)[:6]
    testimonials = Testimonial.objects.filter(is_active=True, is_featured=True)[:3]
    partners = PartnerLogo.objects.filter(is_active=True)
    industries = Industry.objects.filter(is_active=True)[:6]
    categories = JobCategory.objects.all()[:6]
    return render(request, 'core/home.html', {
        'featured_jobs': featured_jobs,
        'recent_jobs': recent_jobs,
        'testimonials': testimonials,
        'partners': partners,
        'industries': industries,
        'categories': categories,
    })


def about(request):
    team_testimonials = Testimonial.objects.filter(is_active=True)[:6]
    partners = PartnerLogo.objects.filter(is_active=True)
    return render(request, 'core/about.html', {
        'team_testimonials': team_testimonials,
        'partners': partners,
    })


def process(request):
    return render(request, 'core/process.html')


def visa_support(request):
    visa_faqs = [
        {'question': 'What Is the 482 TSS Visa?', 'answer': 'The Temporary Skills Shortage (subclass 482) visa lets Australian employers sponsor overseas workers for up to 4 years when they cannot find a suitable Australian worker for the role.'},
        {'question': 'Who Can Be Sponsored?', 'answer': 'Skilled workers in occupations on Australia\'s Skilled Occupation List (SOL). Bakers, aged care workers, chefs, and many healthcare roles all qualify.'},
        {'question': 'What Are the Employer\'s Requirements?', 'answer': 'The business must be an approved Standard Business Sponsor, demonstrate they have genuinely tried to hire locally, and pay the market salary rate for the role.'},
        {'question': 'How Long Does the Process Take?', 'answer': 'Typically 3–9 months from employer nomination lodgement to visa grant — depending on the occupation and processing times. Confirm the latest timeframes with our migration partner.'},
        {'question': 'Can Family Members Come to Australia?', 'answer': 'Yes — the primary visa holder can include a partner and dependent children in the application.'},
        {'question': 'Is There a Pathway to Permanent Residency?', 'answer': 'Yes. After 3 years on a 482 visa, many workers can apply for permanent residency via the Employer Nomination Scheme (ENS subclass 186).'},
        {'question': 'Does SkillsConnect Lodge the Visa?', 'answer': 'No. SkillsConnect Recruitment is NOT a registered migration agent. All visa lodgement and formal immigration advice is handled exclusively by our registered migration agent partners.'},
    ]
    return render(request, 'core/visa_support.html', {'visa_faqs': visa_faqs})


def success_stories(request):
    employer_stories = Testimonial.objects.filter(is_active=True, person_type='employer')
    candidate_stories = Testimonial.objects.filter(is_active=True, person_type='candidate')
    baker_stories = Testimonial.objects.filter(is_active=True, person_type='baker')
    return render(request, 'core/success_stories.html', {
        'employer_stories': employer_stories,
        'candidate_stories': candidate_stories,
        'baker_stories': baker_stories,
    })
