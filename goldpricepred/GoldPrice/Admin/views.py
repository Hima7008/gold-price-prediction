from django.conf import settings
from django.contrib import messages
from django.shortcuts import redirect, render
from django.db.models import Avg, Max, Min

from User.models import GoldPrice

SESSION_KEY = "is_admin"


def login(request):
    if request.session.get(SESSION_KEY):
        return redirect("adminhome")
    if request.method == "POST":
        usid = request.POST.get("username", "")
        pswd = request.POST.get("password", "")
        if usid == settings.ADMIN_USERNAME and pswd == settings.ADMIN_PASSWORD:
            request.session[SESSION_KEY] = True
            return redirect("adminhome")
        messages.error(request, "Invalid admin credentials.")
    return render(request, "adminlogin.html")


def adminhome(request):
    if not request.session.get(SESSION_KEY):
        return redirect("adminlogin")
    gold = GoldPrice.objects.order_by("-id")
    stats = gold.aggregate(avg=Avg("GOLD"), high=Max("GOLD"), low=Min("GOLD"))
    return render(request, "adminhome.html", {"gold": gold, "stats": stats, "count": gold.count()})


def logout(request):
    request.session.pop(SESSION_KEY, None)
    return redirect("adminlogin")
