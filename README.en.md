# llm-rag-starter (EN)

Minimal, fully local RAG in Python. Drop `.txt` or `.md` files into `docs/` and ask questions about them. No API key needed: both the LLM and the embeddings run through [Ollama](https://ollama.com).

> Portuguese version: [README.md](README.md)

## How it works

1. **Indexing:** files are split into chunks (500 chars, 100 overlap) and each chunk becomes an embedding.
2. **Retrieval:** the question is embedded too, and the `TOP_K` most similar chunks (cosine similarity) are selected.
3. **Generation:** the chunks go into the prompt and the LLM answers using only that context, citing the source file.

## Requirements

- Python 3.9+
- [Ollama](https://ollama.com) installed and running

## Setup

```bash
git clone https://github.com/juliacintral/llm-rag-starter.git
cd llm-rag-starter

ollama pull nomic-embed-text
ollama pull llama3.2

python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

```bash
python rag.py
```

The repo ships with `docs/exemplo_llm.md` (Portuguese) and `docs/example_llm.md` (English). Try:

- `What is temperature?`
- `What is RAG for?`
- `How do I reduce hallucinations?`
- `What is the capital of France?` (should say it could not find it in the documents)

To use your own texts, add `.txt` or `.md` files to `docs/` and run it again.

## Configuration

Tweak the constants at the top of `rag.py`:

| Variable | Default | Effect |
|---|---|---|
| `CHAT_MODEL` | `llama3.2` | Chat model |
| `EMBED_MODEL` | `nomic-embed-text` | Embedding model |
| `CHUNK_SIZE` / `OVERLAP` | 500 / 100 | Chunk size and overlap |
| `TOP_K` | 3 | Chunks sent to the LLM |
| `TEMPERATURE` | 0.1 | Randomness of the answer |

Note: `rag.py` prompts and comments are in Portuguese. Ask for an English version of the code if you need it.

## Suggested experiments

- Set `TOP_K` to 1 and then 5 and compare noise versus missing information.
- Set `CHUNK_SIZE` to 200 and then 1500.
- Raise `TEMPERATURE` to 1.5 and watch answers lose consistency.
- Remove the "ONLY the context" rule from the prompt and watch hallucinations appear.
- Write 5 questions with expected answers and count the hits (a mini eval).

## Limitations

- In-memory index: embeddings are recomputed on every run.
- Only `.txt` and `.md` are supported.
- Simple character-based chunking.

## Next steps

- Persist vectors with ChromaDB
- Read PDFs
- Add a Gradio or Streamlit UI
- Add an evaluation script

## License

MIT
