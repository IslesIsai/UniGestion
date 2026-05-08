
from unigestionAPP.view.auth_view import obtener_usuario
from unigestionAPP.models import Tarea
from datetime import date
from django.shortcuts import render,redirect
from unigestionAPP.services.horario_services import (
    obtener_calendario,
    obtener_nombre_mes,
    obtener_fechas_tareas
)

def horario_view(request):
    usuario = obtener_usuario(request)

    if not usuario:
        return redirect('login')

    año = request.GET.get('año')
    mes = request.GET.get('mes')
    direccion = request.GET.get('dir')

    # Valores por defecto
    from datetime import datetime
    hoy = datetime.now()

    if not año:
        año = hoy.year
    else:
        año = int(año)

    if not mes:
        mes = hoy.month
    else:
        mes = int(mes)

    # 🔥 AQUÍ ESTÁ LA CLAVE
    if direccion == 'anterior':
        mes -= 1
        if mes < 1:
            mes = 12
            año -= 1

    elif direccion == 'siguiente':
        mes += 1
        if mes > 12:
            mes = 1
            año += 1
    nombre_mes = obtener_nombre_mes(int(mes))

    dias_raw, año, mes = obtener_calendario(año, mes)
    fechas_tareas = obtener_fechas_tareas(usuario)

    dias = []

    for dia in dias_raw:
        if dia:
            fecha_actual = date(int(año), int(mes), int(dia))

            tiene_tarea = fecha_actual in fechas_tareas

            dias.append({
            'numero': dia,
            'tiene_tarea': tiene_tarea
        })

        else:
            dias.append(None)
    contexto = {
        'dias': dias,
        'mes': mes,
        'año': año,
        'nombre_mes': nombre_mes,
    }

    return render(request, 'pages/horario.html', contexto)


def ver_horario_dia(request, dia):
    usuario = obtener_usuario(request)

    if not usuario:
        return redirect('login')

    año = request.GET.get('año')
    mes = request.GET.get('mes')

    if not año or not mes:
        return redirect('horario')

    fecha = date(int(año), int(mes), int(dia))

    tareas = Tarea.objects.filter(
    materia__usuario=usuario,
    fecha_vencimiento=fecha
)

    contexto = {
        'dia': dia,
        'fecha':fecha,
        'tareas':tareas
    }

    return render(request, 'pages/dia.html', contexto)