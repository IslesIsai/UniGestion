from django.urls import path
from . import views
from unigestionAPP.view import dashboad,materias_view,detalles_materia_view,tareas_view



urlpatterns = [
    path('',dashboad.dashboard_view,name='Dashboard'),
    path('Materias/',materias_view.lista_materias,name='lista_materias'),
    path('Materias/Detalles/<int:materia_id>',detalles_materia_view.detalle_materia,name='detalle_materia'),
    path('Tareas/',tareas_view.tarea_view,name='tareas'),
]
