from django.contrib import admin
from .models import SiteSettings, Testimonial, PartnerLogo


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Stats (shown on homepage)', {
            'fields': ('workers_placed', 'employer_partners', 'years_experience', 'visa_success_rate')
        }),
        ('Brand', {
            'fields': ('tagline',)
        }),
        ('Contact Information', {
            'fields': ('phone', 'email', 'address')
        }),
        ('Social Media', {
            'fields': ('facebook_url', 'instagram_url', 'linkedin_url')
        }),
        ('Legal', {
            'fields': ('acknowledgement_of_country',)
        }),
    )

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('name', 'person_type', 'industry', 'is_featured', 'is_active', 'order')
    list_filter = ('person_type', 'industry', 'is_featured', 'is_active')
    list_editable = ('is_featured', 'is_active', 'order')
    search_fields = ('name', 'role_or_business', 'quote')
    fieldsets = (
        ('Person Details', {
            'fields': ('name', 'person_type', 'photo', 'role_or_business', 'city', 'source_country')
        }),
        ('Content', {
            'fields': ('industry', 'quote', 'visa_used', 'workers_hired')
        }),
        ('Display', {
            'fields': ('is_featured', 'is_active', 'order')
        }),
    )


@admin.register(PartnerLogo)
class PartnerLogoAdmin(admin.ModelAdmin):
    list_display = ('name', 'website', 'order', 'is_active')
    list_editable = ('order', 'is_active')
