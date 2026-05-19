from django.shortcuts import render, redirect
from django.contrib import messages
from unigestionAPP.view.auth_view import obtener_usuario
from unigestionAPP.services.creacion.crear_materia_services import obtener_profesores, crear_materia


def crear_materia_view(request):
    usuario = obtener_usuario(request)
    if not usuario:
        return redirect('login')

    profesores = obtener_profesores(usuario)

    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip()
        profesor_id = request.POST.get('profesor_existente', '').strip()
        profesor_nuevo = request.POST.get('profesor_nuevo', '').strip()

        if not nombre:
            messages.error(request, 'El nombre de la materia es obligatorio')
            return render(request, 'pages/creacion/crear_materia.html', {'profesores': profesores})

        materia, error = crear_materia(
            nombre=nombre,
            usuario=usuario,
            profesor_id=profesor_id if profesor_id else None,
            profesor_nuevo=profesor_nuevo if profesor_nuevo else None,
        )

        if error:
            messages.error(request, error)
            return render(request, 'pages/creacion/crear_materia.html', {'profesores': profesores})

        messages.success(request, f'Materia "{materia.nombre}" creada exitosamente')
        return redirect('lista_materias')

    contexto = {
        'profesores': profesores,
    }
    return render(request, 'pages/creacion/crear_materia.html', contexto)
