from django.db import models
from django.core.validators import MinValueValidator,MaxValueValidator
# Create your models here.

class Usuario(models.Model):
    nombre = models.CharField(max_length=150)

    apellido = models.CharField(max_length=150,blank=True)

    email = models.EmailField(unique=True,null=False,blank=False)

    password = models.CharField(max_length=255,null=False,blank=False)

    foto = models.ImageField(upload_to='perfiles/',blank=True,null=True)

    fecha_registro = models.DateTimeField(auto_now_add=True)

    verificado = models.BooleanField(default=False)

    codigo_verificacion = models.CharField(max_length=6,blank=True,null=True)
    def __str__(self):
        return f'Nombre completo: {self.nombre} {self.apellido} - Email:{self.email}'
    

class InfoAcademica(models.Model):
    carrera = models.CharField(max_length=255)

    semestre = models.PositiveIntegerField(
        validators=[MinValueValidator(1),MaxValueValidator(10)]
    )

    usuario = models.OneToOneField(Usuario,on_delete=models.CASCADE)

    def __str__(self):
        return f'Carrera: {self.carrera}, Semestre: {self.semestre}'

class Profesor(models.Model):
    nombre = models.CharField(max_length=100)

    apellido = models.CharField(max_length=150)

    usuario = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        related_name='profesores'
    )
    class Meta:
        unique_together = ('usuario','nombre','apellido')
        
    def __str__(self):
        return f'Nombre: {self.nombre}, Apellido: {self.apellido}'
    

class Materia(models.Model):
    nombre = models.CharField(max_length=255)

    profesor = models.ForeignKey(Profesor,on_delete=models.SET_NULL,null=True)

    usuario = models.ForeignKey(Usuario,on_delete=models.CASCADE,related_name='materias')
    
    activa = models.BooleanField(default=True)
    
    class Meta:
        unique_together = ('usuario', 'nombre')
    
    def __str__(self):
        return self.nombre

class EdificioAula(models.Model):
    nombre_edificio = models.CharField(max_length=150,blank=True,null=True)

    aula = models.CharField(max_length=50)

    usuario = models.ForeignKey(Usuario,on_delete=models.CASCADE,related_name='aulas')    

    def __str__(self):
        return f'{self.nombre_edificio} - {self.aula}'
class Horario(models.Model):
    materia = models.ForeignKey(Materia,on_delete=models.CASCADE,related_name='horarios')

    dias = [
        ('LUN','Lunes'),
        ('MAR','Martes'),
        ('MIE','Miércoles'),
        ('JUE','Jueves'),
        ('VIE','Viernes'),
        ('SAB','Sábado'),
        ('DOM','Domingo'),
    ]
    dia_de_semana = models.CharField(max_length=10,choices=dias)

    hora_inicio = models.TimeField()

    hora_final = models.TimeField()

    edificio_aula = models.ForeignKey(EdificioAula,on_delete=models.SET_NULL,null=True,blank=True)

    def __str__(self):
        return f'{self.materia.nombre} - {self.dia_de_semana}'
    


class Tarea(models.Model):
    materia = models.ForeignKey(Materia,on_delete=models.CASCADE,related_name='tareas')

    titulo = models.CharField(max_length=200)

    PRIORIDADES = [
            ('ALTA','Alta'),
            ('MEDIA','Media'),
            ('BAJA','Baja'),]
    
    prioridad = models.CharField(
        max_length=10,
        choices=PRIORIDADES,
        default='MEDIA')

    descripcion = models.TextField(blank=True,null=True)

    fecha_vencimiento = models.DateField()

    completada = models.BooleanField(default=False)

    def __str__(self):
        return f'Titulo:{self.titulo},descripción:{self.descripcion}\n Estado:{"Pendiente" if self.completada == False else "Completado"}'
    

class Evaluacion(models.Model):
    titulo = models.CharField(max_length=200)

    tipos = [
        ('EX','Examen'),
        ('PR','Proyecto'),
        ('OT','Otro'),
    ]
    tipo = models.CharField(max_length=15,choices=tipos)

    fecha = models.DateField()

    ponderacion = models.DecimalField(max_digits=5,decimal_places=2,default=0,validators=[
        MinValueValidator(0),
        MaxValueValidator(100)
    ])

    materia = models.ForeignKey(Materia,on_delete=models.CASCADE,related_name='evaluaciones')

    def __str__(self):
        return f'Titulo: {self.titulo},Tipo:{self.tipo}'
    
class Nota(models.Model):
    valor = models.DecimalField(max_digits=5,decimal_places=2,validators=[
        MinValueValidator(0),
        MaxValueValidator(100)
    ] ,blank=True,null=True)

    evaluacion = models.OneToOneField(Evaluacion,on_delete=models.CASCADE,related_name='nota')

    def __str__(self):
        return f'Nota: {self.valor} ,Evaluacion: {self.evaluacion.titulo}'