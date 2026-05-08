from django.contrib import messages
from django.shortcuts import redirect, render
from unigestionAPP.services.creacion.crear_tarea_services import obtener_materias,obtener_prioridad
from unigestionAPP.models import Tarea,Materia
from unigestionAPP.view.auth_view import obtener_usuario


def crear_tarea_view(request):
    usuario = obtener_usuario(request)

    if not usuario:
        return redirect('login')
    
    materias = obtener_materias(usuario)
    prioridades = obtener_prioridad()

    
    contexto ={
        'materias':materias,
        'prioridades':prioridades,
    }
    if not materias.exists():
        messages.error(request, 'Primero debes crear una materia antes de añadir una tarea')
        return redirect('crear_materia')
    if request.method == "POST":
        materia_id = request.POST.get('materia')
        titulo = request.POST.get('titulo')
        prioridad = request.POST.get('prioridad')
        descripcion = request.POST.get('descripcion') or None
        fecha_vencimiento = request.POST.get('fecha_vencimiento')
        
        
        contexto.update({
            'titulo':titulo,
            'prioridad':prioridad,
            'descripcion':descripcion,
            'fecha_vencimiento':fecha_vencimiento,
        
        })
        valores_prioridad = [valor for valor, texto in prioridades]

        if prioridad not in valores_prioridad:
            messages.error(request, 'La prioridad seleccionada no es válida')
            return render(request, 'pages/creacion/crear_tarea.html', contexto)
        if not materia_id:
            messages.error(request,'Debes elegir una materia')
            return render(request,'pages/creacion/crear_tarea.html',contexto)
        
        if not titulo:
            messages.error(request,'Debes elegir el titulo de la tarea')
            return render(request,'pages/creacion/crear_tarea.html',contexto)
        
        if not prioridad:
            messages.error(request, 'Debes seleccionar una prioridad')
            return render(request, 'pages/creacion/crear_tarea.html', contexto)

        if not fecha_vencimiento:
            messages.error(request, 'Debes seleccionar una fecha de vencimiento')
            return render(request, 'pages/creacion/crear_tarea.html', contexto)

        try:
            materia = Materia.objects.get(pk=materia_id, usuario=usuario)
        except Materia.DoesNotExist:
            messages.error(request, 'La materia seleccionada no es válida')
            return render(request, 'pages/creacion/crear_tarea.html', contexto)
        
        Tarea.objects.create(
            materia=materia,
            titulo=titulo,
            prioridad=prioridad,
            descripcion=descripcion,
            fecha_vencimiento = fecha_vencimiento
        )
        messages.success(request,'Tarea creada correctamente')
        return redirect('tareas')
    
    
    return render(request,'pages/creacion/crear_tarea.html',contexto)