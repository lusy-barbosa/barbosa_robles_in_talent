from django.contrib import admin
from .models import Categoria, Cliente, Profesional

# Registramos los modelos para que aparezcan en el panel de Django
admin.site.register(Categoria)
admin.site.register(Cliente)
admin.site.register(Profesional)