from django.urls import path

from . import views

app_name = 'gym_tours'
urlpatterns = [path('', views.index, name='index')]
