from django.urls import path
from . import views

app_name = 'core'
urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('facilities/', views.facilities, name='facilities'),
    path('coaching/', views.coaching, name='coaching'),
    path('contact/', views.contact, name='contact'),
]
