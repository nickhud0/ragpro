# ragpro

Projeto de estudo e desenvolvimento de um pipeline RAG (Retrieval-Augmented Generation) em Python.

## Estrutura atual

- `01_extracao.py`: extrai e limpa o texto de arquivos PDF na pasta `data/`.
- `data/`: pasta para os documentos de entrada (PDFs).
- `requirements.txt`: dependências do projeto.

## Como executar

1. Crie e ative o ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Execute a extração:

```bash
python 01_extracao.py
```
