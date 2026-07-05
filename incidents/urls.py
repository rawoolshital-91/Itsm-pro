from django.urls import path
from . import views

app_name = "incidents"

urlpatterns = [
    path(
        "",
        views.incident_list,
        name="incident_list",
    ),
    path(
        "add/",
        views.incident_create,
        name="incident_create",
    ),
    path(
        "<int:pk>/edit/",
        views.incident_update,
        name="incident_update",
    ),
    path(
        "<int:pk>/delete/",
        views.incident_delete,
        name="incident_delete",
    ),
]
