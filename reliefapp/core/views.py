from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q, Count, F
from .models import ReliefEffort, UserProfile
from .forms import ReliefEffortForm
from django.contrib import messages


def homepage(request):
    return render(request, "homepage.html")


def volunteer_dashboard(request):
    if request.user.is_authenticated:
        user_profile = UserProfile.objects.filter(user=request.user).first()
    else:
        user_profile = UserProfile.objects.filter(user__username='guest').first()

    if not user_profile:
        return render(request, "error.html", {
            "message": "Please register or log in to access the volunteer dashboard."
        })

    user_skills = user_profile.skills.all()
    my_tasks = user_profile.assigned_efforts.all()

    available_tasks = ReliefEffort.objects.filter(
        Q(accept_all_skills=True) | Q(needed_skills__in=user_skills),
        status__in=['OPEN', 'PARTIALLY_FILLED']
    ).annotate(
        assigned_count=Count('assigned_volunteers')
    ).filter(
        Q(amt_volunteers_needed__isnull=True) |
        Q(assigned_count__lt=F('amt_volunteers_needed'))
    ).exclude(
        assigned_volunteers=user_profile
    ).exclude(
        applicants=user_profile
    ).distinct()

    location = request.GET.get('location')

    if location:
        available_tasks = available_tasks.filter(location__icontains=location)

    return render(request, "volunteer_dashboard.html", {
        "user_skills": user_skills,
        "tasks": my_tasks,
        "available_tasks": available_tasks,
    })


@login_required
def create_relief_effort(request):
    user_profile = UserProfile.objects.filter(user=request.user).first()

    if not user_profile:
        return render(request, "error.html", {
            "message": "Please complete your registration first."
        })

    if user_profile.user_type != 'organization':
        return render(request, "error.html", {
            "message": "Only organizations can create relief efforts."
        })

    if request.method == "POST": #ty to stackoverflow for the explanation of this vs get 🙏
        form = ReliefEffortForm(request.POST)

        if form.is_valid():
            relief_effort = form.save(commit=False)
            relief_effort.created_by = request.user
            relief_effort.save()
            form.save_m2m()
            return redirect("organization_dashboard")
    else:
        form = ReliefEffortForm()

    return render(request, "organization_dashboard.html", {
        "form": form,
        "all_tasks": ReliefEffort.objects.filter(created_by=request.user)
    })


@login_required
def organization_dashboard(request):
    user_profile = UserProfile.objects.filter(user=request.user).first()

    if not user_profile:
        return render(request, "error.html", {
            "message": "Please complete your registration before accessing the organization dashboard."
        })

    if user_profile.user_type != 'organization':
        return render(request, "error.html", {
            "message": "Only organizations can access this dashboard."
        })

    all_tasks = ReliefEffort.objects.filter(created_by=request.user)

    status = request.GET.get('status')

    if status:
        all_tasks = all_tasks.filter(status=status)

    form = ReliefEffortForm()

    return render(request, "organization_dashboard.html", {
        "form": form,
        "all_tasks": all_tasks,
        "statuses": ReliefEffort.STATUS_CHOICES,
    })


@login_required
def edit_relief_effort(request, effort_id):
    effort = get_object_or_404(
        ReliefEffort,
        id=effort_id,
        created_by=request.user
    )

    if request.method == "POST":
        form = ReliefEffortForm(request.POST, instance=effort)

        if form.is_valid():
            form.save()
            return redirect("organization_dashboard")
    else:
        form = ReliefEffortForm(instance=effort)

    return render(request, "edit_relief_effort.html", {
        "form": form,
        "effort": effort,
    })


@login_required
def update_task_status(request, effort_id, action):
    effort = get_object_or_404(
        ReliefEffort,
        id=effort_id,
        created_by=request.user
    )

    if request.method == "POST":
        if action == 'close':
            effort.status = 'CLOSED'
        elif action == 'cancel':
            effort.status = 'CANCELLED'

        effort.save()

    return redirect("organization_dashboard")


@login_required
def apply_for_effort(request, effort_id):
    if request.method == "POST":
        user_profile = request.user.userprofile

        if user_profile.user_type != 'volunteer':
            messages.error(request, "Only volunteers can apply for relief efforts.")
            return redirect("volunteer_dashboard")

        effort = get_object_or_404(
            ReliefEffort,
            id=effort_id,
            status__in=['OPEN', 'PARTIALLY_FILLED']
        )

        if effort.is_full:
            messages.error(request, "Sorry, this task is already full.")

        elif effort.applicants.filter(id=user_profile.id).exists():
            messages.info(request, "You have already applied for this task.")

        elif effort.assigned_volunteers.filter(id=user_profile.id).exists():
            messages.info(request, "You are already assigned to this task.")

        else:
            effort.applicants.add(user_profile)
            messages.success(request, "Your application was submitted successfully!")

    return redirect("volunteer_dashboard")


@login_required
def view_applicants(request, effort_id):
    effort = get_object_or_404(
        ReliefEffort,
        id=effort_id,
        created_by=request.user
    )

    applicants = effort.applicants.all()

    return render(request, "applicants.html", {
        "effort": effort,
        "applicants": applicants,
    })