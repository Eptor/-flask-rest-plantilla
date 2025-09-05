# app/utils/responses.py
from __future__ import annotations
from typing import Any, Dict, Optional
from flask import jsonify, make_response


def json_response(data: Dict[str, Any] | list, status: int = 200):
    """
    Respuesta JSON estándar.
    """
    return make_response(jsonify(data), status)


def success(
    message: str = "OK", data: Optional[Dict[str, Any] | list] = None, status: int = 200
):
    """
    Envoltorio de éxito consistente.
    """
    payload = {"message": message}
    if data is not None:
        payload["data"] = data
    return json_response(payload, status=status)


def created(data: Dict[str, Any] | list, location: Optional[str] = None):
    """
    201 Created con opcional Location.
    """
    resp = json_response(data, status=201)
    if location:
        resp.headers["Location"] = location
    return resp


def error(
    message: str = "Error", status: int = 400, details: Optional[Dict[str, Any]] = None
):
    """
    Envoltorio de error consistente.
    """
    payload = {"message": message}
    if details:
        payload["details"] = details
    return json_response(payload, status=status)
