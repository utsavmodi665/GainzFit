from django.shortcuts import render


def index(request):
    return render(request, 'page.html', {'title': 'Trainers', 'intro': 'Trainer profiles are being added.'})
