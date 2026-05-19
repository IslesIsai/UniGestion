from django.shortcuts import render
from unigestionAPP.services.tareas_services import obtener_tareas, obtener_notas
from unigestionAPP.view.auth_view import obtener_usuario
from django.shortcuts import redirect


def tarea_view(request):
    usuario = obtener_usuario(request)
    if not usuario:
        return redirect('login')

    tareas = obtener_tareas(usuario)
    notas = obtener_notas(usuario)

    contexto = {
        'tareas': tareas,
        'notas': notas,
    }
    return render(request, 'pages/tareas.html', contexto)
