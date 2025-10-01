from django.shortcuts import render, redirect
from mascotas.models import Mascotas
from django.contrib.auth import authenticate, login
from django.contrib import messages
# Create your views here.

def galeria(request):
    mascotas = Mascotas.objects.all()
    data = {'mascotas': mascotas }
    return render(request, 'galeria.html', data)

def inicio(request):
    return render(request, 'inicio.html')

def nosotros(request):
    return render(request, 'nosotros.html')





