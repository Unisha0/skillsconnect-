from django.contrib import admin
from .models import BakerApplication, BakerGraduate


@admin.register(BakerApplication)
class BakerApplicationAdmin(admin.ModelAdmin):
    list_display = (
        'full_name', 'email', 'phone', 'current_city',
        'prior_experience', 'availability', 'status', 'submitted_at'
    )
    list_filter = ('status', 'prior_experience', 'availability', 'submitted_at')
    list_editable = ('status',)
    search_fields = ('full_name', 'email', 'current_city')
    readonly_fields = ('submitted_at',)
    fieldsets = (
        ('Applicant', {'fields': ('full_name', 'email', 'phone', 'age', 'current_city')}),
        ('Experience', {'fields': ('prior_experience', 'experience_details')}),
        ('Application', {'fields': ('motivation', 'availability')}),
        ('Admin', {'fields': ('status', 'notes', 'submitted_at')}),
    )


@admin.register(BakerGraduate)
class BakerGraduateAdmin(admin.ModelAdmin):
    list_display = ('name', 'bakery_name', 'city', 'graduation_year', 'is_active', 'order')
    list_editable = ('is_active', 'order')
