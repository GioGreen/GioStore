from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib import messages
from .forms import RegisterForm


def register(request):
    """
    Vista de registro de usuario.
    
    GET: Muestra el formulario vacío
    POST: Procesa el formulario, crea el usuario y lo loguea automáticamente
    """
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            # Guardar el usuario en la DB
            user = form.save()
            # Loguear automáticamente después del registro
            login(request, user)
            # Mensaje de éxito
            messages.success(request, f'¡Bienvenido {user.username}! Tu cuenta ha sido creada.')
            # Redirigir al home
            return redirect('core:home')
    else:
        form = RegisterForm()
    
    return render(request, 'accounts/register.html', {'form': form})
