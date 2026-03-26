from django.core.management import BaseCommand
from faker import Faker
import random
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
                apellido = faker.last_name_common(),
                email = faker.email(),
                password = faker.password(length=50),
                foto = None
            )
            usuarios.append(usuario)
        
        
            



        self.stdout.write(self.style.SUCCESS('Generados exitosamente'))