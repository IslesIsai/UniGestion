from unigestionAPP.models import Evaluacion, Materia


def obtener_evaluacion(usuario, evaluacion_id):
    return Evaluacion.objects.get(
        pk=evaluacion_id,
        materia__usuario=usuario
    )


def obtener_materias(usuario):
    return Materia.objects.filter(usuario=usuario)


def obtener_tipos():
    return Evaluacion.tipos