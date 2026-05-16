from django.shortcuts import render,redirect
from unigestionAPP.services.dashboard_services import horarios_materias,tareas,materias,progreso,evaluaciones
from unigestionAPP.view.auth_view import obtener_usuario

def dashboard_view(request):
    usuario = obtener_usuario(request)

    if not usuario:
       return redirect('login')

    clases_hoy = horarios_materias(usuario)
    tarea = tareas(usuario)
    materia = materias(usuario)
    completada,total,porcentaje = progreso(usuario)
    evaluacion = evaluaciones(usuario)

    contexto = {
      'usuario':usuario,
      'clases':clases_hoy,
      'tareas':tarea,
      'materias':materia,
      'evaluaciones': evaluacion,
      'completada':completada,
      'total':total,
      'porcentaje':porcentaje,
      
   }

    return render(request,'pages/dashboard.html',contexto)