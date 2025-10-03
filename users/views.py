from django.contrib.auth import login, logout, authenticate
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test

from .forms import SignupForm
from .models import CustomUser

# -----------------------------
# Signup
# -----------------------------
def signup_view(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.role = "customer"  
            user.save()
            messages.success(request, f"Welcome aboard, {user.username}! 🎉")
            return redirect("login")
        else:
            messages.error(request, "Registration failed. Please check the form.")
    else:
        form = SignupForm()
    return render(request, "users/signup.html", {"form": form})

# -----------------------------
# Login / Logout
# -----------------------------

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            if user.is_superuser:
                return redirect("manager_dashboard")  
            return redirect("customer_dashboard")  
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "users/login.html")

def logout_view(request):
    logout(request)
    messages.info(request, "You’ve been logged out. See you soon! 👋")
    return redirect("login")

# -----------------------------
# Role Check Functions
# -----------------------------
def is_manager(user):
    return user.is_authenticated and (user.is_superuser or user.role.lower() == "manager")


def is_customer(user):
    return user.is_authenticated and user.role.lower() == "customer"

# -----------------------------
# Dashboards
# -----------------------------
@login_required
@user_passes_test(is_manager)
def manager_dashboard(request):
    return render(request, "users/manager_dashboard.html")

@login_required
@user_passes_test(is_customer)
def customer_dashboard(request):
    return render(request, "users/customer_dashboard.html")

# -----------------------------
# Redirect after login
# -----------------------------
@login_required
def redirect_after_login(request):
    if request.user.is_superuser or request.user.role.lower() == "manager":
        return redirect("manager_dashboard")
    return redirect("customer_dashboard")
