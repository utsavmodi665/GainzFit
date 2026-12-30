from django.shortcuts import render


def index(request):
    programs = [
        {'name': 'Strength Training', 'level': 'All levels', 'description': 'Build foundational strength with progressive resistance training and coaching on safe exercise technique.'},
        {'name': 'Cardio & Conditioning', 'level': 'All levels', 'description': 'Improve stamina with adaptable cardio sessions and full-body conditioning.'},
        {'name': 'Functional Fitness', 'level': 'Beginner to intermediate', 'description': 'Develop balance, mobility, coordination and strength for everyday movement.'},
        {'name': 'Group Fitness', 'level': 'All levels', 'description': 'Train alongside others in instructor-led sessions. Ask the team for the current timetable.'},
    ]
    return render(request, 'fitness_programs/index.html', {'programs': programs})
