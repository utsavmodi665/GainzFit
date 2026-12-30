from django import forms
from core.validators import phone_validator
from .models import MembershipEnquiry


class MembershipEnquiryForm(forms.ModelForm):
    def clean_phone(self):
        phone = self.cleaned_data['phone']
        phone_validator(phone)
        return phone

    class Meta:
        model = MembershipEnquiry
        fields = ['name', 'email', 'phone', 'membership_interest', 'message']
        widgets = {'message': forms.Textarea(attrs={'rows': 4})}
