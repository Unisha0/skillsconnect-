from django.contrib import admin
from .models import Industry, IndustryRole


class IndustryRoleInline(admin.TabularInline):
    model = IndustryRole
    extra = 3
    fields = ('title', 'order')


@admin.register(Industry)
class IndustryAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_featured', 'is_active', 'order')
    list_editable = ('is_featured', 'is_active', 'order')
    prepopulated_fields = {'slug': ('name',)}
    inlines = [IndustryRoleInline]
    fieldsets = (
        ('Industry Info', {
            'fields': ('name', 'slug', 'icon', 'headline', 'body')
        }),
        ('Call to Action', {
            'fields': ('cta_text', 'cta_url')
        }),
        ('Display', {
            'fields': ('is_featured', 'is_active', 'order')
        }),
    )
