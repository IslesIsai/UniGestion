from django.shortcuts import render,redirect
from unigestionAPP.services.materias_services import obtener_materias
from unigestionAPP.view.auth_view import obtener_usuario
from django.contrib import messages
from unigestionAPP.models import Materia

def lista_materias(request):
    usuario = obtener_usuario(request)
    if not usuario:
        return redirect('login')
    
    estado = request.GET.get('estado','')
    
    materias = obtener_materias(
        usuario=usuario,
        estado = estado if estado else None
    )
    contexto = {
        'estado':estado,
        'materias':materias,
        'usuario':usuario,
    }
    return render(request,'pages/materias.html',contexto)



def cambiar_estado_materia(request, materia_id):
    usuario = obtener_usuario(request)

    if not usuario:
        return redirect('login')

    try:
        materia = Materia.objects.get(
            pk=materia_id,
            usuario=usuario
        )
    except Materia.DoesNotExist:
        messages.error(request, 'Materia no encontrada')
        return redirect('lista_materias')

    # 🔁 alternar estado
    materia.activa = not materia.activa
    materia.save()

    if materia.activa:
        messages.success(request, 'Materia reactivada')
    else:
        messages.success(request, 'Materia finalizada')

    return redirect('lista_materias')