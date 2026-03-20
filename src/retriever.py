from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


@dataclass
class RetrievalResult:
    source: str
    path: str
    chunk_id: int
    text: str
    score: float


class TfidfRetriever:
    def __init__(self, chunk_records: list[dict]) -> None:
        self.chunk_records = chunk_records
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.chunk_matrix = self.vectorizer.fit_transform(
            [record["text"] for record in chunk_records]
        )

    def retrieve(self, query: str, top_k: int = 3) -> list[RetrievalResult]:
        query_vector = self.vectorizer.transform([query])
        scores = cosine_similarity(query_vector, self.chunk_matrix).flatten()
        ranked_indices = [index for index in np.argsort(scores)[::-1] if scores[index] > 0][:top_k]
        if not ranked_indices:
            ranked_indices = np.argsort(scores)[::-1][:1]

        results = []
        for index in ranked_indices:
            record = self.chunk_records[index]
            results.append(
                RetrievalResult(
                    source=record["source"],
                    path=record["path"],
                    chunk_id=record["chunk_id"],
                    text=record["text"],
                    score=float(scores[index]),
                )
            )
        return results
