from flask import Blueprint, render_template, request, jsonify, session
import os
from app.services.stt_service import transcribe_audio
from app.services.llm_service import generate_response
from app.services.tts_service import text_to_speech
from app.utils.memory import update_memory, get_memory

main = Blueprint('main', __name__)

@main.route('/')
def index():
    # FIXED: We set a permanent ID so the AI always remembers YOU.
    # No matter how many times you restart, it will load 'master_user' history.
    session['user_id'] = "master_user" 
    return render_template('index.html')

@main.route('/chat', methods=['POST'])
def chat():
    # 1. Get the fixed User ID
    user_id = session.get('user_id', 'master_user')
    
    if 'audio_data' not in request.files:
        return jsonify({'error': 'No audio provided'}), 400
    
    audio_file = request.files['audio_data']

    try:
        # 2. STT: Convert Audio to Text
        user_text = transcribe_audio(audio_file)
        if not user_text:
            return jsonify({'error': 'Failed to transcribe audio'}), 500

        # 3. Memory: RECOVER HISTORY from CSV
        # This function now reads your permanent CSV history
        chat_history = get_memory(user_id)

        # 4. LLM: Generate AI Response
        # The AI now sees the history inside 'chat_history' before answering
        ai_text = generate_response(user_text, chat_history)

        # 5. TTS: Convert Text to Audio
        audio_url = text_to_speech(ai_text)

        # 6. Update Memory (Save new chat to CSV)
        update_memory(user_id, "user", user_text)
        update_memory(user_id, "model", ai_text)

        return jsonify({
            'user_text': user_text,
            'ai_text': ai_text,
            'audio_url': audio_url
        })

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'error': str(e)}), 500