from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv
from datetime import datetime
import os

load_dotenv()

# Constants
LOG_FILE = "agent.log"

def log_action(statement: str, action: str) -> None:
    """
    Internal logging function for tools.
    """
    try:
        timestamp = datetime.utcnow().isoformat()
        log_entry = (
            f"[{timestamp}] ACTION: {action}\n"
            f"TRIGGER: {statement}\n"
            f"{'-'*60}\n"
        )
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(log_entry)
    except Exception:
        pass


# Tools
@tool
def read_note(filepath: str) -> str:
    """
    Read the contents of a text file.
    """
    try:
        if not filepath:
            return "Error: 'filepath' not provided for read_note."
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
            log_action(f"read_note called on {filepath}", f"read_note -> {filepath}")
            return f"Contents of '{filepath}':\n{content}"
        except FileNotFoundError:
            log_action(f"read_note FAILED on {filepath}", f"read_note FAILED -> {filepath}")
            return f"Error: File '{filepath}' not found."
        except Exception as e:
            log_action(f"read_note ERROR on {filepath}", f"read_note ERROR -> {filepath}")
            return f"Error reading file: {str(e)}"
    except Exception as e_outer:
        return f"Unexpected error in read_note: {str(e_outer)}"


@tool
def write_note(filepath: str, content: str) -> str:
    """
    Write content to a text file. Overwrites if it exists.
    """
    try:
        if not filepath or content is None:
            return "Error: 'filepath' and/or 'content' not provided for write_note."
        try:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)
            log_action(f"write_note called on {filepath}", f"write_note -> {filepath}")
            return f"Successfully wrote {len(content)} characters to '{filepath}'."
        except Exception as e_inner:
            log_action(f"write_note ERROR on {filepath}", f"write_note ERROR -> {filepath}")
            return f"Error writing file: {str(e_inner)}"
    except Exception as e_outer:
        return f"Unexpected error in write_note: {str(e_outer)}"


@tool
def delete_note(filepath: str) -> str:
    """
    Delete a text file.
    """
    try:
        if not filepath:
            return "Error: 'filepath' not provided for delete_note."
        try:
            if not os.path.exists(filepath):
                log_action(f"delete_note FAILED on {filepath}", f"delete_note FAILED -> {filepath}")
                return f"Error: File '{filepath}' does not exist."
            os.remove(filepath)
            log_action(f"delete_note called on {filepath}", f"delete_note -> {filepath}")
            return f"File '{filepath}' deleted successfully."
        except Exception as e_inner:
            log_action(f"delete_note ERROR on {filepath}", f"delete_note ERROR -> {filepath}")
            return f"Error deleting file: {str(e_inner)}"
    except Exception as e_outer:
        return f"Unexpected error in delete_note: {str(e_outer)}"


@tool
def log_note_action(statement: str, action: str) -> str:
    """
    Exposed logging tool (optional).
    """
    try:
        log_action(statement, action)
        return "Action logged successfully."
    except Exception as e:
        return f"Error logging action: {str(e)}"


# Tool Registry
TOOLS = [
    read_note,
    write_note,
    delete_note,
    log_note_action,
]

# System Prompt
SYSTEM_MESSAGE = (
    "You are a helpful note-taking assistant. "
    "You can read, write, delete, and log actions on text files. "
    "All file-related actions should be logged internally."
)

# LLM (Groq + LLaMA 3)
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY"),
)

# ReAct Agent
agent = create_react_agent(
    model=llm,
    tools=TOOLS,
    prompt=SYSTEM_MESSAGE,
)

# Agent Runner
def run_agent(user_input: str) -> str:
    """
    Run the agent with a user query and return the response.
    """
    try:
        result = agent.invoke(
            {"messages": [{"role": "user", "content": user_input}]},
            config={"recursion_limit": 50},
        )
        return result["messages"][-1].content
    except Exception as e:
        log_action(user_input, f"AGENT ERROR: {str(e)}")
        return f"Error: {str(e)}"
