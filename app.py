import os
from flask import Flask, request, jsonify, render_template, send_file, url_for
from tts_engine import TTSEngine
import time

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 1 * 1024 * 1024  # Limit request size to 1MB

# Get the absolute path to the outputs directory
OUTPUTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'outputs')
os.makedirs(OUTPUTS_DIR, exist_ok=True)

# Initialize the TTS engine
tts_engine = TTSEngine(output_dir=OUTPUTS_DIR)

@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html')

@app.route('/synthesize', methods=['POST'])
def synthesize():
    """
    Web UI endpoint for text-to-speech synthesis.
    Expects form data with 'text' field.
    """
    try:
        # Get text from form data
        text = request.form.get('text', '')
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
        
        # Generate a filename based on the first few words
        words = text.split()[:5]
        filename = '_'.join(words).lower()
        filename = ''.join(c if c.isalnum() or c == '_' else '' for c in filename)
        filename = f"{filename}_{os.urandom(4).hex()}.mp3"
        
        # Synthesize speech
        output_path = tts_engine.synthesize(text, filename)
        
        # Get the relative path for the audio file
        audio_url = url_for('get_audio', filename=os.path.basename(output_path))
        
        return jsonify({
            'success': True,
            'audio_url': audio_url,
            'text': text
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/tts', methods=['POST'])
def api_tts():
    """
    REST API endpoint for text-to-speech synthesis.
    Expects JSON with 'text' field.
    """
    try:
        # Get JSON data
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({'error': 'No text provided in JSON'}), 400
        
        text = data['text']
        
        # Synthesize speech
        output_path = tts_engine.synthesize(text)
        
        # Return the audio file
        return send_file(output_path, mimetype='audio/mpeg', as_attachment=True)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/outputs/<filename>')
def get_audio(filename):
    """Serve the audio file."""
    filepath = os.path.join(OUTPUTS_DIR, filename)
    if not os.path.exists(filepath):
        return jsonify({'error': f'File not found: {filename}'}), 404
    return send_file(filepath, mimetype='audio/mpeg')

if __name__ == '__main__':
    # Run the Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)
