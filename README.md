# Flask REST

API REST construida con **Flask**, **SQLAlchemy** y **Flask-Migrate**, organizada en una arquitectura modular con `resources`, `services` y `repositories`.  
Incluye autenticación con **JWT** y helpers para respuestas uniformes.


## 📂 Estructura del proyecto

- `app/`
    - `__init__.py` — App factory
    - `api/` — Recursos HTTP
        - `resources/` — Endpoints (auth, users, etc.)
        - `repositories/` — Acceso a datos
        - `services/` — Lógica de negocio
    - `models/` — Modelos SQLAlchemy
    - `utils/` — Helpers
    - `config.py` — Configuración (dev/prod)
    - `extensions.py` — Inicialización de extensiones
    - `errors.py` — Manejo centralizado de errores
    - `auth.py` — Helpers de autenticación
- `migrations/` — Alembic (Flask-Migrate)
- `requirements.txt`
- `.env`
- `.flaskenv`
- `manage.py` — CLI personalizada
- `wsgi.py` — Punto de entrada WSGI

## ⚙️ Configuración

### Variables de entorno

📄 `.flaskenv` (para CLI de Flask):

```ini
FLASK_APP=wsgi.py
FLASK_ENV=development
FLASK_DEBUG=1
```
📄 `.env` (para configuración de la app):
```ini
JWT_SECRET_KEY=super-secreto-cámbialo
DATABASE_URL=sqlite:///dev.db
```

## 🔧 Instalación

Clona el repo e instala dependencias:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Inicializa la base de datos:

```bash
flask --app wsgi db init
flask --app wsgi db migrate -m "init"
flask --app wsgi db upgrade
```

Crea un usuario demo:

```bash
python manage.py seed
```


## Ejecutar el servidor

```bash
flask --app wsgi run --debug
```

Servidor en: http://localhost:5000

## Endpoints principales

### Autenticación

- `POST /api/auth/login` — Devuelve JWT (requiere email y password)

### Usuarios

- `POST /api/users` — Crear usuario
- `GET /api/users` — Listar usuarios
- `GET /api/users/me` — Datos del usuario autenticado (requiere JWT)



## Comandos útiles
### Comandos de gestión

```bash
python manage.py create-db         # Crear tablas
python manage.py drop-db           # Borrar tablas
python manage.py seed              # Insertar datos demo
python manage.py createsuperuser   # Crear usuario admin desde CLI
```


## 📦 Deploy
En producción se recomienda:

- Usar **PostgreSQL** (cambiar `DATABASE_URL` en `.env`).
- Servir la app con **gunicorn** o **uwsgi**:

```bash
gunicorn -w 4 -b 0.0.0.0:8000 wsgi:app
```
