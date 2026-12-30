from django.shortcuts import render


def index(request):
    return render(request, 'page.html', {'title': 'Fitness programs', 'intro': 'Program details are being added.'})
