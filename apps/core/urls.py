from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('our-process/', views.process, name='process'),
    path('visa-support/', views.visa_support, name='visa_support'),
    path('success-stories/', views.success_stories, name='success_stories'),
]
