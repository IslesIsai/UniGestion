from unigestionAPP.models import Materia, Tarea, Evaluacion
from django.db.models import Avg
import json


def obtener_estadisticas(usuario):
    """Recopila todas las estadísticas académicas del usuario."""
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

    materias_labels = []
    materias_promedios = []
    aprobadas = []
    reprobadas = []

    for materia in promedio_materias:
        if materia.promedio is not None:
            promedio = round(float(materia.promedio), 2)
            materias_labels.append(materia.nombre)
            materias_promedios.append(promedio)

            if promedio >= 70:
                aprobadas.append({'nombre': materia.nombre, 'promedio': promedio})
            else:
                reprobadas.append({'nombre': materia.nombre, 'promedio': promedio})

    return {
        'tareas_pendientes': tareas_pendientes,
        'tareas_completadas': tareas_completadas,
        'evaluaciones_pendientes': evaluaciones_pendientes,
        'evaluaciones_completadas': evaluaciones_completadas,
        # Serializado a JSON para uso en el template con chart.js
        'materias_labels': json.dumps(materias_labels),
        'materias_promedios': json.dumps(materias_promedios),
        'aprobadas': aprobadas,
        'reprobadas': reprobadas,
    }