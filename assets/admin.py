from django.contrib import admin
from .models import Device


@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    list_display = (
        "hostname",
        "ip_address",
        "vendor",
        "model",
        "location",
        "status",
    )

    list_filter = (
        "status",
        "vendor",
    )

    search_fields = (
        "hostname",
        "ip_address",
        "vendor",
        "location",
    )

    ordering = ("hostname",)
