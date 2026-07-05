from django.db import models
from django.contrib.auth.models import User
from incidents.models import Problem


class ChangeRequest(models.Model):
    STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("APPROVED", "Approved"),
        ("REJECTED", "Rejected"),
        ("IMPLEMENTED", "Implemented"),
        ("CLOSED", "Closed"),
    ]

    RISK_CHOICES = [
        ("LOW", "Low"),
        ("MEDIUM", "Medium"),
        ("HIGH", "High"),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()

    problem = models.ForeignKey(
        Problem, on_delete=models.CASCADE, related_name="change_requests"
    )

    requested_by = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="requested_changes"
    )

    approved_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="approved_changes",
    )

    risk_level = models.CharField(max_length=20, choices=RISK_CHOICES, default="MEDIUM")

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="PENDING")

    scheduled_time = models.DateTimeField(null=True, blank=True)

    implemented_time = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
