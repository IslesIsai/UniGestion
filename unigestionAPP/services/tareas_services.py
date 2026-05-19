from unigestionAPP.models import Tarea, Nota


def obtener_tareas(usuario):
    """Retorna las tareas del usuario ordenadas por fecha de vencimiento."""
    return Tarea.objects.filter(materia__usuario=usuario).order_by('fecha_vencimiento')


def obtener_notas(usuario):
    """Retorna todas las notas del usuario con sus evaluaciones relacionadas."""
    return Nota.objects.filter(
        evaluacion__materia__usuario=usuario
    ).select_related('evaluacion', 'evaluacion__materia')