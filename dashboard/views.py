from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from assets.models import Device
from incidents.models import Incident
from changes.models import ChangeRequest


@login_required
def dashboard(request):

    total_assets = Device.objects.count()

    open_incidents = Incident.objects.filter(status="OPEN").count()

    pending_changes = ChangeRequest.objects.filter(status="PENDING").count()

    context = {
        "total_assets": total_assets,
        "open_incidents": open_incidents,
        "pending_changes": pending_changes,
    }

    return render(
        request,
        "dashboard/dashboard.html",
        context,
    )
