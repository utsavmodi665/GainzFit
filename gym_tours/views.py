from django.contrib import messages
from django.shortcuts import redirect, render
from .forms import GymTourRequestForm


def index(request):
    if request.method == 'POST':
        form = GymTourRequestForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your gym tour request has been received. The team can confirm the time with you.')
            return redirect('gym_tours:index')
    else:
        form = GymTourRequestForm()
    return render(request, 'gym_tours/index.html', {'form': form})
