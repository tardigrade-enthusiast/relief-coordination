from django import forms
from .models import ReliefEffort

class ReliefEffortForm(forms.ModelForm):
    start_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        required=True
    )

    end_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        required=True
    )

    class Meta:
        model = ReliefEffort
        fields = [
            'title',
            'description',
            'location',
            'needed_skills',
            'amt_volunteers_needed',
            'accept_all_skills',
            'start_date',
            'end_date'
        ]

    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')

        if start_date and end_date and end_date < start_date:
            raise forms.ValidationError("End date cannot be before start date.")

        return cleaned_data

#  title = models.CharField(max_length = 200)
 # created_by = models.ForeignKey(User, on_delete=models.CASCADE) NOT INCLUDED
  # description = models.TextField()
    # location = models.CharField(max_length = 200)
     # needed_skills = models.ManyToManyField(Skill)
    # amt_volunteers_needed = models.IntegerField(verbose_name='Amount of Volunteers Needed', blank=True, null=True)
  # accept_all_skills = models.BooleanField(default=False)
 # assigned_volunteers = models.ManyToManyField(UserProfile, blank=True, related_name='assigned_efforts')