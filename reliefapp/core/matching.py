from django.shortcuts import render
from django.db import models
from .models import ReliefEffort, UserProfile, Skill

# for the volunteer dashboard, the reccomended opportunities
def recommended_opportunities(request):
    user = request.user
    user_profile = user.userprofile
    user_skills = user_profile.skills.all()

# this next part just lets us find the efforts that should b matched to the user
    possible_efforts = ReliefEffort.objects.filter(
        models.Q(accept_all_skills=True) |
        models.Q(needed_skills__in=user_skills)
    ).distinct()
    recommendationss = []
    for effort in possible_efforts:
        needed = list(effort.needed_skills.all())
        user_skills_list = list(user_skills)
        
        match_count = 0
        for skill in needed:
            if skill in user_skills_list:
                match_count += 1
        
        total_required = len(needed)

        recommendationss.append({
            "effort": effort,
            "match_count": match_count,
            "total_required": total_required,
            })

    return render(request, "recommended_opportunities.html", {
        "recommendations": recommendationss
    })

# ok so thiss part is for the dashboard of the organizationn
def org_skill_dashboard(request):
    efforts = ReliefEffort.objects.all()
    skills_data = []
    for effort in efforts:
        skill_info = []
        for skill in effort.needed_skills.all():
            count_all_vs = UserProfile.objects.filter(skills=skill).count()
            count_assigned_vs= effort.assigned_volunteers.filter(skills=skill).count()
            skill_info.append({
                "skill": skill,
                "available_volunteers": count_all_vs,
                "assigned_with_skill": count_assigned_vs,
            })

        skills_data.append({
            "effort": effort,
            "skills": skill_info,
        })

    return render(request, "org_skill_dashboard.html", {
        "skills_data": skills_data
    })