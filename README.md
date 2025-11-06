# Plant Disease Detection Application

A Flask web application that allows users to upload plant leaf images and get disease predictions using machine learning.

## Features

- Upload leaf images through a user-friendly interface
- Image preview before submission
- Disease detection using a pre-trained machine learning model
- Visualization of prediction results with confidence scores
- Detailed disease information and treatment recommendations
- Responsive design for desktop and mobile devices

## Project Structure

```
plant-disease-detection/
├── app/                        # Main application package
│   ├── __init__.py             # Application factory
│   ├── config.py               # Configuration settings
│   ├── models/                 # Model-related code
│   │   ├── __init__.py
│   │   └── prediction.py       # Model loading and prediction
│   ├── routes/                 # Application routes
│   │   ├── __init__.py
│   │   └── main.py             # Main routes
│   ├── static/                 # Static files
│   │   ├── uploads/            # User uploaded images
│   │   └── results/            # Generated result visualizations
│   ├── templates/              # HTML templates
│   │   ├── index.html          # Upload page
│   │   └── result.html         # Results page
│   └── utils/                  # Utility functions
│       ├── __init__.py
│       ├── disease_info.py     # Disease information
│       └── file_helpers.py     # File handling utilities
├── output/                     # Model files
│   ├── best_model.h5           # Trained ML model
│   └── class_indices.pkl       # Class index mapping
└── run.py                      # Application entry point
```

## Setup and Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd plant-disease-detection
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate  # On Windows
   source venv/bin/activate  # On Unix/MacOS
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Run the application:
   ```
   python run.py
   ```

5. Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

## Technologies Used

- **Flask**: Web framework
- **TensorFlow**: Machine learning framework
- **OpenCV**: Image processing
- **Matplotlib**: Visualization
- **Bootstrap**: Frontend UI components

## Notes

- If you don't have a trained model, a dummy model will be created for testing purposes
- For production use, place your trained model in the output directory 