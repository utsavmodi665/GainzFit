from django.contrib import admin
from .models import PersonalTrainingRequest

@admin.register(PersonalTrainingRequest)
class PersonalTrainingRequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'goal', 'created_at')
    search_fields = ('name', 'email', 'phone')
