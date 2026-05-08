from django.shortcuts import redirect, render

from unigestionAPP.services.tareas_services import obtener_nota, obtener_tareas
from unigestionAPP.view.auth_view import obtener_usuario


def tarea_view(request):
    usuario = obtener_usuario(request)
    if not usuario:
        return redirect('login')

    contexto = {
        'tareas': obtener_tareas(usuario),
        'notas': obtener_nota(usuario),
    }
    return render(request, 'pages/tareas.html', contexto)
