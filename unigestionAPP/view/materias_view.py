from django.shortcuts import render,redirect
from unigestionAPP.services.materias_services import obtener_materias
from unigestionAPP.view.auth_view import obtener_usuario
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

