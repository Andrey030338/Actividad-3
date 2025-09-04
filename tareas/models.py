from django.db import models
from django.contrib.auth.models import User

class Actividad(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    importante = models.BooleanField(default=False)
    fecha = models.DateField(blank=True, null=True)   # opcional
    creada = models.DateTimeField(auto_now_add=True)
    completada = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return self.titulo
