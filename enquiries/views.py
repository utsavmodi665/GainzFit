from django.shortcuts import render


def index(request):
    return render(request, 'page.html', {'title': 'Membership enquiries', 'intro': 'The enquiry form is coming soon.'})
