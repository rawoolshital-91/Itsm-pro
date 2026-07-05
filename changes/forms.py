from django import forms
from .models import ChangeRequest


class ChangeRequestForm(forms.ModelForm):

    class Meta:

        model = ChangeRequest

        fields = [
            "title",
            "description",
            "problem",
            "risk_level",
            "status",
            "scheduled_time",
        ]

        widgets = {
            "scheduled_time": forms.DateTimeInput(attrs={"type": "datetime-local"}),
        }
