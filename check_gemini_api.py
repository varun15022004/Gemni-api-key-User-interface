import requests
import json

def list_available_models(api_key):
    """
    List available models for the API key.
    
    Args:
        api_key (str): The Gemini API key
        
    Returns:
        list: Available models
    """
    url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            models = [model['name'] for model in data.get('models', [])]
            return models
        else:
            print(f"Error listing models: {response.text}")
            return []
    except Exception as e:
        print(f"Error listing models: {str(e)}")
        return []

def check_gemini_api_key(api_key):
    """
    Check if the Gemini API key is working by making a test request.
    
    Args:
        api_key (str): The Gemini API key to test
        
    Returns:
        dict: Result of the API test
    """
    
    # First, let's list available models
    print("Checking available models...")
    models = list_available_models(api_key)
    
    if not models:
        return {
            "status": "error",
            "message": "Could not retrieve available models. API key might be invalid."
        }
    
    print(f"Available models: {models}")
    
    # Try to find a suitable model for text generation
    suitable_model = None
    for model in models:
        if 'gemini' in model.lower() and ('pro' in model.lower() or 'flash' in model.lower()):
            suitable_model = model
            break
    
    if not suitable_model:
        # Use the first available model
        suitable_model = models[0] if models else "models/gemini-1.5-flash-latest"
    
    print(f"Using model: {suitable_model}")
    
    # Gemini API endpoint for text generation
    url = f"https://generativelanguage.googleapis.com/v1beta/{suitable_model}:generateContent?key={api_key}"
    
    # Test payload - simple text generation request
    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": "Hello, can you respond with 'API is working'?"
                    }
                ]
            }
        ]
    }
    
    headers = {
        "Content-Type": "application/json"
    }
    
    try:
        print("Testing Gemini API key...")
        print(f"API Key: {api_key}")
        print("-" * 50)
        
        # Make the API request
        response = requests.post(url, headers=headers, data=json.dumps(payload))
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            response_data = response.json()
            
            # Extract the generated text from the response
            if 'candidates' in response_data and len(response_data['candidates']) > 0:
                generated_text = response_data['candidates'][0]['content']['parts'][0]['text']
                print("✅ API Key is WORKING!")
                print(f"Response: {generated_text}")
                return {
                    "status": "success",
                    "message": "API key is working",
                    "response": generated_text
                }
            else:
                print("❌ Unexpected response format")
                print(f"Response: {response_data}")
                return {
                    "status": "error",
                    "message": "Unexpected response format",
                    "response": response_data
                }
                
        else:
            print("❌ API Key is NOT working")
            print(f"Error: {response.text}")
            
            # Try to parse error message
            try:
                error_data = response.json()
                error_message = error_data.get('error', {}).get('message', 'Unknown error')
                return {
                    "status": "error",
                    "message": error_message,
                    "status_code": response.status_code
                }
            except:
                return {
                    "status": "error", 
                    "message": response.text,
                    "status_code": response.status_code
                }
                
    except requests.exceptions.RequestException as e:
        print(f"❌ Network error: {str(e)}")
        return {
            "status": "error",
            "message": f"Network error: {str(e)}"
        }
    except Exception as e:
        print(f"❌ Unexpected error: {str(e)}")
        return {
            "status": "error",
            "message": f"Unexpected error: {str(e)}"
        }

if __name__ == "__main__":
    # Your API key
    api_key = "AIzaSyC0FBJBY4cWHaVC3r-aTYD_sP42d1m08j0"
    
    # Test the API key
    result = check_gemini_api_key(api_key)
    
    print("\n" + "=" * 50)
    print("FINAL RESULT:")
    print(f"Status: {result['status']}")
    print(f"Message: {result['message']}")