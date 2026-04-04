from unigestionAPP.models import Materia
from django.shortcuts import render,get_object_or_404,redirect
from unigestionAPP.services.detalles_materias_services import horario_materia
from unigestionAPP.view.auth_view import obtener_usuario

def detalle_materia(request,materia_id):
<<<<<<< HEAD
    dia = request.GET.get('dia','')
=======
    usuario = obtener_usuario(request)

    if not usuario:
        return redirect('login')
    
    dia = request.GET.get('dia','').strip()
>>>>>>> 53040d9e22f437921236d9efb7ab6c22a2ceb246
    
    horarios = None
 

    materia = get_object_or_404(Materia,id=materia_id)
    if dia:
        horarios = horario_materia(
            materia=materia,
            dia=dia
    )
        
    contexto ={
        'materia':materia,
        'horarios':horarios,
        'dia_seleccionado':dia,
    }
    return render(request,'pages/detalles.html',contexto)