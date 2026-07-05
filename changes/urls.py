from django.urls import path
from . import views

app_name = "changes"

urlpatterns = [
    path(
        "",
        views.change_list,
        name="change_list",
    ),
    path(
        "add/",
        views.change_create,
        name="change_create",
    ),
    path(
        "<int:pk>/edit/",
        views.change_update,
        name="change_update",
    ),
    path(
        "<int:pk>/delete/",
        views.change_delete,
        name="change_delete",
    ),
]
