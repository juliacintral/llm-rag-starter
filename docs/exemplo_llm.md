# Conceitos basicos de LLM

Um LLM (Large Language Model) e um modelo treinado com muito texto para prever o proximo token. Ele gera respostas longas produzindo um token por vez.

Tokens sao pedacos de texto (palavras, silabas ou simbolos) convertidos em numeros. Custo e limite de contexto sao medidos em tokens.

Temperature controla a aleatoriedade: valores baixos deixam a resposta previsivel e valores altos deixam a resposta mais criativa e arriscada. Top-k limita a escolha aos k tokens mais provaveis.

RAG (Retrieval-Augmented Generation) busca trechos relevantes em documentos e os coloca no prompt, para o modelo responder com base neles em vez de depender so da memoria do treino.

Alucinacao e quando o modelo gera algo fluente, mas falso. Para reduzir: usar RAG com fontes, pedir para dizer que nao sabe, usar temperature baixa e validar a saida.

Evals sao testes que medem a qualidade de um sistema de IA a cada mudanca, como testes automatizados em software.
