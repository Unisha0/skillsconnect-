from django.db import models


class BakerApplication(models.Model):
    STATUS_CHOICES = [
        ('new', 'New'),
        ('reviewed', 'Reviewed'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    ]

    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    age = models.PositiveIntegerField(null=True, blank=True)
    current_city = models.CharField(max_length=100, default='Kathmandu')
    prior_experience = models.BooleanField(
        default=False,
        help_text='Does the applicant have any prior baking/cooking experience?'
    )
    experience_details = models.TextField(blank=True, help_text='Details of prior experience, if any')
    motivation = models.TextField(help_text='Why do you want to join the program?')
    availability = models.BooleanField(
        default=False,
        help_text='Can the applicant commit to the full 9–12 month program?'
    )
    submitted_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    notes = models.TextField(blank=True, help_text='Internal notes')

    class Meta:
        ordering = ['-submitted_at']
        verbose_name = 'Baker Program Application'
        verbose_name_plural = 'Baker Program Applications'

    def __str__(self):
        return f'{self.full_name} — Baker Program'


class BakerGraduate(models.Model):
    name = models.CharField(max_length=200)
    bakery_name = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    story = models.TextField()
    photo = models.ImageField(upload_to='baker_graduates/', blank=True, null=True)
    graduation_year = models.PositiveIntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', '-graduation_year']
        verbose_name = 'Baker Graduate'
        verbose_name_plural = 'Baker Graduates'

    def __str__(self):
        return f'{self.name} at {self.bakery_name}'
