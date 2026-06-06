from django.contrib import admin
from .models import ContactMessage


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'i_am', 'subject', 'is_read', 'submitted_at')
    list_filter = ('i_am', 'subject', 'is_read', 'submitted_at')
    list_editable = ('is_read',)
    search_fields = ('full_name', 'email', 'message')
    readonly_fields = ('submitted_at',)
