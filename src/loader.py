from pathlib import Path


SUPPORTED_SUFFIXES = {".txt", ".md"}


def load_documents(directory: Path) -> list[dict]:
    documents = []
    for file_path in sorted(directory.rglob("*")):
        if file_path.is_file() and file_path.suffix.lower() in SUPPORTED_SUFFIXES:
            text = file_path.read_text(encoding="utf-8")
            documents.append(
                {
                    "source": file_path.name,
                    "path": str(file_path),
                    "text": text.strip(),
                }
            )
    return documents
