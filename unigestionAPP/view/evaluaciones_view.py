from django.shortcuts import render, redirect
from django.contrib import messages

from unigestionAPP.view.auth_view import obtener_usuario

from unigestionAPP.models import Evaluacion, Materia

from unigestionAPP.services.evaluaciones_services import (
    obtener_evaluaciones,
    obtener_notas
)

from unigestionAPP.services.modificar.editar_evaluaciones_services import (
    obtener_evaluacion,
    obtener_materias,
    obtener_tipos
)


def evaluaciones_view(request):
    usuario = obtener_usuario(request)

    if not usuario:
        return redirect('login')

    contexto = {
        'evaluaciones': obtener_evaluaciones(usuario),
        'notas': obtener_notas(usuario),
    }

    return render(request, 'pages/evaluaciones.html', contexto)


def editar_evaluacion_view(request, evaluacion_id):

    usuario = obtener_usuario(request)

    if not usuario:
        return redirect('login')

    try:
        evaluacion = obtener_evaluacion(usuario, evaluacion_id)

    except Evaluacion.DoesNotExist:
        messages.error(request, 'Evaluación no encontrada')
        return redirect('evaluaciones')

    materias = obtener_materias(usuario)
    tipos = obtener_tipos()

    contexto = {
        'evaluacion': evaluacion,
        'materias': materias,
        'tipos': tipos,
    }

    if request.method == 'POST':

        titulo = request.POST.get('titulo')
        tipo = request.POST.get('tipo')
        fecha = request.POST.get('fecha')
        ponderacion = request.POST.get('ponderacion')
        materia_id = request.POST.get('materia')

        if not titulo:
            messages.error(request, 'Debes ingresar un título')
            return render(
                request,
                'pages/creacion/editar_evaluacion.html',
                contexto
            )

        try:
            materia = Materia.objects.get(
                pk=materia_id,
                usuario=usuario
            )

        except Materia.DoesNotExist:
            messages.error(request, 'Materia inválida')

            return render(
                request,
                'pages/creacion/editar_evaluacion.html',
                contexto
            )

        evaluacion.titulo = titulo
        evaluacion.tipo = tipo
        evaluacion.fecha = fecha
        evaluacion.ponderacion = ponderacion
        evaluacion.materia = materia

        evaluacion.save()

        messages.success(
            request,
            'Evaluación actualizada correctamente'
        )

        return redirect('evaluaciones')

    return render(
        request,
        'pages/creacion/editar_evaluacion.html',
        contexto
    )


def eliminar_evaluacion_view(request, evaluacion_id):

    usuario = obtener_usuario(request)

    if not usuario:
        return redirect('login')

    try:
        evaluacion = obtener_evaluacion(
            usuario,
            evaluacion_id
        )

    except Evaluacion.DoesNotExist:

        messages.error(request, 'Evaluación no encontrada')

        return redirect('evaluaciones')

    evaluacion.delete()

    messages.success(
        request,
        'Evaluación eliminada correctamente'
    )

    return redirect('evaluaciones')