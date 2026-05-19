from django.core.management import BaseCommand
from faker import Faker
import random
from datetime import time
from unigestionAPP.models import (
    Usuario, InfoAcademica,
    Profesor, Materia,
    EdificioAula, Horario,
    Tarea, Evaluacion,
    Nota
)
from django.contrib.auth.hashers import make_password


class Command(BaseCommand):
    help = 'Genera datos de prueba (fake) para los modelos del proyecto'

    def handle(self, *args, **kwargs):
        faker = Faker('es_ES')

        CARRERAS = [
            'Ingeniería en Sistemas',
            'Medicina',
            'Derecho',
            'Arquitectura',
            'Psicología',
            'Administración de Empresas',
            'Contabilidad',
            'Ingeniería Industrial',
            'Educación',
            'Mercadeo',
            'Odontología',
            'Enfermería',
        ]

        # Crear usuarios
        usuarios = []
        for _ in range(10):
            email = faker.unique.email()
            usuario = Usuario.objects.create(
                nombre=faker.first_name(),
                apellido=faker.last_name(),
                email=email,
                password=make_password(faker.password(length=12)),
                foto=None,
                verificado=True,
            )
            usuarios.append(usuario)

        # Crear info académica
        for u in usuarios:
            InfoAcademica.objects.get_or_create(
                usuario=u,
                defaults={
                    'carrera': random.choice(CARRERAS),
                    'semestre': random.randint(1, 10),
                }
            )

        # Crear profesores (asociados a un usuario)
        profesores = []
        for u in usuarios:
            for _ in range(2):
                profesor = Profesor.objects.create(
                    nombre=faker.first_name(),
                    apellido=faker.last_name(),
                    usuario=u,
                )
                profesores.append(profesor)

        NOMBRES_MATERIAS = [
            'Programación',
            'Inglés',
            'Español',
            'Cálculo I',
            'Cálculo II',
            'Trigonometría',
            'Taller',
            'Filosofía',
            'Cálculo Diferencial',
            'Introducción Universitaria',
        ]

        # Crear materias (cada usuario tiene sus propios profesores)
        materias = []
        for u in usuarios:
            profesores_usuario = [p for p in profesores if p.usuario == u]
            nombres_usados = set()
            for _ in range(3):
                nombre = random.choice(NOMBRES_MATERIAS)
                if nombre in nombres_usados:
                    continue
                nombres_usados.add(nombre)
                materia = Materia.objects.create(
                    nombre=nombre,
                    profesor=random.choice(profesores_usuario) if profesores_usuario else None,
                    usuario=u,
                    activa=faker.boolean(chance_of_getting_true=70),
                )
                materias.append(materia)

        EDIFICIOS = [
            'Torre Administrativa',
            'Biblioteca Central Pedro Mir',
            'Facultad de Ciencias Jurídicas y Políticas',
            'Edificio de Laboratorios e Ingenierías',
            'Biblioteca Emilio Rodríguez Demorizi',
            None,
        ]
        AULAS = ['1A', '2A', '3A', '1B', '2B', '3B', '1C', '2C', '3C']

        edificioaulas = []
        for _ in range(10):
            edificioaula = EdificioAula.objects.create(
                nombre_edificio=random.choice(EDIFICIOS),
                aula=random.choice(AULAS),
            )
            edificioaulas.append(edificioaula)

        DIAS = ['LUN', 'MAR', 'MIE', 'JUE', 'VIE', 'SAB', 'DOM']

        HORARIOS_VALIDOS = [
            (time(7, 0), time(9, 0)),
            (time(8, 0), time(10, 0)),
            (time(9, 0), time(11, 0)),
            (time(10, 0), time(12, 0)),
            (time(11, 0), time(13, 0)),
            (time(13, 0), time(15, 0)),
            (time(14, 0), time(16, 0)),
            (time(15, 0), time(17, 0)),
            (time(16, 0), time(18, 0)),
            (time(17, 0), time(19, 0)),
            (time(18, 0), time(20, 0)),
            (time(19, 0), time(21, 0)),
        ]

        # Crear horarios — se genera un horario por iteración (corregido)
        for _ in range(20):
            inicio, fin = random.choice(HORARIOS_VALIDOS)
            Horario.objects.create(
                materia=random.choice(materias),
                dia_de_semana=random.choice(DIAS),
                hora_inicio=inicio,
                hora_final=fin,
                edificio_aula=random.choice(edificioaulas),
            )

        TITULOS_TAREAS = [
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
        PRIORIDADES = ['ALTA', 'MEDIA', 'BAJA']
        DESCRIPCIONES = [
            'Desarrollar el contenido solicitado de forma clara.',
            'Presentar el trabajo con buena estructura.',
            'Incluir ejemplos relacionados con el tema.',
        ]

        for _ in range(20):
            Tarea.objects.create(
                materia=random.choice(materias),
                titulo=random.choice(TITULOS_TAREAS),
                prioridad=random.choice(PRIORIDADES),
                descripcion=random.choice(DESCRIPCIONES),
                fecha_vencimiento=faker.date_between(start_date='today', end_date='+60d'),
                completada=faker.boolean(chance_of_getting_true=25),
            )

        TITULOS_EVALUACIONES = ['Examen parcial', 'Evaluación final', 'Quiz de la unidad']
        TIPOS = ['EX', 'PR', 'OT']

        evaluaciones = []
        for materia in materias:
            # Máximo 2 evaluaciones por materia para no superar 100% de ponderación
            ponderacion_restante = 100
            for _ in range(2):
                if ponderacion_restante <= 0:
                    break
                ponderacion = min(random.choice([10, 20, 30, 40, 50]), ponderacion_restante)
                evaluacion = Evaluacion.objects.create(
                    titulo=random.choice(TITULOS_EVALUACIONES),
                    tipo=random.choice(TIPOS),
                    fecha=faker.date_between(start_date='today', end_date='+30d'),
                    ponderacion=ponderacion,
                    materia=materia,
                )
                evaluaciones.append(evaluacion)
                ponderacion_restante -= ponderacion

        for e in evaluaciones:
            if faker.boolean(chance_of_getting_true=60):
                Nota.objects.get_or_create(
                    evaluacion=e,
                    defaults={'valor': round(random.uniform(60, 100), 2)},
                )

        self.stdout.write(self.style.SUCCESS('Datos generados exitosamente'))