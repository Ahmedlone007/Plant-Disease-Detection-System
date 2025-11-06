"""
Disease information module.
Contains descriptions and treatment recommendations for various plant diseases.
"""

def get_disease_info(class_name):
    """
    Extract disease information based on the class name
    
    Args:
        class_name: The disease class name from model prediction
        
    Returns:
        Dictionary containing disease description and treatment recommendations
    """
    # Extract disease name from class name
    if '___' in class_name:
        plant, disease = class_name.split('___')
        plant = plant.replace('_', ' ')
        disease = disease.replace('_', ' ')
    else:
        plant = class_name.replace('_', ' ')
        disease = "healthy"
    
    # Dictionary of disease information
    disease_info = {
        'healthy': {
            'description': f"Your {plant} plant appears to be healthy. No signs of disease detected.",
            'treatment': "Continue with regular care and monitoring."
        },
        'apple black rot': {
            'description': "Black rot is a disease caused by the fungus Botryosphaeria obtusa. It affects the leaves, fruit, and bark of apple trees.",
            'treatment': "Prune out dead or diseased wood. Remove all dropped fruit. Apply fungicides according to label directions."
        },
        'apple cedar apple rust': {
            'description': "Cedar apple rust is caused by the fungus Gymnosporangium juniperi-virginianae. It affects both apple trees and Eastern red cedar trees.",
            'treatment': "Remove nearby cedar trees if possible. Apply fungicides in early spring. Plant resistant varieties."
        },
        'apple scab': {
            'description': "Apple scab is a disease caused by the fungus Venturia inaequalis. It appears as dark, scabby lesions on leaves and fruit.",
            'treatment': "Apply fungicides early in the growing season. Rake and destroy fallen leaves. Prune trees to improve air circulation."
        },
        'bacterial spot': {
            'description': "Bacterial spot is caused by Xanthomonas bacteria. It causes small, dark lesions on leaves, stems, and fruit.",
            'treatment': "Apply copper-based bactericides. Prune during dry weather. Avoid overhead irrigation."
        },
        'early blight': {
            'description': "Early blight is caused by the fungus Alternaria solani. It causes dark spots with concentric rings on lower leaves first.",
            'treatment': "Remove infected leaves. Apply fungicides. Rotate crops. Mulch around plants."
        },
        'late blight': {
            'description': "Late blight is caused by the water mold Phytophthora infestans. It causes water-soaked spots on leaves and can quickly destroy entire plants.",
            'treatment': "Remove infected plants immediately. Apply fungicides preventatively. Plant resistant varieties."
        },
        'leaf mold': {
            'description': "Leaf mold is caused by the fungus Passalora fulva. It causes yellow spots on the upper surface of leaves and olive-green mold on the undersides.",
            'treatment': "Improve air circulation. Reduce humidity. Apply fungicides. Remove infected leaves."
        },
        'powdery mildew': {
            'description': "Powdery mildew is caused by various fungi. It appears as a white or gray powder on leaves, stems, and flowers.",
            'treatment': "Apply fungicides. Improve air circulation. Plant resistant varieties. Remove infected plant parts."
        },
        'septoria leaf spot': {
            'description': "Septoria leaf spot is caused by the fungus Septoria lycopersici. It causes small, circular spots with dark borders on leaves.",
            'treatment': "Remove infected leaves. Apply fungicides. Rotate crops. Avoid overhead irrigation."
        }
    }
    
    # Default information if specific disease not found
    default_info = {
        'description': f"This appears to be {disease} affecting your {plant} plant.",
        'treatment': "Consult with a local agricultural extension service for specific treatment recommendations."
    }
    
    # Find the best match in our disease info dictionary
    for key in disease_info:
        if key in disease.lower():
            return disease_info[key]
    
    return default_info 