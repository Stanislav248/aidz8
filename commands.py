import subprocess
import webbrowser
from datetime import datetime
from pathlib import Path
from urllib.parse import quote_plus

NOTES = Path(__file__).with_name("notes.txt")
APPS = {"notepad": "notepad.exe", "calculator": "calc.exe"}


def get_time() -> str:
    """Return the current date and time."""
    return datetime.now().strftime("%d.%m.%Y %H:%M")


def open_app(name: str) -> str:
    """Open an application on the computer.

    Args:
        name: either "notepad" or "calculator".
    """
    if name not in APPS:
        return "This application is not allowed"
    subprocess.Popen([APPS[name]])
    return f"{name} opened"


def search_web(query: str) -> str:
    """Open a Google search in the browser.

    Args:
        query: what to search for.
    """
    webbrowser.open(f"https://www.google.com/search?q={quote_plus(query)}")
    return f"Search opened: {query}"


def add_note(text: str) -> str:
    """Save a note.

    Args:
        text: the note text.
    """
    with NOTES.open("a", encoding="utf-8") as file:
        file.write(text + "\n")
    return "Note saved"


def read_notes() -> str:
    """Return all saved notes."""
    if not NOTES.exists():
        return "There are no notes"
    return NOTES.read_text(encoding="utf-8")


TOOLS = [get_time, open_app, search_web, add_note, read_notes]
