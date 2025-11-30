from django.shortcuts import render
from .models import ReliefEffort, UserProfile
from django.shortcuts import render, get_object_or_404
from django.db.models import Q


# Create your views here.
def homepage(request):
    return render(request, "homepage.html")

def volunteer_dashboard(request):
    user = request.user
    user_profile = get_object_or_404(UserProfile, user=user)
    user_skills = user_profile.skills.all()
    my_tasks = user_profile.assigned_efforts.all()

    available_tasks = ReliefEffort.objects.filter(
        Q(accept_all_skills=True) | Q(needed_skills__in=user_skills)
    ).exclude(assigned_volunteers=user_profile).distinct()

    return render(request, "volunteer_dashboard.html", {
        "user_skills": user_skills,
        "tasks": my_tasks,
        "available tasks": available_tasks
    })


def organization_dashboard(request):
    all_tasks = ReliefEffort.objects.all()

    return render(request, "organization_dashboard.html", {
        "all_tasks": all_tasks
    })