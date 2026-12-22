from django.shortcuts import render


def index(request):
    return render(request, 'page.html', {'title': 'Gym tours', 'intro': 'Visit GainzFit and explore the facilities. Tour booking will be added in the next development phase.'})
