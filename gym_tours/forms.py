from django import forms
from core.validators import phone_validator
from .models import GymTourRequest

class GymTourRequestForm(forms.ModelForm):
    def clean_phone(self):
        phone = self.cleaned_data['phone']
        phone_validator(phone)
        return phone

    class Meta:
        model = GymTourRequest
        fields = ['name', 'email', 'phone', 'preferred_date', 'preferred_time', 'notes']
        widgets = {'preferred_date': forms.DateInput(attrs={'type': 'date'}), 'notes': forms.Textarea(attrs={'rows': 3})}

    def clean_preferred_date(self):
        from django.utils import timezone
        value = self.cleaned_data['preferred_date']
        if value < timezone.localdate():
            raise forms.ValidationError('Choose today or a future date.')
        return value
