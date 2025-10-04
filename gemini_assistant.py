import requests
import json
import sys
from datetime import datetime

class GeminiAssistant:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://generativelanguage.googleapis.com/v1beta"
        
    def list_models(self):
        """List available Gemini models"""
        url = f"{self.base_url}/models?key={self.api_key}"
        try:
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                return [model['name'] for model in data.get('models', [])]
            return []
        except Exception as e:
            print(f"Error listing models: {e}")
            return []

    def generate_content(self, prompt, model_name=None):
        """Generate content using Gemini API"""
        if model_name is None:
            # Use gemini-2.5-flash as it's typically available and efficient
            model_name = "models/gemini-2.5-flash"
        
        url = f"{self.base_url}/{model_name}:generateContent?key={self.api_key}"
        
        payload = {
            "contents": [
                {
                    "parts": [
                        {
                            "text": prompt
                        }
                    ]
                }
            ],
            "generationConfig": {
                "temperature": 0.7,
                "topP": 0.8,
                "topK": 40,
                "maxOutputTokens": 1024
            }
        }
        
        headers = {
            "Content-Type": "application/json"
        }
        
        try:
            response = requests.post(url, headers=headers, data=json.dumps(payload))
            
            if response.status_code == 200:
                data = response.json()
                if 'candidates' in data and len(data['candidates']) > 0:
                    return data['candidates'][0]['content']['parts'][0]['text']
                else:
                    return "No response generated"
            else:
                error_msg = f"API Error {response.status_code}: {response.text}"
                return f"Error: {error_msg}"
                
        except Exception as e:
            return f"Request failed: {str(e)}"

    def chat_mode(self):
        """Interactive chat mode with Gemini"""
        print("🤖 Gemini AI Assistant")
        print("=" * 50)
        print("Type 'quit' to exit, 'help' for commands")
        print()
        
        while True:
            user_input = input("You: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Goodbye! 👋")
                break
            elif user_input.lower() == 'help':
                self.show_help()
                continue
            elif user_input.lower() == 'models':
                models = self.list_models()
                print(f"Available models: {len(models)}")
                for model in models[:10]:  # Show first 10
                    print(f"  - {model}")
                if len(models) > 10:
                    print(f"  ... and {len(models) - 10} more")
                continue
            elif not user_input:
                continue
            
            print("\n🤖 Gemini:", end=" ")
            response = self.generate_content(user_input)
            print(response)
            print()

    def show_help(self):
        """Show available commands"""
        print("\nAvailable commands:")
        print("  help    - Show this help message")
        print("  models  - List available models")
        print("  quit    - Exit the assistant")
        print()

    def code_helper(self, language, task):
        """Help with coding tasks"""
        prompt = f"""
        As a coding assistant, help with this {language} programming task:
        
        Task: {task}
        
        Please provide:
        1. Clean, well-commented code
        2. Brief explanation of the solution
        3. Any important considerations or best practices
        """
        
        return self.generate_content(prompt)

    def text_analyzer(self, text):
        """Analyze text for various insights"""
        prompt = f"""
        Please analyze the following text and provide:
        1. Summary
        2. Key points
        3. Sentiment analysis
        4. Word count and reading time estimate
        
        Text to analyze:
        {text}
        """
        
        return self.generate_content(prompt)

    def creative_writer(self, topic, style="creative"):
        """Generate creative content"""
        prompt = f"""
        Write a {style} piece about: {topic}
        
        Make it engaging, original, and well-structured.
        """
        
        return self.generate_content(prompt)

def main():
    # Your API key
    api_key = "AIzaSyC0FBJBY4cWHaVC3r-aTYD_sP42d1m08j0"
    
    assistant = GeminiAssistant(api_key)
    
    print("🚀 Gemini AI Assistant - Ready to help!")
    print("=" * 50)
    
    while True:
        print("\nWhat would you like to do?")
        print("1. 💬 Chat Mode (Interactive conversation)")
        print("2. 👨‍💻 Code Helper (Programming assistance)")
        print("3. 📄 Text Analyzer (Analyze any text)")
        print("4. ✍️  Creative Writer (Generate creative content)")
        print("5. 🔧 List Models (Show available models)")
        print("6. ❌ Exit")
        
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == '1':
            assistant.chat_mode()
        elif choice == '2':
            language = input("Programming language: ").strip()
            task = input("Describe your coding task: ").strip()
            if language and task:
                print("\n🤖 Code Helper Response:")
                print("=" * 40)
                response = assistant.code_helper(language, task)
                print(response)
        elif choice == '3':
            text = input("Enter text to analyze: ").strip()
            if text:
                print("\n📊 Analysis Results:")
                print("=" * 30)
                response = assistant.text_analyzer(text)
                print(response)
        elif choice == '4':
            topic = input("Topic for creative writing: ").strip()
            style = input("Style (creative/formal/humorous/etc.): ").strip() or "creative"
            if topic:
                print(f"\n✍️ Creative Writing - {style.title()} Style:")
                print("=" * 50)
                response = assistant.creative_writer(topic, style)
                print(response)
        elif choice == '5':
            print("\n🔍 Available Models:")
            models = assistant.list_models()
            for i, model in enumerate(models, 1):
                print(f"{i:2d}. {model}")
        elif choice == '6':
            print("Thank you for using Gemini AI Assistant! 👋")
            break
        else:
            print("Invalid choice. Please try again.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()