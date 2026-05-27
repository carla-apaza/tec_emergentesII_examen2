from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()


def create_app():

    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///medicontrol.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    migrate.init_app(app, db)

    # Importación de blueprints
    from app.medicos.routes import bp_medicos
    from app.pacientes.routes import bp_pacientes
    from app.citas.routes import bp_citas
    from app.core.routes import bp_core

    # Registro de blueprints
    app.register_blueprint(bp_core, url_prefix="/")
    app.register_blueprint(bp_medicos, url_prefix="/medicos")
    app.register_blueprint(bp_pacientes, url_prefix="/pacientes")
    app.register_blueprint(bp_citas, url_prefix="/citas")

    return app
