from django.contrib import messages
from django.shortcuts import redirect, render
from .forms import MembershipEnquiryForm


def index(request):
    if request.method == 'POST':
        form = MembershipEnquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you. Your membership enquiry has been received.')
            return redirect('membership_enquiries:index')
    else:
        form = MembershipEnquiryForm()
    return render(request, 'membership_enquiries/index.html', {'form': form})
