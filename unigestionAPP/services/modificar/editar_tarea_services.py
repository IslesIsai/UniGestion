from unigestionAPP.models import Materia,Tarea

def obtener_tarea(usuario,tarea_id):
    return Tarea.objects.get(
        pk = tarea_id,
        materia__usuario = usuario
    )

def obtener_materias(usuario):
    return Materia.objects.filter(
        usuario= usuario
    )

def obtener_prioridades():
    return Tarea.PRIORIDADES