"""
Main routes for the Plant Disease Detection application.
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from app.models.prediction import ModelHandler
from app.utils.file_helpers import save_uploaded_file
from app.utils.disease_info import get_disease_info
import os

# Create blueprint
main_bp = Blueprint('main', __name__)

@main_bp.route('/', methods=['GET', 'POST'])
def index():
    """
    Main route for the application homepage and file upload handling
    """
    if request.method == 'POST':
        # Check if the post request has the file part
        if 'file' not in request.files:
            flash('No file part')
            return redirect(request.url)
        
        file = request.files['file']
        
        # If user does not select file, browser also submits an empty part without filename
        if file.filename == '':
            flash('No selected file')
            return redirect(request.url)
        
        # Save the uploaded file
        file_path = save_uploaded_file(file)
        if not file_path:
            flash('File type not allowed. Please upload a PNG, JPG, or JPEG image.')
            return redirect(request.url)
        
        # Get the filename for URL generation
        filename = os.path.basename(file_path)
        
        # Load model handler
        model_handler = ModelHandler()
        
        # Make prediction
        try:
            prediction_result = model_handler.predict_image(file_path)
            
            # Get disease information
            for class_id, class_name in model_handler.class_names.items():
                formatted_name = class_name.replace('___', ' - ').replace('_', ' ')
                if formatted_name == prediction_result['class_name']:
                    disease_info = get_disease_info(class_name)
                    break
            else:
                disease_info = {
                    'description': 'No specific information available for this disease.',
                    'treatment': 'Consult with a plant pathologist for proper diagnosis and treatment.'
                }
            
            # Pass all information to the template
            return render_template('result.html',
                                original_image=url_for('static', filename=f'uploads/{filename}'),
                                result_image=url_for('static', filename=prediction_result['result_image']),
                                class_name=prediction_result['class_name'],
                                confidence=f"{prediction_result['confidence']:.2f}%",
                                description=disease_info['description'],
                                treatment=disease_info['treatment'])
        except Exception as e:
            flash(f'Error processing image: {e}')
            return redirect(request.url)
    
    # GET request renders the upload page
    return render_template('index.html') 