from flask import Flask
from config.settings import Config
from database.db import db
from database.seed import seed_initial_data
from apps.ussd_app import ussd_bp
from apps.web_dashboard import dashboard_bp


def create_app() -> Flask:
    app = Flask(__name__, template_folder="../templates", static_folder="../static")
    app.config.from_object(Config)
    db.init_app(app)
    app.register_blueprint(ussd_bp)
    app.register_blueprint(dashboard_bp)
    with app.app_context():
        db.create_all()
        seed_initial_data()
    return app