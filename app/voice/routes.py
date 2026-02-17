import os
import requests
from flask import request, jsonify, render_template, current_app
from app.voice import bp

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
CARTESIA_API_KEY = os.environ.get("CARTESIA_API_KEY")

@bp.route('/transcribe', methods=['POST'])
def transcribe():
    if 'audio' not in request.files:
        return jsonify({"error": "No audio file provided"}), 400
        
    audio_file = request.files['audio']
    
    # Save temporarily
    temp_path = "temp_audio.webm"
    audio_file.save(temp_path)
    
    try:
        # Use Groq API for Whisper
        with open(temp_path, "rb") as file:
            files = {"file": (temp_path, file, "audio/webm")}
            data = {"model": "whisper-large-v3"}
            headers = {"Authorization": f"Bearer {GROQ_API_KEY}"}
            
            response = requests.post(
                "https://api.groq.com/openai/v1/audio/transcriptions",
                headers=headers,
                files=files,
                data=data
            )
            
        if response.status_code == 200:
            text = response.json().get('text', '')
            return jsonify({"text": text})
        else:
            return jsonify({"error": f"Groq Error: {response.text}"}), 500
            
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

@bp.route('/agent-handler', methods=['POST'])
def agent_handler():
    data = request.json
    user_text = data.get('text')
    
    from langchain_core.messages import HumanMessage
    
    if not user_text:
        return jsonify({"error": "No text provided"}), 400
        
    try:
        # Lazy import to avoid circular dependency
        from app.agents.graph import app_graph
        
        inputs = {"messages": [HumanMessage(content=user_text)]}
        result = app_graph.invoke(inputs)
        
        # Get the last message content
        response_text = result['messages'][-1].content
        
        return jsonify({"response": response_text})
    except Exception as e:
        print(f"Agent Error: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({"response": "Sorry, something went wrong."}), 200

@bp.route('/tts', methods=['POST'])
def tts():
    data = request.json
    text = data.get('text')
    
    if not text:
        return jsonify({"error": "No text provided"}), 400
        
    # Use Cartesia API
    url = "https://api.cartesia.ai/tts/bytes"
    headers = {
        "Cartesia-Version": "2024-06-10",
        "X-API-Key": CARTESIA_API_KEY,
        "Content-Type": "application/json"
    }
    payload = {
        "model_id": "sonic-english",
        "transcript": text,
        "voice": {
            "mode": "id",
            "id": "79a125e8-cd45-4c13-8a67-188112f4dd22"
        },
        "output_format": {
            "container": "wav",
            "encoding": "pcm_s16le",
            "sample_rate": 22050
        }
    }
    
    response = requests.post(url, headers=headers, json=payload, timeout=15)
    
    try:
        if response.status_code == 200:
            # Return audio bytes
            return response.content, 200, {'Content-Type': 'audio/wav'}
        else:
            print(f"Cartesia TTS Error: {response.status_code} - {response.text}")
            return jsonify({"error": f"Cartesia Error: {response.text}"}), 500
    except requests.exceptions.Timeout:
        print("TTS timeout - skipping audio")
        return jsonify({"error": "TTS timeout"}), 500
