from django.shortcuts import render
from django.contrib import messages
from .forms import RegisterForm

def home(request):
    return render(request, "booking/home.html")

def login_page(request):
    return render(request, "booking/login.html")

def register_page(request):
    return render(request, "booking/register.html")

def admin_login(request):
    return render(request, "booking/admin.html")


def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful! Please log in.")
            return redirect('login')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form})
