from unigestionAPP.models import Horario,EdificioAula,Materia
from unigestionAPP.services.creacion.añadir_horario_services import obtener_dias,obtener_materia,edificios_aulas
from unigestionAPP.view.auth_view import obtener_usuario
from django.shortcuts import render,redirect
from django.contrib import messages


def añadir_horario_view(request):
    usuario = obtener_usuario(request)

    if not usuario:
        return redirect('login')
    
    dias = obtener_dias()
    materias = obtener_materia(usuario)
    edificiosAulas = edificios_aulas(usuario)
    context = {
        'dias':dias,
        'materias':materias,
        'edificiosAulas':edificiosAulas,

    }

    if request.method == "POST":
        materia_id = request.POST.get('materia')
        dia_de_semana = request.POST.get('dia_de_semana')
        hora_inicio = request.POST.get('hora_inicio')
        hora_final = request.POST.get('hora_final')
        
        edificio_aula_id = request.POST.get('edificio_aula')
        nuevo_edificio = request.POST.get('nuevo_edificio')
        nuevo_aula = request.POST.get('nuevo_aula')
        
        if not materia_id:
            messages.error(request,'Debes seleccionar una materia')
            return render(request,'pages/creacion/añadir_horario.html',context)
        if not dia_de_semana:
            messages.error(request,'Debes indicar un dia de la semana')
            return render(request,'pages/creacion/añadir_horario.html',context)
        if not hora_inicio or not hora_final:
            messages.error(request,'Debes indicar la hora de inicio y final')
            return render(request,'pages/creacion/añadir_horario.html',context)
        
        if hora_final <= hora_inicio:
            messages.error(request,'La hora final debe ser mayor a la hora inicial')
            return render(request,'pages/creacion/añadir_horario.html',context)
        
        if (nuevo_edificio and not nuevo_aula):
            messages.error(request,'debes de ingresar el aula')
            return render(request,'pages/creacion/añadir_horario.html',context)
        
        try:
            materia = Materia.objects.get(pk=materia_id, usuario=usuario)
        except Materia.DoesNotExist:
            messages.error(request, 'La materia seleccionada no es válida')
            return render(request, 'pages/creacion/añadir_horario.html', context)
        
        if edificio_aula_id and nuevo_aula:
            messages.error(request,'No se permiten ambas opciones. Debes crear una nueva o elegir existente.')
            return render(request,'pages/creacion/añadir_horario.html',context)
        edificio_aula = None

        
        
        if nuevo_aula:
            edificio_aula,creado = EdificioAula.objects.get_or_create(
                usuario=usuario,
                nombre_edificio = nuevo_edificio if nuevo_edificio else None,
                aula = nuevo_aula

            )
        elif edificio_aula_id:
            try:
                edificio_aula = EdificioAula.objects.get(pk=edificio_aula_id,usuario=usuario)
            except EdificioAula.DoesNotExist:
                messages.error(request,'El edificio/aula seleccionado no es válido')
                return render(request,'pages/creacion/añadir_horario.html',context)
            

        Horario.objects.create(
            materia = materia,
            dia_de_semana=dia_de_semana,
            hora_inicio = hora_inicio,
            hora_final=hora_final,
            edificio_aula=edificio_aula,
        )
        messages.success(request,'Horario añadido correctamente')
        return redirect('Dashboard')
    return render(request,'pages/creacion/añadir_horario.html',context)

