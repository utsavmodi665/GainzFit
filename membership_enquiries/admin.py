from django.contrib import admin
from .models import MembershipEnquiry

@admin.register(MembershipEnquiry)
class MembershipEnquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'membership_interest', 'created_at')
    search_fields = ('name', 'email', 'phone')
    readonly_fields = ('created_at',)
