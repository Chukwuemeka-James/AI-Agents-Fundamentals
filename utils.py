from datetime import datetime
import os
import difflib

LOG_FILE = "agent.log"
DEFAULT_EXTENSION = ".txt"


def log_action(statement: str, action: str) -> None:
    """
    Internal logging function for tools.
    Never raises exceptions.
    """
    try:
        timestamp = datetime.utcnow().isoformat()
        log_entry = (
            f"[{timestamp}] ACTION: {action}\n"
            f"TRIGGER: {statement}\n"
            f"{'-' * 60}\n"
        )
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(log_entry)
    except Exception:
        pass


def normalize_filename(name: str) -> str:
    """
    Normalize user-provided filenames so that:
    - 'physics joke'
    - 'physics_joke'
    - 'physics_joke.txt'
    all resolve to the same underlying file.
    """
    name = name.strip().lower().replace(" ", "_")
    if not name.endswith(DEFAULT_EXTENSION):
        name += DEFAULT_EXTENSION
    return name


def resolve_filepath(user_input: str) -> str | None:
    """
    Resolve a fuzzy filename provided by the user to an actual file on disk.
    """
    if not user_input:
        return None

    normalized = normalize_filename(user_input)

    if os.path.exists(normalized):
        return normalized

    files = [f for f in os.listdir(".") if os.path.isfile(f)]
    matches = difflib.get_close_matches(normalized, files, n=1, cutoff=0.6)

    return matches[0] if matches else None
