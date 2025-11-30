from django.urls import path
from . import views

urlpatterns = [
    path("", views.homepage, name="homepage"),
    path("volunteer/", views.volunteer_dashboard, name="volunteer_dashboard"),
    path("org/", views.organization_dashboard, name="organization_dashboard"),
]
