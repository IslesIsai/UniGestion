from unigestionAPP.models import Nota, Tarea


def obtener_tareas(usuario):
    return Tarea.objects.filter(materia__usuario=usuario).select_related('materia').order_by('fecha_vencimiento')


def obtener_nota(usuario):
    return Nota.objects.filter(
        evaluacion__materia__usuario=usuario,
    ).select_related('evaluacion', 'evaluacion__materia').order_by('evaluacion__fecha')
