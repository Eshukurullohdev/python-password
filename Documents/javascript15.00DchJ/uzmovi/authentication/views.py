from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout, get_user_model
from django.contrib import messages
from django.contrib.auth.models import User
# Create your views here.
def register(request):  
    if request.method == "POST":
        
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        
        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect("register")
        
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return redirect("register")
        
        user = User.objects.create_user(email=email, username=username, password=password)
        user.save()
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            messages.success(request, "Registration successful. You are now logged in.")
            return redirect("home") 
        messages.error(request, "Registration failed. Please try again.")
    return render(request, "register.html")