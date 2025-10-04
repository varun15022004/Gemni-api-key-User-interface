#!/usr/bin/env python3
"""
Quick model test to find working models
"""

import requests
import json

def test_model(api_key, model_name):
    """Test if a specific model works"""
    url = f"https://generativelanguage.googleapis.com/v1beta/{model_name}:generateContent?key={api_key}"
    
    payload = {
        "contents": [
            {
                "parts": [{"text": "Say 'Hello, I am working!' in one sentence."}]
            }
        ],
        "generationConfig": {
            "maxOutputTokens": 50
        }
    }
    
    try:
        response = requests.post(
            url, 
            headers={"Content-Type": "application/json"}, 
            data=json.dumps(payload),
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            if 'candidates' in data and data['candidates']:
                text = data['candidates'][0]['content']['parts'][0]['text']
                return True, text.strip()
        
        return False, f"Error {response.status_code}: {response.text}"
        
    except Exception as e:
        return False, f"Exception: {str(e)}"

def find_working_model(api_key):
    """Find a working model"""
    # Test models in order of preference
    test_models = [
        "models/gemini-2.5-flash",
        "models/gemini-2.0-flash", 
        "models/gemini-flash-latest",
        "models/gemini-2.5-pro",
        "models/gemini-2.0-pro-exp",
        "models/gemini-pro-latest"
    ]
    
    print("🔍 Testing models to find one that works...")
    print("-" * 50)
    
    for model in test_models:
        print(f"Testing {model}... ", end="")
        works, result = test_model(api_key, model)
        
        if works:
            print(f"✅ WORKS!")
            print(f"Response: {result}")
            return model
        else:
            print(f"❌ Failed: {result}")
    
    return None

def main():
    api_key = "AIzaSyC0FBJBY4cWHaVC3r-aTYD_sP42d1m08j0"
    
    print("🚀 Finding Working Gemini Model")
    print("=" * 50)
    
    working_model = find_working_model(api_key)
    
    if working_model:
        print(f"\n🎉 FOUND WORKING MODEL: {working_model}")
        print(f"Use this model name in your applications.")
    else:
        print(f"\n❌ No working models found. Check your API key or quota.")

if __name__ == "__main__":
    main()