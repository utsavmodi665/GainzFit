from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def index(request):
    return render(request, 'page.html', {'title': 'Member area', 'intro': 'Your membership details will appear here.'})
