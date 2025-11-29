from django.db import models

# Create your models here.
class Skill(models.Model):
    name = models.CharField(max_length=200, unique=True)
    def __str__(self):
        return self.name 
    
class UserProfile(models.Model):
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