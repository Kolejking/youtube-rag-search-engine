"""
Entry point for the YouTube RAG application.
"""

from flask import Flask

from config import settings
from routes import rag_bp
from utils.logger import setup_logger


def create_app() -> Flask:
    """
    Create and configure the Flask application.
    """

    # Create Flask application
    app = Flask(__name__)

    # Load configuration
    app.config["SECRET_KEY"] = settings.SECRET_KEY

    # Configure logging
    logger = setup_logger()

    logger.info("Starting YouTube RAG Application...")

    # Register routes
    app.register_blueprint(rag_bp)

    logger.info("Blueprints registered successfully.")

    return app


# Create application instance
app = create_app()


if __name__ == "__main__":
    app.run(debug=True)