"""
Management command to seed initial demo data.
Run: python manage.py seed_data
"""
from django.core.management.base import BaseCommand
from apps.core.models import SiteSettings
from apps.industries.models import Industry, IndustryRole
from apps.faqs.models import FAQ
from apps.jobs.models import JobCategory, Job


class Command(BaseCommand):
    help = 'Seeds the database with initial demo data'

    def handle(self, *args, **kwargs):
        self.seed_site_settings()
        self.seed_industries()
        self.seed_job_categories()
        self.seed_jobs()
        self.seed_faqs()
        self.stdout.write(self.style.SUCCESS('✅ Seed data loaded successfully!'))

    def seed_site_settings(self):
        SiteSettings.objects.update_or_create(
            pk=1,
            defaults={
                'workers_placed': 150,
                'employer_partners': 45,
                'years_experience': 5,
                'visa_success_rate': 95,
                'tagline': 'Bridging Skilled Workers & Australian Employers.',
                'phone': '07 XXXX XXXX',
                'email': 'contact@skillsconnectrecruitment.com.au',
                'address': 'Gold Coast, Queensland, Australia',
            }
        )
        self.stdout.write('  SiteSettings seeded')

    def seed_industries(self):
        industries_data = [
            {
                'name': 'Bakery & Patisserie',
                'slug': 'bakery',
                'headline': "Australia's Baker Shortage Is Real. We Solve It.",
                'body': "The Australian bakery industry faces a persistent shortage of trained bakers and pastry chefs. SkillsConnect is the only recruiter with a dedicated training pipeline — we build bakers from the ground up in Nepal and place them with Australian bakery businesses via employer-sponsored visas.",
                'icon': '🍞',
                'cta_text': 'Hire a Baker',
                'cta_url': '/for-employers/',
                'is_featured': True,
                'order': 1,
                'roles': ['Baker', 'Pastry Chef', 'Patisserie Chef', 'Bakery Assistant', 'Cake Decorator', 'Production Baker'],
            },
            {
                'name': 'Aged Care',
                'slug': 'aged-care',
                'headline': "Trusted Aged Care Workers for Queensland's Growing Sector.",
                'body': "Australia's ageing population is driving unprecedented demand for aged care workers. We supply experienced, compassionate carers from our global network — all screened, reference-checked, and compliant with Australian aged care standards.",
                'icon': '❤️',
                'cta_text': 'Find Aged Care Staff',
                'cta_url': '/for-employers/',
                'is_featured': False,
                'order': 2,
                'roles': ['Aged Care Worker', 'Personal Care Assistant', 'Home Care Worker', 'Activities Officer', 'Enrolled Nurse'],
            },
            {
                'name': 'Healthcare',
                'slug': 'healthcare',
                'headline': "Qualified Healthcare Professionals, Ready to Work.",
                'body': "From allied health to clinical support, we connect Australian healthcare providers with internationally trained professionals. All candidates are assessed for Australian registration requirements before placement.",
                'icon': '🏥',
                'cta_text': 'Find Healthcare Staff',
                'cta_url': '/for-employers/',
                'is_featured': False,
                'order': 3,
                'roles': ['Support Worker', 'Allied Health Assistant', 'Medical Receptionist', 'Healthcare Administrator', 'Enrolled Nurse'],
            },
            {
                'name': 'Hospitality',
                'slug': 'hospitality',
                'headline': "From Kitchen to Front-of-House — We Have the People.",
                'body': "Gold Coast's hospitality industry is one of Australia's most dynamic — and most staff-hungry. We place experienced hospitality workers across hotels, resorts, restaurants, and event venues.",
                'icon': '🍽️',
                'cta_text': 'Hire Hospitality Staff',
                'cta_url': '/for-employers/',
                'is_featured': False,
                'order': 4,
                'roles': ['Chef', 'Cook', 'Kitchen Hand', 'Wait Staff', 'Barista', 'Hotel Receptionist', 'Event Staff'],
            },
        ]

        for data in industries_data:
            roles = data.pop('roles')
            industry, _ = Industry.objects.update_or_create(
                slug=data['slug'], defaults=data
            )
            for i, role_title in enumerate(roles):
                IndustryRole.objects.get_or_create(
                    industry=industry, title=role_title, defaults={'order': i}
                )

        self.stdout.write('  Industries seeded')

    def seed_job_categories(self):
        categories = [
            ('Bakery & Patisserie', 'bakery-patisserie', '🍞', True, 1),
            ('Aged Care', 'aged-care', '❤️', False, 2),
            ('Healthcare', 'healthcare', '🏥', False, 3),
            ('Hospitality', 'hospitality', '🍽️', False, 4),
            ('Administration', 'administration', '📋', False, 5),
        ]
        for name, slug, icon, featured, order in categories:
            JobCategory.objects.update_or_create(
                slug=slug,
                defaults={'name': name, 'icon': icon, 'is_featured': featured, 'order': order}
            )
        self.stdout.write('  Job categories seeded')

    def seed_jobs(self):
        bakery_cat = JobCategory.objects.filter(slug='bakery-patisserie').first()
        aged_care_cat = JobCategory.objects.filter(slug='aged-care').first()

        sample_jobs = [
            {
                'title': 'Qualified Baker — Gold Coast Artisan Bakery',
                'category': bakery_cat,
                'location': 'Gold Coast, QLD',
                'job_type': 'full_time',
                'visa_sponsorship': True,
                'salary_min': 55000,
                'salary_max': 70000,
                'is_featured': True,
                'description': 'We are seeking a qualified baker to join our growing Gold Coast artisan bakery. You will be responsible for producing a wide range of bread, pastries, and specialty items to the highest standard.\n\nThis is an exciting opportunity for a motivated baker looking to build a long-term career in Australia.',
                'requirements': 'Formal baking qualification or equivalent experience\nAbility to work early morning shifts (from 3:00am)\nKnowledge of bread and pastry production\nFood hygiene certification',
                'responsibilities': 'Produce daily bread, pastry, and cake products\nMaintain food safety and hygiene standards\nAssist with stock management and ordering\nSupport kitchen team during busy periods',
            },
            {
                'title': 'Pastry Chef — Brisbane Patisserie',
                'category': bakery_cat,
                'location': 'Brisbane, QLD',
                'job_type': 'full_time',
                'visa_sponsorship': True,
                'salary_min': 60000,
                'salary_max': 75000,
                'is_featured': False,
                'description': 'An established Brisbane patisserie is looking for a skilled Pastry Chef to join their team. You will specialise in creating premium pastries, desserts, and celebration cakes.',
                'requirements': 'Trade qualification in Patisserie or Pastry\n2+ years of patisserie experience\nCake decorating skills highly regarded\nAttention to detail and creativity',
                'responsibilities': 'Create and bake premium pastries and desserts\nDesign and produce custom celebration cakes\nMaintain kitchen standards and hygiene',
            },
            {
                'title': 'Aged Care Worker — Gold Coast Facility',
                'category': aged_care_cat,
                'location': 'Gold Coast, QLD',
                'job_type': 'full_time',
                'visa_sponsorship': True,
                'salary_min': 50000,
                'salary_max': 60000,
                'is_featured': False,
                'description': 'A leading aged care facility on the Gold Coast is seeking compassionate and qualified Aged Care Workers to join their team. You will provide personal care and support to elderly residents.',
                'requirements': 'Certificate III in Individual Support (Ageing) or equivalent\nNDIS Worker Screening Check\nFirst Aid Certificate\nCompassionate and patient approach',
                'responsibilities': 'Provide personal care and daily living assistance\nAssist with mobility and transfers\nDocument resident care plans\nWork collaboratively with nursing staff',
            },
        ]

        for job_data in sample_jobs:
            Job.objects.update_or_create(
                title=job_data['title'],
                defaults={**job_data, 'is_active': True}
            )
        self.stdout.write('  Sample jobs seeded')

    def seed_faqs(self):
        faqs = [
            ('How long does it take to fill a role?', 'For local candidates: 48–72 hours to shortlist. For overseas candidates via 482 visa: 3–9 months for visa processing after candidate selection.', 'employer', 1),
            ('Do I need to be an approved sponsor?', 'For overseas candidates on a 482 visa, yes — you will need to apply for Standard Business Sponsorship. We guide you through this with our migration partners.', 'employer', 2),
            ('Can you supply multiple workers?', 'Yes. We can supply individual placements or bulk orders — particularly for our Baker Training Program.', 'employer', 3),
            ('Do you cover all of Australia or just Gold Coast?', 'Our office is in Gold Coast, but we place workers across all major Australian cities and regional areas.', 'employer', 4),
            ('Do I need to already be in Australia?', 'No. We work with both onshore and offshore candidates. For offshore candidates, we manage the 482 employer sponsor visa pathway.', 'candidate', 1),
            ('What qualifications do I need?', 'Depends on the role. Most positions require 1–2 years of relevant work experience. For bakers, our training program can qualify you from scratch.', 'candidate', 2),
            ('How long does the 482 visa process take?', 'Typically 3–9 months from employer nomination to visa grant, depending on the occupation and processing times.', 'candidate', 3),
            ('Can my family come to Australia with me?', 'Yes — your partner and dependent children can be included in the visa application.', 'candidate', 4),
            ('Do I need prior baking experience to join the program?', 'No formal experience required — just motivation and commitment to the full 9–12 month program.', 'baker', 1),
            ('Is there a guaranteed job after the program?', 'Graduates are matched with Australian employer partners. While we cannot guarantee 100% placement, our target is to place all qualifying graduates.', 'baker', 2),
            ('Where is the training school located?', 'Nepal — the exact school name and location will be provided upon application acceptance.', 'baker', 3),
        ]

        for question, answer, category, order in faqs:
            FAQ.objects.get_or_create(
                question=question,
                defaults={'answer': answer, 'category': category, 'order': order}
            )
        self.stdout.write('  FAQs seeded')
