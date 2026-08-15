# CLI Agentic Search Assistant (Claude + Python)

A lightweight command-line AI agent built from scratch in raw Python using the Anthropic Claude API. The agent can decide when to use tools, execute them, feed the results back to the model, and continue the reasoning loop until a final answer is produced.

The project includes two tools:

- **Calculator** — performs arithmetic operations with proper error handling.
- **Web Search** — fetches recent web snippets using DuckDuckGo (no API key required).

This project was intentionally built **without LangChain, LlamaIndex, or any agent framework** to understand the underlying mechanics of tool calling and agent loops.

---

## Why build without a framework first?

Most AI agent projects use frameworks such as LangChain or LlamaIndex from the start. This project intentionally avoids those frameworks and implements the
agent loop directly using the Anthropic API. Building the agent from scratch helped me understand::

- how tool schemas are defined,
- how the LLM chooses a tool,
- how Python executes the tool,
- how tool results are fed back into the conversation,
- and how to handle failures without crashing the process.

Building the lower-level version first gave me a much clearer understanding of what agent frameworks automate under the hood.

---

## How it works

1. User enters a question
2. Claude decides whether a tool is required
3. The selected tool executes
4. Tool output is returned to Claude
5. Claude generates the final answer

---

## Tradeoffs & Design Decisions

- Used explicit while loops and manual json.loads parsing instead of frameworks to master execution control flow and token mechanics.

---

## What I'd Do Differently / Next Improvements

- Add automated exponential backoff retries for rate limits.

---

## Tech stack

| Layer        | Technology                   |
| ------------ | ---------------------------- |
| LLM          | Claude Haiku 4.5             |
| Language     | Python                       |
| Search       | DuckDuckGo Search (DDGS)     |
| Agent Loop   | Custom Python Implementation |
| Tool Calling | Anthropic Tool Use API       |

---

## Project structure

```text
cli-agentic-search-assistant/
├── agent.py          # Agent loop and Claude interaction
├── tools.py          # Calculator and web search tools
├── main.py           # CLI entry point
├── requirements.txt
├── .gitignore
├── README.md
└── NOTES.md          # Failure log and debugging notes
```

---

## Getting started

### Prerequisites

- Python 3.10+

### 1. Clone the repository

```bash
git clone https://github.com/[username]/cli-search-assistant.git
cd cli-search-assistant
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set your Claude API key

Sign up on [platform.claude.com](https://platform.claude.com/), if not done already, and generate a new API key.

**Linux / macOS**

```bash
export ANTHROPIC_API_KEY="your_api_key_here"
```

**Windows (PowerShell)**

```powershell
setx ANTHROPIC_API_KEY "your_api_key_here"
```

Restart the terminal after setting the variable.

### 4. Run the code

```bash
python main.py
```

The Claude API connection takes ~10–15 seconds and keeps running until the users provides 'exit' or 'quit' as the input.

## Example

```text
Ask something: What is 25 multiplied by 16?

→ Claude uses the calculator tool
→ Result: 400

Ask something: What’s the latest news on the Claude Sonnet 5 release?

→ Claude uses the web_search tool
→ Fetches recent snippets
→ Returns a concise summary with source-style references
```

Type `exit` or `quit` to stop the program.

---

## Pipeline Architecture

```
User Input
     │
     ▼
Claude API
     │
     ▼
Decide Tool
     │
     ▼
Execute Tool
     │
     ▼
Tool Result
     │
     ▼
Claude Final Response

```

## License

MIT
