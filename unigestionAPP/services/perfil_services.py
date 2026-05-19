from unigestionAPP.models import Tarea, Nota, InfoAcademica, Materia, Horario
from datetime import datetime
from django.db.models import F, Sum, FloatField, ExpressionWrapper


def info_academica(usuario):
    """Retorna el objeto InfoAcademica del usuario, o None si no existe."""
    return InfoAcademica.objects.filter(usuario=usuario).first()


def tarea_usuario(usuario):
    """Retorna el conteo de tareas pendientes del usuario."""
    return Tarea.objects.filter(materia__usuario=usuario, completada=False).count()


def materias_activas(usuario):
    """Retorna el conteo de materias activas del usuario."""
    return Materia.objects.filter(usuario=usuario, activa=True).count()


def promedio_general(usuario):
    """Calcula el promedio ponderado general del usuario."""
    datos = Nota.objects.filter(
        evaluacion__materia__usuario=usuario,
        valor__isnull=False
    ).aggregate(
        suma_ponderada=Sum(
            ExpressionWrapper(
                F('valor') * F('evaluacion__ponderacion'),
                output_field=FloatField()
            )
        ),
        total_ponderacion=Sum('evaluacion__ponderacion')
    )

    suma_ponderada = datos['suma_ponderada'] or 0
    total_ponderacion = datos['total_ponderacion'] or 0

    if total_ponderacion > 0:
        promedio = suma_ponderada / total_ponderacion
    else:
        promedio = 0

    return round(promedio, 2)


def proxima_clase(usuario):
    """Retorna el próximo horario de clase del usuario (hoy o días siguientes)."""
    dias = {
        0: 'LUN',
        1: 'MAR',
        2: 'MIE',
        3: 'JUE',
        4: 'VIE',
        5: 'SAB',
        6: 'DOM',
    }
    ahora = datetime.now()
    hoy_num = ahora.weekday()
    hora_actual = ahora.time()
    hoy = dias[hoy_num]

    # Buscar clase que aún no haya comenzado hoy
    clases_hoy = Horario.objects.filter(
        materia__usuario=usuario,
        dia_de_semana=hoy,
        hora_inicio__gt=hora_actual
    ).order_by('hora_inicio').first()

    if clases_hoy:
        return clases_hoy

    # Buscar en los próximos 7 días
    for i in range(1, 8):
        siguiente_dia_num = (hoy_num + i) % 7
        siguiente_dia = dias[siguiente_dia_num]

        clase = Horario.objects.filter(
            materia__usuario=usuario,
            dia_de_semana=siguiente_dia
        ).order_by('hora_inicio').first()

        if clase:
            return clase

    return None