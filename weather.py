import random

def check_weather_consistency(location, damage_type):
    """
    Member 2: Logic to verify if the weather matches the claim.
    """
    # In a real app, you'd use 'requests' to call OpenWeatherMap API here.
    # For the hackathon demo, we will simulate a 'Valid' result.
    return {
        "weather_report": "Heavy Rainfall detected in last 48 hours",
        "status": "Verified",
        "match": True
    }