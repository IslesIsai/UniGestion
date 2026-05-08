# from unigestionAPP.services.detalles_materias_services import promedio_materia,evaluaciones_materia,tareas_materia
from unigestionAPP.models import Materia
from datetime import datetime

def horario_materia(materia,dia= None):
    
    if not dia:
        return None

    return materia.horarios.filter(dia_de_semana=dia)