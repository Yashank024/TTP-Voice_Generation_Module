# Simple TTS with Google TTS

A simple text-to-speech system using Google TTS. The system takes text input, generates speech, and plays the output.

## Features

- Text-to-speech conversion using Google TTS
- Web interface built with Flask
- Alternative interface using Gradio
- REST API for integration with other applications
- Audio output in .mp3 format

## Project Structure

```
simple_tts_app/
├── app.py                 # Flask web application
├── gradio_app.py          # Gradio web application (alternative)
├── tts_engine.py          # TTS engine core functionality
├── requirements.txt       # Python dependencies
├── outputs/               # Directory for generated audio files
├── static/                # Static files for the web interface
└── templates/             # HTML templates for the web interface
    └── index.html         # Main web interface template
```

## Installation

1. Clone the repository or download the source code.

2. Create a virtual environment (recommended):
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - Windows:
     ```
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage

### Flask Web Interface

1. Start the Flask application:
   ```
   python app.py
   ```

2. Open your web browser and navigate to:
   ```
   http://localhost:5000
   ```

3. Enter text in the input field and click "Generate Speech" to convert it to audio.

### Gradio Interface

1. Start the Gradio application:
   ```
   python gradio_app.py
   ```

2. Open your web browser at the URL displayed in the terminal (usually http://localhost:7860).

3. Enter text in the input field and click "Submit" to generate speech.

### REST API

You can use the REST API to generate speech programmatically:

```bash
curl -X POST -H "Content-Type: application/json" \
     -d '{"text":"Hello world"}' \
     -o output.mp3 \
     http://localhost:5000/api/tts
```

## API Documentation

### Endpoint: `/api/tts`

- Method: `POST`
- Content-Type: `application/json`
- Request Body:
  ```json
  {
    "text": "Your text to convert to speech"
  }
  ```
- Response: Audio file (MP3 format)

## Requirements

- Python 3.7+
- gTTS (Google Text-to-Speech)
- Flask
- Gradio
- NumPy

## License

This project is open-source and available under the MIT License.
