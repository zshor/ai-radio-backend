import io
import wave
import asyncio
from livekit import rtc
from piper import PiperVoice

class PiperEngine:
    def __init__(self):
        self.voice = PiperVoice.load(
            "custom_tts/models/hi_IN-priyamvada-medium.onnx", 
            "custom_tts/models/hi_IN-priyamvada-medium.onnx.json"
        )

    def generate_pcm(self, text: str):
        wav_io = io.BytesIO()
        with wave.open(wav_io, "wb") as wav_file:
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(22050)
            self.voice.synthesize(text, wav_file)
        
        wav_io.seek(0)
        with wave.open(wav_io, "rb") as parsed_wav:
            return parsed_wav.readframes(parsed_wav.getnframes())
