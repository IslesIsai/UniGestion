from unigestionAPP.models import Materia, Tarea


def obtener_materias(usuario):
    """Retorna las materias activas del usuario para el formulario de tarea."""
    return Materia.objects.filter(usuario=usuario, activa=True)


def obtener_prioridades():
    """Retorna las opciones de prioridad definidas en el modelo Tarea."""
    return Tarea._meta.get_field('prioridad').choices


def crear_tarea(titulo, descripcion, fecha_vencimiento, prioridad, materia_id, usuario):
    """
    Crea una tarea para el usuario.
    Retorna (tarea, error) donde error es None si todo fue bien.
    """
    try:
        materia = Materia.objects.get(pk=materia_id, usuario=usuario)
    except Materia.DoesNotExist:
        return None, 'Materia no válida'

    tarea = Tarea.objects.create(
        titulo=titulo.strip(),
        descripcion=descripcion.strip(),
        fecha_vencimiento=fecha_vencimiento,
        prioridad=prioridad,
        materia=materia,
        completada=False
    )
    return tarea, None
