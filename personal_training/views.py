from django.contrib import messages
from django.shortcuts import redirect, render
from .forms import PersonalTrainingRequestForm


def index(request):
    if request.method == 'POST':
        form = PersonalTrainingRequestForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your personal training request has been received.')
            return redirect('personal_training:index')
    else:
        form = PersonalTrainingRequestForm()
    return render(request, 'personal_training/index.html', {'form': form})
