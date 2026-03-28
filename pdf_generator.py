def generate_report(vision_data, weather_data):
    report = f"""
    AGRINYAY OFFICIAL REPORT
    ------------------------
    Crop: {vision_data['crop']}
    Damage: {vision_data['damage_type']} ({vision_data['loss']}%)
    Weather Verification: {weather_data['status']}
    
    ETHICAL NOTICE: This analysis was performed by AI and has 
    a confidence score of {vision_data['confidence']}. 
    Human review is recommended for claims above 80% loss.
    """
    return report