from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import (
    Usuario,
    EdificioAula,
    Materia,
    Evaluacion,
    Horario,
    InfoAcademica,
    Nota,
    Profesor,
    Tarea
)
# Register your models here.
@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    model = Usuario
    list_display = ('email','nombre','apellido','is_staff','is_active')
    list_filter = ('is_staff','is_active')
    ordering = ('email',)

    fieldsets = (
        (None,{'fields':('email','password')}),
        ('Información personal',{'fields':('nombre','apellido','foto')}),
        ('Permisos',{'fields':('is_staff','is_active','is_superuser','groups','user_permissions')}),
        ('Fechas',{'fields':('last_login','fecha_registro')}),
    )
    add_fieldsets= (
        (None,{
            'classes':('wide',),
            'fields':('email','nombre','apellido','foto','password1','password2','is_staff','is_active')
        }),
    )

    search_fields = ('email','nombre','apellido')

    
admin.site.register(Profesor)
admin.site.register(EdificioAula)
admin.site.register(InfoAcademica)
admin.site.register(Materia)
admin.site.register(Evaluacion)
admin.site.register(Horario)
admin.site.register(Tarea)
admin.site.register(Nota)