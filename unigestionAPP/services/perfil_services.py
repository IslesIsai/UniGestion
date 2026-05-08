from datetime import datetime

from django.db.models import ExpressionWrapper, F, FloatField, Sum

from unigestionAPP.models import Horario, InfoAcademica, Materia, Nota, Tarea


def info_academica(usuario):
    return InfoAcademica.objects.filter(usuario=usuario).first()


def tarea_usuario(usuario):
    return Tarea.objects.filter(materia__usuario=usuario, completada=False).count()


def materias_activas(usuario):
    return Materia.objects.filter(usuario=usuario, activa=True).count()


def promedio_general(usuario):
    datos = Nota.objects.filter(
        evaluacion__materia__usuario=usuario,
        valor__isnull=False,
    ).aggregate(
        suma_ponderada=Sum(
            ExpressionWrapper(
                F('valor') * F('evaluacion__ponderacion'),
                output_field=FloatField(),
            )
        ),
        total_ponderacion=Sum('evaluacion__ponderacion'),
    )

    suma_ponderada = datos['suma_ponderada'] or 0
    total_ponderacion = datos['total_ponderacion'] or 0
    promedio = (float(suma_ponderada) / float(total_ponderacion)) if total_ponderacion > 0 else 0
    return round(promedio, 2)


def proxima_clase(usuario):
    dias = {0: 'LUN', 1: 'MAR', 2: 'MIE', 3: 'JUE', 4: 'VIE', 5: 'SAB', 6: 'DOM'}
    ahora = datetime.now()
    hoy_num = datetime.today().weekday()
    hora_actual = ahora.time()

    hoy = dias[hoy_num]
    clase_hoy = Horario.objects.filter(
        materia__usuario=usuario,
        dia_de_semana=hoy,
        hora_inicio__gt=hora_actual,
    ).order_by('hora_inicio').first()
    if clase_hoy:
        return clase_hoy

    for i in range(1, 8):
        siguiente_dia_num = (hoy_num + i) % 7
        siguiente_dia = dias[siguiente_dia_num]
        clase = Horario.objects.filter(
            materia__usuario=usuario,
            dia_de_semana=siguiente_dia,
        ).order_by('hora_inicio').first()
        if clase:
            return clase
    return None
