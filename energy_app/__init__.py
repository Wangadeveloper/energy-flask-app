from flask import Flask
from energy_app.routes import main

def create_app():
    app = Flask(__name__)
    app.register_blueprint(main)
    app.config['SECRET_KEY'] = 'supersecretkey'
    return app
