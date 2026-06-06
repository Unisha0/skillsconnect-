from django.contrib import admin
from .models import EmployerInquiry


@admin.register(EmployerInquiry)
class EmployerInquiryAdmin(admin.ModelAdmin):
    list_display = (
        'business_name', 'contact_person', 'email', 'industry',
        'role_needed', 'number_of_workers', 'visa_required', 'status', 'submitted_at'
    )
    list_filter = ('status', 'industry', 'visa_required', 'submitted_at')
    list_editable = ('status',)
    search_fields = ('business_name', 'contact_person', 'email', 'role_needed')
    readonly_fields = ('submitted_at',)
