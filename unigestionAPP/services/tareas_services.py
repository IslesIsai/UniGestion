from unigestionAPP.models import Tarea,Nota

def obtener_tareas():
    tarea = Tarea.objects.all()
    len(tarea)

    return tarea

def obtener_nota():
    nota = Nota.objects.all()
    len(nota)
    return nota