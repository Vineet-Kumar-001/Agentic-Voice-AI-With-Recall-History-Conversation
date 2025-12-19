from flask import Flask
import os
from dotenv import load_dotenv

load_dotenv()

def create_app():
    app = Flask(__name__)
    # We load the secret key directly from the environment now
    app.secret_key = os.getenv('SECRET_KEY', 'default-dev-key')

    # Register Blueprints (Routes)
    from app.routes import main
    app.register_blueprint(main)

    return app