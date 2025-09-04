from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # auth
    path('inscripcion/', views.inscripcion, name='inscripcion'),
    path('signin/', views.signin, name='signin'),
    path('logout/', views.signout, name='logout'),

    # tareas
    path('tareas/', views.tareas, name='tareas'),
    path('tareas/completadas/', views.tareas_completadas, name='tareas_completadas'),
    path('tareas/crear/', views.crear_tarea, name='crear_tarea'),
    path('tareas/<int:tarea_id>/', views.detalle_tarea, name='detalle_tarea'),
    path('tareas/<int:tarea_id>/completar/', views.completar_tarea, name='completar_tarea'),
    path('tareas/<int:tarea_id>/eliminar/', views.eliminar_tarea, name='eliminar_tarea'),
]
