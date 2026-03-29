from django.shortcuts import render,redirect
from unigestionAPP.services.dashboard_services import horarios_materias,tareas,materias,progreso

def dashboard_view(request):
    clases_hoy = horarios_materias()
    tarea = tareas()
    materia = materias()
    completada,total,porcentaje = progreso()
    contexto = {
      'clases':clases_hoy,
      'tareas':tarea,
      'materias':materia,
      'completada':completada,
      'total':total,
      'porcentaje':porcentaje,
   }

    return render(request,'pages/dashboard.html',contexto)