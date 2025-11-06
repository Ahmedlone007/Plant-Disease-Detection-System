"""
Plant Disease Detection Application
===================================
Main entry point for running the Flask web application.
"""

from app import create_app
from app.config import Config
import os
import sys

app = create_app(Config)

def create_dummy_model_for_testing():
    """
    Create dummy model and class indices files for testing purposes.
    This is only used if no model files are found and the user explicitly requests it.
    """
    os.makedirs('output', exist_ok=True)
    
    try:
        import tensorflow as tf
        import pickle
        
        print("Creating a dummy model for testing. This is NOT recommended for production use.")
        print("The dummy model will not provide accurate predictions.")
        
        # Create a simple dummy model for demonstration
        inputs = tf.keras.Input(shape=(224, 224, 3))
        x = tf.keras.layers.Conv2D(32, 3, activation='relu')(inputs)
        x = tf.keras.layers.GlobalAveragePooling2D()(x)
        outputs = tf.keras.layers.Dense(38, activation='softmax')(x)  # 38 common plant disease classes
        
        model = tf.keras.Model(inputs, outputs)
        model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
        
        # Save the model
        model.save(app.config['MODEL_PATH'])
        
        # Create dummy class indices
        class_indices = {
            'Apple___Apple_scab': 0,
            'Apple___Black_rot': 1,
            'Apple___Cedar_apple_rust': 2,
            'Apple___healthy': 3,
            'Blueberry___healthy': 4,
            'Cherry___Powdery_mildew': 5,
            'Cherry___healthy': 6,
            'Corn___Cercospora_leaf_spot': 7,
            'Corn___Common_rust': 8,
            'Corn___Northern_Leaf_Blight': 9,
            'Corn___healthy': 10,
            'Grape___Black_rot': 11,
            'Grape___Esca_(Black_Measles)': 12,
            'Grape___Leaf_blight': 13,
            'Grape___healthy': 14,
            'Orange___Haunglongbing': 15,
            'Peach___Bacterial_spot': 16,
            'Peach___healthy': 17,
            'Pepper___Bacterial_spot': 18,
            'Pepper___healthy': 19,
            'Potato___Early_blight': 20,
            'Potato___Late_blight': 21,
            'Potato___healthy': 22,
            'Raspberry___healthy': 23,
            'Soybean___healthy': 24,
            'Squash___Powdery_mildew': 25,
            'Strawberry___Leaf_scorch': 26,
            'Strawberry___healthy': 27,
            'Tomato___Bacterial_spot': 28,
            'Tomato___Early_blight': 29,
            'Tomato___Late_blight': 30,
            'Tomato___Leaf_Mold': 31,
            'Tomato___Septoria_leaf_spot': 32,
            'Tomato___Spider_mites': 33,
            'Tomato___Target_Spot': 34,
            'Tomato___Tomato_Yellow_Leaf_Curl_Virus': 35,
            'Tomato___Tomato_mosaic_virus': 36,
            'Tomato___healthy': 37
        }
        
        with open(app.config['CLASS_INDICES_PATH'], 'wb') as f:
            pickle.dump(class_indices, f)
        
        print("Dummy model and class indices created successfully.")
        return True
    except Exception as e:
        print(f"Error creating dummy model: {e}")
        return False

if __name__ == "__main__":
    # Check if model and class indices exist
    model_exists = os.path.exists(app.config['MODEL_PATH'])
    class_indices_exist = os.path.exists(app.config['CLASS_INDICES_PATH'])
    
    if not model_exists or not class_indices_exist:
        print("WARNING: Required model files not found.")
        print(f"Looking for model at: {app.config['MODEL_PATH']}")
        print(f"Looking for class indices at: {app.config['CLASS_INDICES_PATH']}")
        
        # Ask user what to do
        if "--create-dummy" in sys.argv:
            print("Creating dummy model as requested...")
            create_dummy_model_for_testing()
        else:
            print("\nERROR: Model files not found. You have the following options:")
            print("1. Place your trained model (best_model.h5) and class indices (class_indices.pkl) in the output/ directory")
            print("2. Run with --create-dummy flag to create a dummy model for testing (not recommended for real use)")
            print("\nExiting...")
            sys.exit(1)
    else:
        print(f"Found model at: {app.config['MODEL_PATH']}")
        print(f"Found class indices at: {app.config['CLASS_INDICES_PATH']}")
        print("Using existing model files for prediction.")
    
    # Create necessary static directories
    os.makedirs(os.path.join(app.config['ROOT_DIR'], 'app', 'static', 'uploads'), exist_ok=True)
    os.makedirs(os.path.join(app.config['ROOT_DIR'], 'app', 'static', 'results'), exist_ok=True)
    
    # Run the application
    print(f"\nStarting server on http://{app.config['HOST']}:{app.config['PORT']}")
    app.run(
        debug=app.config['DEBUG'],
        host=app.config['HOST'],
        port=app.config['PORT']
    ) 