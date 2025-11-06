"""
File helper utilities for image uploads and validation.
"""

import os
from flask import current_app as app
from werkzeug.utils import secure_filename

def allowed_file(filename):
    """
    Check if the uploaded file has an allowed extension
    
    Args:
        filename: The name of the uploaded file
        
    Returns:
        Boolean indicating if the file extension is allowed
    """
    return '.' in filename and \
           filename.lower().split('.')[-1] in app.config['ALLOWED_EXTENSIONS']

def save_uploaded_file(file):
    """
    Securely save an uploaded file to the upload directory
    
    Args:
        file: The file object from the request
        
    Returns:
        Path to the saved file or None if an error occurred
    """
    try:
        if file and allowed_file(file.filename):
            # Ensure the upload directory exists
            os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
            
            # Save the file securely
            filename = secure_filename(file.filename)
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)
            return file_path
        return None
    except Exception as e:
        print(f"Error saving file: {e}")
        return None 