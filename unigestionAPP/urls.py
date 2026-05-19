from django.urls import path
from unigestionAPP.view import (
    dashboad,
    materias_view,
    detalles_materia_view,
    auth_view,
    perfil_view,
    estadisticas_view,
    tareas_view,
    crear_evaluacion_view,
    crear_materia_view,
    añadir_nota_view,
    crear_tarea_view,
)

urlpatterns = [
    # Autenticación
    path('', auth_view.comenzar, name='comenzar'),
    path('registro/', auth_view.registro, name='registro'),
    path('login/', auth_view.inicio_sesion, name='login'),
    path('confirmar/', auth_view.confirmar, name='confirmar'),
    path('reenviar-codigo/', auth_view.reenviar_codigo, name='reenviar_codigo'),
    path('logout/', auth_view.cerrar_sesion, name='logout'),

    # Páginas principales
    path('Dashboard/', dashboad.dashboard_view, name='Dashboard'),
    path('Materias/', materias_view.lista_materias, name='lista_materias'),
    path('Materias/Detalles/<int:materia_id>/', detalles_materia_view.detalle_materia, name='detalle_materia'),
    path('Tareas/', tareas_view.tarea_view, name='Tareas'),
    path('perfil/', perfil_view.perfil_view, name='perfil'),
    path('estadisticas/', estadisticas_view.estadisticas_view, name='estadisticas'),

    # Creación
    path('crear/materia/', crear_materia_view.crear_materia_view, name='crear_materia'),
    path('crear/evaluacion/', crear_evaluacion_view.crear_evaluacion_view, name='crear_evaluacion'),
    path('crear/tarea/', crear_tarea_view.crear_tarea_view, name='crear_tarea'),
    path('crear/nota/', añadir_nota_view.añadir_nota_view, name='añadir_nota'),
]
