from flask import Blueprint, request
from werkzeug.security import check_password_hash
from flask_jwt_extended import create_access_token
from app.api.repositories.user_repo import get_user_by_email

bp = Blueprint("auth", __name__, url_prefix="/auth")


@bp.post("/login")
def login():
    data = request.get_json() or {}
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return {"message": "Email y password son requeridos"}, 400

    user = get_user_by_email(email)
    if not user or not check_password_hash(user.password_hash, password):
        return {"message": "Credenciales inválidas"}, 401

    token = create_access_token(identity={"sub": user.id, "email": user.email})
    return {"access_token": token}
