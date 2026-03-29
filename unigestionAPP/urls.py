from django.urls import path
from . import views
from unigestionAPP.view import dashboad,materias_view


urlpatterns = [
    path('',dashboad.dashboard_view,name='Dashboard'),
    path('Materias/',materias_view.lista_materias,name='lista_materias')
]
