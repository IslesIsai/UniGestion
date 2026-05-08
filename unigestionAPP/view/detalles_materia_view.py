from django.shortcuts import get_object_or_404, redirect, render

from unigestionAPP.models import Materia
from unigestionAPP.services.detalles_materias_services import horario_materia
from unigestionAPP.view.auth_view import obtener_usuario


def detalle_materia(request, materia_id):
    usuario = obtener_usuario(request)
    if not usuario:
        return redirect('login')

    dia = request.GET.get('dia', '').strip()
    materia = get_object_or_404(Materia, id=materia_id, usuario=usuario)
    horarios = horario_materia(materia=materia, dia=dia) if dia else None

    contexto = {
        'usuario': usuario,
        'materia': materia,
        'horarios': horarios,
        'dia_seleccionado': dia,
    }
    return render(request, 'pages/detalles.html', contexto)
