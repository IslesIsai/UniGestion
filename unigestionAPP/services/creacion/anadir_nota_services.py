from unigestionAPP.models import Evaluacion

def obtener_evaluacion(usuario, evaluacion_id):
    try:
        return Evaluacion.objects.get(pk=evaluacion_id, materia__usuario=usuario)
    except Evaluacion.DoesNotExist:
        return None