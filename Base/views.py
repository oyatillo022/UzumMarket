from django.shortcuts import render
from .models import AddThings

# Create your views here.


def Home(request):
    add = AddThings.objects.all()
    return render(request, "index.html", {
        "add":add
    })


def Navigation(request):
    return render(request, "navigation.html")

def Footer(request):
    return render(request, "footer.html")