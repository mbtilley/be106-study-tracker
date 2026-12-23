from pathlib import Path
import os

from dotenv import load_dotenv
from flask import Flask

from .config import CONFIGS
from .extensions import db, migrate


def create_app(config_name="development"):
    load_dotenv(Path(__file__).resolve().parent.parent / ".env")
    app = Flask(__name__)
    config = CONFIGS[config_name]
    app.config.from_object(config)
    app.config["CONFIG_NAME"] = config_name
    app.config["SQLALCHEMY_DATABASE_URI"] = config.database_uri()
    app.config["SECRET_KEY"] = config.secret_key()
    jwt_secret = os.getenv("JWT_SECRET")
    if not jwt_secret or len(jwt_secret.encode()) < 32:
        raise RuntimeError("JWT_SECRET must contain at least 32 bytes")
    app.config["JWT_SECRET"] = jwt_secret
    db.init_app(app)
    migrate.init_app(app, db)

    from .blueprints.main import bp

    app.register_blueprint(bp)
    return app
