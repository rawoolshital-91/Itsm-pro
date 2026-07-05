from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ChangeRequestForm
from .models import ChangeRequest


@login_required
def change_list(request):

    changes = ChangeRequest.objects.all().order_by("-created_at")

    return render(
        request,
        "changes/change_list.html",
        {
            "changes": changes,
        },
    )


@login_required
def change_create(request):

    if request.method == "POST":

        form = ChangeRequestForm(request.POST)

        if form.is_valid():

            change = form.save(commit=False)

            change.requested_by = request.user

            change.save()

            messages.success(
                request,
                "Change Request created successfully.",
            )

            return redirect("changes:change_list")

    else:

        form = ChangeRequestForm()

    return render(
        request,
        "changes/change_form.html",
        {
            "form": form,
        },
    )


@login_required
def change_update(request, pk):

    change = get_object_or_404(
        ChangeRequest,
        pk=pk,
    )

    if request.method == "POST":

        form = ChangeRequestForm(
            request.POST,
            instance=change,
        )

        if form.is_valid():

            updated_change = form.save(commit=False)

            updated_change.requested_by = change.requested_by

            updated_change.save()

            messages.success(
                request,
                "Change Request updated successfully.",
            )

            return redirect("changes:change_list")

    else:

        form = ChangeRequestForm(
            instance=change,
        )

    return render(
        request,
        "changes/change_form.html",
        {
            "form": form,
        },
    )


@login_required
def change_delete(request, pk):

    change = get_object_or_404(
        ChangeRequest,
        pk=pk,
    )

    if request.method == "POST":

        change.delete()

        messages.success(
            request,
            "Change Request deleted successfully.",
        )

        return redirect("changes:change_list")

    return render(
        request,
        "changes/change_confirm_delete.html",
        {
            "change": change,
        },
    )
