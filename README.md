# Simple CLI RAG bot

A small command-line question-answer bot using Google Gemini embeddings, a persisted local Chroma database, and Groq chat completions.

## Setup

1. Install Python 3.11 or newer.
2. Create and activate a virtual environment, then install dependencies:

   ```bash
   python -m venv .venv
   # Windows: .venv\Scripts\activate
   # macOS/Linux: source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and add your keys. Get a free Groq API key at [console.groq.com/keys](https://console.groq.com/keys) and a Google Gemini API key at [aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey). Availability and free quotas depend on each provider's current terms.
4. Edit `context.txt` with the text you want to query.

The first launch embeds the context and creates `./chroma_db`. Later launches reuse it. Run with `--rebuild` after changing the source text.

## Run

Interactive mode:

```bash
python main.py
```

Demo mode is also interactive. It does not run preset questions; enter any question you want:

```bash
python main.py --demo
```

Rebuild the vector store and run the demo:

```bash
python main.py --demo --rebuild
```

Set `GROQ_MODEL` in `.env` to change the chat model; the default is `llama-3.1-8b-instant`. The prompt instructs the model to use only retrieved facts and to say exactly `I don't know` when unsupported. Latency reports the model query time in milliseconds, excluding indexing.

## Sample interactive output

```text
RAG bot ready. Ask any question about context.txt. Type 'exit' or 'quit' to stop.

You: What do engineers monitor?
Bot: They monitor tracing, cost, and latency.
Latency: 612 ms
```
