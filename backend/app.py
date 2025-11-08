from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
from solver import generate_lesson
from narrator import generate_audio
import uuid
from handwriting import HandwritingGenerator

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})  # More permissive CORS

handwriting_gen = HandwritingGenerator()

app = Flask(__name__)
CORS(app)  # Allow frontend to connect

# Store lessons temporarily (in production, use a database)
lessons = {}

@app.route('/api/generate', methods=['POST'])
def generate():
    """
    Input: {"query": "Explain photosynthesis"}
    Output: {"lesson_id": "abc123", "lesson": {...}}
    """
    try:
        data = request.json
        query = data.get('query')
        
        if not query:
            return jsonify({"error": "No query provided"}), 400
        
        # Generate lesson structure
        lesson = generate_lesson(query)
        
        if not lesson:
            return jsonify({"error": "Failed to generate lesson"}), 500
        
        # Generate audio for each step
        lesson_id = str(uuid.uuid4())
        
        for i, step in enumerate(lesson['steps']):
            audio_filename = f"{lesson_id}_step_{i}"
            audio_path = generate_audio(step['narration'], audio_filename)
            step['audio_url'] = f"/api/audio/{audio_filename}.mp3"
        
        # Store lesson
        lessons[lesson_id] = lesson
        
        return jsonify({
            "lesson_id": lesson_id,
            "lesson": lesson
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/audio/<filename>', methods=['GET'])
def get_audio(filename):
    """Serve audio files"""
    try:
        return send_file(f"audio/{filename}", mimetype="audio/mpeg")
    except:
        return jsonify({"error": "Audio file not found"}), 404


@app.route('/api/health', methods=['GET'])
def health():
    """Check if server is running"""
    return jsonify({"status": "ok"})


@app.route('/api/strokes', methods=['POST'])
def generate_strokes():
    """
    Input: {"text": "Hello"}
    Output: {"strokes": [...]}
    """
    try:
        data = request.json
        text = data.get('text', '')
        
        strokes = handwriting_gen.text_to_strokes(text)
        
        return jsonify({"strokes": strokes})
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5001, host='127.0.0.1')