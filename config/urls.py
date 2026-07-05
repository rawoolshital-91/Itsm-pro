from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path(
        "admin/",
        admin.site.urls,
    ),
    path(
        "accounts/",
        include("accounts.urls"),
    ),
    path(
        "assets/",
        include("assets.urls"),
    ),
    path(
        "incidents/",
        include("incidents.urls"),
    ),
    path(
        "changes/",
        include("changes.urls"),
    ),
    path(
        "",
        include("dashboard.urls"),
    ),
]
