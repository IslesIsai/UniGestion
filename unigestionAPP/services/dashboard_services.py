from unigestionAPP.models import Horario,Tarea,Materia,Evaluacion
from datetime import datetime
def horarios_materias(usuario):
    dias = {
        0:'LUN',
        1:'MAR',
        2:'MIE',
        3:'JUE',
        4:'VIE',
        5:'SAB',
        6:'DOM',
    }
    hoy_num = datetime.today().weekday()
    hoy = dias[hoy_num]

    horarios_hoy = Horario.objects.filter(materia__usuario=usuario,dia_de_semana = hoy).order_by('hora_inicio')
    
    return horarios_hoy


def tareas(usuario):
    return Tarea.objects.filter(materia__usuario=usuario)

    
def materias(usuario):
    return Materia.objects.filter(usuario=usuario)

def progreso(usuario):
    completadas = Tarea.objects.filter(materia__usuario=usuario,completada = True).count()
    total = Tarea.objects.filter(materia__usuario=usuario).count()

    if total > 0:
        porcentaje = (completadas / total) * 100
    else:
        porcentaje = 0
    return completadas,total,porcentaje

def evaluaciones(usuario):
    return Evaluacion.objects.filter(
        materia__usuario = usuario
    ).order_by('fecha')

