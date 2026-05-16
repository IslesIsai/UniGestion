from unigestionAPP.models import Evaluacion, Nota


def obtener_evaluaciones(usuario):
    return Evaluacion.objects.filter(
        materia__usuario=usuario
    ).select_related('materia').order_by('fecha')


def obtener_notas(usuario):
    return Nota.objects.filter(
        evaluacion__materia__usuario=usuario
    ).select_related(
        'evaluacion',
        'evaluacion__materia'
    ).order_by('evaluacion__fecha')