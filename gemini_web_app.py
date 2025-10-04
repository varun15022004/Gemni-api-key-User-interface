from flask import Flask, render_template, request, jsonify
import requests
import json

app = Flask(__name__)

# Your Gemini API key
GEMINI_API_KEY = "AIzaSyC0FBJBY4cWHaVC3r-aTYD_sP42d1m08j0"

def get_available_models():
    """Get list of available models"""
    url = f"https://generativelanguage.googleapis.com/v1beta/models?key={GEMINI_API_KEY}"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return [model['name'] for model in data.get('models', [])]
    except:
        pass
    return []

def get_best_model():
    """Get the best available model for text generation"""
    models = get_available_models()
    
    # Preferred models in order of preference
    preferred = [
        "models/gemini-2.5-flash",
        "models/gemini-2.0-flash", 
        "models/gemini-flash-latest",
        "models/gemini-2.5-pro",
        "models/gemini-2.0-pro-exp"
    ]
    
    # Find first available preferred model
    for model in preferred:
        if model in models:
            return model
    
    # If no preferred model found, use first available text generation model
    for model in models:
        if 'gemini' in model.lower() and ('flash' in model.lower() or 'pro' in model.lower()):
            return model
    
    # Fallback
    return "models/gemini-2.5-flash"

def generate_with_gemini(prompt, model=None):
    """Generate content using Gemini API"""
    if model is None:
        model = get_best_model()
    
    print(f"Using model: {model}")  # Debug output""
    url = f"https://generativelanguage.googleapis.com/v1beta/{model}:generateContent?key={GEMINI_API_KEY}"
    
    payload = {
        "contents": [
            {
                "parts": [{"text": prompt}]
            }
        ],
        "generationConfig": {
            "temperature": 0.7,
            "maxOutputTokens": 1024
        }
    }
    
    try:
        response = requests.post(
            url, 
            headers={"Content-Type": "application/json"}, 
            data=json.dumps(payload)
        )
        
        if response.status_code == 200:
            data = response.json()
            if 'candidates' in data and data['candidates']:
                return data['candidates'][0]['content']['parts'][0]['text']
        
        return f"Error: {response.status_code} - {response.text}"
        
    except Exception as e:
        return f"Request failed: {str(e)}"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/generate', methods=['POST'])
def generate():
    data = request.json
    prompt = data.get('prompt', '')
    
    if not prompt:
        return jsonify({'error': 'No prompt provided'}), 400
    
    response = generate_with_gemini(prompt)
    return jsonify({'response': response})

@app.route('/api/code-helper', methods=['POST'])
def code_helper():
    data = request.json
    language = data.get('language', '')
    task = data.get('task', '')
    
    prompt = f"""
    As a coding assistant, help with this {language} programming task:
    
    Task: {task}
    
    Please provide clean, well-commented code with explanations.
    """
    
    response = generate_with_gemini(prompt)
    return jsonify({'response': response})

if __name__ == '__main__':
    print("🚀 Starting Gemini Web Interface...")
    print("Access at: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)