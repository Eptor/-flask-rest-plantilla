from werkzeug.security import generate_password_hash
from app.api.repositories import user_repo


def register_user(email: str, name: str, password: str):
    if user_repo.get_user_by_email(email):
        raise ValueError("Email ya registrado")
    pwd_hash = generate_password_hash(password)
    return user_repo.create_user(email, name, pwd_hash)
