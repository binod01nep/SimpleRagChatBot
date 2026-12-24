# Simple CLI RAG bot

A command-line RAG question-answer bot. It embeds `context.txt` with Google's Gemini embedding model, stores vectors locally in Chroma, and uses Groq's API to run the `openai/gpt-oss-20b` chat model through LangChain's `ChatGroq` integration. The `openai/` prefix is the model name used by Groq; requests are sent to Groq, not to the OpenAI API.

## Requirements

- Python 3.11 or newer
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- A Groq API key and a Google Gemini API key

## Setup

From the project directory, create the virtual environment and install the dependencies from `pyproject.toml` / `uv.lock`:

```powershell
uv sync
```

Copy `.env.example` to `.env` and fill in the keys:

```powershell
Copy-Item .env.example .env
```

Get a Groq API key at [console.groq.com/keys](https://console.groq.com/keys), and a Gemini API key at [Google AI Studio](https://aistudio.google.com/app/apikey). Provider access and free quotas depend on their current terms. Keep `.env` private; it is ignored by Git.

Edit `context.txt` with the text you want the bot to search.

## Run

```powershell
uv run main.py
```

Enter any question at the `You:` prompt. Type `exit` or `quit` to stop. On its first run, the app splits and embeds `context.txt` and creates the local `chroma_db` directory. Later runs reuse that database. If you change `context.txt`, remove the local `chroma_db` directory before running again to rebuild the index.

The model answers using retrieved context only and is prompted to reply exactly `I don't know` when the answer is not present. Each response includes query latency in milliseconds.

## Example

```text
RAG Bot Ready! Type 'exit' to stop.

You: What do engineers monitor?

Bot: Engineers monitor tracing, cost, and latency.
Latency: 620 ms
```
