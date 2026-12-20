# llm-rag-starter

RAG minimo e 100% local em Python. Voce coloca arquivos `.txt` ou `.md` na pasta `docs/` e faz perguntas sobre o conteudo. Nao precisa de API key: o LLM e os embeddings rodam via [Ollama](https://ollama.com).

## Como funciona

1. **Indexacao:** os arquivos sao cortados em trechos (500 caracteres, 100 de sobreposicao) e cada trecho vira um embedding.
2. **Recuperacao:** a pergunta tambem vira embedding, e os `TOP_K` trechos mais parecidos (similaridade de cosseno) sao selecionados.
3. **Geracao:** os trechos entram no prompt e o LLM responde usando somente esse contexto, citando o arquivo.

## Requisitos

- Python 3.9+
- [Ollama](https://ollama.com) instalado e em execucao

## Instalacao

```bash
git clone https://github.com/juliacintral/llm-rag-starter.git
cd llm-rag-starter

ollama pull nomic-embed-text
ollama pull llama3.2

python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Uso

```bash
python rag.py
```

O projeto ja vem com `docs/exemplo_llm.md`. Experimente:

- `O que e temperature?`
- `Para que serve o RAG?`
- `Como reduzir alucinacoes?`
- `Qual a capital da Franca?` (deve responder que nao encontrou nos documentos)

Para usar seus textos, coloque `.txt` ou `.md` em `docs/` e rode de novo.

## Configuracao

Ajuste as constantes no topo de `rag.py`:

| Variavel | Padrao | Efeito |
|---|---|---|
| `CHAT_MODEL` | `llama3.2` | Modelo de chat |
| `EMBED_MODEL` | `nomic-embed-text` | Modelo de embeddings |
| `CHUNK_SIZE` / `OVERLAP` | 500 / 100 | Tamanho e sobreposicao dos trechos |
| `TOP_K` | 3 | Trechos enviados ao LLM |
| `TEMPERATURE` | 0.1 | Aleatoriedade da resposta |

## Experimentos sugeridos

- Mude `TOP_K` para 1 e para 5 e compare ruido versus informacao faltando.
- Mude `CHUNK_SIZE` para 200 e para 1500.
- Suba `TEMPERATURE` para 1.5 e observe a resposta perder consistencia.
- Remova a regra "SOMENTE o contexto" do prompt e veja as alucinacoes.
- Crie 5 perguntas com respostas esperadas e conte os acertos (um mini eval).

## Limitacoes

- Indice em memoria: os embeddings sao recalculados a cada execucao.
- Suporta apenas `.txt` e `.md`.
- Chunking simples por caracteres.

## Proximos passos

- Persistir vetores com ChromaDB
- Ler PDFs
- Criar uma interface com Gradio ou Streamlit
- Adicionar um script de avaliacao

## Licenca

MIT
