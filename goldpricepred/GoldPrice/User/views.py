import math

from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import redirect, render

from .ml import predict_price
from .models import GoldPrice


def index(request):
    return render(request, "index.html")


def register(request):
    if request.user.is_authenticated:
        return redirect("data")
    if request.method == "POST":
        first = request.POST.get("fname", "").strip()
        last = request.POST.get("lname", "").strip()
        uname = request.POST.get("uname", "").strip()
        email = request.POST.get("email", "").strip()
        psw = request.POST.get("psw", "")
        psw1 = request.POST.get("psw1", "")

        error = None
        if not (first and uname and email and psw):
            error = "Please fill in all required fields."
        elif psw != psw1:
            error = "Passwords do not match."
        elif len(psw) < 6:
            error = "Password must be at least 6 characters."
        elif User.objects.filter(username=uname).exists():
            error = "That username is already taken."
        elif User.objects.filter(email=email).exists():
            error = "That email is already registered."

        if error:
            messages.error(request, error)
            return render(request, "register.html", {"form": request.POST})

        User.objects.create_user(
            first_name=first, last_name=last, email=email, username=uname, password=psw
        )
        messages.success(request, "Account created. Please sign in.")
        return redirect("login")
    return render(request, "register.html")


def login(request):
    if request.user.is_authenticated:
        return redirect("data")
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get("uname", "").strip(),
            password=request.POST.get("psw", ""),
        )
        if user is not None:
            auth_login(request, user)
            return redirect("data")
        messages.error(request, "Invalid username or password.")
    return render(request, "login.html")


def _parse_inputs(post):
    values = {}
    for key in ("spx", "uso", "slv", "eur"):
        raw = post.get(key, "").strip()
        try:
            number = float(raw)
        except ValueError:
            raise ValueError("Please enter numeric values in every field.")
        if not math.isfinite(number) or number <= 0:
            raise ValueError("Values must be positive numbers.")
        values[key] = number
    return values


@login_required(login_url="login")
def data(request):
    if request.method == "POST":
        try:
            v = _parse_inputs(request.POST)
        except ValueError as exc:
            messages.error(request, str(exc))
            return render(request, "data.html", {"form": request.POST})

        price = round(predict_price(v["spx"], v["uso"], v["slv"], v["eur"]), 2)
        GoldPrice.objects.create(
            SPX=v["spx"], USO=v["uso"], SLV=v["slv"], EUR_USD=v["eur"], GOLD=price
        )
        return render(request, "predict.html", {**v, "price": price})
    return render(request, "data.html")


def predict(request):
    return redirect("data")


def logout(request):
    auth_logout(request)
    return redirect("index")
