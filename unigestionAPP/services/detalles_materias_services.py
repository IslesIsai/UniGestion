from unigestionAPP.models import Materia, Tarea, Evaluacion
from django.db.models import Avg


def horario_materia(materia, dia=None):
    """Retorna los horarios de una materia, opcionalmente filtrados por día."""
    if not dia:
        return None
    return materia.horarios.filter(dia_de_semana=dia).select_related('edificio_aula')


def evaluaciones_materia(materia):
    """Retorna las evaluaciones de una materia con su nota relacionada."""
    return Evaluacion.objects.filter(materia=materia).select_related('nota')


def tareas_materia(materia):
    """Retorna las tareas de una materia ordenadas por fecha de vencimiento."""
    return Tarea.objects.filter(materia=materia).order_by('fecha_vencimiento')


def promedio_materia(materia):
    """Calcula el promedio de notas de una materia. Retorna None si no hay notas."""
    resultado = Evaluacion.objects.filter(
        materia=materia,
        nota__isnull=False
    ).aggregate(promedio=Avg('nota__valor'))
    valor = resultado['promedio']
    return round(float(valor), 2) if valor is not None else None