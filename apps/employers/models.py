from django.db import models


class EmployerInquiry(models.Model):
    STATUS_CHOICES = [
        ('new', 'New'),
        ('contacted', 'Contacted'),
        ('in_progress', 'In Progress'),
        ('closed', 'Closed'),
    ]
    INDUSTRY_CHOICES = [
        ('Bakery & Patisserie', 'Bakery & Patisserie'),
        ('Aged Care', 'Aged Care'),
        ('Healthcare', 'Healthcare'),
        ('Hospitality', 'Hospitality'),
        ('Skilled Trades', 'Skilled Trades'),
        ('Administration', 'Administration'),
        ('Other', 'Other'),
    ]

    business_name = models.CharField(max_length=200)
    contact_person = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    industry = models.CharField(max_length=100, choices=INDUSTRY_CHOICES)
    role_needed = models.CharField(max_length=200)
    number_of_workers = models.PositiveIntegerField(default=1)
    visa_required = models.BooleanField(default=False, help_text='Does this role need a 482 sponsor visa?')
    message = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')

    class Meta:
        ordering = ['-submitted_at']
        verbose_name = 'Employer Inquiry'
        verbose_name_plural = 'Employer Inquiries'

    def __str__(self):
        return f'{self.business_name} — {self.role_needed}'
