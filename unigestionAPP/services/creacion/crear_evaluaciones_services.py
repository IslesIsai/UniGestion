from unigestionAPP.models import Materia, Evaluacion


def obtener_materias(usuario):
    """Retorna las materias del usuario."""
    return Materia.objects.filter(usuario=usuario)


def obtener_tipos():
    """Retorna las opciones de tipo de evaluación definidas en el modelo."""
    return Evaluacion.tipos