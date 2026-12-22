from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render


@staff_member_required
def index(request):
    return render(request, 'page.html', {'title': 'Staff dashboard', 'intro': 'Management tools will appear here.'})
