def chunk_text(text: str, chunk_size: int = 450, overlap: int = 80) -> list[str]:
    clean_text = " ".join(text.split())
    if not clean_text:
        return []

    chunks = []
    start = 0
    while start < len(clean_text):
        end = min(len(clean_text), start + chunk_size)
        chunk = clean_text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end == len(clean_text):
            break
        start = max(end - overlap, start + 1)
    return chunks


def build_chunk_records(documents: list[dict]) -> list[dict]:
    chunk_records = []
    for document in documents:
        chunks = chunk_text(document["text"])
        for idx, chunk in enumerate(chunks):
            chunk_records.append(
                {
                    "source": document["source"],
                    "path": document["path"],
                    "chunk_id": idx,
                    "text": chunk,
                }
            )
    return chunk_records
