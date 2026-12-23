import asyncio
import io
import wave
from pathlib import Path

import edge_tts
import pygame
import sounddevice as sd

RATE = 16000
AUDIO_FILE = Path(__file__).with_name("reply.mp3")
VOICE = "uk-UA-PolinaNeural"


def record():
    frames = []
    with sd.RawInputStream(samplerate=RATE, channels=1, dtype="int16",
                           callback=lambda data, *_: frames.append(bytes(data))):
        input("Говоріть... Натисніть Enter, щоб зупинити ")
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(RATE)
        wav.writeframes(b"".join(frames))
    return buffer.getvalue()


def speak(text):
    asyncio.run(edge_tts.Communicate(text, VOICE).save(str(AUDIO_FILE)))
    pygame.mixer.init()
    pygame.mixer.music.load(str(AUDIO_FILE))
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.wait(100)
    pygame.mixer.quit()
