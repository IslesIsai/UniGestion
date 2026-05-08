from django.contrib import messages
from django.shortcuts import redirect, render

from unigestionAPP.models import Materia, Profesor
from unigestionAPP.view.auth_view import obtener_usuario


def crear_materia_view(request):
    usuario = obtener_usuario(request)
    if not usuario:
        return redirect('login')

    profesores = Profesor.objects.filter(usuario=usuario).order_by('nombre')

    if request.method == 'POST':
        nombre = (request.POST.get('nombre') or '').strip()
        profesor_existente = (request.POST.get('profesor_existente') or '').strip()
        profesor_nuevo = (request.POST.get('profesor_nuevo') or '').strip()

        if not nombre:
            messages.error(request, 'Debes indicar el nombre de la materia.')
            return render(request, 'pages/creacion/crear_materia.html', {'profesores': profesores})

        profesor = None
        if profesor_existente:
            profesor = Profesor.objects.filter(pk=profesor_existente, usuario=usuario).first()
            if profesor is None:
                messages.error(request, 'El profesor seleccionado no es válido.')
                return render(request, 'pages/creacion/crear_materia.html', {'profesores': profesores})
        elif profesor_nuevo:
            partes = profesor_nuevo.split(maxsplit=1)
            nombre_profesor = partes[0]
            apellido_profesor = partes[1] if len(partes) > 1 else ''
            profesor, _ = Profesor.objects.get_or_create(
                usuario=usuario,
                nombre=nombre_profesor,
                apellido=apellido_profesor,
            )

        if Materia.objects.filter(usuario=usuario, nombre__iexact=nombre).exists():
            messages.error(request, 'Ya tienes una materia con ese nombre.')
            return render(request, 'pages/creacion/crear_materia.html', {'profesores': profesores})

        Materia.objects.create(
            nombre=nombre,
            profesor=profesor,
            usuario=usuario,
        )
        messages.success(request, 'Materia creada correctamente.')
        return redirect('añadir_horario')

    return render(request, 'pages/creacion/crear_materia.html', {'profesores': profesores})
