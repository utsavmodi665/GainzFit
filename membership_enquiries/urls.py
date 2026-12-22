from django.urls import path

from . import views

app_name = 'membership_enquiries'
urlpatterns = [path('', views.index, name='index')]
