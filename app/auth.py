from flask_jwt_extended import get_jwt_identity
from app.api.repositories.user_repo import get_user_by_email


def current_user():
    """
    Retorna el usuario actual basado en el JWT.
    """
    identity = get_jwt_identity()
    if not identity:
        return None
    email = identity.get("email")
    return get_user_by_email(email)
