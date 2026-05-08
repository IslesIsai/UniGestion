from django.shortcuts import render,redirect
from unigestionAPP.services.estadisticas_services import obtener_estadisticas
from unigestionAPP.view.auth_view import obtener_usuario

def estadisticas_view(request):
    usuario = obtener_usuario(request)
    if not usuario:
        return redirect('login')
    
    contexto = obtener_estadisticas(usuario)

    return render(request,'pages/estadisticas.html',contexto)