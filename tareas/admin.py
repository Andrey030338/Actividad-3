from django.contrib import admin
from .models import Actividad

@admin.register(Actividad)
class ActividadAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'usuario', 'importante', 'fecha', 'completada')
    list_filter = ('importante', 'completada')
    search_fields = ('titulo', 'descripcion')

