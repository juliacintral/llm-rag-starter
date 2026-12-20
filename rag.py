"""RAG minimo e 100% local: converse com seus arquivos .txt/.md usando Ollama."""
import glob
import sys

import numpy as np
import ollama

EMBED_MODEL = "nomic-embed-text"
CHAT_MODEL = "llama3.2"
DOCS_DIR = "docs"
CHUNK_SIZE = 500   # caracteres por trecho
OVERLAP = 100      # sobreposicao entre trechos
TOP_K = 3          # trechos recuperados por pergunta
TEMPERATURE = 0.1  # baixa = respostas mais consistentes


def embed(text):
    r = ollama.embeddings(model=EMBED_MODEL, prompt=text)
    return np.array(r["embedding"])


def chunk(text):
    step = CHUNK_SIZE - OVERLAP
    return [text[i:i + CHUNK_SIZE] for i in range(0, len(text), step)]


def build_index():
    paths = glob.glob(f"{DOCS_DIR}/*.txt") + glob.glob(f"{DOCS_DIR}/*.md")
    if not paths:
        sys.exit(f"Nenhum .txt ou .md encontrado em '{DOCS_DIR}/'.")
    index = []
    for path in paths:
        with open(path, encoding="utf-8") as f:
            content = f.read()
        for c in chunk(content):
            if c.strip():
                index.append({"file": path, "text": c, "vector": embed(c)})
    print(f"{len(paths)} arquivo(s), {len(index)} trechos indexados.")
    return index


def cosine(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


def retrieve(index, question, k=TOP_K):
    q = embed(question)
    scored = [(cosine(q, d["vector"]), d) for d in index]
    scored.sort(key=lambda x: x[0], reverse=True)
    return scored[:k]


def ask(index, question):
    hits = retrieve(index, question)
    context = "\n\n".join(f"[{d['file']}]\n{d['text']}" for _, d in hits)
    prompt = (
        "Responda em portugues usando SOMENTE o contexto abaixo.\n"
        "Se a resposta nao estiver no contexto, diga "
        "'Nao encontrei essa informacao nos documentos'.\n"
        "Cite o nome do arquivo usado.\n\n"
        f"Contexto:\n{context}\n\nPergunta: {question}"
    )
    r = ollama.chat(
        model=CHAT_MODEL,
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": TEMPERATURE},
    )
    print("\nTrechos usados:")
    for score, d in hits:
        print(f"  [{score:.2f}] {d['file']}")
    print("\nResposta:", r["message"]["content"])


def main():
    index = build_index()
    while True:
        q = input("\nPergunta (ou 'sair'): ").strip()
        if q.lower() == "sair":
            break
        if q:
            ask(index, q)


if __name__ == "__main__":
    main()
