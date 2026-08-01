from flask import Flask, send_from_directory, jsonify
from flask_swagger import swagger
from flask_swagger_ui import get_swaggerui_blueprint
from werkzeug.exceptions import HTTPException
from dotenv import load_dotenv
import os

from .extensions import ma, limiter, cache
from .models import db
from .blueprints.customers import customers_bp
from .blueprints.cars import cars_bp
from .blueprints.mechanics import mechanics_bp
from .blueprints.service_tickets import service_tickets_bp
from .blueprints.inventory import inventory_bp
from .utils.helpers import handle_http_exception

load_dotenv()

# Swagger UI Configuration
SWAGGER_URL = os.getenv('SWAGGER_URL', '/api/docs')
API_URL = '/static/swagger.yaml'

swaggerui_blueprint = get_swaggerui_blueprint(
    SWAGGER_URL,
    API_URL,
    config={
        'app_name': 'Mechanic Shop API'
    }
)

def create_app(config_name):
    app = Flask(__name__)
    app.config.from_object(f'config.{config_name}')
    
    # Initialize extensions
    ma.init_app(app)
    db.init_app(app)
    limiter.init_app(app)
    cache.init_app(app)
    
    # Register resource blueprints
    app.register_blueprint(customers_bp, url_prefix='/customers')
    app.register_blueprint(cars_bp, url_prefix='/cars')
    app.register_blueprint(mechanics_bp, url_prefix='/mechanics')
    app.register_blueprint(service_tickets_bp, url_prefix='/service_tickets')
    app.register_blueprint(inventory_bp, url_prefix='/inventory')
    
    # Register Swagger UI blueprint
    app.register_blueprint(swaggerui_blueprint, url_prefix=SWAGGER_URL)
    
    # Auto-generate OpenAPI spec using flask-swagger
    @app.route("/spec")
    def spec():
        swag = swagger(app)
        swag['info']['version'] = "1.0"
        swag['info']['title'] = "Mechanic Shop API"
        return jsonify(swag)

    # Friendly root landing endpoint
    @app.route('/')
    def index():
        return jsonify({
            "message": "Welcome to the Mechanic Shop API",
            "documentation": f"Visit {SWAGGER_URL} for Swagger UI documentation."
        }), 200

    # Global error handler
    app.register_error_handler(HTTPException, handle_http_exception)

    return app