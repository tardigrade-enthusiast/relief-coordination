from django.urls import path
from . import views

urlpatterns = [
    path("", views.homepage, name="homepage"),

    path("volunteer/", views.volunteer_dashboard, name="volunteer_dashboard"),
    path("org/", views.organization_dashboard, name="organization_dashboard"),

    path("org/create/", views.create_relief_effort, name="create_relief_effort"),

    path("org/edit/<int:effort_id>/", views.edit_relief_effort, name="edit_relief_effort"),

    path("org/<int:effort_id>/close/", views.update_task_status, {'action': 'close'}, name="close_effort"),
    path("org/<int:effort_id>/cancel/", views.update_task_status, {'action': 'cancel'}, name="cancel_effort"),

    path("org/<int:effort_id>/applicants/", views.view_applicants, name="view_applicants"),

    path("volunteer/apply/<int:effort_id>/", views.apply_for_effort, name="apply_for_effort"),
]