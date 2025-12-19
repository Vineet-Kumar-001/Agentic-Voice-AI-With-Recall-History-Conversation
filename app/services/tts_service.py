import requests
import os
import json

MURF_API_KEY = os.getenv('MURF_API_KEY')
MURF_VOICE_ID = os.getenv('MURF_VOICE_ID', 'en-US-marcus') 

def text_to_speech(text):
    """
    Sends text to Murf AI and returns an audio URL.
    """
    print("🔊 [TTS] Generating audio...")
    
    url = "https://api.murf.ai/v1/speech/generate"
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "api-key": MURF_API_KEY
    }
    
    payload = {
        "voiceId": MURF_VOICE_ID,
        "style": "General",
        "text": text,
        "rate": 0,
        "pitch": 0,
        "sampleRate": 48000,
        "format": "MP3",
        "encodeAsBase64": False
    }

    response = requests.post(url, json=payload, headers=headers)
    
    if response.status_code == 200:
        data = response.json()
        return data.get('audioFile') # Returns a URL
    else:
        print(f"TTS Error: {response.text}")
        # Fallback or raise error
        return None