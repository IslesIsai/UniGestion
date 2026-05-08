from unigestionAPP.models import Horario
from datetime import date
from unigestionAPP.models import Tarea



def obtener_horarios(usuario):
    return Horario.objects.filter(materia__usuario=usuario)

import calendar
from datetime import datetime


def obtener_calendario(año=None, mes=None):
    hoy = datetime.now()

    if not año:
        año = hoy.year
    if not mes:
        mes = hoy.month

    cal = calendar.monthcalendar(año, mes)

    dias = []
    for semana in cal:
        for dia in semana:
            dias.append(dia if dia != 0 else '')

    return dias, año, mes


def obtener_nombre_mes(mes):
    meses = [
        "Enero", "Febrero", "Marzo", "Abril",
        "Mayo", "Junio", "Julio", "Agosto",
        "Septiembre", "Octubre", "Noviembre", "Diciembre"
    ]
    return meses[mes - 1]


def convertir_a_dia_semana(año, mes, dia):
    fecha = date(int(año), int(mes), int(dia))
    dias = ['LUN', 'MAR', 'MIE', 'JUE', 'VIE', 'SAB', 'DOM']
    return dias[fecha.weekday()]



def obtener_fechas_tareas(usuario):
    tareas = Tarea.objects.filter(
        materia__usuario=usuario
    )

    return set(
        tareas.values_list('fecha_vencimiento', flat=True)
    )