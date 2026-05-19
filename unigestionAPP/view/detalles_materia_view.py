from unigestionAPP.models import Materia
from django.shortcuts import render, get_object_or_404, redirect
from unigestionAPP.services.detalles_materias_services import (
    horario_materia, evaluaciones_materia, tareas_materia, promedio_materia
)
from unigestionAPP.view.auth_view import obtener_usuario


def detalle_materia(request, materia_id):
    usuario = obtener_usuario(request)

    if not usuario:
        return redirect('login')

    # Verificar que la materia pertenece al usuario
    materia = get_object_or_404(Materia, id=materia_id, usuario=usuario)

    dia = request.GET.get('dia', '').strip().upper()

    horarios = horario_materia(materia=materia, dia=dia) if dia else None
    evaluaciones = evaluaciones_materia(materia)
    tareas = tareas_materia(materia)
    promedio = promedio_materia(materia)

    contexto = {
        'usuario': usuario,
        'materia': materia,
        'horarios': horarios,
        'dia_seleccionado': dia,
        'evaluaciones': evaluaciones,
        'tareas': tareas,
        'promedio': promedio,
    }
    return render(request, 'pages/detalles.html', contexto)