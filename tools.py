from langchain_core.tools import tool
import os

from utils import (
    log_action,
    normalize_filename,
    resolve_filepath,
)


@tool
def read_note(filepath: str) -> str:
    """
    Read the contents of a text file.
    """
    try:
        resolved = resolve_filepath(filepath)
        if not resolved:
            return f"Error: File matching '{filepath}' not found."

        with open(resolved, "r", encoding="utf-8") as f:
            content = f.read()

        log_action(f"read_note called on {resolved}", f"read_note -> {resolved}")
        return f"Contents of '{resolved}':\n{content}"
    except Exception as e:
        log_action(f"read_note ERROR on {filepath}", f"read_note ERROR -> {filepath}")
        return f"Error reading file: {str(e)}"


@tool
def write_note(filepath: str, content: str) -> str:
    """
    Write text content to a file.
    """
    try:
        if not filepath or content is None:
            return "Error: 'filepath' and 'content' must be provided."

        resolved = normalize_filename(filepath)

        with open(resolved, "w", encoding="utf-8") as f:
            f.write(content)

        log_action(f"write_note called on {resolved}", f"write_note -> {resolved}")
        return f"Successfully wrote {len(content)} characters to '{resolved}'."
    except Exception as e:
        log_action(f"write_note ERROR on {filepath}", f"write_note ERROR -> {filepath}")
        return f"Error writing file: {str(e)}"


@tool
def delete_note(filepath: str) -> str:
    """
    Delete a text file.
    """
    try:
        resolved = resolve_filepath(filepath)
        if not resolved:
            return f"Error: File matching '{filepath}' not found."

        os.remove(resolved)
        log_action(f"delete_note called on {resolved}", f"delete_note -> {resolved}")
        return f"File '{resolved}' deleted successfully."
    except Exception as e:
        log_action(f"delete_note ERROR on {filepath}", f"delete_note ERROR -> {filepath}")
        return f"Error deleting file: {str(e)}"


@tool
def log_note_action(statement: str, action: str) -> str:
    """
    Log an action taken by the agent.
    """
    try:
        log_action(statement, action)
        return "Action logged successfully."
    except Exception as e:
        return f"Error logging action: {str(e)}"


TOOLS = [
    read_note,
    write_note,
    delete_note,
    log_note_action,
]
