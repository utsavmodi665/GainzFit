from django import forms
from core.validators import phone_validator
from .models import PersonalTrainingRequest

class PersonalTrainingRequestForm(forms.ModelForm):
    def clean_phone(self):
        phone = self.cleaned_data['phone']
        phone_validator(phone)
        return phone

    class Meta:
        model = PersonalTrainingRequest
        fields = ['name', 'email', 'phone', 'goal', 'preferred_time', 'message']
        widgets = {'message': forms.Textarea(attrs={'rows': 3})}
