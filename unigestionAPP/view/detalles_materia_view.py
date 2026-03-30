from unigestionAPP.models import Materia
from django.shortcuts import render,get_object_or_404
from unigestionAPP.services.detalles_materias_services import horario_materia

def detalle_materia(request,materia_id):
    dia = request.GET.get('dia','').strip()
    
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