from django import forms
from .models import ReliefEffort, UserProfile, VolunteerApplication

class ReliefEffortForm(forms.ModelForm):
    class Meta:
        model = ReliefEffort
        fields = ['title', 'description', 'location', 'needed_skills', 'amt_volunteers_needed', 'accept_all_skills']

class VolunteerProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ["name", "email", "phone_number", "skills", "parish"]

class VolunteerApplicationForm(forms.ModelForm):
    class Meta:
        model = VolunteerApplication
        fields = ["relief_effort"]
#  title = models.CharField(max_length = 200)
 # created_by = models.ForeignKey(User, on_delete=models.CASCADE) NOT INCLUDED
  # description = models.TextField()
    # location = models.CharField(max_length = 200)
     # needed_skills = models.ManyToManyField(Skill)
    # amt_volunteers_needed = models.IntegerField(verbose_name='Amount of Volunteers Needed', blank=True, null=True)
  # accept_all_skills = models.BooleanField(default=False)
 # assigned_volunteers = models.ManyToManyField(UserProfile, blank=True, related_name='assigned_efforts')
