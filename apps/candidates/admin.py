from django.contrib import admin
from .models import CandidateRegistration


@admin.register(CandidateRegistration)
class CandidateRegistrationAdmin(admin.ModelAdmin):
    list_display = (
        'full_name', 'email', 'current_country', 'industry',
        'years_experience', 'visa_status', 'status', 'submitted_at'
    )
    list_filter = ('status', 'industry', 'visa_status', 'current_country', 'submitted_at')
    list_editable = ('status',)
    search_fields = ('full_name', 'email', 'current_country', 'industry')
    readonly_fields = ('submitted_at',)
