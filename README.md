# **AI Agents Fundamentals**

This project is designed to teach students the **fundamentals of AI Agents**. AI agents are systems capable of **perceiving their environment, taking actions, and reasoning about how to achieve goals**. They can be simple rule-based systems or advanced agents powered by **large language models (LLMs)** and **ReAct frameworks**.

In this project, we use the **ReAct paradigm**:

* **Reasoning**: The agent plans and decides which actions to take.
* **Acting**: The agent executes actions using external tools.

The agent interacts with the user to **read, write, delete, and log notes** using its tools, demonstrating how agents can interact with external resources programmatically.

---

## **Agents and Tools**

An **AI agent** in this project is built on a **Groq-powered LLaMA 3 model** and uses the `langgraph` library to create a **ReAct-style agent**. The agent decides what to do based on natural language prompts from the user.

**Tools** are Python functions decorated with `@tool` that the agent can call to perform external actions. They serve as the agent’s interface to the real world.

---

### Tools in This Project

This project includes the following tools:

| Tool Name         | Purpose                                                          |
| ----------------- | ---------------------------------------------------------------- |
| `read_note`       | Reads the content of a text file.                                |
| `write_note`      | Writes content to a text file (overwrites if the file exists).   |
| `delete_note`     | Deletes a specified text file.                                   |
| `log_note_action` | Logs every action with a timestamp and the triggering statement. |

Each tool **handles errors gracefully** and logs actions internally to ensure the agent is safe and reliable.

---

## Features

* Interactive AI agent capable of reasoning and acting via tools.
* Safe note management: read, write, delete.
* Logging of all actions with timestamps.
* Web interface for students to experiment with AI agents.
* Demonstrates the ReAct agent paradigm for educational purposes.

---

## Setup Instructions

### Ubuntu

1. **Clone the repository:**
   **Using SSH**
```bash
git clone <git@github.com:Chukwuemeka-James/AI-Agents-Fundamentals.git>
cd AI-Agents-Fundamentals
```

   **Or using HTTPS**

```bash
git clone <https://github.com/Chukwuemeka-James/AI-Agents-Fundamentals.git>
cd AI-Agents-Fundamentals
```

2. **Create a Python virtual environment and activate it:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. **Install dependencies:**

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

### Windows (PowerShell)

1. **Create a Python virtual environment and activate it:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. **Install dependencies:**

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

4. **Set your Groq API key in `.env`:**

```
GROQ_API_KEY=your_groq_api_key_here
```

### **Run the application:**

```bash
python main.py
```

   Open your browser at `http://127.0.0.1:8000` to interact with the agent.
