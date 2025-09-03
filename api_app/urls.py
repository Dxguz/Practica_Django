from django.urls import path
from .views import (
    PersonaList, PersonaByDocumento, ActualizarPersona, EliminarPersona,
    TareaList, ActualizarTarea, EliminarTarea,
    TareaByFecha, TareaByRangoFechas, TareaByPersona
)

urlpatterns = [
    # Personas
    path('personas/', PersonaList.as_view(), name='persona-list'),
    path('personas/crear/', PersonaList.as_view(), name='persona-crear'),
    path('personas/actualizar/<int:pk>/', ActualizarPersona.as_view(), name='persona-actualizar'),
    path('personas/eliminar/<int:pk>/', EliminarPersona.as_view(), name='persona-eliminar'),
    path('personas/documento/<str:documento>/', PersonaByDocumento.as_view(), name='persona-por-documento'),

    # Tareas
    path('tareas/', TareaList.as_view(), name='tarea-list'),
    path('tareas/crear/', TareaList.as_view(), name='tarea-crear'),
    path('tareas/actualizar/<int:pk>/', ActualizarTarea.as_view(), name='tarea-actualizar'),
    path('tareas/eliminar/<int:pk>/', EliminarTarea.as_view(), name='tarea-eliminar'),
    path('tareas/fecha/<str:fecha>/', TareaByFecha.as_view(), name='tarea-por-fecha'),
    path('tareas/rango/<str:inicio>/<str:fin>/', TareaByRangoFechas.as_view(), name='tarea-por-rango'),
    path('tareas/persona/<str:documento>/', TareaByPersona.as_view(), name='tarea-por-persona'),
]
