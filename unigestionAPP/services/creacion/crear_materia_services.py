from unigestionAPP.models import Materia, Profesor


def obtener_profesores(usuario):
    """Retorna los profesores asociados al usuario."""
    return Profesor.objects.filter(usuario=usuario)


def crear_materia(nombre, usuario, profesor_id=None, profesor_nuevo=None):
    """
    Crea una materia para el usuario.
    - Si se provee profesor_id, usa un profesor existente.
    - Si se provee profesor_nuevo (nombre), crea un nuevo profesor.
    - Si ninguno se provee, la materia queda sin profesor.
    Retorna (materia, error) donde error es None si todo fue bien.
    """
    # Verificar que no exista ya una materia con ese nombre para el usuario
    if Materia.objects.filter(usuario=usuario, nombre=nombre).exists():
        return None, 'Ya tienes una materia con ese nombre'

    profesor = None

    if profesor_id:
        try:
            profesor = Profesor.objects.get(pk=profesor_id, usuario=usuario)
        except Profesor.DoesNotExist:
            return None, 'Profesor no válido'
    elif profesor_nuevo and profesor_nuevo.strip():
        nombre_prof = profesor_nuevo.strip()
        # get_or_create para evitar duplicados
        profesor, _ = Profesor.objects.get_or_create(
            nombre=nombre_prof,
            usuario=usuario,
            defaults={'apellido': ''}
        )

    materia = Materia.objects.create(
        nombre=nombre.strip(),
        profesor=profesor,
        usuario=usuario,
        activa=True
    )
    return materia, None
