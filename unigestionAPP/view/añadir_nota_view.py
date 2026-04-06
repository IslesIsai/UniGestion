from unigestionAPP.view.auth_view import obtener_usuario
from unigestionAPP.services.creacion.añadir_nota_services import obtener_evaluaciones
from django.shortcuts import render,redirect
from unigestionAPP.models import Evaluacion,Nota
from django.contrib import messages
def añadir_nota_view(request):
    usuario = obtener_usuario(request)
    
    if not usuario:
        return redirect('login')
    
    evaluaciones = obtener_evaluaciones(usuario)

    if request.method == 'POST':
        valor = request.POST.get('valor')
        evaluacion_id = request.POST.get('evaluacion')

        try:
           evaluacion= Evaluacion.objects.get(pk = evaluacion_id,materia__usaurio=usuario)
        except Evaluacion.DoesNotExist:
            messages.error(request,'Evaluacion inválida')
            return redirect('añadir_nota')

        if Nota.objects.filter(evaluacion=evaluacion).exists():
            messages.error(request,'Evaluación con nota ya registrada')
            return redirect('añadir_nota')

        Nota.objects.create(
        valor=valor,
        evaluacion=evaluacion
        )
        
        messages.success(request,'Nota agregada correctamente')
        return redirect('Tareas')
    
    contexto = {
        'evaluaciones':evaluaciones,
    }
    return render(request,'pages/creacion/añadir_nota.html',contexto)