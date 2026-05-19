from django.shortcuts import render, redirect
from django.contrib import messages
from unigestionAPP.view.auth_view import obtener_usuario
from unigestionAPP.services.creacion.crear_tarea_services import (
    obtener_materias, obtener_prioridades, crear_tarea
)


def crear_tarea_view(request):
    usuario = obtener_usuario(request)
    if not usuario:
        return redirect('login')

    materias = obtener_materias(usuario)
    prioridades = obtener_prioridades()

    if request.method == 'POST':
        titulo = request.POST.get('titulo', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()
        fecha_vencimiento = request.POST.get('fecha_vencimiento', '').strip()
        prioridad = request.POST.get('prioridad', 'MEDIA')
        materia_id = request.POST.get('materia', '').strip()

        if not titulo or not fecha_vencimiento or not materia_id:
            messages.error(request, 'Título, fecha y materia son obligatorios')
            contexto = {
                'materias': materias,
                'prioridades': prioridades,
                'titulo': titulo,
                'descripcion': descripcion,
                'fecha_vencimiento': fecha_vencimiento,
                'prioridad_seleccionada': prioridad,
                'materia_seleccionada': materia_id,
            }
            return render(request, 'pages/creacion/crear_tarea.html', contexto)

        tarea, error = crear_tarea(
            titulo=titulo,
            descripcion=descripcion,
            fecha_vencimiento=fecha_vencimiento,
            prioridad=prioridad,
            materia_id=materia_id,
            usuario=usuario,
        )

        if error:
            messages.error(request, error)
            contexto = {
                'materias': materias,
                'prioridades': prioridades,
                'titulo': titulo,
                'descripcion': descripcion,
                'fecha_vencimiento': fecha_vencimiento,
                'prioridad_seleccionada': prioridad,
                'materia_seleccionada': materia_id,
            }
            return render(request, 'pages/creacion/crear_tarea.html', contexto)

        messages.success(request, 'Tarea creada exitosamente')
        return redirect('Tareas')

    contexto = {
        'materias': materias,
        'prioridades': prioridades,
    }
    return render(request, 'pages/creacion/crear_tarea.html', contexto)
