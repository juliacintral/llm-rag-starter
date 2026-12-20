# LLM fundamentals

An LLM (Large Language Model) is a model trained on huge amounts of text to predict the next token. It writes long answers by producing one token at a time.

Tokens are pieces of text (words, syllables or symbols) turned into numbers. Cost and context limits are measured in tokens.

Temperature controls randomness: low values make answers predictable and high values make them more creative and risky. Top-k limits the choice to the k most likely tokens.

RAG (Retrieval-Augmented Generation) fetches relevant chunks from documents and puts them in the prompt, so the model answers based on them instead of relying only on training memory.

A hallucination is when the model produces something fluent but false. To reduce it: use RAG with sources, ask the model to say it does not know, keep temperature low and validate the output.

Evals are tests that measure the quality of an AI system on every change, like automated tests in software.
