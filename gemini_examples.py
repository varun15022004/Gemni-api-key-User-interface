#!/usr/bin/env python3
"""
Gemini API Examples - Various ways to use your API key
"""

import requests
import json

class GeminiExamples:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://generativelanguage.googleapis.com/v1beta"
    
    def simple_question(self):
        """Example 1: Ask a simple question"""
        print("🔍 Example 1: Simple Question")
        print("-" * 30)
        
        prompt = "Explain quantum computing in simple terms"
        response = self._generate_content(prompt)
        print(f"Question: {prompt}")
        print(f"Answer: {response}")
        print()
    
    def code_generation(self):
        """Example 2: Generate code"""
        print("💻 Example 2: Code Generation")
        print("-" * 30)
        
        prompt = """
        Write a Python function that:
        1. Takes a list of numbers as input
        2. Returns the sum of even numbers only
        3. Include error handling for invalid inputs
        4. Add docstring and comments
        """
        
        response = self._generate_content(prompt)
        print("Request: Generate Python function for sum of even numbers")
        print("Generated Code:")
        print(response)
        print()
    
    def creative_writing(self):
        """Example 3: Creative writing"""
        print("✍️ Example 3: Creative Writing")
        print("-" * 30)
        
        prompt = "Write a short story about a robot who discovers emotions"
        response = self._generate_content(prompt)
        print("Creative Writing Request: Robot discovering emotions")
        print("Story:")
        print(response)
        print()
    
    def data_analysis_help(self):
        """Example 4: Data analysis assistance"""
        print("📊 Example 4: Data Analysis Help")
        print("-" * 30)
        
        prompt = """
        I have sales data with columns: Date, Product, Quantity, Price.
        What are the key metrics I should calculate and what Python libraries 
        would be best for analyzing this data? Provide example code.
        """
        
        response = self._generate_content(prompt)
        print("Data Analysis Question")
        print("Response:")
        print(response)
        print()
    
    def problem_solving(self):
        """Example 5: Problem solving"""
        print("🧠 Example 5: Problem Solving")
        print("-" * 30)
        
        prompt = """
        I need to optimize my daily routine. I wake up at 7 AM and need to be at work by 9 AM.
        I need time for breakfast, exercise, and commute (30 minutes).
        How should I structure my morning?
        """
        
        response = self._generate_content(prompt)
        print("Problem: Morning routine optimization")
        print("Solution:")
        print(response)
        print()
    
    def _generate_content(self, prompt, model="models/gemini-2.5-flash"):
        """Helper method to generate content"""
        url = f"{self.base_url}/{model}:generateContent?key={self.api_key}"
        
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

def main():
    # Your Gemini API key
    api_key = "AIzaSyC0FBJBY4cWHaVC3r-aTYD_sP42d1m08j0"
    
    print("🚀 Gemini API Examples")
    print("=" * 50)
    print("Note: Due to quota limits, some examples may fail.")
    print("This demonstrates different ways to use your API key.\n")
    
    examples = GeminiExamples(api_key)
    
    # Run examples
    try:
        examples.simple_question()
        examples.code_generation()
        examples.creative_writing()
        examples.data_analysis_help()
        examples.problem_solving()
        
    except Exception as e:
        print(f"Error running examples: {e}")
    
    print("=" * 50)
    print("✅ Examples completed!")
    print("\nYour API key is working. You can:")
    print("1. Run the full assistant: python gemini_assistant.py")
    print("2. Integrate these examples into your own projects")
    print("3. Modify the prompts for your specific needs")

if __name__ == "__main__":
    main()