import os
from elevenlabs import ElevenLabs
from dotenv import load_dotenv

load_dotenv()
client = ElevenLabs(api_key=os.getenv('ELEVENLABS_API_KEY'))

def generate_audio(text, filename):
    """
    Converts text to speech and saves as MP3.
    Returns the file path.
    """
    try:
        # Generate audio
        audio = client.text_to_speech.convert(
            voice_id="21m00Tcm4TlvDq8ikWAM",  # Rachel voice (clear, professional)
            text=text,
            model_id="eleven_turbo_v2_5"
        )
        
        # Save to file
        filepath = f"audio/{filename}.mp3"
        os.makedirs("audio", exist_ok=True)
        
        with open(filepath, "wb") as f:
            for chunk in audio:
                f.write(chunk)
        
        return filepath
        
    except Exception as e:
        print(f"Error generating audio: {e}")
        return None


# Test it
if __name__ == "__main__":
    test_text = "Let's solve this equation step by step."
    result = generate_audio(test_text, "test")
    print(f"Audio saved to: {result}")