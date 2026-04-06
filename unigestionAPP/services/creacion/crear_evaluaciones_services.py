from unigestionAPP.models import Materia,Evaluacion

def obtener_materias(usuario):
    return Materia.objects.filter(usuario=usuario)


def obtener_tipos():
    return Evaluacion.tipos