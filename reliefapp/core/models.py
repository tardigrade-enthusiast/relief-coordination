from django.db import models

# Create your models here.
class Skill(models.Model):
    first_aid = models.TextField()
    xtreme_physical_labour = models.TextField()
    Search_and_rescue = models.TextField()
    Shelter_and_accommodation = models.TextField()
    Food_and_water_distribution = models.TextField()
    Psychological = models.TextField()
    Transportation = models.TextField()
    Education_support = models.TextField()

class UserProfile(models.Model):
    name = models.TextField()
    email = models.TextField()
    phone_number = models.TextField()
    skills = models.ManyToManyField(Skill)

class Relief_Effort(models.Model):
    title = models.TextField()
    description = models.TextField()
    location = models.TextField()
    required_skills = models.ManyToManyField(Skill)