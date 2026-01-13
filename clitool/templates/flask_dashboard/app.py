# Handles the main application setup and configuration for the Flask Dashboard

from flask import Flask
from auth.routes import auth_bp

def create_app():
    app = Flask(__name__)
    app.secret_key = "change-this-key"
    app.register_blueprint(auth_bp)
    return app

if __name__ == "__main__":
    create_app().run(debug=True)