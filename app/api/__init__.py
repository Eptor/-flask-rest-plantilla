from flask import Blueprint
from .resources.users import bp as users_bp
from .resources.auth import bp as auth_bp


def register_api(app):
    api_bp = Blueprint("api", __name__, url_prefix="/api")

    # Registrar recursos
    api_bp.register_blueprint(users_bp)
    api_bp.register_blueprint(auth_bp)

    app.register_blueprint(api_bp)
