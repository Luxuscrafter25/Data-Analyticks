from flask import Flask
from flask_cors import CORS
from config import config_by_name
from app.extensions import db, migrate
from app.cli import register_commands
from app.api import api_bp
from app.web import web_bp
from app.errors import register_error_handlers

def create_app(config_name="default"):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_by_name[config_name])
    db.init_app(app)
    migrate.init_app(app, db)
    CORS(app, resources={r"/api/*": {"origins": app.config["CORS_ORIGINS"]}})
    app.register_blueprint(api_bp, url_prefix="/api/v1")
    app.register_blueprint(web_bp)
    register_error_handlers(app)
    register_commands(app)
    with app.app_context():
        from app import models
        db.create_all()
        if app.config.get("SEED_DEMO_DATA"):
            from app.services.seed_service import seed_demo_data
            seed_demo_data()
    return app
