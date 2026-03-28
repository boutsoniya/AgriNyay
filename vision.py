import os
import json
from google import genai
from PIL import Image
from dotenv import load_dotenv

# 1. Load the variable NAME from the .env file
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY") 

def analyze_crop_damage(image_path):
    # Initialize the 2026 Client
    client = genai.Client(api_key=API_KEY)
    
    # Check if image exists before sending to AI
    try:
        img = Image.open(image_path)
    except Exception as e:
        return {"error": f"Could not open image: {e}"}

    # The AI Instructions
    prompt = """
    Analyze this crop image and return ONLY a JSON object:
    {
      "crop": "Name",
      "damage_type": "Flood/Pest/Drought/None",
      "loss": 0-100,
      "confidence": 0.0-1.0
    }
    """

    try:
        # Try to get a real response from Gemini 1.5 Flash
        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=[prompt, img],
            config={'response_mime_type': 'application/json'}
        )
        return json.loads(response.text)

    except Exception as e:
        # --- THE HACKATHON SAFETY NET ---
        # If the API fails (429 Quota Error, No Internet, etc.), show this:
        print(f"⚠️ API Error: {e}. Switching to Safety Net Data for Demo.")
        return {
            "crop": "Rice (Demo)",
            "damage_type": "Flood",
            "loss": 75,
            "confidence": 0.92,
            "note": "Offline/Demo Mode Active"
        }

if __name__ == "__main__":
    # Test it with your file
    result = analyze_crop_damage("test_crop.jpg")
    print(json.dumps(result, indent=2))