import sys
import wave
import os
import numpy as np
from pathlib import Path

try:
    from piper import PiperVoice
    import piper_phonemize
except ImportError:
    print("Error: piper-tts or piper-phonemize is not installed.")
    sys.exit(1)

def test_audio():
    model_path = str(Path("preview.onnx").absolute())
    config_path = f"{model_path}.json"
    output_path = str(Path("preview_output.wav").absolute())
    
    text = "გამარჯობა, ეს არის ქართული ხმის სისტემის ტესტირება."

    print(f"Loading model: {model_path}")
    voice = PiperVoice.load(model_path, config_path=config_path)
    
    # MANUAL BYPASS: Perform phonemization ourselves since the internal one is broken
    print(f"Manually phonemizing: '{text}'")
    try:
        # Get phonemes using the working module
        res = piper_phonemize.phonemize_espeak(text, voice.config.espeak_voice)
        phonemes = res[0] # First sentence
        print(f"Generated Phonemes: {phonemes}")
        
        # Convert phonemes to IDs using the voice's internal map
        phoneme_ids = voice.phonemes_to_ids(phonemes)
        print(f"Generated Phoneme IDs: {phoneme_ids}")
        
        # Synthesize audio directly from IDs
        print("Synthesizing audio from IDs...")
        audio = voice.phoneme_ids_to_audio(phoneme_ids)
        
        # Audio is a float32 array in range [-1, 1]
        # Convert to int16 for WAV
        audio_int16 = np.clip(audio * 32767, -32768, 32767).astype(np.int16)
        
        with wave.open(output_path, "wb") as wav_file:
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(voice.config.sample_rate)
            wav_file.writeframes(audio_int16.tobytes())
            
        print(f"SUCCESS! Audio saved to: {output_path}")
        print(f"File size: {os.path.getsize(output_path)} bytes")
        
    except Exception as e:
        print(f"Manual synthesis failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    test_audio()
