from django.urls import path

from unigestionAPP.view import auth_view, dashboad, detalles_materia_view, estadisticas_view, materias_view, perfil_view, tareas_view, crear_evaluacion_view, crear_materia_view, crear_tarea_view , añadir_horario_view,horario_view,evaluaciones_view

try:
    from unigestionAPP.view import añadir_nota_view
except ImportError:
    añadir_nota_view = None

urlpatterns = [
    path('Dashboard/', dashboad.dashboard_view, name='Dashboard'),
    path('Materias/', materias_view.lista_materias, name='lista_materias'),
    path('Materias/Detalles/<int:materia_id>/', detalles_materia_view.detalle_materia, name='detalle_materia'),
    path('Materias/crear/', crear_materia_view.crear_materia_view, name='crear_materia'),
    path('materias/cambiar-estado/<int:materia_id>/',materias_view.cambiar_estado_materia,name='cambiar_estado_materia'),
    path('evaluaciones/crear/', crear_evaluacion_view.crear_evaluacion_view, name='crear_evaluacion'),
    path('tarea/crear/', crear_tarea_view.crear_tarea_view, name='crear_tarea'),
    path('horario/añadir/', añadir_horario_view.añadir_horario_view, name='añadir_horario'),
    path('tareas/', tareas_view.tarea_view, name='tareas'),
    path('registro/', auth_view.registro, name='registro'),
    path('login/', auth_view.inicio_sesion, name='login'),
    path('', auth_view.comenzar, name='comenzar'),
    path('confirmar/', auth_view.confirmar, name='confirmar'),
    path('reenviar-codigo/', auth_view.reenviar_codigo, name='reenviar_codigo'),
    path('logout/', auth_view.cerrar_sesion, name='logout'),
    path('perfil/', perfil_view.perfil_view, name='perfil'),
    path('perfil/editar/', perfil_view.editar_perfil_view, name='editar_perfil'),
    path('estadisticas/', estadisticas_view.estadisticas_view, name='estadisticas'),
    path('horario/', horario_view.horario_view, name='horario'),
    path('horario/<int:dia>/', horario_view.ver_horario_dia, name='horario_dia'),
    path('tarea/editar/<int:tarea_id>/', tareas_view.editar_tarea_view, name='editar_tarea'),
    path('tarea/eliminar/<int:tarea_id>/', tareas_view.eliminar_tarea_view, name='eliminar_tarea'),
    path('evaluaciones/',evaluaciones_view.evaluaciones_view,name='evaluaciones'),
    path('evaluaciones/editar/<int:evaluacion_id>/',evaluaciones_view.editar_evaluacion_view,name='editar_evaluacion'),
    path('evaluaciones/eliminar/<int:evaluacion_id>/',evaluaciones_view.eliminar_evaluacion_view,name='eliminar_evaluacion'),
]

if añadir_nota_view is not None:
    urlpatterns.append(path('añadir_nota/<int:evaluacion_id>/', añadir_nota_view.añadir_nota_view, name='añadir_nota'))
