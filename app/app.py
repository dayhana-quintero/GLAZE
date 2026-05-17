"""Flask application factory and bootstrap."""

from flask import Flask, redirect, render_template, url_for

from app.admin.routes import admin_bp
from app.auth.routes import auth_bp
from app.catalog.routes import catalog_bp
from app.config import Config
from app.extensions import csrf, db, login_manager, migrate
from app.orders.routes import orders_bp
from app.payments.routes import payments_bp


def create_app(config_class: type[Config] = Config) -> Flask:
    """Create and configure the Flask application instance."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    register_extensions(app)
    register_blueprints(app)
    register_error_handlers(app)

    return app


def register_extensions(app: Flask) -> None:
    """Bind shared Flask extensions to the application."""
    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)
    login_manager.init_app(app)
    configure_login_manager()


def register_blueprints(app: Flask) -> None:
    """Register domain blueprints."""
    app.register_blueprint(catalog_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(orders_bp)
    app.register_blueprint(payments_bp)


def register_error_handlers(app: Flask) -> None:
    """Register basic application-wide error handlers."""

    @app.errorhandler(404)
    def not_found(_error):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def internal_error(_error):
        db.session.rollback()
        return render_template("errors/500.html"), 500


def configure_login_manager() -> None:
    """Configure the minimal Flask-Login callbacks required at startup."""

    @login_manager.user_loader
    def load_user(_user_id: str):
        return None

    @login_manager.unauthorized_handler
    def unauthorized():
        return redirect(url_for("auth.login"))
