from django import forms
from .models import Device


class DeviceForm(forms.ModelForm):
    class Meta:
        model = Device
        fields = [
            "hostname",
            "ip_address",
            "vendor",
            "model",
            "location",
            "status",
        ]
