from django.db import models


class CandidateRegistration(models.Model):
    VISA_STATUS_CHOICES = [
        ('in_australia', 'Currently in Australia'),
        ('outside_australia', 'Outside Australia'),
    ]
    STATUS_CHOICES = [
        ('new', 'New'),
        ('reviewed', 'Reviewed'),
        ('matched', 'Matched'),
        ('placed', 'Placed'),
        ('closed', 'Closed'),
    ]
    INDUSTRY_CHOICES = [
        ('Bakery / Patisserie', 'Bakery / Patisserie'),
        ('Aged Care', 'Aged Care'),
        ('Healthcare', 'Healthcare'),
        ('Hospitality', 'Hospitality'),
        ('Skilled Trades', 'Skilled Trades'),
        ('Administration', 'Administration'),
        ('Customer Service', 'Customer Service'),
        ('Other', 'Other'),
    ]

    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    current_country = models.CharField(max_length=100)
    industry = models.CharField(max_length=100, choices=INDUSTRY_CHOICES)
    years_experience = models.PositiveIntegerField(default=1)
    visa_status = models.CharField(max_length=20, choices=VISA_STATUS_CHOICES)
    cv = models.FileField(upload_to='candidates/cvs/%Y/%m/')
    message = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')

    class Meta:
        ordering = ['-submitted_at']
        verbose_name = 'Candidate Registration'
        verbose_name_plural = 'Candidate Registrations'

    def __str__(self):
        return f'{self.full_name} ({self.current_country}) — {self.industry}'
