from django.shortcuts import render, redirect
from .models import *
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from recipes.views import *
from django.contrib import messages

# Create your views here.
def login_page(request):
    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        if not User.objects.filter(username = username).exists():
            return redirect(login_page)
        
        user = authenticate(request, username = username, password = password)
        
        if user is None:

            return redirect(login_page)
        else:
            login(request, user)
            return redirect('recipes')

    return render(request, "login_page.html")


def register_page(request):

    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        age = request.POST.get("age")
        email = request.POST.get("email")
        password = request.POST.get("password")
        username = request.POST.get("username")

        if User.objects.filter(username = username).exists():
            messages.warning(request, "Username already taken")
            return redirect(register_page)


        user = User.objects.create_user(
            first_name = first_name,
            last_name = last_name,
            email = email,
            username = username,
            password = password
            )
        
        Auth.objects.create(
            user = user,
            age = age
        )
        messages.success(request, "Profile Created Successfully.")
        return redirect('login_page')   
    return render(request, "register_page.html")

def logout_page(request):
    logout(request)
    return redirect('login_page')

def home(request):
    # user = user
    return render(request, "recipe.html")