from __future__ import annotations

from typing import Iterable


def synthesize_answer(question: str, retrieved_chunks: Iterable[dict]) -> str:
    chunks = list(retrieved_chunks)
    if not chunks:
        return "I could not find relevant information in the indexed documents."

    opening = f"Question: {question}\n\n"
    summary = "Grounded answer:\n"

    bullet_lines = []
    for chunk in chunks:
        snippet = chunk["text"]
        if len(snippet) > 220:
            snippet = snippet[:217].rstrip() + "..."
        bullet_lines.append(f"- {snippet} ({chunk['source']}, chunk {chunk['chunk_id']})")

    closing = (
        "\n\nThis answer is based only on the retrieved document context above, which keeps the response grounded."
    )
    return opening + summary + "\n".join(bullet_lines) + closing
