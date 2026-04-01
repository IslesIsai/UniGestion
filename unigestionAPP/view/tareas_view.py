from django.shortcuts import render
from unigestionAPP.services.tareas_services import obtener_tareas,obtener_nota


def tarea_view(request):
    tareas = obtener_tareas()
    notas = obtener_nota()

    contexto = {
        'tareas':tareas,
        'notas':notas,
    }
    return render(request,'pages/tareas.html',contexto)

    
