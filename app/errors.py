from flask import jsonify


def register_error_handlers(app):
    @app.errorhandler(400)
    def bad_request(err):
        return jsonify({"message": "Solicitud incorrecta", "error": str(err)}), 400

    @app.errorhandler(401)
    def unauthorized(err):
        return jsonify({"message": "No autorizado"}), 401

    @app.errorhandler(403)
    def forbidden(err):
        return jsonify({"message": "Prohibido"}), 403

    @app.errorhandler(404)
    def not_found(err):
        return jsonify({"message": "No encontrado"}), 404

    @app.errorhandler(500)
    def internal_error(err):
        return jsonify({"message": "Error interno del servidor"}), 500

    # Errores genéricos de ValueError en tu lógica
    @app.errorhandler(ValueError)
    def handle_value_error(err):
        return jsonify({"message": str(err)}), 400
