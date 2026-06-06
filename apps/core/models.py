from django.db import models


class SiteSettings(models.Model):
    workers_placed = models.PositiveIntegerField(default=0)
    employer_partners = models.PositiveIntegerField(default=0)
    years_experience = models.PositiveIntegerField(default=0)
    visa_success_rate = models.PositiveIntegerField(default=0, help_text='Percentage (0-100)')
    tagline = models.CharField(max_length=200, default='Bridging Skilled Workers & Australian Employers.')
    phone = models.CharField(max_length=30, default='07 XXXX XXXX')
    email = models.EmailField(default='contact@skillsconnectrecruitment.com.au')
    address = models.CharField(max_length=300, default='Gold Coast, Queensland, Australia')
    facebook_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    acknowledgement_of_country = models.TextField(
        default=(
            'SkillsConnect Recruitment acknowledges the Traditional Owners and Custodians '
            'of Country throughout Australia. We pay our respects to Elders past and present.'
        )
    )

    class Meta:
        verbose_name = 'Site Settings'
        verbose_name_plural = 'Site Settings'

    def __str__(self):
        return 'Site Settings'

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class Testimonial(models.Model):
    PERSON_TYPE_CHOICES = [
        ('employer', 'Employer'),
        ('candidate', 'Candidate'),
        ('baker', 'Baker Graduate'),
    ]
    INDUSTRY_CHOICES = [
        ('bakery', 'Bakery & Patisserie'),
        ('aged_care', 'Aged Care'),
        ('healthcare', 'Healthcare'),
        ('hospitality', 'Hospitality'),
        ('other', 'Other'),
    ]

    name = models.CharField(max_length=200)
    person_type = models.CharField(max_length=20, choices=PERSON_TYPE_CHOICES)
    role_or_business = models.CharField(max_length=200, help_text='Job title or business name')
    city = models.CharField(max_length=100, default='Gold Coast, QLD')
    source_country = models.CharField(max_length=100, blank=True, help_text='Leave blank for local hires')
    industry = models.CharField(max_length=20, choices=INDUSTRY_CHOICES, default='bakery')
    quote = models.TextField()
    visa_used = models.CharField(max_length=100, blank=True, help_text='e.g. 482 Sponsor Visa, Local, etc.')
    workers_hired = models.PositiveIntegerField(null=True, blank=True, help_text='Employers only')
    photo = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = 'Testimonial'
        verbose_name_plural = 'Testimonials'

    def __str__(self):
        return f'{self.name} ({self.get_person_type_display()})'


class PartnerLogo(models.Model):
    name = models.CharField(max_length=200)
    logo = models.ImageField(upload_to='partners/')
    website = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Partner Logo'
        verbose_name_plural = 'Partner Logos'

    def __str__(self):
        return self.name
