from unigestionAPP.models import Usuario,Materia,Tarea,Evaluacion
from django.db.models import Avg


def obtener_estadisticas(usuario):
    materias = Materia.objects.filter(usuario=usuario)

    tareas = Tarea.objects.filter(materia__usuario=usuario)

    tareas_pendientes = tareas.filter(completada=False).count()
    tareas_completadas = tareas.filter(completada=True).count()

    
    evaluaciones = Evaluacion.objects.filter(materia__usuario=usuario)
    
    evaluaciones_completadas = evaluaciones.filter(nota__isnull=False).count()
    evaluaciones_pendientes = evaluaciones.filter(nota__isnull=True).count()


    promedio_materias = materias.annotate(
        promedio=Avg('evaluaciones__nota__valor')
    ).order_by('nombre')

    materias_label = []
    materias_promedio = []
    aprobadas = []
    reprobadas = []

    for materia in promedio_materias:
        if materia.promedio is not None:
            promedio = round(float(materia.promedio),2)

            materias_label.append(materia.nombre)
            materias_promedio.append(promedio)

            if promedio >= 70:
                aprobadas.append({
                    'nombre':materia.nombre,
                    'promedio':promedio
                })
            else:
                 reprobadas.append({
                    'nombre':materia.nombre,
                    'promedio':promedio
                })
                 
    return {'tareas_pendientes':tareas_pendientes,'tareas_completadas':tareas_completadas,'evaluaciones_pendientes':evaluaciones_pendientes,'evaluaciones_completadas':evaluaciones_completadas,'materias_label':materias_label,'materias_promedio':materias_promedio,'aprobadas':aprobadas,'reprobadas':reprobadas,}