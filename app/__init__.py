"""
Plant Disease Detection Web Application
======================================
Main application initialization module.
"""

from flask import Flask
from app.config import Config

def create_app(config_class=Config):
    """Create and configure the Flask application"""
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Create necessary directories
    import os
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs(app.config['RESULT_FOLDER'], exist_ok=True)
    
    # Register blueprints
    from app.routes.main import main_bp
    app.register_blueprint(main_bp)
    
    # Register error handlers
    @app.errorhandler(413)
    def request_entity_too_large(error):
        from flask import flash, redirect, url_for
        flash('File too large. Maximum size is 16MB.')
        return redirect(url_for('main.index')), 413

    @app.errorhandler(500)
    def internal_server_error(error):
        from flask import flash, redirect, url_for
        flash('An error occurred on the server. Please try again later.')
        return redirect(url_for('main.index')), 500
    
    return app 