from app.extensions import db
from app.models.user import User


def create_user(email: str, name: str, password_hash: str) -> User:
    user = User(email=email, name=name, password_hash=password_hash)
    db.session.add(user)
    db.session.commit()
    return user


def get_user_by_email(email: str) -> User | None:
    return User.query.filter_by(email=email).first()


def list_users(page: int, per_page: int):
    return User.query.paginate(page=page, per_page=per_page, error_out=False)
