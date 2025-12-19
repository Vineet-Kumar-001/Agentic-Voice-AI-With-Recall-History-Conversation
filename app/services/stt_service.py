import requests
import os
import time

API_KEY = os.getenv('ASSEMBLYAI_API_KEY')
HEADERS = {'authorization': API_KEY}
UPLOAD_URL = "https://api.assemblyai.com/v2/upload"
TRANSCRIPT_URL = "https://api.assemblyai.com/v2/transcript"

def transcribe_audio(audio_file):
    """
    Uploads audio to AssemblyAI and polls for transcription.
    """
    print("🎤 [STT] Uploading audio...")
    
    # 1. Upload
    response = requests.post(UPLOAD_URL, headers=HEADERS, data=audio_file.read())
    upload_url = response.json().get('upload_url')
    
    # 2. Request Transcription
    json_data = {"audio_url": upload_url}
    response = requests.post(TRANSCRIPT_URL, json=json_data, headers=HEADERS)
    transcript_id = response.json().get('id')

    # 3. Poll for Completion
    print("⏳ [STT] Transcribing...")
    while True:
        endpoint = f"{TRANSCRIPT_URL}/{transcript_id}"
        status_res = requests.get(endpoint, headers=HEADERS)
        status_data = status_res.json()
        
        if status_data['status'] == 'completed':
            return status_data['text']
        elif status_data['status'] == 'error':
            raise Exception("Transcription failed")
        
        time.sleep(1) # Wait 1 second before checking again