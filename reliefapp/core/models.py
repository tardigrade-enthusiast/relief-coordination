from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Skill(models.Model):
    name = models.CharField(max_length=200, unique=True)
    def __str__(self):
        return self.name 
    
class UserProfile(models.Model):
    USER_TYPES = (
        ('volunteer', 'Volunteer'),
        ('organization', 'Organization'),
    )
    PARISHES = [
    ("Hanover", "Hanover"),
    ("St. Elizabeth", "St. Elizabeth"),
    ("St. James", "St. James"),
    ("Trelawny", "Trelawny"),
    ("Westmoreland", "Westmoreland"),
    ("Clarendon", "Clarendon"),
    ("Manchester", "Manchester"),
    ("St. Ann", "St. Ann"),
    ("St. Catherine", "St. Catherine"),
    ("St. Mary", "St. Mary"),
    ("Kingston", "Kingston"),
    ("Portland", "Portland"),
    ("St. Andrew", "St. Andrew"),
    ("St. Thomas", "St. Thomas"), ]

    parish = models.CharField(max_length=30, choices=PARISHES, blank=True)
    available = models.BooleanField(default=False)
    user_type = models.CharField(max_length=20, choices=USER_TYPES)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone_number = models.CharField(max_length=15)
    skills = models.ManyToManyField(Skill)
    def __str__(self):
        return self.name

class ReliefEffort(models.Model):
    title = models.CharField(max_length = 200)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    description = models.TextField()
    location = models.CharField(max_length = 200)
    needed_skills = models.ManyToManyField(Skill)
    amt_volunteers_needed = models.IntegerField(verbose_name='Amount of Volunteers Needed', blank=True, null=True)
    accept_all_skills = models.BooleanField(default=False)
    assigned_volunteers = models.ManyToManyField(UserProfile, blank=True, related_name='assigned_efforts')

    STATUS_CHOICES = [
        ('OPEN', 'Open'),
        ('PARTIALLY_FILLED', 'Partially Filled'),
        ('FULL', 'Full'),
        ('CLOSED', 'Closed'),
        ('CANCELLED', 'Cancelled'),
    ]

    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='OPEN')
    applicants = models.ManyToManyField(UserProfile, blank=True, related_name='applied_efforts')
    
    def __str__(self):
        return self.title
    @property # a built-in decorator used to define managed attributes within a class. It allows methods to be accessed 
    # like attributes, providing a "Pythonic" way to control how attributes are retrieved, set, and deleted.
    def remaining_slots(self):
        if self.amt_volunteers_needed is None:
            return None 
        return max(0, self.amt_volunteers_needed - self.assigned_volunteers.count())
    @property
    def is_full(self):
        if self.amt_volunteers_needed is None:
            return False
        return self.assigned_volunteers.count() >= self.amt_volunteers_needed

    def sync_status(self):
        if self.status in ['CANCELLED', 'CLOSED']:
            return self.status

        assigned_count = self.assigned_volunteers.count()
        needed = self.amt_volunteers_needed

        if needed is not None and assigned_count >= needed:
            self.status = 'FULL'
        elif assigned_count > 0:
            self.status = 'PARTIALLY_FILLED'
        else:
            self.status = 'OPEN'

        self.save(update_fields=['status'])
        return self.status
    
    @property
    def skill_names(self):
        names = []
        for skill in self.needed_skills.all():
            names.append(skill.name)
        return names