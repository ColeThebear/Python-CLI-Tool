# Handles the main application setup and configuration for the Flask Dashboard

import os
import secrets

from auth import db
from auth.routes import auth_bp
from flask import Flask, redirect, url_for


def create_app():
    app = Flask(__name__)

    app.secret_key = os.environ.get("SECRET_KEY")
    if not app.secret_key:
        app.secret_key = secrets.token_hex(32)
        app.logger.warning(
            "SECRET_KEY is not set. Using a temporary key, so logins are lost on restart."
        )

    # Stops other sites from sending the login cookie with their form posts.
    # Once the site runs over HTTPS, also set SESSION_COOKIE_SECURE to True.
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

    app.config["DATABASE_PATH"] = os.path.abspath(os.environ.get("DATABASE_PATH", "users.db"))
    db.init_db(app.config["DATABASE_PATH"])

    app.register_blueprint(auth_bp)

    @app.route("/")
    def index():
        return redirect(url_for("auth.dashboard"))

    return app


if __name__ == "__main__":
    # Debug mode lets visitors run code on this machine, so it must be switched on explicitly
    create_app().run(debug=os.environ.get("FLASK_DEBUG") == "1")
