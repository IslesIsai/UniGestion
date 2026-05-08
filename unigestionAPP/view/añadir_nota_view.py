from django.contrib import messages
from django.shortcuts import render, redirect

from unigestionAPP.models import Nota
from unigestionAPP.services.creacion.anadir_nota_services import obtener_evaluacion
from unigestionAPP.view.auth_view import obtener_usuario


def añadir_nota_view(request, evaluacion_id):
    usuario = obtener_usuario(request)

    if not usuario:
        return redirect('login')

    evaluacion = obtener_evaluacion(usuario, evaluacion_id)

    if not evaluacion:
        messages.error(request, 'La evaluación no es válida')
        return redirect('Dashboard')

    nota_existente = getattr(evaluacion, 'nota', None)

    contexto = {
        'evaluacion': evaluacion,
        'nota_existente': nota_existente,
    }

    if request.method == "POST":
        calificacion = request.POST.get('calificacion')

        contexto.update({
            'calificacion': calificacion,
        })

        if not calificacion:
            messages.error(request, 'Debes ingresar una nota')
            return render(request, 'pages/creacion/añadir_nota.html', contexto)

        try:
            calificacion = float(calificacion)
        except ValueError:
            messages.error(request, 'La nota ingresada no es válida')
            return render(request, 'pages/creacion/añadir_nota.html', contexto)

        if calificacion < 0 or calificacion > 100:
            messages.error(request, 'La nota debe estar entre 0 y 100')
            return render(request, 'pages/creacion/añadir_nota.html', contexto)

        Nota.objects.update_or_create(
            evaluacion=evaluacion,
            defaults={
                'calificacion': calificacion
            }
        )

        messages.success(request, 'Nota guardada correctamente')
        return redirect('Dashboard') 

    return render(request, 'pages/creacion/añadir_nota.html', contexto)