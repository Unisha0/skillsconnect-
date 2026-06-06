from django.db import models


class ContactMessage(models.Model):
    I_AM_CHOICES = [
        ('employer', 'Employer'),
        ('job_seeker', 'Job Seeker'),
        ('baker_applicant', 'Baker Program Applicant'),
        ('partner', 'Partner / Migration Agent'),
        ('other', 'Other'),
    ]
    SUBJECT_CHOICES = [
        ('general', 'General Inquiry'),
        ('post_job', 'Post a Job'),
        ('find_work', 'Find Work'),
        ('baker_program', 'Baker Program'),
        ('visa_question', 'Visa Question'),
        ('partnership', 'Partnership'),
    ]

    i_am = models.CharField(max_length=20, choices=I_AM_CHOICES)
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    subject = models.CharField(max_length=20, choices=SUBJECT_CHOICES, default='general')
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-submitted_at']
        verbose_name = 'Contact Message'
        verbose_name_plural = 'Contact Messages'

    def __str__(self):
        return f'{self.full_name} — {self.get_subject_display()}'
