from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Cliente(models.Model):
    nombre = models.CharField(max_length=150)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.nombre

class Profesional(models.Model):
    nombre = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    tarifa_base = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, blank=True)


    def __str__(self):
        return self.nombre
    
class Servicio(models.Model):
    descripcion = models.TextField()
    tarifa_promedio = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)

    def __str__(self):
        return self.descripcion
    
    