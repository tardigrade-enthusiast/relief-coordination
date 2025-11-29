from django.contrib import admin
from .models import Skill, UserProfile, ReliefEffort

# Register your models here.

admin.site.register(Skill)
admin.site.register(UserProfile)
admin.site.register(ReliefEffort)