from django.shortcuts import render


def home(request):
    return render(request, 'core/home.html')


def about(request):
    return render(request, 'core/about.html')


def facilities(request):
    return render(request, 'core/facilities.html')


def coaching(request):
    return render(request, 'core/coaching.html')


def contact(request):
    return render(request, 'core/contact.html')
