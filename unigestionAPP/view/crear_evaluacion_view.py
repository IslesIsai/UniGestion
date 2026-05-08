from django.contrib import messages
from django.db.models import Sum
from django.shortcuts import redirect, render

from unigestionAPP.models import Evaluacion, Materia
from unigestionAPP.services.creacion.crear_evaluaciones_services import obtener_materias, obtener_tipos
from unigestionAPP.view.auth_view import obtener_usuario


def crear_evaluacion_view(request):
    usuario = obtener_usuario(request)

    if not usuario:
        return redirect('login')

    tipos = obtener_tipos()
    materias = obtener_materias(usuario)

    if not materias.exists():
        messages.error(request, 'Primero debes crear una materia antes de añadir una evaluación')
        return redirect('crear_materia')

    # Inicializar variables
    titulo = ''
    tipo = ''
    fecha = ''
    ponderacion = ''
    materia_id = ''

    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        tipo = request.POST.get('tipo')
        fecha = request.POST.get('fecha')
        ponderacion = request.POST.get('ponderacion')
        materia_id = request.POST.get('materia')

    contexto = {
        'materias': materias,
        'tipos': tipos,
        'titulo': titulo,
        'tipo_seleccionado': tipo,
        'fecha': fecha,
        'ponderacion': ponderacion,
        'materia_seleccionada': materia_id,
    }

    if request.method == 'POST':
        if not titulo:
            messages.error(request, 'Debes ingresar un título')
            return render(request, 'pages/creacion/crear_evaluacion.html', contexto)

        if not tipo:
            messages.error(request, 'Debes seleccionar un tipo')
            return render(request, 'pages/creacion/crear_evaluacion.html', contexto)

        if not fecha:
            messages.error(request, 'Debes seleccionar una fecha')
            return render(request, 'pages/creacion/crear_evaluacion.html', contexto)

        if not materia_id:
            messages.error(request, 'Debes seleccionar una materia')
            return render(request, 'pages/creacion/crear_evaluacion.html', contexto)

        if not ponderacion:
            messages.error(request, 'Debes ingresar la ponderación')
            return render(request, 'pages/creacion/crear_evaluacion.html', contexto)

        tipos_validos = [valor for valor, texto in tipos]
        if tipo not in tipos_validos:
            messages.error(request, 'El tipo seleccionado no es válido')
            return render(request, 'pages/creacion/crear_evaluacion.html', contexto)

        try:
            ponderacion = float(ponderacion)
        except ValueError:
            messages.error(request, 'La ponderación no es válida')
            return render(request, 'pages/creacion/crear_evaluacion.html', contexto)

        if ponderacion < 0 or ponderacion > 100:
            messages.error(request, 'La ponderación debe estar entre 0 y 100')
            return render(request, 'pages/creacion/crear_evaluacion.html', contexto)

        try:
            materia = Materia.objects.get(pk=materia_id, usuario=usuario)
        except Materia.DoesNotExist:
            messages.error(request, 'Materia no válida')
            return render(request, 'pages/creacion/crear_evaluacion.html', contexto)

        total_actual = Evaluacion.objects.filter(materia=materia).aggregate(total=Sum('ponderacion'))['total'] or 0

        if total_actual + ponderacion > 100:
            messages.error(request, 'La suma de ponderación no puede superar 100%.')
            return render(request, 'pages/creacion/crear_evaluacion.html', contexto)

        Evaluacion.objects.create(
            titulo=titulo,
            tipo=tipo,
            fecha=fecha,
            ponderacion=ponderacion,
            materia=materia,
        )

        messages.success(request, 'Evaluación creada exitosamente.')
        return redirect('crear_evaluacion')

    return render(request, 'pages/creacion/crear_evaluacion.html', contexto)