from django.shortcuts import render, redirect
from .models import Profesional
from .forms import ProfesionalForm

# 1. Vista para Listar los registros (Leer) - Paso 3 del Taller
def listar_usuarios(request):
    profesionales = Profesional.objects.all()
    return render(request, 'usuarios/listar.html', {'profesionales': profesionales})

# 2. Vista para Registrar un nuevo profesional (Crear) - Paso 3 del Taller
def registrar_usuario(request):
    if request.method == 'POST':
        form = ProfesionalForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_usuarios')
    else:
        form = ProfesionalForm()
    return render(request, 'usuarios/registrar.html', {'form': form})

# 3. Vista para la pantalla de Login
def login_usuario(request):
    return render(request, 'usuarios/login.html')