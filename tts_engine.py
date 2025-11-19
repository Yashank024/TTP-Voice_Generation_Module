import os
import uuid
from pathlib import Path
import gtts

class TTSEngine:
    def __init__(self, output_dir="outputs"):
        """Initialize the TTS engine with Google Text-to-Speech."""
        # Create output directory if it doesn't exist
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)
        print(f"TTS Engine initialized with Google Text-to-Speech")
    
    def synthesize(self, text, output_filename=None):
        """
        Synthesize speech from text and save to a file.
        
        Args:
            text (str): Text to synthesize.
            output_filename (str, optional): Output filename. If None, a random filename is generated.
            
        Returns:
            str: Path to the output file.
        """
        if not text:
            raise ValueError("Text cannot be empty.")
        
        # Generate a random filename if not provided
        if output_filename is None:
            output_filename = f"{uuid.uuid4()}.mp3"
        
        # Make sure the output filename has .mp3 extension (gTTS uses mp3 format)
        if not output_filename.endswith(".mp3"):
            output_filename += ".mp3"
        
        # Get the full output path
        output_path = os.path.join(self.output_dir, output_filename)
        
        # Create gTTS object
        tts = gtts.gTTS(text=text, lang='en', slow=False)
        
        # Save the audio file
        tts.save(output_path)
        
        return output_path

# Test the TTS engine if run directly
if __name__ == "__main__":
    tts_engine = TTSEngine()
    output_file = tts_engine.synthesize("Hello, this is a test of the Google Text-to-Speech system.")
    print(f"Audio saved to: {output_file}")
