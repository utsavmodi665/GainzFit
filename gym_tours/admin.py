from django.contrib import admin
from .models import GymTourRequest

@admin.register(GymTourRequest)
class GymTourRequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'preferred_date', 'preferred_time', 'created_at')
    search_fields = ('name', 'email', 'phone')
