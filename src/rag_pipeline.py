from __future__ import annotations

from pathlib import Path

from src.chunking import build_chunk_records
from src.loader import load_documents
from src.retriever import TfidfRetriever
from src.synthesizer import synthesize_answer


class RAGPipeline:
    def __init__(self, chunk_records: list[dict]) -> None:
        self.chunk_records = chunk_records
        self.retriever = TfidfRetriever(chunk_records)

    @classmethod
    def from_directory(cls, directory: Path) -> "RAGPipeline":
        documents = load_documents(directory)
        chunk_records = build_chunk_records(documents)
        return cls(chunk_records)

    def ask(self, question: str, top_k: int = 3) -> dict:
        retrieval_results = self.retriever.retrieve(question, top_k=top_k)
        citations = [
            {
                "source": result.source,
                "path": result.path,
                "chunk_id": result.chunk_id,
                "text": result.text,
                "score": result.score,
            }
            for result in retrieval_results
        ]
        answer = synthesize_answer(question, citations)
        return {"answer": answer, "citations": citations}


def main() -> None:
    base_dir = Path(__file__).resolve().parents[1]
    pipeline = RAGPipeline.from_directory(base_dir / "data" / "documents")
    question = "What are the main benefits of retrieval-augmented generation?"
    response = pipeline.ask(question)
    print(response["answer"])
    print("\nCitations:")
    for citation in response["citations"]:
        print(f"- {citation['source']} | chunk {citation['chunk_id']} | score {citation['score']:.3f}")


if __name__ == "__main__":
    main()
