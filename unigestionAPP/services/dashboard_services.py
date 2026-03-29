from unigestionAPP.models import Horario,Tarea,Materia
from datetime import datetime
def horarios_materias():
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

    horarios_hoy = Horario.objects.filter(dia_de_semana = hoy).order_by('hora_inicio')
    
    return horarios_hoy


def tareas():
    tareas = Tarea.objects.all()
    return tareas

    
def materias():
    materia = Materia.objects.all()
    return materia

def progreso():
    completadas = Tarea.objects.filter(completada = True).count()
    total = Tarea.objects.count()

    if completadas > 0:
        porcentaje = (completadas / total) * 100
    else:
        porcentaje = 0
    return completadas,total,porcentaje