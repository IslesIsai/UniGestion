from django.shortcuts import render,get_object_or_404
from unigestionAPP.services.materias_services import obtener_materias

def lista_materias(request):
    estado = request.GET.get('estado','')
    
    materias = obtener_materias(
        estado = estado if estado else None
    )
    contexto = {
        'estado':estado,
        'materias':materias
    }
    return render(request,'pages/materias.html',contexto)

