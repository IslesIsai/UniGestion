from django.contrib import messages
from django.shortcuts import render,redirect
from unigestionAPP.models import Usuario
from django.contrib.auth.hashers import make_password, check_password


def obtener_usuario(request):
    usuario = request.session.get("usuario_id")
    if not usuario:
        return None
    try:
        return Usuario.objects.get(pk=usuario)
    except Usuario.DoesNotExist:
        return None
    

def registro(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        email = request.POST.get('email').strip().lower()
        fecha_registro = request.POST.get('fecha_registro')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')
    
        if password != password2:
            return render(request,"pages/usuarios/registro.html")
    
        if Usuario.objects.filter(email=email).exists():
            return render(request,"pages/usuarios/registro.html")
    
        user = Usuario(nombre=nombre,email=email,fecha_registro=fecha_registro,password=make_password(password))
        user.save()

        return redirect('confirmar')
    
    return render(request,'pages/usuarios/registro.html')


def inicio_sesion(request):
    if request.method == "POST":
        email = request.POST.get('email').strip().lower()
        password = request.POST.get('password')

        try:
            user = Usuario.objects.get(email=email)

            if check_password(password,user.password):

                request.session['usuario_id'] = user.pk
                messages.success(request,user.nombre)

                return redirect("Dashboard")
            
            else:
                messages.error(request,"Contraseña incorrecta")
            
        except Usuario.DoesNotExist:
            messages.error(request,'Usuario no existe')

        return render(request,'pages/usuarios/login.html')
    
    return render(request,'pages/usuarios/login.html')


def cerrar_sesion(request):
    request.session.flush()
    return redirect('login')


def confirmar(request):
    return render(request,'pages/usuarios/confirmar.html')


def comenzar(request):
    return render(request,'pages/usuarios/comenzar.html')