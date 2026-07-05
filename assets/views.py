from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Device
from .forms import DeviceForm


@login_required
def device_list(request):
    devices = Device.objects.all().order_by("hostname")

    context = {
        "devices": devices,
    }

    return render(request, "assets/device_list.html", context)


@login_required
def device_create(request):

    if request.method == "POST":

        form = DeviceForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(request, "Device created successfully.")

            return redirect("assets:device_list")

    else:

        form = DeviceForm()

    return render(request, "assets/device_form.html", {"form": form})


@login_required
def device_update(request, pk):

    device = get_object_or_404(Device, pk=pk)

    if request.method == "POST":

        form = DeviceForm(request.POST, instance=device)

        if form.is_valid():

            form.save()

            messages.success(request, "Device updated successfully.")

            return redirect("assets:device_list")

    else:

        form = DeviceForm(instance=device)

    return render(request, "assets/device_form.html", {"form": form})


@login_required
def device_delete(request, pk):

    device = get_object_or_404(Device, pk=pk)

    if request.method == "POST":

        device.delete()

        messages.success(request, "Device deleted successfully.")

        return redirect("assets:device_list")

    return render(request, "assets/device_confirm_delete.html", {"device": device})
