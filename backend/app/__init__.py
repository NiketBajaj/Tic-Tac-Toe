"""Flask application factory."""

from flask import Flask
from flask_cors import CORS
import os


def create_app(config=None):
    """
    Create and configure the Flask application.

    Args:
        config: Configuration dictionary

    Returns:
        Flask: Configured Flask application
    """
    app = Flask(__name__)

    # Configuration
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['SESSION_TYPE'] = 'filesystem'

    if config:
        app.config.update(config)

    # Enable CORS
    CORS(app, supports_credentials=True)

    # Register blueprints
    from app.routes.game_routes import game_bp
    app.register_blueprint(game_bp)

    @app.route('/health')
    def health_check():
        """Health check endpoint."""
        return {'status': 'healthy'}, 200

    return app
