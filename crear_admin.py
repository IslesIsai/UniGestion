import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'UniGestion.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 
                                  email='islesisai@gmail.com', 
                                  password='admin123123')
    print("Superusuario creado exitosamente.")
else:
    print("El superusuario 'admin' ya existe.")