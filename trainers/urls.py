from django.urls import path

from . import views

app_name = 'trainers'
urlpatterns = [path('', views.index, name='index')]
