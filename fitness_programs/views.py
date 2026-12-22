from django.shortcuts import render


def index(request):
    return render(request, 'page.html', {'title': 'Fitness programs', 'intro': 'Explore strength, conditioning, and group fitness programs. Program details will be added in the next development phase.'})
