from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.views import View
from django.contrib import messages
# Create your views here.
def home(request):
    return render(request,'index.html')

class LoginView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('home')  # redirect if already logged in
        return render(request, 'login.html')

    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome {user.username}!")
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")
            return render(request, 'login.html')

# -----------------------------
# Logout View
# -----------------------------
class LogoutView(View):
    def get(self, request):
        logout(request)
        messages.success(request, "You have been logged out.")
        return redirect('login')        
