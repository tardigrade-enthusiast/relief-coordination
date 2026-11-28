from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.contrib import messages
from .models import ReliefEffort, UserProfile, Skill, VolunteerApplication
from .forms import ReliefEffortForm, VolunteerProfileForm, VolunteerApplicationForm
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

@login_required
def organization_dashboard(request):

    user_profile = get_object_or_404(UserProfile, user=request.user)
    if user_profile.user_type != 'organization':
        return redirect('homepage')

    form = ReliefEffortForm()
    all_tasks = ReliefEffort.objects.all()

    available_volunteers = UserProfile.objects.filter(user_type='volunteer',available=True).prefetch_related('skills')
    return render(request, "organization_dashboard.html", {
        "form": form,
        "all_tasks": all_tasks,
        "available_volunteers": available_volunteers
    })

@login_required
def edit_profile(request):

    profile = get_object_or_404(UserProfile, user=request.user, user_type='volunteer')
    if request.method == "POST":
        form = VolunteerProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('volunteer_dashboard')
    else:
        form = VolunteerProfileForm(instance=profile)
    return render(request, "edit_profile.html", {"form": form})

@login_required
def apply_for_effort(request):

    profile = get_object_or_404(UserProfile, user=request.user, user_type='volunteer')
    if request.method == "POST":
        form = VolunteerApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.volunteer = profile
            if not VolunteerApplication.objects.filter(
                volunteer=profile,
                relief_effort=application.relief_effort
            ).exists():
                application.save()
                messages.success(request, "Application submitted!")
            else:
                messages.error(request, "You have already applied.")
            return redirect('volunteer_dashboard')
    else:
        form = VolunteerApplicationForm()
    return render(request, "apply_for_effort.html", {"form": form})

@login_required
@require_POST
def toggle_availability(request):
    profile = get_object_or_404(UserProfile, user=request.user, user_type='volunteer')
    profile.available = not profile.available
    profile.save(update_fields=['available'])
    return redirect('volunteer_dashboard')
