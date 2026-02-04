"""Service application factory."""

from __future__ import annotations

import os
from flask import Flask
from dotenv import load_dotenv

from service.models import Product, db
from service.routes import bp


def create_app(test_config=None) -> Flask:
    load_dotenv()
    app = Flask(__name__, static_folder="static", template_folder="templates")

    # Default configuration
    app.config.update(
        SQLALCHEMY_DATABASE_URI=os.getenv("DATABASE_URI", "sqlite:///data.db"),
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
        TESTING=False,
    )

    if test_config:
        app.config.update(test_config)

    # init database and register routes
    db.init_app(app)
    with app.app_context():
        db.create_all()

    app.register_blueprint(bp)

    return app
