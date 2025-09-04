from django.shortcuts import render
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.shortcuts import redirect
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from .models import Actividad
from .forms import ActividadForm


# Create your views here.

def home(request):
    return render(request, 'home.html')

def inscripcion(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            messages.success(request, '¡Cuenta creada!')
            return redirect('tareas')
        else:
            messages.error(request, 'Revisa los datos del formulario.')
    else:
        form = UserCreationForm()
    return render(request, 'inscripcion.html', {'form': form})

def signin(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            usuario = form.get_user()
            login(request, usuario)
            return redirect('tareas')
        messages.error(request, 'Credenciales inválidas.')
    else:
        form = AuthenticationForm()
    return render(request, 'signin.html', {'form': form})

def signout(request):
    logout(request)
    return redirect('home')

@login_required
def tareas(request):
    items = Actividad.objects.filter(usuario=request.user, completada__isnull=True).order_by('-creada')
    return render(request, 'tareas.html', {'tareas': items})

@login_required
def tareas_completadas(request):
    items = Actividad.objects.filter(usuario=request.user, completada__isnull=False).order_by('-completada')
    return render(request, 'tareas.html', {'tareas': items, 'completadas': True})

@login_required
def crear_tarea(request):
    if request.method == 'POST':
        form = ActividadForm(request.POST)
        if form.is_valid():
            nueva = form.save(commit=False)
            nueva.usuario = request.user
            nueva.save()
            messages.success(request, 'Tarea creada.')
            return redirect('tareas')
        messages.error(request, 'Revisa los campos.')
    else:
        form = ActividadForm()
    return render(request, 'crear_tareas.html', {'form': form})

@login_required
def detalle_tarea(request, tarea_id):
    tarea = Actividad.objects.get(pk=tarea_id, usuario=request.user)
    if request.method == 'POST':
        form = ActividadForm(request.POST, instance=tarea)
        if form.is_valid():
            form.save()
            messages.success(request, 'Tarea actualizada.')
            return redirect('tareas')
    else:
        form = ActividadForm(instance=tarea)
    return render(request, 'detalles_tareas.html', {'form': form, 'tarea': tarea})

@login_required
def completar_tarea(request, tarea_id):
    tarea = Actividad.objects.get(pk=tarea_id, usuario=request.user)
    tarea.completada = timezone.now()
    tarea.save()
    messages.info(request, 'Tarea marcada como completada.')
    return redirect('tareas')

@login_required
def eliminar_tarea(request, tarea_id):
    tarea = Actividad.objects.get(pk=tarea_id, usuario=request.user)
    tarea.delete()
    messages.warning(request, 'Tarea eliminada.')
    return redirect('tareas')
