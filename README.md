# RAG Document Assistant

This repository is a simple Retrieval-Augmented Generation portfolio project. It loads local documents, chunks them, retrieves the most relevant passages for a question, and returns a grounded answer with citations.

The default pipeline is fully local and uses TF-IDF retrieval, so the project runs without paid APIs. You can later add an LLM provider for richer answer generation if you want.

## Features

- Load local `.txt` and `.md` documents
- Chunk long documents into smaller passages
- Build a TF-IDF vector index
- Retrieve the top matching chunks for a query
- Generate a grounded answer from retrieved context
- Show citations for the chunks used in the answer
- Run in Streamlit for portfolio demos

## Project Structure

```text
rag_document_assistant/
├── app.py
├── requirements.txt
├── data/
│   └── documents/
├── src/
│   ├── chunking.py
│   ├── loader.py
│   ├── rag_pipeline.py
│   ├── retriever.py
│   └── synthesizer.py
└── tests/
```

## Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run a CLI demo:

```bash
python -m src.rag_pipeline
```

Run the app:

```bash
streamlit run app.py
```

## Example Questions

- What are the main benefits of retrieval-augmented generation?
- How is model monitoring different from model evaluation?
- Why is feature engineering important for forecasting?
