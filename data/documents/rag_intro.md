# Retrieval-Augmented Generation

Retrieval-augmented generation combines a retriever and a generator. The retriever finds relevant passages from a document collection, and the generator uses those passages as context when answering a user question. This makes answers more grounded and easier to trace back to source material.

RAG is useful when knowledge changes often or when answers must stay aligned with business documents. Instead of relying only on model parameters, the system looks up external context at query time and cites the retrieved evidence.
