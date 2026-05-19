from unigestionAPP.services.creacion.crear_evaluaciones_services import obtener_materias, obtener_tipos
from unigestionAPP.view.auth_view import obtener_usuario
from unigestionAPP.models import Evaluacion, Materia
from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Sum


def crear_evaluacion_view(request):
    usuario = obtener_usuario(request)
    if not usuario:
        return redirect('login')

    # Siempre se obtienen materias y tipos para poder renderizar el formulario
    tipos = obtener_tipos()
    materias = obtener_materias(usuario)

    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        tipo = request.POST.get('tipo')
        fecha = request.POST.get('fecha')
        ponderacion = request.POST.get('ponderacion')
        materia_id = request.POST.get('materia')

        try:
            materia = Materia.objects.get(pk=materia_id, usuario=usuario)
        except Materia.DoesNotExist:
            messages.error(request, 'Materia no válida')
            return redirect('crear_evaluacion')

        try:
            ponderacion_float = float(ponderacion)
        except (TypeError, ValueError):
            messages.error(request, 'Ponderación inválida')
            contexto = {
                'materias': materias,
                'tipos': tipos,
                'titulo': titulo,
                'tipo_seleccionado': tipo,
                'fecha': fecha,
                'ponderacion': ponderacion,
                'materia_seleccionada': materia_id,
            }
            return render(request, 'pages/creacion/crear_evaluacion.html', contexto)

        total_actual = Evaluacion.objects.filter(materia=materia).aggregate(
            total=Sum('ponderacion')
        )['total'] or 0

        if total_actual + ponderacion_float > 100:
            messages.error(request, 'La suma de ponderación no puede superar 100%')
            contexto = {
                'materias': materias,
                'tipos': tipos,
                'titulo': titulo,
                'tipo_seleccionado': tipo,
                'fecha': fecha,
                'ponderacion': ponderacion,
                'materia_seleccionada': materia_id,
            }
            return render(request, 'pages/creacion/crear_evaluacion.html', contexto)

        Evaluacion.objects.create(
            titulo=titulo,
            tipo=tipo,
            fecha=fecha,
            ponderacion=ponderacion_float,
            materia=materia
        )
        messages.success(request, 'Evaluación creada exitosamente')
        return redirect('crear_evaluacion')

    contexto = {
        'materias': materias,
        'tipos': tipos,
    }
    return render(request, 'pages/creacion/crear_evaluacion.html', contexto)