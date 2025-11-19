import gradio as gr
from tts_engine import TTSEngine

# Initialize the TTS engine
tts_engine = TTSEngine(output_dir="outputs")

def text_to_speech(text):
    """
    Convert text to speech using the TTS engine.
    
    Args:
        text (str): Text to convert to speech.
        
    Returns:
        str: Path to the generated audio file.
    """
    if not text.strip():
        return None, "Error: Please enter some text."
    
    try:
        # Generate speech
        output_path = tts_engine.synthesize(text)
        return output_path, f"Successfully generated speech for: {text[:50]}..."
    except Exception as e:
        return None, f"Error: {str(e)}"

# Create Gradio interface
demo = gr.Interface(
    fn=text_to_speech,
    inputs=[
        gr.Textbox(
            lines=5, 
            placeholder="Enter text to convert to speech...",
            label="Text Input"
        )
    ],
    outputs=[
        gr.Audio(label="Generated Speech"),
        gr.Textbox(label="Status")
    ],
    title="Google TTS - Text to Speech",
    description="Convert text to speech using Google's Text-to-Speech engine",
    examples=[
        ["Hello, this is a test of the Google TTS system."],
        ["The quick brown fox jumps over the lazy dog."],
        ["Welcome to the world of text-to-speech synthesis!"]
    ],
    theme="huggingface"
)

if __name__ == "__main__":
    demo.launch(share=False)
