import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
class BaseConfig:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-change-this")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", f"sqlite:///{BASE_DIR / 'instance' / 'analytics.db'}")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    CORS_ORIGINS = os.getenv("CORS_ORIGINS", "*")
    SEED_DEMO_DATA = os.getenv("SEED_DEMO_DATA", "true").lower() == "true"
class DevelopmentConfig(BaseConfig):
    DEBUG = True
class TestingConfig(BaseConfig):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite://"
    SEED_DEMO_DATA = False
class ProductionConfig(BaseConfig):
    DEBUG = False
config_by_name = {"default": DevelopmentConfig, "development": DevelopmentConfig,
                  "testing": TestingConfig, "production": ProductionConfig}
