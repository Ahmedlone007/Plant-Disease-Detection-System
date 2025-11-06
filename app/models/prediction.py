"""
Prediction module for Plant Disease Detection.
Handles model loading and image prediction.
"""

import os
import numpy as np
import cv2
import pickle
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  # Use Agg backend for matplotlib (no GUI)

from tensorflow.keras.models import load_model
from flask import current_app as app

class ModelHandler:
    """
    Class to handle model loading and predictions
    """
    _instance = None
    model = None
    class_names = None
    
    def __new__(cls):
        """
        Singleton pattern to ensure model is only loaded once
        """
        if cls._instance is None:
            cls._instance = super(ModelHandler, cls).__new__(cls)
            cls._instance.load_model_and_classes()
        return cls._instance
    
    def load_model_and_classes(self):
        """
        Load the trained model and class indices
        """
        try:
            # Load model
            self.model = load_model(app.config['MODEL_PATH'])
            
            # Load class indices
            with open(app.config['CLASS_INDICES_PATH'], 'rb') as f:
                class_indices = pickle.load(f)
            
            # Create a reverse mapping
            self.class_names = {v: k for k, v in class_indices.items()}
            
            return True
        except Exception as e:
            print(f"Error loading model or class indices: {e}")
            return False
    
    def predict_image(self, image_path):
        """
        Process and predict the image
        
        Args:
            image_path: Path to the uploaded image
            
        Returns:
            Dictionary containing prediction results and visualization path
        """
        # Load and preprocess the image
        img = cv2.imread(image_path)
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        img_resized = cv2.resize(img, (224, 224))
        img_normalized = img_resized / 255.0
        img_batch = np.expand_dims(img_normalized, axis=0)
        
        # Make prediction
        prediction = self.model.predict(img_batch)[0]
        predicted_class = np.argmax(prediction)
        confidence = prediction[predicted_class] * 100
        
        # Get class name
        class_name = self.class_names[predicted_class]
        
        # Format class name for better readability
        formatted_class_name = class_name.replace('___', ' - ').replace('_', ' ')
        
        # Create and save visualization
        plt.figure(figsize=(10, 6))
        plt.subplot(1, 2, 1)
        plt.imshow(img)
        plt.title("Original Image")
        plt.axis('off')
        
        # Create a bar plot of top 5 predictions
        top_indices = np.argsort(prediction)[-5:][::-1]
        top_values = prediction[top_indices] * 100
        top_names = [self.class_names[i].replace('___', ' - ').replace('_', ' ') for i in top_indices]
        
        plt.subplot(1, 2, 2)
        bars = plt.barh(range(len(top_indices)), top_values, color='skyblue')
        plt.yticks(range(len(top_indices)), top_names)
        plt.xlabel('Confidence (%)')
        plt.title('Top 5 Predictions')
        
        # Add percentage on bars
        for i, bar in enumerate(bars):
            plt.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2, 
                     f'{top_values[i]:.1f}%', 
                     va='center')
        
        plt.tight_layout()
        
        # Generate a unique filename for the result
        result_filename = os.path.basename(image_path).split('.')[0] + '_result.png'
        result_path = os.path.join(app.config['RESULT_FOLDER'], result_filename)

        # Ensure the results directory exists
        os.makedirs(app.config['RESULT_FOLDER'], exist_ok=True)

        plt.savefig(result_path)
        plt.close()
        
        return {
            'class_name': formatted_class_name,
            'confidence': confidence,
            # 'result_image': os.path.join('static', 'results', result_filename)
            'result_image': os.path.join(r"D:/Education/Core CS/Artificial Intelligence/Plant Disease Detection/app/static/results", result_filename)
        } 