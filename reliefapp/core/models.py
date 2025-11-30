from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Skill(models.Model):
    name = models.CharField(max_length=200, unique=True)
    def __str__(self):
        return self.name 
    
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone_number = models.CharField(max_length=15)
    skills = models.ManyToManyField(Skill)
    def __str__(self):
        return self.name

class ReliefEffort(models.Model):
    title = models.CharField(max_length = 200)
    description = models.TextField()
    location = models.CharField(max_length = 200)
    needed_skills = models.ManyToManyField(Skill)
    amt_volunteers_needed = models.IntegerField(verbose_name='Amount of Volunteers Needed', blank=True, null=True)
    accept_all_skills = models.BooleanField(default=False)
    assigned_volunteers = models.ManyToManyField(UserProfile, blank=True, related_name='assigned_efforts')
    def __str__(self):
        return self.title
    @property # a built-in decorator used to define managed attributes within a class. It allows methods to be accessed 
    # like attributes, providing a "Pythonic" way to control how attributes are retrieved, set, and deleted.
    def remaining_slots(self):
        if self.amt_volunteers_needed is None:
            return None  # unlimited volunteers
        return max(0, self.amt_volunteers_needed - self.assigned_volunteers.count())
    @property
    def is_full(self):
        if self.amt_volunteers_needed is None:
            return False  # unlimited volunteers
        return self.assigned_volunteers.count() >= self.amt_volunteers_needed
    
    @property
    def skill_names(self):
        names = []
        for skill in self.needed_skills.all():
            names.append(skill.name)
        return names

