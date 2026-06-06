from django.db import models
from django.utils.text import slugify


class Industry(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    headline = models.CharField(max_length=250)
    body = models.TextField()
    icon = models.CharField(max_length=60, blank=True, help_text='Emoji or icon class')
    cta_text = models.CharField(max_length=80, default='Hire Now')
    cta_url = models.CharField(max_length=200, default='/for-employers/')
    is_featured = models.BooleanField(default=False, help_text='Bakery is featured (gold highlight)')
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'Industry'
        verbose_name_plural = 'Industries'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class IndustryRole(models.Model):
    industry = models.ForeignKey(Industry, on_delete=models.CASCADE, related_name='roles')
    title = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name = 'Industry Role'
        verbose_name_plural = 'Industry Roles'

    def __str__(self):
        return f'{self.industry.name} — {self.title}'
