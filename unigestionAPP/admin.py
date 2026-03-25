from django.contrib import admin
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

admin.site.register(Usuario)
admin.site.register(Profesor)
admin.site.register(EdificioAula)
admin.site.register(InfoAcademica)
admin.site.register(Materia)
admin.site.register(Evaluacion)
admin.site.register(Horario)
admin.site.register(Tarea)
admin.site.register(Nota)