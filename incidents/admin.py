from django.contrib import admin
from .models import Incident, Problem


@admin.register(Problem)
class ProblemAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "severity",
        "status",
        "created_at",
    )

    list_filter = (
        "severity",
        "status",
    )

    search_fields = (
        "title",
        "root_cause",
    )

    ordering = ("-created_at",)


@admin.register(Incident)
class IncidentAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "priority",
        "status",
        "created_at",
    )

    list_filter = (
        "priority",
        "status",
    )

    search_fields = (
        "title",
        "description",
    )

    ordering = ("-created_at",)
