from django.shortcuts import render, redirect
from .models import ReliefEffort, UserProfile, Skill
from .forms import ReliefEffortForm
from django.db.models import Q


# Create your views here.
def homepage(request):
    return render(request, "homepage.html")

def volunteer_dashboard(request):
    if request.user.is_authenticated:
        try:
            user_profile = request.user.userprofile
        except UserProfile.DoesNotExist:
            user_profile = UserProfile.objects.filter(user__username='guest').first()
    else:
        user_profile = UserProfile.objects.filter(user__username='guest').first()


    user_skills = user_profile.skills.all()
    my_tasks = user_profile.assigned_efforts.all()

    available_tasks = ReliefEffort.objects.filter(
        Q(accept_all_skills=True) | Q(needed_skills__in=user_skills)
    ).exclude(assigned_volunteers=user_profile).distinct()

    return render(request, "volunteer_dashboard.html", {
        "user_skills": user_skills,
        "tasks": my_tasks,
        "available_tasks": available_tasks
    })

def create_relief_effort(request):
    user_profile = request.user.userprofile
    if user_profile.user_type != 'organization':
        return render(request, "error.html", {"message": "Only organizations can create relief efforts. Register today!"})
    if request.method == "POST": #ty to stackoverflow for the explanation of this vs get 🙏
        form = ReliefEffortForm(request.POST)
        if form.is_valid():
            relief_effort = form.save(commit=False)
            relief_effort.created_by = request.user
            relief_effort.save()
            form.save_m2m()  # This saves ManyToMany fields like needed_skills
            return redirect("organization_dashboard")
    else:
        form = ReliefEffortForm()
    return render(request, "organization_dashboard.html", {"form": form, "all_tasks": ReliefEffort.objects.all()})

def organization_dashboard(request):
    form = ReliefEffortForm()
    all_tasks = ReliefEffort.objects.all()

    return render(request, "organization_dashboard.html", {
        "form": form,
        "all_tasks": all_tasks
    })