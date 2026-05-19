from unigestionAPP.view.auth_view import obtener_usuario
from unigestionAPP.services.creacion.añadir_nota_services import obtener_evaluaciones
from django.shortcuts import render, redirect
from unigestionAPP.models import Evaluacion, Nota
from django.contrib import messages


def añadir_nota_view(request):
    usuario = obtener_usuario(request)

    if not usuario:
        return redirect('login')

    evaluaciones = obtener_evaluaciones(usuario)

    if request.method == 'POST':
        valor = request.POST.get('valor')
        evaluacion_id = request.POST.get('evaluacion')

        try:
            # Corrección del typo: 'usaurio' → 'usuario'
            evaluacion = Evaluacion.objects.get(pk=evaluacion_id, materia__usuario=usuario)
        except Evaluacion.DoesNotExist:
            messages.error(request, 'Evaluación inválida')
            return redirect('añadir_nota')

        if Nota.objects.filter(evaluacion=evaluacion).exists():
            messages.error(request, 'Esta evaluación ya tiene una nota registrada')
            return redirect('añadir_nota')

        try:
            valor_float = float(valor)
            if valor_float < 0 or valor_float > 100:
                raise ValueError
        except (TypeError, ValueError):
            messages.error(request, 'El valor debe ser un número entre 0 y 100')
            return redirect('añadir_nota')

        Nota.objects.create(
            valor=valor_float,
            evaluacion=evaluacion
        )

        messages.success(request, 'Nota agregada correctamente')
        return redirect('Tareas')

    contexto = {
        'evaluaciones': evaluaciones,
    }
    return render(request, 'pages/creacion/añadir_nota.html', contexto)