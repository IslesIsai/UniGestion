from django.core.management import BaseCommand
from faker import Faker
import random
from datetime import time
from  unigestionAPP.models import (
    Usuario,InfoAcademica,
    Profesor,Materia,
    EdificioAula,Horario,
    Tarea,Evaluacion,
    Nota)

class Command(BaseCommand):
    help = 'generando datos fake para prueba de modelos'

    def handle(self, *args, **kwargs):
        faker = Faker("es_ES")

        usuarios = []
        for _ in range(10):
            usuario = Usuario.objects.create(
                nombre = faker.name(),
                apellido = faker.last_name(),
                email = faker.email(),
                password = faker.password(length=50),
                foto = None
            )
            usuarios.append(usuario)
        CARRERAS = [
    "Ingeniería en Sistemas",
    "Medicina",
    "Derecho",
    "Arquitectura",
    "Psicología",
    "Administración de Empresas",
    "Contabilidad",
    "Ingeniería Industrial",
    "Educación",
    "Mercadeo",
    "Odontología",
    "Enfermería",
]
        for i in usuarios:
            InfoAcademica.objects.get_or_create(
                carrera =  random.choice(CARRERAS),
                semestre = faker.random_number(digits=1,),
                usuario = i
            )
        
        profesores = []

        for _ in range(10):
            profesor = Profesor.objects.create(
                nombre = faker.name(),
                apellido = faker.last_name()
            )
            profesores.append(profesor)
        
        NOMBRES_MATERIAS = [
            'Progamación',
            'Inglés',
            'Español',
            'Calculo 1',
            'Calculo 2',
            'Trigonometría',
            'Taller',
            'Filosofía',
            'Cálulo diferencial',
            'introducción universitaria',
        ]

        materias = []
        for u in usuarios:
            materia = Materia.objects.create(
                nombre = random.choice(NOMBRES_MATERIAS),
                profesor = random.choice(profesores),
                usuario = u,
                activa = faker.boolean(chance_of_getting_true=50)
            )
            materias.append(materia)

        EDIFICIOS = [
            'Torre Administrativa',
            'Biblioteca Central Pedro Mir',
            'Facultad de Ciencias Jurídicas y Políticas',
            'Centros UASD',
            'Edificio de Laboratorios e Ingenierías',
            'Biblioteca Emilio Rodríguez Demorizi',
            None
        ]
        AULAS = [
            '1A',
            '2A',
            '3A',
            '1B',
            '2B',
            '3B',
            '1C',
            '2C',
            '3C',
        ]

        edificioaulas = []

        for _ in range(10):
            edificioaula = EdificioAula.objects.create(
                nombre_edificio = random.choice(EDIFICIOS),
                aula = random.choice(AULAS)
            )
            edificioaulas.append(edificioaula)

        DIAS = [
            'LUN',
            'MAR',
            'MIE',
            'JUE',
            'VIE',
            'SAB',
            'DOM',
        ]
        def generar_horario():
            horarios_validos = [
        (time(7, 0), time(8, 0)),
        (time(7, 0), time(9, 0)),
        (time(7, 0), time(10, 0)),

        (time(8, 0), time(9, 0)),
        (time(8, 0), time(10, 0)),
        (time(8, 0), time(11, 0)),

        (time(9, 0), time(10, 0)),
        (time(9, 0), time(11, 0)),
        (time(9, 0), time(12, 0)),

        (time(10, 0), time(11, 0)),
        (time(10, 0), time(12, 0)),
        (time(10, 0), time(13, 0)),

        (time(11, 0), time(12, 0)),
        (time(11, 0), time(13, 0)),
        (time(11, 0), time(14, 0)),

        (time(13, 0), time(14, 0)),
        (time(13, 0), time(15, 0)),
        (time(13, 0), time(16, 0)),

        (time(14, 0), time(15, 0)),
        (time(14, 0), time(16, 0)),
        (time(14, 0), time(17, 0)),

        (time(15, 0), time(16, 0)),
        (time(15, 0), time(17, 0)),
        (time(15, 0), time(18, 0)),

        (time(16, 0), time(17, 0)),
        (time(16, 0), time(18, 0)),
        (time(16, 0), time(19, 0)),

        (time(17, 0), time(18, 0)),
        (time(17, 0), time(19, 0)),
        (time(17, 0), time(20, 0)),

        (time(18, 0), time(19, 0)),
        (time(18, 0), time(20, 0)),
        (time(18, 0), time(21, 0)),

        (time(19, 0), time(20, 0)),
        (time(19, 0), time(21, 0)),
    ]

            return random.choice(horarios_validos)

        inicio,fin = generar_horario()

        for _ in range(10):
            Horario.objects.create(
                materia = random.choice(materias),
                dia_de_semana = random.choice(DIAS),
                hora_inicio = inicio,
                hora_final = fin,
                edificio_aula = random.choice(edificioaulas)
            )

        TITULOS =[
            'Investigación sobre energía renovable',
        'Resumen del capítulo 3',
        'Análisis del sistema operativo',
        'Práctica de ejercicios',
        'Desarrollo del proyecto final',
        'Presentación grupal',
        'Ensayo argumentativo',
        'Informe de lectura',
        'Exposición oral',
        'Resolución de problemas',
        ]

        PRIORIDAD = [
            'ALTA',
            'MEDIA',
            'BAJA',
        ]

        DESCRIPCIONES = [
            'Desarrollar el contenido solicitado de forma clara.',
            'Presentar el trabajo con buena estructura.',
            'Incluir ejemplos relacionados con el tema.',
        ]
        for _ in range(10):
            Tarea.objects.create(
                materia = random.choice(materias),
                titulo = random.choice(TITULOS),
                prioridad = random.choice(PRIORIDAD),
                descripcion = random.choice(DESCRIPCIONES),
                fecha_vencimiento = faker.date(),
                completada = faker.boolean(chance_of_getting_true=25)
            )
        
        

        TITULOS_EVALUACIONES =[
            'Examen parcial',
        'Evaluación final',
        'Quiz de la unidad',
        ]
        TIPO = [
            'EX',
            'PR',
            'OT'
        ]
        PONDERACION = [
            10,20,30,40,50,60,
        ]
        evaluaciones = []
        for _ in range(10):
            evaluacion = Evaluacion.objects.create(
                titulo = random.choice(TITULOS_EVALUACIONES),
                tipo = random.choice(TIPO),
                fecha = faker.date_between(start_date='today',end_date='+30d'),
                ponderacion = random.choice(PONDERACION),
                materia = random.choice(materias)
            )
            evaluaciones.append(evaluacion)

        for e in evaluaciones:
            Nota.objects.get_or_create(
                valor = round(random.uniform(60,100),2),
                evaluacion = e
            )

        self.stdout.write(self.style.SUCCESS('Generados exitosamente'))