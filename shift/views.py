from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login ,logout
from django.contrib import messages   # ✅ CORRECT IMPORT
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User


@login_required
def index_view(request):
    motel_name = request.session.get("motel_name", "Motel")

    return render(request, "shift/index.html", {
        "motel_name": motel_name
    })


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        motel_name = request.POST.get("motel_name")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            request.session["motel_name"] = motel_name
            return redirect("index")   # ✅ redirect to URL name
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "shift/login.html")


def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect("signup")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("signup")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect("signup")

        # 🔥 CREATE SUPERUSER
        user = User.objects.create_superuser(
            username=username,
            email=email,
            password=password1
        )

        # 🔐 AUTO LOGIN
        login(request, user)

        messages.success(request, "Superuser created successfully!")
        return redirect("index")

    return render(request, "shift/signup.html")

@login_required
def weekly_view(request):
    motel_name = request.session.get("motel_name", "Motel")

    return render(request, "shift/weekly.html", {
        "motel_name": motel_name
    })

@login_required
def monthly_view(request):
    motel_name = request.session.get("motel_name", "Motel")

    return render(request, "shift/monthly.html", {
        "motel_name": motel_name
    })

@login_required
def profile_view(request):
    motel_name = request.session.get("motel_name", "Motel")

    return render(request, "shift/profile.html", {
        "motel_name": motel_name
    })

@login_required
def logout_view(request):
    request.session.flush()  # 🔥 clears motel_name + user session
    logout(request)
    return redirect("login")