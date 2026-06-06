from django.urls import path
from . import views

app_name = 'employers'

urlpatterns = [
    path('', views.for_employers, name='for_employers'),
]
