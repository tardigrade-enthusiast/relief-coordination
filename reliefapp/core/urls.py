from django.urls import path
from . import views

urlpatterns = [
    path("", views.homepage, name="homepage"),
    path("volunteer/", views.volunteer_dashboard, name="volunteer_dashboard"),
    path("org/", views.organization_dashboard, name="organization_dashboard"),
    path("org/create/", views.create_relief_effort, name="create_relief_effort"),
    path("volunteer/edit-profile/", views.edit_profile, name="edit_profile"),
    path("volunteer/toggle-availability/", views.toggle_availability, name="toggle_availability"),
]
