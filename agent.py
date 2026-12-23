from functools import wraps
from pathlib import Path

from google import genai
from google.genai import types

from commands import TOOLS

MODEL = "gemini-3.8-flash"


def logged(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        result = function(*args, **kwargs)
        print(f"[function] {function.__name__} {kwargs or args} -> {result}")
        return result

    return wrapper


class Agent:
    def __init__(self):
        key = Path(__file__).with_name("api_key.txt").read_text(encoding="utf-8-sig").strip()
        self.client = genai.Client(api_key=key)
        self.chat = self.client.chats.create(
            model=MODEL,
            config=types.GenerateContentConfig(
                tools=[logged(tool) for tool in TOOLS],
                system_instruction="Ти голосовий асистент. Виконуй команди за допомогою функцій. "
                                   "Відповідай коротко, українською, без Markdown.",
            ),
        )

    def transcribe(self, audio):
        part = types.Part.from_bytes(data=audio, mime_type="audio/wav")
        response = self.client.models.generate_content(
            model=MODEL, contents=[part, "Запиши дослівно, що сказано. Поверни лише текст."]
        )
        return (response.text or "").strip()

    def run(self, command):
        return self.chat.send_message(command).text or "Готово."
