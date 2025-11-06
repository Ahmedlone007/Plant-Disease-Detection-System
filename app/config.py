"""
Configuration module for the Plant Disease Detection application.
"""

import os

class Config:
    """Configuration class for Flask application"""
    SECRET_KEY = 'plant_disease_detection_secret_key'
    
    # Get the root directory of the project
    ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    # File upload configurations
    UPLOAD_FOLDER = os.path.join(ROOT_DIR, 'app', 'static', 'uploads')
    RESULT_FOLDER = os.path.join(ROOT_DIR, 'app', 'static', 'results')
    MODEL_PATH = os.path.join(ROOT_DIR, 'output', 'best_model.h5')
    CLASS_INDICES_PATH = os.path.join(ROOT_DIR, 'output', 'class_indices.pkl')
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max upload size
    
    # Application settings
    DEBUG = True
    HOST = '0.0.0.0'
    PORT = 5000 