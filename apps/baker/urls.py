from django.urls import path
from . import views

app_name = 'baker'

urlpatterns = [
    path('', views.baker_program, name='baker_program'),
]
