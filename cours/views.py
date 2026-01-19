from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        # Pour l'instant, on ne fait que recevoir les données
        # La vraie authentification sera ajoutée plus tard
        messages.success(request, f'Tentative de connexion avec: {email}')
        
    return render(request, 'login.html')