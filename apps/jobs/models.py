from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class JobCategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    icon = models.CharField(max_length=60, blank=True, help_text='Heroicon or emoji character')
    description = models.CharField(max_length=200, blank=True)
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'Job Category'
        verbose_name_plural = 'Job Categories'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('jobs:list') + f'?category={self.slug}'


class Job(models.Model):
    JOB_TYPE_CHOICES = [
        ('full_time', 'Full-time'),
        ('part_time', 'Part-time'),
        ('contract', 'Contract'),
    ]
    LOCATION_CHOICES = [
        ('Gold Coast, QLD', 'Gold Coast, QLD'),
        ('Brisbane, QLD', 'Brisbane, QLD'),
        ('Sydney, NSW', 'Sydney, NSW'),
        ('Melbourne, VIC', 'Melbourne, VIC'),
        ('Perth, WA', 'Perth, WA'),
        ('Adelaide, SA', 'Adelaide, SA'),
        ('Regional QLD', 'Regional QLD'),
        ('Australia-wide', 'Australia-wide'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    category = models.ForeignKey(
        JobCategory, on_delete=models.SET_NULL, null=True, related_name='jobs'
    )
    company = models.CharField(max_length=200, blank=True, help_text='Leave blank if confidential')
    is_confidential = models.BooleanField(default=False)
    location = models.CharField(max_length=100, choices=LOCATION_CHOICES, default='Gold Coast, QLD')
    salary_min = models.PositiveIntegerField(null=True, blank=True, help_text='Annual AUD')
    salary_max = models.PositiveIntegerField(null=True, blank=True, help_text='Annual AUD')
    salary_display = models.CharField(max_length=100, blank=True, help_text='Override, e.g. "Competitive"')
    job_type = models.CharField(max_length=20, choices=JOB_TYPE_CHOICES, default='full_time')
    visa_sponsorship = models.BooleanField(default=False)
    description = models.TextField()
    requirements = models.TextField(blank=True, help_text='One per line')
    responsibilities = models.TextField(blank=True, help_text='One per line')
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    posted_date = models.DateField(auto_now_add=True)
    expiry_date = models.DateField(null=True, blank=True)
    views_count = models.PositiveIntegerField(default=0, editable=False)

    class Meta:
        ordering = ['-is_featured', '-posted_date']
        verbose_name = 'Job'
        verbose_name_plural = 'Jobs'

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
            # ensure uniqueness
            base = self.slug
            n = 1
            while Job.objects.filter(slug=self.slug).exclude(pk=self.pk).exists():
                self.slug = f'{base}-{n}'
                n += 1
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('jobs:detail', kwargs={'slug': self.slug})

    @property
    def salary_range_display(self):
        if self.salary_display:
            return self.salary_display
        if self.salary_min and self.salary_max:
            return f'${self.salary_min:,} – ${self.salary_max:,} AUD'
        if self.salary_min:
            return f'From ${self.salary_min:,} AUD'
        return 'Competitive'

    @property
    def company_display(self):
        return 'Confidential' if self.is_confidential else (self.company or 'SkillsConnect Employer')

    def requirements_list(self):
        return [r.strip() for r in self.requirements.splitlines() if r.strip()]

    def responsibilities_list(self):
        return [r.strip() for r in self.responsibilities.splitlines() if r.strip()]


class JobApplication(models.Model):
    STATUS_CHOICES = [
        ('new', 'New'),
        ('reviewed', 'Reviewed'),
        ('shortlisted', 'Shortlisted'),
        ('rejected', 'Rejected'),
    ]

    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='applications')
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    current_country = models.CharField(max_length=100, default='Nepal')
    cover_letter = models.TextField(blank=True)
    cv = models.FileField(upload_to='applications/cvs/%Y/%m/')
    applied_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')

    class Meta:
        ordering = ['-applied_at']
        verbose_name = 'Job Application'
        verbose_name_plural = 'Job Applications'

    def __str__(self):
        return f'{self.full_name} → {self.job.title}'
