from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect


def login_view(request):

    if request.user.is_authenticated:
        return redirect("assets:device_list")

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password,
        )

        if user is not None:

            login(request, user)

            messages.success(request, f"Welcome {user.username}!")

            return redirect("assets:device_list")

        messages.error(request, "Invalid username or password.")

    return render(request, "accounts/login.html")


def logout_view(request):

    logout(request)

    messages.success(request, "You have been logged out.")

    return redirect("accounts:login")
