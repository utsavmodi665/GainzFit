from django.shortcuts import render


def index(request):
    return render(request, 'page.html', {'title': 'Membership enquiries', 'intro': 'Interested in joining GainzFit? Membership enquiry processing will be added in the next development phase.'})
