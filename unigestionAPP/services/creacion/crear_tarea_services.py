from unigestionAPP.models import Materia,Tarea


def obtener_materias(usuario):
    return Materia.objects.filter(usuario=usuario)

def obtener_prioridad():
    return Tarea.PRIORIDADES