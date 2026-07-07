from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
import re

from job_qwick.models import profile


# ── Landing Page ──────────────────────────────────────────────
def index(request):
    return render(request, "index.html")


# ── Home ──────────────────────────────────────────────────────
@login_required(login_url="login")
def home(request):
    return render(request, "home.html")


# ── Jobs & Companies ──────────────────────────────────────────
@login_required(login_url="login")
def comp(request):
    return render(request, "comp.html")


# ── CV Builder ────────────────────────────────────────────────
@login_required(login_url="login")
def cv(request):
    return render(request, "cv.html")


# ── Sign Up ───────────────────────────────────────────────────
def sign_up(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        name     = request.POST.get("name", "").strip()
        email    = request.POST.get("email", "").strip()
        mobile   = request.POST.get("mobile", "").strip()
        password = request.POST.get("password", "")
        confirm  = request.POST.get("confirm_password", "")

        # Validations
        if not name or not email or not mobile or not password:
            messages.error(request, "All fields are required.")
            return render(request, "sign_up.html")

        if password != confirm:
            messages.error(request, "Passwords do not match.")
            return render(request, "sign_up.html")

        if len(password) < 8:
            messages.error(request, "Password must be at least 8 characters.")
            return render(request, "sign_up.html")

        if not re.search(r'[^A-Za-z0-9]', password):
            messages.error(request, "Password must contain at least 1 special character.")
            return render(request, "sign_up.html")

        if not re.match(r'^[6-9]\d{9}$', mobile):
            messages.error(request, "Enter a valid 10-digit mobile number.")
            return render(request, "sign_up.html")

        if User.objects.filter(username=email).exists():
            messages.error(request, "An account with this email already exists.")
            return render(request, "sign_up.html")

        # Create user
        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=name,
        )

        # Auto login after signup
        auth_login(request, user)
        messages.success(request, "Account created! Please complete your profile.")
        return redirect("profile")

    return render(request, "sign_up.html")


# ── Login ─────────────────────────────────────────────────────
def login(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        email    = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")

        if not email or not password:
            messages.error(request, "Please fill in all fields.")
            return render(request, "login.html")

        user = authenticate(request, username=email, password=password)

        if user is not None:
            auth_login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Invalid email or password.")
            return render(request, "login.html")

    return render(request, "login.html")


# ── Logout ────────────────────────────────────────────────────
def logout_view(request):
    auth_logout(request)
    return redirect("login")


# ── Profile ───────────────────────────────────────────────────
@login_required(login_url="login")
def profile_view(request):
    user_profile, created = profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        user_profile.full_name = request.POST.get("full_name", "").strip()

        # Keep navbar name synced with profile full name
        request.user.first_name = user_profile.full_name
        request.user.save(update_fields=["first_name"])

        user_profile.job_title     = request.POST.get("job_title", "").strip()
        user_profile.qualification = request.POST.get("qualification", "").strip()
        user_profile.job_level     = request.POST.get("job_level", "").strip()
        user_profile.ideal_role    = request.POST.get("ideal_role", "").strip()
        user_profile.skills        = request.POST.get("skills", "").strip()

        if "profile_pic" in request.FILES:
            user_profile.profile_pic = request.FILES["profile_pic"]

        if "cv_file" in request.FILES:
            user_profile.cv_file = request.FILES["cv_file"]

        user_profile.save()
        messages.success(request, "Profile updated!")
        return redirect("profile")

    return render(request, "profile.html", {"profile": user_profile})