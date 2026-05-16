
from unigestionAPP.services.tareas_services import obtener_nota, obtener_tareas
from unigestionAPP.view.auth_view import obtener_usuario


from django.shortcuts import render, redirect
from django.contrib import messages

from unigestionAPP.models import Materia,Tarea
from unigestionAPP.services.modificar.editar_tarea_services import (
    obtener_tarea,
    obtener_materias,
    obtener_prioridades
)



def tarea_view(request):
    usuario = obtener_usuario(request)
    if not usuario:
        return redirect('login')

    contexto = {
        'tareas': obtener_tareas(usuario),
        'notas': obtener_nota(usuario),
    }
    return render(request, 'pages/tareas.html', contexto)

def editar_tarea_view(request,tarea_id):
    usuario = obtener_usuario(request)

    if not usuario:
        return redirect('login')
    
    try:
        tarea = obtener_tarea(usuario,tarea_id)

    except:
        messages.error(request, "Tarea no encontrada")
        return redirect('tareas')
    
    materias = obtener_materias(usuario)
    prioridades = obtener_prioridades()

    contexto = {
        'tarea':tarea,
        'materias':materias,
        'prioridades':prioridades,
    }

    if request.method == "POST":
        materia_id = request.POST.get('materia')
        titulo = request.POST.get('titulo')
        prioridad = request.POST.get('prioridad')
        descripcion = request.POST.get('descripcion')
        fecha_vencimiento = request.POST.get('fecha_vencimiento')
        
        if not titulo:
            messages.error(request, 'Debes ingresar un título')
            return render(request, 'pages/creacion/editar_tarea.html', contexto)

        try:
            materia = Materia.objects.get(
                pk=materia_id,
                usuario=usuario
            )
        except Materia.DoesNotExist:
            messages.error(request, 'Materia inválida')
            return render(request, 'pages/creacion/editar_tarea.html', contexto)

        tarea.materia = materia
        tarea.titulo = titulo
        tarea.prioridad = prioridad
        tarea.descripcion = descripcion
        tarea.fecha_vencimiento = fecha_vencimiento

        tarea.save()

        messages.success(request, 'Tarea actualizada correctamente')
        return redirect('tareas')
    
    return render(request, 'pages/creacion/editar_tarea.html', contexto)



def eliminar_tarea_view(request, tarea_id):
    usuario = obtener_usuario(request)

    if not usuario:
        return redirect('login')

    try:
        tarea = obtener_tarea(usuario, tarea_id)
    except Tarea.DoesNotExist:

        messages.error(request, 'Tarea no encontrada')
        return redirect('tareas')

    tarea.delete()

    messages.success(request, 'Tarea eliminada correctamente')

    return redirect('tareas')



