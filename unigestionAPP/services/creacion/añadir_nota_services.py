from unigestionAPP.models import Evaluacion

def obtener_evaluaciones(usuario):
    return Evaluacion.objects.filter(materia__usuario=usuario,nota__isnull=True).select_related('materia')