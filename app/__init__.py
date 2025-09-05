from flask import Flask
from .config import settings
from .extensions import db, migrate, jwt, cors
from .errors import register_error_handlers
from .api import register_api

def create_app(config_name=None):
    app = Flask(__name__)
    app.config.from_object(settings(config_name))

    # Inicializar extensiones
    db.init_app(app)
    migrate.init_app(app, db)
    cors.init_app(app)
    jwt.init_app(app)

    # Registrar API y manejadores de errores
    register_api(app)
    register_error_handlers(app)

    return app
