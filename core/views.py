# Archivo de vistas de la app `core`.
from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.


def home(request):
    # products es una lista de 6 placeholders (no persistentes ni guardados en la DB)
    context = {
        'welcome_message': 'Peluches Pokémon — Bienvenido a GioStore',
        'products': list(range(4)),  # lista [0,1,2,3]
    }
    # Renderiza la plantilla `core/home.html` usando el contexto definido arriba.
    return render(request, 'core/home.html', context)


def ping(request):
    """
    Vista simple para comprobar que la app responde (útil para pruebas automáticas o health checks).
    Devuelve un texto plano "pong". No usa plantillas.
    """
    return HttpResponse("pong")
