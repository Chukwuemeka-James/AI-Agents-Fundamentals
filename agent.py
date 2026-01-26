from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv
import os

from tools import TOOLS
from utils import log_action

load_dotenv()


SYSTEM_MESSAGE = (
    "You are a task-oriented AI agent that operates over a local file environment. "
    "Your role is to decide when to read, write, delete, or log actions on text files "
    "in order to satisfy a user’s request. "
    "Filenames may be provided approximately (with or without extensions or spaces). "
    "All file-related actions must be logged internally for traceability."
)


llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY"),
)


agent = create_react_agent(
    model=llm,
    tools=TOOLS,
    prompt=SYSTEM_MESSAGE,
)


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
