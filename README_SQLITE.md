# UniGestion con SQLite

Este proyecto fue adaptado para usar SQLite por defecto.

## Pasos

1. Crear entorno virtual.
2. Instalar dependencias:
   `pip install -r requirements.txt`
3. Ejecutar migraciones:
   `python manage.py migrate`
4. Iniciar servidor:
   `python manage.py runserver`

## Notas

- La base de datos local se crea en `db.sqlite3`.
- El correo usa backend de consola por defecto para evitar errores locales.
- Si quieres enviar correos reales, copia `.env.example` a `.env` y ajusta las variables.
