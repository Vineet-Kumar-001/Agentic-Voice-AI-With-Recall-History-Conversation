import google.generativeai as genai
import os

# Configure the API key
genai.configure(api_key=os.getenv('GOOGLE_API_KEY'))

# UPDATED: Using 'gemini-1.5-flash' which is faster and widely available
# You can also try 'gemini-1.5-pro' if you want smarter (but slower) responses
model = genai.GenerativeModel('gemini-flash-latest')

def generate_response(user_input, history):
    """
    Sends history + new input to Gemini.
    """
    print("🧠 [LLM] Generating response...")
    
    try:
        prompt = f"""
        You are a helpful voice assistant. Keep answers concise (2-3 sentences max) so they are easy to speak.
        
        Conversation History:
        {history}
        
        User: {user_input}
        Assistant:
        """
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"LLM Error: {e}")
        return "I'm sorry, I'm having trouble thinking right now."