from django.contrib import admin
from .models import ChangeRequest


@admin.register(ChangeRequest)
class ChangeRequestAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "problem",
        "risk_level",
        "status",
        "requested_by",
        "approved_by",
        "scheduled_time",
    )

    list_filter = (
        "risk_level",
        "status",
    )

    search_fields = (
        "title",
        "description",
    )

    autocomplete_fields = (
        "problem",
        "requested_by",
        "approved_by",
    )

    ordering = ("-created_at",)
