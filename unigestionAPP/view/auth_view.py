from django.contrib import messages
from django.shortcuts import render,redirect
from unigestionAPP.models import Usuario
from django.contrib.auth.hashers import make_password, check_password
from django.core.mail import send_mail
from django.conf import settings
import random

def obtener_usuario(request):
    usuario = request.session.get("usuario_id")
    if not usuario:
        return None
    try:
        return Usuario.objects.get(pk=usuario)
    except Usuario.DoesNotExist:
        return None
    

def registro(request):
    usuario = obtener_usuario(request)
    if usuario:
        return redirect('Dashboard')
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        apellido = request.POST.get('apellido')
        email = request.POST.get('email').strip().lower()
        password = request.POST.get('password')
        password2 = request.POST.get('password2')
    
        if password != password2:
            messages.error(request,'Contraseñas no coinciden')
            return render(request,"pages/usuarios/registro.html")
    
        if Usuario.objects.filter(email=email).exists():
            messages.error(request,'Ese correo ya está registrado')
            return render(request,"pages/usuarios/registro.html")

        caracteres = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'
        codigo = ''.join(random.choices(caracteres, k=6))

        user = Usuario(nombre=nombre,
                       email=email,
                       apellido=apellido,
                       password=make_password(password),
                       codigo_verificacion=codigo,
                       verificado=False)
        user.save()

        request.session['verificacion_usuario_id'] = user.pk

        try:
            send_mail(
            'Codigo de verificacion',
            f'Tu codigo de verificaciones es: {codigo}',
            settings.DEFAULT_FROM_EMAIL,
            [email],
            fail_silently=False
        )
        except Exception as e:
            messages.error(request,f'Error al enviar el correo: {e}')
            return redirect('confirmar')

        return redirect('confirmar')
    
    return render(request,'pages/usuarios/registro.html')


def inicio_sesion(request):
    usuario = obtener_usuario(request)
    if usuario:
        return redirect('Dashboard')
    if request.method == "POST":
        email = request.POST.get('email').strip().lower()
        password = request.POST.get('password')

        try:
            user = Usuario.objects.get(email=email)

            if not user.verificado:
                request.session['verificacion_usuario_id'] = user.pk
                messages.error(request,"Debes verificar tu cuenta")
                return redirect('confirmar')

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
    usuario_id = request.session.get('verificacion_usuario_id')

    if not usuario_id:
        messages.error(request,"No hay ninguna verificacion pendiente")
        return redirect('registro')
    
    try:
        usuario = Usuario.objects.get(pk=usuario_id)
    except Usuario.DoesNotExist:
        messages.error(request,'Usuario no encontrado')
        return redirect('registro')
    if request.method == 'POST':
        codigo = request.POST.get('codigo','').strip().upper()

        if codigo == usuario.codigo_verificacion:
            usuario.verificado = True
            usuario.codigo_verificacion  = None
            usuario.save()
            
            del request.session['verificacion_usuario_id']

            messages.success(request,'Cuenta verificada correctamente')
            return redirect('login')
        else:
            messages.error(request,'Código incorrecto')

    return render(request,'pages/usuarios/confirmar.html',{'usuario':usuario})

def reenviar_codigo(request):
    usuario_id = request.session.get('verificacion_usuario_id')

    if not usuario_id:
        messages.error(request,'No hay ninguna verificacion pendiente')
        return redirect('login')
    
    try:
        usuario = Usuario.objects.get(pk=usuario_id)
    except Usuario.DoesNotExist:
        messages.error(request,'Usuario no encontrado')
        return redirect('registro')
    

    caracteres = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'
    codigo = ''.join(random.choices(caracteres, k=6))
    usuario.codigo_verificacion = codigo
    usuario.save()

    send_mail(
        'Nuevo código de verificación',
        f'Tu nuevo código de verificación es : {codigo}',
        settings.DEFAULT_FROM_EMAIL,
        [usuario.email],
        fail_silently=False,
    )
    messages.success(request,'Se ha reenviado un nuevo código')
    return redirect('confirmar')

def comenzar(request):
    usuario = obtener_usuario(request)
    if usuario:
        return redirect('Dashboard')
    return render(request,'pages/usuarios/comenzar.html')