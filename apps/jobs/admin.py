from django.contrib import admin
from .models import JobCategory, Job, JobApplication


@admin.register(JobCategory)
class JobCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_featured', 'order')
    list_editable = ('is_featured', 'order')
    prepopulated_fields = {'slug': ('name',)}


class JobApplicationInline(admin.TabularInline):
    model = JobApplication
    extra = 0
    readonly_fields = ('full_name', 'email', 'phone', 'current_country', 'cv', 'applied_at')
    fields = ('full_name', 'email', 'phone', 'current_country', 'cv', 'status', 'applied_at')
    can_delete = False


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = (
        'title', 'category', 'location', 'job_type',
        'visa_sponsorship', 'is_featured', 'is_active', 'posted_date', 'views_count'
    )
    list_filter = ('category', 'location', 'job_type', 'visa_sponsorship', 'is_featured', 'is_active')
    list_editable = ('is_featured', 'is_active')
    search_fields = ('title', 'description', 'company')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('posted_date', 'views_count')
    inlines = [JobApplicationInline]
    fieldsets = (
        ('Job Details', {
            'fields': ('title', 'slug', 'category', 'description', 'requirements', 'responsibilities')
        }),
        ('Employer', {
            'fields': ('company', 'is_confidential')
        }),
        ('Location & Type', {
            'fields': ('location', 'job_type', 'salary_min', 'salary_max', 'salary_display')
        }),
        ('Visa', {
            'fields': ('visa_sponsorship',)
        }),
        ('Visibility', {
            'fields': ('is_featured', 'is_active', 'expiry_date')
        }),
        ('Stats', {
            'fields': ('posted_date', 'views_count'),
            'classes': ('collapse',)
        }),
    )


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'job', 'email', 'current_country', 'status', 'applied_at')
    list_filter = ('status', 'job__category', 'applied_at')
    list_editable = ('status',)
    search_fields = ('full_name', 'email', 'job__title')
    readonly_fields = ('applied_at',)
