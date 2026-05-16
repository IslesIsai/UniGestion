from django.shortcuts import render,redirect
from unigestionAPP.services.perfil_services import info_academica,tarea_usuario,promedio_general,materias_activas,proxima_clase
from unigestionAPP.view.auth_view import obtener_usuario
from unigestionAPP.models import InfoAcademica
from django.contrib import messages

def perfil_view(request):
    usuario = obtener_usuario(request)
    if not usuario:
        return redirect('login')
    
    info = info_academica(usuario)
    tareas = tarea_usuario(usuario)
    promedio = promedio_general(usuario)
    activas = materias_activas(usuario)
    clase_siguiente = proxima_clase(usuario)
    contexto={
        'info':info,
        'tareas':tareas,
        'promedio':promedio,
        'activas':activas,
        'proxima':clase_siguiente,
    }

    return render(request,'pages/perfil.html',contexto)





def editar_perfil_view(request):
    usuario = obtener_usuario(request)

    if not usuario:
        return redirect('login')

    info, creada = InfoAcademica.objects.get_or_create(
    usuario=usuario,
    defaults={
        'carrera': '',
        'semestre': 1
    }
)

    if request.method == "POST":

        carrera = request.POST.get('carrera')
        semestre = request.POST.get('semestre')

        if not semestre:
            messages.error(request, 'Debes ingresar un semestre')
            return render(request, 'pages/editar_perfil.html', contexto)

        semestre = int(semestre)

        info.carrera = carrera
        info.semestre = semestre

        info.save()

        messages.success(request, 'Perfil actualizado correctamente')

        return redirect('perfil')

    contexto = {
        'info': info
    }

    return render(request, 'pages/creacion/editar_perfil.html', contexto)