from gtts import gTTS
import os

def text_to_speech(text, language_code, source_language, target_language):
    """
    Convert translated text into MP3 audio
    """
    # Create dynamic filename
    filename = (
        f"translation_audio_"
        f"{source_language}_to_{target_language}.mp3"
    )
    # Remove spaces from filename
    filename = filename.replace(" ", "_")

    speech = gTTS(
        text=text,
        lang=language_code,
        slow=False
    )
    speech.save(filename)
    return filename