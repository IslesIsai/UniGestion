from unigestionAPP.models import Materia

def obtener_materias(usuario,estado = None):
    materias = Materia.objects.filter(usuario = usuario)
    
    if estado == 'activa':
        materias = materias.filter(activa = True)
    elif estado == 'finalizada':
        materias = materias.filter(activa = False)

    return materias
    
 