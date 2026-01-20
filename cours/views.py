from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages


def login_view(request):
    if request.method == 'POST':
        return redirect('/home/')   # 🔥 redirection directe

    return render(request, 'login.html')


def home(request):
    return render(request, 'home.html')

