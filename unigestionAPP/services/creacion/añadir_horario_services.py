from unigestionAPP.models import Materia,Horario,EdificioAula

def obtener_materia(usuario):
    return Materia.objects.filter(usuario=usuario)


def obtener_dias():
    return Horario.dias

def edificios_aulas(usuario):
    return EdificioAula.objects.filter(usuario=usuario)