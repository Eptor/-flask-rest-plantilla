from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required
from app.api.services.user_service import register_user
from app.api.repositories.user_repo import list_users

bp = Blueprint("users", __name__, url_prefix="/users")


@bp.post("")
def create_user():
    data = request.get_json() or {}
    email = data.get("email")
    name = data.get("name")
    password = data.get("password")

    # Validación básica
    if not email or not name or not password:
        return {"message": "Faltan campos obligatorios"}, 400

    try:
        user = register_user(email, name, password)
    except ValueError as e:
        return {"message": str(e)}, 400

    return {
        "id": user.id,
        "email": user.email,
        "name": user.name,
        "is_active": user.is_active,
        "created_at": user.created_at.isoformat(),
    }, 201


@bp.get("")
@jwt_required(optional=True)
def get_users():
    page_param = current_app.config.get("PAGINATION_PAGE_PARAM", "page")
    page = int(request.args.get(page_param, 1))
    per_page = int(
        request.args.get("per_page", current_app.config.get("PAGINATION_PAGE_SIZE", 20))
    )

    pagination = list_users(page, per_page)

    return jsonify(
        {
            "items": [
                {
                    "id": u.id,
                    "email": u.email,
                    "name": u.name,
                    "is_active": u.is_active,
                    "created_at": u.created_at.isoformat(),
                }
                for u in pagination.items
            ],
            "page": pagination.page,
            "pages": pagination.pages,
            "total": pagination.total,
        }
    )
