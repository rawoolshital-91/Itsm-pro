from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import IncidentForm
from .models import Incident


@login_required
def incident_list(request):

    incidents = Incident.objects.all().order_by("-created_at")

    return render(
        request,
        "incidents/incident_list.html",
        {
            "incidents": incidents,
        },
    )


@login_required
def incident_create(request):

    if request.method == "POST":

        form = IncidentForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Incident created successfully.",
            )

            return redirect("incidents:incident_list")

    else:

        form = IncidentForm()

    return render(
        request,
        "incidents/incident_form.html",
        {
            "form": form,
        },
    )


@login_required
def incident_update(request, pk):

    incident = get_object_or_404(
        Incident,
        pk=pk,
    )

    if request.method == "POST":

        form = IncidentForm(
            request.POST,
            instance=incident,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Incident updated successfully.",
            )

            return redirect("incidents:incident_list")

    else:

        form = IncidentForm(
            instance=incident,
        )

    return render(
        request,
        "incidents/incident_form.html",
        {
            "form": form,
        },
    )


@login_required
def incident_delete(request, pk):

    incident = get_object_or_404(
        Incident,
        pk=pk,
    )

    if request.method == "POST":

        incident.delete()

        messages.success(
            request,
            "Incident deleted successfully.",
        )

        return redirect("incidents:incident_list")

    return render(
        request,
        "incidents/incident_confirm_delete.html",
        {
            "incident": incident,
        },
    )
