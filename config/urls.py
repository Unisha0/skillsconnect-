from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

admin.site.site_header = 'SkillsConnect Recruitment Admin'
admin.site.site_title = 'SkillsConnect Admin'
admin.site.index_title = 'Dashboard'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.core.urls')),
    path('jobs/', include('apps.jobs.urls')),
    path('industries/', include('apps.industries.urls')),
    path('faqs/', include('apps.faqs.urls')),
    path('for-employers/', include('apps.employers.urls')),
    path('for-candidates/', include('apps.candidates.urls')),
    path('baker-program/', include('apps.baker.urls')),
    path('contact/', include('apps.contact.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
