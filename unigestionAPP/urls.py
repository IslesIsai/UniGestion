from django.urls import path
from . import views
from unigestionAPP.view import dashboad,materias_view,detalles_materia_view,auth_view,perfil_view,estadisticas_view



urlpatterns = [
    path('Dashboard/',dashboad.dashboard_view,name='Dashboard'),
    path('Materias/',materias_view.lista_materias,name='lista_materias'),
    path('Materias/Detalles/<int:materia_id>',detalles_materia_view.detalle_materia,name='detalle_materia'),
    path('registro/',auth_view.registro,name='registro'),
    path('login/',auth_view.inicio_sesion,name='login'),
    path('',auth_view.comenzar,name='comenzar'),
    path('confirmar/',auth_view.confirmar,name='confirmar'),
    path('reenviar-codigo/',auth_view.reenviar_codigo,name='reenviar_codigo'),
    path('logout/', auth_view.cerrar_sesion, name='logout'),
    path('perfil/',perfil_view.perfil_view,name='perfil'),
    path('estadisticas',estadisticas_view.estadisticas_view,name='estadisticas')
]
