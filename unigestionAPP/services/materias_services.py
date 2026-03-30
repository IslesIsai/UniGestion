from unigestionAPP.models import Materia

def obtener_materias(estado = None):
    materias = Materia.objects.all()
    
    if estado == 'activa':
        materias = materias.filter(activa = True)
    elif estado == 'finalizada':
        materias = materias.filter(activa = False)

    return materias
    
