from flask import jsonify
def register_error_handlers(app):
    @app.errorhandler(404)
    def not_found(_error):
        if _error.__class__.__module__.startswith("werkzeug"):
            return jsonify(error="Resource not found"), 404
        return jsonify(error="Page not found"), 404
    @app.errorhandler(500)
    def server_error(_error):
        return jsonify(error="Internal server error"), 500
