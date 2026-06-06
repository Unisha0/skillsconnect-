from django.urls import path
from . import views

app_name = 'candidates'

urlpatterns = [
    path('', views.for_candidates, name='for_candidates'),
]
