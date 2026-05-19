from django.shortcuts import render, redirect
from unigestionAPP.services.perfil_services import (
    info_academica, tarea_usuario, promedio_general, materias_activas, proxima_clase
)
from unigestionAPP.view.auth_view import obtener_usuario


def perfil_view(request):
    usuario = obtener_usuario(request)
    if not usuario:
        return redirect('login')

    info = info_academica(usuario)
    tareas = tarea_usuario(usuario)
    promedio = promedio_general(usuario)
    activas = materias_activas(usuario)
    clase_siguiente = proxima_clase(usuario)

    contexto = {
        'usuario': usuario,       # necesario para mostrar nombre/foto en el template
        'info': info,
        'tareas': tareas,
        'promedio': promedio,
        'activas': activas,
        'proxima': clase_siguiente,
    }

    return render(request, 'pages/perfil.html', contexto)
